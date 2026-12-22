"""Chats, uploaded files and saved memories of Open WebUI, a self-hosted AI chat server, for DLEAPP.

Author: @AlexisBrignoni, Claude.
"""

__artifacts_v2__ = {
    "openWebuiMessages": {
        "name": "Open WebUI Messages",
        "description": "Messages of the AI chats kept by an Open WebUI server, both the user's prompts and the "
                       "model's replies, with the files attached to them.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads webui.db, the SQLite database Open WebUI keeps in its data folder, and the uploads folder "
                 "beside it. An installation set up to use PostgreSQL or an encrypted database is not read. "
                 "Versions before 0.13.5 keep a chat's messages in the chat's own JSON, and 0.8.0 and later also "
                 "in the chat_message table; from 0.13.5 on only the table holds them "
                 "(https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/migrations/versions/5e7a2c9d4b13_move_chat_history_to_chat_message.py#L166-L254). "
                 "All three layouts are read, one row per message, and the JSON is used where both hold a message. "
                 "Found In says where the message was. Chat: the chat as the app keeps it. Share copy only: "
                 "creating a share link stores a copy of the chat, and the copy held a message the chat no longer "
                 "has; in the test these were messages deleted after sharing. Share copy, other text: the copy's "
                 "text for a message that now reads differently in the chat. Message table only: the table held a "
                 "message that the chat's JSON did not; Open WebUI's own upgrade code says deleting a message in "
                 "the web client used to leave such rows "
                 "(https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/migrations/versions/5e7a2c9d4b13_move_chat_history_to_chat_message.py#L187). "
                 "It is also given to a message whose chat is no longer in the chat table. The last two were not "
                 "seen in the test and are covered by unit tests only. In Current Thread is No for a message "
                 "outside the branch the chat was left on: regenerating a reply, or editing a question and sending "
                 "it again, keeps the earlier one. Rows found only in the share copy or the message table also "
                 "read No. It is blank for a share copy's other text, and when the chat is gone or does not name a "
                 "current message it holds. In the test every stored time was a whole second, and on 0.14.3 a "
                 "reply was a second earlier than its question in two chats, so rows follow the order of the "
                 "conversation. One message edited with Save on 0.14.3 kept its time, and no column here marks it "
                 "as edited. Attachments names every item attached, with its kind when it is not a file or an "
                 "image, and Media shows those found in uploads or embedded in the message. User is the name and "
                 "email of the user recorded on the message, or of the chat's owner when it names none, also on "
                 "the model's replies; with login turned off, as in the test, Open WebUI uses one built-in user "
                 "and User held the same value on all 55 rows. Conversation ID is the chat id followed by the "
                 "database it came from. Tool calls, web sources and token counts are not reported. Tested on "
                 "ubuntu2604_arm64_openwebui_known_20261221, prompts typed into Open WebUI 0.7.2, 0.13.4 and "
                 "0.14.3; the model server's log held 17 chat requests, of which 14 match rows by text and within "
                 "2 seconds. The other 3 belong to a temporary chat and two deleted chats, which left no message "
                 "rows. Windows, macOS and other versions were not tested.",
        "paths": ("*/webui.db*", "*/uploads/????????-????-????-????-????????????*"),
        "output_types": "standard",
        "artifact_icon": "message-square",
        "sample_data": {
            "ubuntu2604_arm64_openwebui_known_20261221": "Ubuntu 26.04 LTS aarch64, Open WebUI 0.7.2, 0.13.4 and 0.14.3 | 55 rows",
        },
        "data_views": {"conversation": {
            "conversationDiscriminatorColumn": "Conversation ID", "conversationLabelColumn": "Chat Title",
            "directionColumn": "Role", "directionSentValue": "user", "textColumn": "Message",
            "timeColumn": "Time (UTC)", "mediaColumn": "Media"}},
    },
    "openWebuiChats": {
        "name": "Open WebUI Chats",
        "description": "AI chats kept by an Open WebUI server, with the owner, the created, updated, last read "
                       "and share copy times, and whether each was archived.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the chat table of webui.db, one row per chat, including chats with no messages. Messages "
                 "counts the chat's rows in Open WebUI Messages that read Chat or Message table only, on every "
                 "branch. Updated (UTC) also changes when a message is deleted. Last Read (UTC) is blank before "
                 "the version that added it, and the upgrade to that version fills it with the chat's updated time "
                 "(https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/migrations/versions/b7c8d9e0f1a2_add_last_read_at_to_chat.py#L27), "
                 "so a value equal to Updated (UTC) does not by itself show that the chat was opened. Creating a "
                 "chat and Mark all as read also set it, and it is blank for a chat marked unread. Shared (UTC) is "
                 "when the copy behind the chat's share link was last written. Version 0.7.2 stores that copy as a "
                 "second row in the chat table "
                 "(https://github.com/open-webui/open-webui/blob/2b26355002064228e9b671339f8f3fb9d1fafa73/backend/open_webui/models/chats.py#L507-L520), "
                 "which is not listed as a chat; 0.13.4 and 0.14.3 have a shared_chat table for it. The date does "
                 "not show that anyone opened the link. User is the owner's name and email; with login turned off, "
                 "as in the test on ubuntu2604_arm64_openwebui_known_20261221, Open WebUI uses one built-in user "
                 "and User held the same value on all 13 rows. A deleted chat had no row in the test; Open WebUI "
                 "Files can still name its id.",
        "paths": ("*/webui.db*",),
        "output_types": "standard",
        "artifact_icon": "list",
        "sample_data": {
            "ubuntu2604_arm64_openwebui_known_20261221": "Ubuntu 26.04 LTS aarch64, Open WebUI 0.7.2, 0.13.4 and 0.14.3 | 13 rows",
        },
    },
    "openWebuiFiles": {
        "name": "Open WebUI Files",
        "description": "Files uploaded to an Open WebUI server or saved by it, with the file itself and the chat it "
                       "was attached to, including files whose chat is no longer in the database.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the file table of webui.db and the uploads folder beside it, one row per file. In the test "
                 "on ubuntu2604_arm64_openwebui_known_20261221, deleting a chat on 0.14.3 left its picture, the "
                 "picture's file record and the record of the chat it was attached to, so a file can be the only "
                 "trace of a deleted chat. Chat Titles and Chat IDs come from the chat_file table; Chat Titles "
                 "reads Not in the database when the chat with that id is gone, and both are blank when no "
                 "chat_file row names the file. Found In is Uploads folder only when no file record names the "
                 "file; File Name and Size (Bytes) are then those of the file on disk, and Added (UTC), User and "
                 "the chat columns are blank. Found In held one value on all 8 rows of the test, Database and "
                 "uploads folder, and User held the same value on all 8 rows, the built-in user of a server with "
                 "login turned off. Database only means the uploads folder held no file with that id. The folder-only and database-only values "
                 "were not seen in the test and are covered by unit tests only. Added (UTC) is when the file "
                 "record was created. Open WebUI also saves files itself, such as generated images, so a row does "
                 "not by itself show that the user uploaded it. The text Open WebUI extracts from documents is not "
                 "reported.",
        "paths": ("*/webui.db*", "*/uploads/????????-????-????-????-????????????*"),
        "output_types": "standard",
        "artifact_icon": "file-text",
        "sample_data": {
            "ubuntu2604_arm64_openwebui_known_20261221": "Ubuntu 26.04 LTS aarch64, Open WebUI 0.7.2, 0.13.4 and 0.14.3 | 8 rows",
        },
    },
    "openWebuiMemories": {
        "name": "Open WebUI Memories",
        "description": "Memories an Open WebUI server keeps for a user and can give to the AI model.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-21",
        "last_update_date": "2026-12-21",
        "requirements": "none",
        "category": "AI Assistants",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the memory table of webui.db, one row per memory. Created By is the stored created_by "
                 "value. Open WebUI writes manual when a memory is added or edited in Settings "
                 "(https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/routers/memories.py#L235 "
                 "and "
                 "https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/routers/memories.py#L640) "
                 "and tool or background_review when the model adds, replaces or moves one "
                 "(https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/routers/memories.py#L280-L292). "
                 "An edit overwrites it, so it names the last writer and not always the creator. It is blank in "
                 "versions that do not record it. The one memory of the test on "
                 "ubuntu2604_arm64_openwebui_known_20261221 was added in Settings and holds manual; it was stored "
                 "although the app showed an error when it was added.",
        "paths": ("*/webui.db*",),
        "output_types": "standard",
        "artifact_icon": "bookmark",
        "sample_data": {
            "ubuntu2604_arm64_openwebui_known_20261221": "Ubuntu 26.04 LTS aarch64, Open WebUI 0.7.2, 0.13.4 and 0.14.3 | 1 row",
        },
    },
}

import base64
import binascii
import json
import os
import re

from scripts.ilapfuncs import (artifact_processor, check_in_embedded_media, check_in_media, convert_unix_ts_to_utc,
                               does_table_exist_in_db, get_sqlite_db_records, logfunc, null_absent_columns,
                               sqlite_databases)

_UUID = re.compile(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}')

# Up to 0.7.2 a share link's copy of a chat is a second chat row, owned by this prefix and the chat's id.
_SHARE_OWNER = 'shared-'

_IN_CHAT = 'Chat'
_TABLE_ONLY = 'Message table only'
_SHARE_ONLY = 'Share copy only'
_SHARE_DIFFERS = 'Share copy, other text'


def _time(value):
    return convert_unix_ts_to_utc(value) or ''


def _json(value):
    if value is None:
        return None
    try:
        return json.loads(value)
    except (TypeError, ValueError) as exc:
        logfunc(f'Open WebUI: a stored JSON value could not be read: {exc}')
        return None


def _dict(value):
    return value if isinstance(value, dict) else {}


def _records(path, table, columns, order='rowid'):
    if not does_table_exist_in_db(path, table):
        return []
    return get_sqlite_db_records(path, null_absent_columns(path, f'SELECT {columns} FROM "{table}" ORDER BY {order}'))


def _databases(context):
    """The Open WebUI databases among the files found, told by their chat table."""
    return [path for path in sorted(sqlite_databases(context.get_files_found()))
            if os.path.basename(path).startswith('webui.db') and does_table_exist_in_db(path, 'chat')]


def _uploads(context):
    """Uploaded files by the data folder they are in and the file id their name starts with."""
    found = {}
    for path in map(str, context.get_files_found()):
        folder, name = os.path.split(path)
        file_id = _UUID.match(name)
        if file_id and os.path.basename(folder) == 'uploads':
            found[os.path.dirname(folder), file_id.group()] = path
    return found


def _users(path):
    return {row['id']: f"{row['name']} ({row['email']})" for row in _records(path, 'user', 'id, name, email')}


def _json_messages(chat):
    """The messages a chat's JSON holds, by id, or None when it holds none, as from 0.13.5 on."""
    messages = _dict(chat.get('history')).get('messages')
    if isinstance(messages, dict):
        return {key: message for key, message in messages.items() if isinstance(message, dict)}
    if not isinstance(chat.get('messages'), list):
        return None
    chain, parent = {}, None
    for index, message in enumerate(chat['messages']):
        if isinstance(message, dict):
            key = str(message.get('id') or index)
            chain[key] = {**message, 'parentId': message.get('parentId') or parent}
            parent = key
    return chain


def _table_messages(path):
    """The rows of chat_message by chat and message id, in the shape the chat's JSON uses."""
    chats = {}
    for row in _records(path, 'chat_message', 'id, chat_id, user_id, role, parent_id, content, model_id, files, error, '
                                              'created_at, data', 'created_at, rowid'):
        message = {'role': row['role'], 'parentId': row['parent_id'], 'content': _json(row['content']),
                   'user_id': row['user_id'], 'model': row['model_id'], 'files': _json(row['files']),
                   'error': _json(row['error']),
                   'timestamp': row['created_at'], **_dict(_json(row['data']))}
        chats.setdefault(row['chat_id'], {})[row['id'].removeprefix(f"{row['chat_id']}-")] = message
    return chats


def _thread(messages, current):
    """The ids from the message the chat was left on back to its first one."""
    thread = set()
    while isinstance(current, str) and current in messages and current not in thread:
        thread.add(current)
        current = messages[current].get('parentId')
    return thread


def _ordered(messages):
    """The keys with each message after the one it answers. Stored times can put a reply first."""
    children = {}
    for key, (message, _found) in messages.items():
        parent = message.get('parentId')
        children.setdefault(parent if isinstance(parent, str) and parent in messages else None, []).append(key)
    order, waiting = {}, children.get(None, [])[::-1]
    while waiting:
        key = waiting.pop()
        order[key] = True
        waiting.extend(reversed(children.get(key, [])))
    return list(order) + [key for key in messages if key not in order]


def _chats(path):
    """Each chat's record, its messages as {id: (message, where it was found)} and its current thread."""
    table = _table_messages(path)
    chats, copies = {}, []
    for row in _records(path, 'chat', 'id, user_id, title, archived, created_at, updated_at, '
                                      'last_read_at, current_message_id, chat', 'created_at, rowid'):
        stored = _dict(_json(row['chat']))
        messages = _json_messages(stored)
        if str(row['user_id']).startswith(_SHARE_OWNER):
            # The copy's own rows in chat_message repeat its JSON. Open WebUI's upgrade code deletes them.
            table.pop(row['id'], None)
            copies.append((row['user_id'].removeprefix(_SHARE_OWNER), row, messages))
            continue
        rows = table.pop(row['id'], {})
        if messages is None:
            found = {key: (message, _IN_CHAT) for key, message in rows.items()}
        else:
            found = {key: (message, _IN_CHAT) for key, message in messages.items()}
            found.update({key: (message, _TABLE_ONLY) for key, message in rows.items() if key not in messages})
        current = _dict(stored.get('history')).get('currentId') or row['current_message_id']
        if not current and messages:
            current = list(messages)[-1]
        thread = _thread({key: message for key, (message, _found) in found.items()}, current)
        chats[row['id']] = {'record': row, 'title': row['title'], 'user_id': row['user_id'], 'messages': found,
                            'thread': thread, 'shared': None}
    for chat_id, rows in table.items():
        chats[chat_id] = {'record': None, 'title': None, 'user_id': None, 'thread': None, 'shared': None,
                          'messages': {key: (message, _TABLE_ONLY) for key, message in rows.items()}}
    copies += [(row['chat_id'], row, _json_messages(_dict(_json(row['chat']))))
               for row in _records(path, 'shared_chat', 'id, chat_id, user_id, title, updated_at, chat',
                                   'updated_at, rowid')]
    for chat_id, row, messages in copies:
        chat = chats.setdefault(chat_id, {'record': None, 'title': row['title'], 'user_id': None, 'thread': None,
                                          'messages': {}})
        chat['shared'] = row['updated_at']
        held = dict(chat['messages'])
        for key, message in (messages or {}).items():
            if key not in held:
                chat['messages'][key] = (message, _SHARE_ONLY)
            elif _text(held[key][0].get('content')) != _text(message.get('content')):
                chat['messages'][row['id'], key] = (message, _SHARE_DIFFERS)
    return chats


def _text(content):
    if isinstance(content, list):
        return '\n'.join(part['text'] if isinstance(part, dict) and isinstance(part.get('text'), str)
                         else json.dumps(part, ensure_ascii=False) for part in content)
    if content is None or isinstance(content, str):
        return content or ''
    return json.dumps(content, ensure_ascii=False)


def _error(error):
    while isinstance(error, dict) and len(error) == 1:
        error = next(iter(error.values()))
    return _text(error)


def _attachments(message, path, uploads):
    """The files on a message: media references for those held here, and the names of all of them."""
    media, names = [], []
    for entry in message.get('files') or []:
        if not isinstance(entry, dict):
            continue
        url = str(entry.get('url') or '')
        name = entry.get('name') or _dict(entry.get('file')).get('filename') or entry.get('title')
        kind = entry.get('type')
        if url.startswith('data:'):
            name = name or 'embedded in the message'
            try:
                media.append(check_in_embedded_media(path, base64.b64decode(url.partition(',')[2]), name))
            except (binascii.Error, ValueError) as exc:
                logfunc(f'Open WebUI: a file embedded in a message could not be decoded: {exc}')
        else:
            file_id = _UUID.search(str(entry.get('id') or '')) or _UUID.search(url)
            held = file_id and uploads.get((os.path.dirname(path), file_id.group()))
            if held:
                name = name or os.path.basename(held)
                media.append(check_in_media(held, name))
        name = str(name or url or entry.get('id') or 'not named')
        names.append(name if kind in ('file', 'image', None) else f'{name} ({kind})')
    return [item for item in media if item], ' | '.join(names)


@artifact_processor
def openWebuiMessages(context):
    data_headers = (('Time (UTC)', 'datetime'), 'Role', 'Chat Title', 'Message', ('Media', 'media'), 'Attachments',
                    'Error', 'Model', 'In Current Thread', 'Found In', 'User', 'Conversation ID')
    data_list, read = [], []
    uploads = _uploads(context)
    for path in _databases(context):
        read.append(path)
        relative = context.get_relative_path(path)
        users = _users(path)
        for chat_id, chat in _chats(path).items():
            for key in _ordered(chat['messages']):
                message, found = chat['messages'][key]
                media, names = _attachments(message, path, uploads)
                user_id = _dict(message.get('user')).get('id') or message.get('user_id') or chat['user_id']
                in_thread = 'Yes' if key in (chat['thread'] or ()) else 'No'
                if not chat['thread'] or found == _SHARE_DIFFERS:
                    in_thread = ''
                data_list.append((_time(message.get('timestamp')), message.get('role') or '', chat['title'] or '',
                                  _text(message.get('content')), media, names, _error(message.get('error')),
                                  message.get('model') or '', in_thread, found,
                                  users.get(user_id, user_id or ''), f'{chat_id} in {relative}'))
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def openWebuiChats(context):
    data_headers = (('Created (UTC)', 'datetime'), ('Updated (UTC)', 'datetime'), ('Last Read (UTC)', 'datetime'),
                    ('Shared (UTC)', 'datetime'), 'Chat Title', 'User', 'Archived', 'Messages', 'Chat ID',
                    'Source File')
    data_list, read = [], []
    for path in _databases(context):
        read.append(path)
        relative = context.get_relative_path(path)
        users = _users(path)
        for chat_id, chat in _chats(path).items():
            row = chat['record']
            if row is None:
                continue
            count = sum(found in (_IN_CHAT, _TABLE_ONLY) for _message, found in chat['messages'].values())
            data_list.append((_time(row['created_at']), _time(row['updated_at']), _time(row['last_read_at']),
                              _time(chat['shared']), row['title'] or '', users.get(row['user_id'], row['user_id']),
                              'Yes' if row['archived'] else 'No', count, chat_id, relative))
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def openWebuiFiles(context):
    data_headers = (('Added (UTC)', 'datetime'), 'File Name', ('File', 'media'), 'Size (Bytes)', 'Found In', 'User',
                    'Chat Titles', 'Chat IDs', 'Source File')
    data_list, read = [], []
    uploads, recorded = _uploads(context), {}
    for path in _databases(context):
        read.append(path)
        relative, folder = context.get_relative_path(path), os.path.dirname(path)
        users = _users(path)
        titles = {row['id']: row['title'] or '' for row in _records(path, 'chat', 'id, title')}
        links = {}
        for row in _records(path, 'chat_file', 'file_id, chat_id'):
            links.setdefault(row['file_id'], {})[row['chat_id']] = titles.get(row['chat_id'], 'Not in the database')
        for row in _records(path, 'file', 'id, user_id, filename, meta, created_at', 'created_at, rowid'):
            held = uploads.get((folder, row['id']))
            recorded.setdefault(folder, set()).add(row['id'])
            chats = links.get(row['id'], {})
            data_list.append((_time(row['created_at']), row['filename'],
                              check_in_media(held, row['filename']) if held else None,
                              _dict(_json(row['meta'])).get('size'),
                              'Database and uploads folder' if held else 'Database only',
                              users.get(row['user_id'], row['user_id']), ' | '.join(chats.values()), ' | '.join(chats),
                              relative))
        recorded.setdefault(folder, set())
    for (folder, file_id), held in sorted(uploads.items()):
        if file_id not in recorded.get(folder, {file_id}):
            name = os.path.basename(held)
            data_list.append(('', name, check_in_media(held, name), os.path.getsize(held), 'Uploads folder only', '',
                              '', '', context.get_relative_path(held)))
    return data_headers, data_list, '\n'.join(read)


@artifact_processor
def openWebuiMemories(context):
    data_headers = (('Created (UTC)', 'datetime'), ('Updated (UTC)', 'datetime'), 'Memory', 'Created By', 'User',
                    'Source File')
    data_list, read = [], []
    for path in _databases(context):
        rows = _records(path, 'memory', 'user_id, content, meta, created_at, updated_at', 'created_at, rowid')
        if not rows:
            continue
        read.append(path)
        users = _users(path)
        data_list.extend((_time(row['created_at']), _time(row['updated_at']), row['content'],
                          _dict(_json(row['meta'])).get('created_by') or '',
                          users.get(row['user_id'], row['user_id']), context.get_relative_path(path)) for row in rows)
    return data_headers, data_list, '\n'.join(read)
