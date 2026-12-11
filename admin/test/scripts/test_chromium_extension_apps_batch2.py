"""Pin what scripts/artifacts/chromiumExtensionApps.py reports for Dark Reader, uBlock Origin Lite,
LeechBlock NG, Privacy Badger, Violentmonkey and Tampermonkey.

Extension settings folders are written here by the minimal LevelDB log writer in
test_chromium_extension_data.py, and the vendored ccl_leveldb reader reads them back. Expected
values are written out, never read back from the code.
"""
import contextlib
import datetime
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

UNKNOWN_ENTRY = "Unknown (this entry of the key's newest value is not a list)"
_spec = importlib.util.spec_from_file_location(
    'extension_data_tests', pathlib.Path(__file__).with_name('test_chromium_extension_data.py'))
_helpers = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_helpers)
write_log = _helpers.write_log

CHROME = 'Users/kd/AppData/Local/Google/Chrome/User Data/Default'
EDGE = 'Users/kd/AppData/Local/Microsoft/Edge/User Data/Default'
WEBVIEW = 'Users/kd/AppData/Local/Packages/Example.App_abc/LocalState/EBWebView/Default'
DARK_READER = 'eimadpbcbfnmbkopoojfekhnkhdbieeh'
UBO_LITE = 'ddkjiahejlhfcafbddmgiahcphecmpfh'
LEECHBLOCK = 'blaaajhemilngeeffpbfkdjjoefldkok'
BADGER = 'pkehgijcmpdhfbdbbnkijodmdjhbjlgp'
VIOLENTMONKEY = 'jinjaccalgkegednnccohejagnlnfdag'
TAMPERMONKEY = 'dhdgffkkebhmkfjojejmpbldmpobfkfo'
EDGE_IDS = {'dark_reader': 'ifoakfbpdcdoeenechcleahebpibofpc', 'ubo_lite': 'cimighlppcgcoapaliogpjjdehbnofhn',
            'leechblock': 'hnncfhodpmpjchmmcnimoimkcojdmfhl', 'badger': 'mkejgcgkdlddbggjhhflekkondicpnop',
            'violentmonkey': 'eeagobfjdenkkddmbclomhiblgggliao', 'tampermonkey': 'iikmkjmpaadaobahmlepeloendndfphd'}
UTC = datetime.timezone.utc
DELETED = "No (the key's newest record is a deletion)"
UNKNOWN = "Unknown (the key's newest value does not decode)"


def _when(*parts):
    return datetime.datetime(*parts, tzinfo=UTC)


def _j(value):
    return json.dumps(value).encode()


class ExtensionAppsBatch2Test(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _files(self):
        return sorted(str(p) for p in self.root.rglob('*') if p.is_file())

    def _run(self, function):
        context = SimpleNamespace(
            get_files_found=self._files,
            get_relative_path=lambda p: pathlib.Path(p).relative_to(self.root).as_posix())
        with contextlib.ExitStack() as stack:
            log = stack.enter_context(mock.patch.object(apps, 'logfunc'))
            for target in ('scripts.chromium.browser_profiles.logfunc', 'scripts.macos_plists.logfunc',
                           'scripts.artifacts.chromiumExtensionData.logfunc'):
                stack.enter_context(mock.patch(target))
            headers, rows, source = getattr(apps, function).__wrapped__(context)
        for row in rows:
            self.assertEqual(len(row), len(headers), row)
        return headers, rows, source, [call.args[0] for call in log.call_args_list]

    def _folder(self, profile, area, extension_id, operations):
        write_log(self.root / profile / f'{area} Extension Settings' / extension_id, operations)

    def test_dark_reader_site_lists(self):
        self._folder(CHROME, 'Sync', DARK_READER, [
            (b'disabledFor', _j(['a.test'])), (b'disabledFor', _j(['a.test', 'b.test:8080'])),
            (b'disabledFor', _j(['b.test:8080'])), (b'enabledFor', _j([]))])
        self._folder(CHROME, 'Local', DARK_READER, [(b'enabledFor', _j(['c.test'])), (b'enabledFor', None)])
        self._folder(EDGE, 'Sync', DARK_READER, [(b'disabledFor', _j(['d.test'])), (b'disabledFor', b'{bad')])
        self._folder(WEBVIEW, 'Sync', DARK_READER, [(b'disabledFor', _j(['webview.test']))])
        headers, rows, _source, log = self._run('chromiumDarkReaderSiteLists')
        self.assertEqual(headers[:5], ('Site (as stored)', 'List (as stored)', 'In Newest Value',
                                       ('First Seen Sequence', 'number'), 'Storage Area'))
        self.assertEqual(sorted(r[:5] for r in rows), [
            ('a.test', 'disabledFor', 'No', 1, 'Sync'),
            ('b.test:8080', 'disabledFor', 'Yes', 2, 'Sync'),
            ('c.test', 'enabledFor', DELETED, 1, 'Local'),
            ('d.test', 'disabledFor', UNKNOWN, 1, 'Sync'),
        ])
        local = [r for r in rows if r[0] == 'c.test'][0]
        self.assertEqual(local[5:], ('Google Chrome', 'Default', 'kd',
                                     f'{CHROME}/Local Extension Settings/{DARK_READER}'))
        self.assertTrue(any('is not JSON' in line for line in log))

    def test_ubo_lite_filtering_modes(self):
        self._folder(CHROME, 'Local', UBO_LITE, [
            (b'filteringModeDetails', _j({'none': ['x.test'], 'basic': [], 'optimal': ['all-urls'],
                                          'complete': []})),
            (b'filteringModeDetails', _j({'none': [], 'basic': ['y.test'], 'optimal': ['all-urls'],
                                          'complete': []}))])
        headers, rows, _source, _log = self._run('chromiumUBOLiteFilteringModes')
        self.assertEqual(headers[:4], ('Hostname (as stored)', 'Filtering Mode (as stored)', 'In Newest Value',
                                       ('First Seen Sequence', 'number')))
        self.assertEqual(sorted(r[:4] for r in rows), [
            ('all-urls', 'optimal', 'Yes', 1),
            ('x.test', 'none', 'No', 1),
            ('y.test', 'basic', 'Yes', 2),
        ])

    def test_ubo_lite_mode_not_a_list_in_newest_is_unknown(self):
        self._folder(CHROME, 'Local', UBO_LITE, [
            (b'filteringModeDetails', _j({'none': ['x.test'], 'basic': ['y.test']})),
            (b'filteringModeDetails', _j({'none': 'x.test', 'basic': []}))])
        _headers, rows, _source, _log = self._run('chromiumUBOLiteFilteringModes')
        self.assertEqual(sorted(r[:3] for r in rows), [('x.test', 'none', UNKNOWN_ENTRY), ('y.test', 'basic', 'No')])

    def test_leechblock_block_sets(self):
        timedata = [1796690579, 85.5, 1796688000, 85.5, 0, 60, 0, 1796691600, 0]
        self._folder(CHROME, 'Local', LEECHBLOCK, [
            (b'setName1', _j('Set one')), (b'sites1', _j('one.test two.test')), (b'limitMins1', _j('1')),
            (b'limitPeriod1', _j('3600')), (b'times1', _j('0900-1700')), (b'timedata1', _j([0] * 9)),
            (b'timedata1', _j(timedata)), (b'setName2', _j('')), (b'sites2', _j('')),
            (b'setName7', _j('Seventh')), (b'timedata7', _j([1796690000])), (b'clockOffset', _j('60'))])
        self._folder(CHROME, 'Sync', LEECHBLOCK, [(b'setName1', _j('Set one')), (b'sites1', _j('one.test'))])
        headers, rows, _source, _log = self._run('chromiumLeechBlockBlockSets')
        self.assertEqual(headers[4:7], (('Set', 'number'), 'Set Name', 'Sites (as stored)'))
        self.assertEqual([(r[4], r[5], r[13]) for r in rows],
                         [(1, 'Set one', 'Local'), (7, 'Seventh', 'Local'), (1, 'Set one', 'Sync')])
        first = rows[0]
        self.assertEqual(first[:4], (_when(2026, 12, 8, 0, 42, 59), _when(2026, 12, 8, 0, 0), '', ''))
        self.assertEqual(first[6:13], ('one.test two.test', '0900-1700', '1', '3600', 85.5, 85.5, '60'))
        # A short time data list leaves the missing slots blank.
        self.assertEqual(rows[1][:4], (_when(2026, 12, 8, 0, 33, 20), '', '', ''))
        self.assertEqual(rows[1][10:12], ('', ''))
        self.assertEqual(rows[2][:4] + rows[2][10:13], ('', '', '', '', '', '', ''))

    def _badger(self, profile, version_folder, seed, snitch_versions, version='2026.1.1'):
        operations = [(b'private_storage', _j({'badgerVersion': version, 'blockThreshold': 3})),
                      (b'settings_map', _j({'learnLocally': True})),
                      (b'action_map', _j({'t.test': {'heuristicAction': 'allow', 'userAction': ''}}))]
        operations += [(b'snitch_map', _j(value)) for value in snitch_versions]
        self._folder(profile, 'Local', BADGER, operations)
        if version_folder:
            data = self.root / profile / 'Extensions' / BADGER / version_folder / 'data'
            data.mkdir(parents=True)
            (data / 'seed.json').write_text(json.dumps({'snitch_map': seed, 'action_map': {}}))

    def test_privacy_badger_learned_sites(self):
        seed = {'t.test': ['s1.test'], 'old.test': ['s9.test']}
        self._badger(CHROME, '2026.1.1_0', seed, [
            seed, {'t.test': ['s1.test', 's2.test'], 'old.test': ['s9.test']},
            {'t.test': ['s1.test', 's2.test'], 'u.test': ['s3.test'], 'old.test': ['s9.test']}])
        # The seed of another version in the same profile is not the one compared.
        other = self.root / CHROME / 'Extensions' / BADGER / '2026.1.10_0' / 'data'
        other.mkdir(parents=True)
        (other / 'seed.json').write_text(json.dumps({'snitch_map': {}}))
        headers, rows, source, _log = self._run('chromiumPrivacyBadgerLearnedSites')
        self.assertEqual(headers[:8], ('Tracker Domain', 'First-Party Site', 'In Newest Value',
                                       ('First Seen Sequence', 'number'), 'Tracker Action (as stored)',
                                       'User Action (as stored)', 'Local Learning (newest)', 'Seed Version Compared'))
        self.assertEqual(sorted(r[:8] for r in rows), [
            ('t.test', 's2.test', 'Yes', 5, 'allow', '', 'true', '2026.1.1'),
            ('u.test', 's3.test', 'Yes', 6, '', '', 'true', '2026.1.1'),
        ])
        self.assertIn('2026.1.1_0/data/seed.json', source)
        self.assertNotIn('2026.1.10_0', source)

    def test_privacy_badger_tracker_not_a_list_in_newest_is_unknown(self):
        self._badger(CHROME, '2026.1.1_0', {}, [{'t.test': ['s1.test'], 'u.test': ['s2.test']},
                                               {'t.test': 's1.test', 'u.test': []}])
        _headers, rows, _source, _log = self._run('chromiumPrivacyBadgerLearnedSites')
        self.assertEqual(sorted(r[:3] for r in rows), [('t.test', 's1.test', UNKNOWN_ENTRY),
                                                  ('u.test', 's2.test', 'No')])

    def test_privacy_badger_seed_without_snitch_map_gives_no_rows(self):
        self._badger(CHROME, '2026.1.1_0', {}, [{'t.test': ['s1.test']}])
        seed_file = self.root / CHROME / 'Extensions' / BADGER / '2026.1.1_0' / 'data' / 'seed.json'
        seed_file.write_text(json.dumps({'action_map': {}}))
        _headers, rows, _source, log = self._run('chromiumPrivacyBadgerLearnedSites')
        self.assertEqual(rows, [])
        self.assertTrue(any('has no snitch_map object' in line for line in log))

    def test_privacy_badger_without_its_seed_gives_no_rows(self):
        self._badger(CHROME, None, {}, [{'t.test': ['s1.test']}])
        self._badger(EDGE, '2026.1.10_0', {}, [{'t.test': ['s1.test']}])
        _headers, rows, _source, log = self._run('chromiumPrivacyBadgerLearnedSites')
        self.assertEqual(rows, [])
        self.assertEqual(sum('learned sites not separated' in line for line in log), 2)

    def test_userscripts(self):
        script = {'config': {'enabled': 1, 'removed': 1}, 'custom': {'lastInstallURL': 'http://x.test/a.user.js'},
                  'meta': {'name': 'Counter', 'namespace': 'ns', 'version': '1.0', 'match': ['http://x.test/*'],
                           'include': ['http://y.test/*']},
                  'props': {'id': 1, 'lastModified': 1796690686174.0, 'lastUpdated': 1796690000000.0}}
        self._folder(CHROME, 'Local', VIOLENTMONKEY, [
            (b'scr:1', _j(script)), (b'mod:1', _j(1796691069703.0)), (b'mod:1', _j(1796691314665.0)),
            (b'mod:http://x.test/a.user.js', _j(['Tue', 1796691000000.0]))])
        meta = {'origin': 'normal', 'value': {'name': 'Tm script', 'namespace': 'ns2', 'version': '2.0',
                                              'fileURL': 'http://x.test/b.user.js', 'lastModified': 1796690765798.0,
                                              'enabled': False, 'matches': 'http://z.test/*', 'includes': [7]}}
        self._folder(CHROME, 'Local', TAMPERMONKEY, [
            (b'!extdb.@meta#u-1', _j(meta)), (b'!extdb.@meta#u-1', None)])
        self._folder(EDGE, 'Local', VIOLENTMONKEY, [(b'scr:2', _j(script)), (b'scr:2', _j(['not', 'an', 'object']))])
        headers, rows, _source, _log = self._run('chromiumUserscripts')
        self.assertEqual(headers[3:13], ('Manager', 'Script Name', 'Namespace', 'Version', 'Installed From',
                                         'Enabled (as stored)', 'Removed (as stored)', 'Match Patterns',
                                         'Script ID', 'Record'))
        by_manager = {r[3]: r for r in rows if r[11] != '2'}
        edge = [r for r in rows if r[11] == '2']
        self.assertEqual([(r[4], r[12], r[13]) for r in edge], [
            ('Counter', "Earlier value (the key's newest value does not decode or is not of the expected shape)", 1)])
        self.assertEqual(by_manager['Violentmonkey'][:14], (
            _when(2026, 12, 8, 0, 44, 46, 174000), _when(2026, 12, 8, 0, 33, 20), _when(2026, 12, 8, 0, 55, 14, 665000),
            'Violentmonkey', 'Counter', 'ns', '1.0', 'http://x.test/a.user.js', 1, 1,
            'http://x.test/*\nhttp://y.test/*', '1', 'Current value', 1))
        self.assertEqual(by_manager['Tampermonkey'][:14], (
            _when(2026, 12, 8, 0, 46, 5, 798000), '', '', 'Tampermonkey', 'Tm script', 'ns2', '2.0',
            'http://x.test/b.user.js', 'false', '', 'http://z.test/*', 'u-1',
            "Earlier value (the key's newest record is a deletion)", 1))

    def test_userscript_stored_values(self):
        script = {'meta': {'name': 'Counter'}, 'props': {'id': 3}}
        self._folder(CHROME, 'Local', VIOLENTMONKEY, [
            (b'scr:3', _j(script)), (b'val:3', _j({'visits': 'n1'})), (b'val:3', _j({'visits': 'n2', 'last': 's/a'}))])
        meta = {'origin': 'normal', 'value': {'name': 'Tm script'}}
        self._folder(CHROME, 'Local', TAMPERMONKEY, [
            (b'!extdb.@meta#u-1', _j(meta)),
            (b'!extdb.@st#u-1', _j({'origin': 'normal', 'value': {'data': {'visits': 'n1'}, 'ts': 1796691069775.0}})),
            (b'!extdb.@st#u-1', _j({'origin': 'normal', 'value': {'data': {'visits': 'n1'}, 'ts': 1796691079048.0}})),
            (b'!extdb.@st#u-1', _j({'origin': 'normal', 'value': 'not an object'}))])
        headers, rows, _source, log = self._run('chromiumUserscriptStoredValues')
        self.assertEqual(headers[:8], (('Stored Time (ts)', 'datetime'), 'Manager', 'Script Name', 'Value Name',
                                       'Value (as stored)', 'In Newest Value', ('First Seen Sequence', 'number'),
                                       'Script ID'))
        self.assertEqual(sorted(r[:8] for r in rows if r[1] == 'Violentmonkey'), [
            ('', 'Violentmonkey', 'Counter', 'last', 's/a', 'Yes', 3, '3'),
            ('', 'Violentmonkey', 'Counter', 'visits', 'n1', 'No', 2, '3'),
            ('', 'Violentmonkey', 'Counter', 'visits', 'n2', 'Yes', 3, '3'),
        ])
        # The same value stored again is shown once, with its first time; a newest value of another
        # shape makes membership unknown.
        self.assertEqual([r[:8] for r in rows if r[1] == 'Tampermonkey'], [
            (_when(2026, 12, 8, 0, 51, 9, 775000), 'Tampermonkey', 'Tm script', 'visits', 'n1', UNKNOWN, 2, 'u-1'),
        ])
        self.assertTrue(any('not of the expected shape' in line for line in log))

    def test_violentmonkey_injection_times(self):
        self._folder(CHROME, 'Local', VIOLENTMONKEY, [
            (b'scr:1', _j({'meta': {'name': 'Counter'}})), (b'mod:1', _j(1796691069703.0)),
            (b'mod:1', _j(1796691078998.0)), (b'mod:http://x.test/a.user.js', _j(['Tue', 1.0])),
            (b'mod:2', _j(1796691000000.0)), (b'mod:2', None)])
        headers, rows, _source, _log = self._run('chromiumViolentmonkeyScriptInjections')
        self.assertEqual(headers[:5], (('Injected', 'datetime'), 'Script Name', 'Script ID', 'Record',
                                       ('Sequence', 'number')))
        self.assertEqual([r[:5] for r in rows], [
            (_when(2026, 12, 8, 0, 51, 9, 703000), 'Counter', '1', 'Earlier value', 2),
            (_when(2026, 12, 8, 0, 51, 18, 998000), 'Counter', '1', 'Current value', 3),
            (_when(2026, 12, 8, 0, 50, 0), '', '2', 'Earlier value', 5),
            ('', '', '2', 'Deletion', 6),
        ])


    def test_edge_add_ons_ids_are_read(self):
        self._folder(EDGE, 'Sync', EDGE_IDS['dark_reader'], [(b'disabledFor', _j(['e.test:8767']))])
        self._folder(EDGE, 'Local', EDGE_IDS['ubo_lite'], [
            (b'filteringModeDetails', _j({'none': ['e.test'], 'optimal': ['all-urls']}))])
        self._folder(EDGE, 'Local', EDGE_IDS['leechblock'], [(b'setName1', _j('Edge set')), (b'sites1', _j('e.test'))])
        script = {'config': {'enabled': 1}, 'meta': {'name': 'Vm edge'}, 'props': {'id': 1}}
        self._folder(EDGE, 'Local', EDGE_IDS['violentmonkey'], [(b'scr:1', _j(script))])
        meta = {'value': {'name': 'Tm edge'}}
        self._folder(EDGE, 'Local', EDGE_IDS['tampermonkey'], [(b'!extdb.@meta#u-1', _j(meta))])
        rows = self._run('chromiumDarkReaderSiteLists')[1]
        self.assertEqual([(r[0], r[-1].split('/')[-1]) for r in rows], [('e.test:8767', EDGE_IDS['dark_reader'])])
        rows = self._run('chromiumUBOLiteFilteringModes')[1]
        self.assertEqual(sorted(r[0] for r in rows), ['all-urls', 'e.test'])
        rows = self._run('chromiumLeechBlockBlockSets')[1]
        self.assertEqual([r[5] for r in rows], ['Edge set'])
        rows = self._run('chromiumUserscripts')[1]
        self.assertEqual(sorted((r[3], r[4]) for r in rows), [('Tampermonkey', 'Tm edge'), ('Violentmonkey', 'Vm edge')])

    def test_privacy_badger_seed_comes_from_the_same_extension_id(self):
        seed = {'t.test': ['s1.test']}
        operations = [(b'private_storage', _j({'badgerVersion': '2026.1.1'})),
                      (b'snitch_map', _j({'t.test': ['s1.test', 's2.test']}))]
        self._folder(EDGE, 'Local', EDGE_IDS['badger'], operations)
        # A seed of the same version under the Chrome Web Store id in the same profile is not used.
        chrome_seed = self.root / EDGE / 'Extensions' / BADGER / '2026.1.1_0' / 'data'
        chrome_seed.mkdir(parents=True)
        (chrome_seed / 'seed.json').write_text(json.dumps({'snitch_map': {}}))
        _headers, rows, _source, log = self._run('chromiumPrivacyBadgerLearnedSites')
        self.assertEqual(rows, [])
        self.assertTrue(any('learned sites not separated' in line for line in log))
        edge_seed = self.root / EDGE / 'Extensions' / EDGE_IDS['badger'] / '2026.1.1_0' / 'data'
        edge_seed.mkdir(parents=True)
        (edge_seed / 'seed.json').write_text(json.dumps({'snitch_map': seed}))
        _headers, rows, source, _log = self._run('chromiumPrivacyBadgerLearnedSites')
        self.assertEqual([r[:2] for r in rows], [('t.test', 's2.test')])
        self.assertIn(f"{EDGE_IDS['badger']}/2026.1.1_0/data/seed.json", source)

if __name__ == '__main__':
    unittest.main()
