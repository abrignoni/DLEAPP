"""Pin how the Atuin history artifact reads history.db, new and old layouts."""
import os
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from fnmatch import fnmatch
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

# pylint: disable=wrong-import-position
from scripts.artifacts import atuinHistory
# pylint: enable=wrong-import-position

OLD = ('CREATE TABLE history (id text primary key, timestamp integer not null, duration integer not null, '
       'exit integer not null, command text not null, cwd text not null, session text not null, '
       'hostname text not null, deleted_at integer, unique(timestamp, cwd, command))')
NEW = ('author text', 'intent text', 'shell text', 'author_kind integer')
SECOND = 1797145200000000000


def utc(second, microsecond=0):
    return datetime(2026, 12, 13, 7, 0, second, microsecond, tzinfo=timezone.utc)


class FakeContext:
    def __init__(self, files, root):
        self.files = files
        self.root = root

    def get_files_found(self):
        return self.files

    def get_relative_path(self, path):
        return os.path.relpath(path, self.root)


class ArtifactTest(unittest.TestCase):
    def setUp(self):
        # pylint: disable-next=consider-using-with
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = folder.name
        quiet = mock.patch('scripts.ilapfuncs.logfunc')
        quiet.start()
        self.addCleanup(quiet.stop)

    def store(self, user, rows, new=True):
        path = os.path.join(self.root, 'home', user, '.atuin', 'data', 'history.db')
        os.makedirs(os.path.dirname(path))
        db = sqlite3.connect(path)
        db.execute(OLD)
        for column in NEW if new else ():
            db.execute(f'ALTER TABLE history ADD COLUMN {column}')
        for row in rows:
            db.execute(f'INSERT INTO history VALUES ({",".join("?" * len(row))})', row)
        db.commit()
        db.close()
        return path

    def run_on(self, *files):
        with mock.patch.object(atuinHistory, 'logfunc') as log:
            headers, rows, source = atuinHistory.atuinHistory.__wrapped__(FakeContext(list(files), self.root))
        names = [header[0] if isinstance(header, tuple) else header for header in headers]
        return [dict(zip(names, row)) for row in rows], source, log

    def test_statuses_and_values(self):
        path = self.store('a', [
            ('1', SECOND + 1_234_567_899, 3_028_118_252, 1, 'false', '/tmp', 's', 'host:a', None, 'a', None, 'fish', None),
            ('2', SECOND + 2 * 10**9, -1, -1, 'sleep 9', '/tmp', 's', 'host:a', None, 'codex', 'why', 'fish', 2),
            ('3', SECOND + 3 * 10**9, -1, -1, 'ls', 'unknown', 's', 'host:a', None, 'a', None, 'bash', 1),
            ('4', SECOND + 4 * 10**9, 5, 0, 'Xy' * 16, '/tmp', 's', 'host:a', SECOND + 5 * 10**9, 'a', None, 'zsh', 9),
            ('5', SECOND + 6 * 10**9, 5, -1, 'odd', '/tmp', 's', 'host:a', None, 'a', None, 'zsh', None)])
        rows, source, log = self.run_on(path, path + '-wal', path + '-shm')
        self.assertEqual([row['Status'] for row in rows],
                         ['Finished', 'No end recorded', 'Imported from another history',
                          'Deleted, command text overwritten', 'Finished'])
        self.assertEqual([row['Exit Code'] for row in rows], [1, '', '', 0, -1])
        self.assertEqual([row['Duration (Seconds)'] for row in rows], [3.028, '', '', 0.0, 0.0])
        self.assertEqual([row['Author Kind'] for row in rows], ['', 'Agent', 'User', 9, ''])
        self.assertEqual(rows[0]['Time (UTC)'], utc(1, 234567))
        self.assertEqual([row['Deleted (UTC)'] for row in rows], ['', '', '', utc(5), ''])
        self.assertEqual((rows[1]['Author'], rows[1]['Intent'], rows[1]['Host and User']), ('codex', 'why', 'host:a'))
        self.assertEqual(source, path)
        log.assert_not_called()

    def test_an_older_database_has_blanks_for_the_columns_it_lacks(self):
        path = self.store('a', [('1', SECOND, 5, 0, 'ls', '/tmp', 's', 'host:a', None)], new=False)
        rows, _source, _log = self.run_on(path)
        self.assertEqual([rows[0][name] for name in ('Command', 'Shell', 'Author', 'Author Kind', 'Intent')],
                         ['ls', '', '', '', ''])

    def test_two_users_are_kept_apart_and_a_foreign_database_is_logged(self):
        record = ('1', SECOND, 5, 0, 'ls', '/tmp', 's', 'host:a', None)
        first, second = self.store('a', [record], new=False), self.store('b', [record], new=False)
        other = os.path.join(self.root, 'other', 'atuin', 'history.db')
        os.makedirs(os.path.dirname(other))
        db = sqlite3.connect(other)
        db.execute('CREATE TABLE visits (id)')
        db.commit()
        db.close()
        rows, source, log = self.run_on(second, other, first)
        self.assertEqual([row['Source File'] for row in rows],
                         [os.path.relpath(path, self.root) for path in (first, second)])
        self.assertEqual(source.split('\n'), [first, second])
        self.assertIn('no history table', log.call_args.args[0])

    def test_paths(self):
        patterns = atuinHistory.__artifacts_v2__['atuinHistory']['paths']
        for path, matches in (('x/home/a/.atuin/data/history.db', True),
                              ('x/home/a/.atuin/data/history.db-wal', True),
                              ('x/home/a/.local/share/atuin/history.db', True),
                              ('x/home/a/.local/share/atuin/records.db', False),
                              ('x/home/a/.config/other/history.db', False)):
            self.assertEqual(any(fnmatch(path, pattern) for pattern in patterns), matches, path)


if __name__ == '__main__':
    unittest.main()
