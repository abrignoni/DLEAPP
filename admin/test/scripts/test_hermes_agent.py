"""Hermes Agent: message states, copies, compaction summaries, deleted sessions and typed prompts."""

import base64
import json
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))

from scripts.artifacts import hermesAgent  # noqa: E402  pylint: disable=wrong-import-position

MESSAGE = ('id', 'session_id', 'role', 'content', 'timestamp', 'active', 'compacted', 'tool_calls', 'tool_call_id',
           'message_uid', '_compressed_summary', 'display_kind', 'codex_message_items', 'observed', 'display_metadata')
SESSION = ('id', 'source', 'started_at', 'end_reason', 'title', 'parent_session_id', 'model_config', 'archived')
CALL = json.dumps([{'id': 'c1', 'function': {'name': 'terminal', 'arguments': '{"command": "ls"}'}}])
PNG = b'\x89PNG\r\n\x1a\nimage'


class Context:
    def __init__(self, root):
        self.root = pathlib.Path(root)

    def get_files_found(self):
        return [str(path) for path in self.root.rglob('*') if path.is_file()]

    def get_relative_path(self, path):
        return pathlib.Path(path).relative_to(self.root).as_posix()


class HermesTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)

    def store(self, messages=(), sessions=(), meta=None, folder='.hermes'):
        path = self.root / folder / 'state.db'
        path.parent.mkdir(parents=True, exist_ok=True)
        db = sqlite3.connect(path)
        db.execute(f"CREATE TABLE sessions ({', '.join(SESSION)})")
        db.execute(f"CREATE TABLE messages ({', '.join(MESSAGE)})")
        db.execute('CREATE TABLE state_meta (key TEXT, value TEXT)')
        for table, names, rows in (('sessions', SESSION, sessions), ('messages', MESSAGE, messages)):
            for row in rows:
                db.execute(f"INSERT INTO {table} VALUES ({', '.join('?' * len(names))})",
                           [row.get(name) for name in names])
        db.executemany('INSERT INTO state_meta VALUES (?, ?)',
                       [(key, json.dumps(value)) for key, value in (meta or {}).items()])
        db.commit()
        db.close()

    def run_artifact(self, name):
        headers, rows, _ = getattr(hermesAgent, name).__wrapped__(Context(self.root))
        names = [header[0] if isinstance(header, tuple) else header for header in headers]
        for row in rows:
            self.assertEqual(len(row), len(names))
        return [dict(zip(names, row)) for row in rows]

    @staticmethod
    def message(number, text, time, role='user', active=1, compacted=0, **more):
        return {'id': number, 'session_id': 's', 'role': role, 'content': text, 'timestamp': time, 'active': active,
                'compacted': compacted, **more}

    def test_a_copy_is_matched_to_the_message_compacted_not_to_an_undone_one(self):
        self.store([self.message(1, 'same', 100, active=0), self.message(2, 'other', 101, active=0),
                    self.message(3, 'same', 110, active=0, compacted=1),
                    self.message(4, 'reply', 111, 'assistant', active=0, compacted=1),
                    self.message(5, 'same', 200.0), self.message(6, 'reply', 200.000001, 'assistant'),
                    self.message(7, 'same', 300)], [{'id': 's', 'started_at': 99}])
        rows = self.run_artifact('hermesAgentMessages')
        self.assertEqual([row['State'] for row in rows], ['Removed from the conversation'] * 2 +
                         ['Replaced by compaction'] * 2 + ['In the conversation'] * 3)
        self.assertEqual([row['Copy'] for row in rows], [''] * 4 + ['Compaction copy'] * 2 + [''])
        self.assertEqual(rows[4]['Original Time (UTC)'], rows[2]['Time (UTC)'])

    def test_a_copy_with_two_possible_originals_gets_no_original_time(self):
        self.store([self.message(1, 'yes', 100, active=0, compacted=1), self.message(2, 'yes', 110, active=0, compacted=1),
                    self.message(3, 'yes', 200.0), self.message(4, 'yes', 200.000001)], [{'id': 's', 'started_at': 99}])
        rows = self.run_artifact('hermesAgentMessages')
        self.assertEqual([row['Copy'] for row in rows], ['', '', 'Compaction copy', 'Compaction copy'])
        self.assertEqual(rows[2]['Original Time (UTC)'], '')

    def test_exact_repeats_merge_and_a_summary_does_not_replace_the_prompt_it_shares_an_id_with(self):
        self.store([self.message(1, 'prompt', 100, active=0, compacted=1, message_uid='u1'),
                    self.message(2, 'kept', 101, 'assistant', active=0, compacted=1, message_uid='u2'),
                    self.message(3, '[CONTEXT COMPACTION] text\nprompt', 100, message_uid='u1', _compressed_summary=1),
                    self.message(4, 'kept', 101, 'assistant', message_uid='u2')], [{'id': 's', 'started_at': 99}])
        rows = self.run_artifact('hermesAgentMessages')
        self.assertEqual([(row['Written By'], row['State']) for row in rows],
                         [('User', 'Replaced by compaction'), ('Model', 'In the conversation'),
                          ('Hermes (compaction summary)', 'In the conversation')])

    def test_who_wrote_a_message(self):
        self.store([self.message(1, '[PRIOR CONTEXT]\nreply\n[CONTEXT COMPACTION] text', 100, 'assistant'),
                    self.message(2, '[PRIOR CONTEXT] is what I typed', 101),
                    self.message(3, 'x', 102, display_kind='hidden'), self.message(4, 'x', 103, observed=1),
                    self.message(5, '', 104, 'assistant', codex_message_items=json.dumps(
                        [{'content': [{'type': 'output_text', 'text': 'only here'}]}]))])
        rows = self.run_artifact('hermesAgentMessages')
        self.assertEqual([row['Written By'] for row in rows],
                         ['Hermes (compaction summary)', 'User', 'User (hidden)', 'User (observed)', 'Model'])
        self.assertEqual(rows[4]['Message'], 'only here')

    def test_parts_are_decoded_and_an_image_is_shown(self):
        parts = [{'type': 'text', 'text': 'look'}, {'type': 'odd', 'n': 1}, {'type': 'image_url', 'image_url': {
            'url': 'data:image/png;base64,' + base64.b64encode(PNG).decode()}}]
        self.store([self.message(1, '\x00json:' + json.dumps(parts), 100)])
        with mock.patch.object(hermesAgent, 'check_in_embedded_media', side_effect=lambda _path, data, _name: data):
            row = self.run_artifact('hermesAgentMessages')[0]
        self.assertEqual((row['Message'], row['Media']), ('look\n{"type": "odd", "n": 1}', [PNG]))

    def test_branch_copies_old_and_new(self):
        def in_branch(session, *args, **more):
            return {**self.message(*args, **more), 'session_id': session}
        branch = {'parent_session_id': 's', 'model_config': json.dumps({'_branched_from': 's'})}
        self.store([self.message(1, 'q', 100, message_uid='a'), self.message(2, 'undone', 110, active=0),
                    in_branch('old', 3, 'q', 200.002), in_branch('old', 4, 'undone', 230),
                    in_branch('new', 5, 'q', 100, message_uid='a'), in_branch('child', 6, 'q', 400)],
                   [{'id': 's', 'started_at': 99}, {'id': 'old', 'started_at': 200, **branch},
                    {'id': 'new', 'started_at': 300, **branch},
                    {'id': 'child', 'started_at': 400, **branch, 'parent_session_id': 'old'}])
        rows = {row['Session ID'].split()[0] + row['Message']: row for row in self.run_artifact('hermesAgentMessages')}
        self.assertEqual({key: row['Copy'] for key, row in rows.items() if row['Copy']},
                         {'oldq': 'Branch copy', 'newq': 'Branch copy'})
        self.assertEqual(rows['oldq']['Original Time (UTC)'], rows['sq']['Time (UTC)'])
        self.assertEqual(rows['newq']['Original Time (UTC)'], '')
        links = {row['Session ID'].split()[0]: row['Parent Link'] for row in self.run_artifact('hermesAgentSessions')}
        self.assertEqual(links, {'s': '', 'old': 'Branch', 'new': 'Branch', 'child': ''})

    def test_what_hermes_writes_as_the_user_is_not_the_users(self):
        self.store([self.message(1, '[System: Your previous response was cut off.]', 100),
                    self.message(2, '[CONTEXT SUMMARY]: older form', 101), self.message(3, 'mine', 102),
                    self.message(4, '[OUT-OF-BAND USER MESSAGE] mine too', 103),
                    self.message(5, '[Message withheld]', 104, display_metadata='{"withheld_prompt": "typed"}')])
        rows = self.run_artifact('hermesAgentMessages')
        self.assertEqual([row['Written By'] for row in rows],
                         ['Hermes', 'Hermes (compaction summary)', 'User', 'User', 'User'])
        self.assertIn('typed', rows[4]['Message'])

    def test_a_kept_message_undone_after_a_compaction_reads_removed(self):
        self.store([self.message(1, 'q', 100, active=0, compacted=1, message_uid='a'),
                    self.message(2, 'q', 100, active=0, message_uid='a')])
        self.assertEqual([row['State'] for row in self.run_artifact('hermesAgentMessages')],
                         ['Removed from the conversation'])

    def test_a_branch_copy_is_not_dated_by_an_undone_message(self):
        self.store([self.message(1, 'q', 100, active=0), self.message(2, 'q', 110), self.message(3, 'yes', 120),
                    self.message(4, 'yes', 130), {**self.message(5, 'q', 200.001), 'session_id': 'b'},
                    {**self.message(6, 'yes', 200.002), 'session_id': 'b'}],
                   [{'id': 's', 'started_at': 99}, {'id': 'b', 'started_at': 200, 'parent_session_id': 's',
                                                    'model_config': '{"_branched_from": "s"}'}])
        rows = self.run_artifact('hermesAgentMessages')
        self.assertEqual([row['Copy'] for row in rows[4:]], ['Branch copy'] * 2)
        self.assertEqual((rows[4]['Original Time (UTC)'], rows[5]['Original Time (UTC)']), (rows[1]['Time (UTC)'], ''))

    def test_a_different_image_with_the_same_words_is_not_a_copy(self):
        def picture(data):
            return '\x00json:' + json.dumps([{'type': 'text', 'text': 'look'}, {'type': 'image_url', 'image_url': {
                'url': 'data:image/png;base64,' + data}}])
        self.store([self.message(1, picture('AAAA'), 100, active=0, compacted=1), self.message(2, picture('BBBB'), 200),
                    self.message(3, 'next', 200.0001, 'assistant')])
        with mock.patch.object(hermesAgent, 'check_in_embedded_media', return_value='media'):
            rows = self.run_artifact('hermesAgentMessages')
        self.assertEqual([row['Copy'] for row in rows], ['', '', ''])

    def test_what_the_parent_says_after_the_branch_does_not_count(self):
        self.store([self.message(1, 'yes', 100), self.message(2, 'yes', 300), self.message(3, 'later', 301),
                    {**self.message(4, 'yes', 200.001), 'session_id': 'b'},
                    {**self.message(5, 'later', 200.5), 'session_id': 'b'}],
                   [{'id': 's', 'started_at': 99}, {'id': 'b', 'started_at': 200, 'parent_session_id': 's',
                                                    'model_config': '{"_branched_from": "s"}'}])
        rows = self.run_artifact('hermesAgentMessages')
        self.assertEqual([(row['Copy'], row['Original Time (UTC)']) for row in rows[3:]],
                         [('Branch copy', rows[0]['Time (UTC)']), ('', '')])

    def test_a_call_id_used_again_gets_its_own_result(self):
        self.store([self.message(1, '', 100, 'assistant', tool_calls=CALL), self.message(2, 'one', 101, 'tool', tool_call_id='c1'),
                    self.message(3, '', 102, 'assistant', tool_calls=CALL), self.message(4, 'two', 103, 'tool', tool_call_id='c1')])
        self.assertEqual([row['Result'] for row in self.run_artifact('hermesAgentToolCalls')], ['one', 'two'])

    def test_results_that_read_the_same_are_not_copies(self):
        self.store([self.message(1, 'ok', 100, 'tool', active=0, compacted=1, tool_call_id='c0'),
                    self.message(2, '', 200, 'assistant', tool_calls=CALL),
                    self.message(3, 'ok', 200.0001, 'tool', tool_call_id='c1')])
        self.assertEqual([row['Copy'] for row in self.run_artifact('hermesAgentMessages')], ['', '', ''])

    def test_tool_calls_leave_out_copies(self):
        self.store([self.message(1, '', 100, 'assistant', active=0, compacted=1, tool_calls=CALL),
                    self.message(2, 'files', 101, 'tool', active=0, compacted=1, tool_call_id='c1'),
                    self.message(3, '', 200.0, 'assistant', tool_calls=CALL),
                    self.message(4, 'files', 200.000001, 'tool', tool_call_id='c1')], [{'id': 's', 'started_at': 99}])
        rows = self.run_artifact('hermesAgentToolCalls')
        self.assertEqual([(row['Tool'], row['Input'], row['Result'], row['State']) for row in rows],
                         [('terminal', '{"command": "ls"}', 'files', 'Replaced by compaction')])

    def test_deleted_sessions(self):
        turn = {'target_session_id': 'gone', 'retired_at': 500, 'outcome': 'completed'}
        self.store(meta={'gateway.retired_session.v1.gone': {'retired_at': 500, 'own': True},
                         'gateway.retired_session.v1.swept': {'retired_at': 600, 'expires': True},
                         'gateway.terminal_admission.v1.a2': {**turn, 'seq': 2},
                         'gateway.terminal_admission.v1.a1': {**turn, 'seq': 1},
                         'gateway.terminal_admission.v1.unreadable': {'seq': 3},
                         'gateway.admission.result.v1.a1': {'result': {'final_response': 'one', 'model': 'm'}},
                         'gateway.admission.result.v1.a2': {'result': {'final_response': 'two', 'model': 'm'}},
                         'gateway.admission.result.v1.live': {'result': {'final_response': 'of a kept session'}}})
        rows = self.run_artifact('hermesAgentDeletedSessions')
        self.assertEqual([(row['Reply Kept'], row['Reply Number'], row['Deleted By Cleanup']) for row in rows],
                         [('one', 1, ''), ('two', 2, ''), ('', '', 'Yes')])

    def test_prompt_history(self):
        logs = self.root / '.hermes' / 'logs'
        logs.mkdir(parents=True)
        (self.root / '.hermes' / '.hermes_history').write_text(
            '\n# 2026-12-22 00:19:02.401973\n+first\n+# second line\n\n# 2026-12-22 00:20:00\n+/undo\n', encoding='utf-8')
        (logs / 'agent.log.1').write_text(
            "2026-12-22 00:19:02,571 INFO [s] agent.turn_context: conversation turn: session=s model=a b provider=p "
            "platform=cli history=0 msg=\"it's first\"\n2026-12-22 00:19:03,000 INFO other line\n"
            "2026-12-22 00:19:04,000 INFO x: conversation turn: session=s model=a provider=p platform=cli history=2 "
            "msg='review' origin=background_review\n", encoding='utf-8')
        rows = self.run_artifact('hermesAgentPromptHistory')
        self.assertEqual([(row['Time (As Stored)'], row['Prompt'], row['Platform'], row['Session ID']) for row in rows],
                         [('2026-12-22 00:19:02.401973', 'first\n# second line', '', ''),
                          ('2026-12-22 00:20:00', '/undo', '', ''),
                          ('2026-12-22 00:19:02,571', "it's first", 'cli', 's')])

    def test_another_state_db_is_not_read_and_profiles_are_named(self):
        other = self.root / 'other' / 'state.db'
        other.parent.mkdir()
        db = sqlite3.connect(other)
        db.execute('CREATE TABLE messages (id)')
        db.commit()
        db.close()
        self.store(sessions=[{'id': 's', 'started_at': 1}], folder='.hermes/profiles/work')
        self.assertEqual([row['Profile'] for row in self.run_artifact('hermesAgentSessions')], ['work'])


if __name__ == '__main__':
    unittest.main()
