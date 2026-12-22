"""Pin the RustDesk readers in scripts/artifacts/rustDesk.py.

Lines and files are written in the layouts measured on RustDesk 1.5.5 known data and in its source at that tag.
Every value is invented. The expected values are written out, never read back from the code.
"""
import fnmatch
import pathlib
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from types import SimpleNamespace

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts import rustDesk as rd  # pylint: disable=wrong-import-position

WIN = 'C/Users/ana/AppData/Roaming/RustDesk'
SERVICE = 'C/Windows/ServiceProfiles/LocalService/AppData/Roaming/RustDesk'
LINUX_LOG = 'home/bo/.local/share/logs/RustDesk'


def utc(*parts):
    return datetime(*parts, tzinfo=timezone.utc)


def line(clock, place, message, offset='-05:00'):
    return f'[2025-02-03 {clock} {offset}] INFO [{place}:12] {message}\n'


class Context:
    """The parts of the artifact context these readers use, over files written to a folder."""

    def __init__(self, root, files):
        self.root = pathlib.Path(root)
        self.found = []
        self.infos = {}
        for name, content in files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content.encode('utf-8'))
            self.found.append(str(path))
            self.infos[str(path)] = SimpleNamespace(modification_date=1738600000, source_path=name)

    def get_files_found(self):
        return self.found

    def get_relative_path(self, path):
        return str(pathlib.Path(path).relative_to(self.root))

    def get_seeker(self):
        return SimpleNamespace(file_infos=self.infos, directory=None)


def rows(function, files):
    with tempfile.TemporaryDirectory() as root:
        return function.__wrapped__(Context(root, files))[1]


class Lines(unittest.TestCase):
    def test_time_uses_the_offset_in_the_line(self):
        self.assertEqual(rd.parse_log_line(line('23:30:00.5', r'src\server\connection.rs', 'x').rstrip()),
                         (utc(2025, 2, 4, 4, 30, 0, 500000), 'connection.rs', 'x'))
        self.assertEqual(rd.parse_log_line(line('01:00:00.000001', 'src/a.rs', 'x', '+05:30').rstrip())[0],
                         utc(2025, 2, 2, 19, 30, 0, 1))

    def test_other_lines(self):
        for text in ('', 'text', '[2025-02-30 01:00:00.0 -05:00] INFO [a.rs:1] x'):
            self.assertIsNone(rd.parse_log_line(text))

    def test_rust_text(self):
        self.assertEqual(rd.rust_text(r'a\"b\\c\u{e9}'), 'a"b\\cé')

    def test_device_id(self):
        self.assertEqual(rd.device_id('123456789'), '123456789')
        self.assertEqual(rd.device_id('base64_MTkyLjAuMi41OjIxMTE4'), '192.0.2.5:21118')
        self.assertEqual(rd.device_id('base64_!'), 'base64_!')

    def test_profile(self):
        self.assertEqual(rd.profile_of(WIN + '/log/a.log'), 'ana')
        self.assertEqual(rd.profile_of(SERVICE + '/log/server/a.log'), 'LocalService')
        self.assertEqual(rd.profile_of(LINUX_LOG + '/a.log'), 'bo')
        self.assertEqual(rd.profile_of('home/users/.config/rustdesk/RustDesk.toml'), 'users')
        self.assertEqual(rd.profile_of('home/home/.config/rustdesk/RustDesk.toml'), 'home')
        self.assertEqual(rd.profile_of('root/.config/rustdesk/RustDesk.toml'), 'root')
        self.assertEqual(rd.profile_of('C/Users/ana/old/Users/bo/AppData/Roaming/RustDesk/log/a.log'), 'bo')
        self.assertEqual(rd.profile_of('private/var/root/Library/Logs/RustDesk/a.log'), 'root')


class Incoming(unittest.TestCase):
    def test_pairs_across_rotation_and_reuse(self):
        place = 'src/server/connection.rs'
        old = (line('01:00:00.0', place, '#1001 Connection opened from 192.0.2.5:4000.')
               + line('01:00:09.0', place, '#1002 Connection opened from 192.0.2.6:4000.'))
        new = (line('01:01:00.0', place, '#1001 Connection closed: Peer close')
               + line('02:00:00.0', place, '#1002 Connection opened from 192.0.2.7:4000.')
               + line('02:00:05.0', place, '#1002 Connection closed: connection manager')
               + line('03:00:00.0', place, '#1003 Connection closed: Timeout'))
        found = rows(rd.rustDeskIncoming, {SERVICE + '/log/server/RustDesk_rCURRENT.log': new,
                                           SERVICE + '/log/server/RustDesk_r2025-02-03_01-00-30.log': old})
        self.assertEqual(found, [
            (utc(2025, 2, 3, 6, 0), utc(2025, 2, 3, 6, 1), '192.0.2.5:4000', 'Peer close', 1001, 'LocalService'),
            (utc(2025, 2, 3, 6, 0, 9), '', '192.0.2.6:4000', '', 1002, 'LocalService'),
            (utc(2025, 2, 3, 7, 0), utc(2025, 2, 3, 7, 0, 5), '192.0.2.7:4000', 'connection manager', 1002,
             'LocalService'),
            ('', utc(2025, 2, 3, 8, 0), '', 'Timeout', 1003, 'LocalService')])

    def test_two_users_do_not_mix(self):
        place = 'src/server/connection.rs'
        found = rows(rd.rustDeskIncoming, {
            'home/bo/.local/share/logs/RustDesk/server/a.log':
                line('01:00:00.0', place, '#1001 Connection opened from 192.0.2.5:4000.'),
            'home/cy/.local/share/logs/RustDesk/server/a.log':
                line('01:00:01.0', place, '#1001 Connection closed: Timeout')})
        self.assertEqual([(row[2], row[3], row[5]) for row in found],
                         [('192.0.2.5:4000', '', 'bo'), ('', 'Timeout', 'cy')])


class Transfers(unittest.TestCase):
    def test_each_side(self):
        jobs = (line('01:00:00.0', 'src/client/io_loop.rs', 'New job 1, read /a/x y to remote C:\\b\\x y, 3 files')
                + line('01:00:00.1', 'libs/base/src/fs.rs', 'new read File: /a/x y')
                + line('01:00:01.0', 'src/client/io_loop.rs', 'New job 2, write to /a/z from remote C:\\b\\z'))
        side = (line('01:00:02.0', r'libs\base\src\fs.rs', r'new write File: C:\b\n.txt')
                + line('01:00:03.0', r'libs\base\src\fs.rs', r'new read File: C:\b\m.txt')
                + line('01:00:04.0', r'libs\base\src\fs.rs', 'new write Bytes'))
        found = rows(rd.rustDeskFileTransfers, {LINUX_LOG + '/rustdesk_rCURRENT.log': jobs,
                                                WIN + '/log/cm/RustDesk_rCURRENT.log': side})
        self.assertEqual([row[1:] for row in found], [
            ('From this computer', '/a/x y', 'C:\\b\\x y', 3, 'Connected to the other device', '1', 'main', 'bo'),
            ('To this computer', '/a/z', 'C:\\b\\z', '', 'Connected to the other device', '2', 'main', 'bo'),
            ('To this computer', 'C:\\b\\n.txt', '', '', 'Controlled by the other device', '', 'cm', 'ana'),
            ('From this computer', 'C:\\b\\m.txt', '', '', 'Controlled by the other device', '', 'cm', 'ana')])
        self.assertEqual(found[0][0], utc(2025, 2, 3, 6, 0))


    def test_separator_words_in_a_file_name(self):
        name = 'how to remote into work.txt'
        self.assertEqual(rd.match_transfer('main', 'io_loop.rs',
                                           f'New job 1, read /a/{name} to remote C:\\b\\{name}, 1 files')[3:],
                         (f'/a/{name}', f'C:\\b\\{name}', 1))
        name = 'mail from remote office.txt'
        self.assertEqual(rd.match_transfer('main', 'io_loop.rs',
                                           f'New job 1, write to /a/{name} from remote /b/{name}')[3:],
                         (f'/a/{name}', f'/b/{name}', ''))
        self.assertEqual(rd.split_paths('/a/x to remote /b/', ' to remote '), ('/a/x', '/b/'))


class Events(unittest.TestCase):
    def test_rules(self):
        cases = {
            ('config.rs', 'Generated id 123456789'): ('RustDesk ID generated', '', '123456789'),
            ('flutter.rs', 'Session 192.0.2.5:21118 start, use texture render: true'):
                ('Outgoing session started', '192.0.2.5:21118', ''),
            ('client.rs', 'TCP Hole Punched 123456789 = 192.0.2.5:50'):
                ('Remote address received', '123456789', '192.0.2.5:50'),
            ('io_loop.rs', 'Received CloseReason from the controlled side: "Closed \\"now\\""'):
                ('Closed by the remote side', '', 'Closed "now"'),
            ('client.rs', 'Connection closed: Timeout(0)'): ('Outgoing session error', '', 'Timeout(0)'),
            ('io_loop.rs', 'Exit io_loop of id=123456789'): ('Outgoing session ended', '123456789', ''),
            ('port_forward.rs', 'listening on port 127.0.0.1:15022'):
                ('Port forward listening on this computer', '', '127.0.0.1:15022'),
            ('port_forward.rs', 'new connection from 127.0.0.1:9'): ('Port forward used from', '', '127.0.0.1:9'),
            ('fs.rs', 'skip file 0 in job 2'): ('File skipped', '', 'file 0 in job 2'),
            ('terminal_service.rs', 'Terminal 1 opened successfully with PID 44'):
                ('Terminal opened on this computer', '', '1'),
            ('connection.rs', 'Temporary password rotated after too many consecutive wrong attempts: '
                              'failures=10, ip=192.0.2.5'):
                ('Repeated wrong passwords', '', 'failures=10, ip=192.0.2.5'),
            ('io_loop.rs', 'record screen start: true'): ('Screen recording', '', 'true'),
            ('connection.rs', 'Restart by the peer'): ('Restarted by the remote side', '', ''),
            ('ui_session_interface.rs', 'handle_peer_info :PeerInfo { username: "bo", hostname: "pc\\"1", '
                                        'platform: "Linux", displays: [] }'):
                ('Remote device details received', '', 'User: bo; Computer: pc"1; Platform: Linux'),
            ('io_loop.rs', 'job set_files: [FileEntry { entry_type: File, name: "a, b.txt", is_hidden: false, '
                           'size: 12, modified_time: 1 }]'): ('Files in a received folder', '', 'a, b.txt (12 bytes)'),
        }
        for (place, message), expected in cases.items():
            with self.subTest(message):
                self.assertEqual(rd.match_event(place, message), expected)

    def test_not_reported(self):
        self.assertIsNone(rd.match_event('other.rs', 'Generated id 123456789'))
        self.assertIsNone(rd.match_event('client.rs', 'peer address: 192.0.2.5:1, timeout: 3'))
        self.assertIsNone(rd.match_event('io_loop.rs', 'job set_files: [FileEntry { entry_type: File, name: "", '
                                                       'is_hidden: false, size: 12, modified_time: 1 }]'))


class Tables(unittest.TestCase):
    def test_peers(self):
        full = ("password = [1, 2]\nport_forwards = [[15022, 'localhost', 22]]\n[options]\nlocal_dir = 'C:\\x'\n"
                "remote_dir = '{\"bo\":\"/home/bo\"}'\nalias = 'shop'\nos-password = 'zz'\n"
                "[transfer]\nread_jobs = ['{\"id\":1,\"remote\":\"/r/a\",\"to\":\"C:/a\"}']\n"
                "write_jobs = ['{\"id\":2,\"remote\":\"/r/b\",\"to\":\"C:/b\"}', 'odd']\n"
                "[info]\nusername = 'bo'\nhostname = 'pc1'\nplatform = 'Linux'\n")
        found = rows(rd.rustDeskPeers, {WIN + '/config/peers/123456789.toml': full,
                                        WIN + '/config/peers/7.toml': '',
                                        WIN + '/config/peers/9.toml': 'not toml',
                                        WIN + '/config/peers/base64_MTkyLjAuMi41OjIxMTE4.toml': 'password = []\n'})
        when = utc(2025, 2, 3, 16, 26, 40)
        self.assertEqual(found, [
            (when, '123456789', 'bo', 'pc1', 'Linux', 'shop', 'C:\\x', 'bo: /home/bo', '15022 to localhost:22',
             'C:/a to remote /r/a; remote /r/b to C:/b; odd', 'Connection, os-password', 'ana'),
            (when, '7', '', '', '', '', '', '', '', '', '', 'ana'),
            (when, '192.0.2.5:21118', '', '', '', '', '', '', '', '', 'None', 'ana')])

    def test_discovered(self):
        stored = ("[[peers]]\nid = '9'\nusername = 'bo'\nhostname = 'pc1'\nplatform = 'Linux'\nonline = true\n"
                  "[peers.ip_mac]\n'192.0.2.9' = '02:00:00:00:00:01'\n'192.0.2.10' = ''\n"
                  "[[peers]]\nid = '8'\nonline = false\n")
        when = utc(2025, 2, 3, 16, 26, 40)
        self.assertEqual(rows(rd.rustDeskDiscovered, {WIN + '/config/RustDesk_lan_peers.toml': stored}), [
            (when, '9', 'bo', 'pc1', 'Linux', '192.0.2.9 (02:00:00:00:00:01); 192.0.2.10', 'Yes', 'ana'),
            (when, '8', '', '', '', '', 'No', 'ana')])

    def test_discovered_1_1_9(self):
        found = rows(rd.rustDeskDiscovered, {
            WIN + '/config/RustDesk_lan_peers.toml': "peers = '[[\"9\",\"bo\",\"pc1\",\"Linux\"]]'\n",
            'home/cy/.config/rustdesk/RustDesk_lan_peers.toml': "peers = ''\n",
            'home/di/.config/rustdesk/RustDesk_lan_peers.toml': "peers = '[[cut'\n"})
        self.assertEqual(found, [(utc(2025, 2, 3, 16, 26, 40), '9', 'bo', 'pc1', 'Linux', '', '', 'ana')])

    def test_settings_hide_secrets(self):
        found = rows(rd.rustDeskSettings, {
            WIN + '/config/RustDesk.toml': "enc_id = 'q'\npassword = '00abc'\nsalt = 's'\n",
            WIN + '/config/RustDesk2.toml': "unlock_pin = ''\n[socks]\nproxy = 'p:1'\npassword = 'pw'\n[options]\n"
                                            "approve-mode = 'click'\n",
            WIN + '/config/RustDesk_local.toml': "remote_id = '9'\nfav = ['1', '2']\n[options]\n"
                                                 "access_token = 'tok'\n[ui_flutter]\nx = '1'\n"})
        self.assertEqual([row[:2] for row in found], [
            ('password', 'Stored, value not shown'), ('unlock_pin', 'Empty'), ('socks.proxy', 'p:1'),
            ('socks.password', 'Stored, value not shown'), ('options.approve-mode', 'click'), ('remote_id', '9'),
            ('fav', '1, 2'), ('options.access_token', 'Stored, value not shown')])


class Paths(unittest.TestCase):
    def test_globs(self):
        def hits(name, path):
            return any(fnmatch.fnmatchcase(path, glob) for glob in rd.__artifacts_v2__[name]['paths'])
        self.assertTrue(hits('rustDeskPeers', WIN + '/config/peers/1.toml'))
        self.assertTrue(hits('rustDeskPeers', 'home/bo/.config/rustdesk/peers/1.toml'))
        self.assertTrue(hits('rustDeskSettings', SERVICE + '/config/RustDesk2.toml'))
        self.assertFalse(hits('rustDeskSettings', 'home/bo/.config/rustdesk/peers/1.toml'))
        for log in (SERVICE + '/log/server/RustDesk_rCURRENT.log', LINUX_LOG + '/rustdesk_rCURRENT.log',
                    'Users/cy/Library/Logs/RustDesk/server/rustdesk_rCURRENT.log'):
            self.assertTrue(hits('rustDeskIncoming', log))


if __name__ == '__main__':
    unittest.main()
