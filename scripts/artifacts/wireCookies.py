__artifacts_v2__ = {
    "wireCookies": {
        "name": "Wire Cookies",
        "description": "Cookies for wire.com and its subdomains from the Wire desktop app's network "
                       "stores "
                       "(Network/Cookies, main profile and Electron partitions), "
                       "including the cookie named 'zuid', with its creation, "
                       "expiry and last-access times. Only the length of each cookie's stored "
                       "encrypted value is reported; cookie values are not decrypted here.",
        "author": "@AlexisBrignoni",
        "creation_date": "2026-07-23",
        "last_update_date": "2026-12-07",
        "requirements": "none",
        "category": "Messaging",
        "platforms": ("Windows",),
        "notes": "Only cookies whose host is wire.com or one of its subdomains are "
                 "reported, and only from cookie stores under a folder named Wire. Encrypted "
                 "Value Length counts the stored bytes of encrypted_value, whether SQLite holds "
                 "that value as a BLOB or as TEXT.",
        "paths": ('*/Wire/*Network/Cookies',),
        "sample_data": {
            "wire_win": "Windows, version not recorded | 1 row",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 0 rows (no Wire profile folder)",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (no Wire profile folder)",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (no Wire profile folder)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (no member matches the declared paths)",
        },
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "circle",
    },
}

import os
import sqlite3
from datetime import datetime, timezone

from scripts.ilapfuncs import (artifact_processor, logfunc,
                               open_sqlite_db_readonly)

# Chromium/WebKit timestamps: microseconds since 1601-01-01 UTC.
_CHROME_EPOCH_OFFSET = 11644473600


def _chrome_us_to_dt(value):
    try:
        us = int(value)
    except (ValueError, TypeError):
        return ""
    if us <= 0:
        return ""
    try:
        return datetime.fromtimestamp(us / 1_000_000 - _CHROME_EPOCH_OFFSET,
                                      tz=timezone.utc)
    except (OSError, OverflowError, ValueError):
        return ""


def _source_label(path):
    parts = path.replace("\\", "/").split("/")
    if "Partitions" in parts:
        i = parts.index("Partitions")
        if i + 1 < len(parts):
            return f"Partition {parts[i + 1]}"
    return "Default profile"


@artifact_processor
def wireCookies(context):
    data_list = []
    source_paths = []
    parsed = set()

    for file_found in context.get_files_found():
        file_found = str(file_found)
        if os.path.basename(file_found) != "Cookies":
            continue
        real = os.path.realpath(file_found)
        if real in parsed:
            continue
        parsed.add(real)

        con = open_sqlite_db_readonly(file_found)
        if con is None:
            continue
        try:
            cur = con.cursor()
            cur.execute("""
                SELECT host_key, name, path, creation_utc, expires_utc,
                       last_access_utc, is_secure, is_httponly,
                       length(CAST(encrypted_value AS BLOB))
                FROM cookies
                WHERE host_key = 'wire.com' OR host_key LIKE '%.wire.com'
                ORDER BY host_key, name
            """)
            rows = cur.fetchall()
            con.close()
        except sqlite3.Error as ex:
            logfunc(f"Wire cookies: could not read '{file_found}': {ex}")
            continue

        if rows:
            source_paths.append(file_found)
        label = _source_label(file_found)
        for (host, name, path, created, expires, last_access,
             secure, httponly, enc_len) in rows:
            data_list.append((
                label,
                host,
                name,
                path,
                _chrome_us_to_dt(created),
                _chrome_us_to_dt(expires),
                _chrome_us_to_dt(last_access),
                "Yes" if secure else "",
                "Yes" if httponly else "",
                enc_len or 0,
            ))

    data_headers = (
        "Source", "Host", "Name", "Path", ("Created", "datetime"),
        ("Expires", "datetime"), ("Last Access", "datetime"), "Secure",
        "HttpOnly", "Encrypted Value Length",
    )
    return data_headers, data_list, '\n'.join(source_paths)
