__artifacts_v2__ = {
    "chromiumLocalStorageSites": {
        "name": "Chromium Local Storage Sites",
        "description": "Sites that kept data in the Local Storage of Google Chrome, Microsoft Edge, Brave, "
                       "Vivaldi, Opera, Chromium and webOS webbrowser profiles, one row per storage key and profile (a site, or a site under the top-level site it was stored under): "
                       "the last time the browser wrote the site's storage, the last access time Chromium "
                       "records, the recorded size and the number of stored keys.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-11-02",
        "last_update_date": "2026-12-17",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the Local Storage/leveldb folder of each profile of the browsers in this artifact's paths with the LevelDB reader in scripts/vendor/ccl, one row per storage key, which is the site that stored the data and, when the key is partitioned, the top-level site it was stored under. Chromium keeps a META:<storage key> record holding last_modified and size_bytes and, in newer builds, a METAACCESS:<storage key> record holding last_accessed, both times written by base::Time::ToInternalValue, microseconds since 1601-01-01 UTC (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/leveldb/local_storage_database.proto#L13-L24, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/leveldb/local_storage_leveldb.cc#L103-L131, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/base/time/time.h#L537). Last Modified is the time Chromium committed a change to the site's storage: it is stamped when a commit is made, and commits are delayed 5 seconds by default after a change and are limited to 60 an hour per storage area (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/local_storage_impl.cc#L133-L153, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/local_storage_impl.cc#L46-L59). Last Accessed is written once each time the storage area is loaded, at its first commit or, if nothing was committed, when the area is closed, which includes browser shutdown (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/local_storage_impl.cc#L85-L120); it is the time of that write, not of a page view. Last Accessed held no value on any row of the files from 2018 to early 2024 (lonewolf_win10, pc_mus_001_win11, ou_ransomware_server2022), whose files hold no METAACCESS record, and a value on every Live row of the 2024 and 2025 files (hexordia_mvs2025_win11, mvs2026_macbookpro_macos15). The source read is Chromium's at the commit cited; the files read, from 2018 to 2025, decode the same way. Site is the origin part of the storage key and Top-Level Site the site after ^0 in a partitioned key; a key carrying any other attribute (a nonce, the ancestor chain bit, an opaque top-level site) is shown whole in Site, as stored (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/third_party/blink/common/storage_key/storage_key.cc#L31-L100); no tested file held one. A site in this table can be a frame embedded in another page rather than a page loaded on its own, and a key that is not partitioned does not record which page embedded it. Of the Live rows, 25 of 79 on hexordia_mvs2025_win11, 38 of 109 on lonewolf_win10, 9 of 52 on pc_mus_001_win11, 10 of 27 on mvs2026_macbookpro_macos15 and 4 of 10 on ou_ransomware_server2022 name a site whose last two domain labels appear in no URL of that profile's History. State is Live when the newest META record is a value, and Emptied when it is a deletion. Chromium deletes the META and METAACCESS records when a commit finds the storage area empty (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/local_storage_impl.cc#L136-L140), and also when it clears an area not accessed or modified for 400 days (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/local_storage_impl.cc#L740-L765); clearing browsing data was not traced, and which cause applies is not recorded. Last Modified and Recorded Size are blank on an Emptied row, since the deletion carries no value. On the tested files no earlier META value survived for any Emptied key, and Stored Keys was 0 on every Emptied row. A row with no META record would show State No metadata record; no tested file held one. Recorded Size (bytes) is size_bytes as stored. Stored Keys counts the site's keys whose newest record is a value. Deletion Records counts the site's keys whose newest record is a deletion still in the files; LevelDB compaction removes deletions (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so 0 is not evidence that nothing was deleted. The keys and values a site stored are in Chromium Local Storage, one row per key; the site-specific artifacts (Discord, Slack, Wire and WhatsApp Web) read their own sites' keys. Browser, Profile and User come from the path, as in the other Chromium artifacts; Source File names the folder each row came from, since Browser, Profile and User do not separate two copies of one profile, which a logical extraction can hold under Users/ and System/Volumes/Data/Users/. A copy under the second path with the same files and bytes is read once; on mvs2026_macbookpro_macos15 the two copies were identical. On ou_ransomware_server2022 Source File and User separate the same two folders. Browser and Profile held one value on every row of lonewolf_win10 and mvs2026_macbookpro_macos15, which each hold one profile with Local Storage. User held one value on every row of hexordia_mvs2025_win11, lonewolf_win10, mvs2026_macbookpro_macos15 and pc_mus_001_win11, which each hold one home folder with Local Storage. Top-Level Site held no value on any row of lonewolf_win10 and pc_mus_001_win11, whose files hold no partitioned key. State held Live on all 10 rows of ou_ransomware_server2022. Not read: IndexedDB, Session Storage, File System and shared_proto_db; storage of Chromium extensions (Storage/ext); and the Local Storage of WebView2 and Electron apps, which sit in other applications' folders (on pc_mus_001_win11 two of them, in the Microsoft Teams package and a MicrosoftWindows.Client package, hold zero-filled stretches, which the LevelDB reader skips and logs while reading the rest), as in the other Chromium artifacts. Newer Chromium has a SQLite back end for this storage (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/sqlite/local_storage_sqlite.cc#L1); it is not read, and no member of a tested image's browser profiles is a Local Storage file outside leveldb/ except on cfreds_leakage_win7, which holds 11 .localstorage files of the older per-origin SQLite layout, each with a -journal; that layout is not read either."
        " Opera GX and 360 Safe Browser are read from their Windows user data folders, AppData/Roaming/Opera Software/Opera GX Stable and AppData/Roaming/360se6/User Data; on the known data windows11_arm_operagx_360se_known_20261107 (Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 on Windows 11, each opened three local test pages) this artifact gave 4 rows for Opera GX and 3 for 360 Safe Browser.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/Google/Chrome/*/Local Storage/leveldb/*',
            '*/.config/google-chrome/*/Local Storage/leveldb/*',
            '*/AppData/Local/Chromium/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/Chromium/*/Local Storage/leveldb/*',
            '*/.config/chromium/*/Local Storage/leveldb/*',
            '*/snap/chromium/common/chromium/*/Local Storage/leveldb/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Storage/leveldb/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Storage/leveldb/*',
            '*/.config/microsoft-edge/*/Local Storage/leveldb/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Storage/leveldb/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Storage/leveldb/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/Vivaldi/*/Local Storage/leveldb/*',
            '*/.config/vivaldi/*/Local Storage/leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Storage/leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Storage/leveldb/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Storage/leveldb/*',
            '*/.config/opera/*/Local Storage/leveldb/*',
            '*/webbrowser/chrome/*/Local Storage/leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/Local Storage/leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/Local Storage/leveldb/*',
            '*/AppData/Roaming/360se6/User Data/Local Storage/leveldb/*',
            '*/Library/Application Support/com.operasoftware.Opera/Local Storage/leveldb/*',
            '*/.config/opera/Local Storage/leveldb/*',
        ),
        "output_types": "standard",
        "artifact_icon": "database",
        "sample_data": {
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100, Microsoft Edge 131.0.2903.51 | 83 rows",
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 125 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge 108.0.1462.54 | 59 rows",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 28 rows",
            "ou_ransomware_server2022": "Windows Server 2022 build 20348, Microsoft Edge 118.0.2088.76 and 120.0.2210.144 | 10 rows",
            "ubuntu2604_arm64_chromium": "Ubuntu 26.04 LTS aarch64, Chromium 153.0.8010.47 (snap) and 154.0.8037.57 (Flatpak) | 0 rows (both Local Storage logs hold only the VERSION record)",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601 | 0 rows (no member under a browser profile's Local Storage/leveldb folder; 11 .localstorage files of the older layout are not read)",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (no member matches the declared paths)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (no member matches the declared paths)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 7 rows",
        },
    },
    "chromiumServiceWorkers": {
        "name": "Chromium Service Worker Registrations",
        "description": "Service workers registered in Google Chrome, Microsoft Edge, Brave, Vivaldi, Opera, "
                       "Chromium and webOS webbrowser profiles: the scope and script of each registration, "
                       "when the browser last checked the script for an update and when it received it, "
                       "including registrations whose record was deleted and is still readable.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-11-02",
        "last_update_date": "2026-11-08",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the Service Worker/Database folder of each Chromium-based browser profile with the LevelDB reader in scripts/vendor/ccl, one row per REG:<storage key>\\x00<registration id> record, a ServiceWorkerRegistrationData message (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/service_worker/service_worker_database.cc#L76-L77, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/service_worker/service_worker_database.proto#L26, fields at https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/service_worker/service_worker_database.proto#L239-L279). Scope and Script URL are scope_url and script_url as stored. Last Update Check is last_update_check_time and Script Response Time is script_response_time, the time the browser received the worker's main script, both microseconds since 1601-01-01 UTC (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/service_worker/service_worker_database.cc#L3046-L3051, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/service_worker/service_worker_database.proto#L253-L254, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/service_worker/service_worker_database.proto#L276-L279). Chromium sets the update check time when a registration or update fetched the script from the network or bypassed the cache, or when none was set (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/content/browser/service_worker/service_worker_register_job.cc#L1035-L1042). What starts an update was not traced, so Last Update Check is not evidence of a visit to the site. Script Response Time held no value on the 11 rows of lonewolf_win10 (Google Chrome, 2018), whose records lack the field, and a value on 17 of 19 rows of hexordia_mvs2025_win11 and 19 of 23 of mvs2026_macbookpro_macos15. State is Live when the newest version of the record is a value; Deleted, value kept when it is a deletion and an earlier version of the record is still readable, whose fields the row shows; and Deleted, key only when no earlier version survives (no tested file held one). Why a registration was deleted is not recorded. Site is the origin part of the storage key and Top-Level Site the site after ^0 in a partitioned key; a key with any other attribute is shown whole in Site, as stored (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/third_party/blink/common/storage_key/storage_key.cc#L31-L100). Top-Level Site held no value on any row of lonewolf_win10, pc_mus_001_win11 and ou_ransomware_server2022. State held Live on every row of lonewolf_win10 and pc_mus_001_win11. Browser and Profile held one value on every row of hexordia_mvs2025_win11, lonewolf_win10, mvs2026_macbookpro_macos15 and ou_ransomware_server2022. Not read: is_active, has_fetch_handler and the other registration fields, the cached script resources (RES, URES, PRES records) and the Service Worker CacheStorage folder, and the service workers of WebView2 and Electron apps. Browser, Profile and User come from the path; Source File names the folder each row came from, for the reason given in Chromium Local Storage Sites. On ou_ransomware_server2022 the 4 rows are one live and one deleted registration in each of two home folders, all four with the same scope, so Scope and Site held one value on all 4 rows there, and Source File and User separate the two folders."
        " Opera GX and 360 Safe Browser are read from their Windows user data folders, AppData/Roaming/Opera Software/Opera GX Stable and AppData/Roaming/360se6/User Data; on the known data windows11_arm_operagx_360se_known_20261107 (Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 on Windows 11, each opened three local test pages) this artifact gave 8 rows for Opera GX and 2 for 360 Safe Browser.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Service Worker/Database/*',
            '*/Library/Application Support/Google/Chrome/*/Service Worker/Database/*',
            '*/.config/google-chrome/*/Service Worker/Database/*',
            '*/AppData/Local/Chromium/User Data/*/Service Worker/Database/*',
            '*/Library/Application Support/Chromium/*/Service Worker/Database/*',
            '*/.config/chromium/*/Service Worker/Database/*',
            '*/snap/chromium/common/chromium/*/Service Worker/Database/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Service Worker/Database/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Service Worker/Database/*',
            '*/Library/Application Support/Microsoft Edge/*/Service Worker/Database/*',
            '*/.config/microsoft-edge/*/Service Worker/Database/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Service Worker/Database/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Service Worker/Database/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Service Worker/Database/*',
            '*/AppData/Local/Vivaldi/User Data/*/Service Worker/Database/*',
            '*/Library/Application Support/Vivaldi/*/Service Worker/Database/*',
            '*/.config/vivaldi/*/Service Worker/Database/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Service Worker/Database/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Service Worker/Database/*',
            '*/AppData/Roaming/360se6/User Data/*/Service Worker/Database/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Service Worker/Database/*',
            '*/.config/opera/*/Service Worker/Database/*',
            '*/webbrowser/chrome/*/Service Worker/Database/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/Service Worker/Database/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/Service Worker/Database/*',
            '*/AppData/Roaming/360se6/User Data/Service Worker/Database/*',
            '*/Library/Application Support/com.operasoftware.Opera/Service Worker/Database/*',
            '*/.config/opera/Service Worker/Database/*',
        ),
        "output_types": "standard",
        "artifact_icon": "cpu",
        "sample_data": {
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100, Microsoft Edge 131.0.2903.51 | 19 rows",
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 11 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge 108.0.1462.54 | 23 rows",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 23 rows",
            "ou_ransomware_server2022": "Windows Server 2022 build 20348, Microsoft Edge 118.0.2088.76 and 120.0.2210.144 | 4 rows",
            "ubuntu2604_arm64_chromium": "Ubuntu 26.04 LTS aarch64, Chromium 153.0.8010.47 (snap) and 154.0.8037.57 (Flatpak) | 0 rows (no member matches the declared paths)",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601 | 0 rows (no member matches the declared paths)",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (no member matches the declared paths)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (no member matches the declared paths)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 10 rows",
        },
    },
    "chromiumLocalStorage": {
        "name": "Chromium Local Storage",
        "description": "Keys and values that sites kept in the Local Storage of Google Chrome, Microsoft Edge, Brave, Vivaldi, Opera, Chromium and webOS webbrowser profiles, one row per stored key and site, including keys whose record was deleted and whose earlier value is still readable.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-17",
        "last_update_date": "2026-12-17",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the Local Storage/leveldb folder of each profile of the browsers in this artifact's paths with the LevelDB reader in scripts/vendor/ccl, one row per \"_<storage key>\\x00<key>\" record, which holds the value a site's script stored under that key (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/leveldb/local_storage_leveldb.h#L56, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/leveldb/local_storage_leveldb.cc#L133-L155). Key and Value begin with a byte naming their format, 0 for UTF-16LE and 1 for Latin-1 (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/third_party/blink/renderer/modules/storage/cached_storage_area.cc#L37, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/third_party/blink/renderer/modules/storage/cached_storage_area.cc#L747-L775), and are decoded that way; Chromium treats any other first byte, or UTF-16 of odd length, as corrupt; such a key or value, or UTF-16 that does not decode (an unpaired surrogate), is shown in hexadecimal, named in Shown As Hexadecimal (Key, Value or both) and counted in the run log. No tested file held one, so Shown As Hexadecimal held no value on any row of a tested image. Stored Size is the length in bytes of the value as stored, its format byte included. Site is the origin part of the storage key and Top-Level Site the site after ^0 in a partitioned key; a key with any other attribute is shown whole in Site, as stored (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/third_party/blink/common/storage_key/storage_key.cc#L31-L100), and no tested file held one. State is Live when the newest version of the record is a value, and Deleted, value kept when it is a deletion and an earlier version is still readable in the LevelDB files; the row then shows that earlier value. A deleted record with no earlier version readable is not reported, and the run log gives their count. Why a record was deleted is not recorded. No time is stored for a key (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/leveldb/local_storage_leveldb.h#L44-L57). The times Chromium keeps for a site's Local Storage as a whole (last modified, last accessed) are in Chromium Local Storage Sites, one row per site, which counts the same records: on every tested image the Live rows here equal the sum of its Stored Keys, and the Deleted, value kept rows plus the deleted records left out equal the sum of its Deletion Records. The keys and values are written by each site's own scripts, so what a key means is set by that site and is not established here; values are shown decoded as described above and are not interpreted further. A row can come from a frame embedded in a page rather than a page loaded on its own, as the Local Storage Sites notes describe. Sites with a chrome-extension:// origin are the Local Storage of extension pages; the Momentum artifact in chromiumExtensionActivity decodes three keys of that extension, and this artifact shows each reported key and value decoded as described above. Local Storage folders under Storage/ext/ of a profile, the folders where Chromium keeps non-default storage partitions (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/content/browser/storage_partition_impl_map.cc#L54-L65), are not read; on mvs2026_macbookpro_macos15 one such folder held 3 key records, 2 of them Live, and the others on mvs2026_macbookpro_macos15 and pc_mus_001_win11 held none. On the known data windows11_arm_operagx_360se_known_20261107, where a local test page set one localStorage key, the key and the value the page set are on one Live row for Opera GX and one for 360 Safe Browser. Top-Level Site held no value on any row of lonewolf_win10 and pc_mus_001_win11. Browser, Profile and User held one value on every row of lonewolf_win10 and mvs2026_macbookpro_macos15, which hold one Chrome profile, and User held one value on every row of pc_mus_001_win11. A profile copy under System/Volumes/Data that holds the same files with the same bytes is read once, as Chromium Local Storage Sites does; an Electron app's Local Storage folder with the same layout is not read. Browser, Profile and User come from the path, and Source File names the folder each row came from. The user data folders read are those in this artifact's paths, the same as Chromium Local Storage Sites.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/Google/Chrome/*/Local Storage/leveldb/*',
            '*/.config/google-chrome/*/Local Storage/leveldb/*',
            '*/AppData/Local/Chromium/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/Chromium/*/Local Storage/leveldb/*',
            '*/.config/chromium/*/Local Storage/leveldb/*',
            '*/snap/chromium/common/chromium/*/Local Storage/leveldb/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Storage/leveldb/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Storage/leveldb/*',
            '*/.config/microsoft-edge/*/Local Storage/leveldb/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Storage/leveldb/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Storage/leveldb/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/Vivaldi/*/Local Storage/leveldb/*',
            '*/.config/vivaldi/*/Local Storage/leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Storage/leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Storage/leveldb/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Storage/leveldb/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Storage/leveldb/*',
            '*/.config/opera/*/Local Storage/leveldb/*',
            '*/webbrowser/chrome/*/Local Storage/leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/Local Storage/leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/Local Storage/leveldb/*',
            '*/AppData/Roaming/360se6/User Data/Local Storage/leveldb/*',
            '*/Library/Application Support/com.operasoftware.Opera/Local Storage/leveldb/*',
            '*/.config/opera/Local Storage/leveldb/*',
        ),
        "output_types": "standard",
        "artifact_icon": "database",
        "sample_data": {
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 1496 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge | 298 rows",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 261 rows",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 38 rows",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36 and Opera GX 139.0.6053.63 | 31 rows",
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 21 rows",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 10 rows",
            "windows11_arm_chrome_ext_batch3_k1_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 80 rows",
            "windows11_arm_edge_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61 | 330 rows",
            "windows11_arm_edge_ext_batch2_k1_known_20261211": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61 | 639 rows",
        },
    },
    "chromiumSessionStorage": {
        "name": "Chromium Session Storage",
        "description": "Keys and values that sites kept in the Session Storage of Google Chrome, Microsoft Edge, Brave, Vivaldi, Opera, Chromium and webOS webbrowser profiles, one row per stored key, with the site and the session storage namespace that held it, including keys whose record was deleted and whose earlier value is still readable.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-17",
        "last_update_date": "2026-12-17",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the Session Storage folder of each profile of the browsers in this artifact's paths with the LevelDB reader in scripts/vendor/ccl. Chromium keeps \"namespace-<36-character id>-<storage key>\" records whose value is a map id, and \"map-<map id>-<key>\" records holding the value a site's script stored under that key (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/leveldb/session_storage_leveldb.cc#L29-L155, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/leveldb/session_storage_leveldb.h#L20-L32); one row is reported per map record. The older layout read on lonewolf_win10, which Chromium 65 wrote, is the same, with dummy namespace records and a \"map-<map id>-\" record holding a reference count, which are not reported; it has no \"version\" record, which the current layout writes (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/leveldb/session_storage_leveldb.h#L34-L56), and in the current layout a \"map-<map id>-\" record is a key whose name is empty and is reported (the older layout's source: https://github.com/chromium/chromium/blob/65.0.3325.181/content/browser/dom_storage/session_storage_database.cc#L52-L65). Key is UTF-8 and Value UTF-16LE with no format byte (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/third_party/blink/renderer/modules/storage/cached_storage_area.cc#L680-L745, and WriteValuesToMap in https://github.com/chromium/chromium/blob/65.0.3325.181/content/browser/dom_storage/session_storage_database.cc#L690-L708); a key that is not UTF-8, or a value of odd length or that is not valid UTF-16 (an unpaired surrogate), is shown in hexadecimal, named in Shown As Hexadecimal (Key, Value or both) and counted in the run log. No tested file held one, so Shown As Hexadecimal held no value on any row of a tested image. Stored Size is the length in bytes of the value as stored, two bytes per UTF-16 code unit. Key is empty where a site stored a key with an empty name; no tested file held one. Site and Top-Level Site come from the storage key of every namespace record, current or earlier, that named the row's map. Site is the origin part of the storage key and Top-Level Site the site after ^0 in a partitioned key; a key with any other attribute is shown whole in Site, as stored (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/third_party/blink/common/storage_key/storage_key.cc#L31-L100), and no tested file held one. An unpartitioned storage key is shown as stored, with the trailing slash Session Storage keys carry and Local Storage keys do not. A map named under more than one storage key would show all of them in Site, and a map no namespace record names would leave Site blank; neither occurred, and Site held a value on every row of every tested image. Session Namespace ID is the 36-character id of each namespace whose records, current or earlier, named the map, as stored. A navigation controller holds the session storage namespaces it uses (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/content/public/browser/navigation_controller.h#L707-L716). Rows that share an id were stored in the same namespace; which tab or window that was is not recorded in this store. Cloned sessions share a map and keep a namespace record each (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/services/storage/dom_storage/leveldb/session_storage_leveldb.cc#L156-L157), and their ids are then all listed, separated by semicolons: on 19 rows of lonewolf_win10 and 24 of pc_mus_001_win11. State is Live when the newest version of the record is a value, and Deleted, value kept when it is a deletion and an earlier version is still readable in the LevelDB files; the row then shows that earlier value. A deleted record with no earlier version readable is not reported, and the run log gives their count. Why a record was deleted is not recorded. No time is stored for a key or a namespace, so none is reported. The keys and values are written by each site's own scripts, so what a key means is set by that site and is not established here; values are shown decoded as described above and are not interpreted further. On mvs2026_macbookpro_macos15, 15 rows of a Google site (12 Live, 3 Deleted, value kept) have a Value that contains a /search path with a q parameter, and on pc_mus_001_win11 12 rows do, all Deleted, value kept; what wrote these values and when is not established. Session Storage folders under Storage/ext/ of a profile, the folders where Chromium keeps non-default storage partitions (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/content/browser/storage_partition_impl_map.cc#L54-L65), are not read; those on mvs2026_macbookpro_macos15 and pc_mus_001_win11 held no map records. State held Live on every row of lonewolf_win10. Top-Level Site held no value on any row of lonewolf_win10 and pc_mus_001_win11. Browser, Profile and User held one value on every row of lonewolf_win10 and mvs2026_macbookpro_macos15, which hold one Chrome profile, and User held one value on every row of pc_mus_001_win11. A profile copy under System/Volumes/Data that holds the same files with the same bytes is read once (on mvs2026_macbookpro_macos15 the copy was not read again), and an Electron app's Session Storage folder with the same layout is not read: on a tree built from pc_mus_001_win11 files, a second profile added its own rows and a copy of a profile's folder under an Electron app folder added none. Browser, Profile and User come from the path, and Source File names the folder each row came from. The user data folders read are those in this artifact's paths, the same as Chromium Local Storage Sites.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Session Storage/*',
            '*/Library/Application Support/Google/Chrome/*/Session Storage/*',
            '*/.config/google-chrome/*/Session Storage/*',
            '*/AppData/Local/Chromium/User Data/*/Session Storage/*',
            '*/Library/Application Support/Chromium/*/Session Storage/*',
            '*/.config/chromium/*/Session Storage/*',
            '*/snap/chromium/common/chromium/*/Session Storage/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Session Storage/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Session Storage/*',
            '*/Library/Application Support/Microsoft Edge/*/Session Storage/*',
            '*/.config/microsoft-edge/*/Session Storage/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Session Storage/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Session Storage/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Session Storage/*',
            '*/AppData/Local/Vivaldi/User Data/*/Session Storage/*',
            '*/Library/Application Support/Vivaldi/*/Session Storage/*',
            '*/.config/vivaldi/*/Session Storage/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Session Storage/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Session Storage/*',
            '*/AppData/Roaming/360se6/User Data/*/Session Storage/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Session Storage/*',
            '*/.config/opera/*/Session Storage/*',
            '*/webbrowser/chrome/*/Session Storage/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/Session Storage/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/Session Storage/*',
            '*/AppData/Roaming/360se6/User Data/Session Storage/*',
            '*/Library/Application Support/com.operasoftware.Opera/Session Storage/*',
            '*/.config/opera/Session Storage/*',
        ),
        "output_types": "standard",
        "artifact_icon": "database",
        "sample_data": {
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 164 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge | 167 rows",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 139 rows",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 2 rows",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36 and Opera GX 139.0.6053.63 | 10 rows",
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 22 rows",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 26 rows",
            "windows11_arm_chrome_ext_batch3_k1_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 16 rows",
            "windows11_arm_edge_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61 | 6 rows",
            "windows11_arm_edge_ext_batch2_k1_known_20261211": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61 | 24 rows",
        },
    },
}

from collections import defaultdict

from scripts.chromium.browser_profiles import row_tail, webkit_time
from scripts.chromium.web_storage import (LOCAL_STORAGE, SERVICE_WORKER, SESSION_STORAGE, ProtoError,
                                          is_deleted, local_storage_text, newest_versions, profile_folders,
                                          proto_fields, session_map_key, session_namespace_key,
                                          session_storage_key, session_storage_value, signed64,
                                          split_storage_key)
from scripts.ilapfuncs import artifact_processor, logfunc

_META = b'META:'
_ACCESS = b'METAACCESS:'
_REG = b'REG:'


def _key_text(raw):
    return raw.decode('utf-8', 'replace')


def _site(storage_key):
    """(site, top-level site) of a serialized storage key; a key with any other attribute is the site as stored."""
    origin, top_level_site, other = split_storage_key(storage_key)
    if other:
        return storage_key, ''
    return origin, top_level_site


def _time_field(value, number, label, where):
    """The int64 time in field `number` of an encoded message, as a datetime, or ''."""
    if not value:
        return ''
    try:
        fields = proto_fields(value)
    except ProtoError as ex:
        logfunc(f'{label}: {where}: value does not decode ({ex})')
        return ''
    stored = fields.get(number)
    return webkit_time(signed64(stored)) if isinstance(stored, int) else ''


@artifact_processor
def chromiumLocalStorageSites(context):
    label = 'Chromium Local Storage Sites'
    data_list = []
    sources = []
    for store in profile_folders(context, LOCAL_STORAGE, label):
        try:
            newest, _puts, _records = newest_versions(store.path)
        except Exception as ex:  # pylint: disable=broad-exception-caught
            logfunc(f'{label}: could not read {store.relative}: {type(ex).__name__}: {ex}')
            continue
        sources.append(store.path)
        meta, access = {}, {}
        keys = {}
        for raw, (_seq, state, value) in newest.items():
            if raw.startswith(_ACCESS):
                access[_key_text(raw[len(_ACCESS):])] = (state, value)
            elif raw.startswith(_META):
                meta[_key_text(raw[len(_META):])] = (state, value)
            elif raw.startswith(b'_'):
                storage_key, separator, _name = raw[1:].partition(b'\x00')
                if not separator:
                    continue
                counts = keys.setdefault(_key_text(storage_key), [0, 0])
                counts[1 if is_deleted(state) else 0] += 1
        for storage_key in sorted(set(meta) | set(access) | set(keys)):
            meta_state, meta_value = meta.get(storage_key, (None, b''))
            access_state, access_value = access.get(storage_key, (None, b''))
            if meta_state is None:
                state = 'No metadata record'
            elif is_deleted(meta_state):
                state = 'Emptied'
            else:
                state = 'Live'
            last_modified, size = '', ''
            if meta_state is not None and not is_deleted(meta_state):
                where = f'{store.relative}: META:{storage_key}'
                last_modified = _time_field(meta_value, 1, label, where)
                try:
                    stored_size = proto_fields(meta_value).get(2)
                except ProtoError:
                    stored_size = None
                size = stored_size if isinstance(stored_size, int) else ''
            last_accessed = ''
            if access_state is not None and not is_deleted(access_state):
                last_accessed = _time_field(access_value, 1, label,
                                            f'{store.relative}: METAACCESS:{storage_key}')
            site, top_level_site = _site(storage_key)
            live, deleted = keys.get(storage_key, (0, 0))
            data_list.append((last_modified, last_accessed, site, top_level_site, state,
                              size, live, deleted) + row_tail(store))
    data_headers = (('Last Modified', 'datetime'), ('Last Accessed', 'datetime'), 'Site',
                    'Top-Level Site', 'State', 'Recorded Size (bytes)', 'Stored Keys',
                    'Deletion Records', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


def _registration(value, label, where):
    """(scope, script URL, last update check, script response time) of a ServiceWorkerRegistrationData."""
    try:
        fields = proto_fields(value)
    except ProtoError as ex:
        logfunc(f'{label}: {where}: value does not decode ({ex})')
        return None

    def text(number):
        stored = fields.get(number)
        return stored.decode('utf-8', 'replace') if isinstance(stored, bytes) else ''

    def when(number):
        stored = fields.get(number)
        return webkit_time(signed64(stored)) if isinstance(stored, int) else ''

    return text(2), text(3), when(7), when(16)


@artifact_processor
def chromiumServiceWorkers(context):
    label = 'Chromium Service Worker Registrations'
    data_list = []
    sources = []
    for store in profile_folders(context, SERVICE_WORKER, label):
        try:
            newest, puts, _records = newest_versions(store.path)
        except Exception as ex:  # pylint: disable=broad-exception-caught
            logfunc(f'{label}: could not read {store.relative}: {type(ex).__name__}: {ex}')
            continue
        sources.append(store.path)
        for raw in sorted(key for key in newest if key.startswith(_REG)):
            _seq, state, value = newest[raw]
            storage_key, separator, _registration_id = raw[len(_REG):].partition(b'\x00')
            if not separator:
                continue
            if not is_deleted(state):
                kept, row_state = value, 'Live'
            elif puts.get(raw):
                kept, row_state = max(puts[raw])[1], 'Deleted, value kept'
            else:
                kept, row_state = b'', 'Deleted, key only'
            fields = ('', '', '', '')
            if kept:
                decoded = _registration(kept, label, f'{store.relative}: {_key_text(raw[:80])}')
                if decoded is not None:
                    fields = decoded
            scope, script, last_check, response_time = fields
            site, top_level_site = _site(_key_text(storage_key))
            data_list.append((last_check, response_time, scope, script, site, top_level_site,
                              row_state) + row_tail(store))
    data_headers = (('Last Update Check', 'datetime'), ('Script Response Time', 'datetime'), 'Scope',
                    'Script URL', 'Site', 'Top-Level Site', 'State', 'Browser', 'Profile', 'User',
                    'Source File')
    return data_headers, data_list, '\n'.join(sources)


def _hex_fields(key_ok, value_ok):
    """Names of the fields of a row shown in hexadecimal because they did not decode."""
    return ', '.join(name for name, ok in (('Key', key_ok), ('Value', value_ok)) if not ok)


def _kept_value(raw, newest, puts):
    """(value, state) of a record: the newest value when it is live, else the latest earlier value.

    State is Live, or Deleted, value kept; (None, None) when the record is a deletion and no
    earlier value of it is readable.
    """
    _seq, state, value = newest[raw]
    if not is_deleted(state):
        return value, 'Live'
    if puts.get(raw):
        return max(puts[raw])[1], 'Deleted, value kept'
    return None, None


@artifact_processor
def chromiumLocalStorage(context):
    label = 'Chromium Local Storage'
    data_list = []
    sources = []
    key_only = undecoded = 0
    for store in profile_folders(context, LOCAL_STORAGE, label):
        try:
            newest, puts, _records = newest_versions(store.path)
        except Exception as ex:  # pylint: disable=broad-exception-caught
            logfunc(f'{label}: could not read {store.relative}: {type(ex).__name__}: {ex}')
            continue
        sources.append(store.path)
        for raw in sorted(key for key in newest if key.startswith(b'_')):
            storage_key, separator, name = raw[1:].partition(b'\x00')
            if not separator:
                continue
            value, state = _kept_value(raw, newest, puts)
            if state is None:
                key_only += 1
                continue
            key_text, key_ok = local_storage_text(name)
            value_text, value_ok = local_storage_text(value)
            undecoded += (not key_ok) + (not value_ok)
            site, top_level_site = _site(_key_text(storage_key))
            data_list.append((site, top_level_site, key_text, value_text, len(value), state,
                              _hex_fields(key_ok, value_ok)) + row_tail(store))
    if key_only:
        logfunc(f'{label}: {key_only} deleted key(s) with no earlier value readable not reported')
    if undecoded:
        logfunc(f'{label}: {undecoded} key name(s) or value(s) that do not decode by their format byte shown as hexadecimal')
    data_headers = ('Site', 'Top-Level Site', 'Key', 'Value', ('Stored Size (bytes)', 'number'), 'State',
                    'Shown As Hexadecimal', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def chromiumSessionStorage(context):
    label = 'Chromium Session Storage'
    data_list = []
    sources = []
    key_only = undecoded = unnamed = shared_site = 0
    for store in profile_folders(context, SESSION_STORAGE, label):
        try:
            newest, puts, _records = newest_versions(store.path)
        except Exception as ex:  # pylint: disable=broad-exception-caught
            logfunc(f'{label}: could not read {store.relative}: {type(ex).__name__}: {ex}')
            continue
        sources.append(store.path)
        # every value a namespace record ever held, live or earlier, names a map
        map_sites, map_sessions = defaultdict(set), defaultdict(set)
        for raw in newest:
            parsed = session_namespace_key(raw)
            if parsed is None or not parsed[1]:
                continue
            session_id, storage_key = parsed
            for _seq, value in puts.get(raw, ()):
                if value.isdigit():
                    map_id = value.decode('ascii')
                    map_sites[map_id].add(storage_key)
                    map_sessions[map_id].add(session_id)
        rows = []
        # the Chromium 65 layout writes no "version" record and keeps a map's reference count,
        # decimal text, under "map-<map id>-" (deleted with its map); in the current layout that
        # key is a key named ''
        legacy = b'version' not in newest
        for raw in newest:
            parsed = session_map_key(raw)
            if parsed is None:
                continue
            if not parsed[1] and legacy:
                continue
            map_id, name = parsed
            value, state = _kept_value(raw, newest, puts)
            if state is None:
                key_only += 1
                continue
            key_text, key_ok = session_storage_key(name)
            value_text, value_ok = session_storage_value(value)
            undecoded += (not key_ok) + (not value_ok)
            storage_keys = sorted(map_sites.get(map_id, ()))
            if not storage_keys:
                unnamed += 1
                site, top_level_site = '', ''
            elif len(storage_keys) > 1:
                shared_site += 1
                site, top_level_site = '; '.join(storage_keys), ''
            else:
                site, top_level_site = _site(storage_keys[0])
            rows.append((site, top_level_site, key_text, value_text, len(value), state,
                         _hex_fields(key_ok, value_ok),
                         '; '.join(sorted(map_sessions.get(map_id, ())))) + row_tail(store))
        data_list.extend(sorted(rows, key=lambda row: (row[0], row[7], row[2], row[5])))
    if key_only:
        logfunc(f'{label}: {key_only} deleted key(s) with no earlier value readable not reported')
    if undecoded:
        logfunc(f'{label}: {undecoded} key(s) that are not UTF-8 or value(s) that are not UTF-16 shown as hexadecimal')
    if unnamed:
        logfunc(f'{label}: {unnamed} key(s) in a map no namespace record names; Site left blank')
    if shared_site:
        logfunc(f'{label}: {shared_site} key(s) in a map named under more than one storage key; all are shown in Site')
    data_headers = ('Site', 'Top-Level Site', 'Key', 'Value', ('Stored Size (bytes)', 'number'), 'State',
                    'Shown As Hexadecimal', 'Session Namespace ID', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)
