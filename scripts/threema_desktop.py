"""Shared read-only handling for Threema Desktop databases.

Threema Desktop stores its application data in a SQLCipher 4 database named
``threema.sqlite``.  This module opens it from one of three examiner-supplied
inputs: the profile's local password, from which the database key is recovered by
running the Argon2id key derivation over keystorage.bin (see
``scripts/threema_keystorage.py``); the 64-character hexadecimal database key
directly; or an already-decrypted SQLite copy.  It never writes to the evidence.

Schema and cipher settings were validated against Threema Desktop source at
commit 93a6615c5567f0cf8371619dc1a5e888eed1d0b6.
"""

import atexit
import hashlib
import os
import re
import sqlite3
import tempfile
from datetime import datetime, timedelta, timezone

from scripts import threema_keystorage
from scripts.ilapfuncs import get_sqlite_db_path, logfunc

_RAW_KEY_RE = re.compile(r"^[0-9a-fA-F]{64}$")
_FILE_ID_RE = re.compile(r"^[0-9a-f]{48}$")
_SQLITE_MAGIC = b"SQLite format 3\x00"
_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)

PAGE_SIZE = 4096
HMAC_ALGORITHM = "sha512"
KDF_ALGORITHM = "sha512"
FILE_CHUNK_SIZE = 1024 * 1024
FILE_TAG_SIZE = 16

CREDENTIAL_FILENAMES = (
    "threema-key.txt",
    "threema_key.txt",
    "threema-db-key.txt",
    "threema_db_key.txt",
)

_decrypted_cache = {}
_explained = set()


def _remove_decrypted_copies():
    """Delete temporary plaintext databases when the process exits."""
    for path, _how in set(_decrypted_cache.values()):
        try:
            os.remove(path)
        except OSError:
            pass


atexit.register(_remove_decrypted_copies)


def clear_decrypted_copies():
    """Forget and delete this run's decrypted copies, so the next run decrypts afresh."""
    _remove_decrypted_copies()
    _decrypted_cache.clear()


def timestamp(value):
    """Convert a Unix millisecond timestamp, leaving zero and invalid values blank."""
    if value in (None, "", 0) or isinstance(value, bool):
        return ""
    try:
        seconds, milliseconds = divmod(int(value), 1000)
        return _EPOCH + timedelta(seconds=seconds, milliseconds=milliseconds)
    except (TypeError, ValueError, OverflowError):
        return ""


def blob_hex(value):
    """Render an identifier blob without interpreting its byte order."""
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.hex()
    return str(value)


def stored_file_paths(files_found):
    """Map Threema file IDs to encrypted files in data/files/<prefix>/<id>."""
    found = {}
    for candidate in files_found:
        path = str(candidate)
        normalized = path.replace("\\", "/")
        parts = normalized.split("/")
        name = parts[-1]
        if (_FILE_ID_RE.fullmatch(name)
                and len(parts) >= 4 and parts[-4:-2] == ["data", "files"]
                and parts[-2] == name[:2]):
            found.setdefault(name, path)
    return found


def decrypt_stored_file(path, file_id, key, plaintext_size, storage_version):
    """Decrypt and authenticate a version-1 Threema local file.

    Returns ``(bytes, status)``. No partial plaintext is returned when a chunk
    fails authentication or the stored length does not match the database.
    """
    if storage_version != 1:
        return None, f"Unsupported storage format ({storage_version})"
    if not isinstance(key, bytes) or len(key) != 32:
        return None, "Invalid file encryption key"
    if not isinstance(file_id, str) or len(file_id) != 48:
        return None, "Invalid local file ID"
    try:
        size = int(plaintext_size)
    except (TypeError, ValueError):
        return None, "Invalid plaintext size"
    if size < 0:
        return None, "Invalid plaintext size"
    try:
        with open(path, "rb") as handle:
            encrypted = handle.read()
    except OSError:
        return None, "Local file not readable"
    if size == 0:
        return (b"", "Authenticated") if not encrypted else (None, "Stored length mismatch")

    from Crypto.Cipher import AES
    chunks, offset, remaining = [], 0, size
    count = (size + FILE_CHUNK_SIZE - 1) // FILE_CHUNK_SIZE
    suffix = bytes.fromhex(file_id[-8:])
    try:
        for index in range(1, count + 1):
            plain_length = min(FILE_CHUNK_SIZE, remaining)
            stored_length = plain_length + FILE_TAG_SIZE
            block = encrypted[offset:offset + stored_length]
            if len(block) != stored_length:
                return None, "Stored length mismatch"
            last = index == count
            nonce = suffix + index.to_bytes(4, "big") + b"\x00\x00\x00" + bytes([last])
            cipher = AES.new(key, AES.MODE_GCM, nonce=nonce, mac_len=FILE_TAG_SIZE)
            chunks.append(cipher.decrypt_and_verify(block[:-FILE_TAG_SIZE], block[-FILE_TAG_SIZE:]))
            offset += stored_length
            remaining -= plain_length
    except (ValueError, OverflowError):
        return None, "Authentication failed"
    if offset != len(encrypted):
        return None, "Stored length mismatch"
    return b"".join(chunks), "Authenticated"


def is_plaintext_sqlite(path):
    try:
        with open(path, "rb") as handle:
            return handle.read(16) == _SQLITE_MAGIC
    except OSError:
        return False


def database_files(files_found):
    """Yield each main database once, excluding sidecars."""
    seen = set()
    for candidate in files_found:
        path = str(candidate)
        if os.path.basename(path) != "threema.sqlite":
            continue
        real = os.path.realpath(path)
        if real not in seen:
            seen.add(real)
            yield path


def _read_text(path, limit=4096):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            return handle.read(limit).strip()
    except OSError:
        return ""


def _as_tuple(value):
    if not value:
        return ()
    return tuple(value) if isinstance(value, (list, tuple)) else (value,)


def _supplied_secrets():
    """(raw-key values, password values) supplied by the examiner, each a tuple.

    Several may be given, one per profile to open, and each is tried on every profile.
    """
    try:
        from scripts.context import Context
        return (_as_tuple(Context.get_app_secret("threema")),
                _as_tuple(Context.get_app_secret("threema_password")))
    except (ImportError, AttributeError):
        return (), ()


def _keystorage_paths(files_found, database_path=None):
    """The keystorage.bin files to try for a database.

    Threema Desktop keeps keystorage.bin in the folder that holds threema.sqlite. When the
    database's own folder has one, only that one is tried: another profile's key storage
    would give another profile's key. Otherwise every keystorage.bin found is tried.
    """
    names = {name.lower() for name in threema_keystorage.KEYSTORAGE_FILENAMES}
    found = [str(path) for path in files_found if os.path.basename(str(path)).lower() in names]
    if database_path:
        folder = os.path.dirname(str(database_path))
        beside = [path for path in found if os.path.dirname(path) == folder]
        if beside:
            return beside
    return found


def candidate_keys(files_found, database_path=None, relative=None):
    """Return (candidates, reason): every database key to try, as (key hex, source).

    A 64-character hexadecimal key supplied directly (``--threema-key``, the GUI
    button, or a credential text file) is a candidate as is. A password supplied
    (``--threema-password``, or a non-hex value given to the key input) is run through
    the Argon2id KDF of keystorage.bin, and the key it unwraps is a candidate. Each
    candidate is only a candidate until it authenticates the database. When the list is
    empty, reason says why. relative, when given, turns a file path into the one the
    report shows, so a source names which credential file or keystorage.bin it came from.
    """
    supplied_keys, supplied_passwords = _supplied_secrets()

    def name(path):
        return relative(path) if relative else os.path.basename(path)
    candidates = []

    def add(key_hex, source):
        if key_hex.lower() not in [known for known, _source in candidates]:
            candidates.append((key_hex.lower(), source))

    raw_candidates = [("--threema-key", value) for value in supplied_keys]
    for candidate in files_found:
        path = str(candidate)
        if os.path.basename(path).lower() in CREDENTIAL_FILENAMES:
            raw_candidates.append((name(path), _read_text(path)))
    for source, value in raw_candidates:
        value = value.strip()
        if _RAW_KEY_RE.fullmatch(value):
            add(value, source)

    password_candidates = [("--threema-password", value) for value in supplied_passwords]
    # A value handed to the key input that is not a raw key may be the password.
    password_candidates += [("--threema-key", value) for value in supplied_keys
                            if not _RAW_KEY_RE.fullmatch(value.strip())]
    keystores = _keystorage_paths(files_found, database_path)
    last = ""
    if password_candidates and keystores:
        last = "the password did not recover the key"
        for keystore in keystores:
            try:
                with open(keystore, "rb") as handle:
                    data = handle.read()
            except OSError as exc:
                last = f"keystorage.bin could not be read: {exc}"
                continue
            for source, password in password_candidates:
                try:
                    key, _identity = threema_keystorage.unwrap_database_key(data, password)
                except threema_keystorage.ThreemaKeystorageError as exc:
                    last = str(exc)
                    continue
                add(key.hex(), f"{source} + {name(keystore)}")
    if candidates:
        return candidates, ""
    if last:
        if len(password_candidates) > 1:
            return candidates, f"no supplied password recovered the key ({last})"
        return candidates, last
    if password_candidates:
        return candidates, "a Threema password was supplied but keystorage.bin was not found"
    if raw_candidates:
        return candidates, ("the supplied value is not a 64-character hexadecimal database key "
                            "or a password")
    return candidates, ("the encrypted database needs the Threema Desktop app password, first set when "
                        "the desktop app was linked (supply it with "
                        "--threema-password and DLEAPP unwraps keystorage.bin) or the "
                        "64-character hexadecimal database key (with --threema-key)")


def resolve_database_key(files_found, database_path=None):
    """Return (database key hex, source) for the first candidate, or (None, reason)."""
    candidates, reason = candidate_keys(files_found, database_path)
    if not candidates:
        return None, reason
    return candidates[0]


def explain(reason):
    """Log a shared opening condition once per run."""
    if reason not in _explained:
        _explained.add(reason)
        logfunc(f"Threema Desktop: {reason}.")


def open_database(path, files_found, relative=None):
    """Open one database read-only, decrypting to a temporary copy when needed.

    relative is passed to candidate_keys, so the opening method names its files as the
    report does."""
    if is_plaintext_sqlite(path):
        try:
            return sqlite3.connect(f"file:{get_sqlite_db_path(path)}?mode=ro", uri=True), "already decrypted"
        except sqlite3.Error as exc:
            return None, f"the decrypted database could not be opened: {exc}"

    real = os.path.realpath(path)
    # A copy decrypted earlier is reused only with the same secrets, the credential files
    # in the extraction included: the window runs several times in one process, and a
    # secret given for one run must not open the next.
    cache_key = (real, _supplied_secrets(), tuple(
        (str(candidate), _read_text(str(candidate))) for candidate in files_found
        if os.path.basename(str(candidate)).lower() in CREDENTIAL_FILENAMES))
    cached = _decrypted_cache.get(cache_key)
    if cached and os.path.isfile(cached[0]):
        try:
            return sqlite3.connect(f"file:{get_sqlite_db_path(cached[0])}?mode=ro", uri=True), cached[1]
        except sqlite3.Error:
            pass

    candidates, reason = candidate_keys(files_found, path, relative)
    if not candidates:
        return None, reason

    from scripts.sqlcipher_decrypt import decrypt_sqlcipher_db
    digest = hashlib.sha1(real.encode("utf-8", "replace")).hexdigest()[:12]
    folder = os.path.join(tempfile.gettempdir(), "dleapp_threema")
    os.makedirs(folder, mode=0o700, exist_ok=True)
    output = os.path.join(folder, f"threema_{digest}.sqlite")
    how = ""
    failure = "the supplied key did not authenticate the database"
    for key_hex, source in candidates:
        try:
            pages, verified = decrypt_sqlcipher_db(
                path, key_hex, output, page_size=PAGE_SIZE,
                hmac_algorithm=HMAC_ALGORITHM, kdf_algorithm=KDF_ALGORITHM,
                raw_key=True, apply_wal=True)
        except Exception as exc:  # pylint: disable=broad-exception-caught
            failure = f"the database could not be decrypted: {exc}"
            continue
        if pages and verified:
            how = source
            break
    if not how:
        try:
            os.remove(output)
        except OSError:
            pass
        if len(candidates) > 1 and failure.startswith("the supplied key"):
            failure = (f"none of the {len(candidates)} candidate keys authenticated "
                       "the database")
        return None, failure

    _decrypted_cache[cache_key] = (output, how)
    try:
        return sqlite3.connect(f"file:{get_sqlite_db_path(output)}?mode=ro", uri=True), how
    except sqlite3.Error as exc:
        return None, f"the decrypted database could not be opened: {exc}"


def columns(db, table):
    """Return column names from a fixed internal table identifier."""
    try:
        return {row[1] for row in db.execute(f'PRAGMA table_info("{table}")')}
    except sqlite3.Error:
        return set()


def optional(db, table, names, alias=""):
    """Build fixed-name SELECT expressions that tolerate schema revisions."""
    present = columns(db, table)
    prefix = f"{alias}." if alias else ""
    return ", ".join(
        f'{prefix}"{name}" AS "{name}"' if name in present else f'NULL AS "{name}"'
        for name in names)


def read_databases(context, reader, label):
    """Run a reader against every profile database and append source provenance."""
    files_found = [str(path) for path in context.get_files_found()]
    output, sources = [], []
    for path in database_files(files_found):
        db, note = open_database(path, files_found, relative=context.get_relative_path)
        if db is None:
            explain(note)
            continue
        db.row_factory = sqlite3.Row
        try:
            rows = list(reader(db))
        except (sqlite3.Error, ValueError, TypeError, OverflowError) as exc:
            logfunc(f"{label}: could not read database: {exc}")
            continue
        finally:
            db.close()
        relative = context.get_relative_path(path)
        output.extend(tuple(row) + (relative,) for row in rows)
        sources.append(path)
    logfunc(f"{label}: {len(output)} row(s).")
    return output, "\n".join(sources)
