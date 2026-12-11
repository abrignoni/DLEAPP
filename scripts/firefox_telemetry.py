"""Firefox add-on traces in the local telemetry archive and in the toolbar layout pref.

Archived pings are datareporting/archived/YYYY-MM/<creation ms>.<ping id>.<type>.jsonlz4
(or .json), each one ping as JSON, compressed as mozLz4. The toolbar layout is the
browser.uiCustomization.state pref in prefs.js. Sources are cited in the artifact notes.
"""

import datetime
import json
import os
import re
from pathlib import PurePosixPath
from urllib.parse import unquote

from scripts.firefox_session import MOZLZ4_MAGIC, mozlz4_decompress
from scripts.firefox_settings import string_prefs
from scripts.ilapfuncs import logfunc
from scripts.macos_plists import unique_sources, user_from_path

_PING_FILE = re.compile(r'(\d{1,16})\.[0-9A-Fa-f-]{36}\.([A-Za-z0-9-]+)\.json(?:lz4)?')
_EPOCH = datetime.datetime(1970, 1, 1, tzinfo=datetime.timezone.utc)
_ERRORS = (OSError, ValueError, TypeError, AttributeError, RecursionError, OverflowError)
_ACTION_SUFFIX = '-browser-action'


def _dict(value):
    return value if isinstance(value, dict) else {}


def _text(value):
    """A string that encodes as UTF-8, else ''."""
    if not isinstance(value, str):
        return ''
    try:
        value.encode('utf-8')
    except UnicodeEncodeError:
        return ''
    return value


def _flag(value):
    return str(value) if isinstance(value, bool) else ''


def _day(value):
    """A days-since-1970 count as a date; 0, which Firefox writes on failure, is blank."""
    if isinstance(value, bool) or not isinstance(value, int) or not 0 < value < 2932897:
        return ''
    return datetime.date(1970, 1, 1) + datetime.timedelta(days=value)


def _created(ping, file_ms):
    """creationDate as a UTC datetime; the file name carries the same instant in ms."""
    value = ping.get('creationDate')
    if isinstance(value, str):
        try:
            parsed = datetime.datetime.fromisoformat(value.replace('Z', '+00:00'))
            if parsed.tzinfo is not None:
                return parsed.astimezone(datetime.timezone.utc)
        except ValueError:
            pass
    return _EPOCH + datetime.timedelta(milliseconds=file_ms)


def _place(context, path):
    """(relative path, parts, user) for a file under a profile."""
    relative = context.get_relative_path(path)
    parts = str(relative).replace('\\', '/').split('/')
    user = user_from_path(relative)
    if not user and 'home' in parts and parts.index('home') + 1 < len(parts):
        user = parts[parts.index('home') + 1]
    return relative, parts, user


def _load(path):
    with open(path, 'rb') as handle:
        data = handle.read()
    if data[:8] == MOZLZ4_MAGIC:
        data = mozlz4_decompress(data)
    value = json.loads(data.decode('utf-8'))
    if not isinstance(value, dict):
        raise ValueError('not a JSON object')
    return value


def _pings(context, label):
    """(ping, created, profile, user, path) for every archived ping file that reads."""
    found = []
    for path in context.get_files_found():
        posix = PurePosixPath(str(path).replace('\\', '/'))
        if (_PING_FILE.fullmatch(posix.name) and len(posix.parts) >= 5
                and posix.parts[-3] == 'archived' and posix.parts[-4] == 'datareporting'
                and os.path.isfile(path)):
            found.append(str(path))
    paths, _ = unique_sources(context, found, label=label)
    for path in sorted(paths):
        relative, parts, user = _place(context, path)
        match = _PING_FILE.fullmatch(parts[-1])
        try:
            ping = _load(path)
            created = _created(ping, int(match.group(1)))
        except (*_ERRORS, UnicodeDecodeError) as exc:
            logfunc(f'{label}: {relative} was not read ({type(exc).__name__})')
            continue
        yield ping, created, parts[-5], user, path


def _ping_type(ping, path):
    return _text(ping.get('type')) or _PING_FILE.fullmatch(PurePosixPath(
        str(path).replace('\\', '/')).name).group(2)


def _info_addons(text):
    """{add-on ID: set of versions} from payload.info.addons, "id:version,..." with each
    value encodeURIComponent'd, so ',' and ':' inside a value are encoded."""
    found = {}
    for item in text.split(','):
        if not item:
            continue
        raw_id, _, raw_version = item.partition(':')
        try:
            addon, version = unquote(raw_id, errors='strict'), unquote(raw_version, errors='strict')
        except UnicodeDecodeError:
            addon, version = raw_id, raw_version
        if addon:
            found.setdefault(addon, set()).add(version)
    return found


def read_addons(context, label):
    """One row per add-on per archived ping that lists it."""
    rows, sources = [], set()
    for ping, created, profile, user, path in _pings(context, label):
        payload = _dict(ping.get('payload'))
        info = _dict(payload.get('info'))
        listed = _info_addons(info['addons']) if isinstance(info.get('addons'), str) else {}
        block = _dict(_dict(ping.get('environment')).get('addons'))
        environment = {addon: details for addon, details in _dict(block.get('activeAddons')).items()
                       if _text(addon) and isinstance(details, dict)}
        theme = _dict(block.get('theme'))
        themes = {theme['id']: theme} if _text(theme.get('id')) and theme['id'] not in environment else {}
        sources.add(path)
        for addon in sorted(set(listed) | set(environment) | set(themes)):
            details = environment.get(addon) or themes.get(addon) or {}
            versions = set(listed.get(addon, ()))
            if details and _text(details.get('version')):
                versions.add(details['version'])
            where = '; '.join(name for name, present in (
                ('info.addons', addon in listed), ('environment', addon in environment),
                ('environment theme', addon in themes)) if present)
            rows.append((created, _ping_type(ping, path), _text(info.get('reason')), addon,
                         '; '.join(sorted(v for v in versions if v)), _text(details.get('name')),
                         _day(details.get('installDay')), _day(details.get('updateDay')),
                         _text(details.get('type')), _flag(details.get('isSystem')),
                         _flag(details.get('foreignInstall')), where, profile, user))
    return rows, '\n'.join(sorted(sources))


def read_toolbar_changes(context, label):
    """One row per browser.ui.customized_widgets key in each archived ping."""
    rows, sources = [], set()
    for ping, created, profile, user, path in _pings(context, label):
        payload = _dict(ping.get('payload'))
        info = _dict(payload.get('info'))
        parent = _dict(_dict(payload.get('processes')).get('parent'))
        changes = _dict(_dict(parent.get('keyedScalars')).get('browser.ui.customized_widgets'))
        length = info.get('subsessionLength')
        length = length if isinstance(length, int) and not isinstance(length, bool) else ''
        sources.add(path)
        for key in sorted(k for k in changes if _text(k)):
            count = changes[key]
            parts = key.split('_', 4)
            widget, action, old, new, reason = parts if len(parts) == 5 else (key, '', '', '', '')
            rows.append((created, _ping_type(ping, path), _text(info.get('reason')), length,
                         widget, action, old, new, reason,
                         count if isinstance(count, int) and not isinstance(count, bool) else '',
                         profile, user))
    return rows, '\n'.join(sorted(sources))


def widget_id(addon):
    """The toolbar widget ID Firefox builds from an add-on ID (makeWidgetId + suffix)."""
    return re.sub(r'[^a-z0-9_-]', '_', addon.lower()) + _ACTION_SUFFIX


def _installed(path, label, relative):
    """{widget ID: set of add-on IDs that produce it} for extensions.json beside prefs.js."""
    claims = {}
    try:
        with open(path, encoding='utf-8') as handle:
            document = json.loads(handle.read())
        if not isinstance(document, dict) or not isinstance(document.get('addons'), list):
            raise ValueError('no addons list')
        for addon in document['addons']:
            if isinstance(addon, dict) and _text(addon.get('id')):
                claims.setdefault(widget_id(addon['id']), set()).add(addon['id'])
    except (*_ERRORS, UnicodeDecodeError) as exc:
        logfunc(f'{label}: {relative} was not read ({type(exc).__name__})')
        return None
    return claims


def _match(installed, widget):
    """(add-on ID, status) for a widget ID against the extensions.json claims."""
    if installed is None:
        return '', 'Not read'
    ids = installed.get(widget, set())
    if len(ids) > 1:
        return '', 'Several add-ons'
    return (next(iter(ids)), 'Yes') if ids else ('', 'No')


def read_toolbar_layout(context, label):
    """One row per add-on toolbar widget in each profile's browser.uiCustomization.state."""
    found = [str(p) for p in context.get_files_found()
             if PurePosixPath(str(p).replace('\\', '/')).name == 'prefs.js' and os.path.isfile(p)]
    paths, _ = unique_sources(context, found, label=label)
    rows, sources = [], []
    for path in sorted(paths):
        relative, parts, user = _place(context, path)
        try:
            with open(path, encoding='utf-8', errors='replace') as handle:
                state = json.loads(string_prefs(handle.read()).get('browser.uiCustomization.state', '{}'))
            if not isinstance(state, dict):
                raise ValueError('state is not a JSON object')
        except (*_ERRORS, UnicodeDecodeError) as exc:
            logfunc(f'{label}: {relative} was not read ({type(exc).__name__})')
            continue
        placed = []
        for area, widgets in sorted(_dict(state.get('placements')).items()):
            if _text(area) and isinstance(widgets, list):
                placed += [(w, area, n) for n, w in enumerate(widgets, 1)
                           if _text(w) and w.endswith(_ACTION_SUFFIX)]
        seen = state.get('seen')
        seen = {w for w in seen if _text(w) and w.endswith(_ACTION_SUFFIX)} if isinstance(seen, list) else set()
        sources.append(path)
        if not placed and not seen:
            continue
        inventory = os.path.join(os.path.dirname(path), 'extensions.json')
        installed = (_installed(inventory, label, context.get_relative_path(inventory))
                     if os.path.isfile(inventory) else None)
        if installed is not None:
            sources.append(inventory)

        entries = placed + [(w, '', '') for w in sorted(seen - {p[0] for p in placed})]
        for widget, area, position in entries:
            addon, status = _match(installed, widget)
            rows.append((widget, area, position, 'Yes' if widget in seen else 'No', status, addon,
                         parts[-2] if len(parts) >= 2 else '', user))
    return rows, '\n'.join(sources)
