"""Pin how the team name in a Wire desktop log is read. Every value is made up."""
import pathlib
import sys
import tempfile
import unittest
from types import SimpleNamespace

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts import wireAppLog  # pylint: disable=wrong-import-position


class TeamName(unittest.TestCase):

    def name(self, stored):
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / 'electron.log'
            path.write_text('[2026-01-02 03:04:05] @wireapp/desktop\n{"wire.webapp.team.info": '
                            f'"{{\\"name\\":\\"{stored}\\"}}"}}\n', encoding='utf-8')
            context = SimpleNamespace(get_files_found=lambda: [str(path)])
            rows = wireAppLog.wireDesktopEnvironment.__wrapped__(context)[1]
        return [row[1] for row in rows if row[0] == 'Team Name']

    def test_plain_text_and_escapes_read_the_same(self):
        for stored in ('é 🎧', '\\u00e9 \\ud83c\\udfa7', '\\\\u00e9 \\\\ud83c\\\\udfa7'):
            self.assertEqual(self.name(stored), ['é 🎧'])

    def test_half_a_character_is_shown_as_an_escape(self):
        self.assertEqual(self.name('é \\\\ud83c'), ['é \\ud83c'])


if __name__ == '__main__':
    unittest.main()
