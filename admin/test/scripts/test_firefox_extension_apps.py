"""Firefox OneTab, Tab Session Manager and Obsidian Web Clipper cases; every profile, pref file,
database and value is built by hand for the test."""

import json
import os
import pathlib
import sqlite3
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts import firefox_indexeddb  # pylint: disable=wrong-import-position
from scripts.artifacts import firefoxExtensionApps as apps  # pylint: disable=wrong-import-position
from scripts.vendor.ccl import ccl_simplesnappy  # pylint: disable=wrong-import-position

BASE = 0xFFFF0000
ONETAB_UUID = '11111111-2222-4333-8444-555555555555'
DECOY_UUID = '66666666-7777-4888-8999-aaaaaaaaaaaa'
TSM_UUID = '22222222-3333-4444-8555-666666666666'
CLIPPER_UUID = '33333333-4444-4555-8666-777777777777'
MS = 1796946425682


def pair(tag, data=0):
    return struct.pack('<Q', (tag << 32) | data)


def latin1(text):
    raw = text.encode('latin-1')
    return pair(BASE + 4, len(raw) | (1 << 31)) + raw + b'\x00' * ((-len(raw)) & 7)


def clone(value):
    """A structured-clone body for str, int (as a double), list and dict values."""
    if isinstance(value, str):
        return latin1(value)
    if isinstance(value, bool):
        return pair(BASE + 2, int(value))
    if isinstance(value, (int, float)):
        return struct.pack('<d', float(value))
    if isinstance(value, list):
        body = b''.join(pair(BASE + 3, i) + clone(v) for i, v in enumerate(value))
        return pair(BASE + 7, len(value)) + body + pair(BASE + 0x13)
    body = b''.join(latin1(k) + clone(v) for k, v in value.items())
    return pair(BASE + 8) + body + pair(BASE + 0x13)


def buffer(value):
    return pair(0xFFF10000, 2) + clone(value)


def snappy_literals(data):
    out, size = bytearray(), len(data)
    while True:
        byte = size & 0x7F
        size >>= 7
        out.append(byte | (0x80 if size else 0))
        if not size:
            break
    for start in range(0, len(data), 60):
        chunk = data[start:start + 60]
        out.append((len(chunk) - 1) << 2)
        out += chunk
    return bytes(out)


def framed(data):
    """A Snappy framed stream of one uncompressed chunk, with the CRC the vendored reader checks in Mozilla mode."""
    crc = ccl_simplesnappy.crc32c(data, xor_value=0)
    crc = ((((crc >> 15) | (crc << 17)) & 0xFFFFFFFF) + 0xA282EAD8) % 0x100000000
    body = struct.pack('<I', crc) + data
    return b'\xff\x06\x00\x00sNaPpY' + bytes([1]) + struct.pack('<I', len(body))[:3] + body


def text_key(text):
    return b'\x30' + bytes(b + 1 for b in text.encode('ascii'))


def pref_line(name, value):
    return 'user_pref("{}", "{}");\n'.format(name, value.replace('\\', '\\\\').replace('"', '\\"'))


class Context:
    def __init__(self, root):
        self.root = root

    def get_files_found(self):
        return [str(p) for p in self.root.rglob('*') if p.is_file()]

    def get_relative_path(self, path):
        return str(pathlib.Path(path).relative_to(self.root))


class ExtensionAppsTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.directory.name)

    def tearDown(self):
        self.directory.cleanup()

    def profile(self, name, uuids):
        folder = self.root/'Users'/'kd'/'AppData'/'Roaming'/'Mozilla'/'Firefox'/'Profiles'/name
        folder.mkdir(parents=True)
        (folder/'prefs.js').write_text(pref_line('extensions.webextensions.uuids', json.dumps(uuids)),
                                       encoding='utf-8')
        (folder/'extensions.json').write_text(json.dumps({'addons': [
            {'id': addon, 'defaultLocale': {'name': addon}} for addon in uuids]}), encoding='utf-8')
        return folder

    def database(self, profile, origin_folder, origin, name, store, records):
        path = profile/'storage'/'default'/origin_folder/'idb'/f'{len(name)}{name}.sqlite'
        path.parent.mkdir(parents=True)
        db = sqlite3.connect(path)
        db.executescript('''CREATE TABLE database(name TEXT, origin TEXT, version INTEGER);
            CREATE TABLE object_store(id INTEGER PRIMARY KEY, auto_increment INTEGER, name TEXT, key_path TEXT);
            CREATE TABLE object_data(object_store_id INTEGER, key BLOB, index_data_values BLOB,
                file_ids TEXT, data BLOB);''')
        db.execute('INSERT INTO database VALUES(?, ?, 1)', (name, origin))
        db.execute('INSERT INTO object_store VALUES(1, 0, ?, NULL)', (store,))
        for key, file_ids, data in records:
            db.execute('INSERT INTO object_data VALUES(1, ?, NULL, ?, ?)', (text_key(key), file_ids, data))
        db.commit()
        db.close()
        return path

    def onetab(self, profile, uuid, titles):
        records = [('g1', None, snappy_literals(buffer({'type': 'group', 'groupType': 'window', 'createDate': MS})))]
        records += [(f't{i}', None, snappy_literals(buffer(
            {'type': 'tab', 'title': title, 'url': f'http://kd-{i}.test/', 'createDate': MS, 'modifyDate': MS,
             'parentIds': ['g1']}))) for i, title in enumerate(titles)]
        self.database(profile, f'moz-extension+++{uuid}', f'moz-extension://{uuid}', 'onetab', 'item', records)

    def run_artifact(self, function):
        with patch.object(apps, 'logfunc') as log, patch.object(firefox_indexeddb, 'logfunc'):
            headers, rows, sources = function.__wrapped__(Context(self.root))
        return headers, rows, sources, log

    def test_onetab_rows_add_per_profile_and_a_decoy_adds_nothing(self):
        first = self.profile('a.default', {'extension@one-tab.com': ONETAB_UUID, 'decoy@kd.test': DECOY_UUID})
        second = self.profile('b.default', {'extension@one-tab.com': ONETAB_UUID})
        self.onetab(first, ONETAB_UUID, ['one', 'two'])
        self.onetab(first, DECOY_UUID, ['decoy'])
        self.onetab(second, ONETAB_UUID, ['three', 'four', 'five'])
        headers, rows, sources, _ = self.run_artifact(apps.firefoxOneTabSavedTabs)
        self.assertEqual(len(headers), len(rows[0]))
        self.assertEqual(sorted((row[3], row[9]) for row in rows),
                         [('five', 'b.default'), ('four', 'b.default'), ('one', 'a.default'),
                          ('three', 'b.default'), ('two', 'a.default')])
        self.assertTrue(all(row[6] == 'window' and row[5] == 'g1' and row[2] != '' for row in rows))
        self.assertNotIn('decoy', [row[3] for row in rows])
        self.assertEqual(sum('onetab.sqlite' in line for line in sources.split('\n')), 2)
        self.assertTrue(any(line.endswith('prefs.js') for line in sources.split('\n')))

    def test_only_the_matching_database_is_decoded(self):
        profile = self.profile('a.default', {'extension@one-tab.com': ONETAB_UUID, 'decoy@kd.test': DECOY_UUID})
        self.onetab(profile, ONETAB_UUID, ['one', 'two'])
        self.onetab(profile, DECOY_UUID, ['decoy', 'decoy'])
        with patch.object(firefox_indexeddb, 'clone_value', wraps=firefox_indexeddb.clone_value) as cloned:
            _, rows, _, _ = self.run_artifact(apps.firefoxOneTabSavedTabs)
        self.assertEqual(len(rows), 2)
        self.assertEqual(cloned.call_count, 3)

    def test_unmapped_origin_gives_no_rows(self):
        profile = self.profile('a.default', {})
        self.onetab(profile, ONETAB_UUID, ['one'])
        _, rows, _, _ = self.run_artifact(apps.firefoxOneTabSavedTabs)
        self.assertEqual(rows, [])

    def test_session_stored_in_a_file_is_read_and_a_missing_file_is_a_row(self):
        profile = self.profile('a.default', {'Tab-Session-Manager@sienori': TSM_UUID})
        session = {'name': 'big', 'date': MS, 'sessionStartTime': MS - 1000, 'tag': ['winClose'],
                   'windows': {'1': {'5': {'id': 5, 'title': 'kept', 'url': 'http://kd.test/', 'lastAccessed': MS}}}}
        path = self.database(profile, f'moz-extension+++{TSM_UUID}', f'moz-extension://{TSM_UUID}', 'sessions',
                             'sessions', [('s1', '.7', (1 << 32) | 0), ('s2', '.8', (1 << 32) | 0)])
        files = path.parent/f'{path.stem}.files'
        files.mkdir()
        (files/'7').write_bytes(framed(buffer(session)))
        _, rows, sources, _ = self.run_artifact(apps.firefoxTabSessionManagerSessions)
        self.assertEqual(len(rows), 2)
        kept = [row for row in rows if row[7] == 's1'][0]
        self.assertEqual((kept[3], kept[5], kept[6], kept[8], kept[9], kept[10]),
                         ('kept', 'big', 'winClose', '1', 5, 'Decoded'))
        missing = [row for row in rows if row[7] == 's2'][0]
        self.assertEqual(missing[10], 'Not decoded: stored in a file that is not in the extraction')
        lines = sources.split('\n')
        self.assertTrue(any(line.endswith(os.path.join(f'{path.stem}.files', '7')) for line in lines))
        self.assertFalse(any(line.endswith(os.path.join(f'{path.stem}.files', '8')) for line in lines))

    def test_obsidian_history_and_highlights_from_storage_local(self):
        profile = self.profile('a.default', {'clipper@obsidian.md': CLIPPER_UUID})
        origin = f'moz-extension://{CLIPPER_UUID}^userContextId=4294967295'
        history = [{'datetime': '2026-12-10T23:46:03.831Z', 'action': 'copyToClipboard', 'title': 'T',
                    'url': 'http://kd.test/', 'vault': '', 'path': 'Clippings'}]
        highlights = {'http://kd.test/': {'url': 'http://kd.test/', 'title': 'T', 'highlights': [
            {'id': '1796946349800_tx_0', 'content': '<p>x</p>', 'notes': []},
            {'id': '1796946350000_el_1', 'content': '<img>', 'notes': ['n']},
            {'id': 'other', 'content': 'y', 'notes': []}]}}
        self.database(profile, f'moz-extension+++{CLIPPER_UUID}^userContextId=4294967295', origin,
                      'webExtensions-storage-local', 'storage-local-data',
                      [('history', None, snappy_literals(buffer(history))),
                       ('highlights', None, snappy_literals(buffer(highlights)))])
        _, rows, _, _ = self.run_artifact(apps.firefoxObsidianClipperHistory)
        self.assertEqual([(str(row[0]), row[1], row[5], row[6]) for row in rows],
                         [('2026-12-10 23:46:03.831000+00:00', 'copyToClipboard', 'Clippings', 'Decoded')])
        _, rows, _, _ = self.run_artifact(apps.firefoxObsidianClipperHighlights)
        self.assertEqual([(str(row[0]), row[3], row[5]) for row in rows],
                         [('2026-12-10 23:45:49.800000+00:00', '<p>x</p>', '1796946349800_tx_0'),
                          ('2026-12-10 23:45:50+00:00', '<img>', '1796946350000_el_1'), ('', 'y', 'other')])


if __name__ == '__main__':
    unittest.main()
