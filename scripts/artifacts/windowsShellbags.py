"""Windows ShellBags parser for DLEAPP.

Author: @AlexisBrignoni, Claude.
Inspired by the Velociraptor exchange Windows.Forensics.Shellbags artifact; this
reads the BagMRU keys out of UsrClass.dat and NTUSER.DAT with the vendored regfprobe and
parses the shell items itself.

ShellBags record the folders a user browsed in Explorer. Each BagMRU key is a
folder in the browse tree; its numbered values are the shell items of its child
folders and its numbered subkeys are those children, so the tree reconstructs the
folder path. Shell-item parsing follows the Windows Shell Item format (libyal
libfwsi): a 2-byte size, a 1-byte type, then type-specific data, and for file
entries a 0xBEEF0004 extension block that carries the long name.
"""

import struct
from datetime import datetime, timezone

from scripts.windows_registry import Registry

from scripts.ilapfuncs import artifact_processor, logfunc
from scripts.windows_registry import open_hive

# BagMRU root key paths tried in each hive; the ones absent raise and are skipped.
_BAG_ROOTS = (
    "Local Settings\\Software\\Microsoft\\Windows\\Shell\\BagMRU",   # UsrClass.dat
    "Software\\Microsoft\\Windows\\Shell\\BagMRU",                   # NTUSER.DAT
    "Software\\Microsoft\\Windows\\ShellNoRoam\\BagMRU",             # NTUSER.DAT (legacy)
)
_MAX_DEPTH = 50

# Documented shell-folder GUIDs seen at the root of a browse tree. Anything not
# listed is shown as its raw {GUID}; nothing is guessed.
_KNOWN_GUIDS = {
    "20d04fe0-3aea-1069-a2d8-08002b30309d": "This PC",
    "679f85cb-0220-4080-b29b-5540cc05aab6": "Quick access",
    "b4bfcc3a-db2c-424c-b029-7fe99a87c641": "Desktop",
    "f02c1a0d-be21-4350-88b0-7367fc96ef3c": "Network",
    "031e4825-7b94-4dc3-b131-e946b44c8dd5": "Libraries",
    "21ec2020-3aea-1069-a2dd-08002b30309d": "Control Panel",
    "645ff040-5081-101b-9f08-00aa002f954e": "Recycle Bin",
    # The two This PC folders seen as 0x2e items on john_whitaker_pc_ccleaner_unige2026. In
    # that image's SOFTWARE hive each CLSID's Instance\InitPropertyBag TargetKnownFolder is a
    # FolderDescriptions entry with RelativePath Downloads or Documents.
    "088e3905-0323-4b02-9826-5d99428e115f": "Downloads",
    "d3162b92-9365-467a-956b-92703aca08af": "Documents",
}

__artifacts_v2__ = {
    "shellbags": {
        "name": "ShellBags",
        "description": "Folders browsed in Windows Explorer, reconstructed from the "
                       "BagMRU shell items in UsrClass.dat and NTUSER.DAT, with each "
                       "folder's registry last-write time.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-16",
        "last_update_date": "2026-12-04",
        "requirements": "none (vendored regfprobe)",
        "category": "Windows - File & Folder Activity",
        "platforms": ("Windows",),
        "notes": "Read from UsrClass.dat and NTUSER.DAT, named in Source File. Each "
                 "row is one BagMRU node, that is one folder in a browse tree, from "
                 "Shell\\BagMRU in UsrClass.dat or NTUSER.DAT (the ShellNoRoam tree "
                 "is read too). Shell Path is rebuilt by walking the tree and "
                 "decoding each node's shell item; a drive shows as C:, a folder "
                 "shows its long name, read at the long name offset stored at byte 16 of the shell item's "
                 "0xBEEF0004 block (libfwsi), or its short (8.3) name when the item carries no long name or the block's long name "
                 "offset falls outside the block, and a root shows a "
                 "known shell-folder name where the GUID is documented or the raw "
                 "{GUID} otherwise; a network location item (libfwsi class 0x40 under a mask of 0x70, the "
                 "domain or workgroup, server, share, Microsoft Windows Network and Entire Network kinds, "
                 "https://github.com/libyal/libfwsi/blob/3887868add54619ec322ac100ab1f06979e042b8/documentation/Windows%20Shell%20Item%20format.asciidoc#L476-L533) "
                 "shows its location, a server without its leading backslashes and a share by the last part of its "
                 "UNC path, or (network location) when the stored string is empty or not printable; any other item type that carries a "
                 "0xBEEF0004 block shows that block's long name, and an item type the parser does not decode to a "
                 "name is shown as <shell item 0xNN>. A 0x2e item whose byte 3 is 0x80, or that is 20 or 22 bytes long, is read as Eric Zimmerman's ExtensionBlocks reads it, with a GUID at byte 4 shown like a root item's (https://github.com/EricZimmerman/ExtensionBlocks/blob/eb7543cdca79cec90103734ce6fe1bb4f88bb1c6/ExtensionBlocks/ShellItems/ShellBag0x2e.cs#L29-L36, https://github.com/EricZimmerman/ExtensionBlocks/blob/eb7543cdca79cec90103734ce6fe1bb4f88bb1c6/ExtensionBlocks/ShellItems/ShellBag0x2e.cs#L247-L260). Downloads and Documents are the names given to the GUIDs 088e3905-0323-4b02-9826-5d99428e115f and d3162b92-9365-467a-956b-92703aca08af: in the SOFTWARE hive of john_whitaker_pc_ccleaner_unige2026 each is a This PC namespace entry whose CLSID key names, as TargetKnownFolder, a known folder with RelativePath Downloads or Documents. Read the earlier way, 25 rows on six corpus images showed <shell item 0x2e>; 18 now show a folder name and 7, on szechuan_win10, a {GUID} not in the list. The two GUIDs also name the root of 6 rows on pc_mus_001_win11 that was shown as {GUID}: 2 root items and the 4 rows below one of them. On five corpus images 102 rows showed a network item that "
                 "way before these kinds were read; 101 now show names, and the one left, on "
                 "cfreds_hacking_case_winxp, is a 0x4e item, which libfwsi describes separately and which is not read. On the 15 corpus images with "
                 "ShellBags rows, no Shell Path segment is a short (8.3) name in its tilde form. Before the long name was read from that "
                 "offset, 483 of their 1,007 rows held one, 7 rows on 6 images held a single stray character in place "
                 "of a folder name, and 14 rows on 3 images showed <shell item 0xNN> for an item that stores a long "
                 "name. Registry Last Write (UTC) is the BagMRU node key's own "
                 "last-write time, which Windows updates when that folder's child "
                 "list changes, so it approximates when the folder was last browsed "
                 "at or below that node, not a file time. Item Modified (UTC) is the "
                 "DOS modification date stored inside a file-entry shell item, blank "
                 "for drive and root nodes; DOS dates have two-second resolution and "
                 "carry no time zone, so it is shown as read. A ShellBags entry "
                 "records that the folder was browsed, not who was at the keyboard. "
                 "The hives are read with the vendored regfprobe (scripts/vendor/regfprobe.py). A dirty hive, one whose base "
                 "block's two sequence numbers differ, is read after the entries in its .LOG1 and "
                 ".LOG2 transaction logs that continue its sequence are applied, following Maxim "
                 "Suhanov's 'Windows registry file format specification' "
                 "(https://github.com/msuhanov/regf/blob/88e878de51bae393143b0ac8daae6c2dfc256bf7/Windows%20registry%20file%20format%20specification.md#L679-L728, "
                 "https://github.com/msuhanov/regf/blob/88e878de51bae393143b0ac8daae6c2dfc256bf7/Windows%20registry%20file%20format%20specification.md#L746-L749). "
                 "When no log in the format Windows 8.1 and later write applies, a log in the older format used before Windows 8.1 is applied instead: the first of .LOG1 and .LOG2 whose base block is valid and holds the hive's last-written time has the pages its dirty vector marks written where the vector places them (https://github.com/msuhanov/regf/blob/88e878de51bae393143b0ac8daae6c2dfc256bf7/Windows%20registry%20file%20format%20specification.md#L620-L677, https://github.com/msuhanov/regf/blob/88e878de51bae393143b0ac8daae6c2dfc256bf7/Windows%20registry%20file%20format%20specification.md#L742). On the 16 hives of cfreds_leakage_win7 that carry such a log as .LOG1, each copied, made dirty and given overwritten bytes in every page its log marks for the test, this rebuilt each hive byte for byte, as rla 2026.10.1 did; none of the 54 dirty hives in the 17 corpus images surveyed carries one. A lone .LOG beside a hive is not read. A replay that would give a key an earlier last-written time than the hive already holds is not applied, a check added here beyond the specification; the run log names each hive "
                 "replayed, with the sequence numbers applied, and each dirty hive read as it is, with "
                 "the reason. Format: libyal libfwsi, "
                 "Windows Shell Item format, https://github.com/libyal/libfwsi/blob/"
                 "3887868add54619ec322ac100ab1f06979e042b8/documentation/Windows%20Shell%20Item%20format.asciidoc; "
                 "and "
                 "Velocidex, Windows.Forensics.Shellbags, https://github.com/"
                 "Velocidex/velociraptor/blob/173e6c0a2c369a8af011c35d9b837ac0c1749467/artifacts/definitions/Windows/"
                 "Forensics/Shellbags.yaml",
        "paths": ('*/AppData/Local/Microsoft/Windows/[Uu]sr[Cc]lass.[Dd]at',
                  '*/AppData/Local/Microsoft/Windows/[Uu][Ss][Rr][Cc][Ll][Aa][Ss][Ss].[Dd][Aa][Tt].[Ll][Oo][Gg][12]',
                  '*/[Nn][Tt][Uu][Ss][Ee][Rr].[Dd][Aa][Tt]',
                  '*/[Nn][Tt][Uu][Ss][Ee][Rr].[Dd][Aa][Tt].[Ll][Oo][Gg][12]'),
        "output_types": ["standard"],
        "artifact_icon": "folder",
        "sample_data": {
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 46 rows",
            "af_case2_win10": "Windows 10 1809 build 17763 | 20 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 38 rows",
            "szechuan_win10": "Windows 10 2004 build 19041 | 48 rows",
            "cfreds_hacking_case_winxp": "Windows XP build 2600 | 38 rows",
            "john_whitaker_pc_ccleaner_unige2026": "Windows | 13 rows",
        },
    },
}


def _guid(blob):
    if len(blob) < 16:
        return ""
    d1, d2, d3 = struct.unpack_from("<IHH", blob, 0)
    return "%08x-%04x-%04x-%s-%s" % (d1, d2, d3, blob[8:10].hex(), blob[10:16].hex())


def _dos_datetime(value):
    """A DOS date/time dword: low word date, high word time. No time zone."""
    date = value & 0xFFFF
    time = (value >> 16) & 0xFFFF
    if not date:
        return ""
    try:
        return datetime(
            ((date >> 9) & 0x7F) + 1980, (date >> 5) & 0x0F, date & 0x1F,
            (time >> 11) & 0x1F, (time >> 5) & 0x3F, (time & 0x1F) * 2,
            tzinfo=timezone.utc)
    except ValueError:
        return ""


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


def _shell_item(data):
    """Return (display_name, item_modified) for one shell item."""
    if len(data) < 3:
        return "", ""
    item_type = data[2]
    if item_type == 0x1F:                       # root / known folder (GUID)
        guid = _guid(data[4:20])
        return _KNOWN_GUIDS.get(guid, "{%s}" % guid) if guid else "", ""
    if item_type == 0x2E and (data[3] == 0x80 or len(data) in (0x14, 0x16)):  # GUID at byte 4
        guid = _guid(data[4:20])
        return _KNOWN_GUIDS.get(guid, "{%s}" % guid) if guid else "", ""
    if item_type == 0x2F:                       # volume / drive
        name = _printable(data[3:].split(b"\x00")[0].decode("ascii", "replace"))
        return (name.rstrip("\\") or "(volume)"), ""
    if 0x30 <= item_type <= 0x3F:               # file / folder entry
        modified = ""
        if len(data) >= 12:
            modified = _dos_datetime(struct.unpack_from("<I", data, 8)[0])
        name = _beef_longname(data)
        if not name:
            name = _printable(data[14:].split(b"\x00")[0].decode("ascii", "replace"))
        return (name or "(file entry)"), modified
    network = _network_item_name(data)
    if network is not None:
        return (network or "(network location)"), ""
    # Any other type (delegate/property folders, etc.): use a long name if the
    # item carries a 0xBEEF0004 block, otherwise a neutral label. Nothing guessed.
    return (_beef_longname(data) or "<shell item 0x%02x>" % item_type), ""


def _walk(key, prefix, rows, depth=0):
    if depth > _MAX_DEPTH:
        return
    items = {int(v.name()): v.value() for v in key.values() if v.name().isdigit()}
    for sub in key.subkeys():
        if not sub.name().isdigit():
            continue
        name, modified = _shell_item(items.get(int(sub.name()), b""))
        path = prefix + [name] if name else prefix
        timestamp = sub.timestamp()
        if timestamp is not None and timestamp.tzinfo is None:
            timestamp = timestamp.replace(tzinfo=timezone.utc)
        rows.append((timestamp, "\\".join(path), modified))
        _walk(sub, path, rows, depth + 1)


def _bag_rows(reg):
    rows = []
    for root_path in _BAG_ROOTS:
        try:
            root = reg.open(root_path)
        except Registry.RegistryKeyNotFoundException:
            continue
        _walk(root, [], rows)
    return rows


@artifact_processor
def shellbags(context):
    data_headers = (('Registry Last Write (UTC)', 'datetime'), 'Shell Path',
                    ('Item Modified (UTC)', 'datetime'), 'Source File')
    data_list = []
    sources = []

    for source in [str(f) for f in context.get_files_found()
                   if str(f).lower().endswith(('usrclass.dat', 'ntuser.dat'))]:
        relative_source = context.get_relative_path(source)
        rows_here = 0
        try:
            reg = open_hive(source, context)
            for timestamp, path, modified in _bag_rows(reg):
                data_list.append((timestamp, path, modified, relative_source))
                rows_here += 1
        except Exception as exc:  # pylint: disable=broad-exception-caught
            logfunc(f'ShellBags: could not read {relative_source}: {exc}')
            continue
        if rows_here:
            sources.append(source)

    return data_headers, data_list, "\n".join(sources)
