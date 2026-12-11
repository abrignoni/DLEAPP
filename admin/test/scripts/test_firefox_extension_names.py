"""Firefox add-on attribution cases; every pref file and inventory is written by hand for the test."""

import json
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import patch

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts import firefox_indexeddb as idb  # pylint: disable=wrong-import-position
from scripts import firefox_settings  # pylint: disable=wrong-import-position

UUID_A = '11111111-2222-4333-8444-555555555555'
UUID_B = '66666666-7777-4888-8999-aaaaaaaaaaaa'
UUID_GONE = '00000000-0000-4000-8000-000000000000'


def pref_line(name, value):
    """A user_pref line escaped the way Preferences.cpp StrEscape escapes it."""
    def escape(text):
        return (text.replace('\\', '\\\\').replace('"', '\\"')
                .replace('\n', '\\n').replace('\r', '\\r'))
    return f'user_pref("{escape(name)}", "{escape(value)}");\n'


class StringPrefsTest(unittest.TestCase):
    def test_writer_escapes_round_trip(self):
        value = json.dumps({'a@example.test': UUID_A, 'quote"back\\slash': 'x'})
        text = '// comment\n' + pref_line('extensions.webextensions.uuids', value)
        self.assertEqual(firefox_settings.string_prefs(text)['extensions.webextensions.uuids'], value)

    def test_parser_escapes(self):
        text = r'''user_pref("p.x", "\x41\u00e9\ud83d\ude00\'\n");'''
        self.assertEqual(firefox_settings.string_prefs(text)['p.x'], "A\u00e9\U0001F600'\n")

    def test_non_string_and_malformed_values_are_left_out(self):
        text = ('user_pref("p.int", 5);\nuser_pref("p.bool", true);\n'
                'user_pref("p.bad", "\\x00");\nuser_pref("p.ok", "fine");\n')
        self.assertEqual(firefox_settings.string_prefs(text), {'p.ok': 'fine'})

    def test_comments_and_unfinished_statements_are_ignored(self):
        text = (pref_line('p.s', 'real')
                + '// ' + pref_line('p.s', 'line comment')
                + '# ' + pref_line('p.s', 'hash comment')
                + '/* ' + pref_line('p.s', 'block comment') + ' */\n'
                + 'user_pref("p.s", "no close";\n'
                + 'user_pref("p.t", "no semicolon")\n')
        self.assertEqual(firefox_settings.string_prefs(text), {'p.s': 'real'})

    def test_unfinished_statement_does_not_swallow_the_next(self):
        text = 'user_pref("p.other", "value")\n' + pref_line('p.s', 'kept')
        self.assertEqual(firefox_settings.string_prefs(text), {'p.s': 'kept'})

    def test_later_line_wins(self):
        text = pref_line('p.s', 'old') + pref_line('p.s', 'new')
        self.assertEqual(firefox_settings.string_prefs(text)['p.s'], 'new')


def idb_origin(store):
    db = sqlite3.connect(store)
    try:
        return db.execute('SELECT origin FROM database').fetchone()[0]
    finally:
        db.close()


class ExtensionNamesTest(unittest.TestCase):
    def _profile(self, root, name, uuids, addons):
        profile = root/'Users'/'tester'/'AppData'/'Roaming'/'Mozilla'/'Firefox'/'Profiles'/name
        profile.mkdir(parents=True)
        (profile/'prefs.js').write_text(pref_line('extensions.webextensions.uuids', json.dumps(uuids)),
                                        encoding='utf-8')
        (profile/'extensions.json').write_text(json.dumps({'addons': addons}), encoding='utf-8')
        return profile

    def _store(self, profile, origin_folder, origin):
        store = profile/'storage'/'default'/origin_folder/'idb'/'1234abcd.sqlite'
        store.parent.mkdir(parents=True)
        db = sqlite3.connect(store)
        db.executescript('''CREATE TABLE database(name TEXT, origin TEXT, version INTEGER);
            CREATE TABLE object_store(id INTEGER PRIMARY KEY, auto_increment INTEGER, name TEXT, key_path TEXT);
            CREATE TABLE object_data(object_store_id INTEGER, key BLOB, index_data_values BLOB,
                file_ids TEXT, data BLOB);
            INSERT INTO object_store VALUES(1, 0, 'store', NULL);''')
        db.execute('INSERT INTO database VALUES(?, ?, 1)', ('db', origin))
        db.execute("INSERT INTO object_data VALUES(1, X'30', NULL, NULL, X'00')")
        db.commit()
        db.close()
        return store

    def test_rows_name_the_add_on_of_their_own_profile(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            one = self._profile(root, 'aa11.default-release', {'a@example.test': UUID_A},
                                [{'id': 'a@example.test', 'defaultLocale': {'name': 'Add-on A'}}])
            # A second profile maps the same UUID to a different add-on: rows must not cross.
            two = self._profile(root, 'bb22.other', {'b@example.test': UUID_A, 'c@example.test': UUID_B},
                                [{'id': 'b@example.test', 'defaultLocale': {'name': 'Add-on B'}}])
            stores = [
                self._store(one, f'moz-extension+++{UUID_A}^userContextId=4294967295',
                            f'moz-extension://{UUID_A}^userContextId=4294967295'),
                self._store(two, f'moz-extension+++{UUID_A}', f'moz-extension://{UUID_A}'),
                self._store(two, f'moz-extension+++{UUID_B}', f'moz-extension://{UUID_B}'),
                self._store(two, f'moz-extension+++{UUID_GONE}', f'moz-extension://{UUID_GONE}'),
                self._store(two, 'https+++example.test', 'https://example.test'),
            ]
            files = [str(p) for p in stores] + [str(p/n) for p in (one, two)
                                                 for n in ('prefs.js', 'extensions.json')]

            class Context:
                def get_files_found(self):
                    return files

                def get_relative_path(self, path):
                    return str(pathlib.Path(path).relative_to(root))
            context = Context()
            with patch.object(idb, 'logfunc'):
                rows, _ = idb.read_indexeddb(context, 'Firefox IndexedDB',
                                             firefox_settings.extension_names(context))
            got = sorted((row[0], row[1], row[2], row[-2]) for row in rows)
            self.assertEqual(got, sorted([
                (f'moz-extension://{UUID_A}^userContextId=4294967295', 'a@example.test', 'Add-on A',
                 'aa11.default-release'),
                (f'moz-extension://{UUID_A}', 'b@example.test', 'Add-on B', 'bb22.other'),
                # Mapped in prefs.js but absent from extensions.json: ID with a blank name.
                (f'moz-extension://{UUID_B}', 'c@example.test', '', 'bb22.other'),
                (f'moz-extension://{UUID_GONE}', '', '', 'bb22.other'),
                ('https://example.test', '', '', 'bb22.other'),
            ]))
            self.assertTrue(all(len(row) == 11 for row in rows))
            resolver = firefox_settings.extension_names(context)
            for store in stores:
                resolver(str(store), idb_origin(store))
            self.assertEqual(resolver.used, {str(one/'prefs.js'), str(one/'extensions.json'),
                                             str(two/'prefs.js'), str(two/'extensions.json')})

    def test_deeply_nested_metadata_does_not_stop_the_reader(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            one = self._profile(root, 'aa11.default-release', {'a@example.test': UUID_A}, [])
            (one/'extensions.json').write_text('[' * 100000 + ']' * 100000, encoding='utf-8')
            store = self._store(one, f'moz-extension+++{UUID_A}', f'moz-extension://{UUID_A}')
            files = [str(store), str(one/'prefs.js'), str(one/'extensions.json')]

            class Context:
                def get_files_found(self):
                    return files

                def get_relative_path(self, path):
                    return str(pathlib.Path(path).relative_to(root))
            context = Context()
            with patch.object(idb, 'logfunc'), patch.object(firefox_settings, 'logfunc'):
                rows, _ = idb.read_indexeddb(context, 'Firefox IndexedDB',
                                             firefox_settings.extension_names(context))
            self.assertEqual([(row[1], row[2]) for row in rows], [('a@example.test', '')])

    def test_a_bad_id_does_not_lose_the_other_names(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            one = self._profile(root, 'aa11.default-release', {'a@example.test': UUID_A},
                                [{'id': ['not', 'a', 'string'], 'defaultLocale': {'name': 'Bad'}},
                                 {'id': 'a@example.test', 'defaultLocale': {'name': 'Add-on A'}}])
            store = self._store(one, f'moz-extension+++{UUID_A}', f'moz-extension://{UUID_A}')
            files = [str(store), str(one/'prefs.js'), str(one/'extensions.json')]

            class Context:
                def get_files_found(self):
                    return files

                def get_relative_path(self, path):
                    return str(pathlib.Path(path).relative_to(root))
            context = Context()
            with patch.object(idb, 'logfunc'):
                rows, _ = idb.read_indexeddb(context, 'Firefox IndexedDB',
                                             firefox_settings.extension_names(context))
            self.assertEqual([(row[1], row[2]) for row in rows], [('a@example.test', 'Add-on A')])

    def test_malformed_origins_and_values_get_blanks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            one = self._profile(root, 'aa11.default-release',
                                {'a@example.test': UUID_A, 'b@example.test': 'not-a-uuid'},
                                [{'id': 'a@example.test', 'defaultLocale': {'name': ['structured']}}])
            stores = [self._store(one, 'x1', f'moz-extension://{UUID_A}'),
                      self._store(one, 'x2', f'moz-extension://{UUID_A}/extra'),
                      self._store(one, 'x3', 'moz-extension://not-a-uuid')]
            files = [str(p) for p in stores] + [str(one/'prefs.js'), str(one/'extensions.json')]

            class Context:
                def get_files_found(self):
                    return files

                def get_relative_path(self, path):
                    return str(pathlib.Path(path).relative_to(root))
            context = Context()
            with patch.object(idb, 'logfunc'):
                rows, _ = idb.read_indexeddb(context, 'Firefox IndexedDB',
                                             firefox_settings.extension_names(context))
            self.assertEqual(sorted((row[0], row[1], row[2]) for row in rows), sorted([
                (f'moz-extension://{UUID_A}', 'a@example.test', ''),
                (f'moz-extension://{UUID_A}/extra', '', ''),
                ('moz-extension://not-a-uuid', '', '')]))

    def test_ambiguous_uuid_and_lone_surrogates_get_blanks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            one = self._profile(root, 'aa11.default-release',
                                {'a@example.test': UUID_A, 'b@example.test': UUID_A,
                                 'c@example.test': UUID_B, '\ud800': UUID_GONE},
                                [{'id': 'c@example.test', 'defaultLocale': {'name': '\ud800'}}])
            stores = [self._store(one, 'x1', f'moz-extension://{UUID_A}'),
                      self._store(one, 'x2', f'moz-extension://{UUID_B}'),
                      self._store(one, 'x3', f'moz-extension://{UUID_GONE}')]
            files = [str(p) for p in stores] + [str(one/'prefs.js'), str(one/'extensions.json')]

            class Context:
                def get_files_found(self):
                    return files

                def get_relative_path(self, path):
                    return str(pathlib.Path(path).relative_to(root))
            context = Context()
            with patch.object(idb, 'logfunc'):
                rows, _ = idb.read_indexeddb(context, 'Firefox IndexedDB',
                                             firefox_settings.extension_names(context))
            self.assertEqual(sorted((row[0], row[1], row[2]) for row in rows), sorted([
                (f'moz-extension://{UUID_A}', '', ''),
                (f'moz-extension://{UUID_B}', 'c@example.test', ''),
                (f'moz-extension://{UUID_GONE}', '', '')]))

    def test_duplicate_entries_and_undecodable_inventory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            one = self._profile(root, 'aa11.default-release',
                                {'a@example.test': UUID_A, 'b@example.test': UUID_B}, [
                                    {'id': 'a@example.test', 'defaultLocale': {'name': 'Same'}},
                                    {'id': 'a@example.test', 'defaultLocale': {'name': 'Same'}},
                                    {'id': 'b@example.test', 'defaultLocale': {'name': 'First'}},
                                    {'id': 'b@example.test', 'defaultLocale': {'name': 'Second'}}])
            stores = [self._store(one, 'x1', f'moz-extension://{UUID_A}'),
                      self._store(one, 'x2', f'moz-extension://{UUID_B}')]
            files = [str(p) for p in stores] + [str(one/'prefs.js'), str(one/'extensions.json')]

            class Context:
                def get_files_found(self):
                    return files

                def get_relative_path(self, path):
                    return str(pathlib.Path(path).relative_to(root))
            context = Context()

            def read():
                with patch.object(idb, 'logfunc'), patch.object(firefox_settings, 'logfunc'):
                    rows, _ = idb.read_indexeddb(context, 'Firefox IndexedDB',
                                                 firefox_settings.extension_names(context))
                return sorted((row[1], row[2]) for row in rows)
            self.assertEqual(read(), [('a@example.test', 'Same'), ('b@example.test', '')])
            raw = (one/'extensions.json').read_bytes().replace(b'Same', b'S\xffme')
            (one/'extensions.json').write_bytes(raw)
            self.assertEqual(read(), [('a@example.test', ''), ('b@example.test', '')])

    def test_without_names_rows_keep_their_shape(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            one = self._profile(root, 'aa11.default-release', {'a@example.test': UUID_A}, [])
            store = self._store(one, f'moz-extension+++{UUID_A}', f'moz-extension://{UUID_A}')

            class Context:
                def get_files_found(self):
                    return [str(store)]

                def get_relative_path(self, path):
                    return str(pathlib.Path(path).relative_to(root))
            with patch.object(idb, 'logfunc'):
                rows, _ = idb.read_indexeddb(Context(), 'Firefox IndexedDB')
            self.assertEqual(len(rows[0]), 9)


if __name__ == '__main__':
    unittest.main()
