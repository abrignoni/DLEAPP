"""Event records left past the used part of an EVTX chunk, for DLEAPP.

Author: @AlexisBrignoni, Claude.

Each 64 KiB chunk of an event log records where its used part ends (the free space
offset at chunk offset 0x30), and python-evtx stops reading a chunk there. Bytes past
that point can still hold whole records of an earlier use of the chunk. This module
finds those records by their own framing and decodes one only when the template it
points to in the same chunk still carries the identifier the record names.
"""

import hashlib
import mmap
import os
import struct
from collections import Counter
from datetime import datetime, timedelta, timezone
from xml.etree import ElementTree

from scripts.ilapfuncs import artifact_processor, logfunc
from scripts.windows_evtx import EventRecord, FastRenderer, classic_strings, evtx

_LABEL = 'Event Log Free Space Records'
_FILE_HEADER = 0x1000
_CHUNK = 0x10000
_DATA_START = 0x200
_MAGIC = b'\x2a\x2a\x00\x00'
_STREAM_START = b'\x0f\x01\x01\x00'
_NUMBER_LIMIT = 2 ** 63
_EPOCH = datetime(1601, 1, 1, tzinfo=timezone.utc)

__artifacts_v2__ = {
    "eventLogFreeSpaceRecords": {
        "name": "Event Log Free Space Records",
        "description": "Byte runs framed as event records, found past the used part of an event log chunk, which the "
                       "other event log artifacts do not read. Decoded where their template is still in the chunk.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-11",
        "last_update_date": "2026-12-11",
        "requirements": "python-evtx",
        "category": "Windows - Event Logs",
        "platforms": ("Windows",),
        "notes": (
            "Read from the .evtx files in Windows/System32/winevt/Logs; the report's located-at line names the files that gave rows. "
            "An event log is divided into 64 KiB chunks. Each chunk header stores a free space offset, the offset to the free space in the chunk, which the same document says can instead point to the end of the chunk. Each record carries a signature, its size, its identifier (shown here as Record Number), the time it was written and a copy of its size (libevtx, 'Windows XML Event Log (EVTX) format', https://github.com/libyal/libevtx/blob/8947fb4974378dfe6e480100c280a7a3255dc226/documentation/Windows%20XML%20Event%20Log%20(EVTX).asciidoc). "
            "python-evtx, which the other event log artifacts read through, stops at that offset (https://github.com/williballenthin/python-evtx/blob/cab997af04b6caae68b306e5c2c40b3aa751454e/Evtx/Evtx.py#L436-L447) and computes the chunk's event records checksum only up to it (https://github.com/williballenthin/python-evtx/blob/cab997af04b6caae68b306e5c2c40b3aa751454e/Evtx/Evtx.py#L338-L344). "
            "Each row is a run of bytes past that offset that is framed as a record: the signature, a size that fits the chunk and the same size repeated at its end. libevtx's recovery notes describe the same search, and say matching sizes do not by themselves show a record can be recovered. On the triage samples below, 93 such rows had a zero or out of range written time and were Not decoded. A record whose number and written time match a record in use in the same file is not listed, nor is a byte-for-byte repeat of a row already listed from the same file (the copy that decoded best is the one listed), or one whose number is above 2^63-1. The run log counts each. A record can appear in more than one version in a file. A record whose beginning or end was written over is not found. "
            'The artifact does not establish why a record is there. In the known data below, clearing a log left such records. On three triage samples, 1,104 of 1,172 rows were in logs that no log-cleared record on the same image names. A row is not by itself a sign that a log was cleared, and no rows is not a sign that none was: see Event Logs Cleared. '
            "Written Time is the time in the record's own header, in UTC. It is blank when the header holds zero, and a row that is not a real record can show a time far outside the life of the log. Record Number is the header's number. In the known data numbering carried on after a clear. File Offset is the record's position in the log file. "
            "A record is decoded with the template it points to in its own chunk, and only when that template still carries the identifier the record names and the decoded record number equals the header's. Decode Status says Decoded, Partly decoded (a nested part, which can be the event data, could not be read, and what it held is blank) or Not decoded with the reason (the other event columns are then blank). Names and templates are shared across a chunk, so one written over since can make a decode differ from what was first logged. The checks above do not rule that out. "
            'Channel, Provider, Event ID, Computer, User SID and Event Data are as decoded from the record. Event Data lists the Data values of the EventData of the record, or the named values of the first UserData element, one after another, each with its name where the record gives one. A value can span several lines. A Binary element is not listed. '
            'Known data (windows11_arm_evtx_freespace_known_20261211, Windows 11 Pro build 26300 ARM64, logs cleared with wevtutil cl and copied from a volume shadow copy): a new log given 40 numbered events and cleared, with 3 more events written straight after, gave 40 Decoded rows with those numbers, event IDs and messages in a copy taken 9 seconds later, which held no record in use; a later copy held the 3 new records in use, numbered 41 to 43, and gave 37 rows. In the PowerShell Operational log, a copy taken after the clear gave 44 Decoded rows and a later copy 43 Partly decoded rows. In a second test on the PowerShell Operational log, all 45 events exported with wevtutil epl just before the clear were among the rows, Decoded, matched by written time and event ID (the export numbers its records 1 to 45), with the same written time, event ID, channel, provider, computer, user SID and event data. The other 42 rows of that copy were Partly decoded and were not in the export.'),
        "paths": ('*/Windows/System32/winevt/Logs/*.evtx',),
        "output_types": "standard",
        "artifact_icon": "rotate-ccw",
        "sample_data": {
            "windows11_arm_evtx_freespace_known_20261211": "Windows 11 Pro build 26300 (ARM64), logs cleared with wevtutil cl | 251 rows",
            "null404_turkey_triage_dc01_server2019": "Windows Server 2019 build 17763 triage | 370 rows",
            "null404_turkey_triage_srv02_server2019": "Windows Server 2019 build 17763 triage | 280 rows",
            "null404_turkey_triage_srv01_server2019": "Windows Server 2019 build 17763 triage | 522 rows",
            "null404_turkey_triage_ws01_build22621": "ProductName Windows 10 Enterprise Evaluation, build 22621, triage | 1232 rows",
            "windows11_arm_known_20261001": "Windows 11 ARM64 | 0 rows (117 records past a chunk used part, all also in use)",
        },
    }
}


def chunk_offsets(data):
    """File offsets of every 64 KiB block after the file header that starts with the chunk signature,
    whether or not the file header counts it."""
    return [o for o in range(_FILE_HEADER, len(data) - _DATA_START + 1, _CHUNK) if data[o:o + 8] == b'ElfChnk\x00']


def record_at(chunk, offset):
    """(size, record number, written FILETIME) of a record framed at offset of a chunk, else None: the
    signature, a size that fits the chunk and the same size repeated in the record's last 4 bytes."""
    if chunk[offset:offset + 4] != _MAGIC or offset + 28 > len(chunk):
        return None
    size, number, written = struct.unpack_from('<IQQ', chunk, offset + 4)
    if not 28 <= size <= len(chunk) - offset or struct.unpack_from('<I', chunk, offset + size - 4)[0] != size:
        return None
    return size, number, written


def split_records(chunk):
    """(used records, records past the used part) of a chunk. Each is a list of (offset, size, number,
    written). A chunk whose free space offset is outside the data area yields nothing."""
    if len(chunk) < _DATA_START:
        return [], []
    free = struct.unpack_from('<I', chunk, 0x30)[0]
    if not _DATA_START <= free <= len(chunk):
        return [], []
    used, offset = [], _DATA_START
    while offset < free:
        found = record_at(chunk, offset)
        if not found:
            break
        used.append((offset,) + found)
        offset += found[0]
    past, offset = [], free
    while True:
        offset = chunk.find(_MAGIC, offset)
        if offset < 0:
            break
        found = record_at(chunk, offset)
        if found:
            past.append((offset,) + found)
            offset += found[0]
        else:
            offset += 1
    return used, past


def definition_problem(chunk, identifier, definition):
    """Why the template definition at a chunk offset cannot stand for the identifier a record names, or ''
    when it carries that identifier and is framed as a definition: a stream start, its stated length and a
    terminating zero byte."""
    if not _DATA_START <= definition <= len(chunk) - 24:
        return 'template offset outside the chunk'
    if struct.unpack_from('<I', chunk, definition + 4)[0] != identifier:
        return 'template identifier does not match'
    length = struct.unpack_from('<I', chunk, definition + 20)[0]
    body = definition + 24
    if length < 5 or body + length > len(chunk) or chunk[body:body + 4] != _STREAM_START \
            or chunk[body + length - 1] != 0:
        return 'template definition damaged'
    return ''


def template_problem(chunk, offset, size):
    """Why the record framed at offset cannot be decoded from this chunk, or '' when its template
    instance points to a template definition of the identifier it names."""
    start = offset + 0x18
    if chunk[start:start + 4] == _STREAM_START:
        start += 4
    if start + 10 > offset + size or chunk[start] & 0x0F != 0x0C:
        return 'no template reference'
    identifier, definition = struct.unpack_from('<II', chunk, start + 2)
    return definition_problem(chunk, identifier, definition)


def filetime(value):
    try:
        return _EPOCH + timedelta(microseconds=value // 10) if value else ''
    except OverflowError:
        return ''


class _Renderer(FastRenderer):
    """The shared renderer, leaving out any binary XML value inside the record that cannot be rendered."""

    def __init__(self):
        super().__init__()
        self.depth = 0
        self.omitted = False

    def _render_root(self, root):
        self.depth += 1
        try:
            self._check_template(root)
            return super()._render_root(root)
        except Exception:  # pylint: disable=broad-exception-caught
            if self.depth == 1:
                raise
            self.omitted = True
            return ''
        finally:
            self.depth -= 1


    @staticmethod
    def _check_template(root):
        """Refuse a root whose template reference does not hold up: every template in the record, nested
        ones included, is checked the way the record's own is."""
        chunk = root._chunk  # pylint: disable=protected-access
        block = root._buf[chunk.offset():chunk.offset() + _CHUNK]  # pylint: disable=protected-access
        instance = root.template_instance()
        if instance.token() & 0x0F != 0x0C:
            return
        problem = definition_problem(block, instance.template_id(), instance.template_offset())
        if problem:
            raise ValueError(problem)


def decode(data, chunk_header, position, number):
    """(EventRecord or None, status) for the record at a file position, decoded with python-evtx's node
    classes. A decode whose EventRecordID is not the record header's number is refused."""
    try:
        record = evtx.Record(data, position, chunk_header)
        root = record.root()
        # python-evtx looks an earlier template up in the chunk header's table, which can
        # no longer list one whose bytes are still there (template_problem has checked them).
        definition = root.template_instance().template_offset()  # pylint: disable=no-member
        if definition < position - chunk_header.offset() and definition not in chunk_header.templates():
            chunk_header.add_template(definition)
        if root.length() > record.size() - 0x18 - 4:  # pylint: disable=no-member
            return None, 'Not decoded: values run past the record'
        renderer = _Renderer()
        event = EventRecord(ElementTree.fromstring(renderer._render_root(root)))  # pylint: disable=protected-access
    except Exception:  # pylint: disable=broad-exception-caught
        return None, 'Not decoded: decoding failed'
    if event.record_id != str(number):
        return None, 'Not decoded: decoded record number differs from the header'
    return event, 'Partly decoded: a nested part could not be read' if renderer.omitted else 'Decoded'


def event_data(event):
    """The record's data values one to a line, with the name where the record gives one."""
    pairs = event.data_pairs or list(event.fields.items())
    return '\n'.join(f'{name}: {piece}' if name else piece
                     for name, value in pairs for piece in classic_strings([value]))


def _rank(status):
    """0 for a full decode, 1 for a partial one, 2 for a record that was not decoded."""
    return 0 if status == 'Decoded' else 1 if status.startswith('Partly') else 2


def log_rows(data, counts):
    """One tuple per record found past the used part of a chunk, without the file column."""
    with_leftovers = []
    live = set()
    for base in chunk_offsets(data):
        used, past = split_records(data[base:base + _CHUNK])
        live.update((number, written) for _o, _s, number, written in used)
        if past:
            with_leftovers.append(base)
    rows = []
    seen = {}
    for base in with_leftovers:
        block = data[base:base + _CHUNK]
        header = evtx.ChunkHeader(data, base)
        for offset, size, number, written in split_records(block)[1]:
            if (number, written) in live:
                counts['records also in the used part of a chunk, not listed'] += 1
                continue
            if number >= _NUMBER_LIMIT:
                counts['records numbered above 2^63-1, not listed'] += 1
                continue
            digest = hashlib.sha256(block[offset:offset + size]).digest()
            reason = template_problem(block, offset, size)
            if reason:
                event, status = None, f'Not decoded: {reason}'
            else:
                event, status = decode(data, header, base + offset, number)
            row = (
                filetime(written), number, status,
                event.channel if event else '', event.provider if event else '',
                event.event_id if event else '', event.computer if event else '',
                event.user_sid if event else '', event_data(event) if event else '', base + offset)
            if digest not in seen:
                seen[digest] = len(rows)
                rows.append(row)
                continue
            # The same bytes in another chunk: keep the copy that decoded best, with its own offset.
            counts['identical repeats, not listed'] += 1
            if _rank(row[2]) < _rank(rows[seen[digest]][2]):
                rows[seen[digest]] = row
    return rows


@artifact_processor
def eventLogFreeSpaceRecords(context):
    data_headers = (('Written Time', 'datetime'), 'Record Number', 'Decode Status', 'Channel', 'Provider',
                    'Event ID', 'Computer', 'User SID', 'Event Data', 'File Offset', 'Log File')
    data_list, read = [], []
    if evtx is None:
        logfunc(f'{_LABEL}: python-evtx is not installed (pip install python-evtx)')
        return data_headers, data_list, ''
    counts = Counter()
    for path in sorted(str(p) for p in context.get_files_found() if str(p).lower().endswith('.evtx')):
        if os.path.isdir(path):
            continue
        relative = context.get_relative_path(path)
        try:
            with open(path, 'rb') as handle:
                if handle.read(8) != b'ElfFile\x00':
                    counts['files without the event log signature'] += 1
                    continue
                with mmap.mmap(handle.fileno(), 0, access=mmap.ACCESS_READ) as data:
                    rows = log_rows(data, counts)
        except (OSError, ValueError) as error:
            logfunc(f'{_LABEL}: could not read {relative}: {type(error).__name__}')
            continue
        if rows:
            read.append(path)
            data_list.extend(row + (relative,) for row in rows)
    if counts:
        logfunc(f'{_LABEL}: ' + ', '.join(f'{n} {kind}' for kind, n in sorted(counts.items())))
    return data_headers, data_list, '\n'.join(read)
