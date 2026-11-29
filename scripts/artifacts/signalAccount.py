__artifacts_v2__ = {
    "signalAccount": {
        "name": "Signal Account & Application",
        "description": "Account and client settings for each Signal Desktop "
                       "profile, from the items table of its database and from "
                       "config.json and ephemeral.json. Includes the linked device "
                       "name and the time the client stored for this linked "
                       "device record.",
        "author": "@AlexisBrignoni",
        "creation_date": "2026-07-26",
        "last_update_date": "2026-11-29",
        "requirements": "PyCryptodome; the Signal Safe Storage password (macOS), the "
                        "keyring secret (Linux) or the 64-character database key, for the "
                        "account fields",
        "category": "Messaging",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Each sql/db.sqlite in the extraction is treated as one Signal Desktop profile. "
                 "A plaintext key or encryptedKey is read only from the config.json under that "
                 "profile's folder. Every key or credential supplied is tried on each profile until "
                 "one authenticates its database. "
                 "Source File names the profile each row came from. A db.sqlite held again under "
                 "System/Volumes/Data or System/Volumes/Update/mnt1 with identical bytes, and an "
                 "identical db.sqlite-wal, is read once. This is in the code and its unit tests and "
                 "was not exercised on a sample. On signal_macos_needed copied under two "
                 "users with no credential, each profile got its own Not opened row. Opening two "
                 "profiles with different keys is in the code and its unit tests and has not been "
                 "exercised on a sample. A database that opens but whose items table cannot be read "
                 "gets its Database row and record totals and no account rows, and the reason is in "
                 "the log. This is in the code and its unit tests and was not exercised on a sample. "
                 "Key material is reported by item name when present. Its values are not printed. "
                 "No row means no such item was read, which includes a database whose items table "
                 "could not be read. The items table can hold the account password, master key, "
                 "profile key and storage keys. config.json and ephemeral.json are reported even "
                 "when no credential is available. When an extraction holds the same "
                 "file at its own path and again under System/Volumes/Data or "
                 "System/Volumes/Update/mnt1, a value both copies hold is reported once, "
                 "with both files in Source File. This is in the code and its unit tests and was "
                 "not exercised on a Signal sample." " db.sqlite-wal is staged with the database and the frames up to its last "
                 "commit marker are decrypted over it, so that records committed only to the write-ahead log "
                 "can be read. That replay is in the code but has not been exercised on any "
                 "sample available to the author: none holds both a log and the credential "
                 "that opens it. Each item label follows the code that writes that item in "
                 "Signal Desktop at commit 01e59719454fec204b3f7902fb663d68419848c9 "
                 "(2026-11-19); older versions were not compared. In that source the account ACI "
                 "and the phone number are each stored followed by a dot and this device's ID, "
                 "Last Contact Sync is written when a contact sync finishes (a one-contact update "
                 "writes it too), Device Created is the creation time the client decrypted from "
                 "Signal's device list for this device, and Backup Tier 200 is named Free and 201 "
                 "Paid; another number is reported as stored and that source gives it no name. "
                 "The ACI, phone number and Backup Tier values are reported without splitting or "
                 "translating them. The two time items are converted from milliseconds to UTC. "
                 "List values are shown as JSON, cut at 500 characters.",
        "paths": (
            '*/Signal*/sql/db.sqlite*',
            '*/Signal*/config.json',
            '*/Signal*/ephemeral.json',
            '*/signal_password.txt',
            '*/signal-keychain.txt',
            '*/signal_db_key.txt',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "user",
        "sample_data": {
            "signal_macos": "Signal Desktop macOS, credential supplied | 35 rows",
        },
    },
}

import json
import os

from scripts import signal_desktop
from scripts.ilapfuncs import artifact_processor, logfunc
from scripts.macos_plists import fold_view_rows

# Items whose value is key material or a credential. Their presence is
# evidence the account is registered; their value would allow impersonation.
_SECRET_ITEMS = {
    "password", "masterKey", "profileKey", "storageKey", "accountEntropyPool",
    "backupMediaRootKey", "identityKeyMap", "storageCredentials", "groupCredentials",
    "callLinkAuthCredentials", "senderCertificate", "senderCertificateNoE164",
    "usernameLink", "manifestRecordIkm", "signedKeyId", "subscriberId",
}

# Items worth reporting by value, with a readable label. Each label follows the writer of
# that item in Signal Desktop at commit 01e59719454fec204b3f7902fb663d68419848c9
# (writers in ts/textsecure/storage/User.dom.ts, ts/util/onDeviceNameChangeSync.preload.ts,
# ts/services/contactSync.preload.ts, ts/textsecure/AccountManager.preload.ts,
# ts/services/storageRecordOps.preload.ts, ts/textsecure/MessageReceiver.preload.ts and
# ts/util/backupSubscriptionData.preload.ts; types in ts/types/StorageKeys.std.ts and
# ts/services/backups/types.std.ts).
_REPORTED_ITEMS = {
    "uuid_id": "Account ACI and Device ID (aci.device)",
    "pni": "Account Phone Number Identity (PNI)",
    "number_id": "Phone Number and Device ID (number.device)",
    "device_name": "Linked Device Name",
    "deviceCreatedAt": "Device Created",
    "regionCode": "Region Code",
    "synced_at": "Last Contact Sync",
    "unreadCount": "Unread Count",
    "universalExpireTimer": "Default Disappearing Timer (s)",
    "phoneNumberSharingMode": "Phone Number Sharing",
    "phoneNumberDiscoverability": "Phone Number Discoverability",
    "read-receipt-setting": "Read Receipts Enabled",
    "typingIndicators": "Typing Indicators Enabled",
    "sealedSenderIndicators": "Sealed Sender Indicators Enabled",
    "linkPreviews": "Link Previews Enabled",
    "hasStoriesDisabled": "Stories Disabled",
    "backupTier": "Backup Tier",
    "blocked": "Blocked Phone Numbers",
    "blocked-uuids": "Blocked Service IDs",
    "blocked-groups": "Blocked Groups",
    "pinnedConversationIds": "Pinned Conversations",
    "emojiSkinToneDefault": "Default Emoji Skin Tone",
    "keepMutedChatsArchived": "Keep Muted Chats Archived",
}

_TIMESTAMP_ITEMS = {"deviceCreatedAt", "synced_at"}


def _read_json(path):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            return json.load(handle)
    except (OSError, ValueError):
        return None


def _profile_database(files_found, add, relative):
    """Add the rows of one profile's database, or the reason it was not opened.

    Returns the path the Database row names: the database when it opened, else the
    config.json or database the row points to."""
    connection, note = signal_desktop.open_database(files_found, log=logfunc)
    database_path = next(iter(signal_desktop.database_files(files_found)), "")
    if connection is None:
        signal_desktop.explain(note, logfunc)
        config_path = next(iter(signal_desktop.config_files(files_found)), "")
        add("Database", f"Not opened: {note}", config_path or database_path or "config.json")
        return config_path or database_path

    add("Database", f"Opened, {note}", database_path)

    present_secrets = []
    try:
        items = connection.execute("SELECT id, json FROM items").fetchall()
    # Deliberately broad: a profile without this table must not stop the others.
    except Exception as ex:  # pylint: disable=broad-exception-caught
        logfunc("Signal Account & Application: the items table could not be read in "
                f"{relative(database_path)} ({ex}).")
        items = []
    for item_id, blob in items:
        try:
            value = json.loads(blob).get("value")
        except (ValueError, TypeError):
            continue
        if item_id in _SECRET_ITEMS:
            if value:
                present_secrets.append(item_id)
            continue
        label = _REPORTED_ITEMS.get(item_id)
        if not label:
            continue
        if item_id in _TIMESTAMP_ITEMS:
            add(label, signal_desktop.js_ms_to_datetime(value), database_path)
        elif isinstance(value, (list, dict)):
            add(label, json.dumps(value)[:500], database_path)
        else:
            add(label, value, database_path)

    if present_secrets:
        add("Key Material Present (values withheld)",
            ", ".join(sorted(present_secrets)), database_path)

    for label, query in (
            ("Conversations", "SELECT COUNT(*) FROM conversations"),
            ("Messages", "SELECT COUNT(*) FROM messages"),
            ("Attachments", "SELECT COUNT(*) FROM message_attachments"),
            ("Calls", "SELECT COUNT(*) FROM callsHistory"),
            ("Protocol Sessions", "SELECT COUNT(*) FROM sessions")):
        try:
            add(f"Records: {label}", connection.execute(query).fetchone()[0], database_path)
        # Deliberately broad: a missing table must not stop the summary.
        except Exception:  # pylint: disable=broad-exception-caught
            continue

    connection.close()
    return database_path


@artifact_processor
def signalAccount(context):
    data_headers = ("Property", "Value", "Source File")
    data_list = []
    files_found = [str(f) for f in context.get_files_found()]
    source_path = ""

    def add(prop, value, path):
        if value not in (None, "", [], {}):
            data_list.append((prop, str(value), context.get_relative_path(path)))

    # Unencrypted profile files first, so the artifact still reports something
    # useful when no credential was supplied.
    for file_found in files_found:
        name = os.path.basename(file_found)
        if name == "config.json":
            config = _read_json(file_found)
            if not isinstance(config, dict):
                continue
            source_path = source_path or file_found
            if config.get("key"):
                add("Database Key Storage", "Plaintext 'key' in config.json",
                    file_found)
            if config.get("encryptedKey"):
                add("Database Key Storage", "'encryptedKey', wrapped with the OS "
                    "credential store", file_found)
            for setting in ("mediaPermissions", "mediaCameraPermissions"):
                if setting in config:
                    add(f"Setting: {setting}", config[setting], file_found)
        elif name == "ephemeral.json":
            ephemeral = _read_json(file_found)
            if not isinstance(ephemeral, dict):
                continue
            source_path = source_path or file_found
            for key in ("theme-setting", "spell-check", "localeOverride", "system-tray-setting"):
                if key in ephemeral:
                    add(f"Setting: {key}", ephemeral[key], file_found)
            window = ephemeral.get("window") or {}
            if window:
                add("Window Bounds",
                    f"{window.get('width')}x{window.get('height')} "
                    f"at x={window.get('x')} y={window.get('y')} "
                    f"maximized={window.get('maximized')}", file_found)

    sources = []
    for profile_files in signal_desktop.profiles(context, files_found):
        row_source = _profile_database(profile_files, add, context.get_relative_path)
        if row_source and row_source not in sources:
            sources.append(row_source)
    source_path = "\n".join(sources) or source_path

    # one value held by two volume views of the same file is reported once
    data_list = fold_view_rows(data_list)
    logfunc(f"Signal Account & Application: {len(data_list)} property value(s).")
    return data_headers, data_list, source_path
