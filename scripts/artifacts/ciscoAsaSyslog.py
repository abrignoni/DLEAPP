"""Cisco ASA syslog messages saved to a log file: the whole log, VPN session events, AAA
authentication results and the commands users executed, for DLEAPP.

Author: @AlexisBrignoni, Claude.
"""

__artifacts_v2__ = {
    "ciscoAsaMessages": {
        "name": "Cisco ASA - Syslog Messages",
        "description": 'Cisco ASA syslog messages in a saved log, one row per line that holds an ASA message ID: the time, '
                       'the level, the message ID and the message text.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-08",
        "last_update_date": "2026-12-08",
        "requirements": "none",
        "category": "Multi-platform - Logs & Diagnostics",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": 'Reads files whose path holds asa (any case) and, later in the path, .log (lowercase), such as '
                 'cisco-asa.log, asa.log.1 or asa.log.gz; this also matches any .log file under a folder whose name '
                 'holds asa. It keeps only a file in which one of the first 1,000 lines holds an ASA message ID '
                 '(%ASA-, then a level and a six-digit number), whatever the length of those lines; a file named .gz '
                 'is decompressed first. An ASA log whose path has no asa before .log is not found. Each line is read '
                 'as the text before %ASA- (the prefix), the level, the message ID and the message text, as Cisco '
                 'documents the format ([<PRI>]: [Timestamp] [Device-ID] : %ASA-Class-Level-Message_number: '
                 'Message_text; level 0 to 7, the lower the more severe; the class appears only in EMBLEM format) '
                 '(Cisco Secure Firewall ASA Series Syslog Messages, '
                 'https://www.cisco.com/c/en/us/td/docs/security/asa/syslog/asa-syslog/about.html). Time (UTC) is an '
                 'RFC 3339 time at the start of the prefix, after any <PRI>, converted with its offset; it is blank '
                 'when the prefix starts with another time format (such as a month and day with no zone), and the '
                 'Prefix column of Cisco ASA - Syslog Messages keeps that text, with surrounding whitespace removed. '
                 'Host is the text between an RFC 3339 time and %ASA-, without a trailing colon. Cisco documents that '
                 'the ASA writes RFC 5424 times in UTC (about.html); a time with another offset may have been written '
                 'by the syslog server that saved the file, and which of the two wrote it is not established. Message '
                 'Text is the text after the message ID, with trailing whitespace removed. The other artifacts of this'
                 ' module break out the VPN, authentication and command messages; this one keeps every line that holds'
                 ' an ASA message ID, including connection build and teardown messages, which the other artifacts do '
                 "not parse. Run on null404_turkey_triage_asa_syslog, the ASA log of the Null404 'Turkey Triage' CTF: "
                 '7,413 lines, every one with an ASA message ID and an RFC 3339 time (6,291 with a -04:00 offset, '
                 '1,122 with -05:00), spanning 47 days. Host held one value on every row of every artifact. The log '
                 'has no line for 28 days: 6,291 lines come before that gap and 1,122 after it, in the last 1.2 days '
                 'of the span. All 7,413 lines are reported. Lines with no ASA message ID are counted in the run log '
                 'and not reported. Level held five values and Message ID 63.',
        "paths": ("*[Aa][Ss][Aa]*.log*",),
        "output_types": "standard",
        "artifact_icon": "shield",
        "sample_data": {
            "null404_turkey_triage_asa_syslog": "Cisco ASAv syslog (CTF) | 7413 rows",
        },
    },
    "ciscoAsaVpnEvents": {
        "name": "Cisco ASA - VPN Session Events",
        "description": 'Cisco ASA VPN messages that name a group, user and client IP in the forms listed in the notes, one '
                       'row per message: the group, user and client IP the message names, the address assigned to the '
                       'session, the client type, and for a disconnect the session type, duration, bytes and reason.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-08",
        "last_update_date": "2026-12-08",
        "requirements": "none",
        "category": "Multi-platform - Remote Access",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": 'Reads files whose path holds asa (any case) and, later in the path, .log (lowercase), such as '
                 'cisco-asa.log, asa.log.1 or asa.log.gz; this also matches any .log file under a folder whose name '
                 'holds asa. It keeps only a file in which one of the first 1,000 lines holds an ASA message ID '
                 '(%ASA-, then a level and a six-digit number), whatever the length of those lines; a file named .gz '
                 'is decompressed first. An ASA log whose path has no asa before .log is not found. Each line is read '
                 'as the text before %ASA- (the prefix), the level, the message ID and the message text, as Cisco '
                 'documents the format ([<PRI>]: [Timestamp] [Device-ID] : %ASA-Class-Level-Message_number: '
                 'Message_text; level 0 to 7, the lower the more severe; the class appears only in EMBLEM format) '
                 '(Cisco Secure Firewall ASA Series Syslog Messages, '
                 'https://www.cisco.com/c/en/us/td/docs/security/asa/syslog/asa-syslog/about.html). Time (UTC) is an '
                 'RFC 3339 time at the start of the prefix, after any <PRI>, converted with its offset; it is blank '
                 'when the prefix starts with another time format (such as a month and day with no zone), and the '
                 'Prefix column of Cisco ASA - Syslog Messages keeps that text, with surrounding whitespace removed. '
                 'Host is the text between an RFC 3339 time and %ASA-, without a trailing colon. Cisco documents that '
                 'the ASA writes RFC 5424 times in UTC (about.html); a time with another offset may have been written '
                 'by the syslog server that saved the file, and which of the two wrote it is not established. A row is'
                 ' any message whose text starts with Group <group> User <user> IP <address> (the form 113039, 716002 '
                 'and the 722xxx IDs listed below use, brackets optional) or Group = group, Username = user, IP = '
                 'address (the prefix Cisco documents for tunnel messages, such as 113019), and a 734001 DAP message '
                 'in the form User user, Addr address, Connection type. 722041 uses a TunnelGroup form and is not '
                 'reported; that log has 3 such lines. Cisco defines IP in the Group = form as the public IP address '
                 'of the remote access client or L2L peer (about.html), so a Group = row can belong to a remote access'
                 ' session or a LAN-to-LAN tunnel, and this artifact does not tell them apart; and in 722051 and '
                 '722055 as the public IP address of the connected client; Addr in 734001 is the IP address of the '
                 'remote client (syslog-messages-722001-to-776020.html). Group is the tunnel group in the Group = form'
                 ' and the group policy that allowed the user access in 722051 and 722055, as Cisco defines each. '
                 'Event is the text after those fields. Assigned IPv4 and Assigned IPv6 are the addresses 722051 says '
                 'were assigned to the client. Client Type is the user-agent string the client provided (722055). '
                 'Session Type, Duration, Bytes Transmitted, Bytes Received and Reason come from 113019 (session '
                 'disconnected); Duration is as stored, in hours, minutes and seconds; Reason is also filled from '
                 '716002 (WebVPN session terminated) and 722037 (SVC closing connection) '
                 '(syslog-messages-101001-to-199021.html, syslog-messages-715001-to-721019.html, '
                 'syslog-messages-722001-to-776020.html). Connection is the client connection type 734001 names. The '
                 'message forms read here carry no session identifier, so the rows of one session are not linked. User'
                 ' and IP are the only shared fields, and two sessions of one user from one address share them too. '
                 "Run on null404_turkey_triage_asa_syslog, the ASA log of the Null404 'Turkey Triage' CTF: 7,413 "
                 'lines, every one with an ASA message ID and an RFC 3339 time (6,291 with a -04:00 offset, 1,122 with'
                 ' -05:00), spanning 47 days. Host held one value on every row of every artifact. The log has no line '
                 'for 28 days: 6,291 lines come before that gap and 1,122 after it, in the last 1.2 days of the span. '
                 'That log has 71 such rows from two users and two client IPs: 4 session starts (113039), 6 address '
                 'assignments (722051) with one IPv4 address and the unspecified IPv6 address on all six, 6 client '
                 'type messages (722055), 4 disconnects (113019), 4 WebVPN terminations (716002), 4 DAP selections '
                 '(734001), whose Connection held one value and whose Group is blank, and 43 other 722xxx SVC messages'
                 ' (722012, 722022, 722023, 722028, 722032, 722033, 722037).',
        "paths": ("*[Aa][Ss][Aa]*.log*",),
        "output_types": "standard",
        "artifact_icon": "lock",
        "sample_data": {
            "null404_turkey_triage_asa_syslog": "Cisco ASAv syslog (CTF) | 71 rows",
        },
    },
    "ciscoAsaAuthentication": {
        "name": "Cisco ASA - AAA Authentication",
        "description": 'Cisco ASA AAA authentication results (messages 113004, 113005, 113012, 113014 and 113015), one row '
                       'per message: success, rejection or server not accessible, the user, the AAA server or local '
                       "database, the reason and the user's IP address.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-08",
        "last_update_date": "2026-12-08",
        "requirements": "none",
        "category": "Multi-platform - Remote Access",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": 'Reads files whose path holds asa (any case) and, later in the path, .log (lowercase), such as '
                 'cisco-asa.log, asa.log.1 or asa.log.gz; this also matches any .log file under a folder whose name '
                 'holds asa. It keeps only a file in which one of the first 1,000 lines holds an ASA message ID '
                 '(%ASA-, then a level and a six-digit number), whatever the length of those lines; a file named .gz '
                 'is decompressed first. An ASA log whose path has no asa before .log is not found. Each line is read '
                 'as the text before %ASA- (the prefix), the level, the message ID and the message text, as Cisco '
                 'documents the format ([<PRI>]: [Timestamp] [Device-ID] : %ASA-Class-Level-Message_number: '
                 'Message_text; level 0 to 7, the lower the more severe; the class appears only in EMBLEM format) '
                 '(Cisco Secure Firewall ASA Series Syslog Messages, '
                 'https://www.cisco.com/c/en/us/td/docs/security/asa/syslog/asa-syslog/about.html). Time (UTC) is an '
                 'RFC 3339 time at the start of the prefix, after any <PRI>, converted with its offset; it is blank '
                 'when the prefix starts with another time format (such as a month and day with no zone), and the '
                 'Prefix column of Cisco ASA - Syslog Messages keeps that text, with surrounding whitespace removed. '
                 'Host is the text between an RFC 3339 time and %ASA-, without a trailing colon. Cisco documents that '
                 'the ASA writes RFC 5424 times in UTC (about.html); a time with another offset may have been written '
                 'by the syslog server that saved the file, and which of the two wrote it is not established. Reads '
                 "113004 (AAA user authentication, authorization or accounting successful, with the AAA server's IP "
                 'address), 113005 (AAA authentication or authorization rejected, with reason, server and user IP), '
                 '113012 (authentication successful against the local user database), 113015 (rejected by the local '
                 'user database, with reason and user IP) and 113014 (AAA authentication server not accessible). Cisco'
                 ' defines user IP in 113015 as the IP address of the user who initiated the request (113015) and '
                 'documents that the username is hidden when invalid or unknown unless no logging hide username is '
                 'configured (syslog-messages-101001-to-199021.html), so User can hold asterisks. Result is the word '
                 'the message uses (Successful, Rejected) or Server not accessible for 113014. AAA Type is '
                 'authentication, authorization or accounting. Server is the AAA server address, or local database. '
                 "Run on null404_turkey_triage_asa_syslog, the ASA log of the Null404 'Turkey Triage' CTF: 7,413 "
                 'lines, every one with an ASA message ID and an RFC 3339 time (6,291 with a -04:00 offset, 1,122 with'
                 ' -05:00), spanning 47 days. Host held one value on every row of every artifact. The log has no line '
                 'for 28 days: 6,291 lines come before that gap and 1,122 after it, in the last 1.2 days of the span. '
                 'That log has 16 such rows: 3 of 113004, 7 of 113005, 1 of 113012, 2 of 113015 and 3 of 113014; AAA '
                 "Type held one value, authentication, on all 16 rows. The log's 4 lines of 113008 (AAA transaction "
                 'status) are not reported.',
        "paths": ("*[Aa][Ss][Aa]*.log*",),
        "output_types": "standard",
        "artifact_icon": "key",
        "sample_data": {
            "null404_turkey_triage_asa_syslog": "Cisco ASAv syslog (CTF) | 16 rows",
        },
    },
    "ciscoAsaCommands": {
        "name": "Cisco ASA - Commands Executed",
        "description": 'Commands a Cisco ASA logged as executed by a user, one row per message: the user, the application '
                       'and management station IP when logged, and the command.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-08",
        "last_update_date": "2026-12-08",
        "requirements": "none",
        "category": "Multi-platform - Command Line",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": 'Reads files whose path holds asa (any case) and, later in the path, .log (lowercase), such as '
                 'cisco-asa.log, asa.log.1 or asa.log.gz; this also matches any .log file under a folder whose name '
                 'holds asa. It keeps only a file in which one of the first 1,000 lines holds an ASA message ID '
                 '(%ASA-, then a level and a six-digit number), whatever the length of those lines; a file named .gz '
                 'is decompressed first. An ASA log whose path has no asa before .log is not found. Each line is read '
                 'as the text before %ASA- (the prefix), the level, the message ID and the message text, as Cisco '
                 'documents the format ([<PRI>]: [Timestamp] [Device-ID] : %ASA-Class-Level-Message_number: '
                 'Message_text; level 0 to 7, the lower the more severe; the class appears only in EMBLEM format) '
                 '(Cisco Secure Firewall ASA Series Syslog Messages, '
                 'https://www.cisco.com/c/en/us/td/docs/security/asa/syslog/asa-syslog/about.html). Time (UTC) is an '
                 'RFC 3339 time at the start of the prefix, after any <PRI>, converted with its offset; it is blank '
                 'when the prefix starts with another time format (such as a month and day with no zone), and the '
                 'Prefix column of Cisco ASA - Syslog Messages keeps that text, with surrounding whitespace removed. '
                 'Host is the text between an RFC 3339 time and %ASA-, without a trailing colon. Cisco documents that '
                 'the ASA writes RFC 5424 times in UTC (about.html); a time with another offset may have been written '
                 'by the syslog server that saved the file, and which of the two wrote it is not established. Reads '
                 "111008 (any command except a show command, in Cisco's words), 111009 (a command that does not modify"
                 " the configuration, logged only for show commands) and 111010 (a configuration change, in Cisco's "
                 'words, with the application the user is running and the IP address of the management station) '
                 '(syslog-messages-101001-to-199021.html). That log has no 111009 line, so that form was not '
                 'exercised. One command can be logged by both 111008 and 111010, so the same command can appear on '
                 'two rows with different message IDs. Run on null404_turkey_triage_asa_syslog, the ASA log of the '
                 "Null404 'Turkey Triage' CTF: 7,413 lines, every one with an ASA message ID and an RFC 3339 time "
                 '(6,291 with a -04:00 offset, 1,122 with -05:00), spanning 47 days. Host held one value on every row '
                 'of every artifact. The log has no line for 28 days: 6,291 lines come before that gap and 1,122 after'
                 ' it, in the last 1.2 days of the span. That log has 306 such rows, 152 of 111008 and 154 of 111010. '
                 'Time (UTC) held one value on all 306 rows, the time of the first line after the 28-day gap, and User'
                 ' held one value on all 306 rows, whose meaning is not established; in the 111010 rows Application '
                 'and Management Station IP each held one value on every row. Whether these rows are a configuration '
                 'being applied at startup or commands a person typed is not established.',
        "paths": ("*[Aa][Ss][Aa]*.log*",),
        "output_types": "standard",
        "artifact_icon": "terminal",
        "sample_data": {
            "null404_turkey_triage_asa_syslog": "Cisco ASAv syslog (CTF) | 306 rows",
        },
    },
}

import os
import re
from collections import Counter

from scripts.ilapfuncs import artifact_processor, logfunc
from scripts.linux_syslog import RFC3339, read_file, utc_time

# [<PRI>][:] [prefix] %ASA-[class-]level-id: text
_MESSAGE = re.compile(r'%ASA-(?:[a-z-]+-)?([0-7])-(\d{6}): ?(.*)')
_PRI = re.compile(r'<\d{1,3}>:?\s*')
_SCAN_LINES = 1000

# Group <g> User <u> IP <ip> rest   (brackets optional, as Cisco's pages print both)
_GROUP_USER_IP = re.compile(r'Group <?(.*?)>? User <?(.*?)>? IP <?([^\s>]*)>? (.*)')
# Group = g, Username = u, IP = ip, rest
_GROUP_EQUALS = re.compile(r'Group = (.*?), Username = (.*?), IP = ([^,\s]*), (.*)')
_DAP = re.compile(r'DAP: User (.*?), Addr ([^,\s]*), Connection (.*?): (.*)')
_ASSIGNED = re.compile(r'IPv4 Address <?([^\s>]*)>? IPv6 address <?([^\s>]*)>? assigned to session')
_DISCONNECT = re.compile(r'Session disconnected\. Session Type: (.*?), Duration: (.*?), Bytes xmt: (\d{1,20}), '
                         r'Bytes rcv: (\d{1,20}), Reason: (.*)')
_CLIENT_TYPE = re.compile(r'Client Type: (.*)')
_TERMINATED = re.compile(r'WebVPN session terminated: (.*?)\.?$')
_SVC_CLOSING = re.compile(r'SVC closing connection: (.*?)\.?$')

_AAA_SUCCESS = re.compile(r'AAA user (authentication|authorization|accounting) Successful : server = +(\S*) : '
                          r'user = ?(.*)')
_AAA_REJECTED = re.compile(r'AAA user (authentication|authorization) Rejected : reason = (.*?) : server = +(\S*) : '
                           r'user = ?(.*?) : user IP = (\S*)')
_LOCAL_SUCCESS = re.compile(r'AAA user authentication Successful : local database : user = ?(.*)')
_LOCAL_REJECTED = re.compile(r'AAA user authentication Rejected : reason = (.*?) : local database : user = ?(.*?)'
                             r':? : user IP = (\S*)')
_NOT_ACCESSIBLE = re.compile(r'AAA authentication server not accessible : server = +(\S*) : user = ?(.*)')

_EXECUTED = re.compile(r"User '(.*?)' executed the '(.*)' command\.?$")
_EXECUTED_SHOW = re.compile(r"User '(.*?)' executed cmd: (.*)")
_CONFIG_CHANGE = re.compile(r"User '(.*?)', running '(.*?)' from IP (\S*), executed '(.*)'$")

NO_MESSAGE = 'lines with no ASA message ID, not reported'
NO_TIME = 'prefixes that do not start with an RFC 3339 time, Time (UTC) left blank'


def is_asa_log(data):
    """True when one of the first lines of the file holds an ASA message ID."""
    for line in data.split(b'\n', _SCAN_LINES)[:_SCAN_LINES]:
        line = line.decode('utf-8', 'replace')
        if _MESSAGE.search(line):
            return True
    return False


def split_prefix(prefix):
    """(UTC time or '', host) from the text before %ASA-: an RFC 3339 time after any <PRI>, then a host word."""
    rest = _PRI.sub('', prefix.strip(), count=1) if prefix.strip().startswith('<') else prefix.strip()
    parts = rest.split(None, 1)
    stamp, after = (parts + ['', ''])[:2] if parts else ('', '')
    if not RFC3339.fullmatch(stamp):
        return '', ''
    host = after.strip().rstrip(':').strip()
    return utc_time(stamp), host


def asa_messages(data, counts):
    """(line number, UTC time, prefix, host, level, message ID, text) for each line with an ASA message ID."""
    rows = []
    for number, raw in enumerate(data.decode('utf-8', 'replace').split('\n'), 1):
        line = raw.rstrip('\r')
        if not line.strip():
            continue
        match = _MESSAGE.search(line)
        if not match:
            counts[NO_MESSAGE] += 1
            continue
        prefix = line[:match.start()].strip()
        when, host = split_prefix(prefix)
        if when == '':
            counts[NO_TIME] += 1
        level, message_id, text = match.groups()
        rows.append((number, when, prefix, host, int(level), message_id, text.rstrip()))
    return rows


def vpn_fields(message_id, text):
    """(group, user, ip, event, assigned ipv4, assigned ipv6, client type, session type, duration, bytes xmt,
    bytes rcv, reason, connection) for a VPN session message, or None."""
    connection = ''
    match = _GROUP_EQUALS.fullmatch(text) or _GROUP_USER_IP.fullmatch(text)
    if match:
        group, user, address, event = match.groups()
    elif message_id == '734001' and _DAP.fullmatch(text):
        user, address, connection, event = _DAP.fullmatch(text).groups()
        group = ''
    else:
        return None
    ipv4 = ipv6 = client = session_type = duration = sent = received = reason = ''
    assigned = _ASSIGNED.fullmatch(event) if message_id == '722051' else None
    if assigned:
        ipv4, ipv6 = assigned.groups()
    client_match = _CLIENT_TYPE.fullmatch(event) if message_id == '722055' else None
    if client_match:
        client = client_match.group(1)
    disconnect = _DISCONNECT.fullmatch(event) if message_id == '113019' else None
    if disconnect:
        session_type, duration, sent, received, reason = disconnect.groups()
        sent, received = int(sent), int(received)
    pattern = {'716002': _TERMINATED, '722037': _SVC_CLOSING}.get(message_id)
    found = pattern.match(event) if pattern else None
    if found:
        reason = found.group(1)
    return (group, user, address, event, ipv4, ipv6, client, session_type, duration, sent, received, reason,
            connection)


def auth_fields(message_id, text):
    """(result, aaa type, server, user, user ip, reason) for an AAA result message, or None."""
    if message_id == '113004':
        match = _AAA_SUCCESS.fullmatch(text)
        if match:
            kind, server, user = match.groups()
            return 'Successful', kind, server, user.strip(), '', ''
    elif message_id == '113005':
        match = _AAA_REJECTED.fullmatch(text)
        if match:
            kind, reason, server, user, address = match.groups()
            return 'Rejected', kind, server, user.strip(), address, reason
    elif message_id == '113012':
        match = _LOCAL_SUCCESS.fullmatch(text)
        if match:
            return 'Successful', 'authentication', 'local database', match.group(1).strip(), '', ''
    elif message_id == '113015':
        match = _LOCAL_REJECTED.fullmatch(text)
        if match:
            reason, user, address = match.groups()
            return 'Rejected', 'authentication', 'local database', user.strip(), address, reason
    elif message_id == '113014':
        match = _NOT_ACCESSIBLE.fullmatch(text)
        if match:
            server, user = match.groups()
            return 'Server not accessible', 'authentication', server, user.strip(), '', ''
    return None


def command_fields(message_id, text):
    """(user, application, management station ip, command) for a command message, or None."""
    if message_id == '111008':
        match = _EXECUTED.fullmatch(text)
        if match:
            return match.group(1), '', '', match.group(2)
    elif message_id == '111009':
        match = _EXECUTED_SHOW.fullmatch(text)
        if match:
            return match.group(1), '', '', match.group(2)
    elif message_id == '111010':
        match = _CONFIG_CHANGE.fullmatch(text)
        if match:
            return match.groups()
    return None


def _logs(context, counts):
    """Yield (path, relative path, messages) for each found file that is an ASA log, in path order, one file at a time."""
    for path in sorted(str(p) for p in context.get_files_found() if not os.path.isdir(p)):
        try:
            data = read_file(path)
        except (OSError, EOFError):
            counts['files that could not be read'] += 1
            continue
        if not is_asa_log(data):
            counts['files with no ASA message ID, not read'] += 1
            continue
        yield path, context.get_relative_path(path), asa_messages(data, counts)


def _report(name, counts):
    if counts:
        logfunc(f'{name}: ' + ', '.join(f'{count} {kind}' for kind, count in sorted(counts.items())))


@artifact_processor
def ciscoAsaMessages(context):
    data_headers = (('Time (UTC)', 'datetime'), 'Host', ('Level', 'number'), 'Message ID', 'Message Text',
                    'Prefix', ('Line', 'number'), 'Source File')
    data_list, read, counts = [], [], Counter()
    for path, relative, messages in _logs(context, counts):
        read.append(path)
        for number, when, prefix, host, level, message_id, text in messages:
            data_list.append((when, host, level, message_id, text, prefix, number, relative))
    _report('Cisco ASA - Syslog Messages', counts)
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def ciscoAsaVpnEvents(context):
    data_headers = (('Time (UTC)', 'datetime'), 'Message ID', 'Group', 'User', 'IP', 'Event', 'Assigned IPv4',
                    'Assigned IPv6', 'Client Type', 'Session Type', 'Duration', ('Bytes Transmitted', 'number'),
                    ('Bytes Received', 'number'), 'Reason', 'Connection', 'Host', ('Line', 'number'),
                    'Source File')
    data_list, read, counts = [], [], Counter()
    for path, relative, messages in _logs(context, counts):
        read.append(path)
        for number, when, _prefix, host, _level, message_id, text in messages:
            fields = vpn_fields(message_id, text)
            if fields:
                data_list.append((when, message_id) + fields + (host, number, relative))
    _report('Cisco ASA - VPN Session Events', counts)
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def ciscoAsaAuthentication(context):
    data_headers = (('Time (UTC)', 'datetime'), 'Message ID', 'Result', 'AAA Type', 'User', 'User IP', 'Server',
                    'Reason', 'Host', ('Line', 'number'), 'Source File')
    data_list, read, counts = [], [], Counter()
    for path, relative, messages in _logs(context, counts):
        read.append(path)
        for number, when, _prefix, host, _level, message_id, text in messages:
            fields = auth_fields(message_id, text)
            if fields:
                result, kind, server, user, address, reason = fields
                data_list.append((when, message_id, result, kind, user, address, server, reason, host, number,
                                  relative))
            elif message_id in ('113004', '113005', '113012', '113014', '113015'):
                counts['AAA messages in an undocumented form, not reported'] += 1
    _report('Cisco ASA - AAA Authentication', counts)
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def ciscoAsaCommands(context):
    data_headers = (('Time (UTC)', 'datetime'), 'Message ID', 'User', 'Command', 'Application',
                    'Management Station IP', 'Host', ('Line', 'number'), 'Source File')
    data_list, read, counts = [], [], Counter()
    for path, relative, messages in _logs(context, counts):
        read.append(path)
        for number, when, _prefix, host, _level, message_id, text in messages:
            fields = command_fields(message_id, text)
            if fields:
                user, application, address, command = fields
                data_list.append((when, message_id, user, command, application, address, host, number, relative))
            elif message_id in ('111008', '111009', '111010'):
                counts['command messages in an undocumented form, not reported'] += 1
    _report('Cisco ASA - Commands Executed', counts)
    return data_headers, data_list, '\n'.join(read)
