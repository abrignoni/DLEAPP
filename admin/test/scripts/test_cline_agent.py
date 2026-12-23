"""Cline: who wrote a message, copied older tasks, tool results, sub-agents, removed sessions and prompts."""

import base64
import json
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))

from scripts.artifacts import clineAgent  # noqa: E402  pylint: disable=wrong-import-position

PNG = b'\x89PNG\r\n\x1a\nimage'
WARNING = 'Warning: this is a legacy conversation, which means tool names may have changed. Please.'


class Context:
    def __init__(self, root):
        self.root = pathlib.Path(root)

    def get_files_found(self):
        return [str(path) for path in self.root.rglob('*') if path.is_file()]

    def get_relative_path(self, path):
        return pathlib.Path(path).relative_to(self.root).as_posix()


def text(value):
    return [{'type': 'text', 'text': value}]


def prompt(value, mode='act'):
    return text(f'<user_input mode="{mode}">{value}</user_input>')


class ClineTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)
        self.read = ''

    def write(self, path, content):
        path = self.root / path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content if isinstance(content, str) else json.dumps(content), encoding='utf-8')

    def session(self, messages, home='a', session_id='s', agent='lead', name=None):
        """messages: (role, content, extra fields), stored one second apart with ids m1, m2..."""
        self.write(f'{home}/.cline/data/sessions/{session_id.partition("__")[0]}/{name or session_id}.messages.json', {
            'agent': agent, 'sessionId': session_id, 'messages': [
                {'id': f'm{number}', 'role': role, 'content': content, 'ts': number * 1000, **extra}
                for number, (role, content, extra) in enumerate(messages, 1)]})

    def task(self, records, task_id='1797995210642', home='a'):
        base = f'{home}/.config/Code/User/globalStorage/saoudrizwan.claude-dev'
        self.write(f'{base}/tasks/{task_id}/ui_messages.json', records)
        self.write(f'{base}/state/taskHistory.json', [{'id': task_id, 'ts': 1797995260976, 'task': 'first'}])

    def run_artifact(self, name):
        headers, rows, read = getattr(clineAgent, name).__wrapped__(Context(self.root))
        names = [header[0] if isinstance(header, tuple) else header for header in headers]
        for row in rows:
            self.assertEqual(len(row), len(names))
        self.read = read
        return [dict(zip(names, row)) for row in rows]

    def test_who_wrote_each_message(self):
        self.session([('user', prompt('question', 'plan'), {}), ('user', text('[SYSTEM] not complete'), {}),
                      ('assistant', [{'type': 'thinking', 'thinking': 'secret'}], {}),
                      ('user', [{'type': 'tool_result', 'tool_use_id': 'x', 'content': 'output'}], {}),
                      ('assistant', text('refused'), {'metadata': {'displayRole': 'error'}}),
                      ('user', text('summary'), {'metadata': {'kind': 'compaction_summary', 'displayRole': 'system'}}),
                      ('user', prompt('[SYSTEM] typed by a person'), {}), ('user', 'plain text', {})])
        rows = self.run_artifact('clineMessages')
        self.assertEqual([row['Written By'] for row in rows],
                         ['User', 'Cline', 'Model', 'Tool', 'Cline', 'Cline', 'User', 'User'])
        self.assertEqual((rows[0]['Message'], rows[0]['Mode']), ('question', 'plan'))
        self.assertEqual(rows[2]['Message'], '[thinking not shown]')
        self.assertEqual(rows[4]['Record Kind'], 'error')

    def test_sub_agent_prompt_is_not_a_persons(self):
        self.session([('user', text('task'), {}), ('assistant', text('done'), {})], session_id='s__agent_1',
                     agent='subagent', name='agent_1')
        self.assertEqual([row['Written By'] for row in self.run_artifact('clineMessages')],
                         ['Model (parent agent)', 'Model'])

    def test_copied_messages_lose_the_time_of_the_reopening(self):
        self.session([('user', text('<task>\nold\n</task>'), {'ts': 9000}), ('assistant', text('old answer'), {'ts': 9000}),
                      ('user', text(WARNING), {'ts': 9000}), ('user', prompt('new'), {'ts': 9000})])
        rows = self.run_artifact('clineMessages')
        self.assertEqual([row['Time (UTC)'] == '' for row in rows], [True, True, True, False])
        self.assertEqual([row['Copied From Older Task'] for row in rows], ['Yes', 'Yes', '', ''])
        self.assertEqual([row['Written By'] for row in rows], ['User or Cline', 'Model', 'Cline', 'User'])
        self.assertEqual(self.run_artifact('clineSessions')[0]['Stored As'], 'Session made from an older task')

    def test_a_late_warning_does_not_cost_real_times(self):
        self.session([('user', prompt('real'), {}), ('assistant', text('answer'), {}), ('user', text(WARNING), {})])
        rows = self.run_artifact('clineMessages')
        self.assertEqual([(row['Written By'], row['Time (UTC)'] == '', row['Copied From Older Task']) for row in rows],
                         [('User', False, ''), ('Model', False, ''), ('Cline', True, '')])

    def test_recorded_flag_marks_a_session_made_from_an_older_task(self):
        self.session([('user', prompt('after compaction'), {})])
        self.write('a/.cline/data/sessions/s/s.json', {'session_id': 's', 'metadata': {'legacyTask': True}})
        self.assertEqual(self.run_artifact('clineSessions')[0]['Stored As'], 'Session made from an older task')

    def test_a_prompt_marked_by_compaction_is_still_the_users(self):
        self.session([('user', prompt('first'), {'metadata': {'kind': 'compaction', 'displayRole': 'system'}})])
        row = self.run_artifact('clineMessages')[0]
        self.assertEqual((row['Written By'], row['Record Kind']), ('User', 'system'))

    def test_older_task(self):
        denied = "[execute_command for 'ls'] Result:\nThe user denied this operation.\n\n\n# task_progress RECOMMENDED\nx"
        self.task([{'ts': 1797995210652, 'say': 'task', 'text': 'first'}, {'ts': 2000, 'say': 'checkpoint_created'},
                   {'ts': 3000, 'say': 'api_req_started', 'text': json.dumps({'request': '<task>first</task>'})},
                   {'ts': 4000, 'say': 'text', 'text': '', 'partial': True},
                   {'ts': 5000, 'ask': 'command', 'text': 'lsREQ_APP'},
                   {'ts': 6000, 'say': 'api_req_started', 'text': json.dumps({'request': denied})},
                   {'ts': 7000, 'say': 'user_feedback', 'text': 'next', 'files': ['/w/a.txt']},
                   {'ts': 8000, 'say': 'kind_of_the_future', 'text': 'something'}])
        rows = self.run_artifact('clineMessages')
        self.assertEqual([(row['Written By'], row['Message']) for row in rows], [
            ('User', 'first'), ('Model', 'ls'),
            ('Tool', "[execute_command for 'ls'] Result:\nThe user denied this operation."),
            ('User', 'next\n[file: /w/a.txt]'), ('Cline', 'something')])
        call = self.run_artifact('clineToolCalls')[0]
        self.assertEqual((call['Tool'], call['Input']), ('command', 'ls'))
        self.assertIn('denied', call['Result'])
        self.assertEqual(call['Result Time (UTC)'].timestamp(), 6)
        session = self.run_artifact('clineSessions')[0]
        self.assertEqual((session['Started (UTC)'].timestamp(), session['Messages']), (1797995210.642, 5))

    def test_images(self):
        self.session([('user', [*prompt('look'), {'type': 'image', 'data': base64.b64encode(PNG).decode()}], {}),
                      ('user', [*prompt('bad'), {'type': 'image', 'data': 'not base64!'}], {})])
        self.task([{'ts': 1, 'say': 'task', 'text': 'look',
                    'images': ['data:image/png;base64,' + base64.b64encode(PNG).decode()]}])
        with mock.patch.object(clineAgent, 'check_in_embedded_media', return_value='ref') as check_in:
            rows = self.run_artifact('clineMessages')
        self.assertEqual([row['Media'] for row in rows], [['ref'], [], ['ref']])
        self.assertEqual([call.args[1] for call in check_in.call_args_list], [PNG, PNG])
        self.assertEqual([pathlib.Path(call.args[0]).name for call in check_in.call_args_list],
                         ['s.messages.json', 'ui_messages.json'])
        self.assertIn('could not be decoded', rows[1]['Message'])

    def test_tool_calls_join_on_the_id(self):
        use = {'type': 'tool_use', 'id': 'x', 'name': 'run_commands', 'input': {'commands': ['ls']}}
        self.session([('assistant', [use], {}),
                      ('user', [{'type': 'tool_result', 'tool_use_id': 'other', 'content': 'not this'}], {}),
                      ('user', [{'type': 'tool_result', 'tool_use_id': 'x', 'content': text('rejected'),
                                 'is_error': True}], {}), ('assistant', [{**use, 'id': 'y'}], {})])
        rows = self.run_artifact('clineToolCalls')
        self.assertEqual([(row['Result'], row['Marked As Error']) for row in rows], [('rejected', 'Yes'), ('', '')])

    def test_two_users_with_the_same_session_id_stay_apart(self):
        for home in 'ab':
            self.session([('user', prompt(f'from {home}'), {})], home=home)
        rows = self.run_artifact('clineMessages')
        self.assertEqual([(row['Message'], row['Session ID']) for row in rows],
                         [('from a', 's in a/.cline/data'), ('from b', 's in b/.cline/data')])

    def test_one_unreadable_file_does_not_cost_the_others(self):
        self.session([('user', prompt('kept'), {})])
        self.write('a/.cline/data/sessions/t/t.messages.json', '{"messages": [')
        self.assertEqual([row['Message'] for row in self.run_artifact('clineMessages')], ['kept'])

    def hub(self, events):
        path = self.root / 'a/.cline/data/db/hub-events-x.db'
        path.parent.mkdir(parents=True, exist_ok=True)
        db = sqlite3.connect(path)
        db.execute('CREATE TABLE hub_events (sequence INTEGER PRIMARY KEY, event, session_id, envelope_json, created_at)')
        db.executemany('INSERT INTO hub_events (session_id, envelope_json) VALUES (?, ?)',
                       [(session_id, json.dumps({'payload': payload})) for session_id, payload in events])
        db.commit()
        db.close()

    def test_hub_log_gives_what_the_session_files_do_not(self):
        def asked(messages, **snapshot):
            return {'payload': {'context': {'snapshot': {'messages': messages, **snapshot}}}}
        self.session([('user', prompt('kept'), {})])
        self.session([('user', text('task'), {})], session_id='s__agent_1', agent='subagent', name='agent_1')
        self.hub([('s', asked([{'id': 'm1', 'role': 'user', 'content': prompt('kept'), 'createdAt': 1000}])),
                  ('s', asked([{'id': 'm1', 'role': 'user', 'content': text('task')}], agentId='agent_1',
                              parentAgentId='agent_0')),
                  ('gone', asked([{'id': 'g1', 'role': 'user', 'content': prompt('removed'), 'createdAt': 5000}])),
                  ('gone', {'result': {'messages': [
                      {'id': 'g1', 'role': 'user', 'content': prompt('removed'), 'ts': 5001},
                      {'id': 'g2', 'role': 'assistant', 'content': text('answer'), 'ts': 6000}]}}),
                  ('gone', asked([{'id': 'g3', 'role': 'user', 'content': text('task'), 'createdAt': 7000}],
                                 agentId='agent_2', parentAgentId='agent_0'))])
        rows = self.run_artifact('clineHubLogMessages')
        self.assertEqual([(row['Written By'], row['Message'], row['Session Still Stored']) for row in rows],
                         [('User', 'removed', 'No'), ('Model', 'answer', 'No'), ('Model (parent agent)', 'task', 'No')])
        self.assertEqual(rows[0]['Time (UTC)'].timestamp(), 5.001)
        self.assertEqual([pathlib.Path(path).name for path in self.read.split('\n')],
                         ['hub-events-x.db', 'agent_1.messages.json', 's.messages.json'])

    def test_hub_log_blanks_the_times_of_copied_messages(self):
        self.hub([('gone', {'result': {'messages': [
            {'id': 'g1', 'role': 'user', 'content': text('<task>\nold\n</task>'), 'ts': 9000},
            {'id': 'g2', 'role': 'user', 'content': text(WARNING), 'ts': 9000},
            {'id': 'g3', 'role': 'user', 'content': prompt('new'), 'ts': 9000}]}})])
        rows = self.run_artifact('clineHubLogMessages')
        self.assertEqual([(row['Written By'], row['Time (UTC)'] == '') for row in rows],
                         [('User or Cline', True), ('Cline', True), ('User', False)])

    def test_a_command_left_only_in_the_hub_log_is_shown(self):
        def turn(*ids):
            return {'result': {'messages': [{'id': f'g{number}', 'role': 'assistant', 'ts': 1000 * number, 'content': [
                {'type': 'tool_use', 'id': 'x', 'name': 'run_commands', 'input': {'commands': [f'ls {number}']}}]}
                                            for number in ids]}}
        self.hub([('gone', turn(2)), ('gone', turn(1, 2))])
        self.assertEqual([row['Tool Calls'] for row in self.run_artifact('clineHubLogMessages')],
                         ['run_commands {"commands": ["ls 1"]}', 'run_commands {"commands": ["ls 2"]}'])

    def test_a_run_that_did_not_finish_is_read_from_the_hub_log(self):
        call = {'type': 'tool-call', 'toolCallId': 'x', 'toolName': 'run_commands', 'input': {'commands': ['ls']}}
        self.hub([('gone', {'payload': {'context': {'snapshot': {'messages': [
            {'id': 'g1', 'role': 'user', 'createdAt': 1000, 'content': [
                *prompt('look'), {'type': 'image', 'image': base64.b64encode(PNG).decode()}]},
            {'id': 'g2', 'role': 'assistant', 'createdAt': 2000, 'content': [{'type': 'reasoning', 'text': 'secret'}, call]},
            {'id': 'g3', 'role': 'tool', 'createdAt': 3000, 'content': [
                {'type': 'tool-result', 'toolCallId': 'x', 'toolName': 'run_commands', 'output': 'files'}]}]}}}})])
        with mock.patch.object(clineAgent, 'check_in_embedded_media', return_value='ref'):
            rows = self.run_artifact('clineHubLogMessages')
        self.assertEqual([(row['Written By'], row['Message'], row['Media'], row['Tool Calls']) for row in rows], [
            ('User', 'look', ['ref'], ''),
            ('Model', '[thinking not shown]', [], 'run_commands {"commands": ["ls"]}'), ('Tool', 'files', [], '')])

    def test_a_later_event_sets_the_text_and_keeps_the_time(self):
        self.hub([
            ('gone', {'result': {'messages': [{'id': 'g', 'role': 'user', 'ts': 1000, 'content': prompt('old')}]}}),
            ('gone', {'payload': {'context': {'snapshot': {'messages': [
                {'id': 'g', 'role': 'user', 'createdAt': 5000, 'content': prompt('new')}]}}}})])
        row = self.run_artifact('clineHubLogMessages')[0]
        self.assertEqual((row['Message'], row['Time (UTC)'].timestamp()), ('new', 1))

    def test_metadata_of_both_stores_is_used(self):
        self.session([])
        path = self.root / 'a/.cline/data/db/sessions.db'
        path.parent.mkdir(parents=True)
        db = sqlite3.connect(path)
        db.execute('CREATE TABLE sessions (session_id, started_at, metadata_json, cwd)')
        db.execute('INSERT INTO sessions VALUES (?, ?, ?, NULL)', ('s', '2023-11-14T22:13:20.000Z', '{"title": "from db"}'))
        db.commit()
        db.close()
        self.write('a/.cline/data/sessions/s/s.json', {
            'session_id': 's', 'cwd': '/w', 'metadata': {'title': 'x', 'legacyTask': True}})
        row = self.run_artifact('clineSessions')[0]
        self.assertEqual((row['Session Name'], row['Stored As'], row['Working Folder']),
                         ('from db', 'Session made from an older task', '/w'))

    def test_an_image_left_only_in_the_hub_log_is_shown(self):
        self.hub([('gone', {'result': {'messages': [{'id': 'g1', 'role': 'user', 'ts': 9000, 'content': [
            *prompt(''), {'type': 'image', 'data': base64.b64encode(PNG).decode()}]}]}})])
        with mock.patch.object(clineAgent, 'check_in_embedded_media', return_value='ref') as check_in:
            row = self.run_artifact('clineHubLogMessages')[0]
        self.assertEqual((row['Media'], check_in.call_args.args[1]), (['ref'], PNG))
        self.assertEqual(pathlib.Path(check_in.call_args.args[0]).name, 'hub-events-x.db')

    def test_sub_agent_files_without_an_id_stay_with_their_parents(self):
        for parent in 'pq':
            self.write(f'a/.cline/data/sessions/{parent}/agent_1.messages.json', {
                'agent': 'subagent', 'messages': [{'id': 'm', 'role': 'assistant', 'content': text(parent), 'ts': 1}]})
        self.assertEqual([(row['Message'], row['Session ID']) for row in self.run_artifact('clineMessages')],
                         [('p', 'p__agent_1 in a/.cline/data'), ('q', 'q__agent_1 in a/.cline/data')])

    def test_a_reply_that_quotes_the_prompt_tag_is_kept_as_stored(self):
        quoted = 'Cline writes <user_input mode="act">x</user_input>'
        self.session([('assistant', text(quoted), {})])
        row = self.run_artifact('clineMessages')[0]
        self.assertEqual((row['Message'], row['Mode'], row['Written By']), (quoted, '', 'Model'))

    def test_a_task_and_its_session_in_one_store_have_their_own_ids(self):
        self.session([('user', prompt('new'), {})], session_id='1797995210642')
        self.write('a/.cline/data/tasks/1797995210642/ui_messages.json', [
            {'ts': 1, 'say': 'task', 'text': '', 'images': ['data:image/png,no']}])
        self.assertEqual([(row['Session ID'], row['Message']) for row in self.run_artifact('clineMessages')], [
            ('1797995210642 in a/.cline/data', 'new'),
            ('1797995210642 in a/.cline/data/tasks', '[image that could not be decoded]')])

    def test_calls_without_an_id_are_not_joined(self):
        self.session([('assistant', [{'type': 'tool_use', 'name': 'run', 'input': {}}], {}),
                      ('user', [{'type': 'tool_result', 'content': 'other'}], {})])
        self.assertEqual([row['Result'] for row in self.run_artifact('clineToolCalls')], [''])

    def test_prompt_history(self):
        self.write('a/.cline/data/cache/user_input_history.jsonl', '{"prompt":"typed","ts":1797995478852}\nbroken\n')
        self.write('a/.config/Code/logs/1/window1/exthost/output_logging_1/1-Cline.log',
                   'x\n2026-12-23T03:09:24.504Z LOG [VscodeSessionHost] send() called: sessionId=s1, prompt=a, b=c\n'
                   '2026-12-23T03:09:24.617Z LOG [VscodeSessionHost] send() completed: text=answer\n')
        rows = self.run_artifact('clinePromptHistory')
        self.assertEqual([(row['Prompt'], row['Line In File'], row['Session ID']) for row in rows],
                         [('typed', 1, ''), ('a, b=c', 2, 's1')])
        self.assertEqual((rows[0]['Time (UTC)'], rows[1]['Time (UTC)'].isoformat()),
                         ('', '2026-12-23T03:09:24.504000+00:00'))


if __name__ == '__main__':
    unittest.main()
