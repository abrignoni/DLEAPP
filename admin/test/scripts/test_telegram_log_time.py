"""The Telegram Desktop log gives no zone, so its time is text and not a datetime."""
import pathlib
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts.telegramLogs import telegramLogs  # noqa: E402  pylint: disable=wrong-import-position


class FakeContext:
    def __init__(self, files):
        self.files = files

    def get_files_found(self):
        return self.files

    @staticmethod
    def get_relative_path(value):
        return pathlib.Path(value).name


class TelegramLogTimeTest(unittest.TestCase):
    def test_time_is_text_and_rows_are_sorted_by_it(self):
        with tempfile.TemporaryDirectory() as folder:
            log = pathlib.Path(folder) / 'log.txt'
            log.write_text('[2020.01.02 03:04:05] Launched version: 2\n'
                           '[2019.12.31 23:59:59] Launched version: 1\n', encoding='utf-8')
            headers, rows, _ = telegramLogs.__wrapped__(FakeContext([str(log)]))
        self.assertEqual(headers[0], 'Timestamp')
        self.assertEqual([row[0] for row in rows], ['2019-12-31 23:59:59', '2020-01-02 03:04:05'])


if __name__ == '__main__':
    unittest.main()
