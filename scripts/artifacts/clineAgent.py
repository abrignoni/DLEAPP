"""Messages, sessions, tool calls and typed prompts of Cline, an AI coding agent, for DLEAPP.

Author: @AlexisBrignoni, Claude.
"""

__artifacts_v2__ = {
    "clineMessages": {
        "name": "Cline Messages",
        "description": "Messages of Cline AI coding agent sessions: the user's prompts, the model's replies and the "
                       "output of tools.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads two layouts. Cline 4.1.30 and its command line tool 3.0.77 keep a .messages.json file per "
                 "session in .cline/data/sessions; 3.89.2 kept a ui_messages.json file per task in the extension's "
                 "storage folder. In the test the older tasks stayed there after the update. Written By is worked out "
                 "from the content, because Cline stores tool output and some of its own text under the user role. "
                 "User: a prompt, or a message stored under the user role that has none of the marks read here; in the "
                 "test every User row of the newer layout had the mark Cline puts on a prompt, so Mode is filled on "
                 "them. Model: the model's reply or tool call. Tool: the output of a tool. Cline: an error, a notice "
                 "or text Cline adds itself, such as the [SYSTEM] reminder to call a tool that ends the run "
                 "(https://github.com/cline/cline/blob/9989d14323e87ca176c90916100e9437751b9129/sdk/packages/agents/src/agent-runtime.ts#L768-L775), "
                 "which in the test appeared in the run started with --auto-approve true. Model (parent agent): a "
                 "message stored under the user role in a sub-agent's file; in the test it was the task the model gave "
                 "to the sub-agent. In the test, sending a prompt in an older task reopened in 4.1.30 made a new "
                 "session with a copy of the task's messages, built without their times "
                 "(https://github.com/cline/cline/blob/9989d14323e87ca176c90916100e9437751b9129/apps/vscode/src/sdk/legacy-task-handling.ts#L123-L170). "
                 "In the test they all carried the time of the first prompt sent after reopening, so for those rows "
                 "Time (UTC) is blank and Copied From Older Task is Yes. The warning Cline adds after them also has a "
                 "blank time and is not marked Yes. Written By is User or Cline on copied messages stored under the "
                 "user role, which can hold a prompt, the result of a tool and text Cline adds. The older task's own "
                 "rows have the times. Mode is the mode stored with a prompt; in the test it was yolo for a run "
                 "started with --auto-approve true. Record Kind is the stored kind of an older task's record, or the "
                 "stored mark on a newer message. An older task's api_req_started row is the result of a tool as Cline "
                 "sent it to the model, such as that the user denied a command; the text Cline adds after the result "
                 "is left out. A record of an older task whose kind is not known here is shown as written by Cline. "
                 "Media is an image attached to a prompt. Media had no value on any row of 3.89.2 and Mode had no "
                 "value on any row of it. The model's thinking is replaced by a placeholder; no tested session held "
                 "any. In the test a session deleted in the app or with the history delete command left no rows here; "
                 "two of the four deleted had rows in Cline Hub Log Messages or Cline Prompt History. A data folder "
                 "moved with Cline's environment settings is found only if its path still ends in .cline/data; this "
                 "was not tested. When Cline compacts a long session it drops messages and can put its mark on the "
                 "first prompt it keeps "
                 "(https://github.com/cline/cline/blob/9989d14323e87ca176c90916100e9437751b9129/sdk/packages/core/src/extensions/context/basic-compaction.ts#L661-L672), "
                 "so that row is User with a Record Kind of system; no tested session was compacted. Not read: "
                 "secrets.json and the settings files, which can hold API keys, the state files, the search index, the "
                 "checkpoints, Cline's own logs, the schedule, task, team, connector and hub run databases, and the "
                 "api_conversation_history.json and task_metadata.json of older tasks. Session ID is followed by the "
                 "folder of its store. Tested on cline_old_linux_known_20261222 (Cline 3.89.2 in VS Code) and "
                 "cline_continue_linux_known_20261222 (the same home folder after moving to 4.1.30, with the command "
                 "line tool 3.0.77 added), on Linux. Windows and macOS were not tested.",
        "paths": ("*/.cline/data/sessions/*.json", "*/.cline/data/db/sessions.db*",
                  "*/.cline/data/tasks/*/ui_messages.json", "*/.cline/data/state/taskHistory.json",
                  "*/globalStorage/saoudrizwan.claude-dev/tasks/*/ui_messages.json",
                  "*/globalStorage/saoudrizwan.claude-dev/state/taskHistory.json"),
        "output_types": "standard",
        "artifact_icon": "message-square",
        "sample_data": {
            "cline_old_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Cline 3.89.2 | 21 rows",
            "cline_continue_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Cline 4.1.30, Cline CLI 3.0.77 | 84 rows",
        },
        "data_views": {"conversation": {
            "conversationDiscriminatorColumn": "Session ID", "conversationLabelColumn": "Session Name",
            "directionColumn": "Written By", "directionSentValue": "User", "textColumn": "Message",
            "timeColumn": "Time (UTC)", "mediaColumn": "Media"}},
    },
    "clineSessions": {
        "name": "Cline Sessions",
        "description": "Sessions of the Cline AI coding agent, with their times, working folder, model, status and "
                       "number of messages.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "One row per session, from sessions.db and the .json files in .cline/data/sessions, and one per task "
                 "of the older layout, from taskHistory.json and the task folders. Stored As says which. In the test "
                 "an older task reopened in 4.1.30 had two rows with the same id, and Started (UTC) of the row with "
                 "Session made from an older task was within a second before the first prompt sent after reopening. "
                 "Started (UTC) of an older task is read from its id as milliseconds since 1970; in the test it was "
                 "within 10 milliseconds of the first message. Record Updated (UTC) is the stored update time of the "
                 "session, or the time stored in the task's history entry. It is not always the last message: a "
                 "session marked failed after VS Code was closed had one minutes later. Used From, Status and Provider "
                 "are as stored, and those three, Cline Version, Ended (UTC) and Parent Session have no value for "
                 "older tasks. Ended (UTC) had no value for sessions left idle. In the test a session of VS Code was "
                 "marked failed after VS Code was closed, although its request had been answered, so failed does not "
                 "show that a request failed. Parent Session is the stored parent id; in the test it was filled on the "
                 "one sub-agent session. Messages counts the session's rows in Cline Messages. Working Folder held one "
                 "value on all rows. Session Name is the stored title, or else the stored prompt, which in the test "
                 "was the first. Session ID is followed by the folder of its store. Tested on "
                 "cline_old_linux_known_20261222 (Cline 3.89.2 in VS Code) and cline_continue_linux_known_20261222 "
                 "(the same home folder after moving to 4.1.30, with the command line tool 3.0.77 added), on Linux. "
                 "Windows and macOS were not tested.",
        "paths": ("*/.cline/data/sessions/*.json", "*/.cline/data/db/sessions.db*",
                  "*/.cline/data/tasks/*/ui_messages.json", "*/.cline/data/state/taskHistory.json",
                  "*/globalStorage/saoudrizwan.claude-dev/tasks/*/ui_messages.json",
                  "*/globalStorage/saoudrizwan.claude-dev/state/taskHistory.json"),
        "output_types": "standard",
        "artifact_icon": "list",
        "sample_data": {
            "cline_old_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Cline 3.89.2 | 2 rows",
            "cline_continue_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Cline 4.1.30, Cline CLI 3.0.77 | 15 rows",
        },
    },
    "clineToolCalls": {
        "name": "Cline Tool Calls",
        "description": "Tools the AI model called through Cline, such as shell commands and file edits, with their "
                       "input and the result returned.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "One row per tool call, joined to its result. In the newer layout the join is on the call id, and "
                 "Marked As Error is Yes when Cline stored the result as an error; in the test that was the case for a "
                 "file edit the user rejected and a command the user rejected, and the text of the result said so. In "
                 "the older layout calls have no id, so the result is the one in the next request that starts with the "
                 "result of a tool, Tool is the stored kind of the record, and Marked As Error has no value. Input is "
                 "the stored input of the call, or in the older layout the text of the record. When Result and Result "
                 "Time (UTC) are both blank no result was found; that does not show that the tool did not run. In the "
                 "test the messages copied from an older task held their calls as text, so those calls are listed only "
                 "under the older task. Session ID is followed by the folder of its store. Tested on "
                 "cline_old_linux_known_20261222 (Cline 3.89.2 in VS Code) and cline_continue_linux_known_20261222 "
                 "(the same home folder after moving to 4.1.30, with the command line tool 3.0.77 added), on Linux. "
                 "Windows and macOS were not tested.",
        "paths": ("*/.cline/data/sessions/*.json", "*/.cline/data/db/sessions.db*",
                  "*/.cline/data/tasks/*/ui_messages.json", "*/.cline/data/state/taskHistory.json",
                  "*/globalStorage/saoudrizwan.claude-dev/tasks/*/ui_messages.json",
                  "*/globalStorage/saoudrizwan.claude-dev/state/taskHistory.json"),
        "output_types": "standard",
        "artifact_icon": "terminal",
        "sample_data": {
            "cline_old_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Cline 3.89.2 | 2 rows",
            "cline_continue_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Cline 4.1.30, Cline CLI 3.0.77 | 9 rows",
        },
    },
    "clineHubLogMessages": {
        "name": "Cline Hub Log Messages",
        "description": "Messages in the event log of Cline's background service that the session files do not hold, "
                       "such as those of a deleted session.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the hub-events database, an event log of the background service that the command line tool "
                 "used in the test. Messages that the session files also hold are left out; the log of the run gives "
                 "their number. In the test the rows were the prompt and the reply of a session removed with the "
                 "history delete command, with their times. Messages copied from an older task have a blank time here "
                 "too; no row was one in the test. Session Still Stored is No when neither sessions.db nor the session "
                 "files name the session. No does not by itself show that a person deleted it. When the service cleans "
                 "the log it removes, by default, events older than 7 days, and the oldest when there are more than "
                 "200,000 or 64 MiB "
                 "(https://github.com/cline/cline/blob/9989d14323e87ca176c90916100e9437751b9129/sdk/packages/core/src/hub/server/hub-event-log.ts#L21-L23). "
                 "Sessions of the VS Code extension and prompts given on the command line were not in this log in the "
                 "test. Media is an image in the message. Tool Calls has the name and the input of each tool the model "
                 "asked for in the message. Media and Tool Calls had no value on any row. Written By is explained in "
                 "Cline Messages. Session ID is followed by the folder of its store. Tested on "
                 "cline_old_linux_known_20261222 (Cline 3.89.2 in VS Code) and cline_continue_linux_known_20261222 "
                 "(the same home folder after moving to 4.1.30, with the command line tool 3.0.77 added), on Linux. "
                 "Windows and macOS were not tested.",
        "paths": ("*/.cline/data/db/hub-events*.db*", "*/.cline/data/sessions/*.json",
                  "*/.cline/data/db/sessions.db*"),
        "output_types": "standard",
        "artifact_icon": "trash-2",
        "sample_data": {
            "cline_old_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Cline 3.89.2 | 0 rows",
            "cline_continue_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Cline 4.1.30, Cline CLI 3.0.77 | 2 rows",
        },
    },
    "clinePromptHistory": {
        "name": "Cline Prompt History",
        "description": "Prompts sent to Cline, as kept in its command line history file and its VS Code log, which can "
                       "still hold those of removed sessions.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads two kinds of file. user_input_history.jsonl holds up to 20 different prompts typed in the "
                 "command line tool, oldest first. It stores a time on each line, but Cline writes all of them again "
                 "with the current time whenever a prompt is added "
                 "(https://github.com/cline/cline/blob/9989d14323e87ca176c90916100e9437751b9129/apps/cli/src/utils/input-history.ts#L64-L68), "
                 "so Time (UTC) is blank on those rows. The VS Code log of the extension holds the time, the session "
                 "id and up to the first 50 characters of each prompt sent "
                 "(https://github.com/cline/cline/blob/9989d14323e87ca176c90916100e9437751b9129/apps/vscode/src/sdk/vscode-session-host.ts#L210); "
                 "only the first line of a prompt is read. In the test the log of 3.89.2 did not hold prompts this "
                 "way, and no prompt was longer than 50 characters. In the test the history file still held the prompt "
                 "of a session removed with the history delete command, and the log that of a session deleted in the "
                 "extension. Line In File is the line of the file. Tested on cline_old_linux_known_20261222 (Cline "
                 "3.89.2 in VS Code) and cline_continue_linux_known_20261222 (the same home folder after moving to "
                 "4.1.30, with the command line tool 3.0.77 added), on Linux. Windows and macOS were not tested.",
        "paths": ("*/.cline/data/cache/user_input_history.jsonl", "*/logs/*/output_logging_*/*-Cline.log"),
        "output_types": "standard",
        "artifact_icon": "clock",
        "sample_data": {
            "cline_old_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Cline 3.89.2 | 0 rows",
            "cline_continue_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Cline 4.1.30, Cline CLI 3.0.77 | 16 rows",
        },
    },
}

import base64
import binascii
import json
import os
import re
from datetime import datetime, timedelta, timezone

from scripts.ilapfuncs import (artifact_processor, check_in_embedded_media, does_table_exist_in_db,
                               get_sqlite_db_records, logfunc, null_absent_columns, sqlite_databases)

_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
_STORE = re.compile(r'(?:.*?/)??(?:\.cline/data|globalStorage/saoudrizwan\.claude-dev)(?=/)')
_PROMPT = re.compile(r'<user_input\b[^>]*\bmode="(\w+)"[^>]*>(.*?)</user_input>', re.DOTALL)
_TOOL_RESULT = re.compile(r"\[(?!attempt_completion)(\w+)[^\n]*\] Result:\n")
_LOGGED = re.compile(r'(\S+Z) LOG \[VscodeSessionHost\] send\(\) called: sessionId=([^,]*), prompt=(.*)')

# The message Cline adds after the messages it copies from an older task.
_COPIED = 'Warning: this is a legacy conversation, which means tool names may have changed.'

# Who writes each kind of record in ui_messages.json. Every other kind is Cline's own.
_KINDS = {
    **dict.fromkeys(('task', 'user_feedback', 'user_feedback_diff'), 'User'),
    **dict.fromkeys(('command_output', 'browser_action_result', 'mcp_server_response'), 'Tool'),
    **dict.fromkeys(('text', 'reasoning', 'completion_result', 'plan_completion_result', 'followup',
                     'plan_mode_respond', 'act_mode_respond', 'new_task', 'condense', 'summarize_task', 'report_bug'),
                    'Model'),
}
_TOOL_KINDS = ('command', 'tool', 'browser_action_launch', 'browser_action', 'use_mcp_server', 'use_subagents')
_NOT_MESSAGES = ('api_req_finished', 'api_req_retried', 'checkpoint_created', 'deleted_api_reqs')


def _ms(value):
    """A stored count of milliseconds since 1970 as a UTC time."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return ''
    try:
        return _EPOCH + timedelta(milliseconds=value)
    except (OverflowError, ValueError) as exc:
        logfunc(f'Cline: a stored time could not be read: {type(exc).__name__}')
        return ''


def _iso(value):
    if not value:
        return ''
    try:
        return datetime.fromisoformat(str(value).replace('Z', '+00:00')).astimezone(timezone.utc)
    except ValueError:
        logfunc('Cline: a stored time has a shape that is not read')
        return ''


def _dict(value):
    return value if isinstance(value, dict) else {}


def _list(value):
    return value if isinstance(value, list) else []


def _parse(value, what):
    try:
        return json.loads(value)
    except (TypeError, ValueError):
        logfunc(f'Cline: {what} could not be read as JSON')
        return None


def _load(path):
    with open(path, encoding='utf-8', errors='replace') as stored:
        return _parse(stored.read(), os.path.basename(path))


def _shown(value):
    return value if isinstance(value, str) else '' if value is None else json.dumps(value, ensure_ascii=False)


def _slashed(path):
    return str(path).replace('\\', '/')


def _store(context, path):
    """The folder of one Cline store in the evidence, so two users' sessions are never mixed."""
    found = _STORE.match(_slashed(context.get_relative_path(path)))
    return found[0] if found else ''


def _unwrapped(text):
    """A prompt without the tag Cline puts around it, and the mode the tag names."""
    found = _PROMPT.search(text)
    return (_PROMPT.sub(lambda tag: tag[2], text), found[1]) if found else (text, '')


def _image(data, texts, images):
    try:
        images.append(base64.b64decode(data, validate=True))
    except (binascii.Error, TypeError, ValueError):
        logfunc('Cline: an image in a message could not be decoded')
        texts.append('[image that could not be decoded]')


def _result_text(content):
    """What a tool returned, with the size of an image or a file's data instead of the data."""
    if not isinstance(content, list):
        return _shown(content)
    texts = []
    for part in content:
        part_type = _dict(part).get('type')
        if part_type == 'text':
            texts.append(str(part.get('text') or ''))
        elif part_type in ('image', 'media'):
            texts.append(f'[{part_type} returned by the tool, not shown]')
        else:
            texts.append(_shown(part))
    return '\n'.join(texts)


def _block(part):
    """A part of a message in the shape of the session files; the hub logs a running session's in another."""
    part = _dict(part)
    if part.get('type') == 'tool-call':
        return {'type': 'tool_use', 'id': part.get('toolCallId'), 'name': part.get('toolName'), 'input': part.get('input')}
    if part.get('type') == 'tool-result':
        return {'type': 'tool_result', 'tool_use_id': part.get('toolCallId'), 'content': part.get('output'),
                'is_error': part.get('isError')}
    if part.get('type') == 'reasoning':
        return {'type': 'thinking'}
    if part.get('type') == 'image' and 'data' not in part:
        return {'type': 'image', 'data': part.get('image')}
    return part


def _message(raw, is_lead):
    """One message of a .messages.json file or of the hub log."""
    content = raw.get('content')
    content = content if isinstance(content, list) else [{'type': 'text', 'text': _shown(content)}]
    note = _dict(raw.get('metadata'))
    message = {'time': _ms(raw.get('ts', raw.get('createdAt'))), 'mode': '', 'images': [], 'calls': [], 'results': [],
               'kind': str(note.get('displayRole') or note.get('kind') or ''), 'copied': False, 'id': raw.get('id')}
    texts, prompted = [], False
    for part in content:
        part = _block(part)
        part_type = part.get('type')
        if part_type == 'text':
            text = str(part.get('text') or '')
            text, mode = _unwrapped(text) if raw.get('role') == 'user' else (text, '')
            prompted, message['mode'] = prompted or bool(mode), message['mode'] or mode
            texts.append(text)
        elif part_type == 'image':
            _image(part.get('data'), texts, message['images'])
        elif part_type == 'tool_use':
            message['calls'].append(part)
        elif part_type == 'tool_result':
            message['results'].append(part)
            texts.append(_result_text(part.get('content')))
        elif part_type in ('thinking', 'redacted_thinking'):
            texts.append('[thinking not shown]')
        elif part_type == 'file':
            texts.append(f"[file: {part.get('path')}]\n{_shown(part.get('content'))}")
        elif part_type == 'media':
            texts.append('[media made by the model, not shown]')
        else:
            texts.append(_shown(part))
    message['text'] = '\n'.join(texts)
    role = raw.get('role')
    if role == 'user' and prompted and is_lead:
        # Compacting a session puts Cline's own mark on the first prompt it keeps.
        message['writer'] = 'User'
    elif message['kind']:
        message['writer'] = 'Cline'
    elif role == 'assistant':
        message['writer'] = 'Model'
    elif message['results']:
        message['writer'] = 'Tool'
    elif role != 'user':
        message['writer'] = _shown(role)
    elif not is_lead:
        message['writer'] = 'Model (parent agent)'
    else:
        message['writer'] = 'Cline' if message['text'].startswith(('[SYSTEM]', _COPIED)) else 'User'
    return message


def _messages(stored, is_lead):
    """One session's messages, in order, with those copied from an older task marked."""
    messages = [_message(raw, is_lead) for raw in stored if isinstance(raw, dict)]
    warnings = [number for number, message in enumerate(messages)
                if message['writer'] == 'Cline' and message['text'].startswith(_COPIED)]
    stamped = messages[warnings[0]]['time'] if warnings else ''
    for number, message in enumerate(messages[:warnings[0] + 1] if warnings else []):
        # Cline gives everything it copies from an older task one time, which the warning after it has too.
        if message['time'] != stamped:
            continue
        message.update(time='', copied=number < warnings[0])
        if message['copied'] and message['writer'] == 'User':
            message['writer'] = 'User or Cline'
    return messages


def _task_messages(stored):
    """The records of an older task's ui_messages.json that hold a message."""
    messages, waiting = [], []
    for record in _list(stored):
        if not isinstance(record, dict):
            continue
        kind = str(record.get('say') or record.get('ask') or '')
        text = _shown(record.get('text'))
        message = {'time': _ms(record.get('ts')), 'mode': '', 'images': [], 'calls': [], 'results': [], 'kind': kind,
                   'copied': False, 'id': None, 'writer': _KINDS.get(kind, 'Cline'), 'text': text}
        if kind == 'api_req_started':
            # Cline sends the result of a tool to the model in its next request.
            request = _shown(_dict(_parse(text, 'a request in ui_messages.json')).get('request')) if text else ''
            if not _TOOL_RESULT.match(request):
                continue
            message.update(writer='Tool', text=re.split(r'\n+(?:# task_progress |<environment_details>)', request)[0])
            for call in waiting:
                call.update(result=message['text'], result_time=message['time'])
            waiting = []
        elif kind in _TOOL_KINDS:
            message.update(writer='Model', text=text.removesuffix('REQ_APP') if kind == 'command' else text)
            call = {'name': kind, 'input': message['text'], 'result': '', 'result_time': '', 'error': ''}
            message['calls'].append(call)
            # Tools run one at a time, so a result belongs to the last call before it.
            waiting = [call]
        elif kind in _NOT_MESSAGES:
            continue
        elif kind == 'reasoning' and text:
            message['text'] = '[thinking not shown]'
        notes = []
        for image in _list(record.get('images')):
            _image(str(image).partition(';base64,')[2] or None, notes, message['images'])
        notes += [f'[file: {name}]' for name in _list(record.get('files'))]
        message['text'] = '\n'.join(filter(None, [message['text'], *notes]))
        if message['text'] or message['images']:
            messages.append(message)
    return messages


def _new_session(session_id, is_task=False):
    return {'id': session_id, 'is_task': is_task, 'row': {}, 'meta': {}, 'messages': [], 'read': set()}


def _sessions(context):
    """Every session in the files found, by store and id, and the files read."""
    sessions, read = {}, []
    files = sorted(path for path in map(str, context.get_files_found())
                   if os.path.isfile(path) and _store(context, path))

    def session(path, session_id, is_task=False):
        key = (_store(context, path), is_task, str(session_id))
        return sessions.setdefault(key, _new_session(str(session_id), is_task))

    for path in sqlite_databases(files):
        if os.path.basename(path) != 'sessions.db':
            continue
        read.append(path)
        if not does_table_exist_in_db(path, 'sessions'):
            logfunc('Cline: a sessions.db has no sessions table')
            continue
        for row in get_sqlite_db_records(path, null_absent_columns(
                path, 'SELECT session_id, source, started_at, ended_at, updated_at, status, provider, model, cwd, '
                      'parent_session_id, prompt, metadata_json FROM sessions ORDER BY started_at, rowid')):
            row = dict(zip(row.keys(), row))
            session(path, row['session_id']).update(row=row, meta=_dict(_parse(row['metadata_json'] or '{}',
                                                                              'metadata of a session')))
    for path in files:
        name = os.path.basename(path)
        if name == 'taskHistory.json':
            read.append(path)
            for task in _list(_load(path)):
                if _dict(task).get('id'):
                    session(path, task['id'], True)['row'] = task
        elif name == 'ui_messages.json':
            read.append(path)
            session(path, os.path.basename(os.path.dirname(path)), True).update(
                messages=_task_messages(_load(path)), file=path)
        elif '/sessions/' in _slashed(path) and name.endswith('.json') and not name.endswith('.compaction.json'):
            stored = _dict(_load(path))
            read.append(path)
            if name.endswith('.messages.json'):
                # A sub-agent's file is in its parent's folder, and its session id is made of both names.
                parent, own = os.path.basename(os.path.dirname(path)), name.removesuffix('.messages.json')
                entry = session(path, stored.get('sessionId') or (own if own == parent else f'{parent}__{own}'))
                entry['messages'] = _messages(_list(stored.get('messages')), stored.get('agent', 'lead') == 'lead')
                entry['origin'] = _dict(stored.get('origin'))
                entry['file'] = path
            elif stored.get('session_id'):
                entry = session(path, stored['session_id'])
                entry['row'] = {**stored, **{name: value for name, value in entry['row'].items() if value is not None}}
                entry['meta'] = {**_dict(stored.get('metadata')), **entry['meta']}
    return sessions, '\n'.join(read)


def _name(session):
    row = session['row']
    return _unwrapped(str(session['meta'].get('title') or row.get('prompt') or row.get('task') or ''))[0]


def _where(key):
    # Older tasks can be in the same store as the sessions made from them, with the same id.
    return f"{key[2]} in {key[0]}{'/tasks' if key[1] else ''}"


@artifact_processor
def clineMessages(context):
    data_headers = (('Time (UTC)', 'datetime'), 'Written By', 'Session Name', 'Message', ('Media', 'media'),
                    'Tools Called', 'Mode', 'Record Kind', 'Copied From Older Task', 'Session ID')
    data_list = []
    sessions, read = _sessions(context)
    for key, session in sessions.items():
        for message in session['messages']:
            media = [check_in_embedded_media(session['file'], data, 'image in the message') for data in message['images']]
            data_list.append((message['time'], message['writer'], _name(session), message['text'],
                              [item for item in media if item],
                              ', '.join(str(call.get('name') or 'not named') for call in message['calls']),
                              message['mode'], message['kind'], 'Yes' if message['copied'] else '',
                              _where(key)))
    return data_headers, data_list, read


@artifact_processor
def clineSessions(context):
    data_headers = (('Started (UTC)', 'datetime'), ('Record Updated (UTC)', 'datetime'), ('Ended (UTC)', 'datetime'),
                    'Session Name', 'Used From', 'Cline Version', 'Status', 'Provider', 'Model', 'Working Folder',
                    'Messages', 'Parent Session', 'Stored As', 'Session ID')
    data_list = []
    sessions, read = _sessions(context)
    for key, session in sessions.items():
        row, meta, count = session['row'], session['meta'], len(session['messages'])
        if session['is_task']:
            started = _ms(int(key[2])) if re.fullmatch(r'\d{13}', key[2]) else ''
            data_list.append((started, _ms(row.get('ts')), '', _name(session), '', '', '', '', row.get('modelId') or '',
                              row.get('cwdOnTaskInitialization') or '', count, '', 'Older task', _where(key)))
            continue
        origin = _dict(meta.get('sessionHistoryOrigin')) or session.get('origin', {})
        copied = meta.get('legacyTask') is True or any(message['copied'] for message in session['messages'])
        data_list.append((_iso(row.get('started_at')), _iso(row.get('updated_at')), _iso(row.get('ended_at')),
                          _name(session), row.get('source') or origin.get('source') or '',
                          origin.get('version') or '', row.get('status') or '',
                          row.get('provider') or '', row.get('model') or '', row.get('cwd') or '', count,
                          row.get('parent_session_id') or '',
                          'Session made from an older task' if copied else 'Session', _where(key)))
    return data_headers, data_list, read


def _calls(messages):
    """Each tool call with the time of its message, joined to the next result with its id."""
    calls, waiting = [], {}
    for message in messages:
        for call in message['calls']:
            if 'result' not in call:
                call = {'name': call.get('name') or '', 'input': _shown(call.get('input')), 'result': '',
                        'result_time': '', 'error': '', 'id': call.get('id')}
                if call['id']:
                    waiting[call['id']] = call
            calls.append((message['time'], call))
        for result in message['results']:
            call = waiting.pop(result.get('tool_use_id'), None)
            if call:
                call.update(result=_result_text(result.get('content')), result_time=message['time'],
                            error='Yes' if result.get('is_error') else '')
    return calls


@artifact_processor
def clineToolCalls(context):
    data_headers = (('Time (UTC)', 'datetime'), ('Result Time (UTC)', 'datetime'), 'Tool', 'Input', 'Result',
                    'Marked As Error', 'Session Name', 'Session ID')
    sessions, read = _sessions(context)
    data_list = [(time, call['result_time'], call['name'], call['input'], call['result'], call['error'],
                  _name(session), _where(key))
                 for key, session in sessions.items() for time, call in _calls(session['messages'])]
    return data_headers, data_list, read


def _hub_messages(path):
    """Each session's messages in one hub log, by id, as last logged."""
    found = {}
    for row in get_sqlite_db_records(path, 'SELECT session_id, envelope_json FROM hub_events WHERE session_id IS NOT '
                                           "NULL AND instr(envelope_json, '\"messages\"') ORDER BY sequence"):
        payload = _dict(_dict(_parse(row['envelope_json'], 'an event of the hub log')).get('payload'))
        inner = _dict(_dict(_dict(payload.get('payload')).get('context')).get('snapshot'))
        session_id = str(row['session_id'])
        if inner.get('parentAgentId'):
            # A sub-agent's events are logged under its parent's session, but its own session has this id.
            session_id += f"__{inner.get('agentId')}"
        logged = {raw['id']: raw for raw in (_list(_dict(payload.get('result')).get('messages'))
                                             or _list(inner.get('messages'))) if _dict(raw).get('id')}
        if not logged:
            continue
        held = found.get(session_id, {})
        for message_id, raw in logged.items():
            # The record of a finished run has the time under ts; the ones before it under createdAt.
            if 'ts' not in raw and 'ts' in held.get(message_id, {}):
                logged[message_id] = {**raw, 'ts': held[message_id]['ts']}
        # Each event has the messages in order, so the last one sets it, after any it no longer has.
        found[session_id] = {**{key: raw for key, raw in held.items() if key not in logged}, **logged}
    return found


@artifact_processor
def clineHubLogMessages(context):
    data_headers = (('Time (UTC)', 'datetime'), 'Written By', 'Message', ('Media', 'media'), 'Tool Calls', 'Mode',
                    'Session Still Stored', 'Session ID')
    data_list, read = [], []
    sessions, compared = _sessions(context)
    for path in sorted(sqlite_databases(context.get_files_found())):
        if not os.path.basename(path).startswith('hub-events'):
            continue
        read.append(path)
        if not does_table_exist_in_db(path, 'hub_events'):
            logfunc('Cline: a hub log has no hub_events table')
            continue
        left_out = 0
        for session_id, held in _hub_messages(path).items():
            key = (_store(context, path), False, session_id)
            stored = {message['id'] for message in sessions[key]['messages']} if key in sessions else set()
            for message in _messages(held.values(), '__' not in session_id):
                if message['id'] in stored:
                    left_out += 1
                    continue
                media = [check_in_embedded_media(path, data, 'image in the message') for data in message['images']]
                data_list.append((message['time'], message['writer'], message['text'], [item for item in media if item],
                                  '\n'.join(f"{call.get('name') or 'not named'} {_shown(call.get('input'))}"
                                            for call in message['calls']),
                                  message['mode'], 'Yes' if key in sessions else 'No', _where(key)))
        logfunc(f'Cline: left out {left_out} messages of a hub log that the session files also hold')
    return data_headers, data_list, '\n'.join(read + [compared] if read and compared else read)


@artifact_processor
def clinePromptHistory(context):
    data_headers = (('Time (UTC)', 'datetime'), 'Prompt', 'Line In File', 'Session ID', 'Source File')
    data_list, read = [], []
    for path in sorted(map(str, context.get_files_found())):
        if not os.path.isfile(path):
            continue
        read.append(path)
        is_history = path.endswith('.jsonl')
        with open(path, encoding='utf-8', errors='replace') as stored:
            for number, line in enumerate(stored, 1):
                logged = None if is_history else _LOGGED.match(line)
                if logged:
                    data_list.append((_iso(logged[1]), logged[3], number, logged[2], context.get_relative_path(path)))
                elif is_history and line.strip():
                    prompt = _dict(_parse(line, 'a line of the prompt history')).get('prompt')
                    if prompt:
                        data_list.append(('', str(prompt), number, '', context.get_relative_path(path)))
    return data_headers, data_list, '\n'.join(read)
