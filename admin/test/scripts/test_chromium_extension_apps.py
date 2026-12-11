"""Pin what scripts/artifacts/chromiumExtensionApps.py reports for OneTab, Tab Session Manager,
Obsidian Web Clipper and Clipboard History Manager.

Local Extension Settings and Extension State folders are written here by the minimal LevelDB log
writer in test_chromium_extension_data.py, and the vendored ccl_leveldb reader reads them back.
The IndexedDB artifacts are given their records directly, so these tests cover the rows built from
records, not the vendored IndexedDB reader. Expected values are written out, never read back from
the code.
"""
import contextlib
import datetime
import hashlib
import importlib.util
import json
import pathlib
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts import chromiumExtensionApps as apps  # pylint: disable=wrong-import-position

_spec = importlib.util.spec_from_file_location(
    'extension_data_tests', pathlib.Path(__file__).with_name('test_chromium_extension_data.py'))
_helpers = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_helpers)
write_log = _helpers.write_log

CHROME = 'Users/kd/AppData/Local/Google/Chrome/User Data/Default'
EDGE = 'Users/kd/AppData/Local/Microsoft/Edge/User Data/Default'
WEBVIEW = 'Users/kd/AppData/Local/Packages/Example.App_abc/LocalState/EBWebView/Default'
CLIPPER = 'cnjifjpddelmedmihgijeibhnjfabmlf'
CLIPBOARD = 'ombhfdknibjljckajldielimdjcomcek'
ONETAB = 'chphlpgkkbolifaimnlloiipkdnihall'
TSM = 'iaiomicjabeggjcfkbimgmglanimpnae'
UTC = datetime.timezone.utc


def _when(*parts):
    return datetime.datetime(*parts, tzinfo=UTC)


class ExtensionAppsTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _files(self):
        return sorted(str(p) for p in self.root.rglob('*') if p.is_file())

    def _run(self, function, records=None, unsure=frozenset()):
        context = SimpleNamespace(
            get_files_found=self._files,
            get_relative_path=lambda p: pathlib.Path(p).relative_to(self.root).as_posix())
        with contextlib.ExitStack() as stack:
            log = stack.enter_context(mock.patch.object(apps, 'logfunc'))
            for target in ('scripts.chromium.browser_profiles.logfunc', 'scripts.macos_plists.logfunc',
                           'scripts.artifacts.chromiumExtensionData.logfunc'):
                stack.enter_context(mock.patch(target))
            if records is not None:
                stack.enter_context(mock.patch.object(apps, '_indexeddb_records',
                                                      lambda store, database, name, label: (records, set(unsure))))
            result = getattr(apps, function).__wrapped__(context)
        headers, rows, _source = result
        for row in rows:
            self.assertEqual(len(row), len(headers), row)
        return result, [call.args[0] for call in log.call_args_list]

    def _settings(self, profile, extension_id, operations):
        write_log(self.root / profile / 'Local Extension Settings' / extension_id, operations)

    def _indexeddb_folder(self, profile, extension_id):
        folder = self.root / profile / 'IndexedDB' / f'chrome-extension_{extension_id}_0.indexeddb.leveldb'
        folder.mkdir(parents=True)
        (folder / 'CURRENT').write_bytes(b'MANIFEST-000001\n')

    def test_time_helpers(self):
        self.assertEqual(apps._ms_time(1796131834832.0),  # pylint: disable=protected-access
                         _when(2026, 12, 1, 13, 30, 34, 832000))
        for value in (None, True, 0, -5, '1796131834832'):
            self.assertEqual(apps._ms_time(value), '')  # pylint: disable=protected-access
        self.assertEqual(apps._iso_time('2026-12-01T13:29:50.476Z'),  # pylint: disable=protected-access
                         _when(2026, 12, 1, 13, 29, 50, 476000))
        for value in ('', 'yesterday', '2026-12-01T13:29:50', None):
            self.assertEqual(apps._iso_time(value), '')  # pylint: disable=protected-access

    def test_onetab_rows(self):
        self._indexeddb_folder(CHROME, ONETAB)
        group = {'id': 'G1', 'type': 'group', 'groupType': 'window', 'createDate': 1796131834834.0,
                 'parentIds': ['root']}
        tab = {'id': 'T1', 'type': 'tab', 'title': 'Page one', 'url': 'http://example.test/1',
               'createDate': 1796131834832.0, 'modifyDate': 1796131834832.0, 'parentIds': ['G1']}
        renamed = dict(tab, title='Page one renamed', modifyDate=1796131900000.0)
        records = [(10, True, 'G1', group), (11, True, 'T1', tab), (12, True, 'T1', dict(tab)),
                   (13, True, 'T1', renamed), (14, True, 'T2', dict(tab, id='T2', url='http://example.test/2')),
                   (15, False, 'T2', None), (16, False, 'root', None)]
        (headers, rows, _source), _log = self._run('chromiumOneTabSavedTabs', records)
        self.assertEqual(headers[7:10], ('Record', ('Sequence', 'number'), 'Item ID'))
        self.assertEqual([(r[2], r[7], r[8], r[9]) for r in rows], [
            ('Page one', 'Earlier value', 12, 'T1'),
            ('Page one renamed', 'Current value', 13, 'T1'),
            ('Page one', 'Earlier value', 14, 'T2'),
            ('', 'Deletion', 15, 'T2'),
        ])
        self.assertEqual(rows[1][:2], (_when(2026, 12, 1, 13, 30, 34, 832000), _when(2026, 12, 1, 13, 31, 40)))
        self.assertEqual(rows[0][4:7], (_when(2026, 12, 1, 13, 30, 34, 834000), 'G1', 'window'))
        self.assertEqual(rows[0][10:], ('Google Chrome', 'Default', 'kd',
                                        CHROME + f'/IndexedDB/chrome-extension_{ONETAB}_0.indexeddb.leveldb'))

    def test_tab_session_manager_rows(self):
        self._indexeddb_folder(CHROME, TSM)
        tab_a = {'id': 7.0, 'title': 'A', 'url': 'http://example.test/a', 'lastAccessed': 1796131700000.5}
        tab_b = {'id': 8.0, 'title': 'B', 'url': 'http://example.test/b', 'lastAccessed': 1796131710000.0}
        temp1 = {'name': 'A', 'tag': ['temp'], 'date': 1796131701000.0, 'sessionStartTime': 1796131600000.0,
                 'windows': {3.0: {7.0: tab_a}}}
        temp2 = dict(temp1, name='B', date=1796131711000.0, windows={3.0: {7.0: tab_a, 8.0: tab_b}})
        empty = {'name': 'nothing', 'tag': ['winClose'], 'date': 1796131720000.0, 'windows': {}}
        records = [(20, True, 'S1', temp1), (21, True, 'S1', temp2), (22, True, 'S2', empty),
                   (23, False, 'S2', None)]
        (headers, rows, _source), _log = self._run('chromiumTabSessionManagerSessions', records)
        self.assertEqual(headers[3:10], ('Tab Title', 'Tab URL', 'Session Name', 'Tags', 'Session ID', 'Window ID',
                                         'Tab ID'))
        self.assertEqual([(r[3], r[5], r[6], r[7], r[8], r[9], r[10], r[11]) for r in rows], [
            ('A', 'A', 'temp', 'S1', 3, 7, 'Earlier value', 20),
            ('A', 'B', 'temp', 'S1', 3, 7, 'Current value', 21),
            ('B', 'B', 'temp', 'S1', 3, 8, 'Current value', 21),
            ('', 'nothing', 'winClose', 'S2', '', '', 'Earlier value', 22),
            ('', '', '', 'S2', '', '', 'Deletion', 23),
        ])
        self.assertEqual(rows[2][:3], (_when(2026, 12, 1, 13, 28, 31), _when(2026, 12, 1, 13, 28, 30),
                                       _when(2026, 12, 1, 13, 26, 40)))

    def test_clipper_history_keeps_dropped_and_deleted_entries(self):
        first = {'action': 'copyToClipboard', 'datetime': '2026-12-01T13:29:50.476Z', 'path': 'Clippings',
                 'title': 'Orchard', 'url': 'http://example.test/o', 'vault': ''}
        second = dict(first, action='saveFile', datetime='2026-12-01T13:40:00.000Z', url='http://example.test/q')
        self._settings(CHROME, CLIPPER, [(b'history', json.dumps([first]).encode()),
                                         (b'history', json.dumps([second, first]).encode()),
                                         (b'history', json.dumps([second]).encode())])
        (_headers, rows, _source), _log = self._run('chromiumObsidianClipperHistory')
        self.assertEqual([(r[0], r[1], r[3], r[6], r[7]) for r in rows], [
            (_when(2026, 12, 1, 13, 29, 50, 476000), 'copyToClipboard', 'http://example.test/o', 'No', 1),
            (_when(2026, 12, 1, 13, 40), 'saveFile', 'http://example.test/q', 'Yes', 2),
        ])
        self._settings(EDGE, CLIPPER, [(b'history', json.dumps([first]).encode()), (b'history', None)])
        (_headers, rows, _source), _log = self._run('chromiumObsidianClipperHistory')
        edge = [r for r in rows if r[8] == 'Microsoft Edge']
        self.assertEqual([r[6] for r in edge], ["No (the key's newest record is a deletion)"])

    def test_clipper_highlights(self):
        page = {'url': 'http://example.test/o', 'title': 'Orchard', 'highlights': [
            {'id': '1796131768078_tx_0', 'content': '<p>sentence</p>', 'notes': ['n1', 'n2']},
            {'id': '1796131768500_el_1', 'content': '<img src="a.png">', 'notes': []},
            {'id': 'grp_abc', 'content': '<p>word</p>', 'notes': []}]}
        later = dict(page, highlights=page['highlights'][:2])
        self._settings(CHROME, CLIPPER, [(b'highlights', json.dumps({page['url']: page}).encode()),
                                         (b'highlights', json.dumps({page['url']: later}).encode())])
        (headers, rows, _source), _log = self._run('chromiumObsidianClipperHighlights')
        self.assertEqual(headers[3], 'Highlighted Content (HTML as stored)')
        self.assertEqual([(r[0], r[3], r[4], r[5], r[6]) for r in rows], [
            (_when(2026, 12, 1, 13, 29, 28, 78000), '<p>sentence</p>', 'n1 | n2', 'Yes', '1796131768078_tx_0'),
            (_when(2026, 12, 1, 13, 29, 28, 500000), '<img src="a.png">', '', 'Yes', '1796131768500_el_1'),
            ('', '<p>word</p>', '', 'No', 'grp_abc'),
        ])

    def test_clipboard_entries_are_double_encoded(self):
        entry = {'id': 'abc', 'createdAt': 1796131698905, 'copiedAt': 1796131698905, 'content': 'copied text'}
        later = dict(entry, copiedAt=1796131800000)
        encode = lambda value: json.dumps(json.dumps(value)).encode()  # noqa: E731
        self._settings(CHROME, CLIPBOARD, [(b'entryIdSetentries', encode([entry])),
                                           (b'entryIdSetentries', encode([later])),
                                           (b'clipboardSnapshot', encode({'content': 'x'}))])
        (_headers, rows, _source), _log = self._run('chromiumClipboardHistoryEntries')
        self.assertEqual([(r[0], r[1], r[2], r[3], r[4], r[5]) for r in rows], [
            (_when(2026, 12, 1, 13, 28, 18, 905000), _when(2026, 12, 1, 13, 28, 18, 905000), 'copied text',
             'No', 'abc', 1),
            (_when(2026, 12, 1, 13, 30), _when(2026, 12, 1, 13, 28, 18, 905000), 'copied text', 'Yes', 'abc', 2),
        ])

    def test_paste_menu_texts_survive_the_deletion(self):
        def menu(*texts, bad=None):
            items = [{'string_uid': 'paste', 'title': 'Paste from Clipboard History IO'},
                     {'string_uid': 'paste/all', 'parent_uid': 'paste', 'title': 'All'}]
            for text in texts:
                uid = bad if bad else hashlib.sha256(text.encode()).hexdigest()
                items.append({'string_uid': f'paste/all/{uid}', 'parent_uid': 'paste/all', 'title': text})
            return json.dumps(items).encode()
        key = f'{CLIPBOARD}.context_menus'.encode()
        write_log(self.root / CHROME / 'Extension State', [
            (key, menu('first')), (key, menu('second', 'first')), (b'other.context_menus', menu('x')),
            (key, None)])
        write_log(self.root / EDGE / 'Extension State', [(key, menu('typed', bad='f' * 64))])
        write_log(self.root / WEBVIEW / 'Extension State', [(key, menu('webview'))])
        (_headers, rows, _source), _log = self._run('chromiumClipboardHistoryPasteMenu')
        self.assertEqual([(r[0], r[1], r[3], r[4], r[5], r[6], r[7], r[8]) for r in rows], [
            ('first', 'all', 'Yes', 2, 1, 2, "No (the key's newest record is a deletion)", 'Google Chrome'),
            ('second', 'all', 'Yes', 1, 2, 2, "No (the key's newest record is a deletion)", 'Google Chrome'),
            ('typed', 'all', 'No', 1, 1, 1, 'Yes', 'Microsoft Edge'),
        ])
        self.assertEqual(rows[0][2], hashlib.sha256(b'first').hexdigest())


    def test_review_fixes(self):
        # A tab version takes the group version written at or before it.
        self._indexeddb_folder(CHROME, ONETAB)
        group = {'id': 'G1', 'type': 'group', 'groupType': 'window', 'createDate': 1.0}
        tab = {'id': 'T1', 'type': 'tab', 'title': 't', 'url': 'u', 'parentIds': ['G1']}
        records = [(1, True, 'G1', group), (2, True, 'T1', tab), (3, True, 'G1', dict(group, groupType='folder')),
                   (4, True, 'T1', dict(tab, title='t2'))]
        (_headers, rows, _source), _log = self._run('chromiumOneTabSavedTabs', records)
        self.assertEqual([(r[2], r[6]) for r in rows], [('t', 'window'), ('t2', 'folder')])
        # A highlight whose notes changed is a second row, and only the new notes are current.
        page = {'url': 'u', 'title': 'p', 'highlights': [{'id': '1796131768078_tx_0', 'content': 'c', 'notes': []}]}
        noted = dict(page, highlights=[dict(page['highlights'][0], notes=['n'])])
        self._settings(CHROME, CLIPPER, [(b'highlights', json.dumps({'u': page}).encode()),
                                         (b'highlights', json.dumps({'u': noted}).encode())])
        (_headers, rows, _source), _log = self._run('chromiumObsidianClipperHighlights')
        self.assertEqual([(r[4], r[5]) for r in rows], [('', 'No'), ('n', 'Yes')])
        # A newest value that does not decode, or is JSON null, makes membership unknown.
        entry = {'action': 'saveFile', 'datetime': '2026-12-01T13:40:00.000Z', 'url': 'u'}
        for newest in (b'not json', b'null'):
            self._settings(EDGE, CLIPPER, [(b'history', json.dumps([entry]).encode()), (b'history', newest)])
            (_headers, rows, _source), _log = self._run('chromiumObsidianClipperHistory')
            self.assertEqual([r[6] for r in rows if r[8] == 'Microsoft Edge'],
                             ["Unknown (the key's newest value does not decode)"])
            for path in (self.root / EDGE / 'Local Extension Settings' / CLIPPER).iterdir():
                path.unlink()
        # A title with a lone surrogate does not stop the artifact.
        key = f'{CLIPBOARD}.context_menus'.encode()
        items = [{'string_uid': 'paste/all/' + 'a' * 64, 'title': 'ok'},
                 {'string_uid': 'paste/all/' + 'b' * 64, 'title': '\\ud800x'}]
        raw = json.dumps(items).replace('\\\\ud800', '\\ud800').encode()
        write_log(self.root / CHROME / 'Extension State', [(key, raw)])
        (_headers, rows, _source), _log = self._run('chromiumClipboardHistoryPasteMenu')
        self.assertEqual([(r[0], r[3]) for r in rows],
                         [('ok', 'No'), ('\\ud800x', 'Unknown (the title does not encode as UTF-8)')])


    def test_second_review_fixes(self):
        # A key with a version the reader could not decode does not show Current value.
        self._indexeddb_folder(CHROME, TSM)
        session = {'name': 'A', 'tag': ['temp'], 'date': 1.0, 'windows': {3.0: {7.0: {'id': 7.0, 'url': 'u'}}}}
        (_headers, rows, _source), _log = self._run('chromiumTabSessionManagerSessions',
                                                    [(5, True, 'S1', session)], unsure={'S1'})
        self.assertEqual(rows[0][10], 'Unknown (a version of this key did not decode)')
        # Only the named database's store is read.
        class _Db:
            def __init__(self, name, dbid_no):
                self.name, self.dbid_no = name, dbid_no
        fake = mock.MagicMock()
        fake.global_metadata.db_ids = [_Db('other', 1), _Db('sessions', 2)]
        fake.get_database_metadata.return_value = 1
        fake.get_object_store_metadata.return_value = 'sessions'
        fake.iterate_records.return_value = []
        store = SimpleNamespace(path='p', relative='r')
        with mock.patch.object(apps.idb, 'IndexedDb', return_value=fake):
            self.assertEqual(apps._indexeddb_records(store, 'sessions', 'sessions', 'l'),  # pylint: disable=protected-access
                             ([], set()))
        self.assertEqual([c.args[0] for c in fake.iterate_records.call_args_list], [2])
        # A title with a lone surrogate in the newest menu is still found there.
        key = f'{CLIPBOARD}.context_menus'.encode()
        raw = json.dumps([{'string_uid': 'paste/all/' + 'b' * 64, 'title': '\\ud800x'}]).replace(
            '\\\\ud800', '\\ud800').encode()
        write_log(self.root / CHROME / 'Extension State', [(key, raw)])
        (_headers, rows, _source), _log = self._run('chromiumClipboardHistoryPasteMenu')
        self.assertEqual([(r[0], r[7]) for r in rows], [('\\ud800x', 'Yes')])


    def test_third_review_fixes(self):
        # A time that parses but overflows on conversion to UTC is blank, not fatal.
        self.assertEqual(apps._iso_time('0001-01-01T00:00:00+01:00'), '')  # pylint: disable=protected-access
        # A page whose highlights field is not a list is skipped, and an older good value still gives rows.
        good = {'u': {'url': 'u', 'title': 'p', 'highlights': [{'id': 'x', 'content': 'c', 'notes': []}]}}
        bad = {'u': {'url': 'u', 'title': 'p', 'highlights': 5}}
        self._settings(CHROME, CLIPPER, [(b'highlights', json.dumps(good).encode()),
                                         (b'highlights', json.dumps(bad).encode())])
        (_headers, rows, _source), _log = self._run('chromiumObsidianClipperHighlights')
        self.assertEqual([(r[3], r[5]) for r in rows], [('c', "Unknown (the key's newest value does not decode)")])
        # One text twice in one stored menu counts as one version.
        uid = hashlib.sha256(b'dup').hexdigest()
        item = {'string_uid': f'paste/all/{uid}', 'title': 'dup'}
        write_log(self.root / CHROME / 'Extension State',
                  [(f'{CLIPBOARD}.context_menus'.encode(), json.dumps([item, item]).encode())])
        (_headers, rows, _source), _log = self._run('chromiumClipboardHistoryPasteMenu')
        self.assertEqual([(r[0], r[4]) for r in rows], [('dup', 1)])


    def test_fourth_review_fixes(self):
        # An unchanged tab written again after its group changed keeps both group pairings.
        self._indexeddb_folder(CHROME, ONETAB)
        group = {'id': 'G1', 'type': 'group', 'groupType': 'window', 'createDate': 1.0}
        tab = {'id': 'T1', 'type': 'tab', 'title': 't', 'url': 'u', 'parentIds': ['G1']}
        records = [(1, True, 'G1', group), (2, True, 'T1', tab), (3, True, 'G1', dict(group, groupType='folder')),
                   (4, True, 'T1', dict(tab)), (5, True, 'T1', dict(tab))]
        (_headers, rows, _source), _log = self._run('chromiumOneTabSavedTabs', records)
        self.assertEqual([(r[6], r[7], r[8]) for r in rows], [('window', 'Earlier value', 2),
                                                              ('folder', 'Current value', 5)])
        # A highlight id that is a list does not stop the artifact.
        page = {'u': {'url': 'u', 'title': 'p', 'highlights': [{'id': [1], 'content': 'c', 'notes': []},
                                                               {'id': 'ok', 'content': 'd', 'notes': []}]}}
        self._settings(CHROME, CLIPPER, [(b'highlights', json.dumps(page).encode())])
        (_headers, rows, _source), _log = self._run('chromiumObsidianClipperHighlights')
        self.assertEqual([(r[3], r[5], r[6]) for r in rows], [('c', 'Yes', '[1]'), ('d', 'Yes', 'ok')])


    def test_parent_id_of_another_shape(self):
        self._indexeddb_folder(CHROME, ONETAB)
        tab = {'id': 'T1', 'type': 'tab', 'title': 't', 'url': 'u', 'parentIds': [{'x': 1}]}
        (_headers, rows, _source), log = self._run('chromiumOneTabSavedTabs', [(1, True, 'T1', tab)])
        self.assertEqual([(r[2], r[5], r[6]) for r in rows], [('t', '{"x": 1}', '')])
        self.assertTrue(any('parent id that is not text' in line for line in log))


    def test_page_title_change_is_a_new_row(self):
        item = {'id': 'x', 'content': 'c', 'notes': []}
        first = {'u': {'url': 'u', 'title': 'Old title', 'highlights': [item]}}
        second = {'u': {'url': 'u', 'title': 'New title', 'highlights': [item]}}
        self._settings(CHROME, CLIPPER, [(b'highlights', json.dumps(first).encode()),
                                         (b'highlights', json.dumps(second).encode())])
        (_headers, rows, _source), _log = self._run('chromiumObsidianClipperHighlights')
        self.assertEqual([(r[2], r[5]) for r in rows], [('Old title', 'No'), ('New title', 'Yes')])


    def test_sessions_sort_by_first_write(self):
        self._indexeddb_folder(CHROME, TSM)
        a = {'name': 'A', 'tag': ['temp'], 'date': 1.0, 'windows': {}}
        b = {'name': 'B', 'tag': ['winClose'], 'date': 2.0, 'windows': {}}
        records = [(20, True, 'SA', a), (21, True, 'SB', b), (22, True, 'SA', dict(a))]
        (_headers, rows, _source), _log = self._run('chromiumTabSessionManagerSessions', records)
        self.assertEqual([(r[7], r[11]) for r in rows], [('SA', 22), ('SB', 21)])


    def test_copied_text_with_a_lone_surrogate_is_shown_escaped(self):
        entry_json = '[{"id": "e", "createdAt": 1, "copiedAt": 1, "content": "a\\ud800b"}]'
        self._settings(CHROME, CLIPBOARD, [(b'entryIdSetentries', json.dumps(entry_json).encode())])
        (_headers, rows, _source), _log = self._run('chromiumClipboardHistoryEntries')
        self.assertEqual([(r[2], r[3]) for r in rows], [('a\\ud800b', 'Yes')])
        rows[0][2].encode('utf-8')


    def test_ninth_review_fixes(self):
        self._indexeddb_folder(CHROME, ONETAB)
        group = {'id': 'G1', 'type': 'group', 'groupType': 'window', 'createDate': 1.0}
        tab = {'id': 'T1', 'type': 'tab', 'title': 'a\ud800b', 'url': 'u', 'parentIds': ['G1']}
        (_headers, rows, _source), _log = self._run('chromiumOneTabSavedTabs',
                                                    [(1, True, 'G1', group), (2, True, 'T1', tab)], unsure={'G1'})
        self.assertEqual([(r[2], r[4], r[5], r[6]) for r in rows], [('a\\ud800b', '', 'G1', '')])


    def test_tenth_review_fixes(self):
        self._indexeddb_folder(CHROME, ONETAB)
        group = {'id': '123', 'type': 'group', 'groupType': 'window', 'createDate': 1.0}
        tab = {'id': 'T1', 'type': 'tab', 'title': 't', 'url': 'u', 'parentIds': [123]}
        records = [(1, True, '123', group), (2, True, 'T1', tab), (3, True, 'a\ud800', tab), (4, False, 'a\ud800', None)]
        (_headers, rows, _source), _log = self._run('chromiumOneTabSavedTabs', records)
        self.assertEqual([(r[5], r[6], r[7], r[9]) for r in rows],
                         [('123', '', 'Current value', 'T1'), ('123', '', 'Earlier value', 'a\\ud800'),
                          ('', '', 'Deletion', 'a\\ud800')])


    def test_entry_id_with_a_lone_surrogate_is_shown_escaped(self):
        raw = json.dumps([{'string_uid': 'paste/cloud/X', 'title': 't'}]).replace('/X', '/\\ud800').encode()
        write_log(self.root / CHROME / 'Extension State', [(f'{CLIPBOARD}.context_menus'.encode(), raw)])
        (_headers, rows, _source), _log = self._run('chromiumClipboardHistoryPasteMenu')
        self.assertEqual([(r[1], r[2], r[3]) for r in rows], [('cloud', '\\ud800', 'No')])


    def test_twelfth_review_fixes(self):
        # Maps mixing number and text keys compare without stopping the artifact.
        self._indexeddb_folder(CHROME, TSM)
        session = {'name': 'A', 'tag': ['temp'], 'date': 1.0, 'windows': {3.0: {7.0: {'id': 7.0, 'url': 'u'}},
                                                                         'note': 'x'}}
        (_headers, rows, _source), _log = self._run('chromiumTabSessionManagerSessions',
                                                    [(1, True, 'S1', session), (2, True, 'S1', dict(session))])
        self.assertEqual([(r[4], r[10], r[11]) for r in rows], [('u', 'Current value', 2)])
        # A deletion before the item's first tab write is not reported as a tab deletion.
        self._indexeddb_folder(CHROME, ONETAB)
        tab = {'id': 'T1', 'type': 'tab', 'title': 't', 'url': 'u', 'parentIds': ['G1']}
        (_headers, rows, _source), _log = self._run('chromiumOneTabSavedTabs',
                                                    [(1, False, 'T1', None), (2, True, 'T1', tab)])
        self.assertEqual([(r[7], r[8]) for r in rows], [('Current value', 2)])



class EdgeStoreIdTest(unittest.TestCase):
    def test_folder_selectors_take_both_store_ids(self):
        # pylint: disable=protected-access
        onetab = apps._indexeddb_folder((apps._ONETAB, apps._ONETAB_EDGE), 'OneTab IndexedDB')
        self.assertTrue(onetab(f'IndexedDB/chrome-extension_{apps._ONETAB}_0.indexeddb.leveldb'))
        self.assertTrue(onetab('IndexedDB/chrome-extension_hoimpamkkoehapgenciaoajfkfkpgfop_0.indexeddb.leveldb'))
        self.assertFalse(onetab('IndexedDB/chrome-extension_hoimpamkkoehapgenciaoajfkfkpgfo_0.indexeddb.leveldb'))
        clipper = apps._settings_folder((apps._OBSIDIAN_CLIPPER, apps._OBSIDIAN_CLIPPER_EDGE), 'x')
        self.assertTrue(clipper('Local Extension Settings/eigdjhmgnaaeaonimdklocfekkaanfme'))
        self.assertTrue(clipper(f'Local Extension Settings/{apps._OBSIDIAN_CLIPPER}'))
        self.assertFalse(clipper('Local Extension Settings/eigdjhmgnaaeaonimdklocfekkaanfm'))
        single = apps._settings_folder(apps._CLIPBOARD_HISTORY, 'x')
        self.assertTrue(single(f'Local Extension Settings/{apps._CLIPBOARD_HISTORY}'))
        self.assertEqual(single.folder_label, 'x')


if __name__ == '__main__':
    unittest.main()
