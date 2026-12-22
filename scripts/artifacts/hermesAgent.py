"""Sessions, messages, tool calls, deleted sessions and typed prompts of Hermes Agent, an AI agent, for DLEAPP.

Author: @AlexisBrignoni, Claude.
"""

__artifacts_v2__ = {
    "hermesAgentMessages": {
        "name": "Hermes Agent Messages",
        "description": "Messages stored for Hermes Agent AI sessions: prompts, the model's replies, the output of tools "
                       "and summaries, including messages taken out of the conversation.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads state.db, the SQLite database in the .hermes folder and in each named profile under "
                 ".hermes/profiles. Written By comes from the stored role and the text. Hermes marks a user "
                 "message that opens with one of the phrases Hermes itself writes "
                 "(https://github.com/NousResearch/hermes-agent/blob/a6a705983d77be85fa50121eb5f7768f4f6c321d/agent/context_compressor.py#L794-L804)"
                 ", which a person could also type. Hermes (compaction summary) marks a message that holds a "
                 "summary of earlier messages, told by the stored flag or by its opening words; it can also hold "
                 "the text of the message next to it "
                 "(https://github.com/NousResearch/hermes-agent/blob/a6a705983d77be85fa50121eb5f7768f4f6c321d/agent/context_compressor.py#L4741-L4756)"
                 " and carry that message's time and role. A User message can hold text Hermes added, such as the "
                 "description of an attached image. State comes from two stored marks. Replaced by compaction: the"
                 " message was set aside when Hermes condensed the conversation; the source also sets this mark "
                 "when it trims tool results or imports a set-aside message. Removed from the conversation: undo, "
                 "rewind and replace leave this mark "
                 "(https://github.com/NousResearch/hermes-agent/blob/a6a705983d77be85fa50121eb5f7768f4f6c321d/persistence/sqlite/authority/_mutation.py#L222-L227)"
                 ", and so do other steps, such as a compaction that carries a message forward "
                 "(https://github.com/NousResearch/hermes-agent/blob/a6a705983d77be85fa50121eb5f7768f4f6c321d/persistence/sqlite/conversation/_store/messages.py#L852-L855)"
                 ", so the mark alone does not show an undo. In the test only the two undone questions and their "
                 "replies had it. Copy is worked out here and is not stored. In the test 2026.7.30 wrote the "
                 "messages again, with the time of that moment, when it compacted or branched a session. "
                 "Compaction copy: written within half a millisecond of the row next to it and the same as an "
                 "earlier set-aside message. Branch copy: at the start of a branched session and the same as a "
                 "message of its parent. Original Time (UTC) is the time of that earlier message, blank when it "
                 "could be more than one or is the same. In the test on 1.0.8 branch copies kept the original "
                 "time. A row with the same message id, role, time, text and tool calls as an earlier row of the "
                 "session is merged with it and State is that of the later row; the log gives the number merged, 7"
                 " in the test. An image given with /image was stored as a text description and the path of the "
                 "file, so Media had no value on any row; an image stored inside a message is shown there, which "
                 "only a unit test covers. The model's reasoning is not shown. Session ID is followed by the path "
                 "of its database. In the test the one request the model server refused left a request_dump file "
                 "in the sessions folder, which is not read. The memories, cron, kanban.db and projects.db stores "
                 "and the files with keys and sign-ins are not read either. Tested on "
                 "hermes_goose_old_linux_known_20261222 (Hermes 2026.7.30) and hermes_goose_linux_known_20261222 "
                 "(the same home folder after moving to 1.0.8), used in a terminal on Linux. Windows, macOS and "
                 "messaging apps such as Telegram were not tested.",
        "paths": ("*/state.db*",),
        "output_types": "standard",
        "artifact_icon": "message-square",
        "sample_data": {
            "hermes_goose_old_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Hermes Agent 2026.7.30 | 27 rows",
            "hermes_goose_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Hermes Agent 1.0.8 | 46 rows",
        },
        "data_views": {"conversation": {
            "conversationDiscriminatorColumn": "Session ID", "conversationLabelColumn": "Session Title",
            "directionColumn": "Written By", "directionSentValue": "User", "textColumn": "Message",
            "timeColumn": "Time (UTC)", "mediaColumn": "Media"}},
    },
    "hermesAgentSessions": {
        "name": "Hermes Agent Sessions",
        "description": "Sessions of the Hermes Agent AI assistant, with their start and end, working folder, model, "
                       "stored source and parent session.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the sessions table of state.db, one row per session. Profile is the folder name under "
                 ".hermes/profiles, or default for any other folder. Source, End Reason, User ID, Chat ID and "
                 "Display Name are shown as stored. In the test sessions started in the same way had the Source "
                 "cli on 2026.7.30 and local on 1.0.8. On the 4 sessions started or continued on 1.0.8 User ID was"
                 " uid: and a number and Chat ID was the session id; the other rows had neither. What they hold "
                 "for a messaging app was not tested. User ID and Chat ID had no value on any row of 2026.7.30, "
                 "and Display Name and Git Branch had no value on any row. Messages counts the session's rows in "
                 "Hermes Agent Messages. Last Activity (UTC) had no value on any row of 2026.7.30, and on 1.0.8 it"
                 " was filled only on those 4 sessions. Model held one value on all rows and Archived held No on "
                 "all rows; Profile and Source each held one value on all rows of 2026.7.30. Parent Link says how "
                 "a session came from its parent, from the mark in its model settings: Branch, Reset (a new "
                 "conversation in the same chat) or Subagent, or Compaction when the parent ended that way "
                 "(https://github.com/NousResearch/hermes-agent/blob/a6a705983d77be85fa50121eb5f7768f4f6c321d/persistence/sqlite/_schema_ddl.py#L36-L74)"
                 ". Only Branch was seen in the test. A message copied into a session by a compaction that starts "
                 "a new session is not marked as a copy. Session ID is followed by the path of its database. "
                 "Deleted sessions are in Hermes Agent Deleted Sessions. Tested on "
                 "hermes_goose_old_linux_known_20261222 (Hermes 2026.7.30) and hermes_goose_linux_known_20261222 "
                 "(the same home folder after moving to 1.0.8), used in a terminal on Linux. Windows, macOS and "
                 "messaging apps such as Telegram were not tested.",
        "paths": ("*/state.db*",),
        "output_types": "standard",
        "artifact_icon": "list",
        "sample_data": {
            "hermes_goose_old_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Hermes Agent 2026.7.30 | 4 rows",
            "hermes_goose_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Hermes Agent 1.0.8 | 7 rows",
        },
    },
    "hermesAgentToolCalls": {
        "name": "Hermes Agent Tool Calls",
        "description": "Tools the AI model called through Hermes Agent, such as shell commands, with their input and "
                       "the result returned.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "One row per tool call the model made, from the messages table of state.db, joined to the next "
                 "result with its call id. A call in a message marked as a copy in Hermes Agent Messages is left "
                 "out, which only a unit test covers, and so is one in a merged row, seen once in the test. State "
                 "is the state of the message that made the call, as explained in Hermes Agent Messages. When "
                 "Result and Result Time (UTC) are both blank no result was found for the call; that does not show"
                 " that the tool did not run. The input is what the model asked for. Time (UTC) is the stored time"
                 " of the message that made the call and Result Time (UTC) that of the result. Time (UTC) and "
                 "Result Time (UTC) were identical on all rows in the test. Session ID is followed by the path of "
                 "its database. Tested on hermes_goose_old_linux_known_20261222 (Hermes 2026.7.30) and "
                 "hermes_goose_linux_known_20261222 (the same home folder after moving to 1.0.8), used in a "
                 "terminal on Linux. Windows, macOS and messaging apps such as Telegram were not tested.",
        "paths": ("*/state.db*",),
        "output_types": "standard",
        "artifact_icon": "terminal",
        "sample_data": {
            "hermes_goose_old_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Hermes Agent 2026.7.30 | 1 rows",
            "hermes_goose_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Hermes Agent 1.0.8 | 2 rows",
        },
    },
    "hermesAgentDeletedSessions": {
        "name": "Hermes Agent Deleted Sessions",
        "description": "Sessions deleted from Hermes Agent, with the time of the deletion and the model's replies "
                       "that stayed in the database.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the state_meta table of state.db. When a session is deleted, 1.0.8 keeps a record with the"
                 " session id and the time, and for each finished turn a result that still holds the model's final"
                 " reply "
                 "(https://github.com/NousResearch/hermes-agent/blob/a6a705983d77be85fa50121eb5f7768f4f6c321d/persistence/sqlite/conversation/_store/retirement.py#L36-L39)"
                 ". One row per recorded turn, with the reply when it was kept, or one row for a deleted session "
                 "with no turns. The prompts are removed from these records "
                 "(https://github.com/NousResearch/hermes-agent/blob/a6a705983d77be85fa50121eb5f7768f4f6c321d/persistence/sqlite/conversation/_store/retirement.py#L63-L65)"
                 "; Hermes Agent Prompt History can still hold them. The source removes the replies in a cleanup "
                 "once they are older than 7 days "
                 "(https://github.com/NousResearch/hermes-agent/blob/a6a705983d77be85fa50121eb5f7768f4f6c321d/persistence/sqlite/housekeeping/_retirement.py#L16-L34)"
                 ", which was not tested. Deleted By Cleanup reads Yes when the record carries the mark Hermes "
                 "puts on sessions its own cleanup removed. Blank does not show that a person deleted the session,"
                 " since some cleaned-up sessions are left without the mark "
                 "(https://github.com/NousResearch/hermes-agent/blob/a6a705983d77be85fa50121eb5f7768f4f6c321d/persistence/sqlite/conversation/_store/retirement.py#L187-L191)"
                 "; in the test the session was deleted with the hermes sessions delete command, and Deleted By "
                 "Cleanup had no value on any row. When a session has no record of its own, Deleted (UTC) comes "
                 "from its turns, and a later cleanup can have set that time. Hermes 2026.7.30 left no such record"
                 " of the session deleted under it. Session ID is followed by the path of its database. Tested on "
                 "hermes_goose_old_linux_known_20261222 (Hermes 2026.7.30) and hermes_goose_linux_known_20261222 "
                 "(the same home folder after moving to 1.0.8), used in a terminal on Linux. Windows, macOS and "
                 "messaging apps such as Telegram were not tested.",
        "paths": ("*/state.db*",),
        "output_types": "standard",
        "artifact_icon": "trash-2",
        "sample_data": {
            "hermes_goose_old_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Hermes Agent 2026.7.30 | 0 rows",
            "hermes_goose_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Hermes Agent 1.0.8 | 2 rows",
        },
    },
    "hermesAgentPromptHistory": {
        "name": "Hermes Agent Prompt History",
        "description": "Prompts and slash commands given to Hermes Agent as kept in its history file and its log, "
                       "which can still hold those of deleted sessions.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads .hermes_history, which holds what was submitted at the Hermes prompt, slash commands "
                 "included, and the conversation turn lines of logs/agent.log; older copies of the log are read "
                 "too, which only a unit test covers. Time (As Stored) is the text in the file, which names no "
                 "time zone. The Python command line writes the history file through a library that uses the local"
                 " time of the computer "
                 "(https://github.com/prompt-toolkit/python-prompt-toolkit/blob/583b3412c792a5cc9f01adde603679f3824a88f3/src/prompt_toolkit/history.py#L305)"
                 ", and all times in the test had its six decimals. The newer terminal interface writes UTC with "
                 "three decimals "
                 "(https://github.com/NousResearch/hermes-agent/blob/a6a705983d77be85fa50121eb5f7768f4f6c321d/apps/shared/src/node/prompt-history.ts#L73)"
                 ", which was not tested. The log uses the local time of the computer. The computer in the test "
                 "was set to UTC. Only the log gives Platform and Session ID. It keeps a one-line preview of the "
                 "message, cut at 80 characters with three dots added "
                 "(https://github.com/NousResearch/hermes-agent/blob/a6a705983d77be85fa50121eb5f7768f4f6c321d/agent/turn_context.py#L1403-L1411)"
                 ", which can open with text Hermes added. Log lines of turns that Hermes started itself, when "
                 "they say so or open with one of its own phrases, are left out and counted in the log. A prompt "
                 "can be in both files, so it can have two rows. Prompts given on the command line with -q were in"
                 " the log only. In the test these files still held the prompts of both deleted sessions and the "
                 "undone questions. Tested on hermes_goose_old_linux_known_20261222 (Hermes 2026.7.30) and "
                 "hermes_goose_linux_known_20261222 (the same home folder after moving to 1.0.8), used in a "
                 "terminal on Linux. Windows, macOS and messaging apps such as Telegram were not tested.",
        "paths": ("*/.hermes_history", "*/logs/agent.log*"),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "clock",
        "sample_data": {
            "hermes_goose_old_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Hermes Agent 2026.7.30 | 26 rows",
            "hermes_goose_linux_known_20261222": "Ubuntu 26.04 LTS aarch64, Hermes Agent 1.0.8 | 51 rows",
        },
    },
}

import ast
import base64
import binascii
import json
import os
import re

from scripts.ilapfuncs import (artifact_processor, check_in_embedded_media, convert_unix_ts_to_utc,
                               does_column_exist_in_db, does_table_exist_in_db, get_sqlite_db_records, logfunc,
                               null_absent_columns, sqlite_databases)

# Hermes stores a message made of parts as JSON behind this mark.
_PARTS_MARK = '\x00json:'
# A compaction can join its summary to the message next to it, which then comes after this mark.
_JOINED_PREFIX = '[PRIOR CONTEXT'
_SUMMARY_PREFIXES = ('[CONTEXT COMPACTION', '[CONTEXT SUMMARY]:')
# How the messages start that Hermes itself stores under the user role, from its own list of them.
_HERMES_WRITES = (
    '[System:', '[PRIOR CONTEXT — ', '[IMPORTANT: Background', '[IMPORTANT: Shell hook wake.',
    '[Your active task list', '[Planning state preserved', '[ASYNC DELEGATION', 'Cronjob Response:',
    '[STILL IN PROGRESS', 'Continue from the compressed conversation context above. This marker exists because',
    "You've reached the maximum number of tool-calling iterations allowed. Please provide a final response",
    'Your previous turn indicated a tool call but none was included.',
    'You just executed tool calls but returned an empty response.')

_ACTIVE = 'In the conversation'
_COMPACTED = 'Replaced by compaction'
_REMOVED = 'Removed from the conversation'

_COMPACTION_COPY = 'Compaction copy'
_BRANCH_COPY = 'Branch copy'
# Rows Hermes 2026.7.30 writes in one compaction are stamped about a microsecond apart.
_ONE_WRITE = 0.0005
# Copies older versions write when they branch a session are stamped as the branch starts.
_BRANCH_START = 2

_RETIRED = 'gateway.retired_session.v1.'
_ADMISSION = 'gateway.terminal_admission.v1.'
_RESULT = 'gateway.admission.result.v1.'

_HISTORY_TIME = re.compile(r'# (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d(?:\.\d+)?)')
_LOG_TURN = re.compile(r'(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d(?:,\d+)?) .*?conversation turn: session=(\S+) model=.*? '
                       r'platform=(\S+) history=\d+ msg=([\'"].*[\'"])(?: origin=(.+))?')


def _time(value):
    return convert_unix_ts_to_utc(value) or ''


def _json(value):
    if not value:
        return None
    try:
        return json.loads(value)
    except (TypeError, ValueError) as exc:
        logfunc(f'Hermes Agent: a stored JSON value could not be read: {exc}')
        return None


def _dict(value):
    return value if isinstance(value, dict) else {}


def _records(path, table, columns, order):
    return get_sqlite_db_records(path, null_absent_columns(path, f'SELECT {columns} FROM {table} ORDER BY {order}'))


def _databases(context):
    """Hermes databases among the files found, told by their columns, since the folder can have any name."""
    return [path for path in sorted(sqlite_databases(context.get_files_found()))
            if os.path.basename(path) == 'state.db' and does_table_exist_in_db(path, 'messages')
            and does_column_exist_in_db(path, 'sessions', 'end_reason')
            and does_column_exist_in_db(path, 'messages', 'tool_call_id')]


def _decoded(content):
    """A message's text and the images held inside it as [(bytes, name)]."""
    if not isinstance(content, str) or not content.startswith(_PARTS_MARK):
        return '' if content is None else str(content), []
    parts = _json(content[len(_PARTS_MARK):])
    if isinstance(parts, str):
        return parts, []
    if not isinstance(parts, list):
        return content[len(_PARTS_MARK):], []
    texts, images = [], []
    for part in parts:
        url = _dict(part).get('image_url')
        url = url.get('url') if isinstance(url, dict) else url
        if isinstance(part, dict) and isinstance(part.get('text'), str):
            texts.append(part['text'])
        elif isinstance(url, str) and url.startswith('data:'):
            try:
                images.append((base64.b64decode(url.partition(',')[2]), 'image in the message'))
            except (binascii.Error, ValueError) as exc:
                logfunc(f'Hermes Agent: an image in a message could not be decoded: {exc}')
                texts.append('[image that could not be decoded]')
        else:
            texts.append(part if isinstance(part, str) else json.dumps(part, ensure_ascii=False))
    return '\n'.join(texts), images


def _item_text(items):
    """The text of a reply Hermes kept only as the provider's message items."""
    items = _json(items)
    return '\n'.join(part['text'] for item in (items if isinstance(items, list) else [])
                     for part in (_dict(item).get('content') or [])
                     if isinstance(part, dict) and isinstance(part.get('text'), str))


def _state(row):
    if row['active'] is None:
        return ''
    if row['active']:
        return _ACTIVE
    return _COMPACTED if row['compacted'] else _REMOVED


def _writer(message):
    row = message['row']
    text = message['text']
    if row['_compressed_summary'] or text.startswith(_SUMMARY_PREFIXES) or (
            text.startswith(_JOINED_PREFIX) and any(prefix in text for prefix in _SUMMARY_PREFIXES)):
        return 'Hermes (compaction summary)'
    if row['role'] == 'user' and text.lstrip().startswith(_HERMES_WRITES):
        return 'Hermes'
    writer = {'user': 'User', 'assistant': 'Model', 'tool': 'Tool'}.get(row['role'], row['role'] or '')
    marks = [str(row['display_kind'])] if row['display_kind'] else []
    if row['observed']:
        marks.append('observed')
    return f"{writer} ({', '.join(marks)})" if marks else writer


def _said(message):
    """What a message and its copy have in common."""
    row = message['row']
    return row['role'], message['text'], tuple(message['images']), row['tool_calls'] or '', row['tool_call_id'] or ''


def _mark_compaction_copies(messages):
    """Mark the copies older versions write when they compact a session, which carry the compaction's time."""
    times = [message['row']['timestamp'] or 0 for message in messages]
    for index, message in enumerate(messages):
        near = times[max(index - 1, 0):index] + times[index + 1:index + 2]
        if not any(abs(times[index] - other) < _ONE_WRITE for other in near):
            continue
        originals = [earlier for earlier in messages[:index]
                     if earlier['row']['compacted'] and not earlier['copy'] and _said(earlier) == _said(message)
                     and (earlier['row']['timestamp'] or 0) < times[index] - _ONE_WRITE]
        if originals:
            message['copy'] = _COMPACTION_COPY
            if len(originals) == 1:
                message['original'] = originals[0]['row']['timestamp']


def _mark_branch_copies(messages, started, parent):
    """Mark the messages a branch starts with that repeat its parent's."""
    uids = {message['row']['message_uid'] for message in parent}
    for message in messages:
        row = message['row']
        same = row['message_uid'] and row['message_uid'] in uids
        if not same and abs((row['timestamp'] or 0) - (started or 0)) > _BRANCH_START:
            return
        # The parent can go on after the branch, so only what it held by then can be what was copied.
        matches = [earlier for earlier in parent if _said(earlier) == _said(message) and (
            earlier['row']['message_uid'] == row['message_uid'] if same
            else (earlier['row']['timestamp'] or 0) < (row['timestamp'] or 0))]
        if not matches:
            return
        message['copy'] = _BRANCH_COPY
        # A branch copies what is in the conversation, so an undone message is not the one copied.
        times = {earlier['original'] or earlier['row']['timestamp'] for earlier in matches
                 if earlier['state'] != _REMOVED} or {earlier['row']['timestamp'] for earlier in matches}
        if not same and len(times) == 1:
            message['original'] = times.pop()


def _sessions(path):
    """Each session's record and its messages, with identical rows merged and copies marked."""
    sessions = {row['id']: {'row': row, 'messages': []} for row in _records(
        path, 'sessions', 'id, source, user_id, chat_id, display_name, model, model_config, parent_session_id, started_at, '
                          'ended_at, end_reason, last_activity_at, cwd, git_branch, title, archived',
        'started_at, rowid')}
    seen, merged = {}, 0
    for row in _records(path, 'messages', 'id, session_id, role, content, tool_call_id, tool_calls, '
                                          'timestamp, active, compacted, observed, display_kind, message_uid, '
                                          '_compressed_summary, codex_message_items, display_metadata', 'id'):
        text, images = _decoded(row['content'])
        withheld = _dict(_json(row['display_metadata'])).get('withheld_prompt')
        if withheld:
            text = f'{text}\n[Typed by the user: {withheld}]'
        message = {'row': row, 'text': text or _item_text(row['codex_message_items']), 'images': images,
                   'state': _state(row), 'copy': '', 'original': None}
        # From 1.0 on, compaction writes a kept message again under its own id and time.
        key = (row['session_id'], row['message_uid'], row['role'], row['timestamp'], row['content'], message['text'],
               row['tool_calls'], row['tool_call_id'])
        if row['message_uid'] and key in seen:
            merged += 1
            seen[key]['state'] = message['state']
            continue
        seen[key] = message
        sessions.setdefault(row['session_id'], {'row': None, 'messages': []})['messages'].append(message)
    if merged:
        logfunc(f'Hermes Agent: {merged} rows that repeat a message of the same session exactly were merged')
    for session in sessions.values():
        _mark_compaction_copies(session['messages'])
    for session in sessions.values():
        row = session['row']
        if row and _parent_link(row, sessions) == 'Branch' and row['parent_session_id'] in sessions:
            _mark_branch_copies(session['messages'], row['started_at'], sessions[row['parent_session_id']]['messages'])
    return sessions


def _parent_link(row, sessions):
    """How a session came from its parent, by the mark Hermes keeps in the session's model settings.

    A session that continues another inherits its marks, so a mark counts only when it names the parent.
    """
    marks = _dict(_json(row['model_config']))
    for mark, label in (('_branched_from', 'Branch'), ('_reset_from', 'Reset'), ('_delegate_from', 'Subagent')):
        if row['parent_session_id'] and marks.get(mark) == row['parent_session_id']:
            return label
    parent = sessions.get(row['parent_session_id'])
    return 'Compaction' if parent and parent['row'] and parent['row']['end_reason'] == 'compression' else ''


def _title(session):
    return (session['row']['title'] or '') if session['row'] else ''


@artifact_processor
def hermesAgentMessages(context):
    data_headers = (('Time (UTC)', 'datetime'), ('Original Time (UTC)', 'datetime'), 'Written By', 'Session Title',
                    'Message', ('Media', 'media'), 'Tools Called', 'State', 'Copy', 'Session ID')
    data_list, read = [], []
    for path in _databases(context):
        read.append(path)
        relative = context.get_relative_path(path)
        for session_id, session in _sessions(path).items():
            for message in session['messages']:
                calls = _json(message['row']['tool_calls'])
                tools = [str(_dict(_dict(call).get('function')).get('name') or 'not named')
                         for call in (calls if isinstance(calls, list) else [])]
                media = [check_in_embedded_media(path, data, name) for data, name in message['images']]
                data_list.append((_time(message['row']['timestamp']), _time(message['original']), _writer(message),
                                  _title(session), message['text'], [item for item in media if item],
                                  ', '.join(tools), message['state'], message['copy'], f'{session_id} in {relative}'))
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def hermesAgentSessions(context):
    data_headers = (('Started (UTC)', 'datetime'), ('Ended (UTC)', 'datetime'), ('Last Activity (UTC)', 'datetime'),
                    'Session Title', 'Profile', 'Source', 'Working Folder', 'Git Branch', 'Model', 'End Reason',
                    'User ID', 'Chat ID', 'Display Name', 'Archived', 'Messages', 'Parent Session', 'Parent Link',
                    'Session ID')
    data_list, read = [], []
    for path in _databases(context):
        read.append(path)
        relative = context.get_relative_path(path)
        folder = os.path.dirname(path)
        profile = os.path.basename(folder) if os.path.basename(os.path.dirname(folder)) == 'profiles' else 'default'
        sessions = _sessions(path)
        for session_id, session in sessions.items():
            row = session['row']
            if row is None:
                continue
            data_list.append((_time(row['started_at']), _time(row['ended_at']), _time(row['last_activity_at']),
                              row['title'] or '', profile, row['source'] or '', row['cwd'] or '',
                              row['git_branch'] or '', row['model'] or '', row['end_reason'] or '',
                              row['user_id'] or '', row['chat_id'] or '', row['display_name'] or '',
                              '' if row['archived'] is None else 'Yes' if row['archived'] else 'No',
                              len(session['messages']), row['parent_session_id'] or '',
                              _parent_link(row, sessions), f'{session_id} in {relative}'))
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def hermesAgentToolCalls(context):
    data_headers = (('Time (UTC)', 'datetime'), ('Result Time (UTC)', 'datetime'), 'Tool', 'Input', 'Result',
                    'Session Title', 'State', 'Session ID')
    data_list, read = [], []
    for path in _databases(context):
        read.append(path)
        relative = context.get_relative_path(path)
        for session_id, session in _sessions(path).items():
            calls, waiting = [], {}
            for message in session['messages']:
                if message['copy']:
                    continue
                # A result belongs to the last call made with its id, since a model can use an id again.
                if message['row']['role'] == 'tool' and message['row']['tool_call_id'] in waiting:
                    waiting.pop(message['row']['tool_call_id'])['result'] = message
                asked = _json(message['row']['tool_calls'])
                for call in map(_dict, asked if isinstance(asked, list) else []):
                    calls.append({'call': _dict(call.get('function')), 'message': message, 'result': None})
                    waiting.update({call[key]: calls[-1] for key in ('id', 'call_id') if call.get(key)})
            for entry in calls:
                given, message, result = entry['call'].get('arguments'), entry['message'], entry['result']
                data_list.append((_time(message['row']['timestamp']),
                                  _time(result['row']['timestamp']) if result else '', entry['call'].get('name') or '',
                                  given if isinstance(given, str) else json.dumps(given, ensure_ascii=False),
                                  result['text'] if result else '', _title(session), message['state'],
                                  f'{session_id} in {relative}'))
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def hermesAgentDeletedSessions(context):
    data_headers = (('Deleted (UTC)', 'datetime'), 'Reply Kept', 'Outcome', 'Model', 'Reply Number',
                    'Deleted By Cleanup', 'Session ID')
    data_list, read = [], []
    for path in _databases(context):
        if not does_table_exist_in_db(path, 'state_meta'):
            continue
        read.append(path)
        relative = context.get_relative_path(path)
        meta = {row['key']: row['value'] for row in _records(path, 'state_meta', 'key, value', 'rowid')
                if str(row['key']).startswith((_RETIRED, _ADMISSION, _RESULT))}
        deleted = {key[len(_RETIRED):]: _dict(_json(value)) for key, value in meta.items() if key.startswith(_RETIRED)}
        turns = {}
        for key, value in meta.items():
            if key.startswith(_ADMISSION):
                turn = _dict(_json(value))
                session_id = turn.get('target_session_id')
                if not session_id:
                    logfunc('Hermes Agent: a record of a deleted session that names no session was left out')
                    continue
                turns.setdefault(session_id, []).append((turn.get('seq') or 0, key[len(_ADMISSION):], turn))
                deleted.setdefault(session_id, {'retired_at': turn.get('retired_at')})
        for session_id, marker in deleted.items():
            replies = []
            for _seq, admission, turn in sorted(turns.get(session_id, []), key=lambda item: item[:2]):
                result = _dict(_dict(_json(meta.get(_RESULT + admission))).get('result'))
                replies.append((result.get('final_response') or '', turn.get('outcome') or '',
                                result.get('model') or ''))
            for number, (text, outcome, model) in enumerate(replies or [('', '', '')], 1):
                data_list.append((_time(marker.get('retired_at')), text, outcome, model, number if replies else '',
                                  'Yes' if marker.get('expires') else '', f'{session_id} in {relative}'))
    return data_headers, data_list, '\n'.join(read)


def _history_prompts(path):
    """The entries of a history file as (time, text). Each line of an entry starts with a plus sign."""
    stamp, lines = '', []
    with open(path, encoding='utf-8', errors='replace') as history:
        for line in history.read().split('\n') + ['']:
            line = line.removesuffix('\r')
            if line.startswith('+'):
                lines.append(line[1:])
                continue
            if lines:
                yield stamp, '\n'.join(lines)
                stamp, lines = '', []
            found = _HISTORY_TIME.fullmatch(line)
            if found:
                stamp = found.group(1)


def _log_prompts(path):
    """The turns a log records as (time, text, platform, session id), without those Hermes started itself."""
    own = 0
    with open(path, encoding='utf-8', errors='replace') as log:
        for line in log:
            found = _LOG_TURN.fullmatch(line.rstrip('\r\n'))
            if not found:
                continue
            stamp, session_id, platform, text, origin = found.groups()
            try:
                text = ast.literal_eval(text)
            except (ValueError, SyntaxError):
                pass
            if origin or str(text).startswith(_HERMES_WRITES):
                own += 1
                continue
            yield stamp, str(text), platform, session_id
    if own:
        logfunc(f'Hermes Agent: left out {own} log lines of turns Hermes started itself')


@artifact_processor
def hermesAgentPromptHistory(context):
    data_headers = ('Time (As Stored)', 'Prompt', 'Platform', 'Session ID', 'Source File')
    data_list, read = [], []
    for path in sorted(map(str, context.get_files_found())):
        name = os.path.basename(path)
        if not os.path.isfile(path):
            continue
        if name == '.hermes_history':
            rows = [(stamp, text, '', '') for stamp, text in _history_prompts(path)]
        elif name.startswith('agent.log'):
            rows = [(stamp, text, platform, session_id)
                    for stamp, text, platform, session_id in _log_prompts(path)]
        else:
            continue
        read.append(path)
        relative = context.get_relative_path(path)
        data_list.extend((*row, relative) for row in rows)
    return data_headers, data_list, '\n'.join(read)
