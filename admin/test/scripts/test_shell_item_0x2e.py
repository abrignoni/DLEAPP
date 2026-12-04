"""Pin how 0x2e shell items holding a GUID at byte 4 are named, in scripts/windows_lnk.py and in
windowsShellbags.py. The shapes are those seen on corpus images: 20 bytes with byte 3 0x80 or 0x00
(22 with the terminator a registry value carries), and a longer one with byte 3 0x80 followed by an
extension block, as Eric Zimmerman's ExtensionBlocks ShellBag0x2e.cs reads them."""
import pathlib
import struct
import sys
import unittest
import uuid

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

# pylint: disable=wrong-import-position,protected-access
from scripts import windows_lnk
from scripts.artifacts import windowsShellbags
# pylint: enable=wrong-import-position

DOWNLOADS = uuid.UUID('088e3905-0323-4b02-9826-5d99428e115f')
CONTROL_PANEL = uuid.UUID('21ec2020-3aea-1069-a2dd-08002b30309d')
UNLISTED = uuid.UUID('00112233-4455-6677-8899-aabbccddeeff')


def item(guid, byte3=0x80, tail=b''):
    body = bytes([0x2e, byte3]) + guid.bytes_le + tail
    return struct.pack('<H', len(body) + 2) + body


class ShellItem0x2eTest(unittest.TestCase):
    def names(self, data):
        return windows_lnk._shell_item_name(data), windowsShellbags._shell_item(data)[0]

    def test_a_listed_guid_is_named(self):
        self.assertEqual(self.names(item(DOWNLOADS)), ('Downloads', 'Downloads'))
        self.assertEqual(self.names(item(DOWNLOADS) + b'\x00\x00'), ('Downloads', 'Downloads'))

    def test_byte_three_zero_at_twenty_bytes_still_holds_a_guid(self):
        self.assertEqual(self.names(item(CONTROL_PANEL, byte3=0x00)), ('Control Panel', 'Control Panel'))

    def test_an_extension_block_after_the_guid_is_read_when_byte_three_is_0x80(self):
        tail = b'\x26\x00\x01\x00\x26\x00\xef\xbe' + bytes(30)
        self.assertEqual(self.names(item(DOWNLOADS, tail=tail)), ('Downloads', 'Downloads'))

    def test_an_unlisted_guid_is_shown_raw(self):
        self.assertEqual(self.names(item(UNLISTED)), ('{%s}' % UNLISTED,) * 2)

    def test_a_longer_item_without_0x80_is_not_read_as_a_guid(self):
        data = item(DOWNLOADS, byte3=0x00, tail=bytes(10))
        self.assertEqual(self.names(data), ('', '<shell item 0x2e>'))

    def test_a_path_keeps_the_folder(self):
        this_pc = struct.pack('<H', 20) + bytes([0x1f, 0x50]) + uuid.UUID(
            '20d04fe0-3aea-1069-a2d8-08002b30309d').bytes_le
        self.assertEqual(windows_lnk._idlist_path(this_pc + item(DOWNLOADS) + b'\x00\x00'),
                         'This PC\\Downloads')


if __name__ == '__main__':
    unittest.main()
