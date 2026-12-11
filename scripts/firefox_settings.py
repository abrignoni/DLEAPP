"""Firefox permission and extension inventory readers.

Author: @AlexisBrignoni, Codex. Public tests use independently authored data only.
"""

import json
import os
from pathlib import PurePosixPath

from scripts.firefox import columns, optional, timestamp
from scripts.ilapfuncs import logfunc
from scripts.macos_plists import canonical_relative, unique_sources, user_from_path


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


def string_prefs(text):
    """{name: value} for every user_pref("name", "string value"); line in a prefs.js text,
    the form Firefox writes (Preferences.cpp, StrEscape and the user_pref line). Prefs with a
    number or boolean value are left out. A later line for the same name wins."""
    prefs, i = {}, 0
    marker = 'user_pref('
    while True:
        i = text.find(marker, i)
        if i < 0:
            return prefs
        j = i + len(marker)
        while j < len(text) and text[j] in ' \t\r\n':
            j += 1
        if j >= len(text) or text[j] not in '"\'':
            i = j
            continue
        name, j = _pref_string(text, j)
        while j < len(text) and text[j] in ' \t\r\n':
            j += 1
        if name is None or text[j:j + 1] != ',':
            i = j
            continue
        j += 1
        while j < len(text) and text[j] in ' \t\r\n':
            j += 1
        if j < len(text) and text[j] in '"\'':
            value, j = _pref_string(text, j)
            if value is not None:
                prefs[name] = value
        i = j


def _profile_key(context, folder):
    return canonical_relative(str(context.get_relative_path(folder)).replace('\\', '/'))


def extension_names(context):
    """A function (store_path, origin) -> (Add-on ID, Add-on Name) for a store under
    <profile>/storage/default/<origin>/<kind>/<file>. A moz-extension origin's host is the
    UUID Firefox gave the add-on, kept in the extensions.webextensions.uuids pref as a JSON
    object of add-on ID to UUID (Extension.sys.mjs, UUIDMap); the name is the add-on's
    defaultLocale name in the same profile's extensions.json. Other origins, and UUIDs the
    profile's prefs.js does not map, get blanks."""
    found = [str(p) for p in context.get_files_found()]
    by_profile = {}
    for path in found:
        name = PurePosixPath(path.replace('\\', '/')).name
        if name not in ('prefs.js', 'extensions.json') or not os.path.isfile(path):
            continue
        key = _profile_key(context, os.path.dirname(path))
        entry = by_profile.setdefault(key, {'uuids': None, 'names': None})
        try:
            with open(path, encoding='utf-8', errors='replace') as handle:
                text = handle.read()
            if name == 'prefs.js':
                mapping = json.loads(string_prefs(text).get('extensions.webextensions.uuids', '{}'))
                if isinstance(mapping, dict):
                    entry['uuids'] = {str(uuid).lower(): addon for addon, uuid in mapping.items()}
            else:
                document = json.loads(text)
                names = {}
                for addon in document.get('addons', []) if isinstance(document, dict) else []:
                    if isinstance(addon, dict) and addon.get('id'):
                        locale = addon.get('defaultLocale')
                        names[addon['id']] = (locale.get('name') if isinstance(locale, dict) else '') or ''
                entry['names'] = names
        except (OSError, ValueError, TypeError, AttributeError):
            logfunc(f'Firefox add-on names: could not read {name} in a profile')

    def resolve(store_path, origin):
        if not isinstance(origin, str) or not origin.startswith('moz-extension://'):
            return '', ''
        uuid = origin[len('moz-extension://'):].split('^')[0].split('/')[0].lower()
        profile = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(store_path)))))
        entry = by_profile.get(_profile_key(context, profile)) or {}
        addon = (entry.get('uuids') or {}).get(uuid)
        if not addon:
            return '', ''
        return addon, (entry.get('names') or {}).get(addon, '')
    return resolve
