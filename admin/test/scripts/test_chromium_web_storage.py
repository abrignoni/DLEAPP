"""Pin how scripts/chromium/web_storage.py splits storage keys, decodes the metadata records and
locates the Local Storage and Service Worker folders. The expected values are written out, never
read back from the code.
"""
import pathlib
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.chromium import browser_profiles  # pylint: disable=wrong-import-position
from scripts.chromium import web_storage  # pylint: disable=wrong-import-position


class StorageKeyTest(unittest.TestCase):
    def test_unpartitioned(self):
        self.assertEqual(web_storage.split_storage_key('https://example.com'),
                         ('https://example.com', '', ''))

    def test_top_level_site(self):
        self.assertEqual(web_storage.split_storage_key('https://a.example/^0https://b.example'),
                         ('https://a.example', 'https://b.example', ''))

    def test_nonce_is_kept_as_stored(self):
        self.assertEqual(web_storage.split_storage_key('https://a.example/^112345^267890'),
                         ('https://a.example', '', '^112345^267890'))

    def test_ancestor_chain_bit_is_kept_as_stored(self):
        self.assertEqual(web_storage.split_storage_key('https://a.example/^0https://b.example^31'),
                         ('https://a.example', '', '^0https://b.example^31'))


class ProtoTest(unittest.TestCase):
    def test_write_metadata(self):
        # last_modified = 13377000000000000 (field 1, varint), size_bytes = 300 (field 2, varint)
        value = bytes([0x08]) + _varint(13377000000000000) + bytes([0x10]) + _varint(300)
        fields = web_storage.proto_fields(value)
        self.assertEqual(fields, {1: 13377000000000000, 2: 300})
        self.assertEqual(str(browser_profiles.webkit_time(web_storage.signed64(fields[1]))),
                         '2024-11-25 09:20:00+00:00')

    def test_strings(self):
        value = bytes([0x12, 3]) + b'abc' + bytes([0x38]) + _varint(5)
        self.assertEqual(web_storage.proto_fields(value), {2: b'abc', 7: 5})

    def test_truncated(self):
        with self.assertRaises(web_storage.ProtoError):
            web_storage.proto_fields(bytes([0x12, 5]) + b'ab')

    def test_negative_int64(self):
        self.assertEqual(web_storage.signed64((1 << 64) - 1), -1)


class LocateTest(unittest.TestCase):
    def test_profile_folder(self):
        located = browser_profiles.locate(
            'C/Users/a/AppData/Local/Google/Chrome/User Data/Profile 2/Local Storage/leveldb')
        self.assertEqual(located[:3], ('Google Chrome', 'Profile 2', 'a'))
        self.assertEqual(located[4], web_storage.LOCAL_STORAGE)

    def test_opera_root_profile(self):
        located = browser_profiles.locate(
            'C/Users/a/AppData/Roaming/Opera Software/Opera Stable/Service Worker/Database')
        self.assertEqual(located[:3], ('Opera', 'Opera Stable', 'a'))
        self.assertEqual(located[4], web_storage.SERVICE_WORKER)

    def test_electron_folder_is_not_a_profile(self):
        self.assertIsNone(browser_profiles.locate('C/Users/a/AppData/Roaming/discord/Local Storage/leveldb'))


class SessionStorageKeyTest(unittest.TestCase):
    SESSION = 'a' * 8 + '_' + 'b' * 4 + '_' + 'c' * 4 + '_' + 'd' * 4 + '_' + 'e' * 12

    def test_namespace_record(self):
        raw = ('namespace-' + self.SESSION + '-https://a.example/').encode()
        self.assertEqual(web_storage.session_namespace_key(raw), (self.SESSION, 'https://a.example/'))

    def test_partitioned_storage_key_keeps_its_dashes(self):
        raw = ('namespace-' + self.SESSION + '-https://a-b.example/^0https://c-d.example').encode()
        self.assertEqual(web_storage.session_namespace_key(raw),
                         (self.SESSION, 'https://a-b.example/^0https://c-d.example'))

    def test_chromium_65_dummy_records(self):
        self.assertEqual(web_storage.session_namespace_key(('namespace-' + self.SESSION + '-').encode()),
                         (self.SESSION, ''))
        self.assertIsNone(web_storage.session_namespace_key(b'namespace-'))

    def test_map_record(self):
        self.assertEqual(web_storage.session_map_key(b'map-12-some-key'), ('12', b'some-key'))

    def test_chromium_65_reference_count_record(self):
        self.assertEqual(web_storage.session_map_key(b'map-12-'), ('12', b''))

    def test_other_keys(self):
        self.assertIsNone(web_storage.session_map_key(b'next-map-id'))
        self.assertIsNone(web_storage.session_namespace_key(b'version'))


class StorageTextTest(unittest.TestCase):
    def test_session_value_is_utf16_without_a_format_byte(self):
        self.assertEqual(web_storage.session_storage_value('h\u00e9'.encode('utf-16-le')), ('h\u00e9', True))

    def test_session_value_of_odd_length_is_hex(self):
        self.assertEqual(web_storage.session_storage_value(b'abc'), ('616263', False))

    def test_session_key_is_utf8(self):
        self.assertEqual(web_storage.session_storage_key('k\u00e9'.encode('utf-8')), ('k\u00e9', True))
        self.assertEqual(web_storage.session_storage_key(b'\xff'), ('ff', False))

    def test_local_storage_utf16(self):
        self.assertEqual(web_storage.local_storage_text(b'\x00' + 'v\u00e9'.encode('utf-16-le')),
                         ('v\u00e9', True))

    def test_local_storage_latin1(self):
        # 0xC3 0xA9 is valid UTF-8 for one character, but a Latin-1 value is two characters
        self.assertEqual(web_storage.local_storage_text(b'\x01\xc3\xa9'), ('\u00c3\u00a9', True))

    def test_local_storage_unknown_format_byte_is_hex(self):
        self.assertEqual(web_storage.local_storage_text(b'\x02ab'), ('026162', False))

    def test_local_storage_odd_utf16_is_hex(self):
        self.assertEqual(web_storage.local_storage_text(b'\x00abc'), ('00616263', False))

    def test_unpaired_surrogate_is_hex_not_replaced(self):
        lone = b'\x00\xd8'  # U+D800 alone, little-endian
        self.assertEqual(web_storage.session_storage_value(lone), ('00d8', False))
        self.assertEqual(web_storage.local_storage_text(b'\x00' + lone), ('0000d8', False))

    def test_local_storage_empty(self):
        self.assertEqual(web_storage.local_storage_text(b''), ('', True))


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


class HexFieldsTest(unittest.TestCase):
    def test_names_each_field_shown_in_hexadecimal(self):
        from scripts.artifacts import chromiumWebStorage  # pylint: disable=import-outside-toplevel
        hex_fields = chromiumWebStorage._hex_fields  # pylint: disable=protected-access
        self.assertEqual(hex_fields(True, True), '')
        self.assertEqual(hex_fields(False, True), 'Key')
        self.assertEqual(hex_fields(True, False), 'Value')
        self.assertEqual(hex_fields(False, False), 'Key, Value')


if __name__ == '__main__':
    unittest.main()
