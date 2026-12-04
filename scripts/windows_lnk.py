"""Windows Shell Link (.lnk) parser for DLEAPP.

Author: @AlexisBrignoni, Claude.

A shell link (.lnk) is a binary file in the Windows Shell Link Binary File
Format. This parser follows Microsoft's [MS-SHLLINK] specification and libyal
liblnk's documentation, and reuses the Windows Shell Item decoding shared with
the ShellBags parser for the LinkTargetIDList.

`parse_lnk(data)` returns a dict of the fields an examiner acts on: the target's
recorded created/modified/accessed times, the local path (or the share and the path below it, or a
shell path rebuilt from the target id list), target size, the volume the target
lived on (drive type, serial, label), command-line arguments, the icon location string and
icon environment path, and the tracker block's machine
name and droid identifiers. It is also used by the Jump Lists
parser, whose destination streams are themselves shell links.

`parse_destlist(data)` parses an automatic jump list's DestList stream (libyal
dtformats "Jump lists format"). It returns the DestList entries in the order the
stream stores them, each with its entry number (which names the numbered shell-
link stream), the recorded FILETIME, the pin status and the host name.
"""

import struct
import uuid
from datetime import datetime, timedelta, timezone

# LinkCLSID 00021401-0000-0000-C000-000000000046, little-endian on disk.
_LNK_CLSID = bytes.fromhex("0114020000000000c000000000000046")

# DriveType values from the Windows GetDriveType constants (DRIVE_*).
_DRIVE_TYPE = {0: "Unknown", 1: "No root directory", 2: "Removable", 3: "Fixed",
               4: "Remote", 5: "CD-ROM", 6: "RAM disk"}

# Documented shell-folder GUIDs seen at the root of a target id list; anything
# not listed is shown as its raw {GUID}. Kept in step with windowsShellbags.py.
_KNOWN_GUIDS = {
    "20d04fe0-3aea-1069-a2d8-08002b30309d": "This PC",
    "679f85cb-0220-4080-b29b-5540cc05aab6": "Quick access",
    "b4bfcc3a-db2c-424c-b029-7fe99a87c641": "Desktop",
    "f02c1a0d-be21-4350-88b0-7367fc96ef3c": "Network",
    "031e4825-7b94-4dc3-b131-e946b44c8dd5": "Libraries",
    "21ec2020-3aea-1069-a2dd-08002b30309d": "Control Panel",
    "645ff040-5081-101b-9f08-00aa002f954e": "Recycle Bin",
    # The This PC Downloads and Documents folders; see windowsShellbags.py for the source.
    "088e3905-0323-4b02-9826-5d99428e115f": "Downloads",
    "d3162b92-9365-467a-956b-92703aca08af": "Documents",
}


def _filetime(value):
    """A Windows FILETIME (100-ns intervals since 1601-01-01 UTC)."""
    if not value:
        return ""
    try:
        return datetime(1601, 1, 1, tzinfo=timezone.utc) + timedelta(microseconds=value // 10)
    except (OverflowError, ValueError, OSError):
        return ""


def _guid(blob):
    if len(blob) < 16:
        return ""
    d1, d2, d3 = struct.unpack_from("<IHH", blob, 0)
    return "%08x-%04x-%04x-%s-%s" % (d1, d2, d3, blob[8:10].hex(), blob[10:16].hex())


def _beef_longname(data):
    """The UTF-16 long name inside a file entry's 0xBEEF0004 extension block, read from the long name
    offset at byte 16 of the block (libyal libfwsi "Windows Shell Item format" at
    996128afc64961dbfddf17b176ceff21c499b7d3, "File entry extension block (0xbeef0004)"). The name's
    position moves with the block version, so it is never walked to from fixed offsets."""
    idx = data.find(b"\x04\x00\xef\xbe")
    if idx < 4:
        return None
    start = idx - 4
    size, version = struct.unpack_from("<HH", data, start)
    end = min(start + size, len(data))
    if version < 3 or end - start < 20:
        return None
    offset = struct.unpack_from("<H", data, start + 16)[0]
    if not 20 <= offset < end - start:
        return None
    pos = start + offset
    chars = []
    while pos + 1 < end:
        pair = data[pos:pos + 2]
        if pair == b"\x00\x00":
            break
        chars.append(pair)
        pos += 2
    try:
        return b"".join(chars).decode("utf-16-le", "replace") or None
    except (UnicodeDecodeError, ValueError):
        return None


def _printable(text):
    return text if text and all(ch == "\t" or ord(ch) >= 0x20 for ch in text) else ""


# Network location shell items, per libyal libfwsi "Windows Shell Item format" at
# 3887868add54619ec322ac100ab1f06979e042b8, lines 476-533: the class type is 0x40 after a mask of 0x70, its
# low bits give the kind (1 domain or workgroup, 2 server, 3 share, 6 Microsoft Windows
# Network, 7 Entire Network; the others are either highlighted as unconfirmed or marked
# unknown there, and are not read), and the location, an ASCII string, starts at offset 5.
_NETWORK_KINDS = (0x1, 0x2, 0x3, 0x6, 0x7)


def _network_item_name(data):
    """The display name of a network location shell item, or None when the item is not one
    of the documented kinds. A server shows its name without the leading backslashes and a
    share the last part of its UNC path, so a chain reads network, workgroup, server, share."""
    if len(data) < 6 or data[2] & 0x70 != 0x40 or data[2] & 0x0F not in _NETWORK_KINDS:
        return None
    location = _printable(data[5:].split(b"\x00")[0].decode("ascii", "replace"))
    if data[2] & 0x0F == 0x2:
        return location.lstrip("\\")
    if data[2] & 0x0F == 0x3:
        return location.rstrip("\\").rsplit("\\", 1)[-1]
    return location


def _shell_item_name(data):
    """Display name for one Windows Shell Item (libfwsi), or "" when the parser
    decodes no name. Shared shape with windowsShellbags.py's _shell_item."""
    if len(data) < 3:
        return ""
    item_type = data[2]
    if item_type == 0x1F:                       # root / known folder (GUID)
        guid = _guid(data[4:20])
        return _KNOWN_GUIDS.get(guid, "{%s}" % guid) if guid else ""
    if item_type == 0x2E and (data[3] == 0x80 or len(data) in (0x14, 0x16)):  # GUID at byte 4
        guid = _guid(data[4:20])
        return _KNOWN_GUIDS.get(guid, "{%s}" % guid) if guid else ""
    if item_type == 0x2F:                       # volume / drive
        name = _printable(data[3:].split(b"\x00")[0].decode("ascii", "replace"))
        return name.rstrip("\\")
    if 0x30 <= item_type <= 0x3F:               # file / folder entry
        name = _beef_longname(data)
        if not name:
            name = _printable(data[14:].split(b"\x00")[0].decode("ascii", "replace"))
        return name or ""
    network = _network_item_name(data)
    if network is not None:
        return network
    return _beef_longname(data) or ""


def _idlist_path(data):
    """Rebuild a shell path from a LinkTargetIDList (a run of ItemIDs)."""
    names = []
    pos = 0
    while pos + 2 <= len(data):
        size = struct.unpack_from("<H", data, pos)[0]
        if size == 0:
            break
        item = data[pos:pos + size]
        name = _shell_item_name(item)
        if name:
            names.append(name)
        pos += size
    return "\\".join(names)


def _cstr(data, off, unicode_str=False):
    if off <= 0 or off >= len(data):
        return ""
    if unicode_str:
        end = off
        while end + 1 < len(data) and data[end:end + 2] != b"\x00\x00":
            end += 2
        return data[off:end].decode("utf-16-le", "replace")
    end = data.find(b"\x00", off)
    if end < 0:
        end = len(data)
    return data[off:end].decode("latin-1", "replace")


def parse_lnk(data):
    """Parse shell link bytes. Returns a dict of fields; a malformed link
    returns {'error': <reason>}. Never raises on ordinary bad input."""
    out = {}
    if len(data) < 76:
        return {"error": "shorter than a shell link header"}
    if struct.unpack_from("<I", data, 0)[0] != 0x4C:
        return {"error": "header size is not 0x4C"}
    if data[4:20] != _LNK_CLSID:
        return {"error": "not a shell link CLSID"}
    flags = struct.unpack_from("<I", data, 20)[0]
    out["attributes"] = struct.unpack_from("<I", data, 24)[0]
    ctime, atime, wtime = struct.unpack_from("<QQQ", data, 28)
    out["target_created"] = _filetime(ctime)
    out["target_accessed"] = _filetime(atime)
    out["target_modified"] = _filetime(wtime)
    out["target_size"] = struct.unpack_from("<I", data, 52)[0]
    for key in ("local_path", "network_path", "network_target", "shell_path", "drive_type",
                "drive_serial", "volume_label", "arguments", "name",
                "relative_path", "working_dir", "icon_location", "icon_environment", "machine_id",
                "droid_volume", "droid_file", "birth_droid_volume", "birth_droid_file"):
        out[key] = ""

    pos = 76
    if flags & 0x1:                                   # HasLinkTargetIDList
        if pos + 2 > len(data):
            return out
        idlen = struct.unpack_from("<H", data, pos)[0]
        out["shell_path"] = _idlist_path(data[pos + 2:pos + 2 + idlen])
        pos += 2 + idlen

    if (flags & 0x2) and not (flags & 0x100):         # HasLinkInfo
        li = pos
        try:
            li_size, li_hdr, li_flags = struct.unpack_from("<III", data, li)
            voloff, lbpoff, cnrloff, cpsoff = struct.unpack_from("<IIII", data, li + 12)
        except struct.error:
            return out
        lbp_uni = cps_uni = 0
        if li_hdr >= 0x24 and li + 36 <= len(data):
            lbp_uni, cps_uni = struct.unpack_from("<II", data, li + 28)
        if (li_flags & 0x1) and voloff and li + voloff + 16 <= len(data):
            v = li + voloff
            _, dtype, serial, laboff = struct.unpack_from("<IIII", data, v)
            out["drive_type"] = _DRIVE_TYPE.get(dtype, "0x%08x" % dtype)
            out["drive_serial"] = "%08X" % serial
            if laboff == 0x14 and v + 20 <= len(data):
                out["volume_label"] = _cstr(data, v + struct.unpack_from("<I", data, v + 16)[0], True)
            else:
                out["volume_label"] = _cstr(data, v + laboff)
        base = _cstr(data, li + lbpoff) if (li_flags & 0x1 and lbpoff) else ""
        if lbp_uni:
            base = _cstr(data, li + lbp_uni, True) or base
        suffix = _cstr(data, li + cpsoff) if cpsoff else ""
        if cps_uni:
            suffix = _cstr(data, li + cps_uni, True) or suffix
        # The full name is the local path plus the common path, or the network share name plus
        # the common path; the share name need not end in a separator (libyal liblnk, "Windows
        # Shortcut File (LNK) format" at f80bdb225cb847916f6d163da9127919969c299d, lines 283-290).
        if li_flags & 0x1:
            out["local_path"] = base + suffix
        if (li_flags & 0x2) and cnrloff and li + cnrloff + 12 <= len(data):
            c = li + cnrloff
            netoff = struct.unpack_from("<I", data, c + 8)[0]
            out["network_path"] = _cstr(data, c + netoff) if netoff else ""
            # With the share name offset above 20 the header carries an offset to the share name
            # as UTF-16 at byte 20 (liblnk format, same commit as above, lines 367-369).
            if netoff > 20 and c + 24 <= len(data):
                net_uni = struct.unpack_from("<I", data, c + 20)[0]
                if net_uni:
                    out["network_path"] = _cstr(data, c + net_uni, True) or out["network_path"]
            if out["network_path"] and not (li_flags & 0x1):
                out["network_target"] = (out["network_path"].rstrip("\\") + "\\" + suffix
                                         if suffix else out["network_path"])
        pos = li + li_size

    unicode_str = bool(flags & 0x80)
    for key, bit in (("name", 0x4), ("relative_path", 0x8), ("working_dir", 0x10),
                     ("arguments", 0x20), ("icon", 0x40)):
        if not (flags & bit) or pos + 2 > len(data):
            continue
        count = struct.unpack_from("<H", data, pos)[0]
        pos += 2
        nbytes = count * 2 if unicode_str else count
        chunk = data[pos:pos + nbytes]
        text = chunk.decode("utf-16-le" if unicode_str else "latin-1", "replace")
        out["icon_location" if key == "icon" else key] = text
        pos += nbytes

    out["ends_cleanly"] = False
    while pos + 4 <= len(data):                        # ExtraData blocks
        block_size = struct.unpack_from("<I", data, pos)[0]
        if block_size < 4:
            # TerminalBlock: a BlockSize below 4 ends the extra data ([MS-SHLLINK] 2.5).
            out["ends_cleanly"] = pos + 4 == len(data)
            break
        if pos + 8 > len(data) or pos + block_size > len(data):
            break
        signature = struct.unpack_from("<I", data, pos + 4)[0]
        if signature == 0xA0000003 and block_size >= 0x60:   # TrackerDataBlock
            out["machine_id"] = data[pos + 16:pos + 32].split(b"\x00")[0].decode("latin-1", "replace")
            for index, key in enumerate(("droid_volume", "droid_file", "birth_droid_volume", "birth_droid_file")):
                out[key] = _guid(data[pos + 32 + index * 16:pos + 48 + index * 16])
        elif signature == 0xA0000007 and block_size >= 0x314:  # IconEnvironmentDataBlock
            # TargetAnsi (260 bytes) then TargetUnicode (520 bytes); the Unicode one when it is set.
            unicode_target = data[pos + 268:pos + 788].decode("utf-16-le", "replace").split("\x00")[0]
            ansi_target = data[pos + 8:pos + 268].split(b"\x00")[0].decode("latin-1", "replace")
            out["icon_environment"] = unicode_target or ansi_target
        pos += block_size

    return out


def text_mode_damaged(data):
    """Whether a file looks like a shell link that a copy in text mode (such as an ASCII mode FTP transfer)
    changed: every LF byte follows a CR byte, its extra data does not end with the terminal block at the
    end of the file, and with the CR byte before each LF removed it does."""
    if b"\n" not in data or data.count(b"\n") != data.count(b"\r\n"):
        return False
    if parse_lnk(data).get("ends_cleanly"):
        return False
    undone = parse_lnk(data.replace(b"\r\n", b"\n"))
    return not undone.get("error") and bool(undone.get("ends_cleanly"))


def uuid_v1_parts(text):
    """(time, node) of a version 1 UUID (RFC 9562 section 5.1) given as text, else ('', '').

    The time is the UUID's 60-bit count of 100-nanosecond intervals since 1582-10-15 UTC, cut to whole
    microseconds; the node is its 48-bit node field written as six colon-separated hexadecimal bytes.
    """
    try:
        value = uuid.UUID(text)
    except (ValueError, TypeError):
        return '', ''
    if value.version != 1:      # None unless the variant is RFC 4122's
        return '', ''
    when = datetime(1582, 10, 15, tzinfo=timezone.utc) + timedelta(microseconds=value.time // 10)
    node = value.node.to_bytes(6, 'big').hex(':')
    return when, node


def tracker_columns(parsed):
    """The tracker block's identifiers for a row, as the artifacts' Droid and Birth Droid columns order them, with the droid file ID's time and node."""
    when, node = uuid_v1_parts(parsed.get('droid_file', ''))
    return (parsed.get('droid_volume', ''), parsed.get('droid_file', ''), when, node,
            parsed.get('birth_droid_volume', ''), parsed.get('birth_droid_file', ''))


def target_path(parsed):
    """The best available target locator: local path, else the share and the path below
    it, else the shell path rebuilt from the target id list."""
    return (parsed.get("local_path") or parsed.get("network_target") or parsed.get("network_path")
            or parsed.get("shell_path") or "")


# DestList entry layout, per libyal dtformats "Jump lists format", which
# documents version 1 (Windows 7) and version 2 or later (versions 3 and 4,
# Windows 10). The fields read here sit at the same offsets in both: host name
# at 72, entry number at 88, last-recorded FILETIME at 100, pin status at 108.
# Only the fixed size before the variable-length path, the path-size offset and
# the trailing padding differ between the two. Any version of 2 or higher is
# read with the later layout; a Windows 11 22H2 test image stored version 6 and
# parsed correctly that way (every entry landed exactly at the next entry, and
# the entry numbers resolved to real numbered streams).
_DESTLIST_LAYOUT = {
    1: {"fixed": 114, "path_size_off": 112, "trailing": 0},
    2: {"fixed": 130, "path_size_off": 128, "trailing": 4},
}


def parse_destlist(data):
    """Parse a DestList stream. Returns a list of entry dicts in the stream's
    stored order (each: entry_number, position, entry_time, pinned, hostname,
    path). Returns [] for a stream too short or an unrecognised version, and
    stops at the first entry that would read past the end of the stream. Never
    raises on ordinary bad input."""
    entries = []
    if len(data) < 32:
        return entries
    try:
        version = struct.unpack_from("<I", data, 0)[0]
    except struct.error:
        return entries
    layout = _DESTLIST_LAYOUT.get(version if version < 2 else 2)
    if layout is None:
        return entries
    fixed, path_size_off, trailing = layout["fixed"], layout["path_size_off"], layout["trailing"]
    off = 32
    while off + fixed <= len(data):
        hostname = data[off + 72:off + 88].split(b"\x00")[0].decode("ascii", "replace")
        entry_number = struct.unpack_from("<I", data, off + 88)[0]
        entry_time = _filetime(struct.unpack_from("<Q", data, off + 100)[0])
        pin_status = struct.unpack_from("<i", data, off + 108)[0]
        path_size = struct.unpack_from("<H", data, off + path_size_off)[0]
        path_start = off + fixed
        path_end = path_start + path_size * 2
        if path_end > len(data):
            break
        path = data[path_start:path_end].decode("utf-16-le", "replace")
        entries.append({
            "entry_number": entry_number,
            "position": len(entries) + 1,
            "entry_time": entry_time,
            "pinned": pin_status >= 0,
            "hostname": hostname,
            "path": path,
        })
        off = path_end + trailing
    return entries
