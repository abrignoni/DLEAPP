"""Pin that scripts/artifacts/windowsChromiumCookies.py reads encrypted_value as stored bytes.

SQLite can hold a value of the BLOB column encrypted_value with the TEXT storage class. Chromium's
Cookies schema 23 to 24 upgrade writes it that way (BindString in sqlite_persistent_cookie_store.cc,
line 1400 at bcf73217bfaf1adb3b51ba42dbfc9c396e8dc1c7). The profile stores are opened with a
text_factory that decodes TEXT to str, so the artifact has to ask SQLite for the bytes.

Values are encrypted here with a fixed key, and each ciphertext is built to hold a byte that is not
UTF-8 and a NUL, so a str round trip or a cut at the NUL would not verify.
"""
import contextlib
import hashlib
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

from Crypto.Cipher import AES

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from scripts.artifacts import windowsChromiumCookies as cookies  # pylint: disable=wrong-import-position

KEY = bytes(range(32))
HOST = '.example.test'
USER_DATA = 'Users/kd/AppData/Local/Microsoft/Edge/User Data'


def _encrypt(prefix, text):
    """prefix + nonce + ciphertext + tag, with a 0xFF and a 0x00 in the nonce."""
    nonce = b'\xff\x00' + bytes(10)
    cipher = AES.new(KEY, AES.MODE_GCM, nonce=nonce)
    body, tag = cipher.encrypt_and_digest(hashlib.sha256(HOST.encode()).digest() + text.encode())
    return prefix + nonce + body + tag


class EncryptedValueStorageClassTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()  # pylint: disable=consider-using-with
        self.root = pathlib.Path(self._tmp.name)
        self.store = self.root / USER_DATA / 'Default' / 'Network' / 'Cookies'
        self.store.parent.mkdir(parents=True)

    def tearDown(self):
        self._tmp.cleanup()

    def _write(self, rows):
        """rows: (name, encrypted bytes, 'text' or 'blob')."""
        with contextlib.closing(sqlite3.connect(self.store)) as db:
            with db:
                db.execute('CREATE TABLE meta (key TEXT, value TEXT)')
                db.execute("INSERT INTO meta VALUES ('version', '24')")
                db.execute('CREATE TABLE cookies (creation_utc INTEGER, host_key TEXT, name TEXT, '
                           'path TEXT, expires_utc INTEGER, last_access_utc INTEGER, '
                           'is_secure INTEGER, is_httponly INTEGER, encrypted_value BLOB)')
                for name, value, storage in rows:
                    cast = 'CAST(? AS TEXT)' if storage == 'text' else '?'
                    db.execute(f"INSERT INTO cookies VALUES (0, ?, ?, '/', 0, 0, 1, 0, {cast})",
                               (HOST, name, value))
                stored = dict(db.execute('SELECT name, typeof(encrypted_value) FROM cookies'))
        self.assertEqual(stored, {name: storage for name, _value, storage in rows})

    def _run(self):
        context = SimpleNamespace(
            get_files_found=lambda: [str(self.store)],
            get_relative_path=lambda p: pathlib.Path(p).relative_to(self.root).as_posix())
        with mock.patch.object(cookies, 'recover_os_keys',
                               lambda _context, _label: (None, {USER_DATA: KEY})):
            headers, rows, _source = cookies.windowsChromiumCookies.__wrapped__(context)
        return {row['Name']: row for row in (dict(zip(_names(headers), row)) for row in rows)}

    def test_text_and_blob_values_both_decrypt(self):
        self._write([('as_blob', _encrypt(b'v10', 'blob value'), 'blob'),
                     ('as_text', _encrypt(b'v10', 'text value'), 'text')])
        rows = self._run()
        self.assertEqual(
            {name: (row['Value'], row['Scheme'], row['Status']) for name, row in rows.items()},
            {'as_blob': ('blob value', 'v10', 'recovered'),
             'as_text': ('text value', 'v10', 'recovered')})

    def test_text_app_bound_value_is_reported(self):
        self._write([('app_bound', _encrypt(b'v20', 'unread'), 'text')])
        row = self._run()['app_bound']
        self.assertEqual((row['Value'], row['Scheme'], row['Status']),
                         ('', 'v20', 'app-bound (v20) not decrypted'))

    def test_empty_text_value_gives_no_row(self):
        self._write([('empty', b'', 'text')])
        self.assertEqual(self._run(), {})


def _names(headers):
    return [header[0] if isinstance(header, tuple) else header for header in headers]


if __name__ == '__main__':
    unittest.main()
