__artifacts_v2__ = {
    "chromiumOneTabSavedTabs": {
        "name": "OneTab Saved Tabs",
        "description": "Tabs the OneTab extension saved in Chromium-based browser profiles, read from its IndexedDB item store: each tab's title and URL with its created and modified times and the group it was saved in.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-01",
        "last_update_date": "2026-12-01",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the IndexedDB database onetab, object store item, of the OneTab extension (id chphlpgkkbolifaimnlloiipkdnihall) from the profile's IndexedDB/chrome-extension_<id>_0.indexeddb.leveldb folder, with the vendored ccl_chromium_indexeddb reader. OneTab publishes no source, so the field meanings are from the known data windows11_arm_chrome_ext_batch1_k1, k2 and k3_known_20261201 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Clear browsing data, run with the dialog's default time range and boxes, not All time, k3 is k2 after the extension was removed): with four fictional test pages open, OneTab's toolbar button was clicked; OneTab closed the four tabs, and the store then held one item per tab (type tab, with title, url, createDate, modifyDate and parentIds) and one group item of groupType window, with its createDate, that the tabs' parentIds named; three other group items (root, quickList and trash) were already there from install. One row per stored version of each tab item; items are in the order they were first written, and each item's versions follow it in write order; a version identical to the one before it is shown once. Created, Modified and Group Created are createDate, modifyDate and the group's createDate read as milliseconds since 1970 UTC. The four tabs were saved together, so on k1 Created and Modified held one value on all 4 rows (13:30:34.832 UTC), Group Created held one value (13:30:34.834 UTC), Group ID held one value and Group Type (as stored) held window. Group ID is the first id in the tab's parentIds; Group Created and Group Type (as stored) come from the group's version at or before the tab's write, and are blank when the reader could not decode a version of that group. Only the onetab database's item store is read. Record is Current value for an item's newest record, Earlier value for older versions still in the LevelDB files, Unknown (a version of this key did not decode) on the newest decoded version when the reader could not decode another version of that item, and Deletion for a deletion record of an item that held a tab (no title or URL is shown for it); Record held Current value on all 4 rows. Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Clear browsing data left the 4 rows (k2); removal deleted the folder (k3, no row). Not read: the other object stores of the database (attr held install times and the version on the known data) and the localBackup values in OneTab's Local Extension Settings (a gzip of the items; on k1 the last one was written before the tabs were saved). Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Google/Chrome/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/.config/google-chrome/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/AppData/Local/Chromium/User Data/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Chromium/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/.config/chromium/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/snap/chromium/common/chromium/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Microsoft Edge/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/.config/microsoft-edge/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/.config/BraveSoftware/Brave-Browser/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/AppData/Local/Vivaldi/User Data/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Vivaldi/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/.config/vivaldi/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/360se6/User Data/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/.config/opera/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "bookmark",
        "sample_data": {
            "windows11_arm_chrome_ext_batch1_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, OneTab 2.24 | 4 rows",
            "windows11_arm_chrome_ext_batch1_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, OneTab 2.24 | 4 rows",
            "windows11_arm_chrome_ext_batch1_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, OneTab 2.24 removed | 0 rows (the extension was removed and its folder is gone)",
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
    "chromiumTabSessionManagerSessions": {
        "name": "Tab Session Manager Sessions",
        "description": "Sessions the Tab Session Manager extension saved in Chromium-based browser profiles, one row per tab of each stored version of a session, with the session's save time, the tab's last-accessed time, title and URL.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-01",
        "last_update_date": "2026-12-01",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the IndexedDB database sessions, object store sessions, of the Tab Session Manager extension (id iaiomicjabeggjcfkbimgmglanimpnae; src/background/sessions.js lines 12-16 at https://github.com/sienori/Tab-Session-Manager/blob/113b272d6b5a2159f50181d1771163c20381ad6c/src/background/sessions.js#L12-L16) from the profile's IndexedDB/chrome-extension_<id>_0.indexeddb.leveldb folder, with the vendored ccl_chromium_indexeddb reader. A session holds the name, tag, date and sessionStartTime the extension sets and the tab objects the browser's tabs.query returned, keyed by window id and tab id (https://github.com/sienori/Tab-Session-Manager/blob/113b272d6b5a2159f50181d1771163c20381ad6c/src/background/save.js#L24-L70); tabs of private windows are skipped unless the extension's setting saves them (same file lines 50-54). One row per tab of each stored version of each session; sessions are in the order they were first written, and each session's versions follow it in write order, so Sequence (not the row order) gives the order of writes across sessions; a version identical to the one before it is shown once, and a session with no tab is one row. Session Saved is date, milliseconds since 1970 UTC: Date.now() when the session was built (save.js line 32), reset when a window-close session is saved (autoSave.js line 138); a browserExit session is a copy of the temp session and keeps its date. Browser Session Start is sessionStartTime (save.js line 35), which the extension sets when the browser starts and when the extension is installed or updated (background.js line 61, onInstalledListener.js line 22); on k1 it is the install time, not Chrome's start. Tab Last Accessed is the tab's lastAccessed, which Chromium defines as the last time the tab became active in its window in milliseconds since 1970 (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/chrome/common/extensions/api/tabs.json#L64). Tags is the session's tag list as stored: the extension tags its running autosave temp, the save made when a window closes winClose and the save made at browser exit browserExit (https://github.com/sienori/Tab-Session-Manager/blob/113b272d6b5a2159f50181d1771163c20381ad6c/src/background/autoSave.js#L62, same file lines 139 and 158). Only the sessions database's sessions store is read. Record is Current value for a session's newest record, Earlier value for older versions still in the LevelDB files, Unknown (a version of this key did not decode) on the newest decoded version when the reader could not decode another version of that session, and Deletion for a deletion record (Session ID is kept on it). On the known data windows11_arm_chrome_ext_batch1_k1, k2 and k3_known_20261201 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Clear browsing data, run with the dialog's default time range and boxes, not All time, k3 is k2 after the extension was removed), the temp session was saved again about 1.5 s after tab changes (autoSave.js line 91), and its 13 stored versions on k1 (12 earlier, 1 current) list the tabs open at each save, so the rows read as a timeline of open tabs: k1 gave 26 rows from 14 stored versions (13 of the temp session and one winClose session from a closed second window); Browser Session Start held one value on all 26 k1 rows. k2 gave 35 rows: the browserExit session (written when Chrome next started, with Session Saved equal to the last temp save) and 3 more temp versions. Clear browsing data did not remove the sessions; removal deleted the folder (k3, no row). Session Name is the name as stored; on the known data it was the active tab's title. Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Not read: the extension's settings in its Local Extension Settings. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Google/Chrome/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/.config/google-chrome/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/AppData/Local/Chromium/User Data/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Chromium/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/.config/chromium/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/snap/chromium/common/chromium/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Microsoft Edge/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/.config/microsoft-edge/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/.config/BraveSoftware/Brave-Browser/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/AppData/Local/Vivaldi/User Data/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Vivaldi/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/.config/vivaldi/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/AppData/Roaming/360se6/User Data/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/.config/opera/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "layers",
        "sample_data": {
            "windows11_arm_chrome_ext_batch1_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Tab Session Manager 7.4.0 | 26 rows",
            "windows11_arm_chrome_ext_batch1_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Tab Session Manager 7.4.0 | 35 rows",
            "windows11_arm_chrome_ext_batch1_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Tab Session Manager 7.4.0 removed | 0 rows (the extension was removed and its folder is gone)",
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
    "chromiumObsidianClipperHistory": {
        "name": "Obsidian Web Clipper History",
        "description": 'Pages the Obsidian Web Clipper extension recorded in its clip history in Chromium-based browser profiles: the time, the action (such as copy to clipboard or add to Obsidian), the page title and URL.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-01",
        "last_update_date": "2026-12-01",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the history key of the Obsidian Web Clipper extension (id cnjifjpddelmedmihgijeibhnjfabmlf) in its Local Extension Settings folder, with the LevelDB reader in scripts/vendor/ccl. The extension adds an entry with datetime (new Date().toISOString()), url, action, title, vault and path, newest first, and keeps the newest 1,000 (https://github.com/obsidianmd/obsidian-clipper/blob/048e5ba7d392b580818da71da97f0eb82d1e9207/src/utils/storage-utils.ts#L301-L328). Its code records the actions addToObsidian, saveFile, copyToClipboard, share and readerMode. Every entry found in any stored version of the key is one row, each entry once. Time is datetime read as UTC. Action (as stored) is the action name, such as copyToClipboard, saveFile or addToObsidian. In Newest Value is Yes when the entry is in the key's newest value, No when it is only in an earlier value still in the LevelDB files, says so when the key's newest record is a deletion, and is Unknown when the newest value does not decode or is not of the expected shape, so an older value is never shown as current. First Seen Sequence is the LevelDB sequence number of the first value holding the entry. On the known data windows11_arm_chrome_ext_batch1_k1, k2 and k3_known_20261201 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Clear browsing data, run with the dialog's default time range and boxes, not All time, k3 is k2 after the extension was removed), the clipper's Copy to clipboard was used once on a fictional page: 1 row on k1 and k2, with Time 13:29:50.476 UTC, 0.4 s before the copied text's time in Clipboard History Manager; Vault held no value on the 1 row (no Obsidian vault was set up) and Path held Clippings. Opening the clipper's reading view with its keyboard shortcut left no history entry; the source has a readerMode action (https://github.com/obsidianmd/obsidian-clipper/blob/048e5ba7d392b580818da71da97f0eb82d1e9207/src/background.ts#L528), and why none was recorded here is not established. Removal deleted the folder (k3, no row). Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Not read: the clipper's settings and templates in Sync Extension Settings and its domains key. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/google-chrome/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/chromium/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/vivaldi/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/opera/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "scissors",
        "sample_data": {
            "windows11_arm_chrome_ext_batch1_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Obsidian Web Clipper 1.8.5 | 1 row",
            "windows11_arm_chrome_ext_batch1_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Obsidian Web Clipper 1.8.5 | 1 row",
            "windows11_arm_chrome_ext_batch1_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Obsidian Web Clipper 1.8.5 removed | 0 rows (the extension was removed and its folder is gone)",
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
    "chromiumObsidianClipperHighlights": {
        "name": "Obsidian Web Clipper Highlights",
        "description": "Text highlighted on web pages with the Obsidian Web Clipper extension in Chromium-based browser profiles: the page URL and title, the highlighted content, notes and, where the highlight's id carries one, the time it was made.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-01",
        "last_update_date": "2026-12-01",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the highlights key of the Obsidian Web Clipper extension (id cnjifjpddelmedmihgijeibhnjfabmlf) in its Local Extension Settings folder, with the LevelDB reader in scripts/vendor/ccl: an object keyed by page URL, each holding the page url, title and a list of highlights with id, content, notes and position fields. Every highlight found in any stored version of the key is one row, each once; when its content, notes or its page's stored URL or title changed between versions, each form is its own row. Highlighted Content (HTML as stored) is the content field: for a text highlight the selected fragment wrapped in a copy of its block element, for an element highlight the element's HTML, and for a merged highlight plain text (https://github.com/obsidianmd/obsidian-clipper/blob/048e5ba7d392b580818da71da97f0eb82d1e9207/src/utils/highlighter.ts#L556, same file lines 715-725 and 994). Notes lists the highlight's notes. Created is read from the highlight id when it is 13 digits, alone or followed by _tx_<n>: the clipper builds a text highlight's id from Date.now() as <milliseconds>_tx_<n> (same file lines 648 and 733), and a bare 13-digit id is the time an element was highlighted or two highlights were merged, or an imported entry's time plus its position (same file lines 558, 996 and 1165). Other ids leave Created blank. In Newest Value is Yes when the highlight is in the key's newest value and No when it is only in an earlier value still in the LevelDB files, says so when the key's newest record is a deletion, and is Unknown when the newest value does not decode or is not of the expected shape, so an older value is never shown as current. On the known data windows11_arm_chrome_ext_batch1_k1, k2 and k3_known_20261201 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Clear browsing data, run with the dialog's default time range and boxes, not All time, k3 is k2 after the extension was removed), two highlights were made on one fictional page, the logged sentence and a word an earlier double-click had selected: 2 rows on k1 and k2, Created 13:29:21.711 and 13:29:28.078 UTC; Notes held no value on the 2 rows (no note was written). Removal deleted the folder (k3, no row). Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/google-chrome/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/chromium/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/vivaldi/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/opera/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "edit-3",
        "sample_data": {
            "windows11_arm_chrome_ext_batch1_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Obsidian Web Clipper 1.8.5 | 2 rows",
            "windows11_arm_chrome_ext_batch1_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Obsidian Web Clipper 1.8.5 | 2 rows",
            "windows11_arm_chrome_ext_batch1_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Obsidian Web Clipper 1.8.5 removed | 0 rows (the extension was removed and its folder is gone)",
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
    "chromiumClipboardHistoryEntries": {
        "name": "Clipboard History Manager Entries",
        "description": 'Text copied to the clipboard as recorded by the Clipboard History Manager extension in Chromium-based browser profiles, with the time each was copied.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-01",
        "last_update_date": "2026-12-01",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the entryIdSetentries key of the Clipboard History Manager extension (id ombhfdknibjljckajldielimdjcomcek) in its Local Extension Settings folder, with the LevelDB reader in scripts/vendor/ccl; the value is JSON text holding a JSON list. With no cloud account signed in, the extension records each text copied to the clipboard as an entry with id (the SHA-256 of the text), createdAt and copiedAt (Date.now() milliseconds) and content, and when the same text is copied again it updates copiedAt only (https://github.com/ayoung19/clipboard-history/blob/2a6f7364db8e4c3e214e167e495ad3880afd7394/utils/storage.ts#L158-L172). Capture is turned on at install, and the extension reads the system clipboard every 800 ms (https://github.com/ayoung19/clipboard-history/blob/2a6f7364db8e4c3e214e167e495ad3880afd7394/utils/background.ts#L40-L56), so text copied outside the browser is recorded too; on the known data the string placed on the clipboard before install was recorded once the extension was installed. Every entry found in any stored version of the key is one row, each version of an entry once, so a text copied again appears with each Copied At still in the files. In Newest Value is Yes when the entry is in the key's newest value, No when it is only in an earlier value, says so when the key's newest record is a deletion, and is Unknown when the newest value does not decode or is not of the expected shape, so an older value is never shown as current. On the known data windows11_arm_chrome_ext_batch1_k1, k2 and k3_known_20261201 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Clear browsing data, run with the dialog's default time range and boxes, not All time, k3 is k2 after the extension was removed), the clipboard was set to a fictional string before install, and three marked texts and one clip were copied: 5 rows on k1 and k2 (the preset string, the three texts and the clip). Each text was copied once, so Copied At equals Created At on every row. Copied At is 0.6 to 0.8 s after the logged action for the three marked texts and 0.4 s after the clipper's history time for the clip; the preset string's Copied At is after the install. Removal deleted the folder (k3, no row); the copied texts can still be in Extension State, shown by the Clipboard History Manager Paste Menu Texts artifact. Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Not read: clipboardSnapshot (the last clipboard content), favorites and tags, and the extension's IndexedDB folder (its cloud client's store, which held two empty bookkeeping keys on the known data). Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/.config/google-chrome/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/.config/chromium/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/.config/vivaldi/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
            '*/.config/opera/*/Local Extension Settings/ombhfdknibjljckajldielimdjcomcek/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "clipboard",
        "sample_data": {
            "windows11_arm_chrome_ext_batch1_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Clipboard History Manager 1.4.20 | 5 rows",
            "windows11_arm_chrome_ext_batch1_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Clipboard History Manager 1.4.20 | 5 rows",
            "windows11_arm_chrome_ext_batch1_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Clipboard History Manager 1.4.20 removed | 0 rows (the extension was removed and its folder is gone)",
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
    "chromiumClipboardHistoryPasteMenu": {
        "name": "Clipboard History Manager Paste Menu Texts",
        "description": 'Copied texts that the Clipboard History Manager extension listed in its Paste context menu, read from the Extension State folder of Chromium-based browser profiles, where they can remain after the extension is removed.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-01",
        "last_update_date": "2026-12-01",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the Extension State folder of each Chromium-based browser profile, a LevelDB store whose keys are <extension id>.<key> (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/state_store.cc#L25-L28), with the LevelDB reader in scripts/vendor/ccl, and reports the context_menus key of the Clipboard History Manager extension (id ombhfdknibjljckajldielimdjcomcek): Chromium stores an extension's context menu items there (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/chrome/browser/extensions/menu_manager.cc#L64-L76). The extension builds a Paste menu whose items are the newest 20 copied texts, each with the id paste/all/<entry id> and the text as its title, and up to 40 favorites under paste/favorites (https://github.com/ayoung19/clipboard-history/blob/2a6f7364db8e4c3e214e167e495ad3880afd7394/background/messages/updateContextMenus.ts#L140-L155). One row per distinct copied text and menu found in any stored version of the key. Copied Text is the item title; Menu (as stored) is all, favorites or cloud from the item id; Entry ID is the id's last part. Items under paste/tags, which also carry a copied text as title, are not read. Text Matches Entry ID is Yes when the SHA-256 of the title equals the entry id, the extension's own id for the text, which shows the title is the whole copied text; it held Yes on every known-data row. A No does not show the title was cut: cloud entries have another kind of id, and an empty text is stored as a one-space title. Records counts the stored versions holding the text, and First Sequence and Last Sequence are the LevelDB sequence numbers of the first and last. In Newest Menu is Yes when the text is in the key's newest value, No when it is only in earlier values, says so when the key's newest record is a deletion, and is Unknown when the newest value does not decode or is not of the expected shape, so an older value is never shown as current. Chromium deletes an extension's Extension State keys when it is uninstalled and also when it is installed or updated (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/state_store.cc#L167-L180), so a deletion alone does not show that the extension was removed. On the known data windows11_arm_chrome_ext_batch1_k1, k2 and k3_known_20261201 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Clear browsing data, run with the dialog's default time range and boxes, not All time, k3 is k2 after the extension was removed): 5 rows on k1 and k2, the same five texts as the entries artifact; on k3, after the extension was removed and its Local Extension Settings folder deleted, the 5 texts were still in the folder's earlier values behind one deletion record. The menu items hold no copy time. Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Extension State/*',
            '*/Library/Application Support/Google/Chrome/*/Extension State/*',
            '*/.config/google-chrome/*/Extension State/*',
            '*/AppData/Local/Chromium/User Data/*/Extension State/*',
            '*/Library/Application Support/Chromium/*/Extension State/*',
            '*/.config/chromium/*/Extension State/*',
            '*/snap/chromium/common/chromium/*/Extension State/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Extension State/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Extension State/*',
            '*/Library/Application Support/Microsoft Edge/*/Extension State/*',
            '*/.config/microsoft-edge/*/Extension State/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Extension State/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Extension State/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Extension State/*',
            '*/AppData/Local/Vivaldi/User Data/*/Extension State/*',
            '*/Library/Application Support/Vivaldi/*/Extension State/*',
            '*/.config/vivaldi/*/Extension State/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Extension State/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Extension State/*',
            '*/AppData/Roaming/360se6/User Data/*/Extension State/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Extension State/*',
            '*/.config/opera/*/Extension State/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "clipboard",
        "sample_data": {
            "windows11_arm_chrome_ext_batch1_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Clipboard History Manager 1.4.20 | 5 rows",
            "windows11_arm_chrome_ext_batch1_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Clipboard History Manager 1.4.20 | 5 rows",
            "windows11_arm_chrome_ext_batch1_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Clipboard History Manager 1.4.20 removed | 5 rows",
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Extension State held no Clipboard History Manager key)",
            "windows11_arm_chrome_extensions_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Extension State held no Clipboard History Manager key)",
            "windows11_arm_chrome_extensions_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (Extension State held no Clipboard History Manager key)",
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 0 rows (Extension State held no Clipboard History Manager key)",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge 108.0.1462.54 | 0 rows (Extension State held no Clipboard History Manager key)",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601, Google Chrome | 0 rows (Extension State held no Clipboard History Manager key)",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 0 rows (Extension State held no Clipboard History Manager key)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100, Microsoft Edge | 0 rows (Extension State held no Clipboard History Manager key)",
            "ou_ransomware_server2022": "Windows Server 2022 build 20348, Microsoft Edge 118.0.2088.76 and 120.0.2210.144 | 0 rows (Extension State held no Clipboard History Manager key)",
            "hexordia_mvs2025_chromeos": "ChromeOS 129 (16002.60.0) | 0 rows (no member matches the declared paths)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 0 rows (Extension State held no Clipboard History Manager key)",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36, Opera GX 139.0.6053.63 and 360 Safe Browser 16.1.2000.64 | 0 rows (Extension State held no Clipboard History Manager key)",
        },
    },
}

import datetime
import hashlib
import json
import re

from scripts.artifacts.chromiumExtensionData import _by_key, _read
from scripts.chromium.browser_profiles import row_tail
from scripts.chromium.web_storage import profile_folders
from scripts.ilapfuncs import artifact_processor, logfunc
from scripts.vendor.ccl import ccl_chromium_indexeddb as idb

_ONETAB = 'chphlpgkkbolifaimnlloiipkdnihall'
_TAB_SESSION_MANAGER = 'iaiomicjabeggjcfkbimgmglanimpnae'
_CLIPBOARD_HISTORY = 'ombhfdknibjljckajldielimdjcomcek'
_OBSIDIAN_CLIPPER = 'cnjifjpddelmedmihgijeibhnjfabmlf'
_KEY_DELETED = "No (the key's newest record is a deletion)"
_UNKNOWN = "Unknown (the key's newest value does not decode)"
_UNSURE_CURRENT = 'Unknown (a version of this key did not decode)'


def _settings_folder(extension_id, folder_label):
    def wanted(name):
        return name == f'Local Extension Settings/{extension_id}'
    wanted.folder_label = folder_label
    return wanted


def _indexeddb_folder(extension_id, folder_label):
    def wanted(name):
        return name == f'IndexedDB/chrome-extension_{extension_id}_0.indexeddb.leveldb'
    wanted.folder_label = folder_label
    return wanted


def _state_folder(name):
    return name == 'Extension State'


_state_folder.folder_label = 'Extension State'


def _ms_time(value):
    """Milliseconds since 1970-01-01 UTC as a datetime; '' for missing, non-numeric, zero or out of range."""
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
        return ''
    try:
        return datetime.datetime.fromtimestamp(value / 1000, tz=datetime.timezone.utc)
    except (OverflowError, OSError, ValueError):
        return ''


def _iso_time(value):
    """An ISO 8601 time with a Z or an offset as a UTC datetime; '' when it does not parse."""
    if not isinstance(value, str) or not value:
        return ''
    try:
        parsed = datetime.datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError:
        return ''
    if parsed.tzinfo is None:
        return ''
    try:
        return parsed.astimezone(datetime.timezone.utc)
    except OverflowError:
        return ''


def _whole(value):
    """A number that holds a whole value (V8 gives JavaScript numbers as floats) as an int; else as stored."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def _cell(value):
    """A stored value as a report cell: text and numbers as stored, anything else as JSON text."""
    if value is None:
        return ''
    if isinstance(value, str):
        # A lone surrogate (from an escaped JSON string) is shown escaped so the report can be written.
        return value.encode('utf-8', 'backslashreplace').decode('utf-8')
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return value
    return _same(value)


def _canonical(value):
    """A JSON-ready form of a decoded value whose map keys keep their type, so maps mixing number and
    text keys (JavaScript objects can) still compare."""
    if isinstance(value, dict):
        return ['map', sorted(([type(k).__name__, str(k)], _canonical(v)) for k, v in value.items())]
    if isinstance(value, (list, tuple)):
        return ['list', [_canonical(v) for v in value]]
    return [type(value).__name__, value if isinstance(value, (str, int, float, bool)) or value is None else str(value)]


def _same(value):
    """A stable text form of a decoded value, for comparing versions and for showing it."""
    try:
        return json.dumps(value, sort_keys=True, default=str)
    except TypeError:
        return json.dumps(_canonical(value))


def _indexeddb_records(store, database_name, object_store, label):
    """([(seq, live, key, value)] by sequence, keys with a version that did not decode) for one object store
    of the named database; None if unreadable.

    A write read twice, from a .log file and from an .ldb file, with the same sequence number and
    key, is kept once. A deletion has the value None.
    """
    skipped = []
    try:
        db = idb.IndexedDb(store.path)
    except Exception as ex:  # pylint: disable=broad-exception-caught
        logfunc(f'{label}: could not read {store.relative}: {type(ex).__name__}: {ex}')
        return None
    out = {}
    try:
        for database in db.global_metadata.db_ids:
            if database.name != database_name:
                continue
            top = db.get_database_metadata(database.dbid_no, idb.DatabaseMetadataType.MaximumObjectStoreId) or 0
            for store_id in range(1, top + 1):
                name = db.get_object_store_metadata(database.dbid_no, store_id, idb.ObjectStoreMetadataType.StoreName)
                if name != object_store:
                    continue
                for record in db.iterate_records(database.dbid_no, store_id, live_only=False,
                                                 bad_deserializer_data_handler=lambda key, _raw: skipped.append(key)):
                    out.setdefault((record.ldb_seq_no, record.key.raw_key),
                                   (record.ldb_seq_no, record.is_live, record.key.value, record.value))
    except Exception as ex:  # pylint: disable=broad-exception-caught
        logfunc(f'{label}: could not read {store.relative}: {type(ex).__name__}: {ex}')
        return None
    finally:
        db.close()
    unsure = set()
    for key in skipped:
        try:
            unsure.add(key.value)
        except TypeError:
            unsure.add(repr(key.value))
    if skipped:
        logfunc(f'{label}: {store.relative}: {len(skipped)} record(s) whose value does not decode, not shown')
    return sorted(out.values(), key=lambda item: item[0]), unsure


def _versions(records):
    """{key: [(seq, live, value)]} in sequence order, identical consecutive values of a key kept once (the later)."""
    keys = {}
    for seq, live, key, value in records:
        versions = keys.setdefault(key, [])
        if versions and versions[-1][1] and live and _same(versions[-1][2]) == _same(value):
            versions[-1] = (seq, live, value)
        else:
            versions.append((seq, live, value))
    return keys


def _record_label(seq, newest_seq, unsure=False):
    """Current value for the newest decoded version, unless a version of the key did not decode.

    The reader does not give the sequence of a version it cannot decode, so when a key has one the
    newest decoded version may not be the newest version.
    """
    if seq != newest_seq:
        return 'Earlier value'
    return _UNSURE_CURRENT if unsure else 'Current value'


@artifact_processor
def chromiumOneTabSavedTabs(context):
    label = 'OneTab Saved Tabs'
    data_list = []
    sources = []
    for store in profile_folders(context, _indexeddb_folder(_ONETAB, 'OneTab IndexedDB'), label):
        read = _indexeddb_records(store, 'onetab', 'item', label)
        if read is None:
            continue
        records, unsure = read
        sources.append(store.path)
        group_versions = {}
        for seq, live, key, value in records:
            if not live or (isinstance(value, dict) and value.get('type') == 'group'):
                group_versions.setdefault(key, []).append((seq, value if live else None))
        by_key = {}
        for seq, live, key, value in records:
            by_key.setdefault(key, []).append((seq, live, value))
        for key, raw in sorted(by_key.items(), key=lambda item: item[1][0][0]):
            # Resolve each tab write's group at its own sequence, then show a write once when it and
            # its group match the write before it.
            versions = []
            is_tab = False
            previous_tab = False
            for seq, live, value in raw:
                if not live:
                    # A deletion is a tab deletion only when the write just before it held a tab.
                    if previous_tab:
                        versions.append((seq, False, None, '', {}))
                    previous_tab = False
                    continue
                if not isinstance(value, dict) or value.get('type') != 'tab':
                    previous_tab = False
                    continue
                is_tab = True
                previous_tab = True
                parents = value.get('parentIds')
                group_id = parents[0] if isinstance(parents, list) and parents else ''
                if not isinstance(group_id, str):
                    logfunc(f'{label}: {store.relative}: item {key!r} seq {seq} has a parent id that is not text')
                    group_id = _same(group_id)
                    resolvable = False
                else:
                    resolvable = group_id not in unsure
                group = {}
                if resolvable:
                    # A group with a version the reader could not decode is left blank, not shown stale.
                    for group_seq, group_value in group_versions.get(group_id, []):
                        if group_seq <= seq:
                            group = group_value or {}
                if versions and versions[-1][1] and _same((versions[-1][2], versions[-1][4])) == _same((value, group)):
                    versions[-1] = (seq, True, value, group_id, group)
                else:
                    versions.append((seq, True, value, group_id, group))
            if not is_tab:
                continue
            newest_seq = raw[-1][0]
            for seq, live, value, group_id, group in versions:
                if not live:
                    data_list.append(('', '', '', '', '', '', '', 'Deletion', seq, _cell(key)) + row_tail(store))
                    continue
                data_list.append((_ms_time(value.get('createDate')), _ms_time(value.get('modifyDate')),
                                  _cell(value.get('title')), _cell(value.get('url')), _ms_time(group.get('createDate')),
                                  _cell(group_id), _cell(group.get('groupType')),
                                  _record_label(seq, newest_seq, key in unsure), seq, _cell(key)) + row_tail(store))
    data_headers = (('Created', 'datetime'), ('Modified', 'datetime'), 'Title', 'URL', ('Group Created', 'datetime'),
                    'Group ID', 'Group Type (as stored)', 'Record', ('Sequence', 'number'), 'Item ID', 'Browser',
                    'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def chromiumTabSessionManagerSessions(context):
    label = 'Tab Session Manager Sessions'
    data_list = []
    sources = []
    folder = _indexeddb_folder(_TAB_SESSION_MANAGER, 'Tab Session Manager IndexedDB')
    for store in profile_folders(context, folder, label):
        read = _indexeddb_records(store, 'sessions', 'sessions', label)
        if read is None:
            continue
        records, unsure = read
        sources.append(store.path)
        first_written = {}
        for seq, _live, key, _value in records:
            first_written.setdefault(key, seq)
        for key, versions in sorted(_versions(records).items(), key=lambda item, first=first_written: first[item[0]]):
            newest_seq = versions[-1][0]
            for seq, live, value in versions:
                if not live:
                    data_list.append(('', '', '', '', '', '', '', _cell(key), '', '', 'Deletion', seq) + row_tail(store))
                    continue
                if not isinstance(value, dict):
                    logfunc(f'{label}: {store.relative}: session {key!r} seq {seq} is not an object')
                    continue
                tags = value.get('tag')
                tags = ', '.join(str(t) for t in tags) if isinstance(tags, list) else str(tags or '')
                head = (_ms_time(value.get('date')), _ms_time(value.get('sessionStartTime')))
                record = _record_label(seq, newest_seq, key in unsure)
                tabs = []
                windows = value.get('windows')
                for window_id, window in (windows.items() if isinstance(windows, dict) else ()):
                    for tab in (window.values() if isinstance(window, dict) else ()):
                        if isinstance(tab, dict):
                            tabs.append((window_id, tab))
                if not tabs:
                    data_list.append((head[0], '', head[1], '', '', _cell(value.get('name')), _cell(tags), _cell(key),
                                      '', '', record, seq) + row_tail(store))
                for window_id, tab in tabs:
                    data_list.append((head[0], _ms_time(tab.get('lastAccessed')), head[1],
                                      _cell(tab.get('title')), _cell(tab.get('url')), _cell(value.get('name')),
                                      _cell(tags), _cell(key), _cell(_whole(window_id)), _cell(_whole(tab.get('id'))),
                                      record, seq) + row_tail(store))
    data_headers = (('Session Saved', 'datetime'), ('Tab Last Accessed', 'datetime'),
                    ('Browser Session Start', 'datetime'), 'Tab Title', 'Tab URL', 'Session Name', 'Tags',
                    'Session ID', 'Window ID', 'Tab ID', 'Record', ('Sequence', 'number'), 'Browser', 'Profile',
                    'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


def _json_versions(store, key_name, label, double_encoded=False):
    """[(seq, live, decoded value)] of one Local Extension Settings key; None if the folder is unreadable."""
    records = _read(store, label)
    if records is None:
        return None
    out = []
    for seq, deleted, value in _by_key(records).get(key_name.encode(), []):
        if deleted:
            out.append((seq, False, None))
            continue
        try:
            decoded = json.loads(value)
            if double_encoded and isinstance(decoded, str):
                decoded = json.loads(decoded)
        except ValueError as ex:
            logfunc(f'{label}: {store.relative}: {key_name} seq {seq} is not JSON ({ex})')
            out.append((seq, None, None))
            continue
        out.append((seq, True, decoded))
    return out


def _newest(versions, kind):
    """(status, value) of a key's newest record: live with a value of the expected type, deleted, or unknown.

    A live value that does not decode or is not of the expected type (JSON null included) is
    unknown, so an older value is never shown as the newest one.
    """
    if not versions:
        return 'unknown', None
    _seq, live, value = versions[-1]
    if live is False:
        return 'deleted', None
    if live and isinstance(value, kind):
        return 'live', value
    return 'unknown', None


def _membership(found, status):
    if status == 'live':
        return 'Yes' if found else 'No'
    return _KEY_DELETED if status == 'deleted' else _UNKNOWN


@artifact_processor
def chromiumObsidianClipperHistory(context):
    label = 'Obsidian Web Clipper History'
    data_list = []
    sources = []
    folder = _settings_folder(_OBSIDIAN_CLIPPER, 'Obsidian Web Clipper Local Extension Settings')
    for store in profile_folders(context, folder, label):
        versions = _json_versions(store, 'history', label)
        if versions is None:
            continue
        sources.append(store.path)
        status, newest = _newest(versions, list)
        newest_entries = {_same(e) for e in newest} if status == 'live' else set()
        seen = set()
        for seq, live, value in versions:
            if not live:
                continue
            if not isinstance(value, list):
                logfunc(f'{label}: {store.relative}: history seq {seq} is not a list')
                continue
            for entry in value:
                if not isinstance(entry, dict) or _same(entry) in seen:
                    continue
                seen.add(_same(entry))
                stored_time = entry.get('datetime', '')
                time = _iso_time(stored_time)
                if stored_time and time == '':
                    logfunc(f'{label}: {store.relative}: history seq {seq} datetime {stored_time!r} does not parse')
                in_newest = _membership(_same(entry) in newest_entries, status)
                data_list.append((time, _cell(entry.get('action')), _cell(entry.get('title')), _cell(entry.get('url')),
                                  _cell(entry.get('vault')), _cell(entry.get('path')), in_newest, seq) + row_tail(store))
    data_headers = (('Time', 'datetime'), 'Action (as stored)', 'Title', 'URL', 'Vault', 'Path', 'In Newest Value',
                    ('First Seen Sequence', 'number'), 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


_HIGHLIGHT_TIME = re.compile(r'([0-9]{13})(?:_tx_[0-9]+)?')


@artifact_processor
def chromiumObsidianClipperHighlights(context):
    label = 'Obsidian Web Clipper Highlights'
    data_list = []
    sources = []
    folder = _settings_folder(_OBSIDIAN_CLIPPER, 'Obsidian Web Clipper Local Extension Settings')
    for store in profile_folders(context, folder, label):
        versions = _json_versions(store, 'highlights', label)
        if versions is None:
            continue
        sources.append(store.path)
        status, newest = _newest(versions, dict)
        newest_ids = set()
        if status == 'live':
            for page_url, page in newest.items():
                page_items = page.get('highlights') if isinstance(page, dict) else None
                if not isinstance(page_items, list):
                    # The newest value cannot say which highlights it holds.
                    status = 'unknown'
                    break
                for item in page_items:
                    if isinstance(item, dict):
                        newest_ids.add((page_url, _same(page.get('url')), _same(page.get('title')),
                                        _same(item.get('id')), _same(item.get('content')), _same(item.get('notes'))))
        seen = set()
        for seq, live, value in versions:
            if not live:
                continue
            if not isinstance(value, dict):
                logfunc(f'{label}: {store.relative}: highlights seq {seq} is not an object')
                continue
            for page_url, page in value.items():
                page_items = page.get('highlights') if isinstance(page, dict) else None
                if not isinstance(page_items, list):
                    logfunc(f'{label}: {store.relative}: highlights seq {seq} page {page_url!r} has no list of highlights')
                    continue
                for item in page_items:
                    if not isinstance(item, dict):
                        continue
                    ident = (page_url, _same(page.get('url')), _same(page.get('title')), _same(item.get('id')),
                             _same(item.get('content')), _same(item.get('notes')))
                    if ident in seen:
                        continue
                    seen.add(ident)
                    match = _HIGHLIGHT_TIME.fullmatch(str(item.get('id', '')))
                    created = _ms_time(int(match.group(1))) if match else ''
                    notes = item.get('notes')
                    notes = ' | '.join(str(n) for n in notes) if isinstance(notes, list) else str(notes or '')
                    in_newest = _membership(ident in newest_ids, status)
                    data_list.append((created, _cell(page.get('url', page_url)), _cell(page.get('title')),
                                      _cell(item.get('content')), _cell(notes), in_newest, _cell(item.get('id')), seq)
                                     + row_tail(store))
    data_headers = (('Created', 'datetime'), 'Page URL', 'Page Title', 'Highlighted Content (HTML as stored)',
                    'Notes', 'In Newest Value', 'Highlight ID', ('First Seen Sequence', 'number'), 'Browser',
                    'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def chromiumClipboardHistoryEntries(context):
    label = 'Clipboard History Manager Entries'
    data_list = []
    sources = []
    folder = _settings_folder(_CLIPBOARD_HISTORY, 'Clipboard History Manager Local Extension Settings')
    for store in profile_folders(context, folder, label):
        versions = _json_versions(store, 'entryIdSetentries', label, double_encoded=True)
        if versions is None:
            continue
        sources.append(store.path)
        status, newest = _newest(versions, list)
        newest_entries = {_same(e) for e in newest} if status == 'live' else set()
        seen = set()
        for seq, live, value in versions:
            if not live:
                continue
            if not isinstance(value, list):
                logfunc(f'{label}: {store.relative}: entryIdSetentries seq {seq} is not a list')
                continue
            for entry in value:
                if not isinstance(entry, dict) or _same(entry) in seen:
                    continue
                seen.add(_same(entry))
                in_newest = _membership(_same(entry) in newest_entries, status)
                data_list.append((_ms_time(entry.get('copiedAt')), _ms_time(entry.get('createdAt')),
                                  _cell(entry.get('content')), in_newest, _cell(entry.get('id')), seq) + row_tail(store))
    data_headers = (('Copied At', 'datetime'), ('Created At', 'datetime'), 'Content', 'In Newest Value',
                    ('Entry ID', 'hash'), ('First Seen Sequence', 'number'), 'Browser', 'Profile', 'User',
                    'Source File')
    return data_headers, data_list, '\n'.join(sources)


_PASTE_ITEM = re.compile(r'paste/(all|favorites|cloud)/([^/]+)')


@artifact_processor
def chromiumClipboardHistoryPasteMenu(context):
    label = 'Clipboard History Manager Paste Menu Texts'
    data_list = []
    sources = []
    for store in profile_folders(context, _state_folder, label):
        records = _read(store, label)
        if records is None:
            continue
        versions = _by_key(records).get(f'{_CLIPBOARD_HISTORY}.context_menus'.encode())
        if not versions:
            continue
        sources.append(store.path)
        newest_seq, newest_deleted, _value = versions[-1]
        newest_read = newest_deleted
        texts = {}
        newest_items = set()
        for seq, deleted, value in versions:
            if deleted:
                continue
            try:
                items = json.loads(value)
            except ValueError as ex:
                logfunc(f'{label}: {store.relative}: context_menus seq {seq} is not JSON ({ex})')
                continue
            if not isinstance(items, list):
                logfunc(f'{label}: {store.relative}: context_menus seq {seq} is not a list')
                continue
            if seq == newest_seq:
                newest_read = True
            counted = set()
            for item in items:
                if not isinstance(item, dict):
                    continue
                match = _PASTE_ITEM.fullmatch(str(item.get('string_uid', '')))
                if not match or not isinstance(item.get('title'), str):
                    continue
                ident = (match.group(2), item['title'], match.group(1))
                if ident in counted:
                    continue
                counted.add(ident)
                group = texts.setdefault(ident, [0, seq, seq])
                group[0] += 1
                group[2] = seq
                if seq == newest_seq:
                    newest_items.add(ident)
        for (entry_id, text, menu), (count, first, last) in sorted(texts.items(), key=lambda item: item[1][1]):
            try:
                matches = 'Yes' if hashlib.sha256(text.encode('utf-8')).hexdigest() == entry_id else 'No'
            except UnicodeEncodeError:
                # A lone surrogate from an escaped JSON title cannot be hashed as the extension did.
                logfunc(f'{label}: {store.relative}: a menu title does not encode as UTF-8; shown escaped')
                matches = 'Unknown (the title does not encode as UTF-8)'
                shown = text.encode('utf-8', 'backslashreplace').decode('utf-8')
            else:
                shown = text
            if newest_deleted:
                in_newest = _KEY_DELETED
            elif not newest_read:
                in_newest = _UNKNOWN
            else:
                in_newest = 'Yes' if (entry_id, text, menu) in newest_items else 'No'
            data_list.append((shown, menu, _cell(entry_id), matches, count, first, last, in_newest) + row_tail(store))
    data_headers = ('Copied Text', 'Menu (as stored)', ('Entry ID', 'hash'), 'Text Matches Entry ID',
                    ('Records', 'number'), ('First Sequence', 'number'), ('Last Sequence', 'number'),
                    'In Newest Menu', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)
