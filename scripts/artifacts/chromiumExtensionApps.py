__artifacts_v2__ = {
    "chromiumOneTabSavedTabs": {
        "name": "OneTab Saved Tabs",
        "description": "Tabs the OneTab extension saved in Chromium-based browser profiles, read from its IndexedDB item store: each tab's title and URL with its created and modified times and the group it was saved in.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-01",
        "last_update_date": "2026-12-10",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the IndexedDB database onetab, object store item, of the OneTab extension (id chphlpgkkbolifaimnlloiipkdnihall on the Chrome Web Store and hoimpamkkoehapgenciaoajfkfkpgfop on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders) from the profile's IndexedDB/chrome-extension_<id>_0.indexeddb.leveldb folder, with the vendored ccl_chromium_indexeddb reader. OneTab publishes no source, so the field meanings are from the known data windows11_arm_chrome_ext_batch1_k1, k2 and k3_known_20261201 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Clear browsing data, run with the dialog's default time range and boxes, not All time, k3 is k2 after the extension was removed): with four fictional test pages open, OneTab's toolbar button was clicked; OneTab closed the four tabs, and the store then held one item per tab (type tab, with title, url, createDate, modifyDate and parentIds) and one group item of groupType window, with its createDate, that the tabs' parentIds named; three other group items (root, quickList and trash) were already there from install. One row per stored version of each tab item; within one Source File items are in the order they were first written, and each item's versions follow it in write order (each IndexedDB folder, such as the Chrome Web Store and the Edge Add-ons install in one profile, has its own write order, and one folder's rows are listed after the other's, so row order is not compared across Source Files); a version identical to the one before it is shown once. Created, Modified and Group Created are createDate, modifyDate and the group's createDate read as milliseconds since 1970 UTC. The four tabs were saved together, so on k1 Created and Modified held one value on all 4 rows (13:30:34.832 UTC), Group Created held one value (13:30:34.834 UTC), Group ID held one value and Group Type (as stored) held window. Group ID is the first id in the tab's parentIds; Group Created and Group Type (as stored) come from the group's version at or before the tab's write, and are blank when the reader could not decode a version of that group. Only the onetab database's item store is read. Record is Current value for an item's newest record, Earlier value for older versions still in the LevelDB files, Unknown (a version of this key did not decode) on the newest decoded version when the reader could not decode another version of that item, and Deletion for a deletion record of an item that held a tab (no title or URL is shown for it); Record held Current value on all 4 rows. Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Clear browsing data left the 4 rows (k2); removal deleted the folder (k3, no row). Not read: the other object stores of the database (attr held install times and the version on the known data) and the localBackup values in OneTab's Local Extension Settings (a gzip of the items; on k1 the last one was written before the tabs were saved). Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Each Source File is read on its own: when one profile holds both the Chrome Web Store and the Edge Add-ons install, newest-value status and the row rules above apply within each Source File, so an item held by both installs is listed under each Source File, with that Source File's status. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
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
            '*/AppData/Local/Microsoft/Edge/User Data/*/IndexedDB/chrome-extension_hoimpamkkoehapgenciaoajfkfkpgfop_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Microsoft Edge/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Microsoft Edge/*/IndexedDB/chrome-extension_hoimpamkkoehapgenciaoajfkfkpgfop_0.indexeddb.leveldb/*',
            '*/.config/microsoft-edge/*/IndexedDB/chrome-extension_chphlpgkkbolifaimnlloiipkdnihall_0.indexeddb.leveldb/*',
            '*/.config/microsoft-edge/*/IndexedDB/chrome-extension_hoimpamkkoehapgenciaoajfkfkpgfop_0.indexeddb.leveldb/*',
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
            "windows11_arm_edge_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, OneTab 2.24 from the Edge Add-ons store | 9 rows",
            "windows11_arm_edge_ext_k2_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, OneTab 2.24 from the Edge Add-ons store | 9 rows",
            "windows11_arm_edge_ext_k3_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, OneTab 2.24 from the Edge Add-ons store removed | 0 rows (the extension was removed and its folder is gone)",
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
        "last_update_date": "2026-12-10",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the IndexedDB database sessions, object store sessions, of the Tab Session Manager extension (id iaiomicjabeggjcfkbimgmglanimpnae on the Chrome Web Store and jkjjclfiflhpjangefhgfjhgfbhajadk on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store; src/background/sessions.js lines 12-16 at https://github.com/sienori/Tab-Session-Manager/blob/113b272d6b5a2159f50181d1771163c20381ad6c/src/background/sessions.js#L12-L16) from the profile's IndexedDB/chrome-extension_<id>_0.indexeddb.leveldb folder, with the vendored ccl_chromium_indexeddb reader. A session holds the name, tag, date and sessionStartTime the extension sets and the tab objects the browser's tabs.query returned, keyed by window id and tab id (https://github.com/sienori/Tab-Session-Manager/blob/113b272d6b5a2159f50181d1771163c20381ad6c/src/background/save.js#L24-L70); tabs of private windows are skipped unless the extension's setting saves them (same file lines 50-54). One row per tab of each stored version of each session; sessions are in the order they were first written, and each session's versions follow it in write order, so Sequence (not the row order) gives the order of writes across sessions within one Source File (each IndexedDB folder, such as the Chrome Web Store and the Edge Add-ons install in one profile, has its own sequence counter, so Sequence is not compared across Source Files); a version identical to the one before it is shown once, and a session with no tab is one row. Session Saved is date, milliseconds since 1970 UTC: Date.now() when the session was built (save.js line 32), reset when a window-close session is saved (autoSave.js line 138); a browserExit session is a copy of the temp session and keeps its date. Browser Session Start is sessionStartTime (save.js line 35), which the extension sets when the browser starts and when the extension is installed or updated (background.js line 61, onInstalledListener.js line 22); on k1 it is the install time, not Chrome's start. Tab Last Accessed is the tab's lastAccessed, which Chromium defines as the last time the tab became active in its window in milliseconds since 1970 (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/chrome/common/extensions/api/tabs.json#L64). Tags is the session's tag list as stored: the extension tags its running autosave temp, the save made when a window closes winClose and the save made at browser exit browserExit (https://github.com/sienori/Tab-Session-Manager/blob/113b272d6b5a2159f50181d1771163c20381ad6c/src/background/autoSave.js#L62, same file lines 139 and 158). Only the sessions database's sessions store is read. Record is Current value for a session's newest record, Earlier value for older versions still in the LevelDB files, Unknown (a version of this key did not decode) on the newest decoded version when the reader could not decode another version of that session, and Deletion for a deletion record (Session ID is kept on it). On the known data windows11_arm_chrome_ext_batch1_k1, k2 and k3_known_20261201 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Clear browsing data, run with the dialog's default time range and boxes, not All time, k3 is k2 after the extension was removed), the temp session was saved again about 1.5 s after tab changes (autoSave.js line 91), and its 13 stored versions on k1 (12 earlier, 1 current) list the tabs open at each save, so the rows read as a timeline of open tabs: k1 gave 26 rows from 14 stored versions (13 of the temp session and one winClose session from a closed second window); Browser Session Start held one value on all 26 k1 rows. k2 gave 35 rows: the browserExit session (written when Chrome next started, with Session Saved equal to the last temp save) and 3 more temp versions. Clear browsing data did not remove the sessions; removal deleted the folder (k3, no row). Session Name is the name as stored; on the known data it was the active tab's title. Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Not read: the extension's settings in its Local Extension Settings. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Each Source File is read on its own: when one profile holds both the Chrome Web Store and the Edge Add-ons install, newest-value status and the row rules above apply within each Source File, so an item held by both installs is listed under each Source File, with that Source File's status. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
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
            '*/AppData/Local/Microsoft/Edge/User Data/*/IndexedDB/chrome-extension_jkjjclfiflhpjangefhgfjhgfbhajadk_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Microsoft Edge/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/Library/Application Support/Microsoft Edge/*/IndexedDB/chrome-extension_jkjjclfiflhpjangefhgfjhgfbhajadk_0.indexeddb.leveldb/*',
            '*/.config/microsoft-edge/*/IndexedDB/chrome-extension_iaiomicjabeggjcfkbimgmglanimpnae_0.indexeddb.leveldb/*',
            '*/.config/microsoft-edge/*/IndexedDB/chrome-extension_jkjjclfiflhpjangefhgfjhgfbhajadk_0.indexeddb.leveldb/*',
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
            "windows11_arm_edge_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Tab Session Manager 7.4.0 from the Edge Add-ons store | 102 rows",
            "windows11_arm_edge_ext_k2_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Tab Session Manager 7.4.0 from the Edge Add-ons store | 111 rows",
            "windows11_arm_edge_ext_k3_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Tab Session Manager 7.4.0 from the Edge Add-ons store removed | 0 rows (the extension was removed and its folder is gone)",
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
        "last_update_date": "2026-12-10",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the history key of the Obsidian Web Clipper extension (id cnjifjpddelmedmihgijeibhnjfabmlf on the Chrome Web Store and eigdjhmgnaaeaonimdklocfekkaanfme on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders) in its Local Extension Settings folder, with the LevelDB reader in scripts/vendor/ccl. The extension adds an entry with datetime (new Date().toISOString()), url, action, title, vault and path, newest first, and keeps the newest 1,000 (https://github.com/obsidianmd/obsidian-clipper/blob/048e5ba7d392b580818da71da97f0eb82d1e9207/src/utils/storage-utils.ts#L301-L328). Its code records the actions addToObsidian, saveFile, copyToClipboard, share and readerMode. Every entry found in any stored version of the key is one row, each entry once per Source File. Time is datetime read as UTC. Action (as stored) is the action name, such as copyToClipboard, saveFile or addToObsidian. In Newest Value is Yes when the entry is in the key's newest value, No when it is only in an earlier value still in the LevelDB files, says so when the key's newest record is a deletion, and is Unknown when the newest value does not decode or is not of the expected shape, so an older value is never shown as current. First Seen Sequence is the LevelDB sequence number of the first value holding the entry. On the known data windows11_arm_chrome_ext_batch1_k1, k2 and k3_known_20261201 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Clear browsing data, run with the dialog's default time range and boxes, not All time, k3 is k2 after the extension was removed), the clipper's Copy to clipboard was used once on a fictional page: 1 row on k1 and k2, with Time 13:29:50.476 UTC, 0.4 s before the copied text's time in Clipboard History Manager; Vault held no value on the 1 row (no Obsidian vault was set up) and Path held Clippings. Opening the clipper's reading view with its keyboard shortcut left no history entry; the source has a readerMode action (https://github.com/obsidianmd/obsidian-clipper/blob/048e5ba7d392b580818da71da97f0eb82d1e9207/src/background.ts#L528), and why none was recorded here is not established. Removal deleted the folder (k3, no row). Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Not read: the clipper's settings and templates in Sync Extension Settings and its domains key. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Each Source File is read on its own: when one profile holds both the Chrome Web Store and the Edge Add-ons install, newest-value status and the row rules above apply within each Source File, so an item held by both installs is listed under each Source File, with that Source File's status. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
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
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/eigdjhmgnaaeaonimdklocfekkaanfme/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/eigdjhmgnaaeaonimdklocfekkaanfme/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/eigdjhmgnaaeaonimdklocfekkaanfme/*',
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
            "windows11_arm_edge_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Obsidian Web Clipper 1.8.5 from the Edge Add-ons store | 1 row",
            "windows11_arm_edge_ext_k2_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Obsidian Web Clipper 1.8.5 from the Edge Add-ons store | 1 row",
            "windows11_arm_edge_ext_k3_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Obsidian Web Clipper 1.8.5 from the Edge Add-ons store removed | 0 rows (the extension was removed and its folder is gone)",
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
        "last_update_date": "2026-12-10",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the highlights key of the Obsidian Web Clipper extension (id cnjifjpddelmedmihgijeibhnjfabmlf on the Chrome Web Store and eigdjhmgnaaeaonimdklocfekkaanfme on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders) in its Local Extension Settings folder, with the LevelDB reader in scripts/vendor/ccl: an object keyed by page URL, each holding the page url, title and a list of highlights with id, content, notes and position fields. Every highlight found in any stored version of the key is one row, each once per Source File; when its content, notes or its page's stored URL or title changed between versions, each form is its own row. Highlighted Content (HTML as stored) is the content field: for a text highlight the selected fragment wrapped in a copy of its block element, for an element highlight the element's HTML, and for a merged highlight plain text (https://github.com/obsidianmd/obsidian-clipper/blob/048e5ba7d392b580818da71da97f0eb82d1e9207/src/utils/highlighter.ts#L556, same file lines 715-725 and 994). Notes lists the highlight's notes. Created is read from the highlight id when it is 13 digits, alone or followed by _tx_<n> or _el_<n>: the clipper builds a text highlight's id from Date.now() as <milliseconds>_tx_<n> (same file lines 648 and 733), a block element the selection fully contains as <milliseconds>_el_<n> (same file lines 648 and 655), and a bare 13-digit id is the time an element was highlighted or two highlights were merged, or an imported entry's time plus its position (same file lines 558, 996 and 1165). Other ids leave Created blank. In Newest Value is Yes when the highlight is in the key's newest value and No when it is only in an earlier value still in the LevelDB files, says so when the key's newest record is a deletion, and is Unknown when the newest value does not decode or is not of the expected shape, so an older value is never shown as current. On the known data windows11_arm_chrome_ext_batch1_k1, k2 and k3_known_20261201 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Clear browsing data, run with the dialog's default time range and boxes, not All time, k3 is k2 after the extension was removed), two highlights were made on one fictional page, the logged sentence and a word an earlier double-click had selected: 2 rows on k1 and k2, Created 13:29:21.711 and 13:29:28.078 UTC; Notes held no value on the 2 rows (no note was written). Removal deleted the folder (k3, no row). Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Each Source File is read on its own: when one profile holds both the Chrome Web Store and the Edge Add-ons install, newest-value status and the row rules above apply within each Source File, so an item held by both installs is listed under each Source File, with that Source File's status. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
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
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/eigdjhmgnaaeaonimdklocfekkaanfme/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/eigdjhmgnaaeaonimdklocfekkaanfme/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/cnjifjpddelmedmihgijeibhnjfabmlf/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/eigdjhmgnaaeaonimdklocfekkaanfme/*',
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
            "windows11_arm_edge_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Obsidian Web Clipper 1.8.5 from the Edge Add-ons store | 1 row",
            "windows11_arm_edge_ext_k2_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Obsidian Web Clipper 1.8.5 from the Edge Add-ons store | 1 row",
            "windows11_arm_edge_ext_k3_known_20261210": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Obsidian Web Clipper 1.8.5 from the Edge Add-ons store removed | 0 rows (the extension was removed and its folder is gone)",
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
    "chromiumDarkReaderSiteLists": {
        "name": "Dark Reader Site Lists",
        "description": "Sites in the Dark Reader extension's disabledFor and enabledFor lists (sites it is set off or on for) in Chromium-based browser profiles.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-08",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the disabledFor and enabledFor keys of the Dark Reader extension (id eimadpbcbfnmbkopoojfekhnkhdbieeh on the Chrome Web Store and ifoakfbpdcdoeenechcleahebpibofpc on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders) in its Local and Sync Extension Settings folders, with the LevelDB reader in scripts/vendor/ccl; both are lists of sites (https://github.com/darkreader/darkreader/blob/dbf2a1029131280d9dab21ed29f1dfdeb51a6cc7/src/definitions.d.ts#L104-L106). When the user toggles the current site in the popup or with the toggle command, Dark Reader adds the page's host, with its port when the URL has one (for a file: URL, the file's path; src/utils/url.ts lines 73-81), to disabledFor, or to enabledFor when it is off by default, the site is on its built-in dark list or the page was detected as already dark, and removes the host when the site is toggled back (src/background/extension.ts lines 592-633). The lists can also be edited in the extension's settings (src/ui/options/site-list/site-list-tab.tsx lines 14-25), so an entry is shown as stored. Settings are written to sync storage while the syncSettings setting is on, its default, and to local storage when it is off or a sync write fails (src/background/user-storage.ts lines 186-196, src/defaults.ts line 89). A first-start migration also writes both lists to local storage (user-storage.ts lines 101-116). One row per site found in any stored version of a list, each once per list and folder. List (as stored) is the key name. Storage Area is Local or Sync, from the folder. In Newest Value is Yes when the entry is in the key's newest value, No when it is only in an earlier value still in the LevelDB files, says so when the key's newest record is a deletion, and is Unknown when the newest value does not decode or is not of the expected shape, so an older value is never shown as current. First Seen Sequence is the LevelDB sequence number of the first value holding the site. On the known data windows11_arm_chrome_ext_batch2_k1, k2 and k3_known_20261208 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Delete browsing data with the time range set to All time and the default boxes ticked, k3 is k2 after the extensions were removed), the site of one fictional test page was toggled off in the popup: 1 row on k1 and k2 (disabledFor, Sync, the host with its port); the Local copies of both lists were empty. Delete browsing data left the row (k2); removal deleted both folders (k3, no row). No account was signed in on the known data. With an account the Sync folder can also hold values synced from the user's other devices, which the known data did not test. Not read: the other settings in the two folders (theme, automation, installation time). Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/google-chrome/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/chromium/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/ifoakfbpdcdoeenechcleahebpibofpc/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/ifoakfbpdcdoeenechcleahebpibofpc/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/ifoakfbpdcdoeenechcleahebpibofpc/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/vivaldi/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/opera/*/Local Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Local/Google/Chrome/User Data/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/Google/Chrome/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/google-chrome/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Local/Chromium/User Data/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/Chromium/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/chromium/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/snap/chromium/common/chromium/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Sync Extension Settings/ifoakfbpdcdoeenechcleahebpibofpc/*',
            '*/Library/Application Support/Microsoft Edge/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/Microsoft Edge/*/Sync Extension Settings/ifoakfbpdcdoeenechcleahebpibofpc/*',
            '*/.config/microsoft-edge/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/microsoft-edge/*/Sync Extension Settings/ifoakfbpdcdoeenechcleahebpibofpc/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Local/Vivaldi/User Data/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/Vivaldi/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/vivaldi/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/AppData/Roaming/360se6/User Data/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
            '*/.config/opera/*/Sync Extension Settings/eimadpbcbfnmbkopoojfekhnkhdbieeh/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "moon",
        "sample_data": {
            "windows11_arm_edge_ext_batch2_k1_known_20261211": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Dark Reader 4.9.135 from the Edge Add-ons store | 1 row",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Dark Reader 4.9.135 | 1 row",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Dark Reader 4.9.135 | 1 row",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Dark Reader 4.9.135 removed | 0 rows (removed; its settings folders are gone)",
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
    "chromiumUBOLiteFilteringModes": {
        "name": "uBlock Origin Lite Filtering Modes",
        "description": "Sites given their own filtering mode in the uBlock Origin Lite extension in Chromium-based browser profiles, such as filtering turned off for a site, and the stored default mode.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-08",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the filteringModeDetails key of uBlock Origin Lite (id ddkjiahejlhfcafbddmgiahcphecmpfh on the Chrome Web Store and cimighlppcgcoapaliogpjjdehbnofhn on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders) in its Local Extension Settings folder, with the LevelDB reader in scripts/vendor/ccl: an object with the lists none, basic, optimal and complete, each holding hostnames, where all-urls stands for every site and its list is the default mode (https://github.com/uBlockOrigin/uBOL-home/blob/6f9cfb93d0d1253846d3e2a05aa1200b88448302/chromium/js/mode-manager.js#L58-L63, at the 2026.1204.2038 release, whose file is identical to the one the known data's installed build carries). A hostname is written to this key when the user sets a site's mode with the popup's slider (background.js lines 542-547 and 169-178), when the mode lists are edited in the dashboard or a backup is restored (background.js lines 570-571, mode-manager.js lines 337-341), and, while the extension lacks permission on all sites, at optimal when the user grants it a site (mode-manager.js lines 383-432). The noFiltering policy setting is applied to the extension's session copy only (mode-manager.js lines 241-299) and is not in this key. One row per hostname and mode found in any stored version, each once; the all-urls row gives the stored default mode. A defaultFiltering policy, like noFiltering, changes the session copy only (mode-manager.js lines 262-273). Filtering Mode (as stored) is the list name. In Newest Value is Yes when the entry is in the key's newest value, No when it is only in an earlier value still in the LevelDB files, says so when the key's newest record is a deletion, and is Unknown when the newest value does not decode or is not of the expected shape, so an older value is never shown as current. First Seen Sequence is the LevelDB sequence number of the first value holding the pair. On the known data windows11_arm_chrome_ext_batch2_k1, k2 and k3_known_20261208 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Delete browsing data with the time range set to All time and the default boxes ticked, k3 is k2 after the extensions were removed), one fictional test site's mode was set from optimal to no filtering in the popup, which was stored as none: 2 rows on k1 and k2, the site at none and all-urls at optimal. Delete browsing data left the rows (k2); removal deleted the folder (k3, no row). Not read: the other keys of the folder (rulesets, cached cosmetic filters, granted host permissions) and the DNR Extension Rules folder, which held the extension's declarativeNetRequest rules (rules.json, rules.fbs) on the known data. Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/.config/google-chrome/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/.config/chromium/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/cimighlppcgcoapaliogpjjdehbnofhn/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/cimighlppcgcoapaliogpjjdehbnofhn/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/cimighlppcgcoapaliogpjjdehbnofhn/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/.config/vivaldi/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
            '*/.config/opera/*/Local Extension Settings/ddkjiahejlhfcafbddmgiahcphecmpfh/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "shield",
        "sample_data": {
            "windows11_arm_edge_ext_batch2_k1_known_20261211": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, uBlock Origin Lite 2026.1210.1510 from the Edge Add-ons store | 2 rows",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, uBlock Origin Lite 2026.1204.2038 | 2 rows",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, uBlock Origin Lite 2026.1204.2038 | 2 rows",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, uBlock Origin Lite 2026.1204.2038 removed | 0 rows (removed; its settings folder is gone)",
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
    "chromiumLeechBlockBlockSets": {
        "name": "LeechBlock NG Block Sets",
        "description": "Block sets configured in the LeechBlock NG extension in Chromium-based browser profiles: the set's name, the sites it blocks, its time limit and the time spent on those sites.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-08",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the Local and Sync Extension Settings folders of LeechBlock NG (id blaaajhemilngeeffpbfkdjjoefldkok on the Chrome Web Store and hnncfhodpmpjchmmcnimoimkcojdmfhl on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders), with the LevelDB reader in scripts/vendor/ccl. Block set N keeps setNameN, sitesN, timesN, limitMinsN and limitPeriodN as text (https://github.com/proginosko/LeechBlockNG/blob/dc7727076e5f097dc01546eecbd425c8f68a78ce/common.js#L34-L39) and timedataN, a list whose slots LeechBlock documents (common.js lines 185-193). Line numbers are the repository's at that commit; the Chrome 1.8 build in the known data carries the same statements a few lines away. One row per set with a name or sites, per folder, from each key's newest value; earlier values are not shown. Sites (as stored) and Block Times (as stored) are in LeechBlock's own syntax. Statistics Start, Period Start, Lockdown End and Minimum Block End are timedata slots 0, 2, 4 and 8, seconds since 1970 UTC; LeechBlock takes them from the clock plus its clockOffset setting in minutes (background.js line 337), shown as Clock Offset Minutes (as stored), so a set offset shifts these times by that much. Total Seconds on Sites and Seconds in Period are slots 1 and 3, the seconds spent on the set's sites since Statistics Start and since Period Start. A time slot holding 0 is blank; a seconds slot holding 0 shows 0. LeechBlock keeps its settings in local storage unless its sync option is on (background.js lines 15 and 194-201), and while autoExportSync is on, its default, saving the options also copies them to sync storage (common.js line 135, options.js line 477). On the known data windows11_arm_chrome_ext_batch2_k1, k2 and k3_known_20261208 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Delete browsing data with the time range set to All time and the default boxes ticked, k3 is k2 after the extensions were removed), one block set was given a name, one fictional site and a limit of 1 minute per hour (the fields were filled with DevTools Input.insertText, a stand-in for typing), and a page of the site was then open for about 80 s until the countdown ended and opened once more, when it showed its blocked page: 2 rows on k1 and k2 (Local and Sync). On the Local row Total Seconds on Sites and Seconds in Period held about 85.6 (85.599 as stored); the Sync copy held no timedata key, so its time columns are blank. Total Seconds on Sites and Seconds in Period were identical on both rows, since all the time on the site fell in one limit period and the Sync row has neither. Lockdown End, Minimum Block End, Block Times (as stored) and Clock Offset Minutes (as stored) held no value on both rows (none was set). Delete browsing data left the rows (k2); removal deleted both folders (k3, no row); Extension State still held earlier values of the extension's context menu, which name the set, behind a deletion record, and they are not read. Not read: the set's other options (days, lockdown, password and the rest) and the rollover slots 5 to 7 of timedata. Only each key's newest value is shown. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/google-chrome/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/chromium/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/hnncfhodpmpjchmmcnimoimkcojdmfhl/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/hnncfhodpmpjchmmcnimoimkcojdmfhl/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/hnncfhodpmpjchmmcnimoimkcojdmfhl/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/vivaldi/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/opera/*/Local Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Local/Google/Chrome/User Data/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/Google/Chrome/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/google-chrome/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Local/Chromium/User Data/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/Chromium/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/chromium/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/snap/chromium/common/chromium/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Sync Extension Settings/hnncfhodpmpjchmmcnimoimkcojdmfhl/*',
            '*/Library/Application Support/Microsoft Edge/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/Microsoft Edge/*/Sync Extension Settings/hnncfhodpmpjchmmcnimoimkcojdmfhl/*',
            '*/.config/microsoft-edge/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/microsoft-edge/*/Sync Extension Settings/hnncfhodpmpjchmmcnimoimkcojdmfhl/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Local/Vivaldi/User Data/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/Vivaldi/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/vivaldi/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/AppData/Roaming/360se6/User Data/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
            '*/.config/opera/*/Sync Extension Settings/blaaajhemilngeeffpbfkdjjoefldkok/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "clock",
        "sample_data": {
            "windows11_arm_edge_ext_batch2_k1_known_20261211": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, LeechBlock NG 1.8 from the Edge Add-ons store | 2 rows",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, LeechBlock NG 1.8 | 2 rows",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, LeechBlock NG 1.8 | 2 rows",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, LeechBlock NG 1.8 removed | 0 rows (removed; its settings folders are gone)",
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
    "chromiumPrivacyBadgerLearnedSites": {
        "name": "Privacy Badger Learned Tracker Sites",
        "description": "Tracker domain and first-party site pairs in the Privacy Badger extension's tracker map in Chromium-based browser profiles that are not in the data the installed version ships with. Privacy Badger adds a pair when it sees the tracker on a site while local learning is on; imported data can add pairs too.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-08",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the snitch_map, action_map, settings_map and private_storage keys of Privacy Badger (id pkehgijcmpdhfbdbbnkijodmdjhbjlgp on the Chrome Web Store and mkejgcgkdlddbggjhhflekkondicpnop on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders) in its Local Extension Settings folder, with the LevelDB reader in scripts/vendor/ccl, and the data/seed.json file of the installed version, in the profile's Extensions/<id>/<version>_<n> folder of the same extension id. snitch_map maps a tracker's base domain to the base domains of the first-party sites it was seen tracking on (https://github.com/EFForg/privacybadger/blob/347c830772c69e6886ac1a406f50d46c4337a0fa/src/js/heuristicblocking.js#L228-L268). Line numbers are the repository's at that commit (release 2026.9.15); the Chrome 2026.9.15.2 build in the known data carries the same logic at other lines of background.js, storage.js and constants.js. It starts as the seed data in data/seed.json (constants.js line 33, background.js lines 296-317 and 328-390), and the extension adds to it only while local learning is on, which is off by default (background.js lines 840 and 1093-1098); while learning is off, an update clears the map and loads the new version's seed (background.js line 371). A row is a tracker and site pair found in any stored version of snitch_map that is not in the snitch_map of the seed.json of the version named by badgerVersion in private_storage, shown as Seed Version Compared. A row does not by itself show a visit on this device: data imported from another Privacy Badger is merged into the same map (storage.js lines 290-316), and when the extension was updated while learning was on, pairs that were in an older version's seed but not in the installed one's also appear. No row is produced for a settings folder when private_storage holds no badgerVersion, or when the seed.json of that version under the same extension id is missing, unreadable or holds no snitch_map object; the log says which. Tracker Action (as stored) and User Action (as stored) are heuristicAction and userAction of the tracker domain in the newest action_map; Privacy Badger blocks or cookie-blocks a tracker once it has been seen on as many sites as its blockThreshold (heuristicblocking.js lines 266-269). Local Learning (newest) is learnLocally in the newest settings_map. In Newest Value is Yes when the entry is in the key's newest value, No when it is only in an earlier value still in the LevelDB files, says so when the key's newest record is a deletion, and is Unknown when the newest value does not decode or is not of the expected shape, so an older value is never shown as current. First Seen Sequence is the LevelDB sequence number of the first stored version holding the pair. The map holds no time. On the known data windows11_arm_chrome_ext_batch2_k1, k2 and k3_known_20261208 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Delete browsing data with the time range set to All time and the default boxes ticked, k3 is k2 after the extensions were removed), learning was turned on in the options and a fictional page loading a fictional tracker was opened on three fictional sites: 3 rows on k1 and k2, the tracker on each site, with First Seen Sequence in the order of the visits, Tracker Action block and Local Learning true; User Action (as stored) held an empty string on the 3 rows (no slider was moved). Tracker Domain, In Newest Value, Tracker Action (as stored), Local Learning (newest) and Seed Version Compared held one value on all 3 rows (one tracker, one profile). Delete browsing data left the rows (k2); removal deleted the folder (k3, no row). Not read: tracking_map, fp_scripts, cookieblock_list and dnt_hashes, and the DNR Extension Rules folder. Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/.config/google-chrome/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/.config/chromium/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/mkejgcgkdlddbggjhhflekkondicpnop/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/mkejgcgkdlddbggjhhflekkondicpnop/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/mkejgcgkdlddbggjhhflekkondicpnop/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/.config/vivaldi/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/.config/opera/*/Local Extension Settings/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*',
            '*/AppData/Local/Google/Chrome/User Data/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/Library/Application Support/Google/Chrome/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/.config/google-chrome/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/AppData/Local/Chromium/User Data/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/Library/Application Support/Chromium/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/.config/chromium/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/snap/chromium/common/chromium/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Extensions/mkejgcgkdlddbggjhhflekkondicpnop/*/data/seed.json',
            '*/Library/Application Support/Microsoft Edge/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/Library/Application Support/Microsoft Edge/*/Extensions/mkejgcgkdlddbggjhhflekkondicpnop/*/data/seed.json',
            '*/.config/microsoft-edge/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/.config/microsoft-edge/*/Extensions/mkejgcgkdlddbggjhhflekkondicpnop/*/data/seed.json',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/.config/BraveSoftware/Brave-Browser/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/AppData/Local/Vivaldi/User Data/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/Library/Application Support/Vivaldi/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/.config/vivaldi/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/AppData/Roaming/360se6/User Data/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/Library/Application Support/com.operasoftware.Opera/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
            '*/.config/opera/*/Extensions/pkehgijcmpdhfbdbbnkijodmdjhbjlgp/*/data/seed.json',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "eye",
        "sample_data": {
            "windows11_arm_edge_ext_batch2_k1_known_20261211": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Privacy Badger 2026.9.15 from the Edge Add-ons store | 3 rows",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Privacy Badger 2026.9.15.2 | 3 rows",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Privacy Badger 2026.9.15.2 | 3 rows",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Privacy Badger 2026.9.15.2 removed | 0 rows (removed; its settings folder is gone)",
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
    "chromiumUserscripts": {
        "name": "Userscripts",
        "description": "Userscripts stored by the Violentmonkey and Tampermonkey extensions in Chromium-based browser profiles: each script's name, version, the URL it was installed from, its match patterns, its modified time and, for Violentmonkey, when it was last injected into a page.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-08",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the Local Extension Settings folders of Violentmonkey (id jinjaccalgkegednnccohejagnlnfdag on the Chrome Web Store and eeagobfjdenkkddmbclomhiblgggliao on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders) and Tampermonkey (id dhdgffkkebhmkfjojejmpbldmpobfkfo on the Chrome Web Store and iikmkjmpaadaobahmlepeloendndfphd on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders), with the LevelDB reader in scripts/vendor/ccl. Violentmonkey keeps each script under scr:<id> (https://github.com/violentmonkey/violentmonkey/blob/f3f4e7f50e92f84e83076046171e042ecce6c4ff/src/background/utils/storage.js#L90): meta holds the name, namespace, version and match and include patterns from the script's header, custom.lastInstallURL is the URL it was installed from, props.lastModified is set each time the script is saved and props.lastUpdated when an install or update changed its code and asked for the date to be bumped (background/utils/db.js lines 675, 709 and 715). Enabled (as stored) is config.enabled, 1 or 0. Removed (as stored) is config.removed, 1 for a script marked removed (MarkRemoved); it stays stored and can be restored until Violentmonkey deletes it, a week after its lastModified unless the deletion is forced, and removal also sets lastModified (db.js lines 87-95 and 579-585). Last Injected is the newest value of mod:<id>, Date.now() each time Violentmonkey injected the script into a page (background/utils/script.js lines 231-240); the Violentmonkey Script Injection Times artifact lists every stored value. Tampermonkey publishes no source, so its fields are from the known data: each script was under !extdb.@meta#<uuid>, wrapped as an object with origin and value, and value held name, namespace, version, fileURL (on the known data, the URL the script was installed from), lastModified (milliseconds since 1970), enabled (true on the known data), matches and includes. Tampermonkey rows leave Last Updated, Last Injected and Removed (as stored) blank. Match Patterns lists the match and then the include patterns, one per line. Each row is the script key's last value that decodes to an object (for Tampermonkey, one wrapping a value object); Record is Current value when that is the key's newest record and says so when the newest record is a deletion, does not decode or is not of that shape. A script with no such value gives no row, and the log names its key. Sequence is the LevelDB sequence number of the value shown. On the known data windows11_arm_chrome_ext_batch2_k1, k2 and k3_known_20261208 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Delete browsing data with the time range set to All time and the default boxes ticked, k3 is k2 after the extensions were removed), the same fictional script, matching the three fictional test sites, was installed in each manager from a test page and then ran on visits to those sites: 2 rows on k1 and k2, one per manager. Last Updated equalled Last Modified on the Violentmonkey row (no update after install). Last Injected fell at the last test page load before Chrome closed on k1 and at the index load on restart on k2, within 5 s of the run record's approximate times. Delete browsing data left the rows (k2); removal deleted both folders (k3, no row). Not read: the script code (code:<id> and !extdb.@source#<uuid>), Tampermonkey's @re# and @uid# keys (the same patterns and the name), and the managers' settings. Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/google-chrome/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/eeagobfjdenkkddmbclomhiblgggliao/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/eeagobfjdenkkddmbclomhiblgggliao/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/eeagobfjdenkkddmbclomhiblgggliao/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/vivaldi/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/opera/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/google-chrome/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/chromium/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/iikmkjmpaadaobahmlepeloendndfphd/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/iikmkjmpaadaobahmlepeloendndfphd/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/iikmkjmpaadaobahmlepeloendndfphd/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/vivaldi/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/opera/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "code",
        "sample_data": {
            "windows11_arm_edge_ext_batch2_k1_known_20261211": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Violentmonkey 2.50.0 and Tampermonkey 5.5.1 from the Edge Add-ons store | 2 rows",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Violentmonkey 2.50.0 and Tampermonkey 5.5.1 | 2 rows",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Violentmonkey 2.50.0 and Tampermonkey 5.5.1 | 2 rows",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Violentmonkey 2.50.0 and Tampermonkey 5.5.1 removed | 0 rows (both extensions removed; their folders are gone)",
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
    "chromiumUserscriptStoredValues": {
        "name": "Userscript Stored Values",
        "description": "Values that userscripts saved in the Violentmonkey and Tampermonkey extensions in Chromium-based browser profiles, each stored value once, with the ts of the Tampermonkey record that first held it.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-08",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the Local Extension Settings folders of Violentmonkey (id jinjaccalgkegednnccohejagnlnfdag on the Chrome Web Store and eeagobfjdenkkddmbclomhiblgggliao on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders) and Tampermonkey (id dhdgffkkebhmkfjojejmpbldmpobfkfo on the Chrome Web Store and iikmkjmpaadaobahmlepeloendndfphd on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders), with the LevelDB reader in scripts/vendor/ccl. Violentmonkey keeps a script's values under val:<id> (https://github.com/violentmonkey/violentmonkey/blob/f3f4e7f50e92f84e83076046171e042ecce6c4ff/src/background/utils/storage.js#L92), an object of value names to values, each value written as text prefixed s for text, n for a number, b for true or false and o for JSON (common/util.js lines 286-299); Value (as stored) keeps the prefix. Tampermonkey publishes no source; on the known data it kept a script's values under !extdb.@st#<uuid>, wrapped as an object with origin and value, whose value held data (the value names and values, in the same prefixed form) and ts, milliseconds since 1970. Stored Time (ts) is the ts of the first stored version holding the value; on windows11_arm_chrome_ext_batch2_k1_known_20261208 each ts was within 0.1 s after Violentmonkey's injection time for the same page load, and on k2 of that set the restart load's ts was 1.3 s after it; on windows11_arm_edge_ext_batch2_k1_known_20261211 the eight gaps were between 0.01 and 0.14 s. A value that returns after changing is not listed again. Violentmonkey stores no time with values, so its rows leave Stored Time (ts) blank. One row per script, value name and value found in any stored version, each once. In Newest Value is Yes when the entry is in the key's newest value, No when it is only in an earlier value still in the LevelDB files, says so when the key's newest record is a deletion, and is Unknown when the newest value does not decode or is not of the expected shape, so an older value is never shown as current. First Seen Sequence is the LevelDB sequence number of the first value holding it. Script Name is the name in the script's last stored record, as in the Userscripts artifact, so it can differ from the name the script had when an earlier row was written. What a value means depends on the script that saved it. On the known data windows11_arm_chrome_ext_batch2_k1, k2 and k3_known_20261208 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Delete browsing data with the time range set to All time and the default boxes ticked, k3 is k2 after the extensions were removed), the fictional script counted the visits to each test site and kept the last page path: k1 gave 13 rows per manager (26) and k2, after one more page load on restart, 14 per manager (28). Script Name held one value on all rows, since both managers ran the same script. Delete browsing data left the rows (k2); removal deleted both folders (k3, no row). Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/google-chrome/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/eeagobfjdenkkddmbclomhiblgggliao/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/eeagobfjdenkkddmbclomhiblgggliao/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/eeagobfjdenkkddmbclomhiblgggliao/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/vivaldi/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/opera/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/google-chrome/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/chromium/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/iikmkjmpaadaobahmlepeloendndfphd/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/iikmkjmpaadaobahmlepeloendndfphd/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/iikmkjmpaadaobahmlepeloendndfphd/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/vivaldi/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
            '*/.config/opera/*/Local Extension Settings/dhdgffkkebhmkfjojejmpbldmpobfkfo/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "database",
        "sample_data": {
            "windows11_arm_edge_ext_batch2_k1_known_20261211": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Violentmonkey 2.50.0 and Tampermonkey 5.5.1 from the Edge Add-ons store | 25 rows",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Violentmonkey 2.50.0 and Tampermonkey 5.5.1 | 26 rows",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Violentmonkey 2.50.0 and Tampermonkey 5.5.1 | 28 rows",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Violentmonkey 2.50.0 and Tampermonkey 5.5.1 removed | 0 rows (both extensions removed; their folders are gone)",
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
    "chromiumViolentmonkeyScriptInjections": {
        "name": "Violentmonkey Script Injection Times",
        "description": "Times the Violentmonkey extension injected a userscript into a page or frame in Chromium-based browser profiles, from the stored versions of each script's last injection time.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-08",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the mod:<id> keys of Violentmonkey (id jinjaccalgkegednnccohejagnlnfdag on the Chrome Web Store and eeagobfjdenkkddmbclomhiblgggliao on the Microsoft Edge Add-ons store, the Edge id read from the Extensions folder of an Edge profile it was installed into from that store, and looked for only in Microsoft Edge user data folders) in its Local Extension Settings folder, with the LevelDB reader in scripts/vendor/ccl. When Violentmonkey injects scripts into a page that is not being prerendered, it writes Date.now() to mod:<id> for each script it injects (https://github.com/violentmonkey/violentmonkey/blob/f3f4e7f50e92f84e83076046171e042ecce6c4ff/src/background/utils/script.js#L231-L240, called from background/utils/preinject.js lines 71, 109 and 128). Each stored version is one row, a time Violentmonkey injected the script into a page or frame. GetInjected, InjectionFeedback and Run (preinject.js lines 71, 109 and 128) each write it, so one load can leave more than one row, and the rows are not a count of loads. The page is not recorded, but it matched one of the script's patterns, which the Userscripts artifact lists. Keys named mod: followed by a URL, which hold a fetched URL's ETag or modified time (background/utils/storage-fetch.js line 80), are not read. Record is Current value for the key's newest record, Earlier value for older versions still in the LevelDB files, and Deletion for a deletion record. Script Name is the name in the script's last stored record, as in the Userscripts artifact, so it can differ from the name the script had when an earlier row was written. On the known data windows11_arm_chrome_ext_batch2_k1, k2 and k3_known_20261208 (Chrome 157.0.8103.51 on Windows 11, the extension installed from the Chrome Web Store, no account; k2 is k1 after Chrome's Delete browsing data with the time range set to All time and the default boxes ticked, k3 is k2 after the extensions were removed): 9 rows on k1, in the order of the page loads in the run's record. Three recorded navigations to matching pages have no row: an index load after the script was installed, a visit LeechBlock blocked, and a return with the browser's Back button, so a missing row does not show that a page was not visited. One more row falls about 13 s after the second test page loaded, when its filtering mode was changed in uBlock Origin Lite's popup, which reloads the tab on a mode change while its autoReload setting is on (https://github.com/uBlockOrigin/uBOL-home/blob/6f9cfb93d0d1253846d3e2a05aa1200b88448302/chromium/js/popup.js#L101-L105), and it was on. k2 had 10, the tenth being the index page Chrome opened on restart. Script Name and Script ID held one value on all rows, since one script was installed. Delete browsing data left the rows (k2); removal deleted the folder (k3, no row). Sequence numbers are LevelDB sequence numbers, which order the writes in the folder and are not times. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/google-chrome/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/eeagobfjdenkkddmbclomhiblgggliao/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/eeagobfjdenkkddmbclomhiblgggliao/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/eeagobfjdenkkddmbclomhiblgggliao/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/vivaldi/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
            '*/.config/opera/*/Local Extension Settings/jinjaccalgkegednnccohejagnlnfdag/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "activity",
        "sample_data": {
            "windows11_arm_edge_ext_batch2_k1_known_20261211": "Windows 11 build 26200 (ARM64), Microsoft Edge 158.0.4370.61, Violentmonkey 2.50.0 from the Edge Add-ons store | 8 rows",
            "windows11_arm_chrome_ext_batch2_k1_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Violentmonkey 2.50.0 | 9 rows",
            "windows11_arm_chrome_ext_batch2_k2_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Violentmonkey 2.50.0 | 10 rows",
            "windows11_arm_chrome_ext_batch2_k3_known_20261208": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Violentmonkey 2.50.0 removed | 0 rows (removed; its settings folder is gone)",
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
}

import datetime
import functools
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
# Ids the same extensions have on the Microsoft Edge Add-ons store, read from the Extensions folder of an
# Edge profile they were installed into from that store.
_ONETAB_EDGE = 'hoimpamkkoehapgenciaoajfkfkpgfop'
_TAB_SESSION_MANAGER_EDGE = 'jkjjclfiflhpjangefhgfjhgfbhajadk'
_OBSIDIAN_CLIPPER_EDGE = 'eigdjhmgnaaeaonimdklocfekkaanfme'
_KEY_DELETED = "No (the key's newest record is a deletion)"
_UNKNOWN = "Unknown (the key's newest value does not decode)"
_UNKNOWN_ENTRY = "Unknown (this entry of the key's newest value is not a list)"
_UNSURE_CURRENT = 'Unknown (a version of this key did not decode)'


def _ids(extension_id):
    """One extension id, or a tuple of the ids one extension has in different stores, as a tuple."""
    return (extension_id,) if isinstance(extension_id, str) else tuple(extension_id)


def _settings_folder(extension_id, folder_label):
    names = {f'Local Extension Settings/{one}' for one in _ids(extension_id)}

    def wanted(name):
        return name in names
    wanted.folder_label = folder_label
    return wanted


def _indexeddb_folder(extension_id, folder_label):
    names = {f'IndexedDB/chrome-extension_{one}_0.indexeddb.leveldb' for one in _ids(extension_id)}

    def wanted(name):
        return name in names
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
    for store in profile_folders(context, _indexeddb_folder((_ONETAB, _ONETAB_EDGE), 'OneTab IndexedDB'), label):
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
    folder = _indexeddb_folder((_TAB_SESSION_MANAGER, _TAB_SESSION_MANAGER_EDGE),
                               'Tab Session Manager IndexedDB')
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


def _decoded_versions(by_key, key_name, store, label, double_encoded=False):
    """[(seq, live, decoded value)] of one extension storage key: live is False for a deletion and None
    for a value that is not JSON."""
    out = []
    for seq, deleted, value in by_key.get(key_name.encode(), []):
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


def _json_versions(store, key_name, label, double_encoded=False):
    """[(seq, live, decoded value)] of one Local Extension Settings key; None if the folder is unreadable."""
    records = _read(store, label)
    if records is None:
        return None
    return _decoded_versions(_by_key(records), key_name, store, label, double_encoded)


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
    folder = _settings_folder((_OBSIDIAN_CLIPPER, _OBSIDIAN_CLIPPER_EDGE), 'Obsidian Web Clipper Local Extension Settings')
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


_HIGHLIGHT_TIME = re.compile(r'([0-9]{13})(?:_(?:tx|el)_[0-9]+)?')


@artifact_processor
def chromiumObsidianClipperHighlights(context):
    label = 'Obsidian Web Clipper Highlights'
    data_list = []
    sources = []
    folder = _settings_folder((_OBSIDIAN_CLIPPER, _OBSIDIAN_CLIPPER_EDGE), 'Obsidian Web Clipper Local Extension Settings')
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


_DARK_READER = 'eimadpbcbfnmbkopoojfekhnkhdbieeh'
_UBO_LITE = 'ddkjiahejlhfcafbddmgiahcphecmpfh'
_LEECHBLOCK = 'blaaajhemilngeeffpbfkdjjoefldkok'
_PRIVACY_BADGER = 'pkehgijcmpdhfbdbbnkijodmdjhbjlgp'
_VIOLENTMONKEY = 'jinjaccalgkegednnccohejagnlnfdag'
_TAMPERMONKEY = 'dhdgffkkebhmkfjojejmpbldmpobfkfo'
# Ids the same extensions have on the Microsoft Edge Add-ons store, read from the Extensions folder of an
# Edge profile they were installed into from that store.
_DARK_READER_EDGE = 'ifoakfbpdcdoeenechcleahebpibofpc'
_UBO_LITE_EDGE = 'cimighlppcgcoapaliogpjjdehbnofhn'
_LEECHBLOCK_EDGE = 'hnncfhodpmpjchmmcnimoimkcojdmfhl'
_PRIVACY_BADGER_EDGE = 'mkejgcgkdlddbggjhhflekkondicpnop'
_VIOLENTMONKEY_EDGE = 'eeagobfjdenkkddmbclomhiblgggliao'
_TAMPERMONKEY_EDGE = 'iikmkjmpaadaobahmlepeloendndfphd'
_VIOLENTMONKEY_IDS = (_VIOLENTMONKEY, _VIOLENTMONKEY_EDGE)
_PRIVACY_BADGER_IDS = (_PRIVACY_BADGER, _PRIVACY_BADGER_EDGE)


def _local_and_sync_folders(extension_id, folder_label):
    names = {f'{area} Extension Settings/{one}' for one in _ids(extension_id) for area in ('Local', 'Sync')}

    def wanted(name):
        return name in names
    wanted.folder_label = folder_label
    return wanted


def _storage_area(store):
    """Local or Sync, from the folder the values were read from."""
    return 'Sync' if store.name.startswith('Sync Extension Settings/') else 'Local'


def _sec_time(value):
    """Seconds since 1970-01-01 UTC as a datetime; '' for missing, non-numeric, zero or out of range."""
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
        return ''
    try:
        return datetime.datetime.fromtimestamp(value, tz=datetime.timezone.utc)
    except (OverflowError, OSError, ValueError):
        return ''


def _newest_live(versions):
    """The value of a key's newest record, or None when it is a deletion, does not decode or is missing."""
    if versions and versions[-1][1]:
        return versions[-1][2]
    return None


def _newest_value(by_key, store, label, key_name):
    """The decoded newest value of one key, or None (see _newest_live)."""
    return _newest_live(_decoded_versions(by_key, key_name, store, label))


def _list_members(store, by_key, key_name, label):
    """[(member, first seq, in newest)] of every text member found in any stored version of a list key."""
    versions = _decoded_versions(by_key, key_name, store, label)
    status, newest = _newest(versions, list)
    newest_members = set(m for m in newest if isinstance(m, str)) if status == 'live' else set()
    found = {}
    for seq, live, value in versions:
        if not live:
            continue
        if not isinstance(value, list):
            logfunc(f'{label}: {store.relative}: {key_name} seq {seq} is not a list')
            continue
        for member in value:
            if isinstance(member, str):
                found.setdefault(member, seq)
    return [(member, seq, _membership(member in newest_members, status)) for member, seq in found.items()]


@artifact_processor
def chromiumDarkReaderSiteLists(context):
    label = 'Dark Reader Site Lists'
    data_list = []
    sources = []
    folder = _local_and_sync_folders((_DARK_READER, _DARK_READER_EDGE), 'Dark Reader Extension Settings')
    for store in profile_folders(context, folder, label):
        records = _read(store, label)
        if records is None:
            continue
        sources.append(store.path)
        by_key = _by_key(records)
        for key_name in ('disabledFor', 'enabledFor'):
            for site, seq, in_newest in _list_members(store, by_key, key_name, label):
                data_list.append((_cell(site), key_name, in_newest, seq, _storage_area(store)) + row_tail(store))
    data_headers = ('Site (as stored)', 'List (as stored)', 'In Newest Value', ('First Seen Sequence', 'number'),
                    'Storage Area', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def chromiumUBOLiteFilteringModes(context):
    label = 'uBlock Origin Lite Filtering Modes'
    data_list = []
    sources = []
    folder = _settings_folder((_UBO_LITE, _UBO_LITE_EDGE), 'uBlock Origin Lite Local Extension Settings')
    for store in profile_folders(context, folder, label):
        versions = _json_versions(store, 'filteringModeDetails', label)
        if versions is None:
            continue
        sources.append(store.path)
        status, newest = _newest(versions, dict)
        newest_pairs = set()
        if status == 'live':
            for mode, hostnames in newest.items():
                if isinstance(hostnames, list):
                    newest_pairs.update((h, mode) for h in hostnames if isinstance(h, str))
        found = {}
        for seq, live, value in versions:
            if not live:
                continue
            if not isinstance(value, dict):
                logfunc(f'{label}: {store.relative}: filteringModeDetails seq {seq} is not an object')
                continue
            for mode, hostnames in value.items():
                if not isinstance(hostnames, list):
                    logfunc(f'{label}: {store.relative}: filteringModeDetails seq {seq} mode {mode!r} is not a list')
                    continue
                for hostname in hostnames:
                    if isinstance(hostname, str):
                        found.setdefault((hostname, mode), seq)
        for (hostname, mode), seq in found.items():
            if status == 'live' and mode in newest and not isinstance(newest[mode], list):
                in_newest = _UNKNOWN_ENTRY
            else:
                in_newest = _membership((hostname, mode) in newest_pairs, status)
            data_list.append((_cell(hostname), _cell(mode), in_newest, seq) + row_tail(store))
    data_headers = ('Hostname (as stored)', 'Filtering Mode (as stored)', 'In Newest Value',
                    ('First Seen Sequence', 'number'), 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


_LEECHBLOCK_SET_KEY = re.compile(r'(?:setName|sites)([0-9]+)')


@artifact_processor
def chromiumLeechBlockBlockSets(context):
    label = 'LeechBlock NG Block Sets'
    data_list = []
    sources = []
    folder = _local_and_sync_folders((_LEECHBLOCK, _LEECHBLOCK_EDGE), 'LeechBlock NG Extension Settings')
    for store in profile_folders(context, folder, label):
        records = _read(store, label)
        if records is None:
            continue
        sources.append(store.path)
        by_key = _by_key(records)
        newest = functools.partial(_newest_value, by_key, store, label)
        numbers = set()
        for key in by_key:
            match = _LEECHBLOCK_SET_KEY.fullmatch(key.decode('utf-8', 'replace'))
            if match:
                numbers.add(int(match.group(1)))
        clock_offset = newest('clockOffset')
        for number in sorted(numbers):
            name, sites = newest(f'setName{number}'), newest(f'sites{number}')
            if not name and not sites:
                # A set with no name and no sites is an unused slot.
                continue
            timedata = newest(f'timedata{number}')
            slots = timedata if isinstance(timedata, list) else []

            def slot(index, slots=slots):
                return slots[index] if index < len(slots) else None

            seconds = [_whole(slot(1)), _whole(slot(3))]
            seconds = [v if isinstance(v, (int, float)) and not isinstance(v, bool) else '' for v in seconds]
            data_list.append((_sec_time(slot(0)), _sec_time(slot(2)), _sec_time(slot(4)), _sec_time(slot(8)), number,
                              _cell(name), _cell(sites), _cell(newest(f'times{number}')),
                              _cell(newest(f'limitMins{number}')), _cell(newest(f'limitPeriod{number}')),
                              seconds[0], seconds[1], _cell(clock_offset), _storage_area(store)) + row_tail(store))
    data_headers = (('Statistics Start', 'datetime'), ('Period Start', 'datetime'), ('Lockdown End', 'datetime'),
                    ('Minimum Block End', 'datetime'), ('Set', 'number'), 'Set Name', 'Sites (as stored)',
                    'Block Times (as stored)', 'Time Limit Minutes (as stored)', 'Limit Period Seconds (as stored)',
                    ('Total Seconds on Sites', 'number'), ('Seconds in Period', 'number'),
                    'Clock Offset Minutes (as stored)', 'Storage Area', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


def _privacy_badger_folders(name):
    parts = name.split('/')
    return ((len(parts) == 2 and parts[0] == 'Local Extension Settings' and parts[1] in _PRIVACY_BADGER_IDS)
            or (len(parts) == 4 and parts[0] == 'Extensions' and parts[1] in _PRIVACY_BADGER_IDS
                and parts[3] == 'data'))


_privacy_badger_folders.folder_label = 'Privacy Badger'


@artifact_processor
def chromiumPrivacyBadgerLearnedSites(context):
    label = 'Privacy Badger Learned Tracker Sites'
    data_list = []
    sources = []
    seeds = {}
    settings = []
    for store in profile_folders(context, _privacy_badger_folders, label):
        if store.name.startswith('Extensions/'):
            seeds.setdefault((store.container, store.name.split('/')[1]), []).append(store)
        else:
            settings.append(store)
    for store in settings:
        records = _read(store, label)
        if records is None:
            continue
        sources.append(store.path)
        by_key = _by_key(records)
        private = _newest_live(_decoded_versions(by_key, 'private_storage', store, label))
        version = private.get('badgerVersion') if isinstance(private, dict) else None
        if not isinstance(version, str) or not version:
            logfunc(f'{label}: {store.relative}: no badgerVersion in private_storage; learned sites not separated')
            continue
        candidates = sorted((c for c in seeds.get((store.container, store.name.split('/')[1]), [])
                             if c.name.split('/')[2].startswith(f'{version}_')), key=lambda c: c.name)
        if len(candidates) > 1:
            logfunc(f'{label}: {store.relative}: {len(candidates)} folders of version {version}; '
                    f'comparing with {candidates[-1].relative}')
        seed_store = candidates[-1] if candidates else None
        if seed_store is None:
            logfunc(f'{label}: {store.relative}: no data/seed.json of version {version} found; '
                    'learned sites not separated')
            continue
        seed_path = f'{seed_store.path}/seed.json'
        try:
            with open(seed_path, 'r', encoding='utf-8') as handle:
                seed = json.load(handle).get('snitch_map')
        except (OSError, ValueError, AttributeError) as ex:
            logfunc(f'{label}: could not read {seed_store.relative}/seed.json: {type(ex).__name__}: {ex}')
            continue
        if not isinstance(seed, dict):
            logfunc(f'{label}: {seed_store.relative}/seed.json has no snitch_map object')
            continue
        sources.append(seed_path)
        settings_map = _newest_live(_decoded_versions(by_key, 'settings_map', store, label))
        learning = _cell(settings_map.get('learnLocally')) if isinstance(settings_map, dict) else ''
        actions = _newest_live(_decoded_versions(by_key, 'action_map', store, label))
        actions = actions if isinstance(actions, dict) else {}
        versions = _decoded_versions(by_key, 'snitch_map', store, label)
        status, newest = _newest(versions, dict)
        found = {}
        for seq, live, value in versions:
            if not live:
                continue
            if not isinstance(value, dict):
                logfunc(f'{label}: {store.relative}: snitch_map seq {seq} is not an object')
                continue
            for tracker, sites in value.items():
                if not isinstance(sites, list):
                    continue
                seeded = seed.get(tracker)
                seeded = seeded if isinstance(seeded, list) else []
                for site in sites:
                    if isinstance(site, str) and site not in seeded:
                        found.setdefault((tracker, site), seq)
        for (tracker, site), seq in found.items():
            newest_sites = newest.get(tracker) if status == 'live' else None
            if status == 'live' and tracker in newest and not isinstance(newest_sites, list):
                in_newest = _UNKNOWN_ENTRY
            else:
                in_newest = _membership(isinstance(newest_sites, list) and site in newest_sites, status)
            action = actions.get(tracker)
            action = action if isinstance(action, dict) else {}
            data_list.append((_cell(tracker), _cell(site), in_newest, seq, _cell(action.get('heuristicAction')),
                              _cell(action.get('userAction')), learning, version) + row_tail(store))
    data_headers = ('Tracker Domain', 'First-Party Site', 'In Newest Value', ('First Seen Sequence', 'number'),
                    'Tracker Action (as stored)', 'User Action (as stored)', 'Local Learning (newest)',
                    'Seed Version Compared', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


def _userscript_folders(name):
    return name in {f'Local Extension Settings/{one}'
                    for one in (_VIOLENTMONKEY, _VIOLENTMONKEY_EDGE, _TAMPERMONKEY, _TAMPERMONKEY_EDGE)}


_userscript_folders.folder_label = 'userscript manager Local Extension Settings'

_VM_SCRIPT_KEY = re.compile(r'scr:([0-9]+)')
_VM_VALUE_KEY = re.compile(r'val:([0-9]+)')
_VM_VISIT_KEY = re.compile(r'mod:([0-9]+)')
_TM_META_KEY = re.compile(r'!extdb\.@meta#(.+)')
_TM_VALUE_KEY = re.compile(r'!extdb\.@st#(.+)')


def _keys_matching(by_key, pattern):
    """{captured id: key text} of the keys that match the pattern."""
    out = {}
    for key in by_key:
        match = pattern.fullmatch(key.decode('utf-8', 'replace'))
        if match:
            out[match.group(1)] = match.group(0)
    return out


def _last_decoded(versions, accept):
    """(seq, value, record) of a key's last live version whose value passes accept, or None.

    record is Current value when that version is the newest record, says the key was deleted when
    the newest record is a deletion, and says a newer record does not decode or is not of the expected
    shape otherwise.
    """
    for index in range(len(versions) - 1, -1, -1):
        seq, live, value = versions[index]
        if not live or not accept(value):
            continue
        if index == len(versions) - 1:
            record = 'Current value'
        elif versions[-1][1] is False:
            record = "Earlier value (the key's newest record is a deletion)"
        else:
            record = "Earlier value (the key's newest value does not decode or is not of the expected shape)"
        return seq, value, record
    return None


def _is_dict(value):
    return isinstance(value, dict)


def _is_tm_value(value):
    return _tm_value(value) is not None


def _tm_value(value):
    """The value object Tampermonkey wraps in {"origin": ..., "value": ...}; None when not of that shape."""
    if isinstance(value, dict) and isinstance(value.get('value'), dict):
        return value['value']
    return None


def _vm_script_names(store, by_key, label):
    names = {}
    for script_id, key_name in _keys_matching(by_key, _VM_SCRIPT_KEY).items():
        last = _last_decoded(_decoded_versions(by_key, key_name, store, label), _is_dict)
        meta = last[1].get('meta') if last else None
        names[script_id] = meta.get('name') if isinstance(meta, dict) else None
    return names


def _tm_script_names(store, by_key, label):
    names = {}
    for uuid, key_name in _keys_matching(by_key, _TM_META_KEY).items():
        last = _last_decoded(_decoded_versions(by_key, key_name, store, label), _is_tm_value)
        meta = _tm_value(last[1]) if last else None
        names[uuid] = meta.get('name') if meta else None
    return names


def _pattern_list(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [m for m in value if isinstance(m, str)]
    return []


def _manager(store):
    return 'Violentmonkey' if store.name.split('/')[-1] in _VIOLENTMONKEY_IDS else 'Tampermonkey'


@artifact_processor
def chromiumUserscripts(context):
    label = 'Userscripts'
    data_list = []
    sources = []
    for store in profile_folders(context, _userscript_folders, label):
        records = _read(store, label)
        if records is None:
            continue
        sources.append(store.path)
        by_key = _by_key(records)
        manager = _manager(store)
        if manager == 'Violentmonkey':
            for script_id, key_name in sorted(_keys_matching(by_key, _VM_SCRIPT_KEY).items(), key=lambda i: int(i[0])):
                last = _last_decoded(_decoded_versions(by_key, key_name, store, label), _is_dict)
                if last is None:
                    logfunc(f'{label}: {store.relative}: {key_name} has no stored value of the expected shape')
                    continue
                seq, script, record = last
                meta = script.get('meta') if isinstance(script.get('meta'), dict) else {}
                props = script.get('props') if isinstance(script.get('props'), dict) else {}
                config = script.get('config') if isinstance(script.get('config'), dict) else {}
                custom = script.get('custom') if isinstance(script.get('custom'), dict) else {}
                matches = [m for field in ('match', 'include') for m in _pattern_list(meta.get(field))]
                visited = _newest_live(_decoded_versions(by_key, f'mod:{script_id}', store, label))
                data_list.append((_ms_time(props.get('lastModified')), _ms_time(props.get('lastUpdated')),
                                  _ms_time(visited), manager, _cell(meta.get('name')), _cell(meta.get('namespace')),
                                  _cell(meta.get('version')), _cell(custom.get('lastInstallURL')),
                                  _cell(_whole(config.get('enabled'))), _cell(_whole(config.get('removed'))),
                                  '\n'.join(matches), script_id, record, seq) + row_tail(store))
        else:
            for uuid, key_name in sorted(_keys_matching(by_key, _TM_META_KEY).items()):
                last = _last_decoded(_decoded_versions(by_key, key_name, store, label), _is_tm_value)
                if last is None:
                    logfunc(f'{label}: {store.relative}: {key_name} has no stored value of the expected shape')
                    continue
                meta = _tm_value(last[1])
                seq, _value, record = last
                matches = [m for field in ('matches', 'includes') for m in _pattern_list(meta.get(field))]
                data_list.append((_ms_time(meta.get('lastModified')), '', '', manager, _cell(meta.get('name')),
                                  _cell(meta.get('namespace')), _cell(meta.get('version')), _cell(meta.get('fileURL')),
                                  _cell(meta.get('enabled')), '', '\n'.join(matches), uuid, record, seq)
                                 + row_tail(store))
    data_headers = (('Last Modified', 'datetime'), ('Last Updated', 'datetime'), ('Last Injected', 'datetime'),
                    'Manager', 'Script Name', 'Namespace', 'Version', 'Installed From', 'Enabled (as stored)',
                    'Removed (as stored)', 'Match Patterns', 'Script ID', 'Record', ('Sequence', 'number'), 'Browser',
                    'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def chromiumUserscriptStoredValues(context):
    label = 'Userscript Stored Values'
    data_list = []
    sources = []
    for store in profile_folders(context, _userscript_folders, label):
        records = _read(store, label)
        if records is None:
            continue
        sources.append(store.path)
        by_key = _by_key(records)
        manager = _manager(store)
        if manager == 'Violentmonkey':
            names = _vm_script_names(store, by_key, label)
            keys = sorted(_keys_matching(by_key, _VM_VALUE_KEY).items(), key=lambda i: int(i[0]))
        else:
            names = _tm_script_names(store, by_key, label)
            keys = sorted(_keys_matching(by_key, _TM_VALUE_KEY).items())
        for script_id, key_name in keys:
            versions = _decoded_versions(by_key, key_name, store, label)
            if manager == 'Tampermonkey':
                # Tampermonkey wraps the values: {"origin": ..., "value": {"data": {...}, "ts": ...}}.
                unwrapped = []
                for seq, live, value in versions:
                    inner = _tm_value(value) if live else None
                    if live and (inner is None or not isinstance(inner.get('data'), dict)):
                        logfunc(f'{label}: {store.relative}: {key_name} seq {seq} is not of the expected shape')
                        unwrapped.append((seq, None, None))
                        continue
                    unwrapped.append((seq, live, inner))
                versions = unwrapped
            status, newest = _newest(versions, dict)
            if manager == 'Tampermonkey' and status == 'live':
                newest = newest['data']
            newest_pairs = {(k, _same(v)) for k, v in newest.items()} if status == 'live' else set()
            found = {}
            for seq, live, value in versions:
                if not live:
                    continue
                if manager == 'Tampermonkey':
                    stamp, value = value.get('ts'), value['data']
                else:
                    stamp = None
                    if not isinstance(value, dict):
                        logfunc(f'{label}: {store.relative}: {key_name} seq {seq} is not an object')
                        continue
                for value_key, stored in value.items():
                    found.setdefault((value_key, _same(stored)), (seq, stamp, stored))
            for (value_key, ident), (seq, stamp, stored) in found.items():
                in_newest = _membership((value_key, ident) in newest_pairs, status)
                data_list.append((_ms_time(stamp), manager, _cell(names.get(script_id)), _cell(value_key),
                                  _cell(stored), in_newest, seq, script_id) + row_tail(store))
    data_headers = (('Stored Time (ts)', 'datetime'), 'Manager', 'Script Name', 'Value Name', 'Value (as stored)',
                    'In Newest Value', ('First Seen Sequence', 'number'), 'Script ID', 'Browser', 'Profile', 'User',
                    'Source File')
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def chromiumViolentmonkeyScriptInjections(context):
    label = 'Violentmonkey Script Injection Times'
    data_list = []
    sources = []
    folder = _settings_folder(_VIOLENTMONKEY_IDS, 'Violentmonkey Local Extension Settings')
    for store in profile_folders(context, folder, label):
        records = _read(store, label)
        if records is None:
            continue
        sources.append(store.path)
        by_key = _by_key(records)
        names = _vm_script_names(store, by_key, label)
        for script_id, key_name in sorted(_keys_matching(by_key, _VM_VISIT_KEY).items(), key=lambda i: int(i[0])):
            versions = _decoded_versions(by_key, key_name, store, label)
            newest_seq = versions[-1][0] if versions else None
            for seq, live, value in versions:
                if live is False:
                    data_list.append(('', _cell(names.get(script_id)), script_id, 'Deletion', seq) + row_tail(store))
                    continue
                if not live:
                    continue
                if isinstance(value, bool) or not isinstance(value, (int, float)):
                    logfunc(f'{label}: {store.relative}: {key_name} seq {seq} is not a number')
                    continue
                data_list.append((_ms_time(value), _cell(names.get(script_id)), script_id,
                                  _record_label(seq, newest_seq), seq) + row_tail(store))
    data_headers = (('Injected', 'datetime'), 'Script Name', 'Script ID', 'Record', ('Sequence', 'number'), 'Browser',
                    'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)
