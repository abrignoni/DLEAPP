"""Records found past the used part of an EVTX chunk, on hand-built chunks."""

import struct
import unittest
from collections import Counter

from scripts.artifacts import windowsEventLogFreeSpace as module

_FILETIME = 133_000_000_000_000_000


def name(text):
    """A binary XML name: next offset, hash, length, UTF-16 text and its terminator."""
    value = 0
    for character in text:
        value = (value * 65599 + ord(character)) & 0xFFFFFFFF
    return struct.pack('<IHH', 0, value & 0xFFFF, len(text)) + text.encode('utf-16-le') + b'\x00\x00'


def element(at, tag, body):
    """An element start inside a template, with its name stored inline, then its body and end."""
    inline = name(tag)
    start = struct.pack('<BHII', 0x01, 0xFFFF, len(inline) + len(body) + 1, at + 11) + inline
    return start + b'\x02' + body + b'\x04'


def nest(at, tags, leaf):
    """Elements nested one inside the next, the innermost holding leaf."""
    if not tags:
        return leaf
    header = 11 + len(name(tags[0])) + 1
    return element(at, tags[0], nest(at + header, tags[1:], leaf))


def template(at, identifier):
    """A template definition at chunk offset at: <Event><System><EventRecordID> from substitution 0."""
    leaf = struct.pack('<BHB', 0x0D, 0, 0x0A)
    body = b'\x0f\x01\x01\x00' + nest(at + 24 + 4, ['Event', 'System', 'EventRecordID'], leaf) + b'\x00'
    return struct.pack('<II12sI', 0, identifier, b'\x00' * 12, len(body)) + body


def record(number, definition_at, identifier, value=None, written=_FILETIME):
    body = b'\x0f\x01\x01\x00' + struct.pack('<BBII', 0x0C, 0x01, identifier, definition_at)
    body += struct.pack('<IHBBQ', 1, 8, 0x0A, 0, number if value is None else value)
    size = 24 + len(body) + 4
    return struct.pack('<4sIQQ', b'\x2a\x2a\x00\x00', size, number, written) + body + struct.pack('<I', size)


def filler(number):
    """A record in use that is large enough to hold a template definition at chunk offset 0x300."""
    return struct.pack('<4sIQQ', b'\x2a\x2a\x00\x00', 0x800, number, _FILETIME) + bytes(0x800 - 28) \
        + struct.pack('<I', 0x800)


def chunk(used, past, definition=None, definition_at=0x300):
    """A chunk whose free space offset follows the used records, with more records after it. A template
    definition is written at definition_at, before the records that point to it, as in a real log."""
    data = bytearray(0x10000)
    data[:8] = b'ElfChnk\x00'
    body = b''.join(used)
    free = 0x200 + len(body)
    data[0x200:free] = body
    struct.pack_into('<I', data, 0x30, free)
    rest = b''.join(past)
    data[free:free + len(rest)] = rest
    if definition:
        data[definition_at:definition_at + len(definition)] = definition
    return bytes(data)


def log(block):
    return b'ElfFile\x00' + bytes(0x1000 - 8) + block


class FreeSpaceRecordsTest(unittest.TestCase):

    def test_only_records_past_the_free_space_offset_are_listed(self):
        definition = template(0x300, 7)
        block = chunk([filler(41)], [record(5, 0x300, 7), record(6, 0x300, 7)], definition)
        rows = module.log_rows(log(block), Counter())
        self.assertEqual([row[1] for row in rows], [5, 6])
        self.assertEqual([row[2] for row in rows], ['Decoded', 'Decoded'])
        self.assertEqual(rows[0][0].year, 2022)

    def test_a_copy_of_a_record_in_use_and_a_repeat_are_counted_not_listed(self):
        definition = template(0x300, 7)
        old = record(5, 0x300, 7)
        block = chunk([filler(41)], [record(41, 0x300, 7), old, old], definition)
        counts = Counter()
        rows = module.log_rows(log(block), counts)
        self.assertEqual([row[1] for row in rows], [5])
        self.assertEqual(sorted(counts.values()), [1, 1])

    def test_a_template_with_another_identifier_is_not_used(self):
        block = chunk([filler(41)], [record(5, 0x300, 8)], template(0x300, 7))
        rows = module.log_rows(log(block), Counter())
        self.assertEqual(rows[0][2], 'Not decoded: template identifier does not match')
        self.assertEqual(rows[0][3:9], ('', '', '', '', '', ''))

    def test_a_decode_that_disagrees_with_the_header_number_is_refused(self):
        block = chunk([filler(41)], [record(5, 0x300, 7, value=99)], template(0x300, 7))
        rows = module.log_rows(log(block), Counter())
        self.assertEqual(rows[0][2], 'Not decoded: decoded record number differs from the header')

    def test_a_record_whose_two_sizes_differ_is_not_a_record(self):
        broken = record(5, 0x300, 7)[:-4] + b'\x01\x00\x00\x00'
        self.assertEqual(module.log_rows(log(chunk([], [broken])), Counter()), [])

    def test_a_definition_is_checked_for_identifier_framing_and_range(self):
        block = chunk([filler(41)], [], template(0x300, 7))
        self.assertEqual(module.definition_problem(block, 7, 0x300), '')
        self.assertEqual(module.definition_problem(block, 8, 0x300), 'template identifier does not match')
        self.assertEqual(module.definition_problem(block, 7, 0x10), 'template offset outside the chunk')
        self.assertEqual(module.definition_problem(block, 7, 0x10000), 'template offset outside the chunk')
        damaged = bytearray(block)
        damaged[0x300 + 24 + 4] = 0x55
        damaged[0x300 + 24 + 4 + 1] = 0x55
        for end in range(0x300 + 24, 0x300 + 24 + 4):
            damaged[end] = 0
        self.assertEqual(module.definition_problem(bytes(damaged), 7, 0x300), 'template definition damaged')

    def test_a_chunk_without_a_usable_free_space_offset_yields_nothing(self):
        block = bytearray(chunk([filler(41)], [record(5, 0x300, 7)], template(0x300, 7)))
        struct.pack_into('<I', block, 0x30, 0x20)
        self.assertEqual(module.split_records(bytes(block)), ([], []))

    def test_a_record_number_no_database_can_hold_is_counted_not_listed(self):
        definition = template(0x300, 7)
        block = chunk([filler(41)], [record(2 ** 63 + 5, 0x300, 7, value=1), record(6, 0x300, 7)], definition)
        counts = Counter()
        rows = module.log_rows(log(block), counts)
        self.assertEqual([row[1] for row in rows], [6])
        self.assertEqual(counts['records numbered above 2^63-1, not listed'], 1)

    def test_the_best_decoded_copy_of_identical_bytes_is_the_one_listed(self):
        damaged = chunk([filler(41)], [record(5, 0x300, 7)], template(0x300, 9))
        intact = chunk([filler(42)], [record(5, 0x300, 7)], template(0x300, 7))
        counts = Counter()
        rows = module.log_rows(log(damaged + intact), counts)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][2], 'Decoded')
        self.assertEqual(rows[0][9], 0x1000 + 0x10000 + 0x200 + 0x800)
        self.assertEqual(counts['identical repeats, not listed'], 1)


if __name__ == '__main__':
    unittest.main()
