"""chat.db: sent flag, error code, text kept only in attributedBody, and the number of messages of a chat.

The values are made up.
"""
import os
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts import iMessageMessages as imessage  # pylint: disable=wrong-import-position


def archive(text):
    """An NSAttributedString typedstream that holds ``text`` (shorter than 128 bytes)."""
    raw = text.encode('utf-8')
    return (b'\x04\x0bstreamtyped\x81\xe8\x03\x84\x01@\x84\x84\x84\x12NSAttributedString\x00\x84\x84\x08NSObject\x00'
            b'\x85\x92\x84\x84\x84\x08NSString\x01\x94\x84\x01+' + bytes([len(raw)]) + raw + b'\x86\x86')


SCHEMA = '''
CREATE TABLE handle (ROWID INTEGER PRIMARY KEY, id TEXT);
CREATE TABLE chat (ROWID INTEGER PRIMARY KEY, guid TEXT, chat_identifier TEXT, display_name TEXT, service_name TEXT,
    style INTEGER, is_archived INTEGER);
CREATE TABLE chat_handle_join (chat_id INTEGER, handle_id INTEGER);
CREATE TABLE chat_message_join (chat_id INTEGER, message_id INTEGER);
CREATE TABLE message (ROWID INTEGER PRIMARY KEY, guid TEXT, date INTEGER, date_read INTEGER, date_delivered INTEGER,
    is_from_me INTEGER, service TEXT, text TEXT, attributedBody BLOB, cache_has_attachments INTEGER, item_type INTEGER,
    group_action_type INTEGER, associated_message_type INTEGER, associated_message_guid TEXT, handle_id INTEGER,
    is_sent INTEGER, error INTEGER);
INSERT INTO chat VALUES (1, 'c1', 'one@example.com', '', 'iMessage', 45, 0), (2, 'c2', 'two@example.com', '', 'SMS', 45, 0),
    (3, 'c3', 'three@example.com', '', 'SMS', 45, 0);
INSERT INTO chat_message_join VALUES (1, 1), (1, 2), (1, 3), (2, 99);
'''


class MessageStatusTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, 'chat.db')
        self.execute(SCHEMA)
        database = sqlite3.connect(self.path)
        database.executemany(
            'INSERT INTO message (ROWID, guid, date, is_from_me, text, attributedBody, is_sent, error) '
            'VALUES (?, ?, ?, 1, ?, ?, ?, ?)',
            [(1, 'g1', 1, 'plain', archive('not used'), 1, 0), (2, 'g2', 2, None, archive('caf\u00e9'), 0, 22),
             (3, 'g3', 3, '', b'damaged', 1, 0)])
        database.commit()
        database.close()

    def execute(self, script):
        database = sqlite3.connect(self.path)
        database.executescript(script)
        database.close()

    def rows(self, function):
        context = mock.Mock()
        context.get_files_found.return_value = [self.path]
        context.get_relative_path.side_effect = os.path.basename
        with mock.patch.object(imessage, 'logfunc'):
            headers, rows, _ = function.__wrapped__(context)
        names = [header[0] if isinstance(header, tuple) else header for header in headers]
        self.assertTrue(all(len(row) == len(names) for row in rows))
        return [dict(zip(names, row)) for row in rows]

    def test_text_and_its_source(self):
        self.assertEqual([(row['Text'], row['Body Source']) for row in self.rows(imessage.imessageMessages)],
                         [('plain', 'text'), ('caf\u00e9', 'attributedBody'), ('', 'attributedBody only (not decoded)')])

    def test_sent_flag_and_error_code(self):
        self.assertEqual([(row['Is Sent'], row['Error Code']) for row in self.rows(imessage.imessageMessages)],
                         [('Yes', ''), ('', 22), ('Yes', '')])

    def test_emoji_and_sticker_reactions_are_named(self):
        self.execute('UPDATE message SET associated_message_type = CASE ROWID WHEN 1 THEN 2006 WHEN 2 THEN 1000 '
                     'ELSE 3006 END')
        self.assertEqual([row['Tapback'] for row in self.rows(imessage.imessageMessages)],
                         ['Emoji', 'Sticker', 'Removed Emoji'])

    def test_messages_of_a_chat_are_counted(self):
        # Chat 2 has a join row that leads to no message.
        self.assertEqual([row['Messages'] for row in self.rows(imessage.imessageChats)], [3, 0, 0])

    def test_recently_deleted_messages_are_counted_once(self):
        self.execute('CREATE TABLE chat_recoverable_message_join (chat_id INTEGER, message_id INTEGER);'
                     'INSERT INTO chat_recoverable_message_join VALUES (1, 1), (3, 2);')
        self.assertEqual([row['Messages'] for row in self.rows(imessage.imessageChats)], [3, 0, 1])


if __name__ == '__main__':
    unittest.main()
