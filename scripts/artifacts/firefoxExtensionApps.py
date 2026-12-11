__artifacts_v2__ = {
    "firefoxOneTabSavedTabs": {
        "name": "OneTab Saved Tabs (Firefox)",
        "description": "Tabs the OneTab add-on saved in Firefox profiles, read from its IndexedDB item store: each tab's title and URL with its created and modified times and the group it was saved in.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-11",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the IndexedDB database onetab, object store item, of the OneTab add-on (add-on ID extension@one-tab.com, as listed in extensions.json of the known data profile), storage/default/moz-extension+++<UUID>/idb in a Firefox profile. No published OneTab source was found, so the field meanings are from the known data windows11_arm_firefox_ext_k1, k2 and k3_known_20261210 (Firefox 160.0.1 on Windows 11, OneTab, Tab Session Manager and Obsidian Web Clipper installed from addons.mozilla.org, no Firefox account signed in; OneTab 2.25, Tab Session Manager 7.4.0 and Obsidian Web Clipper 1.8.5 as listed in extensions.json; k2 is k1 after Clear Recent History with When set to Everything and the default boxes, k3 is k2 after the three add-ons were removed): OneTab's toolbar button was clicked and the action log records 8 tabs stored; the store then held one item per tab (type tab, with title, url, createDate, modifyDate and parentIds) and one group item of groupType window, with its createDate, that the tabs' parentIds named, and three other group items whose createDate is earlier than the tabs'. One row per tab item, in the order of the store's keys; a group item is not a row. Created, Modified and Group Created are createDate, modifyDate and the group's createDate read as milliseconds since 1970 UTC. Created and Modified held the same value on every row: no tab was changed after it was saved, so what updates modifyDate was not observed. Group ID is the first id in parentIds, and Group Created and Group Type (as stored) come from the group item with that key in the same database, blank when there is none. The 8 tabs were saved by one click. On k1 and k2 Created held one value on all 8 rows and Modified held one value on all 8 rows (23:47:05.682 UTC), Group Created held one value (23:47:05.684 UTC), Group ID held one value and Group Type (as stored) held window. Clear Recent History left the 8 rows (k2); removal deleted the store (k3, no row). Not read: the attr store (on the known data, keys named installDate, v2InstallDate, lastSeenVersion and origInstallVersion, an install id and interface state) and OneTab's settings and localBackup keys in its storage.local database. The database is picked by add-on ID, never by its name alone: Firefox gives each add-on a UUID for its moz-extension origin and keeps a JSON map of add-on ID to UUID in the extensions.webextensions.uuids pref (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L343-L409), read from prefs.js in the database's own profile folder, as in Firefox IndexedDB. A database under an origin the profile's map does not name gives no row, so a store left by a removed add-on (whose map entry Firefox deletes unless extensions.webextensions.keepUuidOnUninstall is set, https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L651-L654) or a profile whose prefs.js is missing is not read here; Firefox IndexedDB still lists such a store's values. The prefs.js of each profile in which a database of that name resolved to an add-on is added to the list of source files, with extensions.json when it gave the add-on's name. A file in the <database>.files folder that the reader opened is listed after its database in the source files. It is listed when the value in it did not decode, and when the value belongs to a store or key this artifact does not show. Values are read as Firefox IndexedDB reads them (Snappy, then the structured-clone reader in scripts/firefox_indexeddb.py). A value larger than the data threshold, 1 MB by default (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/IndexedDatabaseManager.cpp#L114-L117), is written to a file outside the database, and the reader looks for it in the <database>.files folder beside the database, which was present and empty on the known data. The data column then holds an integer: a flag in its upper 32 bits and, in its lower 32 bits, the position of the file's token in file_ids; the token is a period followed by the file id (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L19348-L19362; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L3935-L3939), and the file is written through SnappyCompressOutputStream (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L21747-L21751), which uses the Snappy framing format (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/xpcom/io/SnappyCompressOutputStream.h#L8-L17); a file written with an encryption key is not read. Such a value is read from that file with the vendored ccl_simplesnappy reader; no value on the known data was stored in a file, so that path is exercised only by a test whose file was built by the test, not by Firefox. Decode Status is Decoded, Decoded with a count of trailing bytes, or says why a value was not read, in which case the row keeps only the key and its status. Only the current rows of the database are read: the -wal files on the known data held 0 bytes, and earlier versions or deleted records are not recovered. Not read: the older storage.local backend, a storage.js file in the profile's browser-extension-data/<add-on ID> folder (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorage.sys.mjs#L198-L200), which Firefox migrates into IndexedDB and renames to storage.js.migrated, and whose unmigrated data stays on disk when the IndexedDB store already holds data (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L608-L615; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L714-L724); No storage.js was on the known data, so this is not exercised: k1 and k2 had no browser-extension-data folder and k3 had an empty folder per removed add-on. Profile and User come from the path. On the known data Decode Status held Decoded on every row, Profile held one value on every row and User held one value on every row (one profile).",
        "paths": (
            '*/Library/Application Support/Firefox/Profiles/*/storage/default/moz-extension+++*/idb/*',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/storage/default/moz-extension+++*/idb/*',
            '*/.mozilla/firefox/*/storage/default/moz-extension+++*/idb/*',
            '*/.config/mozilla/firefox/*/storage/default/moz-extension+++*/idb/*',
            '*/Desktop/*Firefox*/*/storage/default/moz-extension+++*/idb/*',
            '*/Library/Application Support/Firefox/Profiles/*/prefs.js',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/prefs.js',
            '*/.mozilla/firefox/*/prefs.js',
            '*/.config/mozilla/firefox/*/prefs.js',
            '*/Desktop/*Firefox*/*/prefs.js',
            '*/Library/Application Support/Firefox/Profiles/*/extensions.json',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/extensions.json',
            '*/.mozilla/firefox/*/extensions.json',
            '*/.config/mozilla/firefox/*/extensions.json',
            '*/Desktop/*Firefox*/*/extensions.json',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "bookmark",
        "sample_data": {
            "windows11_arm_firefox_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1 | 8 rows",
            "windows11_arm_firefox_ext_k2_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1 | 8 rows",
            "windows11_arm_firefox_ext_k3_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1, the add-on removed | 0 rows (removal deleted the store)",
            "ubuntu2604_arm64_firefox_xdg_known_20261031": "Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 0 rows (Firefox IndexedDB gave no row on this image)",
        },
    },
    "firefoxTabSessionManagerSessions": {
        "name": "Tab Session Manager Sessions (Firefox)",
        "description": "Sessions the Tab Session Manager add-on saved in Firefox profiles, one row per tab of each session, with the session's stored date, each tab's lastAccessed value, title and URL.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-11",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the IndexedDB database sessions, object store sessions, of the Tab Session Manager add-on (add-on ID Tab-Session-Manager@sienori, as listed in extensions.json of the known data profile; https://github.com/sienori/Tab-Session-Manager/blob/113b272d6b5a2159f50181d1771163c20381ad6c/src/background/sessions.js#L12-L16), storage/default/moz-extension+++<UUID>/idb in a Firefox profile. A session holds the name, tag, date and sessionStartTime the add-on sets and the tab objects the browser's tabs.query returned, keyed by window id and tab id (https://github.com/sienori/Tab-Session-Manager/blob/113b272d6b5a2159f50181d1771163c20381ad6c/src/background/save.js#L24-L70). One row per tab of each session, in the order of the store's keys; a session with no tab is one row. Session Saved is date, milliseconds since 1970 UTC: Date.now() when the session was built (save.js line 32), reset when a window-close session is saved (autoSave.js line 138). A browserExit session keeps the date of the temp session it was copied from. Browser Session Start is sessionStartTime (save.js line 35), which the add-on sets when the browser starts and when the add-on is installed or updated (background.js line 61, onInstalledListener.js line 22); when no value is held the add-on uses the time the session was built (save.js line 190). Tab Last Accessed is the tab's lastAccessed, which Firefox defines as the last time the tab was accessed in milliseconds since epoch (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/extensions/schemas/tabs.json#L128-L132). For the tab selected when the session was captured, Firefox returns the current time (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/tabbrowser/content/tab.mjs#L355-L357, same file line 466), so that tab's value is the capture time; on the known data it was within 4 ms of the session's date. Tags is the session's tag list, joined with commas. The add-on tags the session it refreshes after tab changes temp (https://github.com/sienori/Tab-Session-Manager/blob/113b272d6b5a2159f50181d1771163c20381ad6c/src/background/autoSave.js#L62) and the save made when a window closes winClose (same file line 139). At the next browser start it copies the last temp session under a new id with the tag browserExit (background.js line 62, autoSave.js lines 150-162). Its code also uses the tag regular for timed autosaves (autoSave.js line 19). Only the store's current value of each session is read. On the known data windows11_arm_firefox_ext_k1, k2 and k3_known_20261210 (Firefox 160.0.1 on Windows 11, OneTab, Tab Session Manager and Obsidian Web Clipper installed from addons.mozilla.org, no Firefox account signed in; OneTab 2.25, Tab Session Manager 7.4.0 and Obsidian Web Clipper 1.8.5 as listed in extensions.json; k2 is k1 after Clear Recent History with When set to Everything and the default boxes, k3 is k2 after the three add-ons were removed): a session was saved by hand with 9 tabs (the name typed through the VM lost keys), a second window was opened and closed, and OneTab closed the tabs; k1 held 4 sessions (12 rows), the named one with Session Saved 23:46:18.417 UTC; the hand log records that save at 23:46:18 UTC. On k1 Browser Session Start held one value on every row (23:44:32.606 UTC), 11 s after the add-on's page was opened for install, before any restart. Firefox was reopened for k2, which held 6 sessions (16 rows): the named session and the two window-close sessions of k1, a browserExit session with the same tab and Session Saved as k1's temp session, and a temp and a winClose session saved after the restart, whose Browser Session Start is 23:47:52.806 UTC. Clear Recent History left the sessions. Removal deleted the store (k3, no row). Not read: the add-on's Settings in its storage.local database and its one LocalStorage key on the known data, loglevel. The database is picked by add-on ID, never by its name alone: Firefox gives each add-on a UUID for its moz-extension origin and keeps a JSON map of add-on ID to UUID in the extensions.webextensions.uuids pref (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L343-L409), read from prefs.js in the database's own profile folder, as in Firefox IndexedDB. A database under an origin the profile's map does not name gives no row, so a store left by a removed add-on (whose map entry Firefox deletes unless extensions.webextensions.keepUuidOnUninstall is set, https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L651-L654) or a profile whose prefs.js is missing is not read here; Firefox IndexedDB still lists such a store's values. The prefs.js of each profile in which a database of that name resolved to an add-on is added to the list of source files, with extensions.json when it gave the add-on's name. A file in the <database>.files folder that the reader opened is listed after its database in the source files. It is listed when the value in it did not decode, and when the value belongs to a store or key this artifact does not show. Values are read as Firefox IndexedDB reads them (Snappy, then the structured-clone reader in scripts/firefox_indexeddb.py). A value larger than the data threshold, 1 MB by default (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/IndexedDatabaseManager.cpp#L114-L117), is written to a file outside the database, and the reader looks for it in the <database>.files folder beside the database, which was present and empty on the known data. The data column then holds an integer: a flag in its upper 32 bits and, in its lower 32 bits, the position of the file's token in file_ids; the token is a period followed by the file id (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L19348-L19362; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L3935-L3939), and the file is written through SnappyCompressOutputStream (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L21747-L21751), which uses the Snappy framing format (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/xpcom/io/SnappyCompressOutputStream.h#L8-L17); a file written with an encryption key is not read. Such a value is read from that file with the vendored ccl_simplesnappy reader; no value on the known data was stored in a file, so that path is exercised only by a test whose file was built by the test, not by Firefox. Decode Status is Decoded, Decoded with a count of trailing bytes, or says why a value was not read, in which case the row keeps only the key and its status. Only the current rows of the database are read: the -wal files on the known data held 0 bytes, and earlier versions or deleted records are not recovered. Not read: the older storage.local backend, a storage.js file in the profile's browser-extension-data/<add-on ID> folder (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorage.sys.mjs#L198-L200), which Firefox migrates into IndexedDB and renames to storage.js.migrated, and whose unmigrated data stays on disk when the IndexedDB store already holds data (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L608-L615; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L714-L724); No storage.js was on the known data, so this is not exercised: k1 and k2 had no browser-extension-data folder and k3 had an empty folder per removed add-on. Profile and User come from the path. On the known data Decode Status held Decoded on every row, Profile held one value on every row and User held one value on every row (one profile).",
        "paths": (
            '*/Library/Application Support/Firefox/Profiles/*/storage/default/moz-extension+++*/idb/*',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/storage/default/moz-extension+++*/idb/*',
            '*/.mozilla/firefox/*/storage/default/moz-extension+++*/idb/*',
            '*/.config/mozilla/firefox/*/storage/default/moz-extension+++*/idb/*',
            '*/Desktop/*Firefox*/*/storage/default/moz-extension+++*/idb/*',
            '*/Library/Application Support/Firefox/Profiles/*/prefs.js',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/prefs.js',
            '*/.mozilla/firefox/*/prefs.js',
            '*/.config/mozilla/firefox/*/prefs.js',
            '*/Desktop/*Firefox*/*/prefs.js',
            '*/Library/Application Support/Firefox/Profiles/*/extensions.json',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/extensions.json',
            '*/.mozilla/firefox/*/extensions.json',
            '*/.config/mozilla/firefox/*/extensions.json',
            '*/Desktop/*Firefox*/*/extensions.json',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "layers",
        "sample_data": {
            "windows11_arm_firefox_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1 | 12 rows",
            "windows11_arm_firefox_ext_k2_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1 | 16 rows",
            "windows11_arm_firefox_ext_k3_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1, the add-on removed | 0 rows (removal deleted the store)",
            "ubuntu2604_arm64_firefox_xdg_known_20261031": "Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 0 rows (Firefox IndexedDB gave no row on this image)",
        },
    },
    "firefoxObsidianClipperHistory": {
        "name": "Obsidian Web Clipper History (Firefox)",
        "description": 'Pages the Obsidian Web Clipper add-on recorded in its clip history in Firefox profiles: the time, the action (such as copy to clipboard or add to Obsidian), the page title and URL.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-11",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the history key of the Obsidian Web Clipper add-on (add-on ID clipper@obsidian.md, as listed in extensions.json of the known data profile) in its storage.local data, which Firefox keeps in the IndexedDB database webExtensions-storage-local, object store storage-local-data, under the add-on's origin with ^userContextId=4294967295 (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L25-L35). The add-on adds an entry with datetime (new Date().toISOString()), url, action, title, vault and path, newest first, and keeps the newest 1,000 (https://github.com/obsidianmd/obsidian-clipper/blob/048e5ba7d392b580818da71da97f0eb82d1e9207/src/utils/storage-utils.ts#L301-L328). The action is one of the add-on's stats keys: addToObsidian, saveFile, copyToClipboard, share and readerMode (same file, lines 41-46 and 302). One row per entry. Time is datetime read as UTC. Action (as stored) is the action name. On the known data windows11_arm_firefox_ext_k1, k2 and k3_known_20261210 (Firefox 160.0.1 on Windows 11, OneTab, Tab Session Manager and Obsidian Web Clipper installed from addons.mozilla.org, no Firefox account signed in; OneTab 2.25, Tab Session Manager 7.4.0 and Obsidian Web Clipper 1.8.5 as listed in extensions.json; k2 is k1 after Clear Recent History with When set to Everything and the default boxes, k3 is k2 after the three add-ons were removed): the clipper's Copy to clipboard was used once on a fictional page: 1 row on k1 and k2, Action (as stored) copyToClipboard; Vault held no value on the 1 row (the action records show no vault being set up) and Path held Clippings. Removal deleted the store (k3, no row). Not read: the add-on's domains and isHighlighterMode keys. The database is picked by add-on ID, never by its name alone: Firefox gives each add-on a UUID for its moz-extension origin and keeps a JSON map of add-on ID to UUID in the extensions.webextensions.uuids pref (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L343-L409), read from prefs.js in the database's own profile folder, as in Firefox IndexedDB. A database under an origin the profile's map does not name gives no row, so a store left by a removed add-on (whose map entry Firefox deletes unless extensions.webextensions.keepUuidOnUninstall is set, https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L651-L654) or a profile whose prefs.js is missing is not read here; Firefox IndexedDB still lists such a store's values. The prefs.js of each profile in which a database of that name resolved to an add-on is added to the list of source files, with extensions.json when it gave the add-on's name. A file in the <database>.files folder that the reader opened is listed after its database in the source files. It is listed when the value in it did not decode, and when the value belongs to a store or key this artifact does not show. Values are read as Firefox IndexedDB reads them (Snappy, then the structured-clone reader in scripts/firefox_indexeddb.py). A value larger than the data threshold, 1 MB by default (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/IndexedDatabaseManager.cpp#L114-L117), is written to a file outside the database, and the reader looks for it in the <database>.files folder beside the database, which was present and empty on the known data. The data column then holds an integer: a flag in its upper 32 bits and, in its lower 32 bits, the position of the file's token in file_ids; the token is a period followed by the file id (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L19348-L19362; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L3935-L3939), and the file is written through SnappyCompressOutputStream (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L21747-L21751), which uses the Snappy framing format (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/xpcom/io/SnappyCompressOutputStream.h#L8-L17); a file written with an encryption key is not read. Such a value is read from that file with the vendored ccl_simplesnappy reader; no value on the known data was stored in a file, so that path is exercised only by a test whose file was built by the test, not by Firefox. Decode Status is Decoded, Decoded with a count of trailing bytes, or says why a value was not read, in which case the row holds only Decode Status, Profile and User. A record whose key does not decode is not listed here; Firefox IndexedDB lists it. Only the current rows of the database are read: the -wal files on the known data held 0 bytes, and earlier versions or deleted records are not recovered. Not read: the older storage.local backend, a storage.js file in the profile's browser-extension-data/<add-on ID> folder (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorage.sys.mjs#L198-L200), which Firefox migrates into IndexedDB and renames to storage.js.migrated, and whose unmigrated data stays on disk when the IndexedDB store already holds data (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L608-L615; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L714-L724); No storage.js was on the known data, so this is not exercised: k1 and k2 had no browser-extension-data folder and k3 had an empty folder per removed add-on. Profile and User come from the path. On the known data Decode Status held Decoded on every row, Profile held one value on every row and User held one value on every row (one profile).",
        "paths": (
            '*/Library/Application Support/Firefox/Profiles/*/storage/default/moz-extension+++*/idb/*',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/storage/default/moz-extension+++*/idb/*',
            '*/.mozilla/firefox/*/storage/default/moz-extension+++*/idb/*',
            '*/.config/mozilla/firefox/*/storage/default/moz-extension+++*/idb/*',
            '*/Desktop/*Firefox*/*/storage/default/moz-extension+++*/idb/*',
            '*/Library/Application Support/Firefox/Profiles/*/prefs.js',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/prefs.js',
            '*/.mozilla/firefox/*/prefs.js',
            '*/.config/mozilla/firefox/*/prefs.js',
            '*/Desktop/*Firefox*/*/prefs.js',
            '*/Library/Application Support/Firefox/Profiles/*/extensions.json',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/extensions.json',
            '*/.mozilla/firefox/*/extensions.json',
            '*/.config/mozilla/firefox/*/extensions.json',
            '*/Desktop/*Firefox*/*/extensions.json',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "scissors",
        "sample_data": {
            "windows11_arm_firefox_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1 | 1 row",
            "windows11_arm_firefox_ext_k2_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1 | 1 row",
            "windows11_arm_firefox_ext_k3_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1, the add-on removed | 0 rows (removal deleted the store)",
            "ubuntu2604_arm64_firefox_xdg_known_20261031": "Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 0 rows (Firefox IndexedDB gave no row on this image)",
        },
    },
    "firefoxObsidianClipperHighlights": {
        "name": "Obsidian Web Clipper Highlights (Firefox)",
        "description": "Text highlighted on web pages with the Obsidian Web Clipper add-on in Firefox profiles: the page URL and title, the highlighted content, notes and, for ids of the forms read here, a time taken from the highlight's id.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-11",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the highlights key of the Obsidian Web Clipper add-on (add-on ID clipper@obsidian.md, as listed in extensions.json of the known data profile) in its storage.local data, which Firefox keeps in the IndexedDB database webExtensions-storage-local, object store storage-local-data, under the add-on's origin with ^userContextId=4294967295 (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L25-L35): an object keyed by page URL, each holding the page url, title and a list of highlights with id, content, notes and position fields. One row per highlight. Highlighted Content (as stored) is the content field: for a text highlight the selected fragment wrapped in a copy of its block element, for an element highlight the element's HTML, and for a merged or imported highlight plain text (https://github.com/obsidianmd/obsidian-clipper/blob/048e5ba7d392b580818da71da97f0eb82d1e9207/src/utils/highlighter.ts#L556, same file lines 715-725, 994 and 1170). Notes lists the highlight's notes. Created is read from the highlight id when it is 13 digits, alone or followed by _tx_<n> or _el_<n>: the clipper builds a text highlight's id from Date.now() as <milliseconds>_tx_<n> (same file lines 648 and 733), a block element the selection fully contains as <milliseconds>_el_<n> (same file lines 648 and 655), and a bare 13-digit id is the time an element was highlighted or two highlights were merged, or an imported entry's time plus its position (same file lines 558, 996 and 1165). Other ids leave Created blank. On the known data windows11_arm_firefox_ext_k1, k2 and k3_known_20261210 (Firefox 160.0.1 on Windows 11, OneTab, Tab Session Manager and Obsidian Web Clipper installed from addons.mozilla.org, no Firefox account signed in; OneTab 2.25, Tab Session Manager 7.4.0 and Obsidian Web Clipper 1.8.5 as listed in extensions.json; k2 is k1 after Clear Recent History with When set to Everything and the default boxes, k3 is k2 after the three add-ons were removed): one sentence of a fictional page was highlighted: 1 row on k1 and k2, Created 23:45:49.800 UTC; Notes held no value on the 1 row (the action records show no note being written). Removal deleted the store (k3, no row). The database is picked by add-on ID, never by its name alone: Firefox gives each add-on a UUID for its moz-extension origin and keeps a JSON map of add-on ID to UUID in the extensions.webextensions.uuids pref (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L343-L409), read from prefs.js in the database's own profile folder, as in Firefox IndexedDB. A database under an origin the profile's map does not name gives no row, so a store left by a removed add-on (whose map entry Firefox deletes unless extensions.webextensions.keepUuidOnUninstall is set, https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L651-L654) or a profile whose prefs.js is missing is not read here; Firefox IndexedDB still lists such a store's values. The prefs.js of each profile in which a database of that name resolved to an add-on is added to the list of source files, with extensions.json when it gave the add-on's name. A file in the <database>.files folder that the reader opened is listed after its database in the source files. It is listed when the value in it did not decode, and when the value belongs to a store or key this artifact does not show. Values are read as Firefox IndexedDB reads them (Snappy, then the structured-clone reader in scripts/firefox_indexeddb.py). A value larger than the data threshold, 1 MB by default (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/IndexedDatabaseManager.cpp#L114-L117), is written to a file outside the database, and the reader looks for it in the <database>.files folder beside the database, which was present and empty on the known data. The data column then holds an integer: a flag in its upper 32 bits and, in its lower 32 bits, the position of the file's token in file_ids; the token is a period followed by the file id (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L19348-L19362; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L3935-L3939), and the file is written through SnappyCompressOutputStream (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L21747-L21751), which uses the Snappy framing format (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/xpcom/io/SnappyCompressOutputStream.h#L8-L17); a file written with an encryption key is not read. Such a value is read from that file with the vendored ccl_simplesnappy reader; no value on the known data was stored in a file, so that path is exercised only by a test whose file was built by the test, not by Firefox. Decode Status is Decoded, Decoded with a count of trailing bytes, or says why a value was not read, in which case the row holds only Decode Status, Profile and User. A record whose key does not decode is not listed here; Firefox IndexedDB lists it. Only the current rows of the database are read: the -wal files on the known data held 0 bytes, and earlier versions or deleted records are not recovered. Not read: the older storage.local backend, a storage.js file in the profile's browser-extension-data/<add-on ID> folder (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorage.sys.mjs#L198-L200), which Firefox migrates into IndexedDB and renames to storage.js.migrated, and whose unmigrated data stays on disk when the IndexedDB store already holds data (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L608-L615; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L714-L724); No storage.js was on the known data, so this is not exercised: k1 and k2 had no browser-extension-data folder and k3 had an empty folder per removed add-on. Profile and User come from the path. On the known data Decode Status held Decoded on every row, Profile held one value on every row and User held one value on every row (one profile).",
        "paths": (
            '*/Library/Application Support/Firefox/Profiles/*/storage/default/moz-extension+++*/idb/*',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/storage/default/moz-extension+++*/idb/*',
            '*/.mozilla/firefox/*/storage/default/moz-extension+++*/idb/*',
            '*/.config/mozilla/firefox/*/storage/default/moz-extension+++*/idb/*',
            '*/Desktop/*Firefox*/*/storage/default/moz-extension+++*/idb/*',
            '*/Library/Application Support/Firefox/Profiles/*/prefs.js',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/prefs.js',
            '*/.mozilla/firefox/*/prefs.js',
            '*/.config/mozilla/firefox/*/prefs.js',
            '*/Desktop/*Firefox*/*/prefs.js',
            '*/Library/Application Support/Firefox/Profiles/*/extensions.json',
            '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/extensions.json',
            '*/.mozilla/firefox/*/extensions.json',
            '*/.config/mozilla/firefox/*/extensions.json',
            '*/Desktop/*Firefox*/*/extensions.json',
        ),
        "output_types": ["html", "tsv", "lava"],
        "artifact_icon": "edit-3",
        "sample_data": {
            "windows11_arm_firefox_ext_k1_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1 | 1 row",
            "windows11_arm_firefox_ext_k2_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1 | 1 row",
            "windows11_arm_firefox_ext_k3_known_20261210": "Windows 11 build 26200 (ARM64), Firefox 160.0.1, the add-on removed | 0 rows (removal deleted the store)",
            "ubuntu2604_arm64_firefox_xdg_known_20261031": "Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 0 rows (Firefox IndexedDB gave no row on this image)",
        },
    },
}

from pathlib import PurePosixPath

from scripts import firefox_indexeddb, firefox_settings
import re

from scripts.artifacts.chromiumExtensionApps import _cell, _iso_time, _ms_time, _whole
from scripts.ilapfuncs import artifact_processor, logfunc
from scripts.macos_plists import unique_sources, user_from_path

# Add-on IDs as listed in extensions.json of the known data profile they were installed into from
# addons.mozilla.org.
_ONETAB = 'extension@one-tab.com'
_TAB_SESSION_MANAGER = 'Tab-Session-Manager@sienori'
_OBSIDIAN_CLIPPER = 'clipper@obsidian.md'
# Firefox keeps an add-on's storage.local data in this database and object store
# (ExtensionStorageIDB.sys.mjs, IDB_NAME and IDB_DATA_STORENAME).
# Text highlights (<ms>_tx_<n>), element highlights inside a selection (<ms>_el_<n>) and bare
# 13-digit ids carry Date.now() (obsidian-clipper src/utils/highlighter.ts lines 558, 648, 655, 733).
_HIGHLIGHT_TIME = re.compile(r'([0-9]{13})(?:_(?:tx|el)_[0-9]+)?')
_STORAGE_LOCAL = ('webExtensions-storage-local', 'storage-local-data')


def _place(relative):
    parts = str(relative).replace('\\', '/').split('/')
    profile = parts[-6] if len(parts) >= 6 and parts[-5:-3] == ['storage', 'default'] else ''
    user = user_from_path(relative)
    if not user and 'home' in parts and parts.index('home') + 1 < len(parts):
        user = parts[parts.index('home') + 1]
    return profile, user


def _stores(context, label, addon_id, database_name):
    """([(records, profile, user)], source paths) for each IndexedDB file named database_name under the
    moz-extension origin that the file's own profile maps to addon_id."""
    names = firefox_settings.extension_names(context)
    found = [str(p) for p in context.get_files_found()
             if PurePosixPath(str(p).replace('\\', '/')).suffix == '.sqlite'
             and PurePosixPath(str(p).replace('\\', '/')).parent.name == 'idb']
    paths, _ = unique_sources(context, found, sidecars=('-wal',), label=label)
    out, sources = [], []
    for path in paths:
        relative = context.get_relative_path(path)
        read = firefox_indexeddb.read_store_records(
            path, relative, label,
            accept=lambda name, origin, at=path: name == database_name and names(at, origin)[0] == addon_id)
        if read is None:
            continue
        _name, _origin, records, read_from = read
        sources.append(path)
        sources.extend(read_from)
        out.append((records, *_place(relative)))
        for _store, key, _value, status in records:
            if status != 'Decoded':
                logfunc(f'{label}: {relative}: key {key!r}: {status}')
    return out, '\n'.join(sources + sorted(names.used))


@artifact_processor
def firefoxOneTabSavedTabs(context):
    label = 'OneTab Saved Tabs (Firefox)'
    data_list = []
    stores, sources = _stores(context, label, _ONETAB, 'onetab')
    for records, profile, user in stores:
        items = [(key, value, status) for store, key, value, status in records if store == 'item']
        groups = {key: value for key, value, _status in items
                  if isinstance(value, dict) and value.get('type') == 'group'}
        for key, value, status in items:
            if value is None:
                data_list.append(('', '', '', '', '', '', '', _cell(key), status, profile, user))
                continue
            if not isinstance(value, dict) or value.get('type') != 'tab':
                continue
            parents = value.get('parentIds')
            group_id = parents[0] if isinstance(parents, list) and parents else ''
            group = groups.get(group_id, {}) if isinstance(group_id, str) else {}
            data_list.append((_ms_time(value.get('createDate')), _ms_time(value.get('modifyDate')),
                              _ms_time(group.get('createDate')), _cell(value.get('title')), _cell(value.get('url')),
                              _cell(group_id), _cell(group.get('groupType')), _cell(key), status, profile, user))
    data_headers = (('Created', 'datetime'), ('Modified', 'datetime'), ('Group Created', 'datetime'), 'Title', 'URL',
                    'Group ID', 'Group Type (as stored)', 'Item ID', 'Decode Status', 'Profile', 'User')
    return data_headers, data_list, sources


@artifact_processor
def firefoxTabSessionManagerSessions(context):
    label = 'Tab Session Manager Sessions (Firefox)'
    data_list = []
    stores, sources = _stores(context, label, _TAB_SESSION_MANAGER, 'sessions')
    for records, profile, user in stores:
        for store, key, value, status in records:
            if store != 'sessions':
                continue
            if not isinstance(value, dict):
                if value is not None:
                    logfunc(f'{label}: session {key!r} is not an object')
                data_list.append(('', '', '', '', '', '', '', _cell(key), '', '',
                                  status if value is None else 'Not an object', profile, user))
                continue
            tags = value.get('tag')
            tags = ', '.join(str(t) for t in tags) if isinstance(tags, list) else str(tags or '')
            saved, started = _ms_time(value.get('date')), _ms_time(value.get('sessionStartTime'))
            tabs = []
            windows = value.get('windows')
            for window_id, window in (windows.items() if isinstance(windows, dict) else ()):
                for tab in (window.values() if isinstance(window, dict) else ()):
                    if isinstance(tab, dict):
                        tabs.append((window_id, tab))
            if not tabs:
                data_list.append((saved, '', started, '', '', _cell(value.get('name')), _cell(tags), _cell(key),
                                  '', '', status, profile, user))
            for window_id, tab in tabs:
                data_list.append((saved, _ms_time(tab.get('lastAccessed')), started, _cell(tab.get('title')),
                                  _cell(tab.get('url')), _cell(value.get('name')), _cell(tags), _cell(key),
                                  _cell(_whole(window_id)), _cell(_whole(tab.get('id'))), status, profile, user))
    data_headers = (('Session Saved', 'datetime'), ('Tab Last Accessed', 'datetime'),
                    ('Browser Session Start', 'datetime'), 'Tab Title', 'Tab URL', 'Session Name', 'Tags',
                    'Session ID', 'Window ID', 'Tab ID', 'Decode Status', 'Profile', 'User')
    return data_headers, data_list, sources


def _storage_local(context, label, addon_id, key_name):
    """([(value, status, profile, user)] for one storage.local key, one per store holding it), sources."""
    stores, sources = _stores(context, label, addon_id, _STORAGE_LOCAL[0])
    out = []
    for records, profile, user in stores:
        for store, key, value, status in records:
            if store == _STORAGE_LOCAL[1] and key == key_name:
                out.append((value, status, profile, user))
    return out, sources


@artifact_processor
def firefoxObsidianClipperHistory(context):
    label = 'Obsidian Web Clipper History (Firefox)'
    data_list = []
    found, sources = _storage_local(context, label, _OBSIDIAN_CLIPPER, 'history')
    for value, status, profile, user in found:
        if not isinstance(value, list):
            if value is not None:
                logfunc(f'{label}: history is not a list')
            data_list.append(('', '', '', '', '', '', status if value is None else 'Not a list', profile, user))
            continue
        for entry in value:
            if not isinstance(entry, dict):
                continue
            stored_time = entry.get('datetime', '')
            time = _iso_time(stored_time)
            if stored_time and time == '':
                logfunc(f'{label}: history datetime {stored_time!r} does not parse')
            data_list.append((time, _cell(entry.get('action')), _cell(entry.get('title')), _cell(entry.get('url')),
                              _cell(entry.get('vault')), _cell(entry.get('path')), status, profile, user))
    data_headers = (('Time', 'datetime'), 'Action (as stored)', 'Title', 'URL', 'Vault', 'Path', 'Decode Status',
                    'Profile', 'User')
    return data_headers, data_list, sources


@artifact_processor
def firefoxObsidianClipperHighlights(context):
    label = 'Obsidian Web Clipper Highlights (Firefox)'
    data_list = []
    found, sources = _storage_local(context, label, _OBSIDIAN_CLIPPER, 'highlights')
    for value, status, profile, user in found:
        if not isinstance(value, dict):
            if value is not None:
                logfunc(f'{label}: highlights is not an object')
            data_list.append(('', '', '', '', '', '', status if value is None else 'Not an object', profile, user))
            continue
        for page_url, page in value.items():
            page_items = page.get('highlights') if isinstance(page, dict) else None
            if not isinstance(page_items, list):
                logfunc(f'{label}: highlights page {page_url!r} has no list of highlights')
                continue
            for item in page_items:
                if not isinstance(item, dict):
                    continue
                match = _HIGHLIGHT_TIME.fullmatch(str(item.get('id', '')))
                created = _ms_time(int(match.group(1))) if match else ''
                notes = item.get('notes')
                notes = ' | '.join(str(n) for n in notes) if isinstance(notes, list) else str(notes or '')
                data_list.append((created, _cell(page.get('url', page_url)), _cell(page.get('title')),
                                  _cell(item.get('content')), _cell(notes), _cell(item.get('id')), status,
                                  profile, user))
    data_headers = (('Created', 'datetime'), 'Page URL', 'Page Title', 'Highlighted Content (as stored)',
                    'Notes', 'Highlight ID', 'Decode Status', 'Profile', 'User')
    return data_headers, data_list, sources
