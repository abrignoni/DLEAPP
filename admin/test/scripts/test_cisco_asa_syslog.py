"""Pin how the Cisco ASA syslog artifacts read ASA message lines."""
import gzip
import os
import pathlib
import sys
import tempfile
import unittest
from collections import Counter
from datetime import datetime, timezone
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

# pylint: disable=wrong-import-position
from scripts.artifacts import ciscoAsaSyslog as asa
# pylint: enable=wrong-import-position

WHEN = datetime(2026, 1, 2, 8, 4, 5, tzinfo=timezone.utc)
LOG = (b'2026-01-02T03:04:05-05:00 fw1 : %ASA-6-113004: AAA user authentication Successful : '
       b'server =  10.0.0.5 : user = alice\n'
       b'not an ASA line\n'
       b'\n'
       b'<166>:Jan  2 03:04:06 UTC: %ASA-session-5-111008: User \'enable_15\' executed the \'write memory\' command.\n'
       b'<166>2026-01-02T08:04:07Z fw1 : %ASA-4-722051: Group <GP> User <bob> IP <203.0.113.9> '
       b'IPv4 Address <192.168.5.10> IPv6 address <::> assigned to session\r\n')


class PrefixTest(unittest.TestCase):
    def test_an_rfc3339_time_is_read_as_utc_and_the_host_follows(self):
        self.assertEqual(asa.split_prefix('2026-01-02T03:04:05-05:00 fw1 :'), (WHEN, 'fw1'))

    def test_a_tab_after_the_time_still_separates_the_host(self):
        self.assertEqual(asa.split_prefix('2026-01-02T03:04:05-05:00\tfw1 :'), (WHEN, 'fw1'))
        self.assertEqual(asa.split_prefix('2026-01-02T03:04:05-05:00'), (WHEN, ''))

    def test_a_pri_is_dropped_before_the_time(self):
        self.assertEqual(asa.split_prefix('<166>2026-01-02T08:04:05Z fw1 :'), (WHEN, 'fw1'))

    def test_a_prefix_with_no_rfc3339_time_is_left_blank(self):
        self.assertEqual(asa.split_prefix('<166>:Jan  2 03:04:06 UTC:'), ('', ''))


class MessagesTest(unittest.TestCase):
    def test_lines_with_an_id_are_kept_with_their_line_number(self):
        counts = Counter()
        rows = asa.asa_messages(LOG, counts)
        self.assertEqual([(r[0], r[4], r[5]) for r in rows], [(1, 6, '113004'), (4, 5, '111008'), (5, 4, '722051')])
        self.assertEqual(rows[1][1], '')
        self.assertEqual(rows[1][2], '<166>:Jan  2 03:04:06 UTC:')
        self.assertFalse(rows[2][6].endswith('\r'))
        self.assertEqual(counts, {asa.NO_MESSAGE: 1, asa.NO_TIME: 1})

    def test_a_file_with_no_id_in_its_first_lines_is_not_an_asa_log(self):
        self.assertTrue(asa.is_asa_log(LOG))
        self.assertFalse(asa.is_asa_log(b'%ASA no id here\n' * 5))
        self.assertFalse(asa.is_asa_log(b'x\n' * asa._SCAN_LINES + LOG))  # pylint: disable=protected-access
        self.assertTrue(asa.is_asa_log(b'x' * (5 << 20) + b'\n' + LOG))


class FieldsTest(unittest.TestCase):
    def test_vpn_bracket_and_equals_forms(self):
        fields = asa.vpn_fields('722051', 'Group <GP> User <bob> IP <203.0.113.9> IPv4 Address <192.168.5.10> '
                                          'IPv6 address <::> assigned to session')
        self.assertEqual(fields[:3], ('GP', 'bob', '203.0.113.9'))
        self.assertEqual(fields[4:6], ('192.168.5.10', '::'))
        fields = asa.vpn_fields('113019', 'Group = GP, Username = bob, IP = 203.0.113.9, Session disconnected. '
                                          'Session Type: SSL, Duration: 0h:05m:10s, Bytes xmt: 1200, '
                                          'Bytes rcv: 3400, Reason: User Requested')
        self.assertEqual(fields[:3], ('GP', 'bob', '203.0.113.9'))
        self.assertEqual(fields[7:12], ('SSL', '0h:05m:10s', 1200, 3400, 'User Requested'))

    def test_a_disconnect_reason_is_not_replaced_by_termination_text(self):
        fields = asa.vpn_fields('113019', 'Group = GP, Username = bob, IP = 203.0.113.9, Session disconnected. '
                                          'Session Type: SSL, Duration: 0h:00m:01s, Bytes xmt: 1, Bytes rcv: 2, '
                                          'Reason: SVC closing connection: Idle Timeout')
        self.assertEqual(fields[11], 'SVC closing connection: Idle Timeout')
        fields = asa.vpn_fields('722037', 'Group <GP> User <bob> IP <203.0.113.9> SVC closing connection: '
                                          'DPD failure.')
        self.assertEqual(fields[11], 'DPD failure')

    def test_quoted_text_does_not_fill_another_message_types_columns(self):
        fields = asa.vpn_fields('113019', 'Group = GP, Username = bob, IP = 203.0.113.9, Session disconnected. '
                                          'Session Type: SSL, Duration: 0h:00m:01s, Bytes xmt: 1, Bytes rcv: 2, '
                                          'Reason: IPv4 Address <192.168.5.10> IPv6 address <::> assigned to session')
        self.assertEqual(fields[4:7], ('', '', ''))
        self.assertEqual(fields[9:11], (1, 2))

    def test_an_oversized_byte_count_is_not_read_as_a_disconnect(self):
        fields = asa.vpn_fields('113019', 'Group = GP, Username = bob, IP = 203.0.113.9, Session disconnected. '
                                          'Session Type: SSL, Duration: 0h:00m:01s, Bytes xmt: ' + '9' * 5000 +
                                          ', Bytes rcv: 2, Reason: User Requested')
        self.assertEqual(fields[9:12], ('', '', ''))

    def test_vpn_dap_line_carries_the_connection(self):
        fields = asa.vpn_fields('734001', 'DAP: User bob, Addr 203.0.113.9, Connection AnyConnect: '
                                          'The following DAP records were selected for this connection: DfltAccessPolicy')
        self.assertEqual((fields[0], fields[1], fields[2], fields[12]), ('', 'bob', '203.0.113.9', 'AnyConnect'))

    def test_a_message_with_no_session_identity_is_not_a_vpn_event(self):
        self.assertIsNone(asa.vpn_fields('302013', 'Built inbound TCP connection 1 for outside:1.2.3.4/5'))

    def test_aaa_results(self):
        self.assertEqual(asa.auth_fields('113004', 'AAA user authentication Successful : server =  10.0.0.5 : '
                                                   'user = alice'),
                         ('Successful', 'authentication', '10.0.0.5', 'alice', '', ''))
        self.assertEqual(asa.auth_fields('113015', 'AAA user authentication Rejected : reason = Invalid password : '
                                                   'local database : user = ***** : user IP = 203.0.113.9'),
                         ('Rejected', 'authentication', 'local database', '*****', '203.0.113.9',
                          'Invalid password'))
        self.assertIsNone(asa.auth_fields('113004', 'something else'))

    def test_commands(self):
        self.assertEqual(asa.command_fields('111008', "User 'enable_15' executed the 'write memory' command."),
                         ('enable_15', '', '', 'write memory'))
        self.assertEqual(asa.command_fields('111010', "User 'admin', running 'CLI' from IP 10.0.0.9, executed "
                                                      "'hostname fw1'"),
                         ('admin', 'CLI', '10.0.0.9', 'hostname fw1'))


class FakeContext:
    def __init__(self, files, root):
        self.files = files
        self.root = root

    def get_files_found(self):
        return self.files

    def get_relative_path(self, path):
        return os.path.relpath(path, self.root)


class ArtifactTest(unittest.TestCase):
    def test_a_gzipped_log_is_read_and_a_decoy_named_like_one_is_skipped(self):
        with tempfile.TemporaryDirectory() as root:
            log = os.path.join(root, 'asa.log.1.gz')
            decoy = os.path.join(root, 'casa.log')
            with gzip.open(log, 'wb') as handle:
                handle.write(LOG)
            with open(decoy, 'wb') as handle:
                handle.write(b'plain text, no message IDs\n')
            with mock.patch.object(asa, 'logfunc') as log_call:
                _headers, rows, source = asa.ciscoAsaMessages.__wrapped__(FakeContext([decoy, log], root))
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0][0], WHEN)
        self.assertEqual(rows[0][-1], 'asa.log.1.gz')
        self.assertEqual(source, log)
        self.assertIn('1 files with no ASA message ID, not read', log_call.call_args.args[0])

    def test_each_artifact_takes_its_own_messages(self):
        with tempfile.TemporaryDirectory() as root:
            log = os.path.join(root, 'asa.log')
            with open(log, 'wb') as handle:
                handle.write(LOG)
            context = FakeContext([log], root)
            with mock.patch.object(asa, 'logfunc'):
                vpn = asa.ciscoAsaVpnEvents.__wrapped__(context)[1]
                auth = asa.ciscoAsaAuthentication.__wrapped__(context)[1]
                commands = asa.ciscoAsaCommands.__wrapped__(context)[1]
        self.assertEqual([r[1] for r in vpn], ['722051'])
        self.assertEqual([r[1] for r in auth], ['113004'])
        self.assertEqual([(r[1], r[2], r[3]) for r in commands], [('111008', 'enable_15', 'write memory')])


if __name__ == '__main__':
    unittest.main()
