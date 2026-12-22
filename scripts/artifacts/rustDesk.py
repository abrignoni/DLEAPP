"""RustDesk saved and discovered devices, connections, file transfers, log events and settings for DLEAPP.

Author: @AlexisBrignoni, Claude.

Reads the TOML files in RustDesk's configuration folder and the logs its processes write. File layouts and
message texts come from RustDesk's source at tag 1.5.5 (rustdesk/rustdesk c8fcee54fa301850cbe22190e0c2dc38ba4f67bf,
rustdesk/hbb_common 4aa4ed26519b15ede45ca3fa5b955c687b4cd3ae) and from known data made between RustDesk 1.5.5 on
Windows 11 and on Ubuntu 26.04; the notes say what was measured and what was not.
"""

import base64
import binascii
import json
import re
import tomllib
from datetime import datetime, timezone
from pathlib import Path

from scripts.ilapfuncs import artifact_processor, logfunc
from scripts.linux_links import recorded_time, seeker_of

# A log line: [date time.fraction offset] LEVEL [source file:line] message
_LOG_LINE = re.compile(r'^\[(\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d\.\d{1,6}) ([+-]\d\d:\d\d)\] ([A-Z]+) '
                       r'\[([^\]]+):\d+\] (.*)$')
_OPENED = re.compile(r'^#(\d+) Connection opened from (.*?)\.?$')
_CLOSED = re.compile(r'^#(\d+) Connection closed: (.*)$')
_JOB_IN = re.compile(r'^New job (-?\d+), write to (.* from remote .*)$')
_JOB_OUT = re.compile(r'^New job (-?\d+), read (.* to remote .*), (\d+) files$')
_CONTROLLED_JOB = re.compile(r'^new (read|write) File: (.*)$')
# The account folder is the one RustDesk's own folders are in.
_PROFILE = re.compile(r'.*?([^/]+)/(?:AppData/Roaming/RustDesk|\.config/rustdesk|\.local/share/logs/RustDesk|'
                      r'Library/(?:Preferences/com\.carriez\.RustDesk|Logs/RustDesk))/', re.IGNORECASE)
# Rust writes a string in debug form: in double quotes, with a backslash before a quote or a backslash.
_QUOTED = r'"((?:[^"\\]|\\.)*)"'
_PEER_INFO = re.compile(r'^handle_peer_info :PeerInfo \{ username: ' + _QUOTED + ', hostname: ' + _QUOTED
                        + ', platform: ' + _QUOTED)
_FILE_ENTRY = re.compile(r'FileEntry \{ entry_type: \w+, name: ' + _QUOTED + r', is_hidden: \w+, size: (\d+)')
_ESCAPE = re.compile(r'\\(u\{([0-9a-fA-F]{1,6})\}|.)')

# Log lines reported by RustDesk Log Events: event, source file, pattern. A group named id is the Remote ID
# column and one named value the Details column.
_EVENT_RULES = (
    ('RustDesk ID generated', 'config.rs', re.compile(r'^Generated id (?P<value>\S+)$')),
    ('Outgoing session started', 'flutter.rs', re.compile(r'^Session (?P<id>.+) start, use texture render: ')),
    ('Remote address received', 'client.rs', re.compile(r'^\S+ Hole Punched (?P<id>\S+) = (?P<value>\S+)$')),
    ('Closed by the remote side', 'io_loop.rs',
     re.compile(r'^Received CloseReason from the controlled side: "(?P<value>.*)"$')),
    ('Outgoing session error', 'client.rs', re.compile(r'^Connection closed: (?P<value>.+)$')),
    ('Outgoing session ended', 'io_loop.rs', re.compile(r'^Exit io_loop of id=(?P<id>.+)$')),
    ('Port forward listening on this computer', 'port_forward.rs', re.compile(r'^listening on port (?P<value>\S+)$')),
    ('Port forward used from', 'port_forward.rs', re.compile(r'^new connection from (?P<value>\S+)$')),
    ('File skipped', 'fs.rs', re.compile(r'^skip (?P<value>file \d+ in job -?\d+)$')),
    ('Terminal opened on this computer', 'terminal_service.rs',
     re.compile(r'^Terminal (?P<value>\d+) opened successfully')),
    ('Repeated wrong passwords', 'connection.rs',
     re.compile(r'^Temporary password rotated after too many consecutive wrong attempts: (?P<value>.*)$')),
    ('Screen recording', 'io_loop.rs', re.compile(r'^record screen start: (?P<value>\w+)$')),
    ('Restarted by the remote side', 'connection.rs', re.compile(r'^Restart by the peer$')),
)

# Settings left out: window layout, network and codec test results, and the keys RustDesk makes for itself.
_SETTINGS_LEFT_OUT = ('size', 'ui_flutter', 'kb_layout_type', 'nat_type', 'serial', 'key_confirmed',
                      'keys_confirmed', 'enc_id', 'salt', 'key_pair', 'av1-test', 'remote-menubar-drag-left',
                      'remote-menubar-drag-right')
_SECRET_SETTINGS = ('unlock_pin', 'trusted_devices', 'trusted_devices_v2')
_SECRET_ENDINGS = ('password', 'token')


__artifacts_v2__ = {
    "rustDeskPeers": {
        "name": "RustDesk Remote Devices",
        "description": "Devices RustDesk on this computer kept a saved file for, one row per file. In the known data each "
                       "had accepted a connection from this computer.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "Multi-platform - Remote Access",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the file RustDesk keeps for each remote device in config\\peers on Windows and in "
                 ".config/rustdesk/peers on Linux; the macOS folder is from RustDesk's source. File Modified is "
                 "when that file was last saved, not the time of a connection: in the known data it matched the "
                 "arrival of the other device's details on two rows and the close of a session on one. Remote ID is "
                 "the file's name, and is an address when the connection was made to an address. A name starting "
                 "with base64_ is decoded: RustDesk encodes an ID holding a character a file name cannot; none was "
                 "in the known data. Remote User, Remote Computer and Remote Platform are what the other device "
                 "sent. RustDesk deletes the file of a device that never sent its platform when it lists devices "
                 "(https://github.com/rustdesk/hbb_common/blob/4aa4ed26519b15ede45ca3fa5b955c687b4cd3ae/src/config.rs#L2066-L2068), "
                 "so a refused or unanswered device may appear only in RustDesk Log Events. Last Local Folder and "
                 "Last Remote Folder are the local_dir and remote_dir options; RustDesk keeps the remote one per "
                 "remote user name. Both were filled on one row of the known data and empty on two, one of which "
                 "had a file transfer session. Unfinished Transfers are the transfers still in RustDesk's job lists "
                 "when a session to the device last ended or reconnected "
                 "(https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/src/client/io_loop.rs#L1477-L1497). "
                 "Unfinished Transfers and Alias were empty and Saved Passwords was None on every row of the known "
                 "data. Saved Passwords names the kinds stored, never the value. It is blank when the file has no "
                 "password field, as in an empty or cut file. Tested on known data made with RustDesk 1.5.5 in ten "
                 "sessions between a Windows 11 and an Ubuntu 26.04 lab computer; row counts are in sample_data. "
                 "Not tested: macOS, other versions, renamed custom clients and connections that only go through a "
                 "relay server.",
        "paths": ('*/AppData/Roaming/RustDesk/config/peers/*.toml',
                  '*/.config/rustdesk/peers/*.toml',
                  '*/Library/Preferences/com.carriez.RustDesk/peers/*.toml'),
        "output_types": ["standard"],
        "artifact_icon": "monitor",
        "sample_data": {
            "windows11_arm_rustdesk_known_20261222": "RustDesk 1.5.5 on Windows 11 build 26300 (ARM64) | 1 row",
            "ubuntu2604_arm64_rustdesk_known_20261222": "RustDesk 1.5.5 on Ubuntu 26.04 (aarch64) | 2 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 0 rows (no file matches the declared paths)",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (no file matches the declared paths)",
        },
    },
    "rustDeskDiscovered": {
        "name": "RustDesk Discovered Devices",
        "description": "Other devices running RustDesk that answered when RustDesk on this computer searched the local "
                       "network, one row per saved entry.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "Multi-platform - Remote Access",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads RustDesk_lan_peers.toml in RustDesk's configuration folder, where RustDesk saves the "
                 "devices that answered when it searched the local network "
                 "(https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/src/lan.rs#L313-L352). "
                 "A row means the device answered a search, not that anyone connected to it. File Modified is when "
                 "the list was last saved, which a search or the removal of a device does; the file holds no time "
                 "for each device. Answered Last Search is the online flag, which RustDesk clears for every device "
                 "when a search starts. RustDesk 1.1.9 kept a simpler list with no addresses and no flag "
                 "(https://github.com/rustdesk/rustdesk/blob/d716e2b40c38737f1aa3f16de0dec67394a6ac68/src/rendezvous_mediator.rs#L616-L638), "
                 "so those two columns are empty for its files. RustDesk keeps one entry per remote ID and user "
                 "name. User, Computer, Platform and the MAC address are what the device sent; the IP address is "
                 "the one its answer came from. Written from RustDesk's source at versions 1.1.9 and 1.5.5: no "
                 "search was made in the known data, so no image tested holds this file.",
        "paths": ('*/AppData/Roaming/RustDesk/config/RustDesk_lan_peers.toml',
                  '*/.config/rustdesk/RustDesk_lan_peers.toml',
                  '*/Library/Preferences/com.carriez.RustDesk/RustDesk_lan_peers.toml'),
        "output_types": ["standard"],
        "artifact_icon": "wifi",
        "sample_data": {
            "windows11_arm_rustdesk_known_20261222": "RustDesk 1.5.5 on Windows 11 build 26300 (ARM64) | 0 rows (no file matches the declared paths)",
            "ubuntu2604_arm64_rustdesk_known_20261222": "RustDesk 1.5.5 on Ubuntu 26.04 (aarch64) | 0 rows (no file matches the declared paths)",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 0 rows (no file matches the declared paths)",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (no file matches the declared paths)",
        },
    },
    "rustDeskIncoming": {
        "name": "RustDesk Incoming Connections",
        "description": "Connections RustDesk logged as opened to this computer, accepted or not, one row per connection.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "Multi-platform - Remote Access",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the logs RustDesk writes on Windows (AppData\\Roaming\\RustDesk\\log), Linux "
                 "(.local/share/logs/RustDesk) and macOS (Library/Logs/RustDesk, from RustDesk's source: "
                 "https://github.com/rustdesk/hbb_common/blob/4aa4ed26519b15ede45ca3fa5b955c687b4cd3ae/src/config.rs#L973). "
                 "Times are converted to UTC with the offset each line carries. Opened is when RustDesk logged the "
                 "connection, before anyone accepted it "
                 "(https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/src/server/connection.rs#L1602). "
                 "Close Reason is RustDesk's own text and does not show whether a connection was accepted. In the "
                 "known data connection manager was written both when a request was refused and when an accepted "
                 "session was ended with Disconnect on this computer. Timeout was the request nobody answered, but "
                 "RustDesk also writes it when an accepted session goes silent "
                 "(https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/src/server/connection.rs#L1273-L1277). "
                 "An empty Opened or Closed means the logs read hold no matching line. These lines do not name the "
                 "remote ID or say whether the session was remote control, file transfer, a terminal or a port "
                 "forward. The address can be a local or a public one: the known data has the same computer under "
                 "both. A close is paired with the latest open of the same number in the same log folder, because "
                 "RustDesk starts from a random number each time it runs "
                 "(https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/src/server.rs#L137). "
                 "Tested on known data made with RustDesk 1.5.5 in ten sessions between a Windows 11 and an Ubuntu "
                 "26.04 lab computer; row counts are in sample_data. Not tested: macOS, other versions, renamed "
                 "custom clients and connections that only go through a relay server.",
        "paths": ('*/AppData/Roaming/RustDesk/log/*.log',
                  '*/.local/share/logs/RustDesk/*.log',
                  '*/Library/Logs/RustDesk/*.log'),
        "output_types": ["standard"],
        "artifact_icon": "log-in",
        "sample_data": {
            "windows11_arm_rustdesk_known_20261222": "RustDesk 1.5.5 on Windows 11 build 26300 (ARM64) | 9 rows",
            "ubuntu2604_arm64_rustdesk_known_20261222": "RustDesk 1.5.5 on Ubuntu 26.04 (aarch64) | 2 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 0 rows (no file matches the declared paths)",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (no file matches the declared paths)",
        },
    },
    "rustDeskFileTransfers": {
        "name": "RustDesk File Transfers",
        "description": "File and folder transfers RustDesk logged as started, on the computer that connected and "
                       "on the one being controlled, one row per transfer.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "Multi-platform - Remote Access",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the logs RustDesk writes on Windows (AppData\\Roaming\\RustDesk\\log), Linux "
                 "(.local/share/logs/RustDesk) and macOS (Library/Logs/RustDesk, from RustDesk's source: "
                 "https://github.com/rustdesk/hbb_common/blob/4aa4ed26519b15ede45ca3fa5b955c687b4cd3ae/src/config.rs#L973). "
                 "Times are converted to UTC with the offset each line carries. A row means a transfer was started, "
                 "not that anything was copied. In the known data a file skipped because it was already there has a "
                 "row on both computers, and RustDesk Log Events reports the skip only on the computer that "
                 "connected: on the one being controlled it looks the same as a copied file. A folder is one row. "
                 "On the computer that connected, the log gives both paths "
                 "(https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/src/client/io_loop.rs#L876), "
                 "and the number of files only when sending "
                 "(https://github.com/rustdesk/rustdesk/blob/c8fcee54fa301850cbe22190e0c2dc38ba4f67bf/src/client/io_loop.rs#L949). "
                 "On the computer being controlled it gives only the local path. The lines do not name the other "
                 "device. Unfinished transfers RustDesk loads again from an earlier session are logged with other "
                 "text and are not reported here. Files copied through the clipboard were not tested. Tested on "
                 "known data made with RustDesk 1.5.5 in ten sessions between a Windows 11 and an Ubuntu 26.04 lab "
                 "computer; row counts are in sample_data. Not tested: macOS, other versions, renamed custom "
                 "clients and connections that only go through a relay server.",
        "paths": ('*/AppData/Roaming/RustDesk/log/*.log',
                  '*/.local/share/logs/RustDesk/*.log',
                  '*/Library/Logs/RustDesk/*.log'),
        "output_types": ["standard"],
        "artifact_icon": "file",
        "sample_data": {
            "windows11_arm_rustdesk_known_20261222": "RustDesk 1.5.5 on Windows 11 build 26300 (ARM64) | 7 rows",
            "ubuntu2604_arm64_rustdesk_known_20261222": "RustDesk 1.5.5 on Ubuntu 26.04 (aarch64) | 7 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 0 rows (no file matches the declared paths)",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (no file matches the declared paths)",
        },
    },
    "rustDeskLogEvents": {
        "name": "RustDesk Log Events",
        "description": "Selected RustDesk log lines: outgoing sessions with the remote ID, the remote user and "
                       "computer name, port forwards, remote terminals and session ends.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "Multi-platform - Remote Access",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the logs RustDesk writes on Windows (AppData\\Roaming\\RustDesk\\log), Linux "
                 "(.local/share/logs/RustDesk) and macOS (Library/Logs/RustDesk, from RustDesk's source: "
                 "https://github.com/rustdesk/hbb_common/blob/4aa4ed26519b15ede45ca3fa5b955c687b4cd3ae/src/config.rs#L973). "
                 "Times are converted to UTC with the offset each line carries. Remote ID is filled only when the "
                 "line itself names it, and is an address when the connection was made to an address. One log can "
                 "hold several sessions, so a line without a Remote ID is not tied to one here. Outgoing session "
                 "started is written before the other side accepts; Remote device details received came only after "
                 "it accepted in the known data. A retry writes no new start and some sessions had no end line, so "
                 "starts and ends do not pair one to one. Remote address received is written before the connection "
                 "is made. RustDesk ID generated is an ID RustDesk made from the network card address "
                 "(https://github.com/rustdesk/hbb_common/blob/4aa4ed26519b15ede45ca3fa5b955c687b4cd3ae/src/config.rs#L1207-L1227); "
                 "it matched the ID the other computer connected to in the known data, and a changed ID would not "
                 "show here. These events come from RustDesk's source and were not seen in the known data: Outgoing "
                 "session error, Repeated wrong passwords, Screen recording and Restarted by the remote side. "
                 "Tested on known data made with RustDesk 1.5.5 in ten sessions between a Windows 11 and an Ubuntu "
                 "26.04 lab computer; row counts are in sample_data. Not tested: macOS, other versions, renamed "
                 "custom clients and connections that only go through a relay server.",
        "paths": ('*/AppData/Roaming/RustDesk/log/*.log',
                  '*/.local/share/logs/RustDesk/*.log',
                  '*/Library/Logs/RustDesk/*.log'),
        "output_types": ["standard"],
        "artifact_icon": "activity",
        "sample_data": {
            "windows11_arm_rustdesk_known_20261222": "RustDesk 1.5.5 on Windows 11 build 26300 (ARM64) | 11 rows",
            "ubuntu2604_arm64_rustdesk_known_20261222": "RustDesk 1.5.5 on Ubuntu 26.04 (aarch64) | 32 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 0 rows (no file matches the declared paths)",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (no file matches the declared paths)",
        },
    },
    "rustDeskSettings": {
        "name": "RustDesk Settings",
        "description": "RustDesk settings, such as how connections are approved, direct IP access, the rendezvous server "
                       "recorded and the last remote ID.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "Multi-platform - Remote Access",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads RustDesk.toml, RustDesk2.toml, RustDesk_local.toml and RustDesk_default.toml in RustDesk's "
                 "configuration folder; the last was not in the known data. Names are RustDesk's own and values are "
                 "shown as text: a setting inside a table is named table.setting and a list is joined with commas. "
                 "A password, PIN, token or trusted device list is reported only as stored or empty. Left out: the "
                 "encrypted ID, salt and key pair RustDesk makes for itself and their confirmation flags, the "
                 "serial number, keyboard layout type, window layout, and network and codec test results. On "
                 "Windows the service keeps its own copy under the LocalService profile, and on Linux under root. "
                 "remote_id held the last remote ID used in the known data. The macOS folder is from RustDesk's "
                 "source. Not read: RustDesk_hwcodec.toml (hardware video codec check results), and the address "
                 "book and device group files RustDesk_ab and RustDesk_group, which RustDesk encrypts "
                 "(https://github.com/rustdesk/hbb_common/blob/4aa4ed26519b15ede45ca3fa5b955c687b4cd3ae/src/config.rs#L2700-L2715 "
                 "and #L2829-L2846) and which were not in the known data. Tested on known data made with RustDesk "
                 "1.5.5 in ten sessions between a Windows 11 and an Ubuntu 26.04 lab computer; row counts are in "
                 "sample_data. Not tested: macOS, other versions, renamed custom clients and connections that only "
                 "go through a relay server.",
        "paths": ('*/AppData/Roaming/RustDesk/config/RustDesk.toml',
                  '*/AppData/Roaming/RustDesk/config/RustDesk2.toml',
                  '*/AppData/Roaming/RustDesk/config/RustDesk_local.toml',
                  '*/AppData/Roaming/RustDesk/config/RustDesk_default.toml',
                  '*/.config/rustdesk/RustDesk.toml',
                  '*/.config/rustdesk/RustDesk2.toml',
                  '*/.config/rustdesk/RustDesk_local.toml',
                  '*/.config/rustdesk/RustDesk_default.toml',
                  '*/Library/Preferences/com.carriez.RustDesk/RustDesk.toml',
                  '*/Library/Preferences/com.carriez.RustDesk/RustDesk2.toml',
                  '*/Library/Preferences/com.carriez.RustDesk/RustDesk_local.toml',
                  '*/Library/Preferences/com.carriez.RustDesk/RustDesk_default.toml'),
        "output_types": ['html', 'tsv', 'lava'],
        "artifact_icon": "settings",
        "sample_data": {
            "windows11_arm_rustdesk_known_20261222": "RustDesk 1.5.5 on Windows 11 build 26300 (ARM64) | 14 rows",
            "ubuntu2604_arm64_rustdesk_known_20261222": "RustDesk 1.5.5 on Ubuntu 26.04 (aarch64) | 10 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 0 rows (no file matches the declared paths)",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (no file matches the declared paths)",
        },
    },
}


def rust_text(value):
    """The text of a string Rust wrote in debug form."""
    def plain(match):
        if match.group(2):
            code = int(match.group(2), 16)
            return chr(code) if code < 0x110000 else match.group(0)
        return {'n': '\n', 'r': '\r', 't': '\t', '0': '\0'}.get(match.group(1), match.group(1))
    return _ESCAPE.sub(plain, value)


def device_id(stem):
    """The remote ID a device file is named for. RustDesk stores an ID holding a character a file name cannot as
    base64_ and the ID in base64."""
    if stem.startswith('base64_') and len(stem) > len('base64_'):
        try:
            return base64.b64decode(stem[len('base64_'):], validate=True).decode('utf-8')
        except (binascii.Error, UnicodeDecodeError):
            return stem
    return stem


def profile_of(relative):
    """The account whose folder a file is in, from its path."""
    found = _PROFILE.findall(relative.replace('\\', '/'))
    return found[-1] if found else ''


def split_paths(text, separator):
    """(local path, remote path) of a transfer line. A file name can hold the separator's words too, so the split
    kept is the one that leaves both paths ending in the same name, as RustDesk's transfers do."""
    parts = text.split(separator)
    splits = [(separator.join(parts[:at]), separator.join(parts[at:])) for at in range(1, len(parts))]
    for local, remote in splits:
        if re.split(r'[\\/]', local)[-1] == re.split(r'[\\/]', remote)[-1]:
            return local, remote
    return splits[-1]


def parse_log_line(line):
    """(UTC time, source file name, message) of a RustDesk log line, or None."""
    match = _LOG_LINE.match(line)
    if not match:
        return None
    day, clock, offset, _level, place, message = match.groups()
    try:
        stamp = datetime.strptime(f'{day} {clock} {offset}', '%Y-%m-%d %H:%M:%S.%f %z').astimezone(timezone.utc)
    except (ValueError, OverflowError):
        return None
    return stamp, re.split(r'[\\/]', place)[-1], message


def match_event(place, message):
    """(event, remote ID, details) for a reported log line, or None."""
    if place == 'ui_session_interface.rs':
        found = _PEER_INFO.match(message)
        if found:
            user, host, platform = (rust_text(part) for part in found.groups())
            return 'Remote device details received', '', f'User: {user}; Computer: {host}; Platform: {platform}'
        return None
    if place == 'io_loop.rs' and message.startswith('job set_files: '):
        names = [f'{rust_text(name)} ({size} bytes)' for name, size in _FILE_ENTRY.findall(message) if name]
        return ('Files in a received folder', '', '; '.join(names)) if names else None
    for event, rule_place, pattern in _EVENT_RULES:
        found = pattern.match(message) if place == rule_place else None
        if found:
            groups = found.groupdict()
            value = groups.get('value', '')
            return event, groups.get('id', ''), rust_text(value) if place == 'io_loop.rs' else value
    return None


def match_transfer(folder, place, message):
    """(job, direction, role, local path, remote path, file count) for a line that starts a transfer, or None.
    The connecting side writes a New job line. The controlled side writes only the file line, in its cm or server
    log; the connecting side writes that line too, so it is read from those two folders alone."""
    if place == 'io_loop.rs':
        found = _JOB_IN.match(message)
        if found:
            return (found.group(1), 'To this computer', 'Connected to the other device',
                    *split_paths(found.group(2), ' from remote '), '')
        found = _JOB_OUT.match(message)
        if found:
            return (found.group(1), 'From this computer', 'Connected to the other device',
                    *split_paths(found.group(2), ' to remote '), int(found.group(3)))
    elif place == 'fs.rs' and folder in ('cm', 'server'):
        found = _CONTROLLED_JOB.match(message)
        if found:
            return ('', 'From this computer' if found.group(1) == 'read' else 'To this computer',
                    'Controlled by the other device',
                    found.group(2), '', '')
    return None


def pair_connections(records):
    """[(opened, closed, number, address, reason)] from one log folder's (time, message) records in time order.
    A number is reused once RustDesk restarts, so a close belongs to the last open with its number."""
    rows, waiting = [], {}
    for stamp, message in records:
        found = _OPENED.match(message)
        if found:
            waiting[found.group(1)] = len(rows)
            rows.append([stamp, '', int(found.group(1)), found.group(2), ''])
            continue
        found = _CLOSED.match(message)
        if found:
            at = waiting.pop(found.group(1), None)
            if at is None:
                rows.append(['', stamp, int(found.group(1)), '', found.group(2)])
            else:
                rows[at][1], rows[at][4] = stamp, found.group(2)
    return rows


def setting_rows(table, prefix=''):
    """[(setting, value)] of a parsed settings file, with a secret's value replaced by whether one is stored."""
    rows = []
    for name, value in table.items():
        if name in _SETTINGS_LEFT_OUT:
            continue
        if name in _SECRET_SETTINGS or name.lower().endswith(_SECRET_ENDINGS):
            rows.append((prefix + name, 'Stored, value not shown' if value else 'Empty'))
        elif isinstance(value, dict):
            rows.extend(setting_rows(value, f'{prefix}{name}.'))
        elif isinstance(value, list):
            rows.append((prefix + name, ', '.join(str(item) for item in value)))
        else:
            rows.append((prefix + name, str(value)))
    return rows


def last_remote_folders(value):
    """The remote_dir option as text: RustDesk stores a JSON object of remote user name to folder."""
    try:
        folders = json.loads(value)
    except ValueError:
        return value
    if not isinstance(folders, dict):
        return value
    return '; '.join(f'{user}: {folder}' for user, folder in folders.items())


def unfinished_transfers(transfer):
    """The transfers a device file holds as unfinished, as text. RustDesk stores each as JSON: remote is the path on
    the other device and to the path on this computer, in both lists."""
    found = []
    for name, sign in (('read_jobs', '{to} to remote {remote}'), ('write_jobs', 'remote {remote} to {to}')):
        for job in transfer.get(name, []):
            try:
                stored = json.loads(job)
                found.append(sign.format(to=stored['to'], remote=stored['remote']))
            except (ValueError, KeyError, TypeError):
                found.append(str(job))
    return '; '.join(found)


def discovered_devices(peers):
    """The entries of a RustDesk_lan_peers.toml as tables. RustDesk 1.1.9 stored them as the JSON text of a list of
    ID, user name, computer name and platform, with no address and no online flag."""
    if isinstance(peers, str):
        return [dict(zip(('id', 'username', 'hostname', 'platform'), entry)) for entry in json.loads(peers or '[]')]
    return peers


def _files(context):
    """(path, relative path) of each file found, once, in name order."""
    for path in sorted({str(found) for found in context.get_files_found()}):
        if Path(path).is_file():
            yield path, context.get_relative_path(path).replace('\\', '/')


def _tables(context, label):
    """(path, relative path, parsed table) of each TOML file found."""
    for path, relative in _files(context):
        try:
            with open(path, 'rb') as handle:
                yield path, relative, tomllib.load(handle)
        except (OSError, ValueError) as exc:
            logfunc(f'{label}: could not read {relative}: {exc}')


def _log_records(context, label):
    """({(profile, log folder, folder path): [(time, source file name, message)]}, sources). Records are in time
    order over the files a folder's log was rotated into."""
    logs, sources = {}, []
    for path, relative in _files(context):
        records, unread = [], 0
        try:
            with open(path, encoding='utf-8', errors='replace', newline='\n') as handle:
                for line in handle:
                    line = line.rstrip('\r\n')
                    parsed = parse_log_line(line)
                    if parsed:
                        records.append(parsed)
                    elif line.strip():
                        unread += 1
        except OSError as exc:
            logfunc(f'{label}: could not read {relative}: {exc}')
            continue
        sources.append(path)
        if unread:
            logfunc(f'{label}: {relative}: {unread} lines without a time not read')
        where = relative.rpartition('/')[0]
        folder = where.rpartition('/')[2]
        folder = 'main' if folder.lower() in ('log', 'rustdesk') else folder
        logs.setdefault((profile_of(relative), folder, where), []).extend(records)
    for records in logs.values():
        records.sort(key=lambda record: record[0])
    return logs, sources


@artifact_processor
def rustDeskPeers(context):
    data_headers = (('File Modified', 'datetime'), 'Remote ID', 'Remote User', 'Remote Computer',
                    'Remote Platform', 'Alias', 'Last Local Folder', 'Last Remote Folder', 'Port Forwards',
                    'Unfinished Transfers', 'Saved Passwords', 'Profile')
    data_list, sources = [], []
    seeker = seeker_of(context)
    for path, relative, table in _tables(context, 'RustDesk Remote Devices'):
        info, options = table.get('info', {}), table.get('options', {})
        saved = ['Connection'] if table.get('password') else []
        saved += [name for name in ('os-password', 'rdp_password') if options.get(name)]
        forwards = '; '.join(f'{local} to {host}:{remote}' for local, host, remote in table.get('port_forwards', []))
        sources.append(path)
        data_list.append((recorded_time(seeker, path, None), device_id(Path(relative).stem),
                          info.get('username', ''), info.get('hostname', ''), info.get('platform', ''),
                          options.get('alias', ''), options.get('local_dir', ''),
                          last_remote_folders(options.get('remote_dir', '')), forwards,
                          unfinished_transfers(table.get('transfer', {})), ', '.join(saved) or ('None' if 'password' in table else ''), profile_of(relative)))
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def rustDeskDiscovered(context):
    data_headers = (('File Modified', 'datetime'), 'Remote ID', 'User', 'Computer', 'Platform',
                    'IP and MAC Addresses', 'Answered Last Search', 'Profile')
    data_list, sources = [], []
    seeker = seeker_of(context)
    for path, relative, table in _tables(context, 'RustDesk Discovered Devices'):
        sources.append(path)
        modified = recorded_time(seeker, path, None)
        try:
            peers = discovered_devices(table.get('peers', []))
        except (ValueError, TypeError) as exc:
            logfunc(f'RustDesk Discovered Devices: could not read the devices in {relative}: {exc}')
            continue
        for peer in peers:
            addresses = '; '.join(f'{address} ({mac})' if mac else address
                                  for address, mac in peer.get('ip_mac', {}).items())
            data_list.append((modified, peer.get('id', ''), peer.get('username', ''), peer.get('hostname', ''),
                              peer.get('platform', ''), addresses,
                              {True: 'Yes', False: 'No'}.get(peer.get('online'), ''), profile_of(relative)))
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def rustDeskIncoming(context):
    data_headers = (('Opened', 'datetime'), ('Closed', 'datetime'), 'Address (as logged)', 'Close Reason',
                    'Connection Number', 'Profile')
    data_list = []
    logs, sources = _log_records(context, 'RustDesk Incoming Connections')
    for (profile, _folder, _where), records in logs.items():
        lines = [(stamp, message) for stamp, place, message in records if place == 'connection.rs']
        data_list.extend((opened, closed, address, reason, number, profile)
                         for opened, closed, number, address, reason in pair_connections(lines))
    data_list.sort(key=lambda row: row[0] or row[1])
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def rustDeskFileTransfers(context):
    data_headers = (('Timestamp', 'datetime'), 'Direction', 'Path on This Computer', 'Path on the Other Device',
                    'Files', 'This Computer Was', 'Job Number', 'Log', 'Profile')
    data_list = []
    logs, sources = _log_records(context, 'RustDesk File Transfers')
    for (profile, folder, _where), records in logs.items():
        for stamp, place, message in records:
            found = match_transfer(folder, place, message)
            if found:
                job, direction, role, local, remote, count = found
                data_list.append((stamp, direction, local, remote, count, role, job, folder, profile))
    data_list.sort(key=lambda row: row[0])
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def rustDeskLogEvents(context):
    data_headers = (('Timestamp', 'datetime'), 'Event', 'Remote ID', 'Details', 'Log', 'Profile')
    data_list = []
    logs, sources = _log_records(context, 'RustDesk Log Events')
    for (profile, folder, _where), records in logs.items():
        for stamp, place, message in records:
            found = match_event(place, message)
            if found:
                data_list.append((stamp, *found, folder, profile))
    data_list.sort(key=lambda row: row[0])
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def rustDeskSettings(context):
    data_headers = ('Setting', 'Value', 'Settings File', 'Profile')
    data_list, sources = [], []
    for path, relative, table in _tables(context, 'RustDesk Settings'):
        sources.append(path)
        data_list.extend((name, value, Path(relative).name, profile_of(relative))
                         for name, value in setting_rows(table))
    return data_headers, data_list, '\n'.join(sources)
