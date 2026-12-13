"""Pin how the fish history artifact reads fish history files."""
import os
import pathlib
import sys
import tempfile
import unittest
from collections import Counter
from datetime import datetime, timezone
from fnmatch import fnmatch
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

# pylint: disable=wrong-import-position
from scripts.artifacts import fishHistory
# pylint: enable=wrong-import-position


def utc(second):
    return datetime(2026, 12, 13, 7, 0, second, tzinfo=timezone.utc)


HISTORY = (b'- cmd: echo one\n'
           b'  when: 1797145205\n'
           b'- cmd: for i in 1 2\\necho $i\\nend\n'
           b'  when: 1797145209\n'
           b'  added_when: 1797145201\n'
           b'- cmd: cat a.txt "b c"; printf \'x\\\\ny\'\n'
           b'  when: 1797145210\n'
           b'  paths:\n'
           b'    - a.txt\n'
           b'    - "b c"\n'
           b'- cmd: echo key: value # - cmd: fake\n'
           b'  when: 1797145211\n')


def read(data):
    counts = Counter()
    return fishHistory.history_entries(data, counts), counts


class ParseTest(unittest.TestCase):
    def test_entries(self):
        entries, counts = read(HISTORY)
        self.assertEqual(entries, [
            ('echo one', utc(5), '', []),
            ('for i in 1 2\necho $i\nend', utc(9), utc(1), []),
            ('cat a.txt "b c"; printf \'x\\ny\'', utc(10), '', ['a.txt', '"b c"']),
            ('echo key: value # - cmd: fake', utc(11), '', [])])
        self.assertEqual(counts, {})

    def test_a_line_after_the_paths_is_still_read(self):
        entries, _counts = read(b'- cmd: ls /tmp\n  paths:\n    - /tmp\n  when: 1797145205\n')
        self.assertEqual(entries, [('ls /tmp', utc(5), '', ['/tmp'])])

    def test_a_last_line_with_no_line_end_is_read_and_counted(self):
        entries, counts = read(b'- cmd: ls\n  when: 1797145205')
        self.assertEqual(entries, [('ls', utc(5), '', [])])
        self.assertEqual(counts, {'files whose last line has no line end': 1})

    def test_lines_outside_an_entry_are_counted(self):
        entries, counts = read(b'\0\0\0\n- cmd: ls\n  when: 1797145205\nwhoami\n')
        self.assertEqual([entry[0] for entry in entries], ['ls'])
        self.assertEqual(counts, {'lines outside an entry, not reported': 2})

    def test_a_time_that_cannot_be_read_is_blank(self):
        for value in (b'', b'soon', b'99999999999999999999'):
            entries, _counts = read(b'- cmd: ls\n  when: ' + value + b'\n')
            self.assertEqual(entries, [('ls', '', '', [])])

    def test_a_time_before_1970(self):
        entries, _counts = read(b'- cmd: ls\n  when: -1\n')
        self.assertEqual(entries[0][1], datetime(1969, 12, 31, 23, 59, 59, tzinfo=timezone.utc))

    def test_text_that_is_not_utf8_shows_the_replacement_character(self):
        self.assertEqual(read(b'- cmd: echo caf\xe9\n')[0][0][0], 'echo caf�')

    def test_an_empty_file(self):
        self.assertEqual(read(b''), ([], {}))


class FakeContext:
    def __init__(self, files, root):
        self.files = files
        self.root = root

    def get_files_found(self):
        return self.files

    def get_relative_path(self, path):
        return os.path.relpath(path, self.root)


class ArtifactTest(unittest.TestCase):
    def test_paths(self):
        pattern = fishHistory.__artifacts_v2__['fishHistory']['paths'][0]
        for path, matches in (('x/home/a/.local/share/fish/fish_history', True),
                              ('x/home/a/.local/share/fish/work_history', True),
                              ('x/home/a/.config/fish/config.fish', False),
                              ('x/home/a/.zsh_history', False),
                              ('x/home/a/starfish/old_history', False)):
            self.assertEqual(fnmatch(path, pattern), matches, path)

    def test_each_file_is_read_and_named(self):
        with tempfile.TemporaryDirectory() as root:
            files = []
            for user, name, data in (('b', 'fish_history', b'- cmd: whoami\n  when: 1797145205\n'),
                                     ('a', 'work_history', HISTORY), ('c', 'fish_history', b'')):
                path = os.path.join(root, 'home', user, '.local', 'share', 'fish', name)
                os.makedirs(os.path.dirname(path))
                with open(path, 'wb') as handle:
                    handle.write(data)
                files.append(path)
            with mock.patch.object(fishHistory, 'logfunc') as log:
                headers, rows, source = fishHistory.fishHistory.__wrapped__(FakeContext(files, root))
        self.assertEqual(len(headers), len(rows[0]))
        self.assertEqual(rows[2][:4], (utc(10), '', 'cat a.txt "b c"; printf \'x\\ny\'', 'a.txt\n"b c"'))
        self.assertEqual(rows[-1], (utc(5), '', 'whoami', '', os.path.relpath(files[0], root)))
        self.assertEqual(source.split('\n'), [files[1], files[0]])
        log.assert_not_called()


if __name__ == '__main__':
    unittest.main()
