"""Messages, sessions, tool calls and the chat log of Continue, an AI coding agent, for DLEAPP.

Author: @AlexisBrignoni, Claude.
"""

__artifacts_v2__ = {
    "continueChatLog": {
        "name": "Continue Chat Log",
        "description": "Requests logged by the Continue AI coding agent, with the time logged, the last message sent and "
                       "the model's reply. The log can still hold requests of deleted sessions.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads chatInteraction.jsonl, a log Continue adds a line to when a reply of the model has been "
                 "received. Logged (UTC) is the time the line was written "
                 "(https://github.com/continuedev/continue/blob/5522c6f44ca0ac3528b37244818fbfa39b5af470/core/data/log.ts#L49-L50), "
                 "so it is after the prompt was sent. Each line holds the whole conversation sent, of which only the "
                 "last message is shown. Last Message From says whose it is: after a tool has run it is the tool's "
                 "output and not a new prompt. In the test the log still held the prompt and reply of a session "
                 "deleted in Continue, and a prompt as it was before it was edited. In the test a request the model's "
                 "server refused was not in the log. Session File Found is No when the session has no file in the "
                 "sessions folder; that does not by itself show that a person deleted it. Model is the name given to "
                 "the model in the settings. Model and Provider held one value on all rows. If a message itself "
                 "contains an empty line and then a line with a role in angle brackets, Last Message Sent shows only "
                 "the text after it, and a reply loses that line. A tool call is in Model's Reply as the tool's name "
                 "and input; a model that sends its calls in pieces was not tested, so see Continue Tool Calls for "
                 "them. The token counts in dev_data are not read. A folder that the CONTINUE_GLOBAL_DIR environment "
                 "variable places under another name than .continue is not found. Session ID is followed by the folder "
                 "of its store. Tested on cline_continue_linux_known_20261222 (Continue 2.1.0 in VS Code on Linux). "
                 "The linked source says version 1.3.40. Windows and macOS, and Continue in JetBrains editors, were "
                 "not tested.",
        "paths": ("*/.continue/dev_data/*/chatInteraction.jsonl", "*/.continue/sessions/*.json"),
        "output_types": "standard",
        "artifact_icon": "clock",
        "sample_data": {
            "cline_continue_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Continue 2.1.0 | 7 rows",
        },
    },
    "continueMessages": {
        "name": "Continue Messages",
        "description": "Messages of Continue AI coding agent sessions, in order: the user's prompts, the model's "
                       "replies and the output of tools.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "The session files held no time for a message, so the rows have none; Position gives the order in the "
                 "session, Continue Sessions has the time a session was created and Continue Chat Log has the times of "
                 "requests. Written By is from the stored role; Continue stands for the system role, which no row had "
                 "in the test. Tools Called names the tools the model asked for in the message, whether or not they "
                 "ran. In the test a prompt that was edited and sent again was stored only as edited, and the reply to "
                 "its first version was gone; Continue Chat Log still held both. A prompt the model's server refused "
                 "left no session in the test. Media is an image stored in a message; Media and Context Attached had "
                 "no value on any row, and were checked on made-up records only. The model's thinking is not shown. A "
                 "session deleted in Continue leaves no rows here. The settings files, which can hold API keys, and "
                 "the search index are not read. A folder that the CONTINUE_GLOBAL_DIR environment variable places "
                 "under another name than .continue is not found. Session ID is followed by the folder of its store. "
                 "Tested on cline_continue_linux_known_20261222 (Continue 2.1.0 in VS Code on Linux). Windows and "
                 "macOS, and Continue in JetBrains editors, were not tested.",
        "paths": ("*/.continue/sessions/*.json",),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "message-square",
        "sample_data": {
            "cline_continue_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Continue 2.1.0 | 11 rows",
        },
    },
    "continueSessions": {
        "name": "Continue Sessions",
        "description": "Sessions of the Continue AI coding agent, with their created time, title, working folder, mode "
                       "and model.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "One row per session named in sessions.json or stored in its own file in .continue/sessions; Found In "
                 "says which, and whether the session's file could not be read. Created (UTC) is from sessions.json "
                 "and is the time the session was first saved there "
                 "(https://github.com/continuedev/continue/blob/5522c6f44ca0ac3528b37244818fbfa39b5af470/core/util/history.ts#L171), "
                 "which in the test was after the first reply. Model Messages (Index) is the count in sessions.json, "
                 "which counts the model's messages only "
                 "(https://github.com/continuedev/continue/blob/5522c6f44ca0ac3528b37244818fbfa39b5af470/core/util/history.ts#L154-L156). "
                 "Messages In File counts all of them. Mode and Model are those stored with the session; Model is the "
                 "name given to the model in the settings. Working Folder, Mode, Model and Found In held one value on "
                 "all rows. A folder that the CONTINUE_GLOBAL_DIR environment variable places under another name than "
                 ".continue is not found. Session ID is followed by the folder of its store. Tested on "
                 "cline_continue_linux_known_20261222 (Continue 2.1.0 in VS Code on Linux). The linked source says "
                 "version 1.3.40. Windows and macOS, and Continue in JetBrains editors, were not tested.",
        "paths": ("*/.continue/sessions/*.json",),
        "output_types": "standard",
        "artifact_icon": "list",
        "sample_data": {
            "cline_continue_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Continue 2.1.0 | 2 rows",
        },
    },
    "continueToolCalls": {
        "name": "Continue Tool Calls",
        "description": "Tool calls the AI model asked Continue to run, such as shell commands, with their input, status "
                       "and output.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Joins the tool calls stored in the sessions to toolUsage.jsonl, a log of tool use, on the call id, "
                 "the tool and its input. The id comes from the model's server and can repeat; when more than one call "
                 "or line of the log has the same id, tool and input, they are not joined and each has its own row. "
                 "Status In Session is as stored: done was a command the user accepted and canceled one the user "
                 "rejected in the test, and Continue also has errored, calling, generated and generating "
                 "(https://github.com/continuedev/continue/blob/5522c6f44ca0ac3528b37244818fbfa39b5af470/core/index.d.ts#L497-L503). "
                 "Continue can also cancel a call itself, so canceled does not by itself show that the user rejected "
                 "it. Logged (UTC), Accepted In Log and Succeeded In Log are from the log, which held only the "
                 "accepted command in the test; Accepted In Log and Succeeded In Log are identical on all rows. In the "
                 "linked source a tool that failed is also logged as not accepted "
                 "(https://github.com/continuedev/continue/blob/5522c6f44ca0ac3528b37244818fbfa39b5af470/gui/src/redux/thunks/callToolById.ts#L124), "
                 "so No does not by itself show that the user rejected it. Logged (UTC) is the time the line was "
                 "written. The log does not name the session, so for a call found only there Session ID says not named "
                 "in and the folder; no row was such a call in the test. Input is what the model asked for. Output is "
                 "the stored content, followed by the stored status in square brackets; an output that differs in the "
                 "log is added after it. A folder that the CONTINUE_GLOBAL_DIR environment variable places under "
                 "another name than .continue is not found. Session ID is followed by the folder of its store. Tested "
                 "on cline_continue_linux_known_20261222 (Continue 2.1.0 in VS Code on Linux). The linked source says "
                 "version 1.3.40. Windows and macOS, and Continue in JetBrains editors, were not tested.",
        "paths": ("*/.continue/sessions/*.json", "*/.continue/dev_data/*/toolUsage.jsonl"),
        "output_types": "standard",
        "artifact_icon": "terminal",
        "sample_data": {
            "cline_continue_linux_known_20261222": "Ubuntu 22.04 container on Ubuntu 26.04 LTS aarch64, Continue 2.1.0 | 2 rows",
        },
    },
}

import base64
import binascii
import json
import os
import re
from datetime import datetime, timedelta, timezone

from scripts.ilapfuncs import artifact_processor, check_in_embedded_media, logfunc

_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
_STORE = re.compile(r'(?:.*/)?\.continue(?=/(?:sessions|dev_data)/)')
# Continue writes each message of a request as its role in angle brackets, the text and an empty line.
_BLOCK = re.compile(r'(?:\A|\n\n)<(system|user|assistant|tool|thinking)>\n')
_WRITERS = {'user': 'User', 'assistant': 'Model', 'thinking': 'Model', 'tool': 'Tool', 'system': 'Continue'}


def _dict(value):
    return value if isinstance(value, dict) else {}


def _list(value):
    return value if isinstance(value, list) else []


def _parse(value, what):
    try:
        return json.loads(value)
    except (TypeError, ValueError):
        logfunc(f'Continue: {what} could not be read as JSON')
        return None


def _shown(value):
    return value if isinstance(value, str) else '' if value is None else json.dumps(value, ensure_ascii=False)


def _ms(value):
    """A stored count of milliseconds since 1970, kept as text, as a UTC time."""
    try:
        return _EPOCH + timedelta(milliseconds=int(value))
    except (OverflowError, TypeError, ValueError):
        return ''


def _iso(value):
    try:
        time = datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except ValueError:
        time = None
    if time is None or time.tzinfo is None:
        logfunc('Continue: a stored time has a shape that is not read')
        return ''
    return time.astimezone(timezone.utc)


def _store(context, path):
    """The .continue folder of the evidence a file is in, so two users' sessions are never mixed."""
    found = _STORE.match(str(context.get_relative_path(path)).replace('\\', '/'))
    return found[0] if found else ''


def _files(context, *names):
    return [path for path in sorted(map(str, context.get_files_found()))
            if os.path.isfile(path) and _store(context, path) and path.endswith(names)]


def _sessions(context):
    """Every session by store and id, from the index and from its own file, and the files read."""
    sessions, read = {}, []
    for path in _files(context, '.json'):
        with open(path, encoding='utf-8', errors='replace') as stored:
            content = _parse(stored.read(), os.path.basename(path))
        read.append(path)
        is_index = os.path.basename(path) == 'sessions.json'
        for found in _list(content) if is_index else [content]:
            # A session's file is named after its id, so one that cannot be read is still a session that was stored.
            session_id = _dict(found).get('sessionId') or ('' if is_index else os.path.basename(path)[:-len('.json')])
            if session_id:
                session = sessions.setdefault((_store(context, path), str(session_id)),
                                              {'index': {}, 'file': {}, 'path': ''})
                session['index' if is_index else 'file'] = _dict(found)
                session['path'] = session['path'] if is_index else path
    return sessions, read


def _title(session):
    return _shown(session['file'].get('title') or session['index'].get('title'))


def _where(key):
    return f'{key[1]} in {key[0]}'


def _content(content):
    """The text of a message and its images as bytes."""
    if not isinstance(content, list):
        return _shown(content), []
    texts, images = [], []
    for part in content:
        address = _dict(_dict(part).get('imageUrl')).get('url')
        if _dict(part).get('type') == 'text':
            texts.append(_shown(part.get('text')))
        elif isinstance(address, str) and address.startswith('data:'):
            try:
                images.append(base64.b64decode(address.partition(';base64,')[2] or None, validate=True))
            except (binascii.Error, TypeError, ValueError):
                logfunc('Continue: an image in a message could not be decoded')
                texts.append('[image that could not be decoded]')
        else:
            texts.append(_shown(part))
    return '\n'.join(texts), images


@artifact_processor
def continueMessages(context):
    data_headers = ('Session Title', ('Position', 'number'), 'Written By', 'Message', ('Media', 'media'),
                    'Tools Called', 'Context Attached', 'Session ID')
    data_list = []
    sessions, read = _sessions(context)
    for key, session in sessions.items():
        for position, item in enumerate(_list(session['file'].get('history')), 1):
            if not isinstance(item, dict):
                logfunc(f'Continue: message {position} of a session is not a record and was left out')
                continue
            message = _dict(item.get('message'))
            role = message.get('role')
            text, images = _content(message.get('content'))
            if role == 'thinking':
                text = '[thinking not shown]'
            media = [check_in_embedded_media(session['path'], data, 'image in the message') for data in images]
            tools = [_shown(_dict(_dict(call).get('function')).get('name')) for call in _list(message.get('toolCalls'))]
            attached = [_shown(_dict(entry).get('name')) for entry in _list(item.get('contextItems'))]
            data_list.append((_title(session), position, _WRITERS.get(role, _shown(role)), text,
                              [entry for entry in media if entry], ', '.join(tools), '\n'.join(attached),
                              _where(key)))
            if item.get('conversationSummary'):
                data_list.append((_title(session), position, 'Model (conversation summary)',
                                  _shown(item['conversationSummary']), [], '', '', _where(key)))
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def continueSessions(context):
    data_headers = (('Created (UTC)', 'datetime'), 'Session Title', 'Working Folder', 'Mode', 'Model',
                    'Model Messages (Index)', 'Messages In File', 'Found In', 'Session ID')
    data_list = []
    sessions, read = _sessions(context)
    for key, session in sessions.items():
        index, own = session['index'], session['file']
        found = 'Index and session file' if index and session['path'] else 'Index only' if index else 'Session file only'
        found += ' (file could not be read)' if session['path'] and not own else ''
        data_list.append((_ms(index.get('dateCreated')), _title(session),
                          _shown(own.get('workspaceDirectory') or index.get('workspaceDirectory')),
                          _shown(own.get('mode')), _shown(own.get('chatModelTitle')),
                          index.get('messageCount', ''), len(_list(own.get('history'))) if own else '', found,
                          _where(key)))
    return data_headers, data_list, '\n'.join(read)


def _log(path, what):
    """The records of a .jsonl log and the line each is on."""
    with open(path, encoding='utf-8', errors='replace') as stored:
        for number, line in enumerate(stored, 1):
            if line.strip():
                record = _dict(_parse(line, f'line {number} of {what}'))
                if record:
                    yield record


def _output(output):
    if not isinstance(output, list):
        return _shown(output)
    return '\n'.join(_shown(_dict(part).get('content')) + (f"\n[{part['status']}]" if _dict(part).get('status') else '')
                     if 'content' in _dict(part) else _shown(part) for part in output)


@artifact_processor
def continueToolCalls(context):
    data_headers = (('Logged (UTC)', 'datetime'), 'Tool', 'Input', 'Output', 'Status In Session', 'Accepted In Log',
                    'Succeeded In Log', 'Session Title', 'Session ID')
    # The model's server gives the call id and it can repeat, so the tool and its input must agree too.
    logged, called, data_list = {}, {}, []
    logs = _files(context, 'toolUsage.jsonl')
    for path in logs:
        for record in _log(path, 'toolUsage.jsonl'):
            logged.setdefault((_store(context, path), _shown(record.get('toolCallId')), _shown(record.get('functionName')),
                               _shown(record.get('toolCallArgs'))), []).append(record)
    sessions, read = _sessions(context)
    for key, session in sessions.items():
        for item in _list(session['file'].get('history')):
            for state in map(_dict, _list(_dict(item).get('toolCallStates'))):
                call = _dict(_dict(state.get('toolCall')).get('function'))
                called.setdefault((key[0], _shown(state.get('toolCallId')), _shown(call.get('name')),
                                   _shown(call.get('arguments'))), []).append((key, state, call))
    yes = {True: 'Yes', False: 'No'}

    def add(call, status, output, record, title, where):
        shown, also = _output(output), _output(record.get('output'))
        if shown and also and shown != also:
            shown = f'{shown}\n[output in the log]\n{also}'
        data_list.append((_iso(record['timestamp']) if record.get('timestamp') else '',
                          _shown(call.get('name') or record.get('functionName')),
                          _shown(call.get('arguments') or record.get('toolCallArgs')),
                          shown or also, status,
                          yes.get(record.get('accepted'), ''), yes.get(record.get('succeeded'), ''), title, where))

    for same, calls in called.items():
        # Nothing says which of several equal calls a line of the log is about, so only one of each is joined.
        joined = same[1] and len(calls) == 1 and len(logged.get(same, [])) == 1
        record = logged.pop(same)[0] if joined else {}
        for key, state, call in calls:
            add(call, _shown(state.get('status')), state.get('output'), record, _title(sessions[key]), _where(key))
    for same, records in logged.items():
        for record in records:
            add({}, '', None, record, '', f'not named in {same[0]}')
    return data_headers, data_list, '\n'.join(read + logs)


def _blocks(text):
    """The (role, text) of each message in a logged request or reply."""
    pieces = _BLOCK.split(_shown(text).removesuffix('\n\n'))
    return list(zip(pieces[1::2], pieces[2::2]))


@artifact_processor
def continueChatLog(context):
    data_headers = (('Logged (UTC)', 'datetime'), 'Session Title', 'Last Message Sent', 'Last Message From',
                    "Model's Reply", 'Model', 'Provider', 'Session File Found', 'Session ID')
    data_list = []
    sessions, read = _sessions(context)
    logs = _files(context, 'chatInteraction.jsonl')
    for path in logs:
        for record in _log(path, 'chatInteraction.jsonl'):
            key = (_store(context, path), _shown(record.get('sessionId')))
            session = sessions.get(key, {'index': {}, 'file': {}, 'path': ''})
            role, sent = (_blocks(record.get('prompt')) or [('', _shown(record.get('prompt')))])[-1]
            # The reply is logged in the pieces it arrived in, each with its own role line.
            pieces = _blocks(record.get('completion'))
            reply = ''.join(text for _, text in pieces) if pieces else _shown(record.get('completion'))
            data_list.append((_iso(record.get('timestamp')), _title(session), sent, _WRITERS.get(role, ''),
                              reply.strip('\n'), _shown(record.get('modelName')), _shown(record.get('modelProvider')),
                              'Yes' if session['path'] else 'No', _where(key)))
    return data_headers, data_list, '\n'.join(logs + read)
