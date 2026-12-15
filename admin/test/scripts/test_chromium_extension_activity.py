"""Pin what scripts/artifacts/chromiumExtensionActivity.py reports for History Trends Unlimited, Browsec VPN,
Session Buddy and Momentum.

LevelDB folders are written by the minimal log writer in test_chromium_extension_data.py and read back by
the vendored ccl_leveldb reader. The IndexedDB artifacts are given their records directly, so those tests
cover the rows built from records, not the vendored IndexedDB reader. Expected values are written out,
never read back from the code.
"""
import contextlib
import datetime
import importlib.util
import json
import pathlib
import sqlite3
import struct
import sys
import tempfile
import unittest
import warnings
import zipfile
import zlib
from types import SimpleNamespace
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts import chromiumExtensionActivity as act  # pylint: disable=wrong-import-position

_spec = importlib.util.spec_from_file_location(
    'extension_data_tests', pathlib.Path(__file__).with_name('test_chromium_extension_data.py'))
_helpers = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_helpers)
write_log = _helpers.write_log

CHROME = 'Users/kd/AppData/Local/Google/Chrome/User Data/Default'
EDGE = 'Users/kd/AppData/Local/Microsoft/Edge/User Data/Default'
HTU = 'pnmchffiealhkdloeffcdnbgdnedheme'
OTHER = 'aaaabbbbccccddddeeeeffffgggghhhh'
BROWSEC = 'omghfjlpggmjjaagoclmmobgdodcjboh'
SESSION_BUDDY = 'edacconmaakjimmfgnblocblbcdcpbko'
MOMENTUM = 'laookkfknpbbblfpciffpaejjkokdgca'
UTC = datetime.timezone.utc


def _when(*parts):
    return datetime.datetime(*parts, tzinfo=UTC)


def _j(value):
    return json.dumps(value).encode()


def _pickle_string(text):
    data = text.encode()
    return struct.pack('<i', len(data)) + data + b'\x00' * (-len(data) % 4)


def _file_info(parent, data_path, name, time=0):
    payload = struct.pack('<q', parent) + _pickle_string(data_path) + _pickle_string(name) + struct.pack('<q', time)
    return struct.pack('<I', len(payload)) + payload


def _local_storage_key(origin, key):
    return b'_' + origin.encode() + b'\x00\x01' + key.encode('latin-1')


class ExtensionActivityTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _files(self):
        return sorted(str(p) for p in self.root.rglob('*') if p.is_file())

    def _run(self, function, records=None):
        context = SimpleNamespace(
            get_files_found=self._files,
            get_relative_path=lambda p: pathlib.Path(p).relative_to(self.root).as_posix())
        with contextlib.ExitStack() as stack:
            log = stack.enter_context(mock.patch.object(act, 'logfunc'))
            stack.enter_context(mock.patch('scripts.sqlite_journal.logfunc', log))
            for target in ('scripts.chromium.browser_profiles.logfunc', 'scripts.macos_plists.logfunc',
                           'scripts.artifacts.chromiumExtensionData.logfunc', 'scripts.ilapfuncs.logfunc'):
                stack.enter_context(mock.patch(target))
            if records is not None:
                stack.enter_context(mock.patch.object(
                    act, '_indexeddb_records',
                    lambda store, database, name, label: records.get(database)))
            headers, rows, source = getattr(act, function).__wrapped__(context)
        for row in rows:
            self.assertEqual(len(row), len(headers), row)
        return headers, rows, source, [call.args[0] for call in log.call_args_list]

    def _htu(self, profile, origin_id, folder, visits, data_path='00/00000000', name='htu.db'):
        file_system = self.root / profile / 'File System'
        write_log(file_system / 'Origins', [(b'LAST_PATH', folder.encode()),
                                            (b'ORIGIN:chrome-extension_' + origin_id.encode() + b'_0',
                                             folder.encode())])
        write_log(file_system / folder / 't' / 'Paths', [
            (b'CHILD_OF:0:' + name.encode(), b'1'), (b'1', _file_info(0, data_path.replace('/', '\\'), name))])
        database = file_system / folder / 't' / pathlib.Path(data_path)
        database.parent.mkdir(parents=True, exist_ok=True)
        with contextlib.closing(sqlite3.connect(database)) as db:
            db.executescript(
                'CREATE TABLE urls(urlid INTEGER PRIMARY KEY, url TEXT, host TEXT, root_domain TEXT, title TEXT);'
                'CREATE TABLE visits(visitid INTEGER PRIMARY KEY, urlid INTEGER, visit_time TEXT, visit_date TEXT,'
                ' year INTEGER, month INTEGER, month_day INTEGER, week_day INTEGER, hour INTEGER,'
                ' transition_type TEXT);')
            for visit_id, url_id, url, visit_time in visits:
                db.execute('INSERT OR IGNORE INTO urls VALUES (?, ?, ?, ?, ?)',
                           (url_id, url, url.split('/')[2], url.split('/')[2], f'Title {url_id}'))
                db.execute('INSERT INTO visits VALUES (?, ?, ?, ?, 2026, 11, 9, 3, 22, ?)',
                           (visit_id, url_id, visit_time, '2026-12-09', 'typed'))
            db.commit()
        return database

    def test_history_trends_visits_follow_origins_and_paths(self):
        self._htu(CHROME, HTU, '000', [(1, 1, 'http://a.test/', '1796875092070.088'),
                                       (2, 1, 'http://a.test/', '1796875000000'),
                                       (3, 2, 'http://b.test/x', '1796875100000.5')])
        self._htu(EDGE, HTU, '003', [(7, 4, 'http://c.test/', '1796875200000')], data_path='00/00000005')
        # A decoy: another extension's origin holding a database of the same name.
        self._htu('Users/kd/AppData/Local/Google/Chrome/User Data/Profile 2', OTHER, '000',
                  [(9, 9, 'http://decoy.test/', '1796875300000')])
        headers, rows, source, _log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual(headers[:5], (('Visit Time', 'datetime'), 'URL', 'Title', 'Host', 'Transition'))
        self.assertEqual([(r[0], r[1], r[7], r[10]) for r in rows], [
            (_when(2026, 12, 10, 3, 56, 40), 'http://a.test/', 2, 'Google Chrome'),
            (_when(2026, 12, 10, 3, 58, 12, 70088), 'http://a.test/', 1, 'Google Chrome'),
            (_when(2026, 12, 10, 3, 58, 20, 500), 'http://b.test/x', 3, 'Google Chrome'),
            (_when(2026, 12, 10, 4, 0), 'http://c.test/', 7, 'Microsoft Edge'),
        ])
        self.assertEqual(rows[0][2:9], ('Title 1', 'a.test', 'typed', '2026-12-09', 22, 2, 1))
        self.assertEqual(rows[0][-1], f'{CHROME}/File System/000/t/00/00000000')
        self.assertEqual(rows[3][-1], f'{EDGE}/File System/003/t/00/00000005')
        self.assertNotIn('decoy', source)
        root = self.root
        self.assertEqual(source.split('\n'), [
            str(root / CHROME / 'File System' / 'Origins'), str(root / CHROME / 'File System' / '000' / 't' / 'Paths'),
            str(root / CHROME / 'File System' / '000' / 't' / '00' / '00000000'),
            str(root / EDGE / 'File System' / 'Origins'), str(root / EDGE / 'File System' / '003' / 't' / 'Paths'),
            str(root / EDGE / 'File System' / '003' / 't' / '00' / '00000005')])

    def test_history_trends_edge_store_id(self):
        # The Edge Add-ons install has its own id, so its origin differs from the Chrome Web Store one.
        self._htu(EDGE, 'ogampaomnmakdknlakdpbimlbjmphpei', '001', [(5, 3, 'http://e.test/', '1796875200000')])
        _headers, rows, source, _log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual(_headers[9], 'Extension ID')
        self.assertEqual([(r[1], r[7], r[9], r[10]) for r in rows],
                         [('http://e.test/', 5, 'ogampaomnmakdknlakdpbimlbjmphpei', 'Microsoft Edge')])
        self.assertEqual([pathlib.Path(part).parts[-2:] for part in source.split('\n')], [('File System', 'Origins'), ('t', 'Paths'), ('00', '00000000')])

    def test_momentum_edge_store_id(self):
        edge_id = 'jdoanlopeanabgejgmdncljhkdplcfed'
        folder = self.root / EDGE / 'IndexedDB' / f'chrome-extension_{edge_id}_0.indexeddb.leveldb'
        folder.mkdir(parents=True)
        (folder / 'CURRENT').write_bytes(b'MANIFEST-000001\n')
        write_log(self.root / EDGE / 'Local Storage' / 'leveldb', [
            (_local_storage_key(f'chrome-extension://{edge_id}', 'login:data'), b'\x01' + _j({'name': 'Tester'})),
        ])
        records = {'syncedDb:focus': ([(3, True, 'f1', {'focus': 'Focus text', 'forDate': '2026-12-09',
                                                        'createdDate': 1796874950877, 'completed': False})], set()),
                   'syncedDb:tasks': ([], set())}
        _headers, rows, _source, _log = self._run('chromiumMomentumEntries', records)
        self.assertEqual([r[2:4] + r[11:12] for r in rows],
                         [('Focus', 'Focus text', edge_id), ('Name', 'Tester', edge_id)])

    def test_momentum_both_store_ids_keep_their_own_newest_value(self):
        chrome_origin = f'chrome-extension://{MOMENTUM}'
        edge_origin = 'chrome-extension://jdoanlopeanabgejgmdncljhkdplcfed'
        write_log(self.root / EDGE / 'Local Storage' / 'leveldb', [
            (_local_storage_key(chrome_origin, 'login:data'), b'\x01' + _j({'name': 'Chrome store'})),
            (_local_storage_key(edge_origin, 'login:data'), b'\x01' + _j({'name': 'Edge store'})),
        ])
        folder = self.root / EDGE / 'IndexedDB' / f'chrome-extension_{MOMENTUM}_0.indexeddb.leveldb'
        folder.mkdir(parents=True)
        (folder / 'CURRENT').write_bytes(b'MANIFEST-000001\n')
        records = {'syncedDb:focus': ([], set()), 'syncedDb:tasks': ([], set())}
        _headers, rows, _source, _log = self._run('chromiumMomentumEntries', records)
        self.assertEqual(_headers[11], 'Extension ID')
        self.assertEqual(sorted((r[3], r[8], r[11]) for r in rows),
                         [('Chrome store', 'Current value', MOMENTUM),
                          ('Edge store', 'Current value', 'jdoanlopeanabgejgmdncljhkdplcfed')])

    def test_history_trends_deleted_child_and_missing_file(self):
        database = self._htu(CHROME, HTU, '000', [(1, 1, 'http://a.test/', '1796875000000')])
        write_log(self.root / CHROME / 'File System' / '000' / 't' / 'Paths', [
            (b'CHILD_OF:0:htu.db', b'1'), (b'1', _file_info(0, '00\\00000000', 'htu.db')),
            (b'CHILD_OF:0:htu.db', None)])
        _headers, rows, _source, _log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual(rows, [])
        write_log(self.root / CHROME / 'File System' / '000' / 't' / 'Paths', [
            (b'CHILD_OF:0:htu.db', b'1'), (b'1', _file_info(0, '00\\00000000', 'htu.db'))])
        database.unlink()
        _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual(rows, [])
        self.assertTrue(any('which is not in the extraction' in line for line in log))

    def test_history_trends_refuses_a_data_path_that_leaves_the_folder(self):
        self._htu(CHROME, HTU, '000', [(1, 1, 'http://a.test/', '1796875000000')])
        write_log(self.root / CHROME / 'File System' / '000' / 't' / 'Paths', [
            (b'CHILD_OF:0:htu.db', b'1'), (b'1', _file_info(0, '..\\..\\Origins\\CURRENT', 'htu.db'))])
        _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual(rows, [])
        self.assertTrue(any('not a plain relative path' in line for line in log))

    def test_history_trends_refuses_a_drive_qualified_or_rooted_data_path(self):
        self._htu(CHROME, HTU, '000', [(1, 1, 'http://a.test/', '1796875000000')])
        for data_path in ('C:\\Windows\\x.db', '\\server\\x.db', 'C:x.db'):
            write_log(self.root / CHROME / 'File System' / '000' / 't' / 'Paths', [
                (b'CHILD_OF:0:htu.db', b'1'), (b'1', _file_info(0, data_path, 'htu.db'))])
            _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
            self.assertEqual(rows, [], data_path)
            self.assertTrue(any('not a plain relative path' in line for line in log), data_path)

    def test_history_trends_lists_a_database_it_cannot_query(self):
        database = self._htu(CHROME, HTU, '000', [(1, 1, 'http://a.test/', '1796875000000')])
        with contextlib.closing(sqlite3.connect(database)) as db:
            db.execute('DROP TABLE visits')
        _headers, rows, source, _log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual(rows, [])
        self.assertEqual(source.split('\n')[2:], [str(database)])

    def test_session_buddy_tabs_that_are_not_a_list(self):
        folder = self.root / CHROME / 'IndexedDB' / f'chrome-extension_{SESSION_BUDDY}_0.indexeddb.leveldb'
        folder.mkdir(parents=True)
        (folder / 'CURRENT').write_bytes(b'MANIFEST-000001\n')
        records = {'nxsCollections': ([(1, True, 'c1', {'title': 'T', 'folders': [{'id': 'f', 'links': 'x'}]})],
                                      set())}
        _headers, rows, _source, _log = self._run('chromiumSessionBuddySaved', records)
        self.assertEqual([(r[4], r[6], r[9]) for r in rows], [('T', '', 'c1')])

    def test_momentum_damaged_values_and_deleted_records(self):
        folder = self.root / CHROME / 'IndexedDB' / f'chrome-extension_{MOMENTUM}_0.indexeddb.leveldb'
        folder.mkdir(parents=True)
        (folder / 'CURRENT').write_bytes(b'MANIFEST-000001\n')
        origin = f'chrome-extension://{MOMENTUM}'
        write_log(self.root / CHROME / 'Local Storage' / 'leveldb', [
            (_local_storage_key(origin, 'login:data'), b'\x01{"name": "N", "token": "secret"'),
            (_local_storage_key(origin, 'momentum-customization-1'), b'\x01["secret"]')])
        records = {'syncedDb:focus': ([(3, True, 'f1', {'focus': 'F'}), (4, False, 'f1', None)], set())}
        _headers, rows, _source, _log = self._run('chromiumMomentumEntries', records)
        undecoded = 'Unknown (the value is not a JSON object; not shown)'
        self.assertEqual([(r[3], r[8], r[10]) for r in rows], [
            ('F', 'Earlier value', 'IndexedDB syncedDb:focus'),
            ('', 'Deletion', 'IndexedDB syncedDb:focus'),
            (undecoded, 'Current value', 'Local Storage'),
            (undecoded, 'Current value', 'Local Storage'),
        ])
        self.assertNotIn('secret', repr(rows))

    def _mid_transaction_store(self, torn=True):
        """htu.db holding uncommitted pages (or, with torn False, the committed file) and its numbered journal
        holding the originals."""
        database = self._htu(CHROME, HTU, '000', [(n, 1, 'http://a.test/', '1796875000000') for n in range(1, 301)])
        journal = database.with_name('00000001')
        snapshot = self.root / 'snapshot.db'
        with contextlib.closing(sqlite3.connect(database, isolation_level=None)) as db:
            db.execute('PRAGMA cache_size=1')
            db.execute('BEGIN')
            db.execute("UPDATE visits SET transition_type = 'uncommitted'")
            for visit_id in range(301, 2000):
                db.execute("INSERT INTO visits VALUES (?, 1, '1796875000000', '2026-12-09', 2026, 11, 9, 3, 22, ?)",
                           (visit_id, 'y' * 100))
            # Copy mid-transaction: the database file holds uncommitted pages, the journal the originals.
            snapshot.write_bytes(database.read_bytes())
            journal.write_bytes((database.parent / '00000000-journal').read_bytes())
            db.execute('ROLLBACK')
        if torn:
            database.write_bytes(snapshot.read_bytes())
        snapshot.unlink()
        with contextlib.closing(sqlite3.connect(f'file:{database}?immutable=1', uri=True)) as db:  # control
            uncommitted = db.execute("SELECT count(*) FROM visits WHERE transition_type = 'uncommitted'").fetchone()[0]
        self.assertEqual(uncommitted > 0, torn)
        self._live_journal_paths()
        return database, journal

    def test_history_trends_applies_a_live_journal_to_a_working_copy(self):
        database, journal = self._mid_transaction_store()
        before = (database.read_bytes(), journal.read_bytes())
        _headers, rows, source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual(len(rows), 300)
        self.assertEqual({r[4] for r in rows}, {'typed'})
        self.assertEqual(source.split('\n')[2:], [str(database), str(journal)])
        self.assertTrue(any('had a pending rollback journal' in line for line in log))
        self.assertEqual((database.read_bytes(), journal.read_bytes()), before)

    def _name_a_super_journal(self, journal):
        """Append a super-journal record (pager.c readSuperJournal: name, length, checksum, journal magic)
        naming a file outside the case, and return that file."""
        named = self.root / 'outside_the_case' / 'super-journal'
        named.parent.mkdir()
        named.write_bytes(b'not evidence')
        name = str(named).encode()
        journal.write_bytes(journal.read_bytes() + name + struct.pack('>II', len(name), sum(name))
                            + bytes.fromhex('d9d505f920a163d7'))
        return named

    def test_history_trends_reads_as_found_when_the_journal_names_a_super_journal(self):
        database, journal = self._mid_transaction_store(torn=False)
        named = self._name_a_super_journal(journal)
        before = (database.read_bytes(), journal.read_bytes())
        _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual(len(rows), 300)
        self.assertTrue(any('names a super-journal, so it was not played back; read as found' in line
                            for line in log))
        self.assertEqual(named.read_bytes(), b'not evidence')
        self.assertEqual((database.read_bytes(), journal.read_bytes()), before)

    def test_history_trends_skips_an_unsound_file_whose_journal_names_a_super_journal(self):
        database, journal = self._mid_transaction_store()
        named = self._name_a_super_journal(journal)
        before = (database.read_bytes(), journal.read_bytes())
        _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual(rows, [])
        self.assertTrue(any('names a super-journal, so it was not played back, and the file as found did not '
                            'pass the integrity check' in line for line in log))
        self.assertEqual(named.read_bytes(), b'not evidence')
        self.assertEqual((database.read_bytes(), journal.read_bytes()), before)

    def _live_journal_paths(self):
        write_log(self.root / CHROME / 'File System' / '000' / 't' / 'Paths', [
            (b'CHILD_OF:0:htu.db', b'1'), (b'1', _file_info(0, '00\\00000000', 'htu.db')),
            (b'CHILD_OF:0:htu.db-journal', b'2'), (b'2', _file_info(0, '00\\00000001', 'htu.db-journal'))])

    def test_history_trends_skips_a_database_whose_live_journal_is_missing(self):
        self._htu(CHROME, HTU, '000', [(1, 1, 'http://a.test/', '1796875000000')])
        self._live_journal_paths()
        _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual(rows, [])
        self.assertTrue(any('could not be read, so the database was not read' in line for line in log))

    def test_history_trends_copy_failure_leaves_no_working_copy(self):
        database = self._htu(CHROME, HTU, '000', [(1, 1, 'http://a.test/', '1796875000000')])
        database.with_name('00000001').write_bytes(bytes.fromhex('d9d505f920a163d7') + b'\x00' * 504)
        self._live_journal_paths()
        made = []
        real = tempfile.TemporaryDirectory

        def tracked(*args, **kwargs):
            folder = real(*args, **kwargs)
            made.append(folder.name)
            return folder
        with mock.patch.object(act.tempfile, 'TemporaryDirectory', tracked), \
                mock.patch.object(act.shutil, 'copyfile', side_effect=OSError('disk full')):
            _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual(rows, [])
        self.assertTrue(any('disk full' in line for line in log))
        self.assertEqual(len(made), 1)
        self.assertFalse(pathlib.Path(made[0]).exists())

    def test_history_trends_skips_a_live_journal_without_a_header(self):
        database = self._htu(CHROME, HTU, '000', [(1, 1, 'http://a.test/', '1796875000000')])
        for content in (b'', b'\x00' * 512):
            database.with_name('00000001').write_bytes(content)
            self._live_journal_paths()
            _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
            self.assertEqual(rows, [], content[:4])
            self.assertTrue(any('without a journal header' in line for line in log))

    def test_pickle_reader_requires_the_whole_record(self):
        whole = _file_info(0, '00\\00000000', 'htu.db', 5)
        self.assertEqual(act._pickle_strings(whole), (0, '00\\00000000', 'htu.db'))  # pylint: disable=protected-access
        # Without its trailing time.
        cut = struct.pack('<I', len(whole) - 12) + whole[4:-8]
        self.assertIsNone(act._pickle_strings(cut))  # pylint: disable=protected-access
        # A declared payload that ends before the name, with the name's bytes after it.
        short = struct.pack('<I', 12 + 4 + 12) + whole[4:]
        self.assertIsNone(act._pickle_strings(short))  # pylint: disable=protected-access

    def test_history_trends_refuses_a_paths_record_for_another_file(self):
        self._htu(CHROME, HTU, '000', [(1, 1, 'http://a.test/', '1796875000000')])
        for parent, name in ((0, 'other.db'), (7, 'htu.db')):
            write_log(self.root / CHROME / 'File System' / '000' / 't' / 'Paths', [
                (b'CHILD_OF:0:htu.db', b'1'), (b'1', _file_info(parent, '00\\00000000', name))])
            _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
            self.assertEqual(rows, [], (parent, name))
            self.assertTrue(any('describes another file' in line for line in log))

    def test_history_trends_unreadable_journal_keeps_other_profiles(self):
        self._htu(CHROME, HTU, '000', [(1, 1, 'http://a.test/', '1796875000000')])
        self._htu(EDGE, HTU, '000', [(2, 1, 'http://b.test/', '1796875000000')])
        journal = self.root / CHROME / 'File System' / '000' / 't' / '00' / '00000001'
        journal.write_bytes(bytes.fromhex('d9d505f920a163d7') + b'\x00' * 504)
        self._live_journal_paths()
        real_open = open

        def failing(file, *args, **kwargs):
            if str(file) == str(journal):
                raise PermissionError('denied')
            return real_open(file, *args, **kwargs)
        with mock.patch('builtins.open', failing):
            _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
        self.assertEqual([r[1] for r in rows], ['http://b.test/'])
        self.assertTrue(any('could not read htu.db-journal' in line for line in log))

    def test_history_trends_refuses_an_origin_folder_that_is_not_a_number(self):
        for folder in ('C:', 'abc'):
            write_log(self.root / CHROME / 'File System' / 'Origins', [
                (b'ORIGIN:chrome-extension_' + HTU.encode() + b'_0', folder.encode())])
            _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedVisits')
            self.assertEqual(rows, [], folder)
            self.assertTrue(any('that is not a number' in line for line in log), folder)

    def test_browsec_stored_setting_that_is_not_an_object(self):
        write_log(self.root / CHROME / 'Local Extension Settings' / BROWSEC, [
            (b'log', _j([])), (b'userPac', _j(['direct']))])
        _headers, rows, _source, _log = self._run('chromiumBrowsecVpnSettings')
        self.assertEqual([r[1:4] + (r[8], r[9]) for r in rows],
                         [('Stored setting (userPac)', '', '', 'Unknown (this version is not an object)', 2)])

    def test_versions_that_are_not_objects_show_as_unknown(self):
        for extension_id in (SESSION_BUDDY, MOMENTUM):
            folder = self.root / CHROME / 'IndexedDB' / f'chrome-extension_{extension_id}_0.indexeddb.leveldb'
            folder.mkdir(parents=True)
            (folder / 'CURRENT').write_bytes(b'MANIFEST-000001\n')
        records = {'nxsCollections': ([(1, True, 'c1', {'title': 'T'}), (2, True, 'c1', 'text')], set()),
                   'syncedDb:focus': ([(3, True, 'f1', {'focus': 'F'}), (4, True, 'f1', ['x'])], set())}
        _headers, rows, _source, _log = self._run('chromiumSessionBuddySaved', records)
        self.assertEqual([(r[9], r[10], r[11]) for r in rows],
                         [('c1', 'Earlier value', 1), ('c1', 'Unknown (this version is not an object)', 2)])
        _headers, rows, _source, _log = self._run('chromiumMomentumEntries', records)
        self.assertEqual([(r[7], r[8], r[9], r[10]) for r in rows], [
            ('f1', 'Earlier value', 3, 'IndexedDB syncedDb:focus'),
            ('f1', 'Unknown (this version is not an object)', 4, 'IndexedDB syncedDb:focus')])

    def test_pickle_reader(self):
        self.assertEqual(act._pickle_strings(_file_info(0, '00\\00000001', 'htu.db-journal', 5)),  # pylint: disable=protected-access
                         (0, '00\\00000001', 'htu.db-journal'))
        self.assertIsNone(act._pickle_strings(b'\x10\x00\x00\x00short'))  # pylint: disable=protected-access

    def test_browsec_log_and_stored_setting(self):
        pac_on = {'broken': False, 'country': 'lt', 'filters': [], 'mode': 'proxy'}
        pac_off = {'broken': False, 'country': 'nl', 'mode': 'direct',
                   'filters': [{'country': 'lt', 'format': 'domain', 'proxyMode': True, 'value': 'example.com'}]}
        log = [
            {'record': '[highLevelPac#setCountry], lt', 'timestamp': 1796875128000, 'type': 'log'},
            {'record': '[User PAC: set] Store: PAC, ' + json.dumps(pac_on, separators=(',', ':')),
             'timestamp': 1796875128143, 'type': 'log'},
            {'record': '[connectionCheck] result: success=1 domain=s1.test port=443',
             'timestamp': 1796875129332, 'type': 'log'},
            {'record': '[User PAC: update] Store: PAC, {bad', 'timestamp': 1796875130000, 'type': 'log'},
            {'record': 7, 'timestamp': 1796875131000},
            {'record': '[User PAC: set] Store: PAC, ' + json.dumps(pac_off, separators=(',', ':')),
             'timestamp': 1796875183454, 'type': 'log'},
        ]
        write_log(self.root / CHROME / 'Local Extension Settings' / BROWSEC, [
            (b'log', _j(log[:2])), (b'userPac', _j(pac_on)), (b'log', _j(log)), (b'userPac', _j(pac_off))])
        headers, rows, _source, _log = self._run('chromiumBrowsecVpnSettings')
        self.assertEqual(headers[:9], (('Time', 'datetime'), 'Source', 'Log Message', 'Mode', 'Country',
                                       'Site Rules', 'Checked Server', 'Check Success', 'Stored Text'))
        self.assertEqual([r[:8] + (r[9],) for r in rows], [
            (_when(2026, 12, 10, 3, 58, 48, 143000), 'Log entry', '[User PAC: set]', 'proxy', 'lt', '', '', '', 3),
            (_when(2026, 12, 10, 3, 58, 49, 332000), 'Log entry', '[connectionCheck] result', '', '', '',
             's1.test', '1', 3),
            (_when(2026, 12, 10, 3, 58, 50), 'Log entry', '[User PAC: update]', '', '', '', '', '', 3),
            (_when(2026, 12, 10, 3, 59, 43, 454000), 'Log entry', '[User PAC: set]', 'direct', 'nl',
             'example.com (proxy, lt)', '', '', 3),
            ('', 'Stored setting (userPac)', '', 'direct', 'nl', 'example.com (proxy, lt)', '', '', 4),
        ])
        self.assertEqual(rows[2][8], '[User PAC: update] Store: PAC, {bad')

    def test_browsec_deleted_setting(self):
        write_log(self.root / CHROME / 'Local Extension Settings' / BROWSEC, [
            (b'log', _j([])), (b'userPac', _j({'mode': 'direct'})), (b'userPac', None)])
        _headers, rows, _source, _log = self._run('chromiumBrowsecVpnSettings')
        self.assertEqual([r[1:3] + (r[8], r[9]) for r in rows], [('Stored setting (userPac)', '', 'Deletion', 3)])

    def test_session_buddy_collections_and_history(self):
        (self.root / CHROME / 'IndexedDB' / f'chrome-extension_{SESSION_BUDDY}_0.indexeddb.leveldb').mkdir(
            parents=True)
        (self.root / CHROME / 'IndexedDB' / f'chrome-extension_{SESSION_BUDDY}_0.indexeddb.leveldb' /
         'CURRENT').write_bytes(b'MANIFEST-000001\n')
        tab = {'id': 't1', 'title': 'A page', 'url': 'http://a.test/'}
        collection = {'created': 1796875363820, 'updated': 1796875363820, 'title': 'Default title',
                      'folders': [{'id': 'f1', 'links': [tab, dict(tab, id='t2', url='http://b.test/')]}]}
        records = {
            'nxsCollections': ([(10, True, 'c1', collection), (12, True, 'c1', dict(collection, title='Renamed')),
                                (13, True, 'c2', dict(collection, folders=[])), (14, False, 'c2', None)], set()),
            'nxsClientHistory': ([(20, True, 'h1', {'type': 'browser-closed', 'instant': 1796875364861,
                                                    'created': 1796875456740,
                                                    'windows': [{'id': 1, 'tabs': [dict(tab, id=5.0)]}]})],
                                 set()),
        }
        headers, rows, _source, _log = self._run('chromiumSessionBuddySaved', records)
        self.assertEqual(headers[:7], (('Created', 'datetime'), ('Updated', 'datetime'),
                                       ('Snapshot Time', 'datetime'), 'Kind', 'Collection Title', 'Tab Title',
                                       'Tab URL'))
        self.assertEqual([(r[3], r[4], r[6], r[8], r[9], r[10], r[11]) for r in rows], [
            ('Collection', 'Default title', 'http://a.test/', 't1', 'c1', 'Earlier value', 10),
            ('Collection', 'Default title', 'http://b.test/', 't2', 'c1', 'Earlier value', 10),
            ('Collection', 'Renamed', 'http://a.test/', 't1', 'c1', 'Current value', 12),
            ('Collection', 'Renamed', 'http://b.test/', 't2', 'c1', 'Current value', 12),
            ('Collection', 'Default title', '', '', 'c2', 'Earlier value', 13),
            ('Collection', '', '', '', 'c2', 'Deletion', 14),
            ('History (browser-closed)', '', 'http://a.test/', 5, 'h1', 'Current value', 20),
        ])
        self.assertEqual(rows[0][:3], (_when(2026, 12, 10, 4, 2, 43, 820000), _when(2026, 12, 10, 4, 2, 43, 820000),
                                       ''))
        self.assertEqual(rows[6][:3], (_when(2026, 12, 10, 4, 4, 16, 740000), '',
                                       _when(2026, 12, 10, 4, 2, 44, 861000)))

    def test_momentum_indexeddb_and_local_storage(self):
        (self.root / CHROME / 'IndexedDB' / f'chrome-extension_{MOMENTUM}_0.indexeddb.leveldb').mkdir(parents=True)
        (self.root / CHROME / 'IndexedDB' / f'chrome-extension_{MOMENTUM}_0.indexeddb.leveldb' /
         'CURRENT').write_bytes(b'MANIFEST-000001\n')
        origin = f'chrome-extension://{MOMENTUM}'
        write_log(self.root / CHROME / 'Local Storage' / 'leveldb', [
            (_local_storage_key(origin, 'momentum-customization-1'), b'\x01{}'),
            (_local_storage_key(origin, 'login:data'), b'\x01' + _j({'name': 'Tester', 'token': 'secret'})),
            (_local_storage_key(origin, 'token'), b'\x01secret'),
            (_local_storage_key('chrome-extension://otherotherotherotherotherotherot', 'login:data'),
             b'\x01' + _j({'name': 'Other'})),
            (_local_storage_key(origin, 'momentum-customization-1'), b'\x01' + _j({'displayname': 'Tester'})),
            (_local_storage_key(origin, 'siteBlockerSession:lastFocus'), b'\x01Focus text'),
            (_local_storage_key(origin, 'login:data'), None),
        ])
        records = {
            'syncedDb:focus': ([(30, True, 'f1', {'focus': 'Focus text', 'forDate': '2026-12-09',
                                                  'createdDate': 1796874950877, 'completed': False})], set()),
            'syncedDb:tasks': ([(40, True, 't1', {'title': 'A task', 'dueDate': '2026-12-09T00:00:00.000',
                                                  'updateTime': '2026-12-10T03:56:29.344Z', 'completed': False,
                                                  'listId': 'L1'})], set()),
        }
        headers, rows, source, _log = self._run('chromiumMomentumEntries', records)
        self.assertEqual(headers[:4], (('Created', 'datetime'), ('Updated', 'datetime'), 'Kind', 'Text'))
        self.assertEqual([r[2:4] + r[7:11] for r in rows], [
            ('Focus', 'Focus text', 'f1', 'Current value', 30, 'IndexedDB syncedDb:focus'),
            ('Task', 'A task', 't1', 'Current value', 40, 'IndexedDB syncedDb:tasks'),
            ('Name', '', 'momentum-customization-1', 'Earlier value', 1, 'Local Storage'),
            ('Name', 'Tester', 'momentum-customization-1', 'Current value', 5, 'Local Storage'),
            ('Name', 'Tester', 'login:data', 'Earlier value', 2, 'Local Storage'),
            ('Name', '', 'login:data', 'Deletion', 7, 'Local Storage'),
            ('Focus', 'Focus text', 'siteBlockerSession:lastFocus', 'Current value', 6, 'Local Storage'),
        ])
        self.assertEqual(rows[0][0], _when(2026, 12, 10, 3, 55, 50, 877000))
        self.assertEqual(rows[1][1], _when(2026, 12, 10, 3, 56, 29, 344000))
        self.assertNotIn('secret', repr(rows))
        self.assertEqual(len(source.split('\n')), 2)


    def _backup(self, name, text):
        path = self.root / 'Users' / 'kd' / 'Downloads' / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode('utf-8'))
        return path

    def test_history_trends_backup_files(self):
        self._backup('htu_autobackup_20261207_incremental.tsv',
                     'https://a.test/\tU1796690000123.5\t1\tA title\r\n'
                     '\r\n'
                     'https://b.test/\t13410000000000000\t805306369\t\r\n'
                     'https://c.test/\tU1796690000000\t11\r\n'
                     'https://d.test/\tU1796690000000\t0\tTab\there\r\n'
                     '\tU1796690000000\t0\tNo URL\r\n'
                     'https://e.test/\tU1796690000000\tform_submit\tCaf\u00e9\r\n')
        self._backup('htu_backup_20261207_101112.tsv', 'https://f.test/\tU1796690000000\t8\tManual\r\n')
        self._backup('notes.tsv', 'https://g.test/\tU1796690000000\t0\tNot a backup\r\n')
        headers, rows, source, log = self._run('chromiumHistoryTrendsUnlimitedBackups')
        self.assertEqual(headers, (('Visit Time', 'datetime'), 'URL', 'Title', 'Transition', 'Transition (as stored)',
                                   'Backup Kind', 'Date or Time in File Name (local)', ('Line', 'number'), 'Source File'))
        auto = 'Users/kd/Downloads/htu_autobackup_20261207_incremental.tsv'
        manual = 'Users/kd/Downloads/htu_backup_20261207_101112.tsv'
        self.assertEqual(rows, [
            (_when(2026, 12, 8, 0, 33, 20, 123500), 'https://a.test/', 'A title', 'typed', '1',
             'Auto backup (incremental)', '20261207', 1, auto),
            (_when(2025, 12, 12, 8, 0), 'https://b.test/', '', 'typed', '805306369',
             'Auto backup (incremental)', '20261207', 3, auto),
            (_when(2026, 12, 8, 0, 33, 20), 'https://c.test/', '', 'unknown', '11',
             'Auto backup (incremental)', '20261207', 4, auto),
            (_when(2026, 12, 8, 0, 33, 20), 'https://e.test/', 'Caf\u00e9', 'form_submit', 'form_submit',
             'Auto backup (incremental)', '20261207', 7, auto),
            (_when(2026, 12, 8, 0, 33, 20), 'https://f.test/', 'Manual', 'reload', '8',
             'Export History', '20261207_101112', 1, manual),
        ])
        self.assertEqual(sorted(source.split('\n')), [str(self.root / auto), str(self.root / manual)])
        self.assertTrue(any('line 5 has 5 tab-separated fields' in line for line in log))
        self.assertTrue(any('line 6 has a field' in line for line in log))
        self.assertTrue(any('2 line(s) not read' in line for line in log))

    def test_history_trends_backup_cut_short(self):
        self._backup('htu_autobackup_20261207_full.tsv', 'https://a.test/\tU1796690000000\t0\tOne\r\nhttps://b.test/\tU1796690000000\t0')
        _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedBackups')
        self.assertEqual([(r[1], r[7]) for r in rows], [('https://a.test/', 1), ('https://b.test/', 2)])
        self.assertTrue(any('line 2, the last, has no line break' in line for line in log))

    def test_history_trends_backup_split_and_suffixed_names(self):
        self._backup('htu_autobackup_20261207_full_part2.tsv', 'https://a.test/\tU1796690000000\t0\tA\r\n')
        self._backup('htu_autobackup_20261207_incremental (1).tsv', 'https://b.test/\tU1796690000000\t0\tB\r\n')
        _headers, rows, _source, _log = self._run('chromiumHistoryTrendsUnlimitedBackups')
        self.assertEqual(sorted((r[1], r[5], r[6]) for r in rows), [
            ('https://a.test/', 'Auto backup (full)', '20261207'),
            ('https://b.test/', 'Auto backup (incremental)', '20261207')])

    def test_history_trends_backup_legacy_time_is_exact_and_bounded(self):
        self._backup('htu_autobackup_20261207_full.tsv', 'https://a.test/\t13410000000000001\t0\tA\r\n'
                                                       'https://b.test/\t' + '9' * 400 + '\t0\tB\r\n')
        _headers, rows, _source, _log = self._run('chromiumHistoryTrendsUnlimitedBackups')
        self.assertEqual([(r[0], r[1]) for r in rows], [(_when(2025, 12, 12, 8, 0, 0, 1), 'https://a.test/'),
                                                       ('', 'https://b.test/')])

    def test_history_trends_compressed_backup_repeated_and_unreadable_members(self):
        path = self.root / 'Users' / 'kd' / 'Downloads' / 'htu_autobackup_20261207_full.zip'
        path.parent.mkdir(parents=True)
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            with zipfile.ZipFile(path, 'w') as archive:
                archive.writestr('p.tsv', 'https://a.test/\tU1796690000000\t0\tFirst\r\n')
                archive.writestr('p.tsv', 'https://b.test/\tU1796690000000\t0\tSecond\r\n')
                archive.writestr('q.tsv', 'https://c.test/\tU1796690000000\t0\tThird\r\n')
        real_open = zipfile.ZipFile.open

        def fake_open(archive, entry, *args, **kwargs):
            if getattr(entry, 'filename', entry) == 'q.tsv':
                raise RuntimeError('encrypted')
            return real_open(archive, entry, *args, **kwargs)
        with mock.patch.object(zipfile.ZipFile, 'open', fake_open):
            _headers, rows, _source, log = self._run('chromiumHistoryTrendsUnlimitedBackups')
        zip_path = 'Users/kd/Downloads/htu_autobackup_20261207_full.zip'
        self.assertEqual([(r[1], r[8]) for r in rows], [
            ('https://a.test/', f'{zip_path} (member p.tsv, entry 1 of 2 with that name)'),
            ('https://b.test/', f'{zip_path} (member p.tsv, entry 2 of 2 with that name)')])
        self.assertTrue(any('member q.tsv: RuntimeError' in line for line in log))

    def test_history_trends_backup_transition_too_long_and_damaged_stream(self):
        self._backup('htu_autobackup_20261207_full.tsv', 'https://a.test/\tU1796690000000\t' + '1' * 5000 + '\tA\r\n')
        path = self.root / 'Users' / 'kd' / 'Downloads' / 'htu_autobackup_20261208_full.zip'
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as archive:
            archive.writestr('p.tsv', 'https://b.test/\tU1796690000000\t0\tB\r\n' * 50)
        real_open = zipfile.ZipFile.open

        def damaged_open(archive, entry, *args, **kwargs):
            handle = real_open(archive, entry, *args, **kwargs)
            handle.read = mock.Mock(side_effect=zlib.error('invalid stored block lengths'))
            handle.read1 = handle.read
            handle.readinto = mock.Mock(side_effect=zlib.error('invalid stored block lengths'))
            return handle
        with mock.patch.object(zipfile.ZipFile, 'open', damaged_open):
            _headers, rows, source, log = self._run('chromiumHistoryTrendsUnlimitedBackups')
        self.assertEqual([(r[1], r[3]) for r in rows], [('https://a.test/', 'unknown')])
        self.assertEqual(len(source.split('\n')), 2)
        self.assertTrue(any('member p.tsv: error' in line for line in log))

    def test_history_trends_compressed_backup(self):
        path = self.root / 'Users' / 'kd' / 'Downloads' / 'htu_autobackup_20261207_full.zip'
        path.parent.mkdir(parents=True)
        with zipfile.ZipFile(path, 'w') as archive:
            archive.writestr('htu_autobackup_20261207_full_part2.tsv', 'https://b.test/\tU1796690000000\t0\tTwo\r\n')
            archive.writestr('htu_autobackup_20261207_full_part1.tsv', 'https://a.test/\tU1796690000000\t1\tOne\r\n')
            archive.writestr('readme.txt', 'not a part')
        self._backup('htu_autobackup_20261208_full.zip', 'not a zip')
        _headers, rows, source, log = self._run('chromiumHistoryTrendsUnlimitedBackups')
        zip_path = 'Users/kd/Downloads/htu_autobackup_20261207_full.zip'
        self.assertEqual([(r[1], r[5], r[8]) for r in rows], [
            ('https://a.test/', 'Auto backup (full)', f'{zip_path} (member htu_autobackup_20261207_full_part1.tsv)'),
            ('https://b.test/', 'Auto backup (full)', f'{zip_path} (member htu_autobackup_20261207_full_part2.tsv)')])
        self.assertEqual(source.split('\n'), [str(path), str(path.with_name('htu_autobackup_20261208_full.zip'))])
        self.assertTrue(any('htu_autobackup_20261208_full.zip: BadZipFile' in line for line in log))

if __name__ == '__main__':
    unittest.main()
