"""Pin what scripts/artifacts/chromiumExtensionData.py reports from Chromium extension stores.

Extension State comes from the known data windows11_arm_chrome_extensions_k3_known_20261201
(admin/test/data/chromium_extensions, see its README). The other LevelDB folders are written here
by a minimal log writer, and the vendored ccl_leveldb reader is the oracle that reads them back.
Expected values are written out, never read back from the code.
"""
import json
import pathlib
import shutil
import struct
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts import chromiumExtensionData as ext  # pylint: disable=wrong-import-position
from scripts.vendor.ccl.ccl_simplesnappy import check_masked_crc, crc32c  # pylint: disable=wrong-import-position

FIXTURE = REPO_ROOT / 'admin/test/data/chromium_extensions/extension_state_k3'
CHROME = 'Users/kd/AppData/Local/Google/Chrome/User Data/Default'
MAC_CHROME = 'Users/kd/Library/Application Support/Google/Chrome/Default'
EDGE = 'Users/kd/AppData/Local/Microsoft/Edge/User Data/Default'
WEBVIEW = 'Users/kd/AppData/Local/Packages/Example.App_abc/LocalState/EBWebView/Default'
GRAMMARLY = 'kbfnbcaeplbcioakkpcpgfkobkghlhen'
VDH = 'lmjnegcaeklhafolokijcfjliaokphfk'
OTHER = 'aaaabbbbccccddddeeeeffffgggghhhh'


def _varint(value):
    out = bytearray()
    while True:
        byte = value & 0x7F
        value >>= 7
        if value:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            return bytes(out)


def _masked(data):
    crc = crc32c(data)
    crc = ((crc >> 15) | (crc << 17)) & 0xFFFFFFFF
    return (crc + 0xA282EAD8) % 0x100000000


def write_log(folder, operations):
    """Write a LevelDB folder holding one .log of single-entry batches.

    operations: [(key bytes, value bytes or None for a deletion[, sequence number])]; without one
    the sequence number is the operation's position, from 1.
    """
    folder.mkdir(parents=True, exist_ok=True)
    out = bytearray()
    for position, operation in enumerate(operations, start=1):
        key, value = operation[:2]
        seq = operation[2] if len(operation) > 2 else position
        batch = struct.pack('<QI', seq, 1)
        if value is None:
            batch += b'\x00' + _varint(len(key)) + key
        else:
            batch += b'\x01' + _varint(len(key)) + key + _varint(len(value)) + value
        record_type = 1  # a full record
        crc = _masked(bytes([record_type]) + batch)
        assert check_masked_crc(crc, bytes([record_type]) + batch)
        out += struct.pack('<IHB', crc, len(batch), record_type) + batch
    assert len(out) < 32768, 'the writer puts every record in the first block'
    (folder / '000003.log').write_bytes(bytes(out))
    (folder / 'CURRENT').write_bytes(b'MANIFEST-000001\n')


class ExtensionDataTest(unittest.TestCase):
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
        with mock.patch.object(ext, 'logfunc') as log, \
                mock.patch('scripts.chromium.browser_profiles.logfunc'), \
                mock.patch('scripts.macos_plists.logfunc'):
            result = getattr(ext, function).__wrapped__(context)
        return result, [call.args[0] for call in log.call_args_list]

    def _prefs(self, profile, secure, plain=None):
        folder = self.root / profile
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'Secure Preferences').write_text(
            json.dumps({'extensions': {'settings': secure}}), encoding='utf-8')
        if plain is not None:
            (folder / 'Preferences').write_text(
                json.dumps({'extensions': {'settings': plain}}), encoding='utf-8')

    def _extension_state(self, profile):
        shutil.copytree(FIXTURE, self.root / profile / 'Extension State')

    def _grammarly(self, profile):
        tab = lambda url: json.dumps({'id': 7, 'url': url, 'windowId': 3}).encode()  # noqa: E731
        write_log(self.root / profile / 'Local Extension Settings' / GRAMMARLY, [
            (b'activeTab', tab('https://example.com/')),
            (b'version', b'"14.1"'),
            (b'activeTab', tab('https://example.org/')),
            (b'activeTab', tab('')),
            (b'gone', b'1'),
            (b'gone', None),
        ])

    # Extension State from the k3 known data: 13 context_menus writes, then the uninstall deletion.
    def test_context_menus_from_known_data(self):
        self._extension_state(CHROME)
        self._prefs(CHROME, {})
        (headers, rows, source), _log = self._run('chromiumExtensionContextMenus')
        self.assertEqual(headers[2:9], ('Shown Item Titles', 'Hidden Item Titles',
                                        ('Menu Items', 'number'), ('Records', 'number'),
                                        ('First Sequence', 'number'), ('Last Sequence', 'number'),
                                        'Current'))
        self.assertEqual([row[2:9] for row in rows], [
            ('Video Download Helper | No Media', 'n/a (x12)', 14, 11, 1, 13, 'No'),
            ('Video Download Helper | Download: | Welcome - Video Download Helper.mp4',
             'n/a (x11)', 14, 1, 2, 2, 'No'),
            ('Video Download Helper | No Media', 'Welcome - Video Download Helper.mp4 | n/a (x11)',
             14, 1, 3, 3, 'No'),
            ('(deletion record)', '', '', 1, 14, 14, 'Yes'),
        ])
        self.assertTrue(all(row[0] == VDH and row[1] == '' for row in rows))
        self.assertEqual(rows[0][9:12], ('Google Chrome', 'Default', 'kd'))
        self.assertEqual(rows[0][12], CHROME + '/Extension State')
        self.assertEqual(source.split('\n'), [str(self.root / CHROME / 'Secure Preferences'),
                                              str(self.root / CHROME / 'Extension State')])

    def test_grammarly_active_tab_versions(self):
        self._grammarly(CHROME)
        (headers, rows, _source), _log = self._run('chromiumGrammarlyActiveTab')
        self.assertEqual(headers[:5], (('Sequence', 'number'), 'Record', 'URL', 'Tab ID', 'Window ID'))
        self.assertEqual([row[:5] for row in rows], [
            (1, 'Earlier value', 'https://example.com/', 7, 3),
            (3, 'Earlier value', 'https://example.org/', 7, 3),
            (4, 'Current value', '', 7, 3),
        ])

    def test_storage_keys_count_earlier_values_and_report_no_value(self):
        self._grammarly(CHROME)
        self._prefs(CHROME, {GRAMMARLY: {'location': 1, 'manifest': {'name': 'Grammarly'}}})
        (headers, rows, _source), _log = self._run('chromiumExtensionStorageKeys')
        self.assertEqual(headers[:7], ('Extension ID', 'Extension Name', 'Store', 'Key',
                                       'Newest Record', ('Earlier Values', 'number'),
                                       ('Value Size (bytes)', 'number')))
        self.assertEqual([row[:7] for row in rows], [
            (GRAMMARLY, 'Grammarly', 'Local Extension Settings', 'activeTab', 'Live', 2, 35),
            (GRAMMARLY, 'Grammarly', 'Local Extension Settings', 'gone', 'Deleted', 1, ''),
            (GRAMMARLY, 'Grammarly', 'Local Extension Settings', 'version', 'Live', 0, 6),
        ])

    def test_data_without_install_record(self):
        self._extension_state(CHROME)                      # VDH keys only, newest a deletion
        self._grammarly(CHROME)
        write_log(self.root / CHROME / 'Sync Extension Settings' / OTHER, [(b'k', b'1')])
        (self.root / CHROME / 'Extensions' / GRAMMARLY / '14.1_0').mkdir(parents=True)
        (self.root / CHROME / 'Extensions' / GRAMMARLY / '14.1_0' / 'manifest.json').write_text('{}')
        self._prefs(CHROME, {GRAMMARLY: {'location': 1}, VDH: {}}, plain={})
        (headers, rows, _source), _log = self._run('chromiumExtensionDataWithoutInstallRecord')
        self.assertEqual(headers[:4], ('Extension ID', 'Preferences Entries',
                                       'Extension Files Present', 'Data Found In'))
        self.assertEqual([row[:4] for row in rows], [
            (OTHER, 'Secure Preferences: no entry; Preferences: no entry', 'No',
             'Sync Extension Settings'),
            (VDH, 'Secure Preferences: empty object; Preferences: no entry', 'No',
             'Extension State (newest record of every key a deletion)'),
        ])
        self.assertEqual(rows[0][4:], ('Google Chrome', 'Default', 'kd', CHROME))

    def test_two_views_of_one_profile_collapse_and_other_folders_stay_apart(self):
        # The same Mac profile under Users/ and System/Volumes/Data/Users/ is read once, an Edge
        # profile adds its own rows, and a WebView2 folder with the same layout adds nothing.
        self._extension_state(MAC_CHROME)
        self._extension_state('System/Volumes/Data/' + MAC_CHROME)
        self._extension_state(EDGE)
        self._extension_state(WEBVIEW)
        (_headers, rows, _source), _log = self._run('chromiumExtensionContextMenus')
        self.assertEqual(len(rows), 8)
        self.assertEqual(sorted({row[9] for row in rows}), ['Google Chrome', 'Microsoft Edge'])

    def test_opera_opsettings_counts_as_an_install_record(self):
        # Opera keeps its entries in extensions.opsettings (measured on the Opera known data).
        opera = 'Users/kd/AppData/Roaming/Opera Software/Opera Stable/Default'
        write_log(self.root / opera / 'Local Extension Settings' / OTHER, [(b'k', b'1')])
        write_log(self.root / opera / 'Local Extension Settings' / VDH, [(b'k', b'1')])
        (self.root / opera).mkdir(parents=True, exist_ok=True)
        (self.root / opera / 'Secure Preferences').write_text(json.dumps({'extensions': {
            'opsettings': {OTHER: {'location': 5, 'manifest': {'name': 'Opera thing'}}}}}),
            encoding='utf-8')
        (_headers, rows, _source), _log = self._run('chromiumExtensionDataWithoutInstallRecord')
        self.assertEqual([row[0] for row in rows], [VDH])
        (_headers, rows, _source), _log = self._run('chromiumExtensionStorageKeys')
        self.assertEqual(sorted((row[0], row[1]) for row in rows),
                         [(OTHER, 'Opera thing'), (VDH, '')])

    def test_review_fixes(self):
        # Two title lists that render alike stay two rows.
        state = self.root / CHROME / 'Extension State'
        menu = lambda titles: json.dumps([{'title': t} for t in titles]).encode()  # noqa: E731
        write_log(state, [(f'{VDH}.context_menus'.encode(), menu(['A | B', 'C'])),
                          (f'{VDH}.context_menus'.encode(), menu(['A', 'B | C']))])
        (_headers, rows, _source), _log = self._run('chromiumExtensionContextMenus')
        self.assertEqual([(row[2], row[5], row[6]) for row in rows],
                         [('A | B | C', 1, 1), ('A | B | C', 1, 2)])
        # An activeTab value that is not a JSON object is not shown as a URL.
        write_log(self.root / CHROME / 'Local Extension Settings' / GRAMMARLY,
                  [(b'activeTab', b'not json'), (b'activeTab', b'[1, 2]')])
        (_headers, rows, _source), _log = self._run('chromiumGrammarlyActiveTab')
        self.assertEqual([row[:5] for row in rows],
                         [(1, 'Earlier value (does not decode)', '', '', ''),
                          (2, 'Current value (does not decode)', '', '', '')])
        # The manifest behind Extension Files Present is a source; a Preferences file that is
        # not there is "not read", not "no entry".
        manifest = self.root / CHROME / 'Extensions' / OTHER / '1.0_0' / 'manifest.json'
        manifest.parent.mkdir(parents=True)
        manifest.write_text('{}')
        write_log(self.root / CHROME / 'Local Extension Settings' / OTHER, [(b'k', b'1')])
        self._prefs(CHROME, {})
        (_headers, rows, source), _log = self._run('chromiumExtensionDataWithoutInstallRecord')
        row = next(r for r in rows if r[0] == OTHER)
        self.assertEqual(row[1:3], ('Secure Preferences: no entry; Preferences: not read', 'Yes'))
        self.assertIn(str(manifest), source.split('\n'))

    def test_second_review_fixes(self):
        # An id in both settings (empty) and opsettings (with a location) has an install record.
        write_log(self.root / CHROME / 'Local Extension Settings' / OTHER, [(b'k', b'1')])
        (self.root / CHROME / 'Secure Preferences').write_text(json.dumps({'extensions': {
            'settings': {OTHER: {}},
            'opsettings': {OTHER: {'location': 1, 'manifest': {'name': 'Kept'}}}}}),
            encoding='utf-8')
        (_headers, rows, _source), _log = self._run('chromiumExtensionDataWithoutInstallRecord')
        self.assertEqual(rows, [])
        (_headers, rows, _source), _log = self._run('chromiumExtensionStorageKeys')
        self.assertEqual([(row[0], row[1]) for row in rows], [(OTHER, 'Kept')])
        # The same write read twice (same sequence, key and value) is one record.
        folder = self.root / 'dup'
        write_log(folder, [(b'activeTab', b'{}', 5), (b'activeTab', b'{}', 5), (b'activeTab', b'{}', 6)])
        self.assertEqual([r[0] for r in ext._records(folder)], [5, 6])  # pylint: disable=protected-access

    def test_only_the_package_manifest_counts(self):
        nested = self.root / CHROME / 'Extensions' / OTHER / '1.0_0' / 'lib' / 'manifest.json'
        nested.parent.mkdir(parents=True)
        nested.write_text('{}')
        write_log(self.root / CHROME / 'Local Extension Settings' / OTHER, [(b'k', b'1')])
        self._prefs(CHROME, {}, plain={})
        (_headers, rows, _source), _log = self._run('chromiumExtensionDataWithoutInstallRecord')
        self.assertEqual(rows[0][2], 'No')
        package = self.root / CHROME / 'Extensions' / OTHER / '1.0_0' / 'manifest.json'
        package.write_text('{}')
        (_headers, rows, _source), _log = self._run('chromiumExtensionDataWithoutInstallRecord')
        self.assertEqual(rows[0][2], 'Yes')

    def test_preferences_in_an_unexpected_shape_are_not_read(self):
        write_log(self.root / CHROME / 'Local Extension Settings' / OTHER, [(b'k', b'1')])
        self._prefs(CHROME, {}, plain={})
        (self.root / CHROME / 'Preferences').write_text(json.dumps({'extensions': {'settings': []}}),
                                                       encoding='utf-8')
        (_headers, rows, _source), log = self._run('chromiumExtensionDataWithoutInstallRecord')
        self.assertEqual(rows[0][1], 'Secure Preferences: no entry; Preferences: not read')
        self.assertTrue(any('not in the expected shape' in line for line in log))

    def test_fifth_review_fixes(self):
        # A deletion between two writes is its own row, in sequence order.
        key = f'{VDH}.context_menus'.encode()
        menu = json.dumps([{'title': 'A'}]).encode()
        write_log(self.root / CHROME / 'Extension State', [(key, menu), (key, None), (key, menu)])
        (_headers, rows, _source), _log = self._run('chromiumExtensionContextMenus')
        self.assertEqual([(row[2], row[5], row[6], row[7], row[8]) for row in rows],
                         [('A', 2, 1, 3, 'Yes'), ('(deletion record)', 1, 2, 2, 'No')])
        # activeTab fields of the wrong type are left blank and logged.
        write_log(self.root / CHROME / 'Local Extension Settings' / GRAMMARLY,
                  [(b'activeTab', json.dumps({'id': [1], 'url': {'a': 1}, 'windowId': True}).encode())])
        (_headers, rows, _source), log = self._run('chromiumGrammarlyActiveTab')
        self.assertEqual(rows[0][:5], (1, 'Current value', '', '', ''))
        self.assertEqual(sum('activeTab seq 1' in line for line in log), 3)

    def test_profile_without_preferences(self):
        write_log(self.root / CHROME / 'Local Extension Settings' / OTHER, [(b'k', b'1')])
        (_headers, rows, _source), _log = self._run('chromiumExtensionDataWithoutInstallRecord')
        self.assertEqual(rows[0][1], 'no Preferences or Secure Preferences file read for this profile')

    def test_menu_titles_helpers(self):
        value = json.dumps([{'title': 'A'}, {'title': 'n/a', 'visible': False},
                            {'title': 'n/a', 'visible': False}, {'type': 'separator'},
                            {'title': 'B', 'visible': True}]).encode()
        shown, hidden, items = ext._menu_titles(value, 'w', 'l')  # pylint: disable=protected-access
        self.assertEqual((shown, hidden, items), (('A', 'B'), ('n/a', 'n/a'), 5))
        self.assertEqual((ext._collapse(shown), ext._collapse(hidden)), ('A | B', 'n/a (x2)'))  # pylint: disable=protected-access
        with mock.patch.object(ext, 'logfunc'):
            self.assertIsNone(ext._menu_titles(b'{"a": 1}', 'w', 'l'))  # pylint: disable=protected-access
            self.assertIsNone(ext._menu_titles(b'not json', 'w', 'l'))  # pylint: disable=protected-access


if __name__ == '__main__':
    unittest.main()
