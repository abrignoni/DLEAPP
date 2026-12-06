"""Pin the Body File column of scripts/artifacts/chromiumCacheRecords.py.

Body File is the base name of the file the entry's stream 1 address points to: f_<6 hex digits> for
an external body, data_<n> for a body held in a block file, blank when the stored body size is 0.
Expected values are written out, never read back from the code.
"""
import os
import pathlib
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from scripts.artifacts import chromiumCacheRecords as module  # pylint: disable=wrong-import-position
import test_discord_blockfile_cache as fixture  # pylint: disable=wrong-import-position

PROFILE = os.path.join('Users', 'kd', 'AppData', 'Local', 'Google', 'Chrome', 'User Data', 'Default',
                       'Cache', 'Cache_Data')
BIG = b'A' * 20000


class BodyFileTest(unittest.TestCase):
    def test_each_row_names_the_file_that_holds_its_body(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = os.path.join(tmp, PROFILE)
            cache = fixture.BlockfileCache(folder)
            cache.add('https://kd.test/big.png', BIG, 'image/png', external_body=True, bucket=0)
            cache.add('https://kd.test/small.js', b'var a=1;', 'text/javascript', bucket=1)
            cache.add('https://kd.test/empty', b'', 'text/plain', status=204, bucket=2)
            files = cache.write()
            context = SimpleNamespace(
                get_files_found=lambda: files,
                get_relative_path=lambda p: pathlib.Path(p).relative_to(tmp).as_posix())
            with mock.patch.object(module, 'logfunc'), mock.patch('scripts.chromium.browser_profiles.logfunc'):
                headers, rows, _source = module.chromiumCacheRecords.__wrapped__(context)
        column = headers.index('Body File')
        self.assertEqual(headers[column - 1], 'Body Size (bytes)')
        got = {row[headers.index('URL')]: (row[column], row[column - 1]) for row in rows}
        self.assertEqual(got, {
            'https://kd.test/big.png': ('f_000001', 20000),
            'https://kd.test/small.js': ('data_2', 8),
            'https://kd.test/empty': ('', 0),
        })


if __name__ == '__main__':
    unittest.main()
