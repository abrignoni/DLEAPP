"""Sessions, messages, tool calls and typed prompts of Goose, an AI agent, for DLEAPP.

Author: @AlexisBrignoni, Claude.
"""

__artifacts_v2__ = {
    "gooseMessages": {
        "name": "Goose Messages",
        "description": "Messages of Goose AI agent sessions: the user's prompts, the model's replies and the output "
                       "of tools.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads sessions.db, the SQLite database in Goose's sessions folder. Written By is worked out from"
                 " the content and the stored marks, because Goose stores tool output and some of its own text "
                 "under the user role. Tool: the output of a tool. Goose: an error, a notice, the text Goose adds "
                 "after a summary, or a message under the user role that is marked as not shown to the user, which"
                 " in the test was the request to summarize. Model (compaction summary): the summary the model "
                 "wrote when the conversation was compacted. Version 1.10.0 stores nothing that names the summary,"
                 " so it is told by the fixed text Goose writes in the next message "
                 "(https://github.com/aaif-goose/goose/blob/2e8cc70a541b3010c5eb596cf7ded32df0a575f0/crates/goose/src/agents/context.rs#L112-L116)"
                 ". User: any other message under the user role; in a scheduled or sub-agent session, which were "
                 "not tested, it may not be a person's prompt. Rows in which Goose adds the date and folder to a "
                 "prompt, and rows with no content, are left out; the log gives their number, 23 and 1 in the test"
                 " on 1.64.0 and none on 1.10.0. Shown To User and Sent To Model are the stored userVisible and "
                 "agentVisible marks; in the test a compaction turned Sent To Model to No for the messages before "
                 "it. Shown To User, Sent To Model, Error and Copied From Session had no value on any row of "
                 "1.10.0, which does not store them. In the test some prompts held several typed lines joined "
                 "together, the first typed while an earlier request was still open; the cause is not established."
                 " In the test 1.64.0 kept a prompt whose request failed, with the error in the next row, and "
                 "1.10.0 kept neither. Clearing a session with /clear removed its messages from the database. "
                 "Copied From Session is the earliest created session in the database that holds a message with "
                 "the same id. In the test a fork copied the messages with their ids and times and named no "
                 "parent. If the first session was deleted, an earlier copy or nothing is named. Media had no "
                 "value on any row; an image stored as its own part of a message is shown there, which only a unit"
                 " test covers, and an image inside the result of a tool is not shown. The model's thinking is not"
                 " shown. Earlier versions kept one .jsonl file per session, which 1.10.0 imports; those files are"
                 " not read. The usage_ledger table and the threads tables are not read either. Session ID is "
                 "followed by the path of its database. Tested on hermes_goose_old_linux_known_20261222 (Goose "
                 "1.10.0) and hermes_goose_linux_known_20261222 (the same home folder after moving to 1.64.0), "
                 "used in a terminal on Linux. Windows, macOS and the desktop app were not tested.",
        "paths": ("*/sessions/sessions.db*",),
        "output_types": "standard",
        "artifact_icon": "message-square",
        "sample_data": {
            "hermes_goose_old_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Goose 1.10.0 | 12 rows",
            "hermes_goose_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Goose 1.64.0 | 64 rows",
        },
        "data_views": {"conversation": {
            "conversationDiscriminatorColumn": "Session ID", "conversationLabelColumn": "Session Name",
            "directionColumn": "Written By", "directionSentValue": "User", "textColumn": "Message",
            "timeColumn": "Time (UTC)", "mediaColumn": "Media"}},
    },
    "gooseSessions": {
        "name": "Goose Sessions",
        "description": "Sessions of the Goose AI agent, with their created and updated times, working folder, model "
                       "and number of messages.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the sessions table of sessions.db, one row per session. Session Name is the name, or the "
                 "description when there is no name. Messages counts the session's rows in Goose Messages. Updated"
                 " (UTC) is not always the time of a message: in the test it moved when opening an old session "
                 "failed. Session Type had no value on any row of 1.10.0, Provider had no value on any row of it "
                 "and Model had no value on any row of it, since it stores none of the three. On 1.64.0 Session "
                 "Type held one value on all rows, Provider held one value on all rows and Model held one value on"
                 " all rows. Working Folder held one value on all rows. Archived (UTC), Schedule ID and Parent "
                 "Session had no value on any row. A session made with --fork had no Parent Session; Copied From "
                 "Session in Goose Messages shows where its messages came from. A deleted session leaves no row; "
                 "Goose Prompt History can still hold its prompts. Session ID is followed by the path of its "
                 "database. Tested on hermes_goose_old_linux_known_20261222 (Goose 1.10.0) and "
                 "hermes_goose_linux_known_20261222 (the same home folder after moving to 1.64.0), used in a "
                 "terminal on Linux. Windows, macOS and the desktop app were not tested.",
        "paths": ("*/sessions/sessions.db*",),
        "output_types": "standard",
        "artifact_icon": "list",
        "sample_data": {
            "hermes_goose_old_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Goose 1.10.0 | 2 rows",
            "hermes_goose_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Goose 1.64.0 | 5 rows",
        },
    },
    "gooseToolCalls": {
        "name": "Goose Tool Calls",
        "description": "Tools the AI model called through Goose, such as shell commands, with their input and the "
                       "result returned.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "One row per tool call the model made, from the messages table of sessions.db, joined to the next"
                 " result with its call id. Calls copied into a fork are left out, which only a unit test covers. "
                 "Input is what the model asked for, written as JSON, or the stored error when Goose could not "
                 "read the call. Result Status is as stored. When Result and Result Status are both blank no "
                 "result was found for the call; that does not show that the tool did not run. Time (UTC) is the "
                 "stored time of the message with the call and Result Time (UTC) that of the message with the "
                 "result. Session ID is followed by the path of its database. Tested on "
                 "hermes_goose_old_linux_known_20261222 (Goose 1.10.0) and hermes_goose_linux_known_20261222 (the "
                 "same home folder after moving to 1.64.0), used in a terminal on Linux. Windows, macOS and the "
                 "desktop app were not tested.",
        "paths": ("*/sessions/sessions.db*",),
        "output_types": "standard",
        "artifact_icon": "terminal",
        "sample_data": {
            "hermes_goose_old_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Goose 1.10.0 | 1 rows",
            "hermes_goose_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Goose 1.64.0 | 2 rows",
        },
    },
    "goosePromptHistory": {
        "name": "Goose Prompt History",
        "description": "Prompts and slash commands entered into Goose, as kept in its history file, project list and "
                       "logs, which can still hold those of removed sessions.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads three kinds of file. history.txt holds what was entered at the Goose prompt, with no "
                 "times; Line In History File is the line of the file. In the test it kept /summarize, /compact "
                 "and /clear and did not keep /exit entered alone. It is in the state folder in 1.64.0 and in the "
                 "config folder in 1.10.0 "
                 "(https://github.com/aaif-goose/goose/blob/360f14ee4502bc815f57a632632dd516c983e816/crates/goose-cli/src/session/mod.rs#L213-L220)"
                 ". projects.json holds, for a folder 1.10.0 was used in, the last prompt and session id it "
                 "recorded there and the time it last updated the entry, which is not the time of the prompt "
                 "(https://github.com/aaif-goose/goose/blob/2e8cc70a541b3010c5eb596cf7ded32df0a575f0/crates/goose-cli/src/project_tracker.rs#L96-L102)"
                 "; only its rows fill Project Folder and Last Session ID. In the test a later prompt given with "
                 "goose run -t was not recorded there, and 1.64.0 left the file unchanged. The log files of 1.10.0"
                 " hold some prompts with the time they were logged (https://github.com/aaif-"
                 "goose/goose/blob/2e8cc70a541b3010c5eb596cf7ded32df0a575f0/crates/goose/src/agents/agent.rs#L1046):"
                 " 5 of the 6 sent in the test, all in logs/cli, without the one sent after /summarize. Those of "
                 "1.64.0 held none. Logs in the other folders under logs are read the same way, which was not "
                 "tested. Time (UTC) is blank on the history.txt rows, so Time (UTC) is mostly blank, filled on 6 "
                 "of 12 rows and 6 of 37. A prompt can be in more than one file. In the test these files still "
                 "held the prompt of a deleted session and the prompts removed with /clear. Only folders named "
                 "goose are searched, so files under a folder chosen with the GOOSE_PATH_ROOT setting may not be "
                 "found. The llm_request files in the logs folder, which hold the last requests sent to the model,"
                 " are not read. Tested on hermes_goose_old_linux_known_20261222 (Goose 1.10.0) and "
                 "hermes_goose_linux_known_20261222 (the same home folder after moving to 1.64.0), used in a "
                 "terminal on Linux. Windows, macOS and the desktop app were not tested.",
        "paths": ("*/goose/history.txt", "*/Block/goose/*/history.txt", "*/goose/projects.json",
                  "*/Block/goose/*/projects.json", "*/goose/logs/*/*.log", "*/Block/goose/*/logs/*/*.log"),
        "output_types": "standard",
        "artifact_icon": "clock",
        "sample_data": {
            "hermes_goose_old_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Goose 1.10.0 | 12 rows",
            "hermes_goose_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Goose 1.64.0 | 37 rows",
        },
    },
}

import base64
import binascii
import json
import os
import re
from datetime import datetime, timezone

from scripts.ilapfuncs import (artifact_processor, check_in_embedded_media, convert_unix_ts_to_utc,
                               does_column_exist_in_db, get_sqlite_db_records, logfunc, null_absent_columns,
                               sqlite_databases)

_ISO = re.compile(r'(\d{4}-\d\d-\d\d)[T ](\d\d:\d\d:\d\d)(?:\.(\d+))?(?:Z|\+00:00)?')
_ESCAPED = re.compile(r'\\(.)')

# Text Goose itself writes as an assistant message around a compaction.
_GOOSE_WRITES = ('The previous message contains a summary', 'Your context was compacted', 'Compaction complete')

# Content that is a notice from Goose.
_NOTICES = ('summarizationRequested', 'systemNotification')


def _utc(value):
    """A stored UTC time in text as a datetime, or the text itself when it has another shape."""
    found = _ISO.fullmatch(str(value or ''))
    if not found:
        return value or ''
    day, clock, fraction = found.groups()
    try:
        return datetime.strptime(f"{day} {clock}.{(fraction or '0')[:6]}", '%Y-%m-%d %H:%M:%S.%f').replace(
            tzinfo=timezone.utc)
    except ValueError as exc:
        logfunc(f'Goose: a stored time could not be read: {exc}')
        return value


def _json(value):
    if not value:
        return None
    try:
        return json.loads(value)
    except (TypeError, ValueError) as exc:
        logfunc(f'Goose: a stored JSON value could not be read: {exc}')
        return None


def _dict(value):
    return value if isinstance(value, dict) else {}


def _records(path, table, columns, order):
    return get_sqlite_db_records(path, null_absent_columns(path, f'SELECT {columns} FROM {table} ORDER BY {order}'))


def _databases(context):
    """Goose databases among the files found, told by their columns."""
    return [path for path in sorted(sqlite_databases(context.get_files_found()))
            if os.path.basename(path) == 'sessions.db' and does_column_exist_in_db(path, 'messages', 'content_json')
            and does_column_exist_in_db(path, 'sessions', 'working_dir')]


def _result_text(result):
    """The text a tool returned. Goose can hold it twice, marked for the user and for the model."""
    result = _dict(result)
    value = result.get('value')
    parts = value.get('content') if isinstance(value, dict) else value
    if not isinstance(parts, list):
        shown = result.get('error') or value
        return shown if isinstance(shown, str) else json.dumps(shown, ensure_ascii=False) if shown else ''
    texts, held = [], {}
    for part in parts:
        text = _dict(part).get('text')
        text = text if isinstance(text, str) else _described(part)
        audience = str(_dict(_dict(part).get('annotations')).get('audience') or '')
        if audience:
            # Only a repeat marked for someone else is the second copy. A tool can return the same text again.
            held.setdefault(text, {}).setdefault(audience, 0)
            held[text][audience] += 1
            if any(held[text][audience] <= count for other, count in held[text].items() if other != audience):
                continue
        texts.append(text)
    return '\n'.join(texts)


def _described(part):
    """A content part with no text, without the bytes of an image or a document."""
    if not isinstance(part, dict):
        return json.dumps(part, ensure_ascii=False)
    shown = {key: f'[{len(value)} characters]' if key == 'data' and isinstance(value, str) else value
             for key, value in part.items()}
    return json.dumps(shown, ensure_ascii=False)


def _parts(content):
    """A message's text, its errors, its images as (bytes, name), the tools it calls and whether it is tool output."""
    texts, errors, images, tools, is_output = [], [], [], [], False
    for part in content:
        kind = _dict(part).get('type')
        if kind == 'text':
            texts.append(str(part.get('text') or ''))
        elif kind == 'toolRequest':
            tools.append(str(_dict(_dict(part.get('toolCall')).get('value')).get('name') or 'not named'))
        elif kind == 'toolResponse':
            is_output = True
            texts.append(_result_text(part.get('toolResult')))
        elif kind == 'error':
            errors.append(str(part.get('message') or ''))
        elif kind == 'image' and isinstance(part.get('data'), str):
            try:
                images.append((base64.b64decode(part['data']), 'image in the message'))
            except (binascii.Error, ValueError) as exc:
                logfunc(f'Goose: an image in a message could not be decoded: {exc}')
                texts.append(_described(part))
        elif kind in _NOTICES and isinstance(part.get('msg'), str):
            texts.append(f"[Goose: {part['msg']}]")
        elif kind in ('thinking', 'redactedThinking'):
            texts.append('[thinking not shown]')
        else:
            texts.append(_described(part))
    return texts, errors, images, tools, is_output


def _writer(message, following):
    """Who wrote a message. Goose stores tool output and its own text under the user and assistant roles."""
    role, note, text = message['role'], message['metadata'], message['text'].lstrip()
    if message['is_output']:
        return 'Tool'
    if role == 'user':
        # 1.10.0 stores no marks at all, but Goose always writes the same text after a summary.
        if note.get('compactionSummary') or (not note and following and not following['metadata']
                                             and following['role'] == 'assistant'
                                             and following['text'].lstrip().startswith(_GOOSE_WRITES[0])):
            return 'Model (compaction summary)'
        return 'Goose' if note.get('userVisible') is False else 'User'
    if role == 'assistant':
        if message['is_notice'] or (note.get('inference') is None and (text.startswith(_GOOSE_WRITES) or message['errors'])):
            return 'Goose'
        return 'Model'
    return role or ''


def _sessions(path):
    """Each session's record and its messages in the order stored, without the rows that hold no message."""
    sessions = {row['id']: {'row': row, 'messages': []} for row in _records(
        path, 'sessions', 'id, name, description, session_type, working_dir, created_at, updated_at, archived_at, '
                          'provider_name, model_config_json, schedule_id, parent_session_id', 'created_at, rowid')}
    context_rows, empty_rows = 0, 0
    ages, owners = {session_id: age for age, session_id in enumerate(sessions)}, {}
    for row in _records(path, 'messages', 'id, session_id, message_id, role, content_json, created_timestamp, '
                                          'metadata_json', 'id'):
        metadata, content = _dict(_json(row['metadata_json'])), _json(row['content_json'])
        if metadata.get('turnContext'):
            context_rows += 1
            continue
        if content == []:
            empty_rows += 1
            continue
        content = content if isinstance(content, list) else [{'type': 'text', 'text': row['content_json']}]
        texts, errors, images, tools, is_output = _parts(content)
        if row['message_id']:
            # A compaction can store the source's messages again after a fork, so the older session is the source.
            owners[row['message_id']] = min(owners.get(row['message_id'], row['session_id']), row['session_id'],
                                            key=lambda session_id: ages.get(session_id, len(ages)))
        sessions.setdefault(row['session_id'], {'row': None, 'messages': []})['messages'].append({
            'time': row['created_timestamp'], 'role': row['role'], 'metadata': metadata, 'content': content,
            'text': '\n'.join(texts), 'errors': errors, 'images': images, 'tools': tools, 'is_output': is_output,
            'is_notice': all(_dict(part).get('type') in _NOTICES for part in content),
            'message_id': row['message_id'], 'copied_from': ''})
    for session_id, session in sessions.items():
        for message in session['messages']:
            if owners.get(message['message_id'], session_id) != session_id:
                message['copied_from'] = owners[message['message_id']]
    if context_rows or empty_rows:
        logfunc(f'Goose: left out {context_rows} rows with the date and folder Goose adds to a prompt and '
                f'{empty_rows} rows with no content')
    return sessions


def _name(session):
    return (session['row']['name'] or session['row']['description'] or '') if session['row'] else ''


@artifact_processor
def gooseMessages(context):
    data_headers = (('Time (UTC)', 'datetime'), 'Written By', 'Session Name', 'Message', ('Media', 'media'),
                    'Tools Called', 'Error', 'Shown To User', 'Sent To Model', 'Copied From Session', 'Session ID')
    data_list, read = [], []
    for path in _databases(context):
        read.append(path)
        relative = context.get_relative_path(path)
        for session_id, session in _sessions(path).items():
            messages = session['messages']
            for message, following in zip(messages, messages[1:] + [None]):
                media = [check_in_embedded_media(path, data, name) for data, name in message['images']]
                shown = [{True: 'Yes', False: 'No'}.get(message['metadata'].get(key), '')
                         for key in ('userVisible', 'agentVisible')]
                data_list.append((convert_unix_ts_to_utc(message['time']) or '', _writer(message, following),
                                  _name(session), message['text'], [item for item in media if item],
                                  ', '.join(message['tools']), '\n'.join(message['errors']), *shown,
                                  message['copied_from'], f'{session_id} in {relative}'))
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def gooseSessions(context):
    data_headers = (('Created (UTC)', 'datetime'), ('Updated (UTC)', 'datetime'), ('Archived (UTC)', 'datetime'),
                    'Session Name', 'Session Type', 'Working Folder', 'Provider', 'Model', 'Messages', 'Schedule ID',
                    'Parent Session', 'Session ID')
    data_list, read = [], []
    for path in _databases(context):
        read.append(path)
        relative = context.get_relative_path(path)
        for session_id, session in _sessions(path).items():
            row = session['row']
            if row is None:
                continue
            data_list.append((_utc(row['created_at']), _utc(row['updated_at']), _utc(row['archived_at']),
                              _name(session), row['session_type'] or '', row['working_dir'] or '',
                              row['provider_name'] or '',
                              _dict(_json(row['model_config_json'])).get('model_name') or '',
                              len(session['messages']), row['schedule_id'] or '', row['parent_session_id'] or '',
                              f'{session_id} in {relative}'))
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def gooseToolCalls(context):
    data_headers = (('Time (UTC)', 'datetime'), ('Result Time (UTC)', 'datetime'), 'Tool', 'Input', 'Result',
                    'Result Status', 'Session Name', 'Session ID')
    data_list, read = [], []
    for path in _databases(context):
        read.append(path)
        relative = context.get_relative_path(path)
        for session_id, session in _sessions(path).items():
            calls, waiting = [], {}
            for message in session['messages']:
                for part in message['content'] if not message['copied_from'] else []:
                    part = _dict(part)
                    if part.get('type') == 'toolRequest':
                        calls.append({'time': message['time'], 'call': _dict(part.get('toolCall')), 'result': {},
                                      'result_time': None})
                        if part.get('id'):
                            waiting[part['id']] = calls[-1]
                    elif part.get('type') == 'toolResponse' and part.get('id') in waiting:
                        # A result belongs to the last call made with its id, since a model can use an id again.
                        waiting.pop(part.get('id')).update(result=_dict(part.get('toolResult')),
                                                           result_time=message['time'])
            for entry in calls:
                asked = _dict(entry['call'].get('value'))
                given = asked.get('arguments') if asked else entry['call'].get('error')
                data_list.append((convert_unix_ts_to_utc(entry['time']) or '',
                                  convert_unix_ts_to_utc(entry['result_time']) or '', asked.get('name') or '',
                                  given if isinstance(given, str) else json.dumps(given, ensure_ascii=False),
                                  _result_text(entry['result']), entry['result'].get('status') or '', _name(session),
                                  f'{session_id} in {relative}'))
    return data_headers, data_list, '\n'.join(read)


def _history_rows(path):
    """The lines of a history file. In this format a line break inside a prompt is written as \\n."""
    with open(path, encoding='utf-8', errors='replace') as history:
        lines = history.read().split('\n')
    if lines[0].strip() != '#V2':
        logfunc('Goose: a history.txt that does not start with #V2 was not read')
        return []
    return [('', _ESCAPED.sub(lambda found: '\n' if found[1] == 'n' else found[1], line.removesuffix('\r')),
             number, '', '') for number, line in enumerate(lines[1:], 2) if line.strip()]


def _project_rows(path):
    with open(path, encoding='utf-8', errors='replace') as projects:
        stored = _dict(_dict(_json(projects.read())).get('projects'))
    return [(_utc(project.get('last_accessed')), project['last_instruction'], '',
             project.get('path') or '', project.get('last_session_id') or '')
            for project in map(_dict, stored.values()) if project.get('last_instruction')]


def _log_rows(path):
    rows = []
    with open(path, encoding='utf-8', errors='replace') as log:
        for line in log:
            if '"user_message"' not in line:
                continue
            record = _dict(_json(line))
            text = _dict(record.get('fields')).get('user_message')
            if isinstance(text, str):
                rows.append((_utc(record.get('timestamp')), text, '', '', ''))
    return rows


@artifact_processor
def goosePromptHistory(context):
    data_headers = (('Time (UTC)', 'datetime'), 'Prompt', 'Line In History File', 'Project Folder',
                    'Last Session ID', 'Source File')
    data_list, read = [], []
    for path in sorted(map(str, context.get_files_found())):
        if not os.path.isfile(path):
            continue
        name = os.path.basename(path)
        reader = {'history.txt': _history_rows, 'projects.json': _project_rows}.get(name, _log_rows)
        rows = reader(path)
        read.append(path)
        relative = context.get_relative_path(path)
        data_list.extend((*row, relative) for row in rows)
    return data_headers, data_list, '\n'.join(read)
