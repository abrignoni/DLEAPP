__artifacts_v2__ = {
    "chromiumExtensionStorageKeys": {
        "name": "Chromium Extension Storage Keys",
        "description": "Keys that browser extensions stored in each extension's Local, Sync and Managed Extension Settings folder of Chromium-based browser profiles (the browsers are listed in the notes), with how many earlier values of each key are still in the files and the size of the newest; the values themselves are not shown.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-01",
        "last_update_date": "2026-12-01",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the Local Extension Settings, Sync Extension Settings and Managed Extension Settings folders of each Chromium-based browser profile, the LevelDB stores of an extension's local, sync and managed storage areas, one folder per extension id (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/common/constants.h#L125-L142, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/api/storage/value_store_util.cc#L18-L42), with the LevelDB reader in scripts/vendor/ccl. One row per key in each folder. Newest Record is Live when the key's newest record holds a value and Deleted when it is a deletion. Earlier Values counts the key's earlier values still in the folder's .log and .ldb files; LevelDB compaction removes superseded values and deletions (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so 0 is not evidence that a key never changed. A write read twice, from a .log file and from an .ldb file, with the same sequence number, key and value, is counted once. Value Size (bytes) is the length of the newest value and is blank on a Deleted row. The values are not shown: each extension keeps its own data here, which can be account tokens or cached service data (on the known data Grammarly's store held a service token and a user record), and the Grammarly Extension Active Tab URLs artifact decodes the one value shown on known data to record browsing. Extension Name is the manifest name in the profile's Secure Preferences or Preferences entry for the id, from extensions.settings (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/pref_names.h#L70-L72) or extensions.opsettings, which on the Opera known data (windows11_arm_operagx_360se_known_20261107 and windows11_arm_opera_360_cache_known_20261120) held every Opera and Opera GX extension entry, with the same location and manifest keys, while extensions.settings held none; no Opera source was found for it. The name is the one stored in that entry; on the tested images it was already the resolved name, including for extensions whose manifest.json holds a __MSG_ placeholder. It is blank when no entry carries a manifest. On windows11_arm_chrome_extensions_k1_known_20261201 (Chrome 157.0.8103.51, Grammarly 14.1352.0 and Video DownloadHelper 10.7.9.2 from the Chrome Web Store, five logged page loads) Grammarly's activeTab key had 11 earlier values. A folder can hold no records, and then gives no row. Store held Local Extension Settings on every row of the images listed in sample_data; the Sync and Managed Extension Settings folders found (on lonewolf_win10, pc_mus_001_win11, mvs2026_macbookpro_macos15, windows11_arm_opera_360_cache_known_20261120 and the three windows11_arm_chrome_extensions known images) held no records. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. On a Mac logical extraction a folder whose copy under System/Volumes/Data holds the same files with the same bytes is read once (on mvs2026_macbookpro_macos15 every copy was identical). Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; a store directly inside an Opera user data folder is not matched, and WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read, so hexordia_mvs2025_chromeos gave no row. Not read here: the Local App Settings and Sync App Settings folders of Chrome apps, an extension's web storage under Storage/ext, and its IndexedDB.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/*',
            '*/.config/google-chrome/*/Local Extension Settings/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/*',
            '*/.config/chromium/*/Local Extension Settings/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/*',
            '*/.config/vivaldi/*/Local Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/*',
            '*/.config/opera/*/Local Extension Settings/*',
            '*/AppData/Local/Google/Chrome/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/Google/Chrome/*/Sync Extension Settings/*',
            '*/.config/google-chrome/*/Sync Extension Settings/*',
            '*/AppData/Local/Chromium/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/Chromium/*/Sync Extension Settings/*',
            '*/.config/chromium/*/Sync Extension Settings/*',
            '*/snap/chromium/common/chromium/*/Sync Extension Settings/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Sync Extension Settings/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/Microsoft Edge/*/Sync Extension Settings/*',
            '*/.config/microsoft-edge/*/Sync Extension Settings/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Sync Extension Settings/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Sync Extension Settings/*',
            '*/AppData/Local/Vivaldi/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/Vivaldi/*/Sync Extension Settings/*',
            '*/.config/vivaldi/*/Sync Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Sync Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Sync Extension Settings/*',
            '*/AppData/Roaming/360se6/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Sync Extension Settings/*',
            '*/.config/opera/*/Sync Extension Settings/*',
            '*/AppData/Local/Google/Chrome/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/Google/Chrome/*/Managed Extension Settings/*',
            '*/.config/google-chrome/*/Managed Extension Settings/*',
            '*/AppData/Local/Chromium/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/Chromium/*/Managed Extension Settings/*',
            '*/.config/chromium/*/Managed Extension Settings/*',
            '*/snap/chromium/common/chromium/*/Managed Extension Settings/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Managed Extension Settings/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/Microsoft Edge/*/Managed Extension Settings/*',
            '*/.config/microsoft-edge/*/Managed Extension Settings/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Managed Extension Settings/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Managed Extension Settings/*',
            '*/AppData/Local/Vivaldi/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/Vivaldi/*/Managed Extension Settings/*',
            '*/.config/vivaldi/*/Managed Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Managed Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Managed Extension Settings/*',
            '*/AppData/Roaming/360se6/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Managed Extension Settings/*',
            '*/.config/opera/*/Managed Extension Settings/*',
            '*/AppData/Local/Google/Chrome/User Data/*/Preferences*',
            '*/Library/Application Support/Google/Chrome/*/Preferences*',
            '*/.config/google-chrome/*/Preferences*',
            '*/AppData/Local/Chromium/User Data/*/Preferences*',
            '*/Library/Application Support/Chromium/*/Preferences*',
            '*/.config/chromium/*/Preferences*',
            '*/snap/chromium/common/chromium/*/Preferences*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Preferences*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Preferences*',
            '*/Library/Application Support/Microsoft Edge/*/Preferences*',
            '*/.config/microsoft-edge/*/Preferences*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Preferences*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Preferences*',
            '*/.config/BraveSoftware/Brave-Browser/*/Preferences*',
            '*/AppData/Local/Vivaldi/User Data/*/Preferences*',
            '*/Library/Application Support/Vivaldi/*/Preferences*',
            '*/.config/vivaldi/*/Preferences*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Preferences*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Preferences*',
            '*/AppData/Roaming/360se6/User Data/*/Preferences*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Preferences*',
            '*/.config/opera/*/Preferences*',
            '*/AppData/Local/Google/Chrome/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Google/Chrome/*/Secure Preferences*',
            '*/.config/google-chrome/*/Secure Preferences*',
            '*/AppData/Local/Chromium/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Chromium/*/Secure Preferences*',
            '*/.config/chromium/*/Secure Preferences*',
            '*/snap/chromium/common/chromium/*/Secure Preferences*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Secure Preferences*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Microsoft Edge/*/Secure Preferences*',
            '*/.config/microsoft-edge/*/Secure Preferences*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Secure Preferences*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Secure Preferences*',
            '*/.config/BraveSoftware/Brave-Browser/*/Secure Preferences*',
            '*/AppData/Local/Vivaldi/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Vivaldi/*/Secure Preferences*',
            '*/.config/vivaldi/*/Secure Preferences*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Secure Preferences*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Secure Preferences*',
            '*/AppData/Roaming/360se6/User Data/*/Secure Preferences*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Secure Preferences*',
            '*/.config/opera/*/Secure Preferences*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "puzzle",
        "sample_data": {
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 31 rows",
            "windows11_arm_chrome_extensions_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 31 rows",
            "windows11_arm_chrome_extensions_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 28 rows",
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 1 row",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge 108.0.1462.54 | 2 rows",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601, Google Chrome | 3 rows",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 5 rows",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100, Microsoft Edge | 1 row",
            "ou_ransomware_server2022": "Windows Server 2022 build 20348, Microsoft Edge 118.0.2088.76 and 120.0.2210.144 | 0 rows (no extension settings folder in a browser profile)",
            "hexordia_mvs2025_chromeos": "ChromeOS 129 (16002.60.0) | 0 rows (no member matches the declared paths)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 71 rows",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36, Opera GX 139.0.6053.63 and 360 Safe Browser 16.1.2000.64 | 71 rows",
        },
    },
    "chromiumExtensionContextMenus": {
        "name": "Chromium Extension Context Menus",
        "description": "Context menu items that browser extensions registered, read from the Extension State folder of Chromium-based browser profiles: the item titles of each stored version of an extension's menu, hidden items apart, with how many records held it and whether it is the current one.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-01",
        "last_update_date": "2026-12-01",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the Extension State folder of each Chromium-based browser profile, a LevelDB store whose keys are <extension id>.<key> (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/common/constants.h#L146-L147, https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/state_store.cc#L25-L28), with the LevelDB reader in scripts/vendor/ccl, and reports the context_menus key: the list of menu items Chromium stores for an extension, each with its title and a visible flag (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/chrome/browser/extensions/menu_manager.cc#L64-L76, same file lines 259 to 281). Chromium schedules the write one second after a menu change, one write for a burst of changes (same file, line 79 and lines 896 to 939), and only for an extension with a lazy background context. Every version still in the files is read, and versions with the same shown titles, hidden titles and item count are one row: Records counts them, and First Sequence and Last Sequence are the LevelDB sequence numbers of the first and last, which order the writes within this folder and are not times; the records of one row need not be consecutive. A write read twice, from a .log file and from an .ldb file, with the same sequence number, key and value, is counted once. Shown Item Titles lists, in stored order, the titles of items not stored with visible false, and Hidden Item Titles those stored with visible false; a run of one title is written once with its count, as n/a (x11). Menu Items counts the items, separators included; no separator was present in the tested images. Current is Yes on the row holding the key's newest record. Each deletion record still in the files is a row of its own, (deletion record), in sequence order with the others; Chromium deletes an extension's Extension State keys when it is uninstalled and also when it is installed or updated (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/state_store.cc#L167-L180, same file lines 189 to 196), so a deletion alone does not show that the extension was removed, and LevelDB compaction removes superseded values (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104). Extension Name is the manifest name in the profile's Secure Preferences or Preferences entry for the id, from extensions.settings (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/pref_names.h#L70-L72) or extensions.opsettings, which on the Opera known data (windows11_arm_operagx_360se_known_20261107 and windows11_arm_opera_360_cache_known_20261120) held every Opera and Opera GX extension entry, with the same location and manifest keys, while extensions.settings held none; no Opera source was found for it. The name is the one stored in that entry; on the tested images it was already the resolved name, including for extensions whose manifest.json holds a __MSG_ placeholder. It is blank when no entry carries a manifest. On windows11_arm_chrome_extensions_k1_known_20261201 Video DownloadHelper stored 8 versions of its menu: in the record at sequence 2 the shown items name the video on its own welcome page, Welcome - Video Download Helper.mp4, and in the record at sequence 3 that title is kept as a hidden item; the video played on a test page (kd_clip_alpha.mp4 on kd-pages.test) never appeared, and why is not established. windows11_arm_chrome_extensions_k3_known_20261201, after the extension was removed, holds 13 versions and the deletion. On mvs2026_macbookpro_macos15 one extension's 586 records each held an empty list, one row with 0 items. Other Extension State keys, such as alarms, are not reported and the run log counts them per folder: lonewolf_win10 and cfreds_leakage_win7 held only alarms keys, so no row. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. On a Mac logical extraction a folder whose copy under System/Volumes/Data holds the same files with the same bytes is read once (on mvs2026_macbookpro_macos15 every copy was identical). Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; a store directly inside an Opera user data folder is not matched, and WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read, so hexordia_mvs2025_chromeos gave no row. ",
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
            '*/AppData/Local/Google/Chrome/User Data/*/Preferences*',
            '*/Library/Application Support/Google/Chrome/*/Preferences*',
            '*/.config/google-chrome/*/Preferences*',
            '*/AppData/Local/Chromium/User Data/*/Preferences*',
            '*/Library/Application Support/Chromium/*/Preferences*',
            '*/.config/chromium/*/Preferences*',
            '*/snap/chromium/common/chromium/*/Preferences*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Preferences*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Preferences*',
            '*/Library/Application Support/Microsoft Edge/*/Preferences*',
            '*/.config/microsoft-edge/*/Preferences*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Preferences*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Preferences*',
            '*/.config/BraveSoftware/Brave-Browser/*/Preferences*',
            '*/AppData/Local/Vivaldi/User Data/*/Preferences*',
            '*/Library/Application Support/Vivaldi/*/Preferences*',
            '*/.config/vivaldi/*/Preferences*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Preferences*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Preferences*',
            '*/AppData/Roaming/360se6/User Data/*/Preferences*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Preferences*',
            '*/.config/opera/*/Preferences*',
            '*/AppData/Local/Google/Chrome/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Google/Chrome/*/Secure Preferences*',
            '*/.config/google-chrome/*/Secure Preferences*',
            '*/AppData/Local/Chromium/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Chromium/*/Secure Preferences*',
            '*/.config/chromium/*/Secure Preferences*',
            '*/snap/chromium/common/chromium/*/Secure Preferences*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Secure Preferences*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Microsoft Edge/*/Secure Preferences*',
            '*/.config/microsoft-edge/*/Secure Preferences*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Secure Preferences*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Secure Preferences*',
            '*/.config/BraveSoftware/Brave-Browser/*/Secure Preferences*',
            '*/AppData/Local/Vivaldi/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Vivaldi/*/Secure Preferences*',
            '*/.config/vivaldi/*/Secure Preferences*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Secure Preferences*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Secure Preferences*',
            '*/AppData/Roaming/360se6/User Data/*/Secure Preferences*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Secure Preferences*',
            '*/.config/opera/*/Secure Preferences*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "menu",
        "sample_data": {
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 3 rows",
            "windows11_arm_chrome_extensions_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 3 rows",
            "windows11_arm_chrome_extensions_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 4 rows",
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 0 rows (Extension State held only alarms keys)",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge 108.0.1462.54 | 0 rows (every Extension State folder held no records)",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601, Google Chrome | 0 rows (Extension State held only alarms keys)",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 1 row",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100, Microsoft Edge | 0 rows (Extension State held no records)",
            "ou_ransomware_server2022": "Windows Server 2022 build 20348, Microsoft Edge 118.0.2088.76 and 120.0.2210.144 | 0 rows (Extension State held no records)",
            "hexordia_mvs2025_chromeos": "ChromeOS 129 (16002.60.0) | 0 rows (no member matches the declared paths)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 2 rows",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36, Opera GX 139.0.6053.63 and 360 Safe Browser 16.1.2000.64 | 2 rows",
        },
    },
    "chromiumGrammarlyActiveTab": {
        "name": "Grammarly Extension Active Tab URLs",
        "description": "Each stored version of the activeTab value the Grammarly extension keeps in its Local Extension Settings folder in Chromium-based browser profiles, with the tab's URL, tab id and window id, in the order the browser wrote them.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-01",
        "last_update_date": "2026-12-01",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the activeTab key of the Grammarly extension (id kbfnbcaeplbcioakkpcpgfkobkghlhen) in its Local Extension Settings folder, with the LevelDB reader in scripts/vendor/ccl; one row per record of the key still in the folder's .log and .ldb files. A write read twice, from a .log file and from an .ldb file, with the same sequence number, key and value, is counted once. The value is JSON holding id, url and windowId, shown as URL, Tab ID and Window ID. Grammarly's code was not read: the field meanings are from the known data, windows11_arm_chrome_extensions_k1, k2 and k3_known_20261201 (Chrome 157.0.8103.51, Grammarly 14.1352.0 installed from the Chrome Web Store, no Grammarly account), where a new activeTab value holding the page's URL followed each logged navigation, and other values were written when the tab or window id changed with no logged action. URL was blank on the first value written for three of the six tab ids; why is not established. Sequence is the LevelDB sequence number, which orders the writes in this folder and is not a time; no time is stored with the value, and times of neighbouring records are not used. Record is Current value for the key's newest record, Earlier value for the others and Deletion for a deletion; a value that is not a JSON object has (does not decode) added and no URL, Tab ID or Window ID, and a url that is not a string or an id that is not an integer is left blank; the run log names each. On k1 the 12 values were, in order, a Web Store page, a blank URL, two Grammarly pages, a Web Store page, a blank URL, Video DownloadHelper's welcome page and the five logged pages. On k2, after Chrome's own Clear browsing data (All time) left History with no URL, the same values were still there, with 3 more for the new tab page and two settings pages. Earlier values survive only until LevelDB compaction removes them (https://github.com/google/leveldb/blob/068d5ee1a3ac40dabd00d211d5013af44be55bea/doc/impl.md#L104), so their survival in a larger or older store is not established by the known data. None of the seven real images in sample_data holds the Grammarly folder. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the folder each row came from. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; a store directly inside an Opera user data folder is not matched, and WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read, so hexordia_mvs2025_chromeos gave no row. ",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/.config/google-chrome/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/.config/chromium/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/.config/vivaldi/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
            '*/.config/opera/*/Local Extension Settings/kbfnbcaeplbcioakkpcpgfkobkghlhen/*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "link",
        "sample_data": {
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 12 rows",
            "windows11_arm_chrome_extensions_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 15 rows",
            "windows11_arm_chrome_extensions_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 19 rows",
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
    "chromiumExtensionDataWithoutInstallRecord": {
        "name": "Chromium Extension Data Without Install Record",
        "description": "Extension ids that have files or keys in a Chromium-based browser profile's extension stores but no Preferences or Secure Preferences entry recording an install location, with the shape of any entry, whether the extension's files are in the profile and which stores hold the data.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-01",
        "last_update_date": "2026-12-01",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Lists, per Chromium-based browser profile, extension ids that have a file in the profile's Local, Sync or Managed Extension Settings folder for the id or in its Storage/ext folder for the id, or at least one Extension State key, but whose entry in the profile's Secure Preferences and Preferences carries no install location (the rule the Chromium Extensions artifact uses to report an entry). Entries are read from extensions.settings (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/pref_names.h#L70-L72) and extensions.opsettings, which on the Opera known data held every Opera and Opera GX extension entry with the same location and manifest keys; no Opera source was found for it. Preferences Entries gives the shape of each file's entry: no entry, empty object, not an object, or an entry without location with its key names, both shapes when a file holds the id in extensions.settings and in extensions.opsettings; a file that was not found, could not be read or is not in the shape Chromium writes is shown as not read, and the run log names it, and when neither file was read it says so. Extension Files Present is Yes when the profile holds Extensions/<id>/<version>/manifest.json. Data Found In names each store; an Extension State whose keys for the id all end in a deletion is marked. Nothing here says the extension was removed: Chromium deletes an extension's Extension State keys when it is installed or updated as well as when it is uninstalled (https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/state_store.cc#L167-L180). On windows11_arm_chrome_extensions_k3_known_20261201, after Video DownloadHelper was removed through Chrome's Remove dialog, its Secure Preferences entry was an empty object, its Extensions and Local Extension Settings folders were gone and its Extension State keys ended in a deletion: one row. On k1 and k2, before the removal, no row. Browser, Profile and User come from the path, as in the other Chromium artifacts. Source File names the profile folder. On a Mac logical extraction the two views of one profile (under the root and under System/Volumes/Data) are treated as one profile; no Mac row was produced on the tested images. Only the user data folders of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi, Opera, Opera GX and 360 Safe Browser are read, with each profile in its own folder; a store directly inside an Opera user data folder is not matched, and WebView2 and Electron app profiles and ChromeOS profiles (home/user/<hash>) are not read, so hexordia_mvs2025_chromeos gave no row. ",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/Google/Chrome/*/Local Extension Settings/*',
            '*/.config/google-chrome/*/Local Extension Settings/*',
            '*/AppData/Local/Chromium/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/Chromium/*/Local Extension Settings/*',
            '*/.config/chromium/*/Local Extension Settings/*',
            '*/snap/chromium/common/chromium/*/Local Extension Settings/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Local Extension Settings/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/Microsoft Edge/*/Local Extension Settings/*',
            '*/.config/microsoft-edge/*/Local Extension Settings/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Extension Settings/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Local Extension Settings/*',
            '*/AppData/Local/Vivaldi/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/Vivaldi/*/Local Extension Settings/*',
            '*/.config/vivaldi/*/Local Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Local Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Local Extension Settings/*',
            '*/AppData/Roaming/360se6/User Data/*/Local Extension Settings/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Local Extension Settings/*',
            '*/.config/opera/*/Local Extension Settings/*',
            '*/AppData/Local/Google/Chrome/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/Google/Chrome/*/Sync Extension Settings/*',
            '*/.config/google-chrome/*/Sync Extension Settings/*',
            '*/AppData/Local/Chromium/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/Chromium/*/Sync Extension Settings/*',
            '*/.config/chromium/*/Sync Extension Settings/*',
            '*/snap/chromium/common/chromium/*/Sync Extension Settings/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Sync Extension Settings/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/Microsoft Edge/*/Sync Extension Settings/*',
            '*/.config/microsoft-edge/*/Sync Extension Settings/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Sync Extension Settings/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Sync Extension Settings/*',
            '*/AppData/Local/Vivaldi/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/Vivaldi/*/Sync Extension Settings/*',
            '*/.config/vivaldi/*/Sync Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Sync Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Sync Extension Settings/*',
            '*/AppData/Roaming/360se6/User Data/*/Sync Extension Settings/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Sync Extension Settings/*',
            '*/.config/opera/*/Sync Extension Settings/*',
            '*/AppData/Local/Google/Chrome/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/Google/Chrome/*/Managed Extension Settings/*',
            '*/.config/google-chrome/*/Managed Extension Settings/*',
            '*/AppData/Local/Chromium/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/Chromium/*/Managed Extension Settings/*',
            '*/.config/chromium/*/Managed Extension Settings/*',
            '*/snap/chromium/common/chromium/*/Managed Extension Settings/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Managed Extension Settings/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/Microsoft Edge/*/Managed Extension Settings/*',
            '*/.config/microsoft-edge/*/Managed Extension Settings/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Managed Extension Settings/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Managed Extension Settings/*',
            '*/AppData/Local/Vivaldi/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/Vivaldi/*/Managed Extension Settings/*',
            '*/.config/vivaldi/*/Managed Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Managed Extension Settings/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Managed Extension Settings/*',
            '*/AppData/Roaming/360se6/User Data/*/Managed Extension Settings/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Managed Extension Settings/*',
            '*/.config/opera/*/Managed Extension Settings/*',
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
            '*/AppData/Local/Google/Chrome/User Data/*/Storage/ext/*',
            '*/Library/Application Support/Google/Chrome/*/Storage/ext/*',
            '*/.config/google-chrome/*/Storage/ext/*',
            '*/AppData/Local/Chromium/User Data/*/Storage/ext/*',
            '*/Library/Application Support/Chromium/*/Storage/ext/*',
            '*/.config/chromium/*/Storage/ext/*',
            '*/snap/chromium/common/chromium/*/Storage/ext/*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Storage/ext/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Storage/ext/*',
            '*/Library/Application Support/Microsoft Edge/*/Storage/ext/*',
            '*/.config/microsoft-edge/*/Storage/ext/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Storage/ext/*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Storage/ext/*',
            '*/.config/BraveSoftware/Brave-Browser/*/Storage/ext/*',
            '*/AppData/Local/Vivaldi/User Data/*/Storage/ext/*',
            '*/Library/Application Support/Vivaldi/*/Storage/ext/*',
            '*/.config/vivaldi/*/Storage/ext/*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Storage/ext/*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Storage/ext/*',
            '*/AppData/Roaming/360se6/User Data/*/Storage/ext/*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Storage/ext/*',
            '*/.config/opera/*/Storage/ext/*',
            '*/AppData/Local/Google/Chrome/User Data/*/Extensions/*/manifest.json',
            '*/Library/Application Support/Google/Chrome/*/Extensions/*/manifest.json',
            '*/.config/google-chrome/*/Extensions/*/manifest.json',
            '*/AppData/Local/Chromium/User Data/*/Extensions/*/manifest.json',
            '*/Library/Application Support/Chromium/*/Extensions/*/manifest.json',
            '*/.config/chromium/*/Extensions/*/manifest.json',
            '*/snap/chromium/common/chromium/*/Extensions/*/manifest.json',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Extensions/*/manifest.json',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Extensions/*/manifest.json',
            '*/Library/Application Support/Microsoft Edge/*/Extensions/*/manifest.json',
            '*/.config/microsoft-edge/*/Extensions/*/manifest.json',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Extensions/*/manifest.json',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Extensions/*/manifest.json',
            '*/.config/BraveSoftware/Brave-Browser/*/Extensions/*/manifest.json',
            '*/AppData/Local/Vivaldi/User Data/*/Extensions/*/manifest.json',
            '*/Library/Application Support/Vivaldi/*/Extensions/*/manifest.json',
            '*/.config/vivaldi/*/Extensions/*/manifest.json',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Extensions/*/manifest.json',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Extensions/*/manifest.json',
            '*/AppData/Roaming/360se6/User Data/*/Extensions/*/manifest.json',
            '*/Library/Application Support/com.operasoftware.Opera/*/Extensions/*/manifest.json',
            '*/.config/opera/*/Extensions/*/manifest.json',
            '*/AppData/Local/Google/Chrome/User Data/*/Preferences*',
            '*/Library/Application Support/Google/Chrome/*/Preferences*',
            '*/.config/google-chrome/*/Preferences*',
            '*/AppData/Local/Chromium/User Data/*/Preferences*',
            '*/Library/Application Support/Chromium/*/Preferences*',
            '*/.config/chromium/*/Preferences*',
            '*/snap/chromium/common/chromium/*/Preferences*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Preferences*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Preferences*',
            '*/Library/Application Support/Microsoft Edge/*/Preferences*',
            '*/.config/microsoft-edge/*/Preferences*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Preferences*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Preferences*',
            '*/.config/BraveSoftware/Brave-Browser/*/Preferences*',
            '*/AppData/Local/Vivaldi/User Data/*/Preferences*',
            '*/Library/Application Support/Vivaldi/*/Preferences*',
            '*/.config/vivaldi/*/Preferences*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Preferences*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Preferences*',
            '*/AppData/Roaming/360se6/User Data/*/Preferences*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Preferences*',
            '*/.config/opera/*/Preferences*',
            '*/AppData/Local/Google/Chrome/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Google/Chrome/*/Secure Preferences*',
            '*/.config/google-chrome/*/Secure Preferences*',
            '*/AppData/Local/Chromium/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Chromium/*/Secure Preferences*',
            '*/.config/chromium/*/Secure Preferences*',
            '*/snap/chromium/common/chromium/*/Secure Preferences*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Secure Preferences*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Microsoft Edge/*/Secure Preferences*',
            '*/.config/microsoft-edge/*/Secure Preferences*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Secure Preferences*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Secure Preferences*',
            '*/.config/BraveSoftware/Brave-Browser/*/Secure Preferences*',
            '*/AppData/Local/Vivaldi/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Vivaldi/*/Secure Preferences*',
            '*/.config/vivaldi/*/Secure Preferences*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Secure Preferences*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Secure Preferences*',
            '*/AppData/Roaming/360se6/User Data/*/Secure Preferences*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Secure Preferences*',
            '*/.config/opera/*/Secure Preferences*',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "help-circle",
        "sample_data": {
            "windows11_arm_chrome_extensions_k1_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (every extension id with data has an entry with a location)",
            "windows11_arm_chrome_extensions_k2_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 0 rows (every extension id with data has an entry with a location)",
            "windows11_arm_chrome_extensions_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 1 row",
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome | 0 rows (every extension id with data has an entry with a location)",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621, Google Chrome and Microsoft Edge 108.0.1462.54 | 0 rows (every extension id with data has an entry with a location)",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601, Google Chrome | 0 rows (every extension id with data has an entry with a location)",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 0 rows (every extension id with data has an entry with a location)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100, Microsoft Edge | 0 rows (every extension id with data has an entry with a location)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 0 rows (every extension id with data has an entry with a location)",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36, Opera GX 139.0.6053.63 and 360 Safe Browser 16.1.2000.64 | 0 rows (every extension id with data has an entry with a location)",
            "ou_ransomware_server2022": "Windows Server 2022 build 20348, Microsoft Edge 118.0.2088.76 and 120.0.2210.144 | 0 rows (no extension id with data)",
            "hexordia_mvs2025_chromeos": "ChromeOS 129 (16002.60.0) | 0 rows (no member matches the declared paths)",
        },
    },
}

import json
import os
import re

from scripts.chromium.browser_profiles import locate, profile_stores, row_tail
from scripts.chromium.web_storage import profile_folders
from scripts.ilapfuncs import artifact_processor, logfunc
from scripts.macos_plists import canonical_relative
from scripts.vendor.ccl import ccl_leveldb

# An extension id is 32 letters from a to p (extensions/common/extension_id.h).
_EXTENSION_ID = re.compile(r'[a-p]{32}')

# extensions/common/constants.h, lines 125 to 147, and
# extensions/browser/api/storage/value_store_util.cc, lines 18 to 42,
# chromium 33f34ef179f55596f6c2fc8a55878b7ccf6276e4: one folder per extension
# id inside each of these folders of a profile.
_SETTINGS_STORES = ('Local Extension Settings', 'Sync Extension Settings',
                    'Managed Extension Settings')
_STATE_STORE = 'Extension State'
_CONTEXT_MENUS = '.context_menus'
_GRAMMARLY = 'kbfnbcaeplbcioakkpcpgfkobkghlhen'
_SETTINGS_DICTIONARIES = ('settings', 'opsettings')
_READ = ('files read',)


def _settings_folder(name):
    """True for <settings store>/<extension id>, a folder path inside a profile."""
    parts = name.split('/')
    return (len(parts) == 2 and parts[0] in _SETTINGS_STORES
            and _EXTENSION_ID.fullmatch(parts[1]) is not None)


_settings_folder.folder_label = 'extension settings'


def _grammarly_folder(name):
    return name == f'Local Extension Settings/{_GRAMMARLY}'


_grammarly_folder.folder_label = 'Grammarly Local Extension Settings'


def _text(raw):
    """A LevelDB key as text; bytes that are not UTF-8 are shown as hex."""
    try:
        return raw.decode('utf-8')
    except UnicodeDecodeError:
        return 'hex:' + raw.hex()


def _records(folder):
    """Every distinct record in a LevelDB folder: [(seq, deleted, key bytes, value bytes)], by seq."""
    out = []
    database = ccl_leveldb.RawLevelDb(folder)
    try:
        for record in database.iterate_records_raw():
            out.append((record.seq, record.state == ccl_leveldb.KeyState.Deleted,
                        bytes(record.user_key), bytes(record.value or b'')))
    finally:
        database.close()
    # A write can be read twice, from a log kept after its table was flushed and from the
    # table; identical copies are one record.
    out = list(dict.fromkeys(out))
    out.sort(key=lambda item: item[0])
    return out


def _by_key(records):
    """{key: [(seq, deleted, value)]} in sequence order."""
    keys = {}
    for seq, deleted, key, value in records:
        keys.setdefault(key, []).append((seq, deleted, value))
    return keys


def _preferences(context, label):
    """({profile container: {extension id: {file name: [entries]}}}, files read).

    A file can hold an id in both extensions.settings and extensions.opsettings; both
    entries are kept.

    The names of the files read for a profile are kept under the key _READ.
    """
    found = {}
    sources = []
    for store in profile_stores(context, {'Preferences', 'Secure Preferences'}, label):
        try:
            with open(store.path, 'r', encoding='utf-8') as handle:
                document = json.load(handle)
        except (OSError, UnicodeDecodeError, ValueError) as ex:
            logfunc(f'{label}: could not read {store.relative}: {ex}')
            continue
        sources.append(store.path)
        extensions = document.get('extensions') if isinstance(document, dict) else None
        dictionaries = [extensions.get(name) for name in _SETTINGS_DICTIONARIES] \
            if isinstance(extensions, dict) else []
        if not isinstance(document, dict) or not (extensions is None or isinstance(extensions, dict)) \
                or any(d is not None and not isinstance(d, dict) for d in dictionaries):
            # Valid JSON in a shape Chromium does not write is not read, so its ids are
            # reported as not read rather than as having no entry.
            logfunc(f'{label}: {store.relative} is not in the expected shape; not read')
            continue
        per_profile = found.setdefault(store.container, {})
        per_profile.setdefault(_READ, set()).add(store.name)
        # Opera and Opera GX keep their entries in extensions.opsettings, with the same
        # location and manifest keys (measured on the Opera known data), not in settings.
        for settings in dictionaries:
            if isinstance(settings, dict):
                for extension_id, entry in settings.items():
                    per_profile.setdefault(extension_id, {}).setdefault(store.name, []).append(entry)
    return found, sources


def _name(preferences, container, extension_id):
    """The manifest name stored for an extension in the profile's Preferences files, or ''."""
    entries = preferences.get(container, {}).get(extension_id, {})
    for file_name in ('Secure Preferences', 'Preferences'):
        for entry in entries.get(file_name, []):
            manifest = entry.get('manifest') if isinstance(entry, dict) else None
            if isinstance(manifest, dict) and isinstance(manifest.get('name'), str):
                return manifest['name']
    return ''


def _read(store, label):
    try:
        return _records(store.path)
    except Exception as ex:  # pylint: disable=broad-exception-caught
        logfunc(f'{label}: could not read {store.relative}: {type(ex).__name__}: {ex}')
        return None


@artifact_processor
def chromiumExtensionStorageKeys(context):
    label = 'Chromium Extension Storage Keys'
    preferences, sources = _preferences(context, label)
    data_list = []
    for store in profile_folders(context, _settings_folder, label):
        records = _read(store, label)
        if records is None:
            continue
        sources.append(store.path)
        store_name, extension_id = store.name.split('/')
        name = _name(preferences, store.container, extension_id)
        for key, versions in sorted(_by_key(records).items()):
            seq, deleted, value = versions[-1]
            earlier = sum(1 for s, d, _v in versions if not d and s < seq)
            data_list.append((extension_id, name, store_name, _text(key),
                              'Deleted' if deleted else 'Live', earlier,
                              '' if deleted else len(value)) + row_tail(store))
    data_headers = ('Extension ID', 'Extension Name', 'Store', 'Key', 'Newest Record',
                    ('Earlier Values', 'number'), ('Value Size (bytes)', 'number'), 'Browser', 'Profile',
                    'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


def _collapse(titles):
    """Titles in stored order, a run of one title written once with its count."""
    out = []
    for title in titles:
        if out and out[-1][0] == title:
            out[-1][1] += 1
        else:
            out.append([title, 1])
    return ' | '.join(title if count == 1 else f'{title} (x{count})' for title, count in out)


def _menu_titles(value, where, label):
    """(shown titles, hidden titles, item count) of a stored context_menus list, or None.

    An item stored with visible false is hidden; an item without the key is shown.
    """
    try:
        items = json.loads(value)
    except ValueError as ex:
        logfunc(f'{label}: {where}: value is not JSON ({ex})')
        return None
    if not isinstance(items, list):
        logfunc(f'{label}: {where}: value is not a list')
        return None
    shown, hidden = [], []
    for item in items:
        if isinstance(item, dict) and isinstance(item.get('title'), str):
            (hidden if item.get('visible') is False else shown).append(item['title'])
    return tuple(shown), tuple(hidden), len(items)


@artifact_processor
def chromiumExtensionContextMenus(context):
    label = 'Chromium Extension Context Menus'
    preferences, sources = _preferences(context, label)
    data_list = []
    for store in profile_folders(context, _STATE_STORE, label):
        records = _read(store, label)
        if records is None:
            continue
        sources.append(store.path)
        other = 0
        for key, versions in sorted(_by_key(records).items()):
            key_text = _text(key)
            extension_id, _dot, state_key = key_text.partition('.')
            if _EXTENSION_ID.fullmatch(extension_id) is None or not state_key:
                logfunc(f'{label}: {store.relative}: key {key_text!r} is not <extension id>.<key>')
                continue
            if '.' + state_key != _CONTEXT_MENUS:
                other += 1
                continue
            name = _name(preferences, store.container, extension_id)
            newest_seq, newest_deleted, _value = versions[-1]
            groups = {}
            rows = []
            for seq, deleted, value in versions:
                if deleted:
                    rows.append((seq, (extension_id, name, '(deletion record)', '', '', 1, seq, seq,
                                       'Yes' if seq == newest_seq else 'No') + row_tail(store)))
                    continue
                decoded = _menu_titles(value, f'{store.relative}: {key_text} seq {seq}', label)
                if decoded is None:
                    decoded = (('(value does not decode)',), (), '')
                group = groups.setdefault(decoded, [0, seq, seq])
                group[0] += 1
                group[2] = seq
            for (shown, hidden, items), (count, first, last) in sorted(groups.items(),
                                                                       key=lambda g: g[1][1]):
                current = 'Yes' if (not newest_deleted and last == newest_seq) else 'No'
                rows.append((first, (extension_id, name, _collapse(shown), _collapse(hidden), items,
                                     count, first, last, current) + row_tail(store)))
            data_list.extend(row for _first, row in sorted(rows, key=lambda item: item[0]))
        if other:
            logfunc(f'{label}: {store.relative}: {other} other Extension State keys not reported')
    data_headers = ('Extension ID', 'Extension Name', 'Shown Item Titles', 'Hidden Item Titles',
                    ('Menu Items', 'number'), ('Records', 'number'),
                    ('First Sequence', 'number'), ('Last Sequence', 'number'), 'Current', 'Browser',
                    'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def chromiumGrammarlyActiveTab(context):
    label = 'Grammarly Extension Active Tab URLs'
    data_list = []
    sources = []
    for store in profile_folders(context, _grammarly_folder, label):
        records = _read(store, label)
        if records is None:
            continue
        sources.append(store.path)
        versions = _by_key(records).get(b'activeTab', [])
        if not versions:
            continue
        newest_seq = versions[-1][0]
        for seq, deleted, value in versions:
            if deleted:
                data_list.append((seq, 'Deletion', '', '', '') + row_tail(store))
                continue
            try:
                tab = json.loads(value)
            except ValueError as ex:
                logfunc(f'{label}: {store.relative}: activeTab seq {seq} is not JSON ({ex})')
                tab = None
            if not isinstance(tab, dict):
                if tab is not None:
                    logfunc(f'{label}: {store.relative}: activeTab seq {seq} is not a JSON object')
                record = 'Current value' if seq == newest_seq else 'Earlier value'
                data_list.append((seq, f'{record} (does not decode)', '', '', '')
                                 + row_tail(store))
                continue
            url, tab_id, window_id = tab.get('url', ''), tab.get('id', ''), tab.get('windowId', '')
            if not isinstance(url, str):
                logfunc(f'{label}: {store.relative}: activeTab seq {seq} url is not a string')
                url = ''
            for field, value_read in (('id', tab_id), ('windowId', window_id)):
                if value_read != '' and (not isinstance(value_read, int) or isinstance(value_read, bool)):
                    logfunc(f'{label}: {store.relative}: activeTab seq {seq} {field} is not an integer')
            tab_id = tab_id if isinstance(tab_id, int) and not isinstance(tab_id, bool) else ''
            window_id = window_id if isinstance(window_id, int) and not isinstance(window_id, bool) else ''
            data_list.append((seq, 'Current value' if seq == newest_seq else 'Earlier value',
                              url, tab_id, window_id) + row_tail(store))
    data_headers = (('Sequence', 'number'), 'Record', 'URL', 'Tab ID', 'Window ID', 'Browser', 'Profile',
                    'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


def _entry_shape(entry):
    if not isinstance(entry, dict):
        return f'not an object ({type(entry).__name__})'
    if not entry:
        return 'empty object'
    return 'entry without location (keys: ' + ', '.join(sorted(entry)) + ')'


@artifact_processor
def chromiumExtensionDataWithoutInstallRecord(context):
    label = 'Chromium Extension Data Without Install Record'
    preferences, sources = _preferences(context, label)
    profiles = {}   # container -> {'tail': (browser, profile, user, relative), 'ids': {id: set}}
    files_present = {}

    def note(located, relative_container, extension_id, where):
        browser, profile, user, container, _name_part = located
        entry = profiles.setdefault(container, {'tail': (browser, profile, user,
                                                         relative_container), 'ids': {}})
        entry['ids'].setdefault(extension_id, set()).add(where)

    for found in context.get_files_found():
        path = str(found)
        if not os.path.isfile(path):
            continue
        relative = context.get_relative_path(path)
        located = locate(canonical_relative(relative))
        if located is None:
            continue
        container, name = located[3], located[4]
        parts = name.split('/')
        relative_container = relative[:len(relative) - len(name)].rstrip('/\\')
        if len(parts) >= 3 and parts[0] in _SETTINGS_STORES and _EXTENSION_ID.fullmatch(parts[1]):
            note(located, relative_container, parts[1], parts[0])
            sources.append(path)
        elif len(parts) >= 4 and parts[:2] == ['Storage', 'ext'] and _EXTENSION_ID.fullmatch(parts[2]):
            note(located, relative_container, parts[2], 'Storage/ext')
            sources.append(path)
        elif len(parts) == 4 and parts[0] == 'Extensions' and parts[3] == 'manifest.json' \
                and _EXTENSION_ID.fullmatch(parts[1]):
            files_present.setdefault(container, set()).add(parts[1])
            sources.append(path)
    for store in profile_folders(context, _STATE_STORE, label):
        records = _read(store, label)
        if records is None:
            continue
        sources.append(store.path)
        newest = {}
        for key, versions in _by_key(records).items():
            extension_id, dot, _rest = _text(key).partition('.')
            if dot and _EXTENSION_ID.fullmatch(extension_id):
                newest.setdefault(extension_id, []).append(versions[-1][1])
        located = locate(canonical_relative(store.relative))
        relative_container = store.relative[:len(store.relative) - len(_STATE_STORE)].rstrip('/\\')
        for extension_id, deleted_flags in newest.items():
            where = ('Extension State (newest record of every key a deletion)'
                     if all(deleted_flags) else 'Extension State')
            note(located, relative_container, extension_id, where)
    data_list = []
    for container in sorted(profiles):
        entry = profiles[container]
        for extension_id in sorted(entry['ids']):
            entries = preferences.get(container, {}).get(extension_id, {})
            if any(isinstance(e, dict) and e.get('location') is not None
                   for file_entries in entries.values() for e in file_entries):
                continue
            read = preferences.get(container, {}).get(_READ, set())
            if not read:
                shapes = 'no Preferences or Secure Preferences file read for this profile'
            else:
                shapes = '; '.join(f'{file_name}: '
                                   + ', '.join(_entry_shape(e) for e in entries[file_name])
                                   if file_name in entries
                                   else (f'{file_name}: no entry' if file_name in read
                                         else f'{file_name}: not read')
                                   for file_name in ('Secure Preferences', 'Preferences'))
            present = 'Yes' if extension_id in files_present.get(container, set()) else 'No'
            data_list.append((extension_id, shapes, present,
                              ', '.join(sorted(entry['ids'][extension_id])))
                             + entry['tail'])
    data_headers = ('Extension ID', 'Preferences Entries', 'Extension Files Present',
                    'Data Found In', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(dict.fromkeys(sources))
