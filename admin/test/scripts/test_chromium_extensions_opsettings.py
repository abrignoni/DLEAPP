"""Pin that scripts/artifacts/chromiumExtensions.py reports Opera's extensions.opsettings entries.

Opera and Opera GX keep their extension entries in extensions.opsettings with the same location
and manifest keys as extensions.settings (measured on the Opera known data). Expected values are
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
        self.assertEqual([(row[3], row[4], row[6], row[11]) for row in rows], [
            ('a' * 32, 'Opera AI', 'INTERNAL (1)', 'Secure Preferences (extensions.opsettings)'),
            ('b' * 32, 'Twitch', 'EXTERNAL_PREF_DOWNLOAD (6)', 'Secure Preferences (extensions.opsettings)'),
        ])
        self.assertTrue(any('1 component entries' in line for line in log))

    def test_settings_rows_keep_the_plain_file_name(self):
        self._secure_preferences(CHROME, {'settings': {
            'd' * 32: {'location': 1, 'manifest': {'name': 'Grammarly', 'version': '14'}}}})
        (_headers, rows, _source), _log = self._run()
        self.assertEqual([(row[4], row[11]) for row in rows], [('Grammarly', 'Secure Preferences')])


if __name__ == '__main__':
    unittest.main()
