__artifacts_v2__ = {
    "chromiumHistoryTrendsUnlimitedVisits": {
        "name": "History Trends Unlimited Visits",
        "description": "Visits copied from the browser's history by the History Trends Unlimited extension into its own database, which the 1.8.9 build kept on the known data when the browser's history was cleared: each visit's time, URL, title and transition.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-10",
        "last_update_date": "2026-12-15",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads htu.db, the SQLite database of History Trends Unlimited (id pnmchffiealhkdloeffcdnbgdnedheme on the Chrome Web Store and ogampaomnmakdknlakdpbimlbjmphpei on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store). The 1.8.9 build opens it with SQLite's WebAssembly build on the vfs opfs (js/worker.js lines 36-40; the name is from js/utils.js line 534), and Chromium keeps that storage in the profile's File System folder. File System/Origins, a LevelDB, maps ORIGIN:chrome-extension_<id>_0 to a folder (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/storage/browser/file_system/sandbox_origin_database.cc#L30-L57); that folder's t/Paths LevelDB maps CHILD_OF:0:htu.db to a file id, whose record is a pickle of the parent id, the data path, the name and a time (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/storage/browser/file_system/sandbox_directory_database.cc#L37-L53, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/storage/browser/file_system/sandbox_directory_database.cc#L72-L75), and the data path is joined to the folder t (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/storage/browser/file_system/obfuscated_file_util.cc#L1278-L1285; t is the temporary type, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/storage/browser/file_system/sandbox_file_system_backend_delegate.cc#L49-L50). Both LevelDB files are read with the reader in scripts/vendor/ccl and the database is opened read-only; Source File names the file as stored (on the known data File System/000/t/00/00000000). The source list also names the File System/Origins folder and the origin folder's t/Paths folder, the two stores that tie that file to the extension. A journal is a separate Paths entry, htu.db-journal, stored as its own numbered file; on k1 and k2 its newest Paths record was a deletion and the folder held only the database file, and a journal left in place (a newest Paths record that is live) is copied with the database into a temporary folder and read with the shared rollback reader (scripts/sqlite_journal.py): SQLite plays the journal back on a further copy. That copy is used only when it passes the integrity check and differs from the file. A journal that names a super-journal is never played back. In every other case the file as found is read with the journal ignored, and when it fails the integrity check the database is not read. The run log says which of these happened. When a live journal entry cannot be read or its file has no journal header, the database is not read and the log says so. No capture held a live journal, so none of these journal paths ran on the known data. One row per row of the visits table, with its row in urls. The 1.8.9 build copies visits newer than its last copy from chrome.history.search and getVisits (js/historyWorker.js lines 95-110), skipping a visit that follows the previous visit to the same URL within the extension's ignore setting (lines 105-106 and 124-131), and deletes visits only through its own commands (js/worker.js deleteVisits, deleteAllSearchResults and deleteDatabase, dispatched at lines 56-65); no file of that build registers a listener for the browser's history removal (onVisitRemoved). Visit Time is visit_time, the visitTime Chrome gave, milliseconds since 1970 UTC stored as text (js/worker.js lines 204-212). Visit Date and Hour are the date and hour in the local time of the computer the extension ran on, as stored (js/worker.js lines 204-212, js/utils.js lines 101-109); the stored year, month, month_day and week_day (JavaScript getMonth, 0 for January, and getDay, 0 for Sunday) and the urls column root_domain are not shown. Transition is the transition Chrome gave, as stored. On the known data windows11_arm_chrome_ext_batch3_k1, k2 and k3_known_20261210 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Delete browsing data with All time and the default boxes, k3 is k2 after the extension was removed through Manage Extensions): k1 gave 38 rows, while the browser's own History held 55 visits, so the extension's copy is not a full copy; k2 gave 41 rows while the browser's own History held 0 urls and 0 visits (after the reopen the extension copied three more visits, two from before the browser was closed and the reopen visit, before the clear ran, and every k1 row was still there); k3 gave 0 rows: removal deleted the origin's folder, and the newest File System/Origins record for the origin was a deletion, with the earlier record naming the folder still in the log. On the Chrome batch 3 known data, the VM's clock ran about 50 minutes slow until the extensions were installed, so the first visits read 02:58 UTC; the extension stores the time Chrome gave. On the Chrome batch 3 known data, Host held the test sites, example.com, the Chrome Web Store, sites the extensions opened and the extensions' own ids. Extension ID is the id of the install whose origin named the database, which tells a Chrome Web Store install from an Edge Add-ons one when a profile holds both; Extension ID held one value on all rows of each known data capture, since none held both installs. On the Edge known data the rows include visits Edge imported from other browser data at its first start, which the extension copied like any other visit. On the Chrome batch 3 known data, Visit Date held 2026-12-09 on every row. Not read: search_urls (a full-text index of url and title) and a database in a persistent (p) folder, which no capture held. Browser, Profile and User come from the path, as in the other Chromium artifacts. On the known data Browser, Profile and User each held one value on every row, since each capture holds one profile.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/File System/Origins/*',
            '*/Library/Application Support/Google/Chrome/*/File System/Origins/*',
            '*/.config/google-chrome/*/File System/Origins/*',
            '*/AppData/Local/Chromium/User Data/*/File System/Origins/*',
            '*/Library/Application Support/Chromium/*/File System/Origins/*',
            '*/.config/chromium/*/File System/Origins/*',
            '*/snap/chromium/common/chromium/*/File System/Origins/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/File System/Origins/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/File System/Origins/*',
            '*/Library/Application Support/Microsoft Edge/*/File System/Origins/*',
            '*/.config/microsoft-edge/*/File System/Origins/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/File System/Origins/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/File System/Origins/*',
            '*/.config/BraveSoftware/Brave-Browser/*/File System/Origins/*',
            '*/AppData/Local/Vivaldi/User Data/*/File System/Origins/*',
            '*/Library/Application Support/Vivaldi/*/File System/Origins/*',
            '*/.config/vivaldi/*/File System/Origins/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/File System/Origins/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/File System/Origins/*',
            '*/AppData/Roaming/360se6/User Data/*/File System/Origins/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/File System/Origins/*',
            '*/.config/opera/*/File System/Origins/*',
            '*/AppData/Local/Google/Chrome/User Data/*/File System/*/t/*',
            '*/Library/Application Support/Google/Chrome/*/File System/*/t/*',
            '*/.config/google-chrome/*/File System/*/t/*',
            '*/AppData/Local/Chromium/User Data/*/File System/*/t/*',
            '*/Library/Application Support/Chromium/*/File System/*/t/*',
            '*/.config/chromium/*/File System/*/t/*',
            '*/snap/chromium/common/chromium/*/File System/*/t/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/File System/*/t/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/File System/*/t/*',
            '*/Library/Application Support/Microsoft Edge/*/File System/*/t/*',
            '*/.config/microsoft-edge/*/File System/*/t/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/File System/*/t/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/File System/*/t/*',
            '*/.config/BraveSoftware/Brave-Browser/*/File System/*/t/*',
            '*/AppData/Local/Vivaldi/User Data/*/File System/*/t/*',
            '*/Library/Application Support/Vivaldi/*/File System/*/t/*',
            '*/.config/vivaldi/*/File System/*/t/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/File System/*/t/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/File System/*/t/*',
            '*/AppData/Roaming/360se6/User Data/*/File System/*/t/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/File System/*/t/*',
            '*/.config/opera/*/File System/*/t/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "trending-up",
        "sample_data": {
            "windows11_arm_edge_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, History Trends Unlimited 1.8.9 from the Edge Add-ons store | 28 rows",
            "windows11_arm_edge_ext_k2_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, History Trends Unlimited 1.8.9 from the Edge Add-ons store | 30 rows",
            "windows11_arm_edge_ext_k3_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, History Trends Unlimited 1.8.9 from the Edge Add-ons store removed | 0 rows (htu.db and its folder are gone; the newest File System/Origins record for the origin is a deletion)",
            "windows11_arm_chrome_ext_batch3_k1_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, History Trends Unlimited 1.8.9 | 38 rows",
            "windows11_arm_chrome_ext_batch3_k2_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, History Trends Unlimited 1.8.9 | 41 rows",
            "windows11_arm_chrome_ext_batch3_k3_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, History Trends Unlimited 1.8.9 removed | 0 rows (removed; htu.db and its folder are gone; the newest File System/Origins record for the origin is a deletion)",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (File System/Origins names no History Trends Unlimited origin)",
            "windows11_arm_chrome_extensions_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (File System/Origins names no History Trends Unlimited origin)",
            "windows11_arm_chrome_extensions_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (File System/Origins names no History Trends Unlimited origin)",
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 0 rows (File System/Origins names no History Trends Unlimited origin)",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge 108.0.1462.54 | 0 rows (File System/Origins names no History Trends Unlimited origin)",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601, Google Chrome | 0 rows (no member matches the declared paths)",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 0 rows (File System/Origins names no History Trends Unlimited origin)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100, Microsoft Edge | 0 rows (File System/Origins names no History Trends Unlimited origin)",
            "ou_ransomware_server2022": "Windows Server 2022 build 20348, Microsoft Edge 118.0.2088.76 and 120.0.2210.144 | 0 rows (File System/Origins names no History Trends Unlimited origin)",
            "hexordia_mvs2025_chromeos": "ChromeOS 129 (16002.60.0) | 0 rows (no member matches the declared paths)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 0 rows (no member matches the declared paths)",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36, Opera GX 139.0.6053.63 and 360 Safe Browser 16.1.2000.64 | 0 rows (no member matches the declared paths)",
        },
    },
    "chromiumHistoryTrendsUnlimitedBackups": {
        "name": "History Trends Unlimited Backup Files",
        "description": "Visits in the backup files the History Trends Unlimited extension saves as downloads, in the browser's download folder, so they can outlast the browser's history, the extension's database and the extension itself: each visit's time, URL, title and transition, with the file it came from.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-11",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "paths": (
            '*/htu_autobackup_*.tsv',
            '*/htu_autobackup_*.zip',
            '*/htu_backup_*.tsv',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "trending-up",
        "sample_data": {
            "windows11_arm_htu_autobackup_known_20261210": "Windows 11 build 26200 (ARM64), History Trends Unlimited 1.8.9 auto backups from Google Chrome 157.0.8103.51 and Microsoft Edge 158.0.4370.61 | 71 rows",
            "windows11_arm_edge_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, History Trends Unlimited 1.8.9 from the Edge Add-ons store | 0 rows (no member matches the declared paths)",
            "windows11_arm_edge_ext_k2_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, History Trends Unlimited 1.8.9 from the Edge Add-ons store | 0 rows (no member matches the declared paths)",
            "windows11_arm_edge_ext_k3_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, History Trends Unlimited 1.8.9 from the Edge Add-ons store removed | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch3_k1_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, History Trends Unlimited 1.8.9 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch3_k2_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, History Trends Unlimited 1.8.9 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch3_k3_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, History Trends Unlimited 1.8.9 removed | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_extensions_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_extensions_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 0 rows (no member matches the declared paths)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 0 rows (no member matches the declared paths)",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36, Opera GX 139.0.6053.63 and 360 Safe Browser 16.1.2000.64 | 0 rows (no member matches the declared paths)",
        },
        "notes": "Reads the backup files of the History Trends Unlimited extension (id pnmchffiealhkdloeffcdnbgdnedheme on the Chrome Web Store and ogampaomnmakdknlakdpbimlbjmphpei on the Microsoft Edge Add-ons store). The 1.8.9 build's code was read from its Extensions folder on the known data. It saves its visits through FileSaver's saveAs (js/offscreen.js lines 25-26), so a backup is an ordinary download, kept in the folder the browser downloads to, not in the extension's own storage. Automatic backup is on unless its setting is off (js/preferences.js lines 189-192); it runs at browser start when at least the set number of days, 7 by default (lines 202-204), has passed since the last backup, or when none is recorded (js/background.js lines 23-54, js/utils.js lines 482-495). It is incremental by default (lines 214-216) and uncompressed unless its compression setting is on (lines 259-262). An automatic backup is named htu_autobackup_<date>_<incremental or full>.tsv, the date YYYYMMDD in the local time of the computer it ran on (js/worker.js line 379, js/utils.js lines 101-109), with _part<n> added when one export is split (js/utils.js lines 627-632) and a .zip holding the .tsv parts when compressed (js/worker.js lines 520-536). Backup Now on the options page saves the same name (js/options.js lines 233-241), so the name does not show whether a backup was scheduled or clicked. Export History on the options page saves htu_backup_<YYYYMMDD_HHMMSS>.tsv, also local time (js/worker.js lines 405-410, js/utils.js lines 124-135). An incremental backup holds the visits newer than the last backup time the extension recorded, and one with no recorded time holds every visit (js/worker.js lines 376-386). Each line is the URL, U and the visit time, the transition as a number and the title, ending in CR LF (js/worker.js lines 464-470); the lines are in the extension's order (root domain, host, URL, time; js/worker.js line 498), and Line is the line number in the file. The reader applies the checks of the extension's own import (js/import-worker.js lines 239-317) for 3 and 4 field lines: lines end at CR or LF, fields are split at tabs, and only lines with 3 or 4 fields, a URL, a time and a transition are read; a line that fails those checks, for example a title holding a tab, is not read, and the run log gives its line number. The import also reads the 8 field analysis export, which is not saved under these names and is not read here, and it rejects a title holding a Unicode line or paragraph separator, which is read here. A last line with no line break, which the import rejects, is read and the log says the file may be cut short. Visit Time is the time after U as milliseconds since 1970 UTC, or a time without U as microseconds since 1601 UTC (js/utils.js lines 276-278). Transition is the name the extension's import gives the stored number (the low byte, from its list in js/utils.js lines 229-250, unknown past its end); a field that is already text is shown as written. Transition (as stored) is the field as written. Backup Kind and Date or Time in File Name (local) come from the file name; Backup Kind is Auto backup for an htu_autobackup_ name and Export History for an htu_backup_ name. Source File names the file, and the zip member for a compressed one; it is kept because the folder shows where the browser saved the backup, which the file name does not. A file is found by its name anywhere in the image, so a renamed file is not read; a name with a suffix added before the extension, such as (1), still matches (not on the known data). On the known data windows11_arm_htu_autobackup_known_20261210, the two auto backups History Trends Unlimited 1.8.9 saved on the Windows 11 lab VM, one from Chrome 157.0.8103.51 (htu_autobackup_20261209_incremental.tsv, 41 lines) and one from Microsoft Edge 158.0.4370.61 (htu_autobackup_20261210_incremental.tsv, 30 lines), placed under Users/kd/Downloads (the VM's Downloads folder was the host's shared folder, so the browser saved them there and they were copied into the zip): 71 rows. The 41 rows of the first file have the same Visit Time, URL, Title and Transition as the 41 rows History Trends Unlimited Visits gives for windows11_arm_chrome_ext_batch3_k2_known_20261210, and the 30 of the second the same as its 30 for windows11_arm_edge_ext_k2_known_20261210. In both runs the backup was saved when the browser was reopened, before Delete browsing data (All time) and the extension's removal, and both files were still in the Downloads folder afterwards, while the extension's database was gone after the removal (k3 of both runs) and, on the Chrome run, the browser's History held no visits after the clear. Backup Kind held Auto backup (incremental) on all 71 rows; no compressed, split or Export History file was on the known data, so those names and the .zip reading are covered by unit tests only.",
    },
    "chromiumBrowsecVpnSettings": {
        "name": "Browsec VPN Settings",
        "description": "Settings changes logged by the Browsec VPN extension, each with its time: the recorded mode (proxy or direct), the country and the per-site rules after the change, and the server named in a connection test result.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-10",
        "last_update_date": "2026-12-10",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the Local Extension Settings folder of Browsec VPN (id omghfjlpggmjjaagoclmmobgdodcjboh) with the LevelDB reader in scripts/vendor/ccl. No published source was found for Browsec; the meanings are from background.js of the 4.1.2 build. Rows come from the newest value of two keys. log is the extension's own log, a list of entries with record (the logged values joined with ', ', objects as JSON) and timestamp (JavaScript getTime, milliseconds since 1970 UTC); the extension keeps at most 1,000 entries, drops the oldest past 4,000,000 bytes and writes the list to storage about once a minute, so the rows are the entries kept and the newest entries before an exit can be missing. Two kinds of entry are shown: '[User PAC: set] Store: PAC' and '[User PAC: update] Store: PAC', written when the settings object userPac is replaced or updated and carrying the whole object after the change (no update entry was on the known data), and '[connectionCheck] result', written after the extension requests a check URL with the proxy on; its domain is the first server listed for the active country (background.js). Mode is userPac.mode as stored, the recorded proxy or direct setting (switching the VPN on with a country writes proxy, switching it off writes direct); a row is any settings change, such as a site rule added, so a row is not always a switch, Country is userPac.country, and Site Rules lists each entry of userPac.filters as its value (a domain on the known data), with proxy or direct and its country. Checked Server and Check Success are the domain and success fields of a result entry. One more row per folder shows the newest stored value of userPac itself (Source Stored setting (userPac)), which has no time. Stored Text is the record field of a log entry as stored, or the userPac value written again as JSON with sorted keys, or Deletion when the key's newest record is a deletion, or Unknown (this version is not an object) when it is not a JSON object. Sequence is the LevelDB sequence number of the record the row came from; every log row carries the one sequence of the log key. The other log entries (timings, analytics events, server lists, and the extension's own action entries for setCountry, siteFilters add and disable) are not shown, and the other keys are not read (among them server lists, counters, an analytics client id, an install fingerprint, userLocation and account). On the known data windows11_arm_chrome_ext_batch3_k1, k2 and k3_known_20261210 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Delete browsing data with All time and the default boxes, k3 is k2 after the extension was removed through Manage Extensions), with the VPN switched on, its country changed, a rule added for example.com and the VPN switched off from the popup: k1 and k2 each gave 7 rows, Mode proxy with Country lt at 03:58:48 (the country the extension offered), nl at 03:59:02, the example.com rule (proxy, lt) at 03:59:37 and Mode direct at 03:59:43, within 10 seconds of the approximate click times in the run record, plus two connection results and the stored setting; k3 gave 0 rows, because removal deleted the folder. Browser, Profile and User come from the path, as in the other Chromium artifacts. On the known data Browser, Profile and User each held one value on every row, since each capture holds one profile. Source File names the folder or file each row came from.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/.config/google-chrome/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/.config/chromium/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/.config/vivaldi/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
            '*/.config/opera/*/Local Extension Settings/omghfjlpggmjjaagoclmmobgdodcjboh/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "shield",
        "sample_data": {
            "windows11_arm_chrome_ext_batch3_k1_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Browsec VPN 4.1.2 | 7 rows",
            "windows11_arm_chrome_ext_batch3_k2_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Browsec VPN 4.1.2 | 7 rows",
            "windows11_arm_chrome_ext_batch3_k3_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Browsec VPN 4.1.2 removed | 0 rows (removed; its settings folder is gone)",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_extensions_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_extensions_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 0 rows (no member matches the declared paths)",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge 108.0.1462.54 | 0 rows (no member matches the declared paths)",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601, Google Chrome | 0 rows (no member matches the declared paths)",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 0 rows (no member matches the declared paths)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100, Microsoft Edge | 0 rows (no member matches the declared paths)",
            "ou_ransomware_server2022": "Windows Server 2022 build 20348, Microsoft Edge 118.0.2088.76 and 120.0.2210.144 | 0 rows (no member matches the declared paths)",
            "hexordia_mvs2025_chromeos": "ChromeOS 129 (16002.60.0) | 0 rows (no member matches the declared paths)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 0 rows (no member matches the declared paths)",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36, Opera GX 139.0.6053.63 and 360 Safe Browser 16.1.2000.64 | 0 rows (no member matches the declared paths)",
        },
    },
    "chromiumSessionBuddySaved": {
        "name": "Session Buddy Collections and History",
        "description": "Collections of tabs saved in the Session Buddy extension and the browser sessions it recorded: the collection's title and times and each tab's title and URL.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-10",
        "last_update_date": "2026-12-10",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the IndexedDB of Session Buddy (id edacconmaakjimmfgnblocblbcdcpbko) with the vendored ccl_chromium_indexeddb reader: database nxsCollections, object store collections, and database nxsClientHistory, object store clientHistory. No published source was found for Session Buddy; the meanings are from the 4.1.2 build and the known data. A history record is built from the extension's last tab snapshot, with instant the snapshot's time, type the reason it was recorded and created the time it was written (background.bundle.js of that build). Kind is Collection, or History with its type in brackets. Created and Updated are created and updated, Snapshot Time is instant, all milliseconds since 1970 UTC. Collection Title is title. One row per tab (a collection's folders[].links[], a history record's windows[].tabs[]) for each stored version of each record, identical consecutive versions shown once; Record is Current value for the newest version and Earlier value for older ones, Deletion for a deletion record, or Unknown when a version of the key did not decode or a version is not an object (not seen on the known data). Sequence is the LevelDB sequence number of the record. For a history record, Record ID is a number that reads as a millisecond time; the build sets it to the larger of the snapshot time and a second value, and its meaning beyond that is not established. The extension removes history records by age and count. On the known data windows11_arm_chrome_ext_batch3_k1, k2 and k3_known_20261210 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Delete browsing data with All time and the default boxes, k3 is k2 after the extension was removed through Manage Extensions), 8 tabs were saved as a collection and the collection was then renamed: k1 gave 16 rows, the 8 tabs under the default title (the date and time of saving, Earlier value) and under KD kayak trip tabs (Current value); k2 gave 25, adding 9 rows of one history record of type browser-closed with Snapshot Time 04:02:44 (the last snapshot before the browser was closed at about 04:03) and Created 04:04:16, when the browser was next started (about 04:04); k3 gave 0 rows, because removal deleted the IndexedDB folder. Updated equalled Created on every collection row, the renamed version included. On k1 Kind held Collection, Created and Updated one value, and Window or Folder ID and Record ID one value on every row (one collection with one folder), and Snapshot Time was empty on every row (no history record yet). Not read: activeSnapshot in Local Extension Settings (the tabs open at the last snapshot) and the extension's settings. Browser, Profile and User come from the path, as in the other Chromium artifacts. On the known data Browser, Profile and User each held one value on every row, since each capture holds one profile. Source File names the folder or file each row came from.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Google/Chrome/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/.config/google-chrome/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/AppData/Local/Chromium/User Data/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Chromium/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/.config/chromium/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/snap/chromium/common/chromium/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Microsoft Edge/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/.config/microsoft-edge/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/.config/BraveSoftware/Brave-Browser/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/AppData/Local/Vivaldi/User Data/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Vivaldi/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/.config/vivaldi/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/360se6/User Data/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
            '*/.config/opera/*/IndexedDB/chrome-extension_edacconmaakjimmfgnblocblbcdcpbko_0.indexeddb.leveldb/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "bookmark",
        "sample_data": {
            "windows11_arm_chrome_ext_batch3_k1_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Session Buddy 4.1.2 | 16 rows",
            "windows11_arm_chrome_ext_batch3_k2_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Session Buddy 4.1.2 | 25 rows",
            "windows11_arm_chrome_ext_batch3_k3_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Session Buddy 4.1.2 removed | 0 rows (removed; its IndexedDB folder is gone)",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_ext_batch1_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_extensions_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "windows11_arm_chrome_extensions_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (no member matches the declared paths)",
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 0 rows (no member matches the declared paths)",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge 108.0.1462.54 | 0 rows (no member matches the declared paths)",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601, Google Chrome | 0 rows (no member matches the declared paths)",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 0 rows (no member matches the declared paths)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100, Microsoft Edge | 0 rows (no member matches the declared paths)",
            "ou_ransomware_server2022": "Windows Server 2022 build 20348, Microsoft Edge 118.0.2088.76 and 120.0.2210.144 | 0 rows (no member matches the declared paths)",
            "hexordia_mvs2025_chromeos": "ChromeOS 129 (16002.60.0) | 0 rows (no member matches the declared paths)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 0 rows (no member matches the declared paths)",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36, Opera GX 139.0.6053.63 and 360 Safe Browser 16.1.2000.64 | 0 rows (no member matches the declared paths)",
        },
    },
    "chromiumMomentumEntries": {
        "name": "Momentum Name, Focus and Tasks",
        "description": "The name, daily focus and tasks typed into the Momentum new tab extension, including earlier values that were still readable on the known data after the extension was removed.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-10",
        "last_update_date": "2026-12-10",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads Momentum (id laookkfknpbbblfpciffpaejjkokdgca on the Chrome Web Store and jdoanlopeanabgejgmdncljhkdplcfed on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store): its IndexedDB databases syncedDb:focus and syncedDb:tasks (object store data) with the vendored ccl_chromium_indexeddb reader, and three keys of its Local Storage (origin chrome-extension://laookkfknpbbblfpciffpaejjkokdgca, or chrome-extension://jdoanlopeanabgejgmdncljhkdplcfed for the Edge Add-ons install) with the Local Storage reader in scripts/chromium: login:data (its name field), momentum-customization-1 (its displayname field) and siteBlockerSession:lastFocus (text). A login:data or momentum-customization-1 value that is not a JSON object shows as Unknown (the value is not a JSON object; not shown), because such a value can hold other fields. No published source was found for Momentum; the meanings are from the known data, where the name typed at Momentum's first screen was stored in login:data and momentum-customization-1, the main focus typed on the dashboard in syncedDb:focus (focus, forDate, createdDate) and in siteBlockerSession:lastFocus, and a task in syncedDb:tasks (title, dueDate, updateTime, completed, listId). Kind is Name, Focus or Task. Created is createdDate, milliseconds since 1970 UTC; on the Chrome batch 3 known data it read 03:55:50, 24 seconds before the focus text was entered, and on the Edge known data about 21 seconds before, so it is not the time the text was typed, and what sets it was not established; Updated is updateTime, an ISO time. For Date or Due Date is forDate or dueDate as stored. Task List ID names a list in syncedDb:tasksLists, which is not read (on the known data the list was Inbox). IndexedDB rows show each stored version and Local Storage rows every version still in the files: Current value, Earlier value or Deletion (or Unknown when a version of the key did not decode or a version is not an object, not seen on the known data); Sequence is the LevelDB sequence number of the record. The deleted and archived flags of focus and task records are not shown; all were false on the known data. An Earlier value row with no Text is a version without the field or with an empty value. On the known data windows11_arm_chrome_ext_batch3_k1, k2 and k3_known_20261210 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Delete browsing data with All time and the default boxes, k3 is k2 after the extension was removed through Manage Extensions): k1 gave 7 rows and k2 5; on k3 the IndexedDB folder was gone and the newest record of each Local Storage key was a deletion, while the earlier values were still in the same file, so the name and focus were readable after removal (6 rows); LevelDB compaction can remove such values, so they may not be present. Not read: weather:forecast (a forecast; where its location comes from was not traced), the token, user ids and queued requests (credentials and server traffic), and the other databases. Completed held false on every IndexedDB row that is not a Deletion. Created is filled only on rows of Kind Focus from IndexedDB. Created is blank on most rows. On the Chrome batch 3 k2, Record held Current value on every row. On k3 Created, Updated, For Date or Due Date, Completed and Task List ID had no value on any row and Store held Local Storage on every row, because only Local Storage values were left. Extension ID is the id of the install a row came from (the IndexedDB folder's or the Local Storage origin's), which tells a Chrome Web Store install from an Edge Add-ons one when a profile holds both. Extension ID held one value on all rows of each known data capture, since none held both installs. Browser, Profile and User come from the path, as in the other Chromium artifacts. On the known data Browser, Profile and User each held one value on every row, since each capture holds one profile. Source File names the folder or file each row came from.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Google/Chrome/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/.config/google-chrome/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/AppData/Local/Chromium/User Data/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Chromium/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/.config/chromium/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/snap/chromium/common/chromium/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/IndexedDB/chrome-extension_jdoanlopeanabgejgmdncljhkdplcfed_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Microsoft Edge/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Microsoft Edge/*/IndexedDB/chrome-extension_jdoanlopeanabgejgmdncljhkdplcfed_0.indexeddb.leveldb/*',
            '*/.config/microsoft-edge/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/.config/microsoft-edge/*/IndexedDB/chrome-extension_jdoanlopeanabgejgmdncljhkdplcfed_0.indexeddb.leveldb/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/.config/BraveSoftware/Brave-Browser/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/AppData/Local/Vivaldi/User Data/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Vivaldi/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/.config/vivaldi/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/360se6/User Data/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
            '*/.config/opera/*/IndexedDB/chrome-extension_laookkfknpbbblfpciffpaejjkokdgca_0.indexeddb.leveldb/*',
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
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "check-square",
        "sample_data": {
            "windows11_arm_edge_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Momentum 2.28.3 from the Edge Add-ons store | 10 rows",
            "windows11_arm_edge_ext_k2_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Momentum 2.28.3 from the Edge Add-ons store | 7 rows",
            "windows11_arm_edge_ext_k3_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Momentum 2.28.3 from the Edge Add-ons store removed | 6 rows (its IndexedDB folder is gone; earlier Local Storage values under deletion records)",
            "windows11_arm_chrome_ext_batch3_k1_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Momentum 2.28.3 | 7 rows",
            "windows11_arm_chrome_ext_batch3_k2_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Momentum 2.28.3 | 5 rows",
            "windows11_arm_chrome_ext_batch3_k3_known_20261210": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Momentum 2.28.3 removed | 6 rows (its IndexedDB folder is gone; earlier Local Storage values under deletion records)",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "windows11_arm_chrome_ext_batch1_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "windows11_arm_chrome_ext_batch1_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "windows11_arm_chrome_ext_batch1_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "windows11_arm_chrome_extensions_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "windows11_arm_chrome_extensions_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge 108.0.1462.54 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601, Google Chrome | 0 rows (no member matches the declared paths)",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100, Microsoft Edge | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "ou_ransomware_server2022": "Windows Server 2022 build 20348, Microsoft Edge 118.0.2088.76 and 120.0.2210.144 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "hexordia_mvs2025_chromeos": "ChromeOS 129 (16002.60.0) | 0 rows (no member matches the declared paths)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36, Opera GX 139.0.6053.63 and 360 Safe Browser 16.1.2000.64 | 0 rows (Local Storage holds none of the three Momentum keys; no Momentum IndexedDB folder)",
        },
    },
}

import decimal
import io
import json
import os
import re
import shutil
import sqlite3
import struct
import tempfile
import zipfile
import zlib

from scripts.artifacts.chromiumExtensionApps import (_cell, _indexeddb_folder, _indexeddb_records, _iso_time,
                                                     _json_versions, _ms_time, _record_label, _same, _settings_folder, _versions,
                                                     _whole)
from scripts.chromium.browser_profiles import row_tail
from scripts.chromium.local_storage import read_records
from scripts.chromium.web_storage import LOCAL_STORAGE, profile_folders
from scripts.ilapfuncs import artifact_processor, logfunc, open_sqlite_db_readonly
from scripts.sqlite_journal import read_sqlite_with_rollback
from scripts.vendor.ccl import ccl_leveldb

_HISTORY_TRENDS = 'pnmchffiealhkdloeffcdnbgdnedheme'
_BROWSEC = 'omghfjlpggmjjaagoclmmobgdodcjboh'
_SESSION_BUDDY = 'edacconmaakjimmfgnblocblbcdcpbko'
_MOMENTUM = 'laookkfknpbbblfpciffpaejjkokdgca'
# Ids the same extensions have on the Microsoft Edge Add-ons store, read from the Extensions folder of an
# Edge profile they were installed into from that store.
_HISTORY_TRENDS_EDGE = 'ogampaomnmakdknlakdpbimlbjmphpei'
_MOMENTUM_EDGE = 'jdoanlopeanabgejgmdncljhkdplcfed'


def _origins_folder(name):
    return name == 'File System/Origins'


_origins_folder.folder_label = 'File System/Origins'


def _newest_live(folder):
    """{key: value} of each key whose newest record in a LevelDB folder is a value."""
    newest = {}
    database = ccl_leveldb.RawLevelDb(folder)
    try:
        for record in database.iterate_records_raw():
            key = bytes(record.user_key)
            held = newest.get(key)
            if held is None or record.seq > held[0]:
                newest[key] = (record.seq, record.state == ccl_leveldb.KeyState.Live, bytes(record.value or b''))
    finally:
        database.close()
    return {key: value for key, (_seq, live, value) in newest.items() if live}


def _pickle_strings(data):
    """(parent id, data path, name) of a Chromium base::Pickle of a sandbox file system FileInfo, or None.

    The payload is an int64 parent id, then the data path and the name, each an int32 length and
    the bytes padded to 4, then an int64 time.
    """
    try:
        (size,) = struct.unpack_from('<I', data, 0)
        end = 4 + size
        if end > len(data):
            return None
        position = 4
        (parent,) = struct.unpack_from('<q', data, position)
        position += 8
        out = []
        for _field in range(2):
            (length,) = struct.unpack_from('<i', data, position)
            position += 4
            padded = (length + 3) & ~3
            if length < 0 or position + padded > end:
                return None
            out.append(data[position:position + length].decode('utf-8'))
            position += padded
        if position + 8 > end:
            return None
        return parent, out[0], out[1]
    except (struct.error, UnicodeDecodeError):
        return None


def _sandbox_file(origins_path, origin_identifier, name, label, relative):
    """(path of the file the origin's temporary file system names `name` at its root, folder name) or None."""
    try:
        origins = _newest_live(origins_path)
    except Exception as ex:  # pylint: disable=broad-exception-caught
        logfunc(f'{label}: could not read {relative}: {type(ex).__name__}: {ex}')
        return None
    folder = origins.get(b'ORIGIN:' + origin_identifier.encode())
    if not folder:
        return None
    folder = folder.decode('utf-8', 'replace')
    if not folder.isascii() or not folder.isdigit():
        # Chromium names origin folders with StringPrintf("%03u") (sandbox_origin_database.cc line 261).
        logfunc(f'{label}: {relative}: the origin names a folder {folder!r} that is not a number')
        return None
    type_root = os.path.join(os.path.dirname(origins_path), folder, 't')
    paths_db = os.path.join(type_root, 'Paths')
    if not os.path.isdir(paths_db):
        logfunc(f'{label}: {relative}: the origin folder {folder}/t/Paths is not in the extraction')
        return None
    try:
        paths = _newest_live(paths_db)
    except Exception as ex:  # pylint: disable=broad-exception-caught
        logfunc(f'{label}: could not read {folder}/t/Paths next to {relative}: {type(ex).__name__}: {ex}')
        return None
    file_id = paths.get(b'CHILD_OF:0:' + name.encode())
    info = _pickle_strings(paths.get(file_id, b'')) if file_id else None
    if info is None:
        if file_id:
            logfunc(f'{label}: {relative}: the {folder}/t/Paths record of {name} does not decode')
        return None
    if info[0] != 0 or info[2] != name:
        logfunc(f'{label}: {relative}: the {folder}/t/Paths record named for {name} describes another file')
        return None
    parts = [part for part in info[1].replace('\\', '/').split('/') if part]
    if not parts or info[1][:1] in ('/', '\\') or any(part in ('.', '..') or ':' in part for part in parts):
        logfunc(f'{label}: {relative}: the data path of {name} is not a plain relative path')
        return None
    path = os.path.join(type_root, *parts)
    if os.path.commonpath([os.path.realpath(type_root), os.path.realpath(path)]) != os.path.realpath(type_root):
        logfunc(f'{label}: {relative}: the data path of {name} leaves the origin folder')
        return None
    if not os.path.isfile(path):
        logfunc(f'{label}: {relative}: {name} is stored as {folder}/t/{"/".join(parts)}, which is not in the extraction')
        return None
    return path, f'{folder}/t/{"/".join(parts)}'


def _float_ms(value):
    try:
        return _ms_time(float(value))
    except (TypeError, ValueError):
        return ''


_JOURNAL_MAGIC = bytes.fromhex('d9d505f920a163d7')  # SQLite rollback journal header (sqlite.org/fileformat.html)
_HTU_QUERY = ('SELECT v.visit_time, u.url, u.title, u.host, v.transition_type, v.visit_date, v.hour, '
              'v.visitid, v.urlid FROM visits v LEFT JOIN urls u ON u.urlid = v.urlid '
              'ORDER BY CAST(v.visit_time AS REAL), v.visitid')


def _has_live_child(origins_path, origin_identifier, name):
    """Whether the origin's temporary file system Paths has a live entry for `name` at its root."""
    try:
        folder = _newest_live(origins_path).get(b'ORIGIN:' + origin_identifier.encode())
        if not folder or not folder.isdigit():
            return False
        paths_db = os.path.join(os.path.dirname(origins_path), folder.decode('ascii'), 't', 'Paths')
        return os.path.isdir(paths_db) and b'CHILD_OF:0:' + name.encode() in _newest_live(paths_db)
    except Exception:  # pylint: disable=broad-exception-caught
        return False


def _htu_rows(path, journal, label):
    """Visit rows of htu.db. The journal is a separate numbered file, so SQLite cannot find it beside the
    database: with one, both are copied into a temporary folder and read with read_sqlite_with_rollback,
    which plays the journal back on a further copy unless the journal names a super-journal."""
    def query(db):
        return db.execute(_HTU_QUERY).fetchall()
    if journal is None:
        db = open_sqlite_db_readonly(path)
        if db is None:
            raise sqlite3.OperationalError('could not open the database')
        try:
            return query(db)
        finally:
            db.close()
    with tempfile.TemporaryDirectory(prefix='htu_') as work:
        staged = os.path.join(work, 'htu.db')
        shutil.copyfile(path, staged)
        shutil.copyfile(journal, f'{staged}-journal')
        rows, _rolled_back = read_sqlite_with_rollback(staged, query, label)
        if rows is None:
            raise sqlite3.OperationalError('could not open the database')
        return rows


@artifact_processor
def chromiumHistoryTrendsUnlimitedVisits(context):
    label = 'History Trends Unlimited Visits'
    data_list = []
    sources = []
    stores = profile_folders(context, _origins_folder, label)
    for store, origin in ((store, f'chrome-extension_{one}_0') for store in stores
                          for one in (_HISTORY_TRENDS, _HISTORY_TRENDS_EDGE)):
        found = _sandbox_file(store.path, origin, 'htu.db', label, store.relative)
        if found is None:
            continue
        path, stored_as = found
        relative = context.get_relative_path(path)
        # The two LevelDB stores that tie the numbered file to the extension, then the file itself.
        for source in (store.path, os.path.join(os.path.dirname(store.path), stored_as.split('/')[0], 't', 'Paths'),
                       path):
            if source not in sources:
                sources.append(source)
        journal = _sandbox_file(store.path, origin, 'htu.db-journal', label, store.relative)
        if journal is None and _has_live_child(store.path, origin, 'htu.db-journal'):
            logfunc(f'{label}: {relative}: Paths names a live htu.db-journal that could not be read, so the database '
                    'was not read (its rows could include changes that were never committed)')
            continue
        if journal is not None:
            sources.append(journal[0])
            try:
                with open(journal[0], 'rb') as handle:
                    header = handle.read(28)
            except OSError as ex:
                logfunc(f'{label}: {relative}: could not read htu.db-journal: {type(ex).__name__}: {ex}')
                continue
            if len(header) < 28 or header[:8] != _JOURNAL_MAGIC:
                logfunc(f'{label}: {relative}: Paths names a live htu.db-journal without a journal header, so the '
                        'database was not read (its rows could include changes that were never committed)')
                continue
        try:
            rows = _htu_rows(path, journal[0] if journal else None, f'{label}: {relative}')
        except (sqlite3.Error, OSError) as ex:
            logfunc(f'{label}: {relative}: {type(ex).__name__}: {ex}')
            continue
        for visit_time, url, title, host, transition, visit_date, hour, visit_id, url_id in rows:
            data_list.append((_float_ms(visit_time), _cell(url), _cell(title), _cell(host), _cell(transition),
                              _cell(visit_date), _cell(hour), _cell(visit_id), _cell(url_id),
                              origin[len('chrome-extension_'):-len('_0')])
                             + row_tail(store)[:3] + (relative,))
    data_headers = (('Visit Time', 'datetime'), 'URL', 'Title', 'Host', 'Transition',
                    'Visit Date (local, as stored)', ('Hour (local, as stored)', 'number'), ('Visit ID', 'number'),
                    ('URL ID', 'number'), 'Extension ID', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


# Transition names in the order of the extension's own list (js/utils.js lines 229-250 of the 1.8.9 build).
_HTU_TRANSITIONS = ('link', 'typed', 'auto_bookmark', 'auto_subframe', 'manual_subframe', 'generated',
                    'auto_toplevel', 'form_submit', 'reload', 'keyword', 'keyword_generated')
_HTU_TIME = re.compile(r'U?\d+\.?\d*')
_HTU_TRANSITION = re.compile(r'-?\d+|[a-z_]+', re.IGNORECASE)
_HTU_BACKUP_NAME = re.compile(r'htu_(?:auto)?backup_(\d{8}(?:_\d{6})?)(?:_(incremental|full))?')
_WINDOWS_EPOCH_US = 11644473600000000


def _htu_backup_kind(name):
    """The kind of backup and the local date or time in a backup file's name, as the extension names them."""
    match = _HTU_BACKUP_NAME.match(name)
    if match is None:
        return '', ''
    if name.startswith('htu_autobackup_'):
        return f'Auto backup ({match.group(2) or "type not in the name"})', match.group(1)
    return 'Export History', match.group(1)


def _htu_transition(value):
    if re.fullmatch(r'-?\d+', value):
        try:
            number = int(value) & 0xFF
        except ValueError:
            return 'unknown'
        return _HTU_TRANSITIONS[number] if number < len(_HTU_TRANSITIONS) else 'unknown'
    return value


def _htu_backup_lines(handle, label, where):
    """Visits of one backup file, read the way the extension's own import reads it."""
    rows = []
    skipped = 0
    text = io.TextIOWrapper(handle, encoding='utf-8', errors='replace', newline=None)
    for number, line in enumerate(text, 1):
        if not line.endswith('\n'):
            logfunc(f'{label}: {where}: line {number}, the last, has no line break; the file may be cut short')
        line = line.rstrip('\n')
        if not line:
            continue
        columns = line.split('\t')
        if len(columns) not in (3, 4):
            skipped += 1
            logfunc(f'{label}: {where}: line {number} has {len(columns)} tab-separated fields, not 3 or 4; not read')
            continue
        url, visit_time, transition = columns[:3]
        title = columns[3] if len(columns) == 4 else ''
        if not url or not _HTU_TIME.fullmatch(visit_time) or not _HTU_TRANSITION.fullmatch(transition):
            skipped += 1
            logfunc(f'{label}: {where}: line {number} has a field the extension\'s import rejects; not read')
            continue
        if visit_time.startswith('U'):
            when = _float_ms(visit_time[1:])
        else:
            when = _float_ms((decimal.Decimal(visit_time) - _WINDOWS_EPOCH_US) / 1000)
        rows.append((when, url, title, _htu_transition(transition), transition, number))
    if skipped:
        logfunc(f'{label}: {where}: {skipped} line(s) not read')
    return rows


@artifact_processor
def chromiumHistoryTrendsUnlimitedBackups(context):
    label = 'History Trends Unlimited Backup Files'
    data_list = []
    sources = []
    for path in sorted(set(context.get_files_found())):
        if not os.path.isfile(path):
            continue
        name = os.path.basename(path)
        kind, named = _htu_backup_kind(name)
        if not kind:
            continue
        relative = context.get_relative_path(path)
        sources.append(path)
        parts = []
        try:
            if name.lower().endswith('.zip'):
                with zipfile.ZipFile(path) as archive:
                    entries = [entry for entry in archive.infolist() if entry.filename.lower().endswith('.tsv')]
                    counts = {}
                    for entry in entries:
                        counts[entry.filename] = counts.get(entry.filename, 0) + 1
                    seen = {}
                    for entry in sorted(entries, key=lambda one: one.filename):
                        seen[entry.filename] = seen.get(entry.filename, 0) + 1
                        member = entry.filename
                        if counts[member] > 1:
                            member = f'{member}, entry {seen[member]} of {counts[member]} with that name'
                        try:
                            with archive.open(entry) as handle:
                                parts.append((f'{relative} (member {member})',
                                              _htu_backup_lines(handle, label, f'{relative} member {member}')))
                        except (OSError, RuntimeError, NotImplementedError, zipfile.BadZipFile, EOFError, zlib.error) as ex:
                            logfunc(f'{label}: {relative}: member {member}: {type(ex).__name__}: {ex}')
            else:
                with open(path, 'rb') as handle:
                    parts.append((relative, _htu_backup_lines(handle, label, relative)))
        except (OSError, zipfile.BadZipFile, EOFError, zlib.error) as ex:
            logfunc(f'{label}: {relative}: {type(ex).__name__}: {ex}')
        for where, rows in parts:
            for when, url, title, transition, stored, number in rows:
                data_list.append((when, url, title, transition, stored, kind, named, number, where))
    data_headers = (('Visit Time', 'datetime'), 'URL', 'Title', 'Transition', 'Transition (as stored)',
                    'Backup Kind', 'Date or Time in File Name (local)', ('Line', 'number'), 'Source File')
    return data_headers, data_list, '\n'.join(sources)


_PAC_PREFIXES = ('[User PAC: set] Store: PAC, ', '[User PAC: update] Store: PAC, ')
_CHECK_PREFIX = '[connectionCheck] result: '


def _site_rules(filters):
    if not isinstance(filters, list):
        return _cell(filters)
    out = []
    for rule in filters:
        if isinstance(rule, dict) and isinstance(rule.get('value'), str):
            mode = 'proxy' if rule.get('proxyMode') is True else 'direct' if rule.get('proxyMode') is False \
                else _same(rule.get('proxyMode'))
            out.append(f"{rule['value']} ({mode}, {_cell(rule.get('country')) or 'no country'})")
        else:
            out.append(_same(rule))
    return '; '.join(out)


def _pac_columns(pac):
    if not isinstance(pac, dict):
        return '', '', ''
    return _cell(pac.get('mode')), _cell(pac.get('country')), _site_rules(pac.get('filters'))


@artifact_processor
def chromiumBrowsecVpnSettings(context):
    label = 'Browsec VPN Settings'
    data_list = []
    sources = []
    for store in profile_folders(context, _settings_folder(_BROWSEC, 'Browsec Local Extension Settings'), label):
        log_versions = _json_versions(store, 'log', label)
        if log_versions is None:
            continue
        sources.append(store.path)
        pac_versions = _json_versions(store, 'userPac', label) or []
        log_seq, log_live, entries = log_versions[-1] if log_versions else (None, False, [])
        if log_live and isinstance(entries, list):
            for entry in entries:
                if not isinstance(entry, dict) or not isinstance(entry.get('record'), str):
                    continue
                record = entry['record']
                time = _ms_time(entry.get('timestamp'))
                prefix = next((p for p in _PAC_PREFIXES if record.startswith(p)), None)
                if prefix:
                    try:
                        pac = json.loads(record[len(prefix):])
                    except ValueError:
                        pac = None
                    data_list.append((time, 'Log entry', prefix.split(']')[0] + ']') + _pac_columns(pac)
                                     + ('', '', record, log_seq) + row_tail(store))
                elif record.startswith(_CHECK_PREFIX):
                    fields = dict(part.split('=', 1) for part in record[len(_CHECK_PREFIX):].split() if '=' in part)
                    data_list.append((time, 'Log entry', '[connectionCheck] result', '', '', '',
                                      fields.get('domain', ''), fields.get('success', ''), record, log_seq)
                                     + row_tail(store))
        elif log_versions:
            logfunc(f'{label}: {store.relative}: the newest log record is not a list of entries')
        if pac_versions:
            seq, live, pac = pac_versions[-1]
            if live and isinstance(pac, dict):
                data_list.append(('', 'Stored setting (userPac)', '') + _pac_columns(pac)
                                 + ('', '', _same(pac), seq) + row_tail(store))
            else:
                data_list.append(('', 'Stored setting (userPac)', '', '', '', '', '', '',
                                  'Deletion' if live is False else _NOT_OBJECT, seq) + row_tail(store))
    data_headers = (('Time', 'datetime'), 'Source', 'Log Message', 'Mode', 'Country', 'Site Rules',
                    'Checked Server', 'Check Success', 'Stored Text', ('Sequence', 'number'), 'Browser', 'Profile',
                    'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


def _tab_rows(windows):
    for window in windows if isinstance(windows, list) else ():
        if not isinstance(window, dict):
            continue
        tabs = window.get('tabs') or window.get('links')
        for tab in tabs if isinstance(tabs, list) else ():
            if isinstance(tab, dict):
                yield window, tab


@artifact_processor
def chromiumSessionBuddySaved(context):
    label = 'Session Buddy Collections and History'
    data_list = []
    sources = []
    folder = _indexeddb_folder(_SESSION_BUDDY, 'Session Buddy IndexedDB')
    for store in profile_folders(context, folder, label):
        read_any = False
        for database, object_store, kind in (('nxsCollections', 'collections', 'Collection'),
                                             ('nxsClientHistory', 'clientHistory', 'History')):
            read = _indexeddb_records(store, database, object_store, label)
            if read is None:
                continue
            read_any = True
            records, unsure = read
            for key, versions in _versions(records).items():
                newest_seq = versions[-1][0]
                for seq, live, value in versions:
                    if not live:
                        data_list.append(('', '', '', kind, '', '', '', '', '', _cell(key), 'Deletion', seq)
                                         + row_tail(store))
                        continue
                    if not isinstance(value, dict):
                        logfunc(f'{label}: {store.relative}: {object_store} {key!r} seq {seq} is not an object')
                        data_list.append(('', '', '', kind, '', '', '', '', '', _cell(key), _NOT_OBJECT, seq)
                                         + row_tail(store))
                        continue
                    record = _record_label(seq, newest_seq, key in unsure)
                    if kind == 'Collection':
                        head = (_ms_time(value.get('created')), _ms_time(value.get('updated')), '', kind,
                                _cell(value.get('title')))
                        windows = value.get('folders')
                    else:
                        head = (_ms_time(value.get('created')), '', _ms_time(value.get('instant')),
                                f"{kind} ({_cell(value.get('type'))})", '')
                        windows = value.get('windows')
                    tabs = list(_tab_rows(windows))
                    if not tabs:
                        data_list.append(head + ('', '', '', '', _cell(key), record, seq) + row_tail(store))
                    for window, tab in tabs:
                        data_list.append(head + (_cell(tab.get('title')), _cell(tab.get('url')),
                                                 _cell(_whole(window.get('id'))), _cell(_whole(tab.get('id'))),
                                                 _cell(key), record, seq) + row_tail(store))
        if read_any:
            sources.append(store.path)
    data_headers = (('Created', 'datetime'), ('Updated', 'datetime'), ('Snapshot Time', 'datetime'), 'Kind',
                    'Collection Title', 'Tab Title', 'Tab URL', 'Window or Folder ID', 'Tab ID', 'Record ID',
                    'Record', ('Sequence', 'number'), 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


_NOT_OBJECT = 'Unknown (this version is not an object)'
_UNDECODED = 'Unknown (the value is not a JSON object; not shown)'
_MOMENTUM_ORIGINS = {f'chrome-extension://{one}' for one in (_MOMENTUM, _MOMENTUM_EDGE)}
_MOMENTUM_KEYS = {'login:data': 'name', 'momentum-customization-1': 'displayname',
                  'siteBlockerSession:lastFocus': None}


def _momentum_local_storage(store, label):
    """[(extension id, key, [(seq, live, text)])] of the Momentum Local Storage keys read, versions in sequence order.

    Versions are grouped per origin and key, so a profile holding both the Chrome Web Store and the Edge
    Add-ons install keeps each install's newest value apart.
    """
    keys = {}
    try:
        for record in read_records(store.path):
            if record.origin not in _MOMENTUM_ORIGINS or record.key not in _MOMENTUM_KEYS:
                continue
            keys.setdefault((record.origin, record.key), []).append((record.sequence, record.is_live, record.value))
    except Exception as ex:  # pylint: disable=broad-exception-caught
        logfunc(f'{label}: could not read {store.relative}: {type(ex).__name__}: {ex}')
        return None
    return sorted(((origin[len('chrome-extension://'):], key, sorted(set(v), key=lambda item: item[0]))
                   for (origin, key), v in keys.items()),
                  key=lambda item: item[2][0][0])


@artifact_processor
def chromiumMomentumEntries(context):
    label = 'Momentum Name, Focus and Tasks'
    data_list = []
    sources = []
    folder = _indexeddb_folder((_MOMENTUM, _MOMENTUM_EDGE), 'Momentum IndexedDB')
    for store in profile_folders(context, folder, label):
        read_any = False
        extension_id = store.name[len('IndexedDB/chrome-extension_'):-len('_0.indexeddb.leveldb')]
        for database, kind in (('syncedDb:focus', 'Focus'), ('syncedDb:tasks', 'Task')):
            read = _indexeddb_records(store, database, 'data', label)
            if read is None:
                continue
            read_any = True
            records, unsure = read
            for key, versions in _versions(records).items():
                newest_seq = versions[-1][0]
                for seq, live, value in versions:
                    if not live:
                        data_list.append(('', '', kind, '', '', '', '', _cell(key), 'Deletion', seq,
                                          f'IndexedDB {database}', extension_id)
                                         + row_tail(store))
                        continue
                    if not isinstance(value, dict):
                        data_list.append(('', '', kind, '', '', '', '', _cell(key), _NOT_OBJECT, seq,
                                          f'IndexedDB {database}', extension_id) + row_tail(store))
                        continue
                    record = _record_label(seq, newest_seq, key in unsure)
                    if kind == 'Focus':
                        data_list.append((_ms_time(value.get('createdDate')), '', kind, _cell(value.get('focus')),
                                          _cell(value.get('forDate')), _cell(value.get('completed')), '',
                                          _cell(key), record, seq, f'IndexedDB {database}', extension_id) + row_tail(store))
                    else:
                        data_list.append(('', _iso_time(value.get('updateTime')), kind, _cell(value.get('title')),
                                          _cell(value.get('dueDate')), _cell(value.get('completed')),
                                          _cell(value.get('listId')), _cell(key), record, seq,
                                          f'IndexedDB {database}', extension_id) + row_tail(store))
        if read_any:
            sources.append(store.path)
    for store in profile_folders(context, LOCAL_STORAGE, label):
        keys = _momentum_local_storage(store, label)
        if not keys:
            continue
        sources.append(store.path)
        for extension_id, key, versions in keys:
            newest_seq = versions[-1][0]
            field = _MOMENTUM_KEYS[key]
            kind = 'Focus' if field is None else 'Name'
            for seq, live, text in versions:
                if not live:
                    data_list.append(('', '', kind, '', '', '', '', key, 'Deletion', seq, 'Local Storage', extension_id)
                                     + row_tail(store))
                    continue
                shown = text
                if field is not None:
                    try:
                        parsed = json.loads(text)
                        shown = _cell(parsed.get(field)) if isinstance(parsed, dict) else _UNDECODED
                    except ValueError:
                        shown = _UNDECODED
                data_list.append(('', '', kind, shown, '', '', '', key,
                                  'Current value' if seq == newest_seq else 'Earlier value', seq, 'Local Storage', extension_id)
                                 + row_tail(store))
    data_headers = (('Created', 'datetime'), ('Updated', 'datetime'), 'Kind', 'Text', 'For Date or Due Date (as stored)',
                    'Completed', 'Task List ID', 'Key', 'Record', ('Sequence', 'number'), 'Store', 'Extension ID',
                    'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)
