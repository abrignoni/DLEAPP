"""Tests for scripts/chromium/local_storage.py, the Local Storage reader the app artifacts share.

LevelDB folders are written by the minimal log writer in test_chromium_extension_data.py and read
back by the vendored ccl_leveldb reader.
"""

import importlib.util
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.chromium import local_storage  # pylint: disable=wrong-import-position

_decode = local_storage._decode  # pylint: disable=protected-access

_spec = importlib.util.spec_from_file_location(
    'extension_data_tests', pathlib.Path(__file__).with_name('test_chromium_extension_data.py'))
_helpers = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_helpers)
write_log = _helpers.write_log

ORIGIN = 'https://example.test'


def _key(name_bytes):
    return b'_' + ORIGIN.encode() + b'\x00' + name_bytes


class FormatByteTest(unittest.TestCase):
    def test_latin1_bytes_that_are_also_utf8_read_as_latin1(self):
        # 0xC3 0xA9 is two Latin-1 characters; read as UTF-8 it would be one
        self.assertEqual(_decode(b'\x01\xc3\xa9'), ('Ã©', True))

    def test_utf16_reads_as_utf16(self):
        self.assertEqual(_decode(b'\x00' + 'ké'.encode('utf-16-le')), ('ké', True))

    def test_unknown_format_byte_is_hex(self):
        self.assertEqual(_decode(b'\x05ab'), ('056162', False))

    def test_odd_length_utf16_is_hex(self):
        self.assertEqual(_decode(b'\x00a'), ('0061', False))

    def test_empty_is_empty(self):
        self.assertEqual(_decode(b''), ('', True))


class ReadRecordsTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.folder = pathlib.Path(self._tmp.name) / 'Default' / 'Local Storage' / 'leveldb'

    def tearDown(self):
        self._tmp.cleanup()

    def _read(self, operations):
        write_log(self.folder, operations)
        with mock.patch('scripts.ilapfuncs.logfunc') as logfunc:
            records = list(local_storage.read_records(str(self.folder)))
        return records, logfunc

    def test_decoded_record_has_no_undecoded_field_and_logs_nothing(self):
        records, logfunc = self._read([(_key(b'\x01name'), b'\x01caf\xe9')])
        self.assertEqual([(r.origin, r.key, r.value, r.undecoded) for r in records],
                         [(ORIGIN, 'name', 'café', '')])
        logfunc.assert_not_called()

    def test_undecoded_fields_are_named_and_counted(self):
        records, logfunc = self._read([(_key(b'\x07k'), b'\x00a'), (_key(b'\x01ok'), b'\x09v')])
        self.assertEqual(sorted((r.key, r.value, r.undecoded) for r in records),
                         [('076b', '0061', 'Key, Value'), ('ok', '0976', 'Value')])
        logfunc.assert_called_once()
        self.assertIn(': 3 key name(s) or value(s)', logfunc.call_args[0][0])
        self.assertTrue(logfunc.call_args[0][0].startswith('Local Storage .../Default/Local Storage/leveldb: '))
        self.assertNotIn(self._tmp.name, logfunc.call_args[0][0])


if __name__ == '__main__':
    unittest.main()
