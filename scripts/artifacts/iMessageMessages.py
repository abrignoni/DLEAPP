__artifacts_v2__ = {
    "imessageMessages": {
        "name": "iMessage Messages",
        "description": "Each row in chat.db's message table: composed/read/"
                       "delivered time, direction, sender, the chat it "
                       "belongs to, body text, service (iMessage vs SMS/"
                       "RCS), its sent flag and error code, whether it carries an "
                       "attachment, and tapback/reaction labels where the "
                       "message is one.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-01",
        "last_update_date": "2026-12-30",
        "requirements": "none",
        "category": "Messaging",
        "platforms": ("macOS",),
        "notes": "Rows are listed by message date, then message ROWID, then chat ROWID. "
                 "Every chat.db found is parsed, so a Mac with more than one "
                 "user account reports each account's messages, tagged by "
                 "Source File. message.date/date_read/date_delivered are Mac "
                 "Absolute Time; the converter treats values above 1e15 as "
                 "nanoseconds (macOS 10.13+) and smaller values as seconds "
                 "(macOS 10.12 and earlier), so both eras decode correctly. "
                 "Text is message.text, or the text decoded from "
                 "attributedBody where text is empty, and Body Source says "
                 "which. When attributedBody cannot be decoded Text is blank "
                 "and Body Source says so. On adams_macbookpro_macos26 111 of "
                 "247 messages had message.text empty and attributedBody "
                 "filled, and all 111 were decoded. In 3 of them the decoded "
                 "value is only the attachment placeholder character "
                 "(U+FFFC). On the 166 messages of three images that "
                 "hold both, the two texts were the same. "
                 "Is Sent is message.is_sent, shown as Yes for 1 and blank "
                 "for 0. It is blank on all 134 incoming messages of the "
                 "three images, so a blank matters only on an outgoing row. Error Code is message.error as stored, blank for 0. "
                 "What each code means is not established. The code 4 was on the 3 "
                 "outgoing messages with Is Sent blank on "
                 "adams_macbookpro_macos26. No other message on the three "
                 "images had an error code, and no other outgoing message had "
                 "Is Sent blank. The chat comes from chat_message_join only: "
                 "a message linked only through chat_recoverable_message_join "
                 "is listed with a blank Chat Identifier, though iMessage "
                 "Chat Threads counts it. None was present on the tested "
                 "images. Tapback names associated_message_type 1000, 2000 "
                 "to 2007 and 3000 to 3007 as imessage-exporter does "
                 "(https://github.com/ReagentX/imessage-exporter/blob/"
                 "4d90fc8d20a745c0a8acc1e01c0631c4bab89cb4/imessage-database/"
                 "src/tables/messages/message.rs#L1242-L1267). The types "
                 "2000, 2001, 2003, 2005 and 2006 were seen on the tested "
                 "images. "
                 "When an extraction holds the same chat.db at its own path and "
                 "again under System/Volumes/Data or System/Volumes/Update/mnt1, a record both "
                 "copies hold is reported once, with both files in Source File.",
        "paths": (
            "*/Library/Messages/chat.db*",
        ),
        "output_types": ["standard"],
        "artifact_icon": "message-circle",
        "sample_data": {
            "dleapp_imessage_bigsur": "macOS Big Sur (Josh Hickman public test "
                "image, thisisdfir), chat.db + chat.db-wal | 25 messages "
                "(24 in the committed database, 1 recoverable only with the "
                "write-ahead log applied), 1 chat, 1 handle",
            "magnet2021_macos_bigsur": "macOS 11.2.1 | 0 rows",
            "evidencelocker_macos14": "macOS 14.6.1 | 0 rows (no chat.db)",
            "mvs2026_macbookpro_macos15": "macOS 15.4 | 5 rows",
            "adams_macbookpro_macos26": "macOS 26.2 | 247 rows",
        },
        "data_views": {
            "conversation": {
                "conversationDiscriminatorColumn": "Chat Identifier",
                "conversationLabelColumn": "Chat Identifier",
                "textColumn": "Text",
                "timeColumn": "Date",
                "directionColumn": "Direction",
                "directionSentValue": "Outgoing",
                "senderColumn": "Sender",
                "extraColumns": ["Error Code"],
            }
        },
    },
    "imessageAttachments": {
        "name": "iMessage Attachments",
        "description": "Each row in chat.db's attachment table: filename, "
                       "MIME type, size and created/start time, linked back "
                       "to the message it was sent or received on. The file "
                       "itself is embedded when it is present in the "
                       "extraction.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-01",
        "last_update_date": "2026-10-12",
        "requirements": "none",
        "category": "Messaging",
        "platforms": ("macOS",),
        "notes": "Rows are listed by created_date, then attachment ROWID, then message ROWID. "
                 "created_date/start_date are Mac Absolute Time in seconds, a "
                 "different unit from the message table's dates. The stored "
                 "filename is a '~/Library/...' path; it is rewritten to a "
                 "'*/Library/...' pattern so the staged copy under the "
                 "extraction is matched and embedded. Embedding therefore "
                 "depends on the attachment files being present under "
                 "Library/Messages/Attachments, which this artifact's paths "
                 "glob picks up. "
                 "When an extraction holds the same chat.db at its own path and "
                 "again under System/Volumes/Data or System/Volumes/Update/mnt1, a record both "
                 "copies hold is reported once, with both files in Source File.",
        "paths": (
            "*/Library/Messages/chat.db*",
            "*/Library/Messages/Attachments/*",
        ),
        "output_types": ["standard"],
        "artifact_icon": "paperclip",
        "sample_data": {
            "dleapp_imessage_bigsur": "macOS Big Sur (Josh Hickman public test "
                "image, thisisdfir), chat.db + Attachments folder | 5 "
                "attachments, all 5 present and embedded from the extraction",
        },
    },
    "imessageChats": {
        "name": "iMessage Chat Threads",
        "description": "One row per chat.db chat: identifier, display "
                       "name, service, group/1:1 style, the "
                       "participant handles joined via chat_handle_join, and "
                       "how many messages the chat holds.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-01",
        "last_update_date": "2026-12-30",
        "requirements": "none",
        "category": "Messaging",
        "platforms": ("macOS",),
        "notes": "Participants are listed in chat_handle_join row order. "
                 "Messages counts the message rows that chat_message_join or "
                 "chat_recoverable_message_join (messages kept for recovery "
                 "after deletion) links to the chat. That second table is "
                 "absent on the macOS 11.2.1 images and present but empty on "
                 "the macOS 15.4 and 26.2 images, so counting from it was "
                 "not exercised on real data. A 0 shows that this chat.db "
                 "has a record of the chat and that neither table links it "
                 "to a message row still held. It "
                 "does not show whether one was ever sent or received. "
                 "Every chat.db found is parsed, tagged by Source File. "
                 "When an extraction holds the same chat.db at its own path and "
                 "again under System/Volumes/Data or System/Volumes/Update/mnt1, a record both "
                 "copies hold is reported once, with both files in Source File.",
        "paths": (
            "*/Library/Messages/chat.db*",
        ),
        "output_types": ['html', 'tsv', 'lava'],
        "artifact_icon": "users",
        "sample_data": {
            "dleapp_imessage_bigsur": "macOS Big Sur (Josh Hickman public test "
                "image, thisisdfir), chat.db | 1 chat thread, 1 participant "
                "handle",
            "magnet2021_macos_bigsur": "macOS 11.2.1 | 0 rows",
            "evidencelocker_macos14": "macOS 14.6.1 | 0 rows (no chat.db)",
            "mvs2026_macbookpro_macos15": "macOS 15.4 | 5 rows, 4 with no message",
            "adams_macbookpro_macos26": "macOS 26.2 | 15 rows",
        },
    },
    "imessageDeletedItems": {
        "name": "iMessage Deletion Tombstones",
        "description": "GUIDs recorded in chat.db's deleted_messages, "
                       "sync_deleted_chats, sync_deleted_messages and "
                       "sync_deleted_attachments tables: tombstones "
                       "Messages keeps after a chat, message or attachment "
                       "is deleted, even though the content itself is "
                       "gone.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-01",
        "last_update_date": "2026-12-07",
        "requirements": "none",
        "category": "Messaging",
        "platforms": ("macOS",),
        "notes": "All four tables were empty on the validation image (no "
                 "deletions had occurred), so only the schema, not real "
                 "tombstone data, was confirmed. Forensically these rows "
                 "matter precisely when something WAS deleted, so this is "
                 "included even though the tested sample had none. "
                 "sync_deleted_chats.timestamp is reported with the same "
                 "nanosecond Mac Absolute Time handling as the message dates, "
                 "but that unit was not independently confirmed because the "
                 "table was empty here. "
                 "When an extraction holds the same chat.db at its own path and "
                 "again under System/Volumes/Data or System/Volumes/Update/mnt1, a record both "
                 "copies hold is reported once, with both files in Source File.",
        "paths": (
            "*/Library/Messages/chat.db*",
        ),
        "output_types": ["standard"],
        "artifact_icon": "trash-2",
        "sample_data": {
            "dleapp_imessage_bigsur": "macOS Big Sur (Josh Hickman public test "
                "image, thisisdfir), chat.db | 0 rows in deleted_messages, "
                "sync_deleted_chats, sync_deleted_messages and "
                "sync_deleted_attachments (no deletions had occurred on this "
                "image; table schemas confirmed present, tombstone data was "
                "not)",
        },
    },
}

import os
from datetime import datetime, timedelta, timezone

import typedstream

from scripts.ilapfuncs import (artifact_processor, check_in_media, logfunc,
                               open_sqlite_db_readonly)
from scripts.macos_plists import fold_view_rows

# Seconds between the Unix epoch (1970-01-01) and the Mac/Cocoa epoch
# (2001-01-01).
_MAC_EPOCH = datetime(2001, 1, 1, tzinfo=timezone.utc)

# message.date and friends are nanoseconds past the Mac epoch on macOS 10.13+
# and seconds past it on 10.12 and earlier. A 2001-2100 value in seconds is
# ~0 to 3.1e9; the same instant in nanoseconds is ~1e17 to 3.1e18. 1e15 sits
# well above any plausible seconds value and well below any plausible
# nanosecond value, so it separates the two units cleanly.
_NS_THRESHOLD = 1_000_000_000_000_000


def _cocoa_to_utc(value, unit):
    """Mac Absolute Time to UTC. unit='auto' detects nanoseconds vs seconds by
    magnitude (message table, which changed units across macOS releases);
    unit='seconds' forces the seconds reading (attachment table)."""
    if not value:
        return None
    try:
        value = int(value)
    except (TypeError, ValueError):
        return None
    if unit == "auto" and abs(value) > _NS_THRESHOLD:
        value = value / 1_000_000_000
    try:
        return _MAC_EPOCH + timedelta(seconds=value)
    except (OverflowError, OSError, ValueError):
        return None


_TAPBACK_LABELS = {
    1000: "Sticker", 2006: "Emoji", 2007: "Sticker",
    3006: "Removed Emoji", 3007: "Removed Sticker",
    2000: "Loved", 2001: "Liked", 2002: "Disliked", 2003: "Laughed",
    2004: "Emphasized", 2005: "Questioned",
    3000: "Removed Loved", 3001: "Removed Liked", 3002: "Removed Disliked",
    3003: "Removed Laughed", 3004: "Removed Emphasized",
    3005: "Removed Questioned",
}


def _chat_dbs(files_found):
    """Every chat.db in the extraction (one per user account), excluding the
    -wal/-shm/-journal sidecars the glob also matches."""
    return [p for p in files_found if os.path.basename(p) == "chat.db"]


def _typedstream_text(buffer):
    """The text of an NSAttributedString typedstream archive, or None when it cannot be read."""
    try:
        value = typedstream.unarchive_from_data(bytes(buffer)).contents[0].value.value
        return value if isinstance(value, str) else None
    except Exception:  # pylint: disable=broad-exception-caught
        # The library raises several unrelated types on damaged archives.
        return None


_MESSAGES_QUERY = """
    SELECT
        m.ROWID, m.guid, m.date, m.date_read, m.date_delivered,
        m.is_from_me, m.service, m.text, m.attributedBody,
        m.cache_has_attachments, m.item_type, m.group_action_type,
        m.associated_message_type, m.associated_message_guid,
        h.id AS handle_id,
        c.chat_identifier, c.display_name, m.is_sent, m.error
    FROM message m
    LEFT JOIN handle h ON m.handle_id = h.ROWID
    LEFT JOIN chat_message_join cmj ON cmj.message_id = m.ROWID
    LEFT JOIN chat c ON c.ROWID = cmj.chat_id
    ORDER BY m.date, m.ROWID, cmj.chat_id
"""


@artifact_processor
def imessageMessages(context):
    data_headers = (
        ("Date", "datetime"), ("Date Read", "datetime"),
        ("Date Delivered", "datetime"), "Direction", "Sender",
        "Chat Identifier", "Text", "Chat Display Name", "Body Source",
        "Service", "Is Sent", "Error Code", "Has Attachment", "Tapback", "Associated Message GUID",
        "Item Type (raw)", "Group Action Type (raw)", "Message GUID",
        "Source File",
    )
    files_found = [str(f) for f in context.get_files_found()]
    sources = _chat_dbs(files_found)

    data_list = []
    read_sources = []
    for source in sources:
        database = open_sqlite_db_readonly(source)
        if database is None:
            continue
        relative_source = context.get_relative_path(source)
        rows_here = 0
        for row in database.execute(_MESSAGES_QUERY):
            (_pk, guid, date, date_read, date_delivered, is_from_me, service,
             text, attributed_body, has_attachments, item_type,
             group_action_type, assoc_type, assoc_guid, handle_id,
             chat_identifier, display_name, is_sent, error_code) = row

            display_text = text or ""
            if text:
                body_source = "text"
            elif attributed_body:
                display_text = _typedstream_text(attributed_body)
                body_source = "attributedBody"
                if display_text is None:
                    display_text = ""
                    body_source = "attributedBody only (not decoded)"
            else:
                body_source = ""

            direction = "" if is_from_me is None else ("Outgoing" if is_from_me else "Incoming")
            sender = "Local User" if is_from_me else (handle_id or "")

            data_list.append((
                _cocoa_to_utc(date, "auto"), _cocoa_to_utc(date_read, "auto"),
                _cocoa_to_utc(date_delivered, "auto"), direction, sender,
                chat_identifier or "", display_text, display_name or "",
                body_source, service or "",
                "Yes" if is_sent else "", error_code or "",
                "Yes" if has_attachments else "",
                _TAPBACK_LABELS.get(assoc_type, ""),
                assoc_guid or "",
                item_type if item_type is not None else "",
                group_action_type if group_action_type is not None else "",
                guid or "", relative_source,
            ))
            rows_here += 1
        database.close()
        if rows_here:
            read_sources.append(relative_source)

    # one record held by two volume views of the same chat.db is reported once
    data_list = fold_view_rows(data_list)
    logfunc(f"iMessage Messages: {len(data_list)} message(s) across "
            f"{len(read_sources)} chat.db file(s).")
    return data_headers, data_list, "\n".join(read_sources)


_ATTACHMENTS_QUERY = """
    SELECT
        a.ROWID, a.guid, a.filename, a.transfer_name, a.mime_type,
        a.total_bytes, a.created_date, a.start_date, a.is_sticker,
        a.transfer_state, m.guid AS message_guid
    FROM attachment a
    LEFT JOIN message_attachment_join maj ON maj.attachment_id = a.ROWID
    LEFT JOIN message m ON m.ROWID = maj.message_id
    ORDER BY a.created_date, a.ROWID, maj.message_id
"""


@artifact_processor
def imessageAttachments(context):
    data_headers = (
        ("Created", "datetime"), ("Start", "datetime"), "Filename",
        ("File", "media"), "MIME Type", "Size (bytes)", "Is Sticker",
        "Transfer State (raw)", "Attachment GUID", "Message GUID",
        "Source File",
    )
    files_found = [str(f) for f in context.get_files_found()]
    sources = _chat_dbs(files_found)

    data_list = []
    read_sources = []
    embedded = 0
    for source in sources:
        database = open_sqlite_db_readonly(source)
        if database is None:
            continue
        relative_source = context.get_relative_path(source)
        rows_here = 0
        for row in database.execute(_ATTACHMENTS_QUERY):
            (_pk, guid, filename, transfer_name, mime_type, total_bytes,
             created_date, start_date, is_sticker, transfer_state,
             message_guid) = row

            media_ref = ""
            if filename:
                # Stored as '~/Library/Messages/Attachments/...'. Rewrite the
                # leading '~' to a '*' pattern so the staged copy is matched.
                pattern = "*" + filename[1:] if filename.startswith("~") else filename
                reference = check_in_media(
                    pattern, name=transfer_name or os.path.basename(filename))
                if reference:
                    media_ref = reference
                    embedded += 1

            data_list.append((
                _cocoa_to_utc(created_date, "seconds"),
                _cocoa_to_utc(start_date, "seconds"),
                filename or "", media_ref, mime_type or "",
                total_bytes if total_bytes is not None else "",
                "Yes" if is_sticker else "",
                transfer_state if transfer_state is not None else "",
                guid or "", message_guid or "", relative_source,
            ))
            rows_here += 1
        database.close()
        if rows_here:
            read_sources.append(relative_source)

    # one record held by two volume views of the same chat.db is reported once
    data_list = fold_view_rows(data_list)
    logfunc(f"iMessage Attachments: {len(data_list)} attachment(s); "
            f"{embedded} embedded from the extraction.")
    return data_headers, data_list, "\n".join(read_sources)


_CHAT_MESSAGES = "SELECT message_id FROM {} WHERE chat_id = c.ROWID"
_CHATS_QUERY = """
    SELECT c.ROWID, c.guid, c.chat_identifier, c.display_name,
           c.service_name, c.style, c.is_archived,
           (SELECT count(*) FROM message m WHERE m.ROWID IN ({linked}))
    FROM chat c
    ORDER BY c.ROWID
"""


@artifact_processor
def imessageChats(context):
    data_headers = ("Chat Identifier", "Display Name", "Service", "Style (raw)",
                     "Archived", "Participants", ("Messages", "number"), "Chat GUID",
                     "Source File")
    files_found = [str(f) for f in context.get_files_found()]
    sources = _chat_dbs(files_found)

    data_list = []
    read_sources = []
    for source in sources:
        database = open_sqlite_db_readonly(source)
        if database is None:
            continue
        relative_source = context.get_relative_path(source)
        rows_here = 0
        tables = {name for (name,) in database.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'")}
        linked = " UNION ".join(
            _CHAT_MESSAGES.format(table)
            for table in ("chat_message_join", "chat_recoverable_message_join")
            if table in tables)
        for row in database.execute(_CHATS_QUERY.format(linked=linked)):
            (chat_pk, guid, chat_identifier, display_name, service_name, style,
             is_archived, message_count) = row
            participants = [r[0] for r in database.execute(
                "SELECT h.id FROM chat_handle_join chj "
                "JOIN handle h ON h.ROWID = chj.handle_id WHERE chj.chat_id = ? "
                "ORDER BY chj.ROWID",
                (chat_pk,))]
            data_list.append((
                chat_identifier or "", display_name or "", service_name or "",
                style if style is not None else "", "Yes" if is_archived else "",
                ", ".join(p for p in participants if p), message_count, guid or "",
                relative_source,
            ))
            rows_here += 1
        database.close()
        if rows_here:
            read_sources.append(relative_source)

    # one record held by two volume views of the same chat.db is reported once
    data_list = fold_view_rows(data_list)
    logfunc(f"iMessage Chat Threads: {len(data_list)} chat(s) across "
            f"{len(read_sources)} chat.db file(s).")
    return data_headers, data_list, "\n".join(read_sources)


_DELETED_QUERIES = (
    ("deleted_messages", "SELECT guid, NULL, NULL FROM deleted_messages"),
    ("sync_deleted_chats", "SELECT guid, recordID, timestamp FROM sync_deleted_chats"),
    ("sync_deleted_messages", "SELECT guid, recordID, NULL FROM sync_deleted_messages"),
    ("sync_deleted_attachments", "SELECT guid, recordID, NULL FROM sync_deleted_attachments"),
)


@artifact_processor
def imessageDeletedItems(context):
    data_headers = (("Timestamp", "datetime"), "Tombstone Table", "GUID",
                    "CloudKit Record ID", "Source File")
    files_found = [str(f) for f in context.get_files_found()]
    sources = _chat_dbs(files_found)

    data_list = []
    read_sources = []
    for source in sources:
        database = open_sqlite_db_readonly(source)
        if database is None:
            continue
        relative_source = context.get_relative_path(source)
        rows_here = 0
        for table_name, query in _DELETED_QUERIES:
            try:
                rows = database.execute(query).fetchall()
            except Exception as ex:  # pylint: disable=broad-exception-caught
                logfunc(f"iMessage Deletion Tombstones: could not read "
                        f"'{table_name}' in '{relative_source}': {ex}")
                continue
            for guid, record_id, timestamp in rows:
                data_list.append((
                    _cocoa_to_utc(timestamp, "auto"), table_name, guid or "",
                    record_id or "", relative_source,
                ))
                rows_here += 1
        database.close()
        if rows_here:
            read_sources.append(relative_source)

    # one record held by two volume views of the same chat.db is reported once
    data_list = fold_view_rows(data_list)
    logfunc(f"iMessage Deletion Tombstones: {len(data_list)} tombstone(s).")
    return data_headers, data_list, "\n".join(read_sources)
