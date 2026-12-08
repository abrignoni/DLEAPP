"""Pin that the Wire and Roblox cookie artifacts size encrypted_value in stored bytes.

SQLite can hold a value of the BLOB column encrypted_value with the TEXT storage class, and
length() of a TEXT value counts characters up to the first NUL. The value here holds a byte that
is not UTF-8 and a NUL, and is written once as TEXT and once as BLOB.
"""
import contextlib
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from types import SimpleNamespace

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts import robloxWebView2, wireCookies  # pylint: disable=wrong-import-position

VALUE = b'v10\xff\x00' + bytes(range(1, 20))


class CookieValueLengthTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()  # pylint: disable=consider-using-with
        self.root = pathlib.Path(self._tmp.name)
        self.store = self.root / 'Wire' / 'Network' / 'Cookies'
        self.store.parent.mkdir(parents=True)
        with contextlib.closing(sqlite3.connect(self.store)) as db:
            with db:
                db.execute('CREATE TABLE cookies (creation_utc INTEGER, host_key TEXT, '
                           'name TEXT, path TEXT, expires_utc INTEGER, '
                           'last_access_utc INTEGER, last_update_utc INTEGER, '
                           'is_secure INTEGER, is_httponly INTEGER, samesite INTEGER, '
                           'encrypted_value BLOB)')
                for name, bind in (('as_blob', '?'), ('as_text', 'CAST(? AS TEXT)')):
                    db.execute("INSERT INTO cookies VALUES (0, '.wire.com', ?, '/', 0, 0, 0, "
                               f"1, 0, 0, {bind})", (name, VALUE))
            stored = dict(db.execute('SELECT name, typeof(encrypted_value) FROM cookies'))
        self.assertEqual(stored, {'as_blob': 'blob', 'as_text': 'text'})

    def tearDown(self):
        self._tmp.cleanup()

    def _run(self, artifact):
        context = SimpleNamespace(
            get_files_found=lambda: [str(self.store)],
            get_relative_path=lambda p: pathlib.Path(p).relative_to(self.root).as_posix())
        headers, rows, _source = artifact.__wrapped__(context)
        names = [h[0] if isinstance(h, tuple) else h for h in headers]
        return {row[names.index('Name')]: dict(zip(names, row)) for row in rows}

    def test_wire_length_is_the_stored_byte_count(self):
        rows = self._run(wireCookies.wireCookies)
        self.assertEqual({name: row['Encrypted Value Length'] for name, row in rows.items()},
                         {'as_blob': len(VALUE), 'as_text': len(VALUE)})

    def test_roblox_size_and_hex_are_the_stored_bytes(self):
        rows = self._run(robloxWebView2.robloxWebView2Cookies)
        expected = (len(VALUE), VALUE.hex().upper())
        self.assertEqual(
            {name: (row['Encrypted Value Size (bytes)'], row['Encrypted Value (hex)'])
             for name, row in rows.items()},
            {'as_blob': expected, 'as_text': expected})


if __name__ == '__main__':
    unittest.main()
