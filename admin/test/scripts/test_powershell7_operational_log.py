"""Pin that the PowerShell Operational artifacts also read the PowerShell 7 log.

PowerShell 7 writes 4103, 4104 and the console events to PowerShellCore%4Operational.evtx under the
PowerShellCore provider. The reader is replaced with one that returns written-out records per log, so the
test pins which log and provider each call asks for and what the rows carry. Expected values are literals.
"""
import pathlib
import sys
import unittest
from types import SimpleNamespace
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts import windowsPowerShellEvents as module  # pylint: disable=wrong-import-position

WINDOWS = 'Microsoft-Windows-PowerShell/Operational'
CORE = 'PowerShellCore/Operational'


def _record(event_id, channel, record_id, fields=None, time='2026-12-06 22:50:20+00:00', source='a.evtx'):
    values = dict(fields or {})
    return SimpleNamespace(event_id=event_id, channel=channel, source=source, record_id=record_id, time=time, level='5',
                           user_sid='S-1-5-21-1', process_id='100', computer='LAB',
                           fields=values, get=lambda name, v=values: v.get(name, ''))


RECORDS = {
    module._OPERATIONAL_LOG: [  # pylint: disable=protected-access
        _record('4104', WINDOWS, '1', {'ScriptBlockId': 'same-id', 'MessageNumber': '1', 'MessageTotal': '1',
                                       'ScriptBlockText': 'windows text', 'Path': ''}),
        _record('40961', WINDOWS, '2')],
    module._CORE_LOG: [  # pylint: disable=protected-access
        _record('4104', CORE, '1', {'ScriptBlockId': 'same-id', 'MessageNumber': '1', 'MessageTotal': '1',
                                    'ScriptBlockText': 'core text', 'Path': 'C:\\x.ps1'}),
        _record('40961', CORE, '2')],
}


def _fake_reader(calls):
    def read(_context, file_name, _label, event_ids=None, provider=None):
        calls.append((file_name, provider))
        found = [r for r in RECORDS[file_name] if event_ids is None or r.event_id in event_ids]
        return found, [file_name]
    return read


class PowerShell7LogTest(unittest.TestCase):
    def _run(self, artifact):
        calls = []
        with mock.patch.object(module, 'read_event_records', _fake_reader(calls)):
            result = artifact.__wrapped__(SimpleNamespace())
        return result, calls

    def test_script_blocks_with_one_id_in_two_logs_stay_two_rows_with_their_channel(self):
        (headers, rows, _src), calls = self._run(module.powershellScriptBlocks)
        self.assertEqual(calls, [('Microsoft-Windows-PowerShell%4Operational.evtx', 'Microsoft-Windows-PowerShell'),
                                 ('PowerShellCore%4Operational.evtx', 'PowerShellCore')])
        column = headers.index('Channel')
        text = headers.index('Script Block Text')
        self.assertEqual([(row[column], row[text]) for row in rows],
                         [(WINDOWS, 'windows text'), (CORE, 'core text')])

    def test_same_id_and_same_stored_channel_in_two_files_stay_two_rows(self):
        blank = {'ScriptBlockId': 'same-id', 'MessageNumber': '1', 'MessageTotal': '1', 'Path': ''}
        records = {
            module._OPERATIONAL_LOG: [  # pylint: disable=protected-access
                _record('4104', '', '1', dict(blank, ScriptBlockText='first file'), source='one/a.evtx'),
                _record('4104', '', '1', dict(blank, ScriptBlockText='second file'), source='two/a.evtx')],
            module._CORE_LOG: [],  # pylint: disable=protected-access
        }
        with mock.patch.dict(RECORDS, records):
            (headers, rows, _src), _calls = self._run(module.powershellScriptBlocks)
        text = headers.index('Script Block Text')
        self.assertEqual([row[text] for row in rows], ['first file', 'second file'])

    def test_same_id_and_file_with_different_stored_channels_stay_two_rows(self):
        blank = {'ScriptBlockId': 'same-id', 'MessageNumber': '1', 'MessageTotal': '1', 'Path': ''}
        records = {
            module._OPERATIONAL_LOG: [  # pylint: disable=protected-access
                _record('4104', 'X', '1', dict(blank, ScriptBlockText='channel x')),
                _record('4104', 'Y', '2', dict(blank, ScriptBlockText='channel y'))],
            module._CORE_LOG: [],  # pylint: disable=protected-access
        }
        with mock.patch.dict(RECORDS, records):
            (headers, rows, _src), _calls = self._run(module.powershellScriptBlocks)
        text = headers.index('Script Block Text')
        self.assertEqual([row[text] for row in rows], ['channel x', 'channel y'])

    def test_console_events_carry_the_channel_after_the_event_id(self):
        (headers, rows, _src), _calls = self._run(module.powershellConsoleEvents)
        self.assertEqual(headers[1:3], ('Event ID', 'Channel'))
        self.assertEqual([(row[1], row[2]) for row in rows], [('40961', WINDOWS), ('40961', CORE)])


if __name__ == '__main__':
    unittest.main()
