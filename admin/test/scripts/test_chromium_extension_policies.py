"""Pin the Chromium Extension Policies artifact (scripts/artifacts/chromiumExtensionPolicies.py).

The hives are stood in for by small objects that answer the registry calls the reader makes. Every value is made up.
"""
import datetime
import json
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

# pylint: disable=wrong-import-position
from scripts.artifacts import chromiumExtensionPolicies as policies
from scripts.windows_registry import Registry
# pylint: enable=wrong-import-position

T1, T2 = datetime.datetime(2020, 1, 2, 3, 4, 5), datetime.datetime(2021, 1, 2, 3, 4, 5)
W1, W2 = (stamp.replace(tzinfo=datetime.timezone.utc) for stamp in (T1, T2))
ONE, TWO = 'a' * 32, 'b' * 32
FORCE, SETTINGS = 'ExtensionInstallForcelist', 'ExtensionSettings'


class _Value:
    def __init__(self, name, data):
        self._name, self._data = name, data

    def name(self):
        return self._name

    def value(self):
        return self._data


class _Key:
    def __init__(self, name='', values=None, subkeys=(), written=T1):
        self._name, self._values, self._subkeys, self._written = name, values or {}, list(subkeys), written

    def name(self):
        return self._name

    def values(self):
        return [_Value(name, data) for name, data in self._values.items()]

    def subkeys(self):
        return self._subkeys

    def timestamp(self):
        return self._written


class _Hive:
    def __init__(self, keys):
        self._keys = keys

    def open(self, path):
        if path not in self._keys:
            raise Registry.RegistryKeyNotFoundException(path)
        return self._keys[path]


class PolicyRows(unittest.TestCase):
    def test_the_items_of_the_list_policies(self):
        key = _Key(values={'HomepageLocation': 'https://example.invalid'}, subkeys=[
            _Key('extensioninstallforcelist', {'1': ONE + ';https://example.invalid/u.xml', 'x': TWO}, written=T2),
            _Key('ExtensionInstallBlocklist', {'1': '*'}), _Key('Recommended', {'1': 'not read'}),
            _Key('ExtensionInstallSources', {'1': 'https://example.invalid/*;x'})])
        self.assertEqual(policies.policy_rows(key), [
            (W2, FORCE, ONE, '', 'https://example.invalid/u.xml', '', '1', '\\extensioninstallforcelist'),
            (W2, FORCE, TWO, '', '', '', 'x', '\\extensioninstallforcelist'),
            (W1, 'ExtensionInstallBlocklist', '*', '', '', '', '1', '\\ExtensionInstallBlocklist'),
            (W1, 'ExtensionInstallSources', '', '', 'https://example.invalid/*;x', '', '1',
             '\\ExtensionInstallSources')])

    def test_policies_stored_as_json_text(self):
        key = _Key(values={FORCE: json.dumps([ONE]), SETTINGS: json.dumps({
            '*': {'installation_mode': 'blocked'},
            ONE: {'installation_mode': 'force_installed', 'update_url': 'u', 'toolbar_pin': 'force_pinned'}, TWO: 5})})
        self.assertEqual(policies.policy_rows(key), [
            (W1, FORCE, ONE, '', '', '', FORCE, ''), (W1, SETTINGS, '*', 'blocked', '', '', SETTINGS, ''),
            (W1, SETTINGS, ONE, 'force_installed', 'u', '{"toolbar_pin": "force_pinned"}', SETTINGS, ''),
            (W1, SETTINGS, TWO, '', '', '5', SETTINGS, '')])

    def test_settings_stored_as_keys(self):
        key = _Key(subkeys=[_Key(SETTINGS, {TWO: '{"installation_mode": "removed"}'}, [
            _Key(ONE, {'Installation_Mode': 'allowed'}, [_Key('blocked_permissions', {'1': 'tabs'})], written=T2)])])
        self.assertEqual(policies.policy_rows(key), [
            (W1, SETTINGS, TWO, 'removed', '', '', TWO, '\\' + SETTINGS),
            (W2, SETTINGS, ONE, 'allowed', '', '{"blocked_permissions": {"1": "tabs"}}', '',
             f'\\{SETTINGS}\\{ONE}')])

    def test_entries_for_several_ids_or_for_an_update_address(self):
        entries = {f'{ONE}, {TWO}, ,': {'installation_mode': 'blocked'},
                   'update_url:https://example.invalid/u.xml': {'installation_mode': 'allowed'}}
        wanted = [(ONE, 'blocked', '', ''), (TWO, 'blocked', '', ''), ('', 'allowed', 'https://example.invalid/u.xml', '')]
        for key in (_Key(values={SETTINGS: json.dumps(entries)}),
                    _Key(subkeys=[_Key(SETTINGS, {name: json.dumps(entry) for name, entry in entries.items()})]),
                    _Key(subkeys=[_Key(SETTINGS, subkeys=[_Key(name, entry) for name, entry in entries.items()])])):
            self.assertEqual([row[2:6] for row in policies.policy_rows(key)], wanted)

    def test_text_that_is_not_the_expected_json_is_kept(self):
        for name, data in ((SETTINGS, '{"cut'), (SETTINGS, '[1]'), (SETTINGS, '{"*": {},}'), (FORCE, 'plain'), (FORCE, 7)):
            with mock.patch.object(policies, 'logfunc') as log:
                rows = policies.policy_rows(_Key(values={name: data}))
            self.assertEqual(rows, [(W1, name, '', '', '', str(data), name, '')])
            log.assert_called_once()
            self.assertNotIn(str(data), log.call_args[0][0])


class Processor(unittest.TestCase):
    def test_machine_and_user_hives(self):
        key = _Key(subkeys=[_Key(FORCE, {'1': ONE})])
        hives = {'C/Users/a/NTUSER.DAT': _Hive({'Software\\Policies\\Microsoft\\Edge': key}),
                 'C/Users/b/NTUSER.DAT': None,
                 'C/Windows/System32/config/SOFTWARE': _Hive({'Policies\\Google\\Chrome': key,
                                                              'Policies\\Chromium': key,
                                                              'Policies\\BraveSoftware\\Brave': key})}
        with tempfile.TemporaryDirectory() as folder:
            paths = {os.path.join(folder, *name.split('/')): hive for name, hive in hives.items()}

            def opened(path, _context):
                if paths[path] is None:
                    raise ValueError('not a hive')
                return paths[path]

            context = mock.Mock()
            context.get_relative_path.side_effect = lambda path: os.path.relpath(path, folder).replace(os.sep, '/')
            with mock.patch.object(policies, 'found_hives', return_value=list(paths)), \
                    mock.patch.object(policies, 'open_hive', side_effect=opened), \
                    mock.patch.object(policies, 'logfunc') as log:
                headers, rows, located = policies.chromiumExtensionPolicies.__wrapped__(context)
        self.assertTrue(all(len(row) == len(headers) for row in rows))
        self.assertEqual([(row[1],) + row[7:9] + row[10:11] for row in rows], [
            ('Microsoft Edge', 'User', 'a', f'Software\\Policies\\Microsoft\\Edge\\{FORCE}'),
            ('Google Chrome', 'Machine', '', f'Policies\\Google\\Chrome\\{FORCE}'),
            ('Chromium', 'Machine', '', f'Policies\\Chromium\\{FORCE}'),
            ('Brave', 'Machine', '', f'Policies\\BraveSoftware\\Brave\\{FORCE}')])
        self.assertEqual({row[11] for row in rows}, set(hives) - {'C/Users/b/NTUSER.DAT'})
        self.assertEqual(len(located.split('\n')), 2)
        self.assertIn('could not read C/Users/b/NTUSER.DAT: not a hive', log.call_args[0][0])


if __name__ == '__main__':
    unittest.main()
