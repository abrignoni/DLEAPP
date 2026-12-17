"""Reader for the Chromium Local Storage LevelDB store.

Local Storage lives in ``Local Storage/leveldb`` and holds one record per
``window.localStorage`` key::

    META:<origin>                     metadata about the origin
    _<origin>\\x00<encoded key>        the stored value

Both the key remainder and the value start with a byte naming their format:
0 is UTF-16LE and 1 is Latin-1; Chromium treats any other first byte as corrupt
(see ``local_storage_text`` in scripts/chromium/web_storage.py, which decodes them).
A key or value that does not decode is kept as hexadecimal, named in the record's
``undecoded`` field and counted in the run log.

Records are read straight out of the LevelDB table and log files rather than
through a compacted view, so superseded and deleted versions of a key come
back too. That history is where drafts and selection state accumulate.
"""

from scripts.chromium.web_storage import local_storage_text
from scripts.vendor.ccl import ccl_leveldb

_META_PREFIX = b"META:"


def _decode(data):
    """Decode a Local Storage key remainder or value by its format byte: (text, True), or (hex, False)."""
    return local_storage_text(data)


class StorageRecord:
    """One version of one Local Storage key."""

    __slots__ = ("origin", "key", "value", "sequence", "state", "source", "undecoded")

    def __init__(self, origin, key, value, sequence, state, source, undecoded=""):
        self.origin = origin
        self.key = key
        self.value = value
        self.sequence = sequence
        self.state = state
        self.source = source
        # "Key", "Value" or "Key, Value": the fields kept as hexadecimal because they did not decode
        self.undecoded = undecoded

    @property
    def is_live(self):
        """True when this is not a deletion tombstone."""
        return self.state != "Deleted"


def leveldb_folders(files_found, folder_name="leveldb"):
    """Return the distinct LevelDB folders represented in a file list."""
    import os

    folders = {}
    for file_found in files_found:
        parent = os.path.dirname(str(file_found))
        if folder_name and os.path.basename(parent) != folder_name:
            continue
        try:
            real = os.path.realpath(parent)
        except OSError:
            real = parent
        folders.setdefault(real, parent)
    return list(folders.values())


def read_records(leveldb_folder):
    """Yield every :class:`StorageRecord` in a Local Storage LevelDB folder."""
    database = ccl_leveldb.RawLevelDb(leveldb_folder)
    undecoded_count = 0
    for record in database.iterate_records_raw():
        raw_key = record.user_key
        if not raw_key or raw_key.startswith(_META_PREFIX):
            continue
        if not raw_key.startswith(b"_"):
            continue
        origin_bytes, separator, key_bytes = raw_key[1:].partition(b"\x00")
        if not separator:
            continue
        state = record.state.name if hasattr(record.state, "name") else str(record.state)
        key, key_ok = _decode(key_bytes)
        value, value_ok = _decode(record.value)
        undecoded = ", ".join(name for name, ok in (("Key", key_ok), ("Value", value_ok)) if not ok)
        undecoded_count += (not key_ok) + (not value_ok)
        yield StorageRecord(
            origin=origin_bytes.decode("utf-8", "replace"),
            key=key,
            value=value,
            sequence=record.seq,
            state=state,
            source=str(record.origin_file),
            undecoded=undecoded,
        )
    if undecoded_count:
        from scripts.ilapfuncs import logfunc  # pylint: disable=import-outside-toplevel

        shown = "/".join(str(leveldb_folder).replace("\\", "/").rstrip("/").split("/")[-5:])
        logfunc(f"Local Storage .../{shown}: {undecoded_count} key name(s) or value(s) that do not "
                "decode by their format byte kept as hexadecimal")
