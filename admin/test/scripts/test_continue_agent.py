"""Continue: message order and writers, the chat log's last message, tool calls from two stores, removed sessions."""

import base64
import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))

from scripts.artifacts import continueAgent  # noqa: E402  pylint: disable=wrong-import-position

PNG = b'\x89PNG\r\n\x1a\nimage'


class Context:
    def __init__(self, root):
        self.root = pathlib.Path(root)

    def get_files_found(self):
        return [str(path) for path in self.root.rglob('*') if path.is_file()]

    def get_relative_path(self, path):
        return pathlib.Path(path).relative_to(self.root).as_posix()


def message(role, content, **extra):
    return {'message': {'role': role, 'content': content}, **extra}


class ContinueTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)

    def write(self, path, content):
        path = self.root / path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content if isinstance(content, str) else json.dumps(content), encoding='utf-8')

    def session(self, history, session_id='s', home='a', index=True):
        self.write(f'{home}/.continue/sessions/{session_id}.json', {
            'sessionId': session_id, 'title': f'title {home}', 'workspaceDirectory': 'file:///w', 'mode': 'agent',
            'chatModelTitle': 'model', 'history': history})
        if index:
            self.write(f'{home}/.continue/sessions/sessions.json', [
                {'sessionId': session_id, 'title': 'index title', 'dateCreated': '1700000000123', 'messageCount': 1}])

    def log(self, name, *records, home='a'):
        self.write(f'{home}/.continue/dev_data/0.2.0/{name}.jsonl',
                   ''.join((record if isinstance(record, str) else json.dumps(record)) + '\n' for record in records))

    def run_artifact(self, name):
        headers, rows, _ = getattr(continueAgent, name).__wrapped__(Context(self.root))
        names = [header[0] if isinstance(header, tuple) else header for header in headers]
        for row in rows:
            self.assertEqual(len(row), len(names))
        return [dict(zip(names, row)) for row in rows]

    def test_messages_keep_their_order_and_writer(self):
        self.session([message('user', 'question', contextItems=[{'name': 'a.txt', 'content': 'x'}]),
                      message('thinking', 'secret'),
                      {'message': {'role': 'assistant', 'content': '', 'toolCalls': [{'function': {'name': 'run'}}]},
                       'conversationSummary': 'summary'},
                      message('tool', 'output'), message('system', 'rules')])
        rows = self.run_artifact('continueMessages')
        self.assertEqual([(row['Position'], row['Written By'], row['Message']) for row in rows], [
            (1, 'User', 'question'), (2, 'Model', '[thinking not shown]'), (3, 'Model', ''),
            (3, 'Model (conversation summary)', 'summary'), (4, 'Tool', 'output'), (5, 'Continue', 'rules')])
        self.assertEqual((rows[0]['Context Attached'], rows[2]['Tools Called']), ('a.txt', 'run'))

    def test_images(self):
        address = 'data:image/png;base64,' + base64.b64encode(PNG).decode()
        self.session([message('user', [{'type': 'text', 'text': 'look'}, {'type': 'imageUrl', 'imageUrl': {'url': address}},
                                       {'type': 'imageUrl', 'imageUrl': {'url': 'data:image/png;base64,no!'}}])])
        with mock.patch.object(continueAgent, 'check_in_embedded_media', return_value='ref') as check_in:
            row = self.run_artifact('continueMessages')[0]
        self.assertEqual((row['Media'], check_in.call_args.args[1]), (['ref'], PNG))
        self.assertEqual(pathlib.Path(check_in.call_args.args[0]).name, 's.json')
        self.assertEqual(row['Message'], 'look\n[image that could not be decoded]')

    def test_sessions_of_both_stores_are_listed(self):
        self.session([message('user', 'x')], session_id='file-only', index=False)
        self.write('a/.continue/sessions/sessions.json', [{'sessionId': 'index-only', 'title': 't', 'dateCreated': 'bad'}])
        rows = {row['Session ID']: row for row in self.run_artifact('continueSessions')}
        self.assertEqual(rows['file-only in a/.continue']['Found In'], 'Session file only')
        lost = rows['index-only in a/.continue']
        self.assertEqual((lost['Found In'], lost['Messages In File'], lost['Created (UTC)']), ('Index only', '', ''))

    def test_chat_log_gives_the_last_message_and_the_whole_reply(self):
        self.session([])
        self.log('chatInteraction', 'broken', {
            'timestamp': '2023-11-14T22:13:20.722Z', 'sessionId': 's', 'modelName': 'm', 'modelProvider': 'p',
            'prompt': '<system>\nrules\n\n<user>\nfirst\n\n<assistant>\nanswer\n\n<user>\ntwo\n\nparts\n\n',
            'completion': '<assistant>\nHel\n\n<assistant>\nlo\n\n'},
            {'timestamp': '2023-11-15T03:13:00.000Z', 'sessionId': 'gone', 'prompt': '<user>\nq\n\n<tool>\nout\n\n',
             'completion': ''})
        first, second = self.run_artifact('continueChatLog')
        self.assertEqual((first['Last Message Sent'], first['Last Message From'], first["Model's Reply"]),
                         ('two\n\nparts', 'User', 'Hello'))
        self.assertEqual((first['Session File Found'], first['Session Title']), ('Yes', 'title a'))
        self.assertEqual((second['Last Message From'], second['Session File Found']), ('Tool', 'No'))
        self.assertEqual(second['Session ID'], 'gone in a/.continue')

    def test_tool_calls_of_the_session_and_of_the_log(self):
        def state(call_id, status, output=None):
            return {'toolCallId': call_id, 'status': status, 'output': output,
                    'toolCall': {'function': {'name': 'run', 'arguments': '{"command": "ls"}'}}}
        self.session([message('assistant', '', toolCallStates=[
            state('1', 'done', [{'content': 'files', 'status': 'Command completed'}]), state('2', 'canceled')])])
        used = {'timestamp': '2023-11-14T22:14:20Z', 'functionName': 'run', 'toolCallArgs': '{"command": "rm"}',
                'accepted': True, 'succeeded': False, 'output': []}
        self.log('toolUsage', {**used, 'toolCallId': '1', 'toolCallArgs': '{"command": "ls"}'},
                 {**used, 'toolCallId': 'removed'})
        rows = self.run_artifact('continueToolCalls')
        self.assertEqual([(row['Status In Session'], row['Accepted In Log'], row['Succeeded In Log'], row['Output'])
                          for row in rows],
                         [('done', 'Yes', 'No', 'files\n[Command completed]'), ('canceled', '', '', ''),
                          ('', 'Yes', 'No', '')])
        self.assertEqual((rows[2]['Input'], rows[2]['Session ID']), ('{"command": "rm"}', 'not named in a/.continue'))

    def test_a_repeated_call_id_does_not_join_another_call(self):
        self.session([message('assistant', '', toolCallStates=[
            {'toolCallId': '1', 'status': 'canceled', 'toolCall': {'function': {'name': 'run', 'arguments': 'a'}}}])])
        self.log('toolUsage', {'toolCallId': '1', 'functionName': 'run', 'toolCallArgs': 'b', 'accepted': True,
                               'timestamp': '2023-11-14T22:13:20Z'})
        rows = self.run_artifact('continueToolCalls')
        self.assertEqual([(row['Input'], row['Accepted In Log']) for row in rows], [('a', ''), ('b', 'Yes')])

    def test_equal_calls_in_two_sessions_are_not_guessed_at(self):
        call = {'toolCallId': 'call_0', 'toolCall': {'function': {'name': 'run', 'arguments': 'a'}}}
        self.session([message('assistant', '', toolCallStates=[{**call, 'status': 'canceled'}])], session_id='s1')
        self.session([message('assistant', '', toolCallStates=[{**call, 'status': 'done'}])], session_id='s2')
        self.log('toolUsage', {'toolCallId': 'call_0', 'functionName': 'run', 'toolCallArgs': 'a', 'accepted': True,
                               'timestamp': '2023-11-14T22:13:20Z'})
        rows = self.run_artifact('continueToolCalls')
        self.assertEqual([(row['Status In Session'], row['Accepted In Log'], row['Session ID']) for row in rows], [
            ('canceled', '', 's1 in a/.continue'), ('done', '', 's2 in a/.continue'),
            ('', 'Yes', 'not named in a/.continue')])

    def test_calls_without_an_id_are_not_joined(self):
        self.session([message('assistant', '', toolCallStates=[
            {'status': 'done', 'toolCall': {'function': {'name': 'run', 'arguments': 'a'}}}])])
        self.log('toolUsage', {'functionName': 'run', 'toolCallArgs': 'a', 'accepted': True})
        self.assertEqual([row['Accepted In Log'] for row in self.run_artifact('continueToolCalls')], ['', 'Yes'])

    def test_an_output_that_differs_in_the_log_is_kept(self):
        self.session([message('assistant', '', toolCallStates=[
            {'toolCallId': '1', 'output': [{'content': 'short'}], 'toolCall': {'function': {'name': 'run', 'arguments': 'a'}}}])])
        self.log('toolUsage', {'toolCallId': '1', 'functionName': 'run', 'toolCallArgs': 'a', 'output': [{'content': 'long'}]})
        self.assertEqual([row['Output'] for row in self.run_artifact('continueToolCalls')],
                         ['short\n[output in the log]\nlong'])

    def test_an_empty_reply_is_empty(self):
        self.log('chatInteraction', {'sessionId': 's', 'timestamp': '2023-11-14T22:13:20Z', 'prompt': '<user>\nq\n\n',
                                     'completion': '<assistant>\n\n\n'})
        self.assertEqual(self.run_artifact('continueChatLog')[0]["Model's Reply"], '')

    def test_a_session_file_that_cannot_be_read_is_still_found(self):
        self.write('a/.continue/sessions/cut.json', '{"sessionId": "cut", "hist')
        self.log('chatInteraction', {'sessionId': 'cut', 'timestamp': '2023-11-14T22:13:20Z', 'prompt': '', 'completion': ''})
        self.assertEqual(self.run_artifact('continueChatLog')[0]['Session File Found'], 'Yes')
        row = self.run_artifact('continueSessions')[0]
        self.assertEqual((row['Found In'], row['Session ID']),
                         ('Session file only (file could not be read)', 'cut in a/.continue'))

    def test_a_store_kept_inside_another_is_its_own(self):
        self.session([message('user', 'outer')])
        self.session([message('user', 'inner')], home='a/.continue/old')
        self.assertEqual({row['Message']: row['Session ID'] for row in self.run_artifact('continueMessages')},
                         {'outer': 's in a/.continue', 'inner': 's in a/.continue/old/.continue'})

    def test_damaged_records(self):
        self.session([None, message('user', [{'type': 'imageUrl', 'imageUrl': {'url': 'data:image/png,x'}}])])
        rows = self.run_artifact('continueMessages')
        self.assertEqual([(row['Position'], row['Message']) for row in rows], [(2, '[image that could not be decoded]')])
        self.log('chatInteraction', {'sessionId': 's', 'timestamp': '2023-11-14T22:13:20', 'prompt': '', 'completion': ''})
        self.assertEqual(self.run_artifact('continueChatLog')[0]['Logged (UTC)'], '')

    def test_created_time(self):
        self.session([])
        self.assertEqual(self.run_artifact('continueSessions')[0]['Created (UTC)'].timestamp(), 1700000000.123)

    def test_two_users_with_the_same_ids_stay_apart(self):
        for home in 'ab':
            self.session([message('user', f'from {home}')], home=home)
            self.log('chatInteraction', {'sessionId': 's', 'timestamp': '2023-11-15T03:12:06Z',
                                         'prompt': f'<user>\nfrom {home}\n\n', 'completion': ''}, home=home)
        for name, column in (('continueMessages', 'Message'), ('continueChatLog', 'Last Message Sent')):
            rows = self.run_artifact(name)
            self.assertEqual([(row[column], row['Session Title'], row['Session ID']) for row in rows],
                             [('from a', 'title a', 's in a/.continue'), ('from b', 'title b', 's in b/.continue')])


if __name__ == '__main__':
    unittest.main()
