"""Pin how the Open WebUI artifacts read webui.db in each of its message layouts."""
import json
import os
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

# pylint: disable=wrong-import-position
from scripts.artifacts import openWebui
# pylint: enable=wrong-import-position

CHAT = 'CREATE TABLE chat (id, user_id, title, share_id, archived, created_at, updated_at, chat{})'
NEW_CHAT = ', last_read_at, current_message_id'
MESSAGE = ('CREATE TABLE chat_message (id, chat_id, user_id, role, parent_id, content, model_id, files, error, '
           'created_at{})')
START = 1797896000
FILE_ID = '11111111-2222-3333-4444-555555555555'


def utc(offset):
    return datetime.fromtimestamp(START + offset, timezone.utc)


def message(key, parent, text, offset=0, role='user', **more):
    return {'id': key, 'parentId': parent, 'role': role, 'content': text, 'timestamp': START + offset, **more}


def history(*messages, current=None):
    return {'history': {'messages': {item['id']: item for item in messages},
                        'currentId': current or messages[-1]['id']}}


class FakeContext:
    def __init__(self, root):
        self.root = root

    def get_files_found(self):
        return [os.path.join(folder, name) for folder, _folders, names in os.walk(self.root) for name in names]

    def get_relative_path(self, path):
        return os.path.relpath(path, self.root).replace(os.sep, '/')


class OpenWebuiTest(unittest.TestCase):
    def setUp(self):
        # pylint: disable-next=consider-using-with
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = folder.name
        for name, value in (('check_in_media', lambda path, name: 'media:' + name),
                            ('check_in_embedded_media', lambda path, data, name: data)):
            patch = mock.patch.object(openWebui, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        quiet = mock.patch('scripts.ilapfuncs.logfunc')
        quiet.start()
        self.addCleanup(quiet.stop)

    def store(self, chats, name='data', new=False, rows=None, data=False):
        folder = os.path.join(self.root, name)
        os.makedirs(os.path.join(folder, 'uploads'))
        db = sqlite3.connect(os.path.join(folder, 'webui.db'))
        db.execute(CHAT.format(NEW_CHAT if new else ''))
        db.execute('CREATE TABLE user (id, name, email)')
        db.execute("INSERT INTO user VALUES ('u1', 'Ann', 'ann@example.com')")
        for chat in chats:
            db.execute(f'INSERT INTO chat VALUES ({",".join("?" * len(chat))})', chat)
        if rows is not None:
            db.execute(MESSAGE.format(', data' if data else ''))
            for row in rows:
                db.execute(f'INSERT INTO chat_message VALUES ({",".join("?" * len(row))})', row)
        db.commit()
        self.addCleanup(db.close)
        return db

    @staticmethod
    def chat(key='c1', user='u1', body=None, title='Title', extra=()):
        return (key, user, title, None, 0, START, START + 9, json.dumps(body or {}), *extra)

    def run_artifact(self, name):
        headers, rows, source = getattr(openWebui, name).__wrapped__(FakeContext(self.root))
        names = [header[0] if isinstance(header, tuple) else header for header in headers]
        return [dict(zip(names, row, strict=True)) for row in rows], source

    def messages(self):
        return self.run_artifact('openWebuiMessages')[0]

    def test_json_only_branches_and_order(self):
        # The reply is stamped a second before its question, as 0.14.3 did in the known data.
        self.store([self.chat(body=history(message('q', None, 'ask', 1), message('a1', 'q', 'first', 0, 'assistant'),
                                           message('a2', 'q', 'again', 5, 'assistant', model='m')))])
        rows = self.messages()
        self.assertEqual([(row['Message'], row['In Current Thread']) for row in rows],
                         [('ask', 'Yes'), ('first', 'No'), ('again', 'Yes')])
        self.assertEqual({row['Found In'] for row in rows}, {'Chat'})
        self.assertEqual((rows[2]['Time (UTC)'], rows[2]['Model'], rows[2]['User']),
                         (utc(5), 'm', 'Ann (ann@example.com)'))

    def test_json_and_table_report_a_message_once_and_flag_a_leftover_row(self):
        rows = [('c1-q', 'c1', 'u1', 'user', None, '"ask"', None, 'null', 'null', START),
                ('c1-gone', 'c1', 'u1', 'user', 'q', '"removed"', None, 'null', 'null', START + 3)]
        self.store([self.chat(body=history(message('q', None, 'ask')))], rows=rows)
        self.assertEqual([(row['Message'], row['Found In'], row['In Current Thread']) for row in self.messages()],
                         [('ask', 'Chat', 'Yes'), ('removed', 'Message table only', 'No')])

    def test_table_only_layout_is_not_flagged_and_data_wins(self):
        rows = [('c1-q', 'c1', 'u1', 'user', None, '"ask"', None, 'null', 'null', 0, '{"content": "asked"}'),
                ('c1-a', 'c1', 'u1', 'assistant', 'q', '[{"type": "text", "text": "x"}]', 'm', 'null',
                 '{"content": {"message": "refused"}}', (START + 2) * 1000, None)]
        self.store([self.chat(body={'title': 'Title'}, extra=(START + 4, 'a'))], new=True, rows=rows, data=True)
        rows = self.messages()
        self.assertEqual([(row['Message'], row['Found In'], row['In Current Thread'], row['Time (UTC)'], row['Error'])
                          for row in rows],
                         [('asked', 'Chat', 'Yes', '', ''), ('x', 'Chat', 'Yes', utc(2), 'refused')])

    def test_old_share_copy_is_not_a_chat_and_keeps_what_the_chat_lost(self):
        kept, edited, lost = message('q', None, 'ask'), message('e', 'q', 'new'), message('d', 'e', 'deleted', 2)
        self.store([self.chat(body=history(kept, edited)),
                    self.chat('s1', 'shared-c1', history(kept, {**edited, 'content': 'old'}, lost))])
        self.assertEqual([(row['Message'], row['Found In']) for row in self.messages()],
                         [('ask', 'Chat'), ('new', 'Chat'), ('deleted', 'Share copy only'),
                          ('old', 'Share copy, other text')])
        chats, _source = self.run_artifact('openWebuiChats')
        self.assertEqual([(row['Chat ID'], row['Messages'], row['Shared (UTC)']) for row in chats],
                         [('c1', 2, utc(9))])

    def test_message_rows_of_an_old_share_copy_are_not_a_chat(self):
        body = history(message('q', None, 'ask'))
        rows = [(f'{chat}-q', chat, 'u1', 'user', None, '"ask"', None, 'null', 'null', START) for chat in ('c1', 's1')]
        self.store([self.chat(body=body), self.chat('s1', 'shared-c1', body)], rows=rows)
        self.assertEqual([(row['Message'], row['Found In']) for row in self.messages()], [('ask', 'Chat')])

    def test_current_thread_is_blank_when_the_current_message_is_unknown(self):
        self.store([self.chat(body=history(message('q', None, 'ask'), current='missing'))])
        self.assertEqual([row['In Current Thread'] for row in self.messages()], [''])

    def test_shared_chat_table_with_its_chat_gone(self):
        db = self.store([])
        db.execute('CREATE TABLE shared_chat (id, chat_id, user_id, title, chat, created_at, updated_at)')
        db.execute('INSERT INTO shared_chat VALUES (?, ?, ?, ?, ?, ?, ?)',
                   ('s1', 'c9', 'u1', 'Copy', json.dumps(history(message('q', None, 'ask'))), START, START))
        db.commit()
        rows = self.messages()
        self.assertEqual([(row['Chat Title'], row['Found In'], row['In Current Thread']) for row in rows],
                         [('Copy', 'Share copy only', '')])
        self.assertEqual(self.run_artifact('openWebuiChats')[0], [])

    def test_message_list_of_an_old_chat_becomes_a_chain(self):
        self.store([self.chat(body={'messages': [{'role': 'user', 'content': 'one'},
                                                 {'role': 'assistant', 'content': 'two'}]})])
        self.assertEqual([(row['Message'], row['In Current Thread']) for row in self.messages()],
                         [('one', 'Yes'), ('two', 'Yes')])

    def test_a_parent_loop_still_reports_every_message(self):
        self.store([self.chat(body=history(message('a', 'b', 'one'), message('b', 'a', 'two')))])
        self.assertEqual([row['Message'] for row in self.messages()], ['one', 'two'])

    def test_attachments(self):
        files = [{'type': 'file', 'id': FILE_ID, 'name': 'p.png'},
                 {'type': 'image', 'url': f'/api/v1/files/{FILE_ID}/content'},
                 {'type': 'image', 'url': 'data:image/png;base64,QUJD'},
                 {'type': 'note', 'id': 'n1', 'title': 'plan'}]
        self.store([self.chat(body=history(message('q', None, 'ask', files=files)))])
        self.store([], name='other')
        name = f'{FILE_ID}_p.png'
        for folder in ('data', 'other'):
            pathlib.Path(self.root, folder, 'uploads', name).write_bytes(folder.encode())
        row = self.messages()[0]
        self.assertEqual(row['Media'], ['media:p.png', f'media:{name}', b'ABC'])
        self.assertEqual(row['Attachments'], f'p.png | {name} | embedded in the message | plan (note)')

    def test_two_stores_with_the_same_chat_stay_apart(self):
        for name in ('one', 'two'):
            self.store([self.chat(body=history(message('q', None, name)))], name=name)
        rows, source = self.run_artifact('openWebuiMessages')
        self.assertEqual([(row['Message'], row['Conversation ID']) for row in rows],
                         [('one', 'c1 in one/webui.db'), ('two', 'c1 in two/webui.db')])
        self.assertEqual(len(source.split('\n')), 2)

    def test_files(self):
        db = self.store([self.chat()])
        db.execute('CREATE TABLE file (id, user_id, filename, meta, created_at)')
        db.execute('CREATE TABLE chat_file (file_id, chat_id)')
        lost, orphan = FILE_ID.replace('1', 'a'), FILE_ID.replace('1', 'b')
        db.executemany('INSERT INTO file VALUES (?, ?, ?, ?, ?)',
                       [(FILE_ID, 'u1', 'p.png', '{"size": 3}', START), (lost, 'u1', 'q.png', None, START + 1)])
        db.executemany('INSERT INTO chat_file VALUES (?, ?)', [(FILE_ID, 'c1'), (FILE_ID, 'gone')])
        db.commit()
        uploads = pathlib.Path(self.root, 'data', 'uploads')
        (uploads / f'{FILE_ID}_p.png').write_bytes(b'abc')
        (uploads / f'{orphan}_r.png').write_bytes(b'abcd')
        # Another program's file of the same shape, with no Open WebUI database beside its folder.
        other = pathlib.Path(self.root, 'elsewhere', 'uploads')
        other.mkdir(parents=True)
        (other / f'{orphan}_x.png').write_bytes(b'x')
        rows, _source = self.run_artifact('openWebuiFiles')
        self.assertEqual([(row['File Name'], row['Size (Bytes)'], row['Found In'], row['Chat Titles'],
                           row['Chat IDs']) for row in rows],
                         [('p.png', 3, 'Database and uploads folder', 'Title | Not in the database', 'c1 | gone'),
                          ('q.png', None, 'Database only', '', ''),
                          (f'{orphan}_r.png', 4, 'Uploads folder only', '', '')])

    def test_a_backup_beside_the_database_sees_the_same_uploads(self):
        self.store([])
        folder = pathlib.Path(self.root, 'data')
        extra = FILE_ID.replace('1', 'a')
        for name, ids in (('webui.db', [FILE_ID]), ('webui.db.bak', [FILE_ID, extra])):
            db = sqlite3.connect(folder / name)
            db.execute('CREATE TABLE IF NOT EXISTS chat (id, title)')
            db.execute('CREATE TABLE file (id, user_id, filename, meta, created_at)')
            db.executemany("INSERT INTO file VALUES (?, 'u1', 'p.png', NULL, 1)", [(key,) for key in ids])
            db.commit()
            db.close()
        for key in (FILE_ID, extra):
            (folder / 'uploads' / f'{key}_p.png').write_bytes(b'abc')
        rows, _source = self.run_artifact('openWebuiFiles')
        self.assertEqual([row['Found In'] for row in rows], ['Database and uploads folder'] * 3)

    def test_memories_with_and_without_the_meta_column(self):
        for name, column in (('new', ', meta'), ('old', '')):
            db = self.store([], name=name)
            db.execute(f'CREATE TABLE memory (user_id, content, created_at, updated_at{column})')
            db.execute(f'INSERT INTO memory VALUES (?, ?, ?, ?{", ?" if column else ""})',
                       ('u1', name, START, START + 1, *(['{"created_by": "tool"}'] if column else [])))
            db.commit()
        rows, _source = self.run_artifact('openWebuiMemories')
        self.assertEqual([(row['Memory'], row['Created By'], row['Updated (UTC)']) for row in rows],
                         [('new', 'tool', utc(1)), ('old', '', utc(1))])

    def test_a_webui_db_of_another_program_is_left_alone(self):
        folder = pathlib.Path(self.root, 'other')
        folder.mkdir()
        db = sqlite3.connect(folder / 'webui.db')
        db.execute('CREATE TABLE torrents (id)')
        db.close()
        self.assertEqual(self.run_artifact('openWebuiMessages'), ([], ''))


if __name__ == '__main__':
    unittest.main()
