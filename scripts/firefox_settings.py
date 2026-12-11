"""Firefox permission and extension inventory readers.

Author: @AlexisBrignoni, Codex. Public tests use independently authored data only.
"""

import json
import os
import re
from pathlib import PurePosixPath

from scripts.firefox import columns, optional, timestamp
from scripts.ilapfuncs import logfunc
from scripts.macos_plists import unique_sources, user_from_path


def permissions(db):
    """Prefer the current store, even if empty, over a leftover migration table."""
    if columns(db, 'moz_perms'):
        table, origin = 'moz_perms', 'origin'
    elif columns(db, 'moz_hosts'):
        table, origin = 'moz_hosts', 'host'
    else:
        return
    names = ('modificationTime', 'expireTime', 'id', origin, 'type', 'permission', 'expireType')
    for row in db.execute(f'SELECT {optional(db, table, names)} FROM {table} ORDER BY id'):
        yield (timestamp(row['modificationTime'], 1000), timestamp(row['expireTime'], 1000),
               row['id'], row[origin], row['type'], row['permission'], row['expireType'], table)


def _json(value):
    return '' if value is None else json.dumps(value, ensure_ascii=False, sort_keys=True)


def extensions(document):
    """Only extension records; do not infer execution or a manual installation."""
    if not isinstance(document, dict) or not isinstance(document.get('addons'), list):
        raise ValueError('Expected an addons array')
    for addon in document['addons']:
        if not isinstance(addon, dict) or addon.get('type') != 'extension':
            continue
        locale = addon.get('defaultLocale')
        locale = locale if isinstance(locale, dict) else {}
        yield (timestamp(addon.get('installDate'), 1000), timestamp(addon.get('updateDate'), 1000),
               addon.get('id'), locale.get('name'), addon.get('version'), addon.get('location'),
               addon.get('active'), addon.get('userDisabled'), addon.get('appDisabled'),
               addon.get('sourceURI'), addon.get('path'),
               _json(addon.get('userPermissions')), _json(addon.get('optionalPermissions')))


def read_extensions(context):
    candidates = [str(p) for p in context.get_files_found()
                  if PurePosixPath(str(p).replace('\\', '/')).name == 'extensions.json']
    paths, _ = unique_sources(context, candidates, label='Firefox Extensions')
    result, sources = [], []
    for path in paths:
        relative = context.get_relative_path(path)
        normalized = str(relative).replace('\\', '/')
        profile = PurePosixPath(normalized).parent.name
        user = user_from_path(relative)
        if not user:
            parts = normalized.split('/')
            if 'home' in parts and parts.index('home') + 1 < len(parts):
                user = parts[parts.index('home') + 1]
        try:
            with open(path, encoding='utf-8') as handle:
                rows = list(extensions(json.load(handle)))
        except (OSError, ValueError, TypeError, UnicodeError):
            logfunc('Firefox Extensions: could not read a profile extension inventory')
            continue
        result.extend(row + (profile, user) for row in rows)
        sources.append(path)
    return result, '\n'.join(sources)


_PREF_ESCAPES = {'"': '"', "'": "'", '\\': '\\', 'n': '\n', 'r': '\r'}


def _pref_string(text, start):
    """(value, end) for the quoted string at text[start], decoded as Firefox's pref parser
    decodes it (modules/libpref/parser/src/lib.rs, get_string_token), or (None, end) when it
    is malformed."""
    quote = text[start]
    out, i, bad = [], start + 1, False
    while i < len(text):
        c = text[i]
        if c == quote:
            return (None if bad else ''.join(out)), i + 1
        if c != '\\':
            out.append(c)
            i += 1
            continue
        nxt = text[i + 1:i + 2]
        if nxt in _PREF_ESCAPES:
            out.append(_PREF_ESCAPES[nxt])
            i += 2
        elif nxt == 'x' and len(text[i + 2:i + 4]) == 2 and all(h in '0123456789abcdefABCDEF' for h in text[i + 2:i + 4]):
            value = int(text[i + 2:i + 4], 16)
            bad = bad or value == 0
            out.append(chr(value))
            i += 4
        elif nxt == 'u' and len(text[i + 2:i + 6]) == 4 and all(h in '0123456789abcdefABCDEF' for h in text[i + 2:i + 6]):
            value = int(text[i + 2:i + 6], 16)
            i += 6
            if 0xD800 <= value <= 0xDBFF and text[i:i + 2] == '\\u':
                low = text[i + 2:i + 6]
                if len(low) == 4 and all(h in '0123456789abcdefABCDEF' for h in low) and 0xDC00 <= int(low, 16) <= 0xDFFF:
                    out.append(chr(0x10000 + ((value - 0xD800) << 10) + (int(low, 16) - 0xDC00)))
                    i += 6
                    continue
            if value == 0 or 0xD800 <= value <= 0xDFFF:
                bad = True
            else:
                out.append(chr(value))
        else:
            bad = True
            i += 1
    return None, i


def _pref_tokens(text):
    """Tokens of a prefs.js text as Firefox's pref parser splits it (lib.rs, get_token):
    // and # comments run to the end of the line and /* */ comments are skipped, so a
    commented-out line yields nothing. Each token is (kind, value): 'word', 'string',
    'char' or 'error'."""
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c in ' \t\r\n':
            i += 1
        elif c == '#' or text.startswith('//', i):
            end = text.find('\n', i)
            i = n if end < 0 else end + 1
        elif text.startswith('/*', i):
            end = text.find('*/', i + 2)
            if end < 0:
                yield 'error', ''
                return
            i = end + 2
        elif c in '"\'':
            value, i = _pref_string(text, i)
            yield ('string', value) if value is not None else ('error', '')
        elif c in '(),;':
            yield 'char', c
            i += 1
        elif c.isalnum() or c in '_-+.':
            start = i
            while i < n and (text[i].isalnum() or text[i] in '_-+.'):
                i += 1
            yield 'word', text[start:i]
        else:
            yield 'error', c
            i += 1


def string_prefs(text):
    """{name: value} for every complete user_pref("name", "string value"); statement in a
    prefs.js text, the form Firefox writes (Preferences.cpp, StrEscape and the user_pref
    line). Comments are skipped, a statement is kept only when it ends with ); (an unfinished one
    ends at the next user_pref), and prefs with
    a number or boolean value are left out. A later statement for the same name wins."""
    prefs, statement = {}, []
    for token in _pref_tokens(text):
        if token == ('word', 'user_pref'):
            # A statement left unfinished does not swallow the next one.
            statement = []
        statement.append(token)
        if token != ('char', ';'):
            continue
        if (len(statement) == 7 and statement[0] == ('word', 'user_pref')
                and statement[1] == ('char', '(') and statement[2][0] == 'string'
                and statement[3] == ('char', ',') and statement[4][0] == 'string'
                and statement[5] == ('char', ')')):
            prefs[statement[2][1]] = statement[4][1]
        statement = []
    return prefs


_UUID = re.compile(r'[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}')
# moz-extension://<UUID>, optionally followed by ^ and origin attributes, and nothing else.
_EXTENSION_ORIGIN = re.compile(r'moz-extension://(' + _UUID.pattern + r')(?:\^[^/]*)?')


def _text(value):
    """True for a non-empty string that encodes as UTF-8 (a JSON lone surrogate does not)."""
    if not isinstance(value, str) or not value:
        return False
    try:
        value.encode('utf-8')
    except UnicodeEncodeError:
        return False
    return True


def extension_names(context):
    """A function (store_path, origin) -> (Add-on ID, Add-on Name) for a store under
    <profile>/storage/default/<origin>/<kind>/<file>. A moz-extension origin's host is the
    UUID Firefox gave the add-on, kept in the extensions.webextensions.uuids pref as a JSON
    object of add-on ID to UUID (Extension.sys.mjs, UUIDMap); the name is the add-on's
    defaultLocale name in the same profile's extensions.json. Other origins, and UUIDs the
    profile's prefs.js does not map, get blanks. A store is matched only with the files in its
    own staged profile folder, and the function's used set collects the prefs.js and
    extensions.json paths that named a returned add-on."""
    found = [str(p) for p in context.get_files_found()]
    by_profile = {}
    for path in found:
        name = PurePosixPath(path.replace('\\', '/')).name
        if name not in ('prefs.js', 'extensions.json') or not os.path.isfile(path):
            continue
        key = os.path.normpath(os.path.dirname(path))
        entry = by_profile.setdefault(key, {'uuids': None, 'names': None, 'files': {}})
        entry['files'][name] = path
        try:
            # extensions.json is read strictly: a name rebuilt from undecodable bytes is not
            # reported. prefs.js is read leniently so a bad byte in an unrelated pref does
            # not lose the map; an add-on ID holding a replacement character is skipped.
            with open(path, encoding='utf-8', errors='replace' if name == 'prefs.js' else 'strict') as handle:
                text = handle.read()
            if name == 'prefs.js':
                mapping = json.loads(string_prefs(text).get('extensions.webextensions.uuids', '{}'))
                if isinstance(mapping, dict):
                    uuids, claimed = {}, {}
                    for addon, uuid in mapping.items():
                        if (_text(addon) and '\ufffd' not in addon and isinstance(uuid, str)
                                and _UUID.fullmatch(uuid)):
                            claimed.setdefault(uuid.lower(), set()).add(addon)
                    for uuid, addons in claimed.items():
                        # A UUID claimed by two add-on IDs names neither.
                        if len(addons) == 1:
                            uuids[uuid] = next(iter(addons))
                    entry['uuids'] = uuids
            else:
                document = json.loads(text)
                labels = {}
                for addon in document.get('addons', []) if isinstance(document, dict) else []:
                    if isinstance(addon, dict) and _text(addon.get('id')):
                        locale = addon.get('defaultLocale')
                        label = locale.get('name') if isinstance(locale, dict) else None
                        labels.setdefault(addon['id'], set()).add(label if _text(label) else '')
                # One ID can be listed once per install location (a built-in add-on and its
                # profile update); entries that disagree on the name give no name.
                entry['names'] = {addon: next(iter(found)) if len(found) == 1 else ''
                                  for addon, found in labels.items()}
        except (OSError, ValueError, TypeError, AttributeError, RecursionError):
            logfunc(f'Firefox add-on names: could not read {name} in a profile')

    def resolve(store_path, origin):
        match = _EXTENSION_ORIGIN.fullmatch(origin) if isinstance(origin, str) else None
        if not match:
            return '', ''
        uuid = match.group(1).lower()
        profile = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(store_path)))))
        entry = by_profile.get(os.path.normpath(profile)) or {}
        addon = (entry.get('uuids') or {}).get(uuid)
        if not addon:
            return '', ''
        resolve.used.add(entry['files']['prefs.js'])
        name = (entry.get('names') or {}).get(addon, '')
        if name:
            resolve.used.add(entry['files']['extensions.json'])
        return addon, name
    resolve.used = set()
    return resolve
