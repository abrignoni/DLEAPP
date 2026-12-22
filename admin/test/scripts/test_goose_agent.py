"""Goose: who wrote a message, compaction summaries, forks, tool calls and typed prompts."""

import base64
import fnmatch
import json
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))

from scripts.artifacts import gooseAgent  # noqa: E402  pylint: disable=wrong-import-position

PNG = b'\x89PNG\r\n\x1a\nimage'
AFTER_SUMMARY = '\n      The previous message contains a summary that was prepared because a limit was reached.'


class Context:
    def __init__(self, root):
        self.root = pathlib.Path(root)

    def get_files_found(self):
        return [str(path) for path in self.root.rglob('*') if path.is_file()]

    def get_relative_path(self, path):
        return pathlib.Path(path).relative_to(self.root).as_posix()


def text(value):
    return [{'type': 'text', 'text': value}]


class GooseTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)

    def store(self, messages, metadata=True):
        """messages: (session, role, content, metadata, message id), stored one second apart."""
        path = self.root / 'goose' / 'sessions' / 'sessions.db'
        path.parent.mkdir(parents=True)
        db = sqlite3.connect(path)
        db.execute('CREATE TABLE sessions (id, description, working_dir, created_at, updated_at)')
        db.execute('CREATE TABLE messages (id INTEGER PRIMARY KEY, session_id, role, content_json, created_timestamp'
                   + (', metadata_json, message_id)' if metadata else ')'))
        for session in dict.fromkeys(message[0] for message in messages):
            db.execute("INSERT INTO sessions VALUES (?, 'named', '/w', '2026-12-22 00:00:00', '2026-12-22 00:00:01')",
                       (session,))
        for number, (session, role, content, note, uid) in enumerate(messages, 1):
            values = [number, session, role, json.dumps(content), 1000 + number]
            values += [json.dumps(note), uid] if metadata else []
            db.execute(f"INSERT INTO messages VALUES ({', '.join('?' * len(values))})", values)
        db.commit()
        db.close()

    def run_artifact(self, name):
        headers, rows, _ = getattr(gooseAgent, name).__wrapped__(Context(self.root))
        names = [header[0] if isinstance(header, tuple) else header for header in headers]
        for row in rows:
            self.assertEqual(len(row), len(names))
        return [dict(zip(names, row)) for row in rows]

    def test_old_version_summary_is_told_by_the_message_after_it(self):
        self.store([('s', 'user', text('question'), None, None), ('s', 'assistant', text('answer'), None, None),
                    ('s', 'user', text('summary'), None, None), ('s', 'assistant', text(AFTER_SUMMARY), None, None),
                    ('s', 'user', text('next'), None, None)], metadata=False)
        rows = self.run_artifact('gooseMessages')
        self.assertEqual([row['Written By'] for row in rows],
                         ['User', 'Model', 'Model (compaction summary)', 'Goose', 'User'])
        self.assertEqual({row['Shown To User'] for row in rows}, {''})

    def test_new_version_marks(self):
        hidden = {'userVisible': False, 'agentVisible': False}
        self.store([('s', 'user', text('question'), {'userVisible': True, 'agentVisible': False}, 'a'),
                    ('s', 'user', text('<turn-context>'), {'turnContext': True}, 'b'), ('s', 'user', [], {}, 'c'),
                    ('s', 'assistant', [{'type': 'error', 'message': 'refused'}], {'userVisible': True}, 'd'),
                    ('s', 'user', text('being compacted'), hidden, 'e'),
                    ('s', 'user', text('summary'), {'compactionSummary': True, 'userVisible': False}, 'f'),
                    ('s', 'assistant', text('Your context was compacted at your request.'), hidden, 'g'),
                    ('s', 'assistant', text('Compaction complete is what you asked'), {'inference': {'m': 1}}, 'h')])
        rows = self.run_artifact('gooseMessages')
        self.assertEqual([row['Written By'] for row in rows],
                         ['User', 'Goose', 'Goose', 'Model (compaction summary)', 'Goose', 'Model'])
        self.assertEqual((rows[0]['Shown To User'], rows[0]['Sent To Model']), ('Yes', 'No'))
        self.assertEqual(rows[1]['Error'], 'refused')

    def test_a_fork_names_the_session_its_messages_came_from(self):
        call = [{'type': 'toolRequest', 'id': '1', 'toolCall': {'status': 'success', 'value': {
            'name': 'shell', 'arguments': {'command': 'ls'}}}}]
        result = [{'type': 'toolResponse', 'id': '1', 'toolResult': {'status': 'success', 'value': {
            'content': [{**text('files')[0], 'annotations': {'audience': [who]}} for who in ('assistant', 'user')]}}}]
        self.store([('s', 'assistant', call, {}, 'a'), ('s', 'user', result, {}, 'b'),
                    ('fork', 'assistant', call, {}, 'a'), ('fork', 'user', result, {}, 'b'),
                    ('fork', 'user', text('new'), {}, 'c')])
        rows = self.run_artifact('gooseMessages')
        self.assertEqual([row['Copied From Session'] for row in rows], ['', '', 's', 's', ''])
        self.assertEqual([row['Written By'] for row in rows], ['Model', 'Tool', 'Model', 'Tool', 'User'])
        self.assertEqual([(row['Tool'], row['Input'], row['Result'], row['Result Status'])
                          for row in self.run_artifact('gooseToolCalls')],
                         [('shell', '{"command": "ls"}', 'files', 'success')])

    def test_the_older_session_is_the_source_whatever_the_row_order(self):
        self.store([('s', 'user', text('later question'), {}, 'z'), ('fork', 'user', text('q'), {}, 'a'),
                    ('s', 'user', text('q'), {}, 'a')])
        self.assertEqual([(row['Session ID'].split()[0], row['Copied From Session'])
                          for row in self.run_artifact('gooseMessages')], [('s', ''), ('s', ''), ('fork', 's')])

    def test_a_notice_is_not_the_models(self):
        self.store([('s', 'assistant', [{'type': 'systemNotification', 'msg': 'cleared'}], {}, 'a')])
        row = self.run_artifact('gooseMessages')[0]
        self.assertEqual((row['Written By'], row['Message']), ('Goose', '[Goose: cleared]'))

    def test_a_call_id_used_again_gets_its_own_result(self):
        messages = []
        for answer in ('one', 'two'):
            messages += [('s', 'assistant', [{'type': 'toolRequest', 'id': '1', 'toolCall': {
                'status': 'success', 'value': {'name': 'shell', 'arguments': {}}}}], {}, f'{answer}a'),
                         ('s', 'user', [{'type': 'toolResponse', 'id': '1', 'toolResult': {
                             'status': 'success', 'value': text(answer)}}], {}, f'{answer}b')]
        self.store(messages)
        self.assertEqual([row['Result'] for row in self.run_artifact('gooseToolCalls')], ['one', 'two'])

    def test_a_reply_that_quotes_goose_does_not_make_the_prompt_a_summary(self):
        self.store([('s', 'user', text('say it'), {'userVisible': True}, 'a'),
                    ('s', 'assistant', text('The previous message contains a summary'), {'inference': {}}, 'b')])
        self.assertEqual([row['Written By'] for row in self.run_artifact('gooseMessages')], ['User', 'Model'])

    def test_a_result_with_no_id_is_not_paired_and_a_bad_time_is_kept(self):
        self.store([('s', 'assistant', [{'type': 'toolRequest', 'toolCall': {'value': {'name': 'shell'}}}], {}, 'a'),
                    ('s', 'user', [{'type': 'toolResponse', 'toolResult': {'value': text('x')}}], {}, 'b')])
        self.assertEqual(self.run_artifact('gooseToolCalls')[0]['Result'], '')
        self.assertEqual(gooseAgent._utc('2026-02-30 12:00:00'), '2026-02-30 12:00:00')  # pylint: disable=protected-access

    def test_only_gooses_own_folders_are_read(self):
        patterns = gooseAgent.__artifacts_v2__['goosePromptHistory']['paths']
        found = [path for path in (
            'root/home/x/.local/state/goose/history.txt', 'root/home/x/.config/goose/history.txt',
            'root/Users/x/AppData/Roaming/Block/goose/data/history.txt',
            'root/Users/x/AppData/Roaming/Block/goose/data/logs/cli/2026-12-22/a.log',
            'root/home/x/.local/state/goose/logs/cli/2026-12-22/a.log', 'root/home/x/.local/share/goose/projects.json',
            'root/home/mongoose/.other/history.txt', 'root/home/goose/.other/history.txt', 'root/home/goose/app/projects.json')
                 if not any(fnmatch.fnmatchcase(path, pattern) for pattern in patterns)]
        self.assertEqual(found, ['root/home/mongoose/.other/history.txt', 'root/home/goose/.other/history.txt',
                                 'root/home/goose/app/projects.json'])

    def test_only_the_copy_for_the_other_audience_is_left_out(self):
        def result(*parts):
            return gooseAgent._result_text({'value': [  # pylint: disable=protected-access
                {'type': 'text', 'text': words, **({'annotations': {'audience': [who]}} if who else {})}
                for words, who in parts]})
        self.assertEqual(result(('start', ''), ('retry', ''), ('retry', '')), 'start\nretry\nretry')
        both = [('start', 'user'), ('retry', 'user'), ('retry', 'user')]
        self.assertEqual(result(*both, *((words, 'assistant') for words, _ in both)), 'start\nretry\nretry')

    def test_an_image_is_shown_and_an_unknown_part_is_kept(self):
        self.store([('s', 'user', [{'type': 'image', 'data': base64.b64encode(PNG).decode(), 'mimeType': 'image/png'},
                                   {'type': 'later', 'data': 'AAAA', 'n': 1}], {}, 'a')])
        with mock.patch.object(gooseAgent, 'check_in_embedded_media', side_effect=lambda _path, data, _name: data):
            row = self.run_artifact('gooseMessages')[0]
        self.assertEqual((row['Media'], row['Message']), ([PNG], '{"type": "later", "data": "[4 characters]", "n": 1}'))

    def test_a_failed_tool_call(self):
        self.store([('s', 'assistant', [{'type': 'toolRequest', 'id': '1', 'toolCall': {
            'status': 'success', 'value': {'name': 'shell', 'arguments': {}}}}], {}, 'a'),
                    ('s', 'user', [{'type': 'toolResponse', 'id': '1', 'toolResult': {
                        'status': 'error', 'error': 'not allowed'}}], {}, 'b')])
        row = self.run_artifact('gooseToolCalls')[0]
        self.assertEqual((row['Result'], row['Result Status']), ('not allowed', 'error'))

    def test_session_name_falls_back_to_the_description(self):
        self.store([('s', 'user', text('q'), {}, 'a')])
        row = self.run_artifact('gooseSessions')[0]
        self.assertEqual((row['Session Name'], row['Messages'], row['Created (UTC)'].isoformat()),
                         ('named', 1, '2026-12-22T00:00:00+00:00'))

    def test_prompt_history(self):
        folder = self.root / 'goose'
        (folder / 'logs' / 'cli').mkdir(parents=True)
        (folder / 'history.txt').write_text('#V2\none\\ntwo\nC:\\\\new\n', encoding='utf-8')
        (folder / 'projects.json').write_text(json.dumps({'projects': {'/w': {
            'path': '/w', 'last_accessed': '2026-12-22T00:22:58.123588123Z', 'last_instruction': 'last',
            'last_session_id': 's'}, '/x': {'path': '/x', 'last_instruction': None}}}), encoding='utf-8')
        (folder / 'logs' / 'cli' / 'a.log').write_text(
            '{"timestamp":"2026-12-22T00:21:57.5Z","fields":{"user_message":"typed"}}\n{"fields":{}}\n',
            encoding='utf-8')
        rows = self.run_artifact('goosePromptHistory')
        self.assertEqual([(row['Prompt'], row['Line In History File'], row['Last Session ID']) for row in rows],
                         [('one\ntwo', 2, ''), ('C:\\new', 3, ''), ('typed', '', ''), ('last', '', 's')])
        self.assertEqual(rows[3]['Time (UTC)'].isoformat(), '2026-12-22T00:22:58.123588+00:00')


if __name__ == '__main__':
    unittest.main()
