"""Firefox telemetry archive and toolbar layout cases; every ping and pref file is written by hand."""

import datetime
import json
import pathlib
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts import firefox_telemetry as telemetry  # pylint: disable=wrong-import-position

PROFILE = 'Users/kd/AppData/Roaming/Mozilla/Firefox/Profiles/ab12.default-release'
UTC = datetime.timezone.utc


def mozlz4(data):
    """mozLz4 bytes holding one LZ4 block made only of literals, which every decoder accepts."""
    token, extra, rest = 0xF0, b'', len(data) - 15
    if len(data) < 15:
        token, rest = len(data) << 4, None
    if rest is not None:
        while rest >= 255:
            extra += b'\xff'
            rest -= 255
        extra += bytes([rest])
    return b'mozLz40\x00' + struct.pack('<I', len(data)) + bytes([token]) + extra + data


def pref_line(name, value):
    escaped = value.replace('\\', '\\\\').replace('"', '\\"')
    return f'user_pref("{name}", "{escaped}");\n'


class Context:
    def __init__(self, root, files):
        self.root, self.files = root, [str(f) for f in files]

    def get_files_found(self):
        return self.files

    def get_relative_path(self, path):
        return str(pathlib.Path(path).relative_to(self.root))


class TelemetryTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.temp.name)
        self.profile = self.root / PROFILE
        self.archive = self.profile / 'datareporting' / 'archived' / '2026-12'
        self.archive.mkdir(parents=True)

    def tearDown(self):
        self.temp.cleanup()

    def ping(self, ms, kind, document, compress=True, ping_id='11111111-2222-4333-8444-555555555555'):
        name = f'{ms}.{ping_id}.{kind}.json' + ('lz4' if compress else '')
        data = json.dumps(document).encode('utf-8')
        path = self.archive / name
        path.write_bytes(mozlz4(data) if compress else data)
        return path

    def read(self, reader, files):
        with patch.object(telemetry, 'logfunc') as log:
            rows, source = reader(Context(self.root, files), 'test')
        return rows, source, log

    def test_info_addons_are_decoded_and_merged_with_the_environment(self):
        addons = 'a%40example.test:1.0,comma%2Cid%40example.test:2%3A0,raw%FFid:3,,'
        path = self.ping(1796946437649, 'main', {
            'type': 'main', 'creationDate': '2026-12-10T23:47:17.649Z',
            'payload': {'info': {'reason': 'shutdown', 'addons': addons}},
            'environment': {'addons': {
                'activeAddons': {
                    'a@example.test': {'name': 'Add-on A', 'version': '1.1', 'installDay': 20757,
                                       'updateDay': 0, 'type': 'extension', 'isSystem': False,
                                       'foreignInstall': True},
                    'env-only@example.test': {'name': ['not text'], 'installDay': True},
                    'not-a-dict@example.test': 'x',
                    '\ud800': {'name': 'lone surrogate'}},
                'theme': {'id': 'theme@example.test', 'name': 'Theme', 'version': '4',
                          'installDay': 20000}}}})
        rows, source, _ = self.read(telemetry.read_addons, [path])
        by_id = {row[3]: row for row in rows}
        self.assertEqual(sorted(by_id), ['a@example.test', 'comma,id@example.test',
                                         'env-only@example.test', 'raw%FFid', 'theme@example.test'])
        a = by_id['a@example.test']
        self.assertEqual(a[0], datetime.datetime(2026, 12, 10, 23, 47, 17, 649000, tzinfo=UTC))
        self.assertEqual(a[1:6], ('main', 'shutdown', 'a@example.test', '1.0; 1.1', 'Add-on A'))
        self.assertEqual(a[6:12], (datetime.date(2026, 10, 31), '', 'extension', 'False', 'True',
                                   'info.addons; environment'))
        self.assertEqual(a[12:], ('ab12.default-release', 'kd'))
        self.assertEqual(by_id['comma,id@example.test'][4], '2:0')
        self.assertEqual(by_id['raw%FFid'][4], '3')
        self.assertEqual(by_id['env-only@example.test'][5:7], ('', ''))
        self.assertEqual(by_id['theme@example.test'][11], 'environment theme')
        self.assertEqual(by_id['theme@example.test'][6], datetime.date(2024, 10, 4))
        self.assertEqual(source, str(path))

    def test_file_name_time_is_used_without_creation_date_and_bad_files_are_skipped(self):
        good = self.ping(1796946541663, 'main', {'payload': {'info': {'addons': 'x%40y:1'}}},
                         compress=False)
        bad = self.ping(1796946541664, 'main', {}, ping_id='22222222-2222-4333-8444-555555555555')
        bad.write_bytes(b'mozLz40\x00\xff\xff\xff\x7f\x00')
        elsewhere = self.profile / 'saved-telemetry-pings' / good.name
        elsewhere.parent.mkdir()
        elsewhere.write_bytes(good.read_bytes())
        empty = self.ping(1796946541665, 'event', {'type': 'event'},
                          ping_id='33333333-2222-4333-8444-555555555555')
        rows, source, log = self.read(telemetry.read_addons, [good, bad, elsewhere, empty])
        self.assertEqual(source.split('\n'), [str(good), str(empty)])
        self.assertEqual([(r[0], r[1], r[3]) for r in rows], [
            (datetime.datetime(2026, 12, 10, 23, 49, 1, 663000, tzinfo=UTC), 'main', 'x@y')])
        self.assertEqual(log.call_count, 1)

    def test_toolbar_change_keys_are_split_into_their_parts(self):
        path = self.ping(1796946612780, 'main', {
            'type': 'main', 'creationDate': '2026-12-10T23:50:12.780Z',
            'payload': {'info': {'reason': 'shutdown', 'subsessionLength': 61},
                        'processes': {'parent': {'keyedScalars': {'browser.ui.customized_widgets': {
                            'extension-one-tab-com_remove_nav-bar-end_na_addon': 1,
                            'w_move_a_b_some_reason': 2,
                            'odd-key': True}}}}}})
        rows, _, _ = self.read(telemetry.read_toolbar_changes, [path])
        self.assertEqual([row[3:10] for row in rows], [
            (61, 'extension-one-tab-com', 'remove', 'nav-bar-end', 'na', 'addon', 1),
            (61, 'odd-key', '', '', '', '', ''),
            (61, 'w', 'move', 'a', 'b', 'some_reason', 2)])

    def test_widget_ids_follow_make_widget_id(self):
        self.assertEqual(telemetry.widget_id('clipper@obsidian.md'), 'clipper_obsidian_md-browser-action')
        self.assertEqual(telemetry.widget_id('Tab-Session-Manager@sienori'),
                         'tab-session-manager_sienori-browser-action')

    def test_toolbar_layout_matches_installed_add_ons(self):
        state = {'placements': {'nav-bar': ['back-button', 'a_example_test-browser-action',
                                            'gone_example_test-browser-action'],
                                'unified-extensions-area': ['x_y_z-browser-action', 7]},
                 'seen': ['a_example_test-browser-action', 'seen-only-browser-action', None]}
        prefs = self.profile / 'prefs.js'
        prefs.write_text('// c\n' + pref_line('browser.uiCustomization.state', json.dumps(state)),
                         encoding='utf-8')
        inventory = self.profile / 'extensions.json'
        inventory.write_text(json.dumps({'addons': [
            {'id': 'a@example.test'}, {'id': 'x@y.z'}, {'id': 'x.y@z'}, {'id': 5}]}), encoding='utf-8')
        rows, source, _ = self.read(telemetry.read_toolbar_layout, [prefs, inventory])
        self.assertEqual([row[:6] for row in rows], [
            ('a_example_test-browser-action', 'nav-bar', 2, 'Yes', 'Yes', 'a@example.test'),
            ('gone_example_test-browser-action', 'nav-bar', 3, 'No', 'No', ''),
            ('x_y_z-browser-action', 'unified-extensions-area', 1, 'No', 'Several add-ons', ''),
            ('seen-only-browser-action', '', '', 'Yes', 'No', '')])
        self.assertEqual(rows[0][6:], ('ab12.default-release', 'kd'))
        self.assertEqual(source.split('\n'), [str(prefs), str(inventory)])

    def test_inventory_without_an_addons_list_is_not_read(self):
        prefs = self.profile / 'prefs.js'
        prefs.write_text(pref_line('browser.uiCustomization.state', json.dumps(
            {'placements': {'nav-bar': ['a_b-browser-action']}})), encoding='utf-8')
        inventory = self.profile / 'extensions.json'
        for document in ({}, [], {'addons': {}}):
            inventory.write_text(json.dumps(document), encoding='utf-8')
            rows, _, _ = self.read(telemetry.read_toolbar_layout, [prefs, inventory])
            self.assertEqual([row[4] for row in rows], ['Not read'])
        inventory.write_text('{"addons": []}', encoding='utf-8')
        rows, _, _ = self.read(telemetry.read_toolbar_layout, [prefs, inventory])
        self.assertEqual([row[4] for row in rows], ['No'])

    def test_toolbar_layout_without_a_readable_inventory(self):
        prefs = self.profile / 'prefs.js'
        prefs.write_text(pref_line('browser.uiCustomization.state', json.dumps(
            {'placements': {'nav-bar': ['a_b-browser-action']}})), encoding='utf-8')
        inventory = self.profile / 'extensions.json'
        inventory.write_bytes(b'{"addons": [{"id": "a@b\xff"}]}')
        rows, _, log = self.read(telemetry.read_toolbar_layout, [prefs, inventory])
        self.assertEqual([row[4:6] for row in rows], [('Not read', '')])
        self.assertEqual(log.call_count, 1)


if __name__ == '__main__':
    unittest.main()
