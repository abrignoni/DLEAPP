"""Pin that scripts/artifacts/chromiumExtensions.py reports Opera's extensions.opsettings entries.

On the Opera known data, Opera and Opera GX kept their extension entries in extensions.opsettings,
with the same location and manifest keys as extensions.settings. Expected values are
written out, never read back from the code.
"""
import json
import pathlib
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts import chromiumExtensions as ext  # pylint: disable=wrong-import-position

OPERA = 'Users/kd/AppData/Roaming/Opera Software/Opera GX Stable/Default'
CHROME = 'Users/kd/AppData/Local/Google/Chrome/User Data/Default'


class OpsettingsTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _secure_preferences(self, profile, extensions):
        folder = self.root / profile
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'Secure Preferences').write_text(json.dumps({'extensions': extensions}),
                                                   encoding='utf-8')

    def _preferences(self, profile, extensions):
        folder = self.root / profile
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'Preferences').write_text(json.dumps({'extensions': extensions}), encoding='utf-8')

    def _run(self):
        context = SimpleNamespace(
            get_files_found=lambda: sorted(str(p) for p in self.root.rglob('*') if p.is_file()),
            get_relative_path=lambda p: pathlib.Path(p).relative_to(self.root).as_posix())
        with mock.patch.object(ext, 'logfunc') as log, \
                mock.patch('scripts.chromium.browser_profiles.logfunc'), \
                mock.patch('scripts.macos_plists.logfunc'):
            result = ext.chromiumExtensions.__wrapped__(context)
        return result, [call.args[0] for call in log.call_args_list]

    def test_opsettings_entries_are_reported_and_components_left_out(self):
        self._secure_preferences(OPERA, {'opsettings': {
            'a' * 32: {'location': 1, 'manifest': {'name': 'Opera AI', 'version': '1.0'}},
            'b' * 32: {'location': 6, 'manifest': {'name': 'Twitch', 'version': '2.0'}},
            'c' * 32: {'location': 5, 'manifest': {'name': 'Component'}},
        }})
        (_headers, rows, _source), log = self._run()
        self.assertEqual([(row[3], row[4], row[6], row[13]) for row in rows], [
            ('a' * 32, 'Opera AI', 'INTERNAL (1)', 'Secure Preferences (extensions.opsettings)'),
            ('b' * 32, 'Twitch', 'EXTERNAL_PREF_DOWNLOAD (6)', 'Secure Preferences (extensions.opsettings)'),
        ])
        self.assertTrue(any('1 component entries' in line for line in log))

    def test_settings_rows_keep_the_plain_file_name(self):
        self._secure_preferences(CHROME, {'settings': {
            'd' * 32: {'location': 1, 'manifest': {'name': 'Grammarly', 'version': '14'}}}})
        (_headers, rows, _source), _log = self._run()
        self.assertEqual([(row[4], row[13]) for row in rows], [('Grammarly', 'Secure Preferences')])

    def test_unpacked_entry_shows_stored_path_and_developer_mode(self):
        self._secure_preferences(CHROME, {
            'ui': {'developer_mode': True},
            'settings': {
                'e' * 32: {'location': 4, 'path': 'C:\\\\work\\\\myext'},
                'f' * 32: {'location': 1, 'path': 'f' * 32 + '\\\\1.0_0',
                           'manifest': {'name': 'Stored', 'version': '1'}}}})
        (headers, rows, _source), _log = self._run()
        self.assertEqual(headers[7], 'Path (as stored)')
        self.assertEqual(headers[12], 'Developer Mode')
        self.assertEqual([(row[3], row[6], row[7], row[12]) for row in rows], [
            ('e' * 32, 'UNPACKED (4)', 'C:\\\\work\\\\myext', 'Yes'),
            ('f' * 32, 'INTERNAL (1)', 'f' * 32 + '\\\\1.0_0', 'Yes')])

    def test_developer_mode_is_per_file_and_blank_or_no_as_stored(self):
        self._secure_preferences(CHROME, {'ui': {'developer_mode': False},
                                          'settings': {'a' * 32: {'location': 4, 'path': '/x'}}})
        (_headers, rows, _source), _log = self._run()
        self.assertEqual([row[12] for row in rows], ['No'])
        self._tmp.cleanup()
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)
        self._secure_preferences(CHROME, {'settings': {'a' * 32: {'location': 4, 'path': '/x'}}})
        (_headers, rows, _source), _log = self._run()
        self.assertEqual([(row[7], row[12]) for row in rows], [('/x', '')])

    def test_two_files_in_one_profile_each_keep_their_own_developer_mode(self):
        self._preferences(CHROME, {'ui': {'developer_mode': False},
                                   'settings': {'a' * 32: {'location': 8, 'path': '/plain'}}})
        self._secure_preferences(CHROME, {'ui': {'developer_mode': True},
                                          'settings': {'b' * 32: {'location': 4, 'path': '/secure'}}})
        (_headers, rows, _source), _log = self._run()
        self.assertEqual(sorted((row[3], row[6], row[7], row[12], row[13]) for row in rows), [
            ('a' * 32, 'COMMAND_LINE (8)', '/plain', 'No', 'Preferences'),
            ('b' * 32, 'UNPACKED (4)', '/secure', 'Yes', 'Secure Preferences')])


if __name__ == '__main__':
    unittest.main()
