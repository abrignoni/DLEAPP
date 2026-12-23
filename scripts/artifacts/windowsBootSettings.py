"""Windows boot entries and boot settings from the Boot Configuration Data (BCD) store, for DLEAPP.

Author: @AlexisBrignoni, Claude.
"""

__artifacts_v2__ = {
    "windowsBootSettings": {
        "name": "Boot Entries and Settings (BCD)",
        "description": "Entries stored in each Windows Boot Configuration Data (BCD) store found: the program an entry "
                       "starts, the partition or file it uses, its place in the boot order, the stored automatic "
                       "recovery setting, and settings such as test signing, integrity checks, safe mode and debugging.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-23",
        "last_update_date": "2026-12-23",
        "requirements": "none (vendored regfprobe)",
        "category": "Windows - System Information",
        "platforms": ("Windows",),
        "notes": "Reads each BCD file in a Boot folder. One row is one boot entry, or one group of shared "
                 "settings that stores a setting listed below. The firmware boot manager has no row; its order"
                 " is shown on the entries it lists. The store in use is Boot/BCD on the system partition of a"
                 " BIOS computer, or EFI/Microsoft/Boot/BCD on the EFI system partition of an EFI one. Other "
                 "copies can be present, such as the ones under Windows/Panther/Rollback and $GetCurrent/media"
                 " on one Windows 11 test image and under $WINDOWS.~BT on another, so read Boot Store before "
                 "treating an entry as one this computer could start. Every value is a stored setting. It does"
                 " not show that the setting took effect, that the entry was ever started, who set it or when."
                 " No time is shown because a key time is not a reliable date for a change: on a Windows 11 "
                 "lab virtual machine, later bcdedit commands rewrote the key times of settings they did not "
                 "change, and a restart rewrote some others. Automatic Recovery is recoveryenabled in bcdedit."
                 " Yes means the recovery entry is set to run by itself if this entry fails to start. No means"
                 " it runs only when asked for. Blank means the entry does not store the setting. MITRE ATT&CK"
                 " lists turning it off, and setting Boot status policy to IgnoreAllFailures, among the ways "
                 "attackers disable Windows recovery (https://attack.mitre.org/techniques/T1490/); an "
                 "administrator can also set them. Other Settings lists these only when the entry stores them:"
                 " boot status policy, test signing, integrity checks, safe mode, early launch anti-malware "
                 "drivers, hypervisor launch, debuggers, boot log, load options, and a kernel or HAL file. "
                 "Entries also take settings from shared groups, such as {globalsettings}, "
                 "{bootloadersettings} and {resumeloadersettings}; other groups are shown by Entry ID only. A "
                 "group has its own row when it stores one of these settings, and its settings are not "
                 "repeated on the entries that use it. Other stored settings, such as the no execute (NX) "
                 "policy, the menu timeout and the tools menu order, are not reported. Boot Order is the place"
                 " in the Windows boot menu, Default for the entry started when nobody chooses, Next start for"
                 " an entry in the boot sequence, and Firmware order for the order the store holds for the "
                 "computer's firmware. The store can also keep a setting that makes the boot sequence persist,"
                 " and that setting is not read. The firmware's own memory is not read. Device is the "
                 "partition or file the entry uses: for a Windows boot loader, the one that holds Windows. The"
                 " partition a loader's own program is on is stored separately; it is not shown and can "
                 "differ. GPT partitions and disks are shown by their identifiers, MBR ones by the partition's"
                 " starting byte and the disk signature. A RAM disk is an image file loaded into memory, as "
                 "the Windows Recovery Environment is, and a virtual disk entry points to Windows in a VHD or "
                 "VHDX file. The word boot is bcdedit's own, for the device the computer started from. A form "
                 "not read here is shown as its bytes. The meanings of settings and types come from "
                 "Microsoft's BCD reference "
                 "(https://learn.microsoft.com/en-us/previous-versions/windows/desktop/bcd/boot-configuration-data-portal)."
                 " Firmware application is bcdedit's own name. The group names come from Microsoft's list of "
                 "boot identifiers "
                 "(https://learn.microsoft.com/en-us/windows-hardware/drivers/devtest/boot-options-identifiers),"
                 " matched to the headings in bcdedit's listing. The layout of Device was worked out by "
                 "comparing the stored bytes with bcdedit's listing. That listing had no MBR disk, so for MBR "
                 "the starting byte and the disk signature were compared with the partition tables of three "
                 "test images. Checked against bcdedit's listing on a Windows 11 lab virtual machine, for "
                 "changed settings, a copied entry and a boot sequence. With Secure Boot on, bcdedit there "
                 "refused test signing, integrity checks off and both debuggers, so those were checked in an "
                 "exported copy. The virtual disk entries were checked in a second exported copy. Neither copy"
                 " was ever started. Load options, a kernel or HAL file, and Test signing (OS loader) were not"
                 " seen in any store read for this artifact, so those labels are untested. On the other test "
                 "images automatic recovery was on wherever it was stored. The recovery store at "
                 "EFI/Microsoft/Recovery/BCD, and the setup media templates under Windows/Boot/DVD and "
                 "Windows/WinSxS, are not read.",
        "paths": ('*/[Bb][Oo][Oo][Tt]/[Bb][Cc][Dd]',
                  '*/[Bb][Oo][Oo][Tt]/[Bb][Cc][Dd].[Ll][Oo][Gg][12]'),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "power",
        "sample_data": {
            "windows11_arm_bootsettings_known_20261223": "Windows 11 build 26300 | 45 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 25 rows",
            "john_whitaker_pc_ccleaner_unige2026": "Windows 11 (from the boot entry name) | 15 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 10 rows",
            "szechuan_win10": "Windows 10 2004 build 19041 | 9 rows",
            "af_case2_win10": "Windows 10 1809 build 17763 | 5 rows",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601 | 5 rows",
            "sans_nromanoff_win7": "Windows 7 Ultimate SP1 build 7601 | 5 rows",
            "ou_ransomware_server2022": "Windows Server 2022 Standard build 20348.1850 | 5 rows",
            "szechuan_dc01_server2012r2": "Windows Server 2012 R2 build 9600 | 5 rows",
            "alihadi_challenge3_win81": "Windows 8.1 Enterprise build 9600 | 0 rows (no BCD file in a Boot folder)",
            "alihadi_threatsim_server2019": "Windows Server 2019 build 17763.3046 | 0 rows (no BCD file in a Boot folder)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100.2033 | 0 rows (no BCD file in a Boot folder)",
            "cfreds_hacking_case_winxp": "Windows XP | 0 rows (no BCD file in a Boot folder)",
        },
    },
}

import struct
import uuid

from scripts.ilapfuncs import artifact_processor, logfunc
from scripts.windows_registry import Registry, found_hives, open_hive, open_key, value_of

# The application types of the BcdObject page; a firmware application is bcdedit's name for 0xfffff.
_TYPES = {1: 'Firmware boot manager', 2: 'Windows boot manager', 3: 'Windows boot loader',
          4: 'Windows resume application', 5: 'Memory tester', 6: 'Legacy NtLdr', 7: 'Legacy SetupLdr',
          8: 'Boot sector', 9: 'Startup module', 10: 'Generic application', 0xfffff: 'Firmware application'}

# bcdedit's names for the objects that hold settings other entries inherit.
_SHARED = {'{7ea2e1ac-2e61-4728-aaa3-896d9d0a9f0e}': '{globalsettings}',
           '{6efb52bf-1766-41db-a6b3-0ee5eff72bd7}': '{bootloadersettings}',
           '{1afa9c49-16ab-4a5c-901b-212802da9460}': '{resumeloadersettings}'}

_DEVICE, _PATH, _NAME, _RECOVERY = '11000001', '12000002', '12000004', '16000009'
_OS_DEVICE, _OS_FOLDER = '21000001', '22000002'
_DEFAULT, _MENU, _NEXT = '23000003', '24000001', '24000002'

# Element: (its label, the names of its numbers). An element without names is a yes or no, or text.
_SETTINGS = {
    '250000e0': ('Boot status policy', ('DisplayAllFailures', 'IgnoreAllFailures', 'IgnoreShutdownFailures',
                                        'IgnoreBootFailures', 'IgnoreCheckpointFailures', 'DisplayShutdownFailures',
                                        'DisplayBootFailures', 'DisplayCheckpointFailures')),
    '16000049': ('Test signing', ()),
    '26000027': ('Test signing (OS loader)', ()),
    '16000048': ('Integrity checks disabled', ()),
    '25000080': ('Safe mode', ('Minimal', 'Network', 'DsRepair')),
    '26000081': ('Safe mode alternate shell', ()),
    '260000e1': ('Early launch anti-malware drivers disabled', ()),
    '250000f0': ('Hypervisor launch', ('Off', 'Auto')),
    '16000010': ('Boot debugger', ()),
    '260000a0': ('Kernel debugger', ()),
    '26000090': ('Boot log', ()),
    '12000030': ('Load options', ()),
    '22000011': ('Kernel file', ()),
    '22000012': ('HAL file', ()),
}


def _text(value):
    return value if isinstance(value, str) else value.hex() if isinstance(value, bytes) else str(value or '')


def _setting(value, names=()):
    """A stored yes or no, number or text as text."""
    if not isinstance(value, bytes):
        return _text(value)
    number = int.from_bytes(value, 'little')
    if names:
        return names[number] if number < len(names) else f'{number} (not named)'
    return {0: 'No', 1: 'Yes'}.get(number, value.hex())


def _number(data, at):
    return struct.unpack_from('<I', data, at)[0]


def _utf16(data, at):
    """The UTF-16 text at an offset, up to its null."""
    text = data[at:].decode('utf-16-le', 'replace')
    return text.split('\0', 1)[0]


def _file(data, at):
    """A file reference: a version, a length, a source type, the device that holds the file, then its path."""
    device = at + 12
    return f'{_utf16(data, device + _number(data, device + 8))} on {_device_at(data, device)}'


def _device_at(data, at):
    """The device described at an offset: a type, flags and a length, then what the type needs from byte 16."""
    kind, body = _number(data, at), at + 16
    if kind == 6:
        style = _number(data, body + 20)
        if style == 0:
            return (f'partition {{{uuid.UUID(bytes_le=data[body:body + 16])}}} '
                    f'on GPT disk {{{uuid.UUID(bytes_le=data[body + 24:body + 40])}}}')
        if style == 1:
            return (f'partition at byte {struct.unpack_from("<Q", data, body)[0]} '
                    f'on MBR disk {_number(data, body + 24):08x}')
    elif kind == 5:
        return 'boot'
    elif kind == 8:
        parent = _number(data, body + 8)
        if _number(data, body) == 1:
            return f'a partition found by searching for {_utf16(data, body + 12)}'
        if parent:
            return _device_at(data, at + parent)
    elif kind == 0:
        source = _number(data, body)
        if source == 3:
            return f'RAM disk from {_file(data, body + 24)}'
        if source == 5:
            return _file(data, body + 4)
        if source == 6:
            return f'virtual disk {_device_at(data, body + 24)}'
    raise ValueError(f'device type {kind}')


def _device(value):
    """The partition, file or search a device element names, or its bytes when the form is not one read here."""
    if not isinstance(value, bytes) or not value:
        return ''
    try:
        return _device_at(value, 16)
    except (struct.error, ValueError, RecursionError):
        return f'not decoded: {value.hex()}'


def _objects(reg):
    """Each object of the store as (id, type, {element: value}), as stored."""
    folder = open_key(reg, 'Objects')
    if folder is None:
        return None
    found = []
    for key in folder.subkeys():
        kind = value_of(open_key(reg, f'Objects\\{key.name()}\\Description'), 'Type')
        elements = open_key(reg, f'Objects\\{key.name()}\\Elements')
        found.append((key.name().lower(), kind if isinstance(kind, int) else 0,
                      {element.name().lower(): value_of(element, 'Element')
                       for element in (elements.subkeys() if elements else ())}))
    return found


def _ids(value):
    return [str(item).lower() for item in (value if isinstance(value, list) else [value]) if item]


def _orders(objects):
    """What the two boot managers say about each entry's turn, by entry id."""
    orders = {}
    for _name, kind, elements in objects:
        if kind not in (0x10100001, 0x10100002):
            continue
        menu = 'Firmware order' if kind == 0x10100001 else 'Boot menu'
        for place, entry in enumerate(_ids(elements.get(_MENU)), 1):
            orders.setdefault(entry, []).append(f'{menu} {place}')
        if kind == 0x10100002:
            for entry in _ids(elements.get(_DEFAULT)):
                orders.setdefault(entry, []).append('Default')
        for entry in _ids(elements.get(_NEXT)):
            orders.setdefault(entry, []).append('Next start')
    return orders


def boot_rows(reg):
    """One row tuple (without the store) per entry, or None when the hive is not a boot store."""
    objects = _objects(reg)
    if objects is None:
        return None
    orders, rows = _orders(objects), []
    for name, kind, elements in objects:
        is_entry = kind >> 28 == 1
        settings = [f'{label}: {_setting(elements[element], names)}'
                    for element, (label, names) in _SETTINGS.items() if element in elements]
        if not settings and _RECOVERY not in elements and (not is_entry or kind == 0x10100001):
            # The firmware's boot manager only orders the others, and the rest are not started.
            continue
        entry_type = 'Shared settings' if kind >> 28 == 2 else f'Type {kind:#x}'
        if is_entry:
            entry_type = _TYPES.get(kind & 0xfffff, entry_type)
        rows.append((_text(elements.get(_NAME)) or _SHARED.get(name, ''), entry_type, '\n'.join(orders.get(name, [])),
                     _text(elements.get(_PATH)), _text(elements.get(_OS_FOLDER)) if kind & 0xfffff == 3 else '',
                     _device(elements.get(_OS_DEVICE if kind & 0xfffff == 3 else _DEVICE)),
                     _setting(elements[_RECOVERY]) if _RECOVERY in elements else '',
                     '\n'.join(settings), name))
    # What starts Windows comes first, and of those the ones in the boot menu.
    return sorted(rows, key=lambda row: (row[1] != _TYPES[3], not row[2]))


@artifact_processor
def windowsBootSettings(context):
    data_headers = ('Entry Name', 'Entry Type', 'Boot Order', 'Starts', 'Windows Folder', 'Device',
                    'Automatic Recovery', 'Other Settings', 'Entry ID', 'Boot Store')
    data_list, sources = [], []
    for source in sorted(found_hives(context, 'BCD')):
        relative = context.get_relative_path(source)
        sources.append(source)
        try:
            rows = boot_rows(open_hive(source, context))
        except (OSError, ValueError, Registry.RegistryException) as error:
            logfunc(f'Boot Settings: could not read {relative}: {type(error).__name__}')
            continue
        if rows is None:
            logfunc(f'Boot Settings: {relative} has no Objects key')
            continue
        data_list.extend(row + (relative,) for row in rows)
    return data_headers, data_list, '\n'.join(sources)
