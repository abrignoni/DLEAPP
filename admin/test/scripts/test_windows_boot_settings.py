"""Pin the boot store reader in scripts/artifacts/windowsBootSettings.py.

The stores are registry hives built here and read back through open_hive and the vendored regfprobe, as a run
reads a staged file. Every name, id and path in them is invented for the test.
"""
import pathlib
import struct
import sys
import tempfile
import unittest
import uuid

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path[:0] = [str(REPO_ROOT), str(REPO_ROOT / 'admin/test/scripts')]

# pylint: disable=wrong-import-position
from scripts.artifacts import windowsBootSettings as boot
from test_windows_app_settings import T1, _Context, build_hive, spec, utf16z, write
# pylint: enable=wrong-import-position

LOADER, MANAGER, FIRMWARE, SHARED = 0x10200003, 0x10100002, 0x10100001, 0x20100000
PART, DISK = uuid.UUID(int=0x11), uuid.UUID(int=0x22)
YES, NO = b'\x01', b'\x00'


def number(value):
    return struct.pack('<Q', value)


def ids(*names):
    return b''.join(map(utf16z, names)) + b'\0\0'


def device(style, first, second, kind=6):
    return (bytes(16) + struct.pack('<IIII', kind, 0, 72, 0) + first.ljust(16, b'\0') + struct.pack('<II', 0, style)
            + second.ljust(16, b'\0') + bytes(16))


GPT = device(0, PART.bytes_le, DISK.bytes_le)
MBR = device(1, struct.pack('<Q', 1048576), struct.pack('<I', 0xdeadbeef))


def on_file(path, inside=GPT[16:]):
    """A file reference: the device that holds the file, then the path."""
    body = struct.pack('<I', 5) + inside + utf16z(path)
    return struct.pack('<II', 1, len(body) + 8) + body


def block(body):
    return struct.pack('<IIII', 0, 0, len(body) + 16, 0) + body


RAM_DISK = bytes(16) + block(struct.pack('<I', 3) + bytes(20) + on_file('\\re.wim'))
VHD = block(struct.pack('<I', 6) + bytes(20) + block(struct.pack('<I', 5) + on_file('\\two.vhdx')))
IN_VHD = bytes(16) + struct.pack('<IIIIIII', 8, 0, 30 + len(VHD), 0, 0, 0x22000002, 30) + bytes(2) + VHD
SEARCH = bytes(16) + struct.pack('<IIIIIII', 8, 0, 60, 0, 1, 0, 0) + utf16z('\\w\\load')


def entry(name, kind, **elements):
    """One object; an element is e_<number>=data, text as str and an id list as ids()."""
    keys = []
    for element, data in elements.items():
        number_text = element[2:]
        form = {'2': 1, '3': 1, '4': 7}.get(number_text[1], 3)
        keys.append(spec(number_text, T1, [('Element', form, utf16z(data) if isinstance(data, str) else data)]))
    return spec(name, T1, subkeys=[spec('Description', T1, [('Type', 4, struct.pack('<I', kind))]),
                                   spec('Elements', T1, subkeys=keys)])


class BootSettingsTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root, self.files = folder.name, []

    def store(self, *entries, path='p1/EFI/Microsoft/Boot/BCD'):
        self.files.append(write(self.root, path, build_hive(T1, spec('Objects', T1, subkeys=entries))))

    def rows(self):
        headers, rows, sources = boot.windowsBootSettings.__wrapped__(_Context(self.root, self.files))
        self.assertEqual(sources.split('\n') if sources else [], sorted(self.files))
        return [dict(zip(headers, row)) for row in rows]

    def test_an_entry_with_its_place_disk_and_settings(self):
        self.store(entry('{m}', MANAGER, e_12000004='Manager', e_11000001=MBR, e_23000003='{A}',
                         e_24000001=ids('{b}', '{a}'), e_24000002=ids('{b}')),
                   entry('{a}', LOADER, e_11000001=MBR, e_12000002='\\w\\load', e_12000004='First', e_21000001=GPT,
                         e_22000002='\\w', e_16000009=NO, e_16000049=YES, e_250000e0=number(1), e_25000080=number(9),
                         e_12000030='OPTION'),
                   entry('{b}', LOADER, e_12000004='Second', e_21000001=device(0, b'', b'', kind=5)))
        first, second, manager = self.rows()
        self.assertEqual(first, {
            'Entry Name': 'First', 'Entry Type': 'Windows boot loader', 'Boot Order': 'Boot menu 2\nDefault',
            'Starts': '\\w\\load', 'Windows Folder': '\\w',
            'Device': f'partition {{{PART}}} on GPT disk {{{DISK}}}', 'Automatic Recovery': 'No',
            'Other Settings': 'Boot status policy: IgnoreAllFailures\nTest signing: Yes\nSafe mode: 9 (not named)\n'
                              'Load options: OPTION',
            'Entry ID': '{a}', 'Boot Store': str(pathlib.Path('p1/EFI/Microsoft/Boot/BCD'))})
        self.assertEqual((second['Boot Order'], second['Device'], second['Automatic Recovery']),
                         ('Boot menu 1\nNext start', 'boot', ''))
        self.assertEqual((manager['Entry Type'], manager['Device']),
                         ('Windows boot manager', 'partition at byte 1048576 on MBR disk deadbeef'))

    def test_windows_in_a_file_names_the_file_and_its_partition(self):
        self.store(*(entry(f'{{{n}}}', LOADER, e_21000001=data)
                     for n, data in enumerate((RAM_DISK, IN_VHD, SEARCH, IN_VHD[:80], device(9, b'', b'')))))
        there = f'on partition {{{PART}}} on GPT disk {{{DISK}}}'
        self.assertEqual([row['Device'] for row in self.rows()],
                         [f'RAM disk from \\re.wim {there}', f'virtual disk \\two.vhdx {there}',
                          'a partition found by searching for \\w\\load', f'not decoded: {IN_VHD[:80].hex()}',
                          f"not decoded: {device(9, b'', b'').hex()}"])

    def test_firmware_entries_have_the_firmware_order(self):
        self.store(entry('{f}', FIRMWARE, e_24000001=ids('{u}')), entry('{u}', 0x101fffff, e_12000004='USB'))
        self.assertEqual([(row['Entry Name'], row['Entry Type'], row['Boot Order']) for row in self.rows()],
                         [('USB', 'Firmware application', 'Firmware order 1')])

    def test_shared_settings_have_a_row_only_when_one_is_set(self):
        self.store(entry('{7ea2e1ac-2e61-4728-aaa3-896d9d0a9f0e}', SHARED, e_260000a0=YES),
                   entry('{s}', SHARED, e_14000006=ids('{x}')), entry('{t}', 0x30000000, e_16000009=NO))
        self.assertEqual([(row['Entry Name'], row['Entry Type'], row['Automatic Recovery'], row['Other Settings'])
                          for row in self.rows()],
                         [('{globalsettings}', 'Shared settings', '', 'Kernel debugger: Yes'),
                          ('', 'Type 0x30000000', 'No', '')])

    def test_stores_are_kept_apart_and_a_bad_one_does_not_stop_the_rest(self):
        self.files.append(write(self.root, 'p0/Boot/BCD', b'not a hive'))
        self.files.append(write(self.root, 'p0/x/Boot/BCD', build_hive(T1, spec('Other', T1))))
        self.store(entry('{a}', LOADER, e_12000004='One'), path='p1/Boot/BCD')
        self.store(entry('{a}', LOADER, e_12000004='Two', e_21000001=b'\1\2'), path='p2/Boot/BCD')
        self.assertEqual([(row['Entry Name'], row['Device'], pathlib.Path(row['Boot Store']).parts[0])
                          for row in self.rows()], [('One', '', 'p1'), ('Two', 'not decoded: 0102', 'p2')])


if __name__ == '__main__':
    unittest.main()
