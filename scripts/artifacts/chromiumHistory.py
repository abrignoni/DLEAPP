__artifacts_v2__ = {
    "chromiumWebVisits": {
        "name": "Chromium Web Visits",
        "description": "Rows of the visits table from the History databases of Google Chrome, Microsoft "
                       "Edge, Brave, Vivaldi, Opera and Chromium profiles, with the URL and title from "
                       "each visit's urls row, the transition and the visit source.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-12-03",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the visits table of each History database in a Chromium-based browser profile and "
                 "joins each visit to its urls row for the URL and title; one row per visits row. Every "
                 "visit on the tested images had a urls row. Browser, Profile and User come from the path: "
                 "the browser from the user data folder, the profile from the folder inside it, and the "
                 "user from the home folder that holds it; Source File names the file each row "
                 "came from, since Browser, Profile and User do not separate two copies of one "
                 "profile, which a logical extraction can hold under Users/ and "
                 "System/Volumes/Data/Users/. A profile under User "
                 "Data/Snapshots/<version>/ is reported with that path as its Profile, so a snapshot copy "
                 "is not merged with the live profile; no registered image carries one, and that branch "
                 "was exercised on a constructed tree only. Visit Time is visits.visit_time, microseconds "
                 "since 1601-01-01 UTC. Current Chromium binds it with Statement::BindTime "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/visit_database.cc#L394), "
                 "which stores what Statement::TimeToSqlValue returns "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/sql/statement.cc#L300-L316), "
                 "ToDeltaSinceWindowsEpoch().InMicroseconds() "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/sql/statement.cc#L42-L44); "
                 "the Chrome 65 release wrote base::Time::ToInternalValue for it "
                 "(https://github.com/chromium/chromium/blob/abb5172872b726072a64dfabaf45894c6ecf7369/components/history/core/browser/visit_database.cc#L157), "
                 "which base/time/time.h describes as microseconds since the Windows epoch, 1601-01-01 UTC "
                 "(https://github.com/chromium/chromium/blob/abb5172872b726072a64dfabaf45894c6ecf7369/base/time/time.h#L5-L7). "
                 "Transition is the core type in the low byte of visits.transition and Transition "
                 "Qualifiers names the qualifier bits set above it, using the values in "
                 "page_transition_types.h "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/ui/base/page_transition_types.h#L30-L112 "
                 "and "
                 "https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/ui/base/page_transition_types.h#L119-L155); "
                 "any other set bit is shown as other bits in hex, and none was set on the tested images. "
                 "Visit Source is read from the visit_source table: Chromium writes a row there only for a "
                 "visit whose source is not browsed "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/visit_database.cc#L420-L423) "
                 "and reads a missing row as browsed (same file, lines 612 and 613), so a visit with no "
                 "row is shown as BROWSED (no visit_source row); a stored value is shown with its name "
                 "from history_types.h "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/history_types.h#L50-L59). "
                 "Chromium 139.0.7258.154 named 0 to 5 "
                 "(https://github.com/chromium/chromium/blob/9e0d6b2b47ffb17007b713429c9a302f9e43847f/components/history/core/browser/history_types.h#L49-L56) "
                 "and 140.0.7339.0 names 6, ACTOR, and 7, OS_MIGRATION_IMPORTED, as well "
                 "(https://github.com/chromium/chromium/blob/6f88d301153935f5ea3ad43fbbb4096ddfe25685/components/history/core/browser/history_types.h#L49-L58); "
                 "the build that first named them was not identified. A 6 or 7 written by a build from "
                 "before those names existed has no Chromium name and is still shown with these. "
                 "Visit Source was SYNCED (0) on 4 of the 2293 rows of lonewolf_win10 and IE_IMPORTED (4) "
                 "on 12 of the 42 Microsoft Edge rows of pc_mus_001_win11. The names are Chromium's; "
                 "Microsoft Edge's own source was not examined, so their meaning in Edge was not "
                 "confirmed. "
                 "Visit Duration (seconds) is visits.visit_duration, written in microseconds "
                 "(visit_database.cc line 399, "
                 "https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/sql/statement.cc#L331) "
                 "and divided by one million here; history_types.h describes it as the time from opening "
                 "to closing the visit including inactive time "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/history_types.h#L134-L138). "
                 "It was 0 on 827 of the 1099 rows of pc_mus_001_win11 and 2101 of the 2293 rows of "
                 "lonewolf_win10. Referring URL is the URL of the visit named in visits.from_visit, which "
                 "history_types.h describes as the redirecting or referring page's visit "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/history_types.h#L114-L117); "
                 "it is blank where from_visit is 0 or names no visits row, and it was blank on 597 of the "
                 "1099 rows of pc_mus_001_win11 and 1398 of the 2293 rows of lonewolf_win10. A database "
                 "left with a rollback journal that SQLite treats as hot cannot be opened read only, "
                 "because replaying the journal writes to the database; such a database is read as found, "
                 "with the journal ignored, and the run log says so. The lonewolf_win10 Chrome History is "
                 "one: read that way it passes SQLite's integrity_check, while rolling its journal back on "
                 "a scratch copy left the copy malformed. Browser, Profile and User each held one value on "
                 "every row of lonewolf_win10, which carries one Chrome profile in one home folder, and "
                 "User held one value on every row of pc_mus_001_win11, whose Chrome and Edge profiles sit "
                 "in one home folder. Tested: Chrome 108.0.5359.125 (profiles Default and Profile 2; the "
                 "System Profile and Guest Profile History databases held no visits, URLs, downloads or "
                 "search terms) and Microsoft Edge 108.0.1462.54 (profile Default) on pc_mus_001_win11, "
                 "and Chrome 65.0.3325.181 (profile Default) on lonewolf_win10. No member of "
                 "af_case2_win10, szechuan_win10 or dleapp_macos_bigsur matched any of the declared paths. The user data "
                 "folders read are those of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi and "
                 "Opera (and Opera GX, Windows only) on Windows, macOS and Linux, and a store directly inside an Opera user "
                 "data folder is reported with that folder as its Profile. Only the Windows "
                 "Google Chrome and Microsoft "
                 "Edge folders and the Linux Chromium snap and Flatpak folders were exercised by a registered "
                 "image, the last two by ubuntu2604_arm64_chromium; a constructed tree exercised the "
                 "Brave macOS, Vivaldi Linux and Opera Windows folders, the last with its profile kept "
                 "directly in the user data folder, and the remaining folders were exercised by "
                 "neither. "
                 "When a logical extraction holds a profile under Users/ and under "
                 "System/Volumes/Data/Users/, a store whose second copy is byte-identical, "
                 "with any -journal or -wal beside it, is read once and counted in the run "
                 "log, and copies that differ are both read. The macOS Google Chrome "
                 "folder was also exercised, on the public MacBook Pro logical extraction "
                 "(macOS 15.4, corpus key mvs2026_macbookpro_macos15), where each store was "
                 "byte-identical under the two paths. "
                 "Not "
                 "read: other Chrome channels (Beta, Dev, Canary), extension storage partitions under a "
                 "profile's Storage folder, and WebView2 or Electron app profiles such as EBWebView "
                 "folders, which share the layout but sit in other applications' folders. Also "
                 "not read here: the Archived History database of older Chrome releases, which the "
                 "Chromium Archived Visits artifact reads; Chromium's "
                 "history_backend.cc notes that it no longer maintains an archived database as "
                 "of M37 "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/history_backend.cc#L1577). "
                 "Chromium source is cited at "
                 "commit 33f34ef179f55596f6c2fc8a55878b7ccf6276e4 and, for the Chrome 65 release, at "
                 "abb5172872b726072a64dfabaf45894c6ecf7369, the 65.0.3325.181 tag."
                 " Chromium installed as a snap keeps its user data folder in snap/chromium/common/chromium in the "
                 "home folder, because Chromium keeps it in a chromium folder inside CHROME_CONFIG_HOME, else "
                 "XDG_CONFIG_HOME, else .config "
                 "(Reference: Chromium, 'chrome_paths_linux.cc', "
                 "https://github.com/chromium/chromium/blob/73934a44f61e6b3878d1943064c141a5a820f5f7/chrome/common/chrome_paths_linux.cc#L62-L101) "
                 "and the snap's snap.yaml sets CHROME_CONFIG_HOME to the snap's common folder (measured on "
                 "revision 3535); installed as a Flatpak from Flathub it keeps it in "
                 ".var/app/org.chromium.Chromium/config/chromium, because Flatpak sets XDG_CONFIG_HOME to the "
                 "config folder in the app's folder (Reference: flatpak 1.16.6, 'flatpak-context.c', "
                 "https://github.com/flatpak/flatpak/blob/e761a8885453c217a931281092a641ebbdd0a0c6/common/flatpak-context.c#L3168-L3175). "
                 "Both are read as Chromium, measured on ubuntu2604_arm64_chromium, whose snap (Chromium "
                 "153.0.8010.47) and Flatpak (Chromium 154.0.8037.57) each kept a Default profile there. Other "
                 "browsers' Flatpaks are not read. A profile in a .config folder that is not directly in a home "
                 "folder, such as a snap's snap/<name>/<revision>/.config, is matched by the .config paths and "
                 "read with User blank. On ubuntu2604_arm64_chromium Browser, "
                 "Profile and User each held one value, Chromium, Default and parallels, on every row."
                 " On ubuntu2604_arm64_chromium Transition Qualifiers held one value, CHAIN_START, CHAIN_END, "
                 "Visit Source one value, BROWSED (no visit_source row), and Visit Duration (seconds) one value, "
                 "0.0, on every row. Referring URL was blank on every row of ubuntu2604_arm64_chromium."
                 " The folder webbrowser/chrome, which an LG webOS TV keeps on the volume it mounts at"
                 " /mnt/lg/cmn_data, is read as the user data folder of a browser named webOS webbrowser (field"
                 " mapped from a private sample); which app writes it is not established, and User is blank for it,"
                 " since it sits in no home folder."
                 " Opera GX is read from its Windows user data folder, AppData/Roaming/Opera Software/Opera GX Stable; on the known data windows11_arm_operagx_360se_known_20261107 (Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 on Windows 11, each opened three local test pages) this artifact gave 8 rows for Opera GX. 360 Safe Browser writes files named 360History and 360Bookmarks, which on the known data are not SQLite or JSON (360History is high-entropy bytes, 360Bookmarks base64 text decoding to high-entropy bytes), and this artifact does not read them.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/History*',
            '*/Library/Application Support/Google/Chrome/*/History*',
            '*/.config/google-chrome/*/History*',
            '*/AppData/Local/Chromium/User Data/*/History*',
            '*/Library/Application Support/Chromium/*/History*',
            '*/.config/chromium/*/History*',
            '*/snap/chromium/common/chromium/*/History*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/History*',
            '*/webbrowser/chrome/*/History*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/History*',
            '*/Library/Application Support/Microsoft Edge/*/History*',
            '*/.config/microsoft-edge/*/History*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/History*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/History*',
            '*/.config/BraveSoftware/Brave-Browser/*/History*',
            '*/AppData/Local/Vivaldi/User Data/*/History*',
            '*/Library/Application Support/Vivaldi/*/History*',
            '*/.config/vivaldi/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/History*',
            '*/Library/Application Support/com.operasoftware.Opera/*/History*',
            '*/.config/opera/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/History*',
            '*/Library/Application Support/com.operasoftware.Opera/History*',
            '*/.config/opera/History*',
        ),
        "output_types": "standard",
        "artifact_icon": "globe",
        "sample_data": {
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 1099 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 2293 rows",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (no member matches the declared paths)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "ubuntu2604_arm64_chromium": "Ubuntu 26.04 LTS aarch64, Chromium 153.0.8010.47 (snap) and 154.0.8037.57 (Flatpak) | 4 rows",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 8 rows",
        },
    },
    "chromiumUrls": {
        "name": "Chromium URLs",
        "description": "Rows of the urls table from the History databases of Google Chrome, Microsoft "
                       "Edge, Brave, Vivaldi, Opera and Chromium profiles, with each URL's last visit "
                       "time, visit count and typed count as stored.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-09-27",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the urls table of each History database in a Chromium-based browser profile; one "
                 "row per urls row. On the tested images every urls row had at least one visits row, so "
                 "this artifact names no URL that Chromium Web Visits does not. Browser, Profile and User "
                 "come from the path: the browser from the user data folder, the profile from the folder "
                 "inside it, and the user from the home folder that holds it; Source File names "
                 "the file each row came from, since Browser, Profile and User do not separate two"
                 " copies of one profile, which a logical extraction can hold under Users/ and "
                 "System/Volumes/Data/Users/. A profile under "
                 "User Data/Snapshots/<version>/ is reported with that path as its Profile, so a snapshot "
                 "copy is not merged with the live profile; no registered image carries one, and that "
                 "branch was exercised on a constructed tree only. Last Visit Time is "
                 "urls.last_visit_time, microseconds since 1601-01-01 UTC. Current Chromium binds it with "
                 "Statement::BindTime "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/url_database.cc#L217), "
                 "which stores what Statement::TimeToSqlValue returns "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/sql/statement.cc#L300-L316), "
                 "ToDeltaSinceWindowsEpoch().InMicroseconds() "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/sql/statement.cc#L42-L44); "
                 "the Chrome 65 release wrote base::Time::ToInternalValue for it "
                 "(https://github.com/chromium/chromium/blob/abb5172872b726072a64dfabaf45894c6ecf7369/components/history/core/browser/url_database.cc#L112), "
                 "which base/time/time.h describes as microseconds since the Windows epoch, 1601-01-01 UTC "
                 "(https://github.com/chromium/chromium/blob/abb5172872b726072a64dfabaf45894c6ecf7369/base/time/time.h#L5-L7). "
                 "Visit Count and Typed Count are urls.visit_count and urls.typed_count as stored. "
                 "Chromium's url_row.h says the visit count will often, but not always, match the URL's "
                 "entries in the visits table because some transitions are not counted, and that the typed "
                 "count should match the number of TYPED transitions but can be out of sync with the "
                 "visits table "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/url_row.h#L70-L81). "
                 "Hidden is the urls.hidden flag as stored; url_row.h says the flag is usually for "
                 "subframes "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/url_row.h#L135-L137). "
                 "It was Yes on 3 of the 646 rows of pc_mus_001_win11 and 21 of the 737 rows of "
                 "lonewolf_win10. A database left with a rollback journal that SQLite treats as hot cannot "
                 "be opened read only, because replaying the journal writes to the database; such a "
                 "database is read as found, with the journal ignored, and the run log says so. The "
                 "lonewolf_win10 Chrome History is one: read that way it passes SQLite's integrity_check, "
                 "while rolling its journal back on a scratch copy left the copy malformed. Browser, "
                 "Profile and User each held one value on every row of lonewolf_win10, which carries one "
                 "Chrome profile in one home folder, and User held one value on every row of "
                 "pc_mus_001_win11, whose Chrome and Edge profiles sit in one home folder. Tested: Chrome "
                 "108.0.5359.125 (profiles Default and Profile 2; the System Profile and Guest Profile "
                 "History databases held no visits, URLs, downloads or search terms) and Microsoft Edge "
                 "108.0.1462.54 (profile Default) on pc_mus_001_win11, and Chrome 65.0.3325.181 (profile "
                 "Default) on lonewolf_win10. No member of af_case2_win10, szechuan_win10 or dleapp_macos_bigsur matched "
                 "any of the declared paths. The user data folders read are those of Google Chrome, "
                 "Chromium, Microsoft Edge, Brave, Vivaldi and Opera (and Opera GX, Windows only) on Windows, macOS and "
                 "Linux, and a store directly inside an Opera user data folder is reported with "
                 "that folder as its Profile. "
                 "Only the Windows Google Chrome and Microsoft Edge folders and the Linux Chromium snap and "
                 "Flatpak folders were exercised by a registered image, the last two by ubuntu2604_arm64_chromium; "
                 "a constructed tree exercised the Brave macOS, Vivaldi Linux and Opera Windows "
                 "folders, the last with its profile kept directly in the user data folder, and "
                 "the remaining folders were exercised by neither. "
                 "When a logical extraction holds a profile under Users/ and under "
                 "System/Volumes/Data/Users/, a store whose second copy is byte-identical, "
                 "with any -journal or -wal beside it, is read once and counted in the run "
                 "log, and copies that differ are both read. The macOS Google Chrome "
                 "folder was also exercised, on the public MacBook Pro logical extraction "
                 "(macOS 15.4, corpus key mvs2026_macbookpro_macos15), where each store was "
                 "byte-identical under the two paths. "
                 "Not read: other Chrome channels (Beta, Dev, "
                 "Canary), extension storage partitions under a profile's Storage folder, and WebView2 or "
                 "Electron app profiles such as EBWebView folders, which share the layout but sit in other "
                 "applications' folders. Chromium source is cited at commit "
                 "33f34ef179f55596f6c2fc8a55878b7ccf6276e4 and, for the Chrome 65 release, at "
                 "abb5172872b726072a64dfabaf45894c6ecf7369, the 65.0.3325.181 tag."
                 " Chromium installed as a snap keeps its user data folder in snap/chromium/common/chromium in the "
                 "home folder, because Chromium keeps it in a chromium folder inside CHROME_CONFIG_HOME, else "
                 "XDG_CONFIG_HOME, else .config "
                 "(Reference: Chromium, 'chrome_paths_linux.cc', "
                 "https://github.com/chromium/chromium/blob/73934a44f61e6b3878d1943064c141a5a820f5f7/chrome/common/chrome_paths_linux.cc#L62-L101) "
                 "and the snap's snap.yaml sets CHROME_CONFIG_HOME to the snap's common folder (measured on "
                 "revision 3535); installed as a Flatpak from Flathub it keeps it in "
                 ".var/app/org.chromium.Chromium/config/chromium, because Flatpak sets XDG_CONFIG_HOME to the "
                 "config folder in the app's folder (Reference: flatpak 1.16.6, 'flatpak-context.c', "
                 "https://github.com/flatpak/flatpak/blob/e761a8885453c217a931281092a641ebbdd0a0c6/common/flatpak-context.c#L3168-L3175). "
                 "Both are read as Chromium, measured on ubuntu2604_arm64_chromium, whose snap (Chromium "
                 "153.0.8010.47) and Flatpak (Chromium 154.0.8037.57) each kept a Default profile there. Other "
                 "browsers' Flatpaks are not read. A profile in a .config folder that is not directly in a home "
                 "folder, such as a snap's snap/<name>/<revision>/.config, is matched by the .config paths and "
                 "read with User blank. On ubuntu2604_arm64_chromium Browser, "
                 "Profile and User each held one value, Chromium, Default and parallels, on every row."
                 " On ubuntu2604_arm64_chromium Visit Count held one value, 1, and Hidden one value, No, on every "
                 "row."
                 " The folder webbrowser/chrome, which an LG webOS TV keeps on the volume it mounts at"
                 " /mnt/lg/cmn_data, is read as the user data folder of a browser named webOS webbrowser (field"
                 " mapped from a private sample); which app writes it is not established, and User is blank for it,"
                 " since it sits in no home folder."
                 " Opera GX is read from its Windows user data folder, AppData/Roaming/Opera Software/Opera GX Stable; on the known data windows11_arm_operagx_360se_known_20261107 (Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 on Windows 11, each opened three local test pages) this artifact gave 4 rows for Opera GX. 360 Safe Browser writes files named 360History and 360Bookmarks, which on the known data are not SQLite or JSON (360History is high-entropy bytes, 360Bookmarks base64 text decoding to high-entropy bytes), and this artifact does not read them.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/History*',
            '*/Library/Application Support/Google/Chrome/*/History*',
            '*/.config/google-chrome/*/History*',
            '*/AppData/Local/Chromium/User Data/*/History*',
            '*/Library/Application Support/Chromium/*/History*',
            '*/.config/chromium/*/History*',
            '*/snap/chromium/common/chromium/*/History*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/History*',
            '*/webbrowser/chrome/*/History*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/History*',
            '*/Library/Application Support/Microsoft Edge/*/History*',
            '*/.config/microsoft-edge/*/History*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/History*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/History*',
            '*/.config/BraveSoftware/Brave-Browser/*/History*',
            '*/AppData/Local/Vivaldi/User Data/*/History*',
            '*/Library/Application Support/Vivaldi/*/History*',
            '*/.config/vivaldi/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/History*',
            '*/Library/Application Support/com.operasoftware.Opera/*/History*',
            '*/.config/opera/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/History*',
            '*/Library/Application Support/com.operasoftware.Opera/History*',
            '*/.config/opera/History*',
        ),
        "output_types": "standard",
        "artifact_icon": "link",
        "sample_data": {
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 646 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 737 rows",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (no member matches the declared paths)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "ubuntu2604_arm64_chromium": "Ubuntu 26.04 LTS aarch64, Chromium 153.0.8010.47 (snap) and 154.0.8037.57 (Flatpak) | 4 rows",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 4 rows",
        },
    },
    "chromiumDownloads": {
        "name": "Chromium Downloads",
        "description": "Rows of the downloads table from the History databases of Google Chrome, "
                       "Microsoft Edge, Brave, Vivaldi, Opera and Chromium profiles, with the target "
                       "path, the URL chain, sizes and the stored state, danger type and interrupt "
                       "reason.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-10-31",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the downloads table of each History database in a Chromium-based browser profile, "
                 "with the URL chain from downloads_url_chains; one row per downloads row. Browser, "
                 "Profile and User come from the path: the browser from the user data folder, the profile "
                 "from the folder inside it, and the user from the home folder that holds it; "
                 "Source File names the file each row came from, since Browser, Profile and User "
                 "do not separate two copies of one profile, which a logical extraction can hold "
                 "under Users/ and System/Volumes/Data/Users/. A "
                 "profile under User Data/Snapshots/<version>/ is reported with that path as its Profile, "
                 "so a snapshot copy is not merged with the live profile; no registered image carries one, "
                 "and that branch was exercised on a constructed tree only. Start Time, End Time and Last "
                 "Access Time are downloads.start_time, end_time and last_access_time, microseconds since "
                 "1601-01-01 UTC. Current Chromium binds them with Statement::BindTime "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/download_database.cc#L689-L700), "
                 "which stores what Statement::TimeToSqlValue returns "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/sql/statement.cc#L300-L316), "
                 "ToDeltaSinceWindowsEpoch().InMicroseconds() "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/sql/statement.cc#L42-L44); "
                 "the Chrome 65 release wrote base::Time::ToInternalValue for the same columns "
                 "(https://github.com/chromium/chromium/blob/abb5172872b726072a64dfabaf45894c6ecf7369/components/history/core/browser/download_database.cc#L636-L648), "
                 "which base/time/time.h describes as microseconds since the Windows epoch, 1601-01-01 UTC "
                 "(https://github.com/chromium/chromium/blob/abb5172872b726072a64dfabaf45894c6ecf7369/base/time/time.h#L5-L7). "
                 "Chromium fills these columns from the download item's own fields "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/chrome/browser/download/download_history.cc#L144-L169), "
                 "and download_item.h describes the last access time as empty for a download never opened "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/download/public/common/download_item.h#L542-L544), "
                 "and on the tested images Last Access Time was filled on exactly the rows whose Opened is "
                 "Yes: 5 of 19 on pc_mus_001_win11 and 3 of 17 on lonewolf_win10. Final URL is the last "
                 "URL of the download's chain and Original URL the first, ordered by chain_index; "
                 "download_item.h names the tail of the chain as the URL the file is downloaded from and "
                 "the head as the URL first requested "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/download/public/common/download_item.h#L288-L306). "
                 "URL Chain Length is the number of chain rows. Tab URL is downloads.tab_url, described in "
                 "download_item.h as the top level frame's URL when the download was initiated (same file, "
                 "lines 316 and 317), and Referrer is downloads.referrer as stored. Target Path and "
                 "Current Path are target_path and current_path, which the schema comments call the final "
                 "and the current disk location "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/download_database.cc#L326-L327); "
                 "download_item.h describes the current file as possibly an intermediate one while the "
                 "download is in progress "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/download/public/common/download_item.h#L376-L393). "
                 "Target Path and Current Path were identical on every row, and Received Bytes and Total "
                 "Bytes were the same value on every row, of both pc_mus_001_win11 and lonewolf_win10, "
                 "where every download has State COMPLETE (1). State, Danger Type and Interrupt Reason "
                 "show the stored integer with its name from download_constants.h "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/download_constants.h#L15-L55) "
                 "and from download_interrupt_reasons.h line 17 and download_interrupt_reason_values.h "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/download/public/common/download_interrupt_reason_values.h#L16-L148). "
                 "State held one value, COMPLETE (1), and Interrupt Reason held one value, NONE (0), on "
                 "every row of the tested images; Danger Type was MAYBE_DANGEROUS_CONTENT (4) on 1 row of "
                 "pc_mus_001_win11 and 3 rows of lonewolf_win10 and NOT_DANGEROUS (0) on the rest. Not "
                 "reported: downloads.hash, which Chromium's schema comment calls the SHA-256 of the "
                 "contents "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/download_database.cc#L334), "
                 "was empty on every row of the tested images. A database left with a rollback journal "
                 "that SQLite treats as hot cannot be opened read only, because replaying the journal "
                 "writes to the database; such a database is read as found, with the journal ignored, and "
                 "the run log says so. The lonewolf_win10 Chrome History is one: read that way it passes "
                 "SQLite's integrity_check, while rolling its journal back on a scratch copy left the copy "
                 "malformed. Browser, Profile and User each held one value on every row of lonewolf_win10, "
                 "which carries one Chrome profile in one home folder, and User held one value on every "
                 "row of pc_mus_001_win11, whose Chrome and Edge profiles sit in one home folder. Tested: "
                 "Chrome 108.0.5359.125 (profiles Default and Profile 2; the System Profile and Guest "
                 "Profile History databases held no visits, URLs, downloads or search terms) and Microsoft "
                 "Edge 108.0.1462.54 (profile Default) on pc_mus_001_win11, and Chrome 65.0.3325.181 "
                 "(profile Default) on lonewolf_win10. No member of af_case2_win10, szechuan_win10 or dleapp_macos_bigsur "
                 "matched any of the declared paths. The user data folders read are those of Google "
                 "Chrome, Chromium, Microsoft Edge, Brave, Vivaldi and Opera (and Opera GX, Windows only) on Windows, macOS and Linux, "
                 "and a store directly inside an Opera user data folder is reported with that "
                 "folder as its Profile. Only the Windows Google Chrome and Microsoft Edge "
                 "folders and the Linux Chromium snap and Flatpak folders were exercised by a registered image, "
                 "the last two by ubuntu2604_arm64_chromium; a constructed tree exercised the Brave macOS, Vivaldi "
                 "Linux and Opera "
                 "Windows folders, the last with its profile kept directly in the user data "
                 "folder, and the remaining folders were exercised by neither. "
                 "When a logical extraction holds a profile under Users/ and under "
                 "System/Volumes/Data/Users/, a store whose second copy is byte-identical, "
                 "with any -journal or -wal beside it, is read once and counted in the run "
                 "log, and copies that differ are both read. The macOS Google Chrome "
                 "folder was also exercised, on the public MacBook Pro logical extraction "
                 "(macOS 15.4, corpus key mvs2026_macbookpro_macos15), where each store was "
                 "byte-identical under the two paths. "
                 "Not read: other Chrome channels (Beta, Dev, "
                 "Canary), extension storage partitions under a profile's Storage folder, and WebView2 or "
                 "Electron app profiles such as EBWebView folders, which share the layout but sit in other "
                 "applications' folders. Chromium source is cited at commit "
                 "33f34ef179f55596f6c2fc8a55878b7ccf6276e4 and, for the Chrome 65 release, at "
                 "abb5172872b726072a64dfabaf45894c6ecf7369, the 65.0.3325.181 tag."
                 " Chromium installed as a snap keeps its user data folder in snap/chromium/common/chromium in the "
                 "home folder, because Chromium keeps it in a chromium folder inside CHROME_CONFIG_HOME, else "
                 "XDG_CONFIG_HOME, else .config "
                 "(Reference: Chromium, 'chrome_paths_linux.cc', "
                 "https://github.com/chromium/chromium/blob/73934a44f61e6b3878d1943064c141a5a820f5f7/chrome/common/chrome_paths_linux.cc#L62-L101) "
                 "and the snap's snap.yaml sets CHROME_CONFIG_HOME to the snap's common folder (measured on "
                 "revision 3535); installed as a Flatpak from Flathub it keeps it in "
                 ".var/app/org.chromium.Chromium/config/chromium, because Flatpak sets XDG_CONFIG_HOME to the "
                 "config folder in the app's folder (Reference: flatpak 1.16.6, 'flatpak-context.c', "
                 "https://github.com/flatpak/flatpak/blob/e761a8885453c217a931281092a641ebbdd0a0c6/common/flatpak-context.c#L3168-L3175). "
                 "Both are read as Chromium, measured on ubuntu2604_arm64_chromium, whose snap (Chromium "
                 "153.0.8010.47) and Flatpak (Chromium 154.0.8037.57) each kept a Default profile there. Other "
                 "browsers' Flatpaks are not read. A profile in a .config folder that is not directly in a home "
                 "folder, such as a snap's snap/<name>/<revision>/.config, is matched by the .config paths and "
                 "read with User blank."
                 " The folder webbrowser/chrome, which an LG webOS TV keeps on the volume it mounts at"
                 " /mnt/lg/cmn_data, is read as the user data folder of a browser named webOS webbrowser (field"
                 " mapped from a private sample); which app writes it is not established, and User is blank for it,"
                 " since it sits in no home folder."
                 ' ETag (as stored) and Last-Modified (as stored) are downloads.etag and downloads.last_modified, which DownloadRow describes as the contents of the most recently seen ETag and Last-Modified headers (https://github.com/chromium/chromium/blob/030bb0851e6c8c0fdd53d2270d5ae905a9dbce07/components/history/core/browser/download_row.h#L82-L86). The history schema migration from version 27 to 28 adds both columns as NOT NULL with an empty default (https://github.com/chromium/chromium/blob/030bb0851e6c8c0fdd53d2270d5ae905a9dbce07/components/history/core/browser/history_database.cc#L847-L850; https://github.com/chromium/chromium/blob/030bb0851e6c8c0fdd53d2270d5ae905a9dbce07/components/history/core/browser/download_database.cc#L206-L208), so on a History database from before that migration both are blank because the columns do not exist (no registered image carries a database that old, so that path is not exercised), and a blank on a later database means the column holds an empty string. The values are reported as stored, read as UTF-8 text; nothing is parsed from them. On the tested images an ETag was filled on 16 of 19 rows on pc_mus_001_win11, 8 of 17 on lonewolf_win10, 1 of 2 on cfreds_leakage_win7 (History schema 29), 5 of 10 on hexordia_mvs2025_win11, 4 of 4 on ou_ransomware_server2022 and 1 of 1 on mvs2026_macbookpro_macos15, and Last-Modified on 17, 11, 2, 4, 4 and 1 of those rows.' " Opera GX is read from its Windows user data folder, AppData/Roaming/Opera Software/Opera GX Stable; on the known data windows11_arm_operagx_360se_known_20261107 (Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 on Windows 11, each opened three local test pages) this artifact gave 0 rows for Opera GX. 360 Safe Browser writes files named 360History and 360Bookmarks, which on the known data are not SQLite or JSON (360History is high-entropy bytes, 360Bookmarks base64 text decoding to high-entropy bytes), and this artifact does not read them.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/History*',
            '*/Library/Application Support/Google/Chrome/*/History*',
            '*/.config/google-chrome/*/History*',
            '*/AppData/Local/Chromium/User Data/*/History*',
            '*/Library/Application Support/Chromium/*/History*',
            '*/.config/chromium/*/History*',
            '*/snap/chromium/common/chromium/*/History*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/History*',
            '*/webbrowser/chrome/*/History*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/History*',
            '*/Library/Application Support/Microsoft Edge/*/History*',
            '*/.config/microsoft-edge/*/History*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/History*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/History*',
            '*/.config/BraveSoftware/Brave-Browser/*/History*',
            '*/AppData/Local/Vivaldi/User Data/*/History*',
            '*/Library/Application Support/Vivaldi/*/History*',
            '*/.config/vivaldi/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/History*',
            '*/Library/Application Support/com.operasoftware.Opera/*/History*',
            '*/.config/opera/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/History*',
            '*/Library/Application Support/com.operasoftware.Opera/History*',
            '*/.config/opera/History*',
        ),
        "output_types": "standard",
        "artifact_icon": "download",
        "sample_data": {
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 19 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 17 rows",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (no member matches the declared paths)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "ubuntu2604_arm64_chromium": "Ubuntu 26.04 LTS aarch64, Chromium 153.0.8010.47 (snap) and 154.0.8037.57 (Flatpak) | 0 rows (the matched files held nothing this artifact reports)",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601 | 2 rows",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100.2033 | 10 rows",
            "ou_ransomware_server2022": "Windows Server 2022 Standard build 20348.1850 | 4 rows",
            "mvs2026_macbookpro_macos15": "macOS 15.4 | 1 row",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 0 rows (the matched files held nothing this artifact reports)",
        },
    },
    "chromiumSearchTerms": {
        "name": "Chromium Search Terms",
        "description": "Rows of the keyword_search_terms table from the History databases of Google "
                       "Chrome, Microsoft Edge, Brave, Vivaldi, Opera and Chromium profiles, with the "
                       "search engine where the same profile's Web Data holds the stored keyword id.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-09-27",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the keyword_search_terms table of each History database in a Chromium-based "
                 "browser profile, joined to urls on url_id; one row per keyword_search_terms row. Search "
                 "Term is keyword_search_terms.term, described in keyword_search_term.h as the search term "
                 "that was used "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/keyword_search_term.h#L43-L45). "
                 "URL Last Visit Time is urls.last_visit_time of the search URL, microseconds since "
                 "1601-01-01 UTC, which current Chromium binds with Statement::BindTime "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/url_database.cc#L217, "
                 "https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/sql/statement.cc#L300-L316, "
                 "which stores what Statement::TimeToSqlValue returns, "
                 "ToDeltaSinceWindowsEpoch().InMicroseconds(), "
                 "https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/sql/statement.cc#L42-L44); "
                 "it is the last visit to that URL, not a time stored for the term, and URL Visit Count is "
                 "that URL's urls.visit_count. Search Engine and Search Engine Keyword are "
                 "keywords.short_name and keywords.keyword from the Web Data database of the same profile, "
                 "matched on keyword_id: keyword_id is a search engine (TemplateURL) id "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/history/core/browser/keyword_id.h#L16) "
                 "and keywords.id is the key of the keywords table "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/components/search_engines/keyword_table.cc#L256-L259). "
                 "Every row of the tested images matched a keywords row of its own profile: 62 of 62 on "
                 "pc_mus_001_win11 and 190 of 190 on lonewolf_win10. Both columns are blank where the "
                 "profile has no Web Data or no matching row; the located-at line lists the Web "
                 "Data of each profile whose History was read, where that Web Data's keywords "
                 "table was read. Browser, Profile and User come from the path: the "
                 "browser from the user data folder, the profile from the folder inside it, and the user "
                 "from the home folder that holds it; Source File names the file each row came "
                 "from, since Browser, Profile and User do not separate two copies of one profile,"
                 " which a logical extraction can hold under Users/ and "
                 "System/Volumes/Data/Users/. A profile under User "
                 "Data/Snapshots/<version>/ is reported with that path as its Profile, so a snapshot copy "
                 "is not merged with the live profile; no registered image carries one, and that branch "
                 "was exercised on a constructed tree only. A database left with a rollback journal that "
                 "SQLite treats as hot cannot be opened read only, because replaying the journal writes to "
                 "the database; such a database is read as found, with the journal ignored, and the run "
                 "log says so. The lonewolf_win10 Chrome History is one: read that way it passes SQLite's "
                 "integrity_check, while rolling its journal back on a scratch copy left the copy "
                 "malformed. Browser, Profile and User each held one value on every row of lonewolf_win10, "
                 "which carries one Chrome profile in one home folder, and User held one value on every "
                 "row of pc_mus_001_win11, whose Chrome and Edge profiles sit in one home folder. Tested: "
                 "Chrome 108.0.5359.125 (profiles Default and Profile 2; the System Profile and Guest "
                 "Profile History databases held no visits, URLs, downloads or search terms) and Microsoft "
                 "Edge 108.0.1462.54 (profile Default) on pc_mus_001_win11, and Chrome 65.0.3325.181 "
                 "(profile Default) on lonewolf_win10. No member of af_case2_win10, szechuan_win10 or dleapp_macos_bigsur "
                 "matched any of the declared paths. The user data folders read are those of Google "
                 "Chrome, Chromium, Microsoft Edge, Brave, Vivaldi and Opera (and Opera GX and 360 Safe Browser, Windows only) on Windows, macOS and Linux, "
                 "and a store directly inside an Opera user data folder is reported with that "
                 "folder as its Profile. Only the Windows Google Chrome and Microsoft Edge "
                 "folders and the Linux Chromium snap and Flatpak folders were exercised by a registered image, "
                 "the last two by ubuntu2604_arm64_chromium; a constructed tree exercised the Brave macOS, Vivaldi "
                 "Linux and Opera "
                 "Windows folders, the last with its profile kept directly in the user data "
                 "folder, and the remaining folders were exercised by neither. "
                 "When a logical extraction holds a profile under Users/ and under "
                 "System/Volumes/Data/Users/, a store whose second copy is byte-identical, "
                 "with any -journal or -wal beside it, is read once and counted in the run "
                 "log, and copies that differ are both read. The macOS Google Chrome "
                 "folder was also exercised, on the public MacBook Pro logical extraction "
                 "(macOS 15.4, corpus key mvs2026_macbookpro_macos15), where each store was "
                 "byte-identical under the two paths. "
                 "Not read: other Chrome channels (Beta, Dev, "
                 "Canary), extension storage partitions under a profile's Storage folder, and WebView2 or "
                 "Electron app profiles such as EBWebView folders, which share the layout but sit in other "
                 "applications' folders. Chromium source is cited at commit "
                 "33f34ef179f55596f6c2fc8a55878b7ccf6276e4 and, for the Chrome 65 release, at "
                 "abb5172872b726072a64dfabaf45894c6ecf7369, the 65.0.3325.181 tag."
                 " Chromium installed as a snap keeps its user data folder in snap/chromium/common/chromium in the "
                 "home folder, because Chromium keeps it in a chromium folder inside CHROME_CONFIG_HOME, else "
                 "XDG_CONFIG_HOME, else .config "
                 "(Reference: Chromium, 'chrome_paths_linux.cc', "
                 "https://github.com/chromium/chromium/blob/73934a44f61e6b3878d1943064c141a5a820f5f7/chrome/common/chrome_paths_linux.cc#L62-L101) "
                 "and the snap's snap.yaml sets CHROME_CONFIG_HOME to the snap's common folder (measured on "
                 "revision 3535); installed as a Flatpak from Flathub it keeps it in "
                 ".var/app/org.chromium.Chromium/config/chromium, because Flatpak sets XDG_CONFIG_HOME to the "
                 "config folder in the app's folder (Reference: flatpak 1.16.6, 'flatpak-context.c', "
                 "https://github.com/flatpak/flatpak/blob/e761a8885453c217a931281092a641ebbdd0a0c6/common/flatpak-context.c#L3168-L3175). "
                 "Both are read as Chromium, measured on ubuntu2604_arm64_chromium, whose snap (Chromium "
                 "153.0.8010.47) and Flatpak (Chromium 154.0.8037.57) each kept a Default profile there. Other "
                 "browsers' Flatpaks are not read. A profile in a .config folder that is not directly in a home "
                 "folder, such as a snap's snap/<name>/<revision>/.config, is matched by the .config paths and "
                 "read with User blank."
                 " The folder webbrowser/chrome, which an LG webOS TV keeps on the volume it mounts at"
                 " /mnt/lg/cmn_data, is read as the user data folder of a browser named webOS webbrowser (field"
                 " mapped from a private sample); which app writes it is not established, and User is blank for it,"
                 " since it sits in no home folder."
                 " Opera GX and 360 Safe Browser are read from their Windows user data folders, AppData/Roaming/Opera Software/Opera GX Stable and AppData/Roaming/360se6/User Data; on the known data windows11_arm_operagx_360se_known_20261107 (Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 on Windows 11, each opened three local test pages) this artifact gave 0 rows for Opera GX and 0 for 360 Safe Browser.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/History*',
            '*/Library/Application Support/Google/Chrome/*/History*',
            '*/.config/google-chrome/*/History*',
            '*/AppData/Local/Chromium/User Data/*/History*',
            '*/Library/Application Support/Chromium/*/History*',
            '*/.config/chromium/*/History*',
            '*/snap/chromium/common/chromium/*/History*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/History*',
            '*/webbrowser/chrome/*/History*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/History*',
            '*/Library/Application Support/Microsoft Edge/*/History*',
            '*/.config/microsoft-edge/*/History*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/History*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/History*',
            '*/.config/BraveSoftware/Brave-Browser/*/History*',
            '*/AppData/Local/Vivaldi/User Data/*/History*',
            '*/Library/Application Support/Vivaldi/*/History*',
            '*/.config/vivaldi/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/History*',
            '*/Library/Application Support/com.operasoftware.Opera/*/History*',
            '*/.config/opera/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/History*',
            '*/Library/Application Support/com.operasoftware.Opera/History*',
            '*/.config/opera/History*',
            '*/AppData/Local/Google/Chrome/User Data/*/Web Data*',
            '*/Library/Application Support/Google/Chrome/*/Web Data*',
            '*/.config/google-chrome/*/Web Data*',
            '*/AppData/Local/Chromium/User Data/*/Web Data*',
            '*/Library/Application Support/Chromium/*/Web Data*',
            '*/.config/chromium/*/Web Data*',
            '*/snap/chromium/common/chromium/*/Web Data*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Web Data*',
            '*/webbrowser/chrome/*/Web Data*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Web Data*',
            '*/Library/Application Support/Microsoft Edge/*/Web Data*',
            '*/.config/microsoft-edge/*/Web Data*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Web Data*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/Web Data*',
            '*/.config/BraveSoftware/Brave-Browser/*/Web Data*',
            '*/AppData/Local/Vivaldi/User Data/*/Web Data*',
            '*/Library/Application Support/Vivaldi/*/Web Data*',
            '*/.config/vivaldi/*/Web Data*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/Web Data*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/Web Data*',
            '*/AppData/Roaming/360se6/User Data/*/Web Data*',
            '*/Library/Application Support/com.operasoftware.Opera/*/Web Data*',
            '*/.config/opera/*/Web Data*',
            '*/AppData/Roaming/Opera Software/Opera Stable/Web Data*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/Web Data*',
            '*/AppData/Roaming/360se6/User Data/Web Data*',
            '*/Library/Application Support/com.operasoftware.Opera/Web Data*',
            '*/.config/opera/Web Data*',
        ),
        "output_types": "standard",
        "artifact_icon": "search",
        "sample_data": {
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 62 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 190 rows",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (no member matches the declared paths)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "ubuntu2604_arm64_chromium": "Ubuntu 26.04 LTS aarch64, Chromium 153.0.8010.47 (snap) and 154.0.8037.57 (Flatpak) | 0 rows (the matched files held nothing this artifact reports)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 0 rows (the matched files held nothing this artifact reports)",
        },
    },
    "chromiumVisitAnnotations": {
        "name": "Chromium Visit Annotations",
        "description": "One row per visit named in the content_annotations, context_annotations "
                       "or clusters_and_visits tables of Chromium-based History databases, with "
                       "the URL, search terms, foreground time, end reason, tab and the time "
                       "Chromium kept in the visit's task ID. These tables can keep visits whose "
                       "visits and urls rows are gone.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-04",
        "last_update_date": "2026-12-04",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads three tables of each History database that carry a visit ID, "
                 "content_annotations, context_annotations and clusters_and_visits "
                 "(CREATE TABLE statements in visit_annotations_database.cc lines 227 to 258, "
                 "https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/components/history/core/browser/visit_annotations_database.cc#L227-L258, "
                 "and 1559 to 1569), "
                 "and gives one row per visit ID found in any of them. Visit Time and a URL from the "
                 "urls table are added when the visits table still holds a row with that ID; Visits "
                 "Row Present says whether it does. "
                 "On john_whitaker_pc_ccleaner_unige2026, a Windows image acquired after cleaning tools "
                 "were run, per its publisher, the visits, urls, keyword_search_terms and segments tables of the Chrome "
                 "and Microsoft Edge History databases held no rows while these three tables still "
                 "named 71 and 11 visits, so all 82 rows there have Visits Row Present No and no "
                 "Visit Time. "
                 "URL is taken, in this order, from urls through the visits row, from "
                 "clusters_and_visits.normalized_url, or from content_annotations.search_normalized_url, "
                 "and URL Source names which one; it is blank when none holds one, which was the case "
                 "for 40 of the 82 rows of john_whitaker_pc_ccleaner_unige2026. Such a row still "
                 "carries the Visit ID, Tab ID and Task ID Time; Foreground Duration was present on "
                 "23 of the 40 and Seconds Since Last Visit to URL on 8. "
                 "Task ID Time is context_annotations.task_id read as microseconds since "
                 "1601-01-01 UTC. Chromium copies onto each visit the task ID of the navigation entry "
                 "the tab had last committed (history_tab_helper.cc lines 326 to 335, "
                 "https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/chrome/browser/history/history_tab_helper.cc#L326-L335), "
                 "and sets that ID once, when it is still -1, to the entry's timestamp since the "
                 "time origin in microseconds (task_tab_helper.cc lines 83 to 86, "
                 "https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/chrome/browser/complex_tasks/task_tab_helper.cc#L83-L86); "
                 "NavigationEntry::GetTimestamp is the time the entry last completed a local "
                 "navigation "
                 "(https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/content/public/browser/navigation_entry.h#L209-L220) "
                 "and base::Time counts microseconds from the Windows epoch, 1601 "
                 "(https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/base/time/time.h#L539). "
                 "It is the timestamp of the navigation entry when that entry was first given an ID. "
                 "It can be earlier than the visit's own time, and several visits can share one: the 82 rows of "
                 "john_whitaker_pc_ccleaner_unige2026 held 57 distinct values. On "
                 "pc_mus_001_win11, mvs2026_macbookpro_macos15 and ubuntu2604_arm64_chromium, whose "
                 "visits rows remain, Task ID Time was never later than Visit Time on any of the 895 "
                 "rows that have both; it was within one second of it on 477 and up to 10 days "
                 "earlier on the rest. A task_id of -1, the table's default, is shown blank; it was "
                 "-1 on all 8 rows of windows11_arm_operagx_360se_known_20261107 (Opera GX). It is "
                 "also blank for a visit with no context_annotations row, as on 20 of the 76 rows "
                 "of mvs2026_macbookpro_macos15. "
                 "Search Terms, Alternative Title and Password State are content_annotations columns; "
                 "Password State is named from url_row.h "
                 "(https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/components/history/core/browser/url_row.h#L240-L244). "
                 "Foreground Duration (seconds) is total_foreground_duration and Seconds Since Last "
                 "Visit to URL is duration_since_last_visit, both written in microseconds "
                 "(visit_annotations_database.cc lines 361 to 365 and sql/statement.cc, "
                 "https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/sql/statement.cc#L344-L360) "
                 "and divided by one million here. history_types.h records -1 second when either was "
                 "not recorded, and caps the time since the last visit at 30 days "
                 "(https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/components/history/core/browser/history_types.h#L1005-L1028); "
                 "a negative value is shown blank. Page End Reason is named from page_end_reason.h "
                 "(https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/components/page_load_metrics/common/page_end_reason.h#L17-L62); "
                 "0, END_NONE, is also the value history_types.h gives the field before it is set, so "
                 "it does not show the page ended without a reason. Response Code (as stored) is the "
                 "HTTP status of the navigation, or 0 when the navigation had no response headers "
                 "(history_tab_helper.cc lines 285 to 290). Tab ID and Window ID are Chromium session "
                 "IDs, shown as stored, and blank when -1. Cluster ID and Cluster Interaction State "
                 "come from clusters_and_visits, the state named from history_types.h lines 1086 to "
                 "1093; that table's key is the cluster and visit pair, so a visit in several "
                 "clusters lists each, separated by commas, with one state per cluster in the same order. Not shown: browser_type, root_task_id, parent_task_id, the context and content "
                 "flags, model scores, categories, entities, related_searches, page_topics_model_version, "
                 "has_url_keyed_image, url_for_deduping, url_for_display and page_language. "
                 "Profile and User each held one value on every row of "
                 "john_whitaker_pc_ccleaner_unige2026 and of mvs2026_macbookpro_macos15, whose "
                 "browsers each kept one Default profile in one home folder, and Alternative Title "
                 "was blank on every row of john_whitaker_pc_ccleaner_unige2026 while holding a "
                 "value on 21 of the 76 rows of mvs2026_macbookpro_macos15. "
                 "Browser, Profile, User and Source File are as in Chromium Web Visits, and the "
                 "browsers and folders read are the same, as is the reading of a database left with "
                 "a hot rollback journal. Chromium source is cited at commit "
                 "4481a926e7a0232eef1826357fedf6ea61f945f2.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/History*',
            '*/Library/Application Support/Google/Chrome/*/History*',
            '*/.config/google-chrome/*/History*',
            '*/AppData/Local/Chromium/User Data/*/History*',
            '*/Library/Application Support/Chromium/*/History*',
            '*/.config/chromium/*/History*',
            '*/snap/chromium/common/chromium/*/History*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/History*',
            '*/webbrowser/chrome/*/History*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/History*',
            '*/Library/Application Support/Microsoft Edge/*/History*',
            '*/.config/microsoft-edge/*/History*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/History*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/History*',
            '*/.config/BraveSoftware/Brave-Browser/*/History*',
            '*/AppData/Local/Vivaldi/User Data/*/History*',
            '*/Library/Application Support/Vivaldi/*/History*',
            '*/.config/vivaldi/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/History*',
            '*/Library/Application Support/com.operasoftware.Opera/*/History*',
            '*/.config/opera/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/History*',
            '*/Library/Application Support/com.operasoftware.Opera/History*',
            '*/.config/opera/History*',
        ),
        "output_types": "standard",
        "artifact_icon": "globe",
        "sample_data": {
            "john_whitaker_pc_ccleaner_unige2026": "Windows, Chrome and Microsoft Edge profiles, acquired after cleaning tools were run | 82 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 835 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (its Chrome 65 History has none of the three tables)",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (no member matches the declared paths)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "ubuntu2604_arm64_chromium": "Ubuntu 26.04 LTS aarch64, Chromium 153.0.8010.47 (snap) and 154.0.8037.57 (Flatpak) | 4 rows",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 8 rows",
            "mvs2026_macbookpro_macos15": "macOS 15.4 logical extraction | 76 rows",
        },
    },
    "chromiumVisitedLinks": {
        "name": "Chromium Link History (visited_links)",
        "description": "Rows of the visited_links table from Chromium-based History databases: "
                       "the top-level page a navigation to a URL started from, the origin that started the "
                       "navigation, and how many visits share that URL, page and origin. The rows "
                       "can remain where the visits and urls rows are gone.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-04",
        "last_update_date": "2026-12-04",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the visited_links table of each History database; one row per row. "
                 "While the kPopulateVisitedLinkDatabase feature is on (its default, "
                 "https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/components/history/core/browser/features.cc#L75), Chromium adds a "
                 "row, or adds one to its visit_count, for each visit it records outside an "
                 "ephemeral context with a valid top-level URL and frame URL (history_backend.cc lines 288 to 302 and 1458 to 1485, "
                 "https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/components/history/core/browser/history_backend.cc#L1458-L1485). "
                 "Top-Level URL is the page the tab showed before the navigation, or for a link "
                 "opened in a new tab the opener's URL, and Frame URL is the origin that started the "
                 "navigation, or the referrer when no origin was given "
                 "(history_tab_helper.cc lines 407 to 457, "
                 "https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/chrome/browser/history/history_tab_helper.cc#L407-L457). "
                 "URL ID is link_url_id, the ID of the link URL's row in the urls table "
                 "(visited_link_database.cc lines 16 to 26, "
                 "https://github.com/chromium/chromium/blob/4481a926e7a0232eef1826357fedf6ea61f945f2/components/history/core/browser/visited_link_database.cc#L16-L26), "
                 "and Link URL is that row's URL; it is blank when the urls table no longer holds "
                 "the row. On john_whitaker_pc_ccleaner_unige2026 the urls tables held no rows, so "
                 "Link URL is blank on all 47 rows, while Top-Level URL still names the pages "
                 "navigated from. Every Frame URL on that image and on mvs2026_macbookpro_macos15 "
                 "(47 and 45 rows) was an origin: a scheme and a host (an extension ID on 4 rows of the first) followed by a slash. The "
                 "History databases of pc_mus_001_win11 (Chrome 108 and Edge 108) have no "
                 "visited_links table, and those of ubuntu2604_arm64_chromium and "
                 "windows11_arm_operagx_360se_known_20261107 have one with no rows. Visit Count is the number of visits that share the link URL, Top-Level "
                 "URL and Frame URL. The table records no time. "
                 "Profile and User each held one value on every row of "
                 "john_whitaker_pc_ccleaner_unige2026 and of mvs2026_macbookpro_macos15. "
                 "Browser, Profile, User and Source File are as in Chromium Web Visits, and the "
                 "browsers and folders read are the same, as is the reading of a database left with "
                 "a hot rollback journal. Chromium source is cited at commit "
                 "4481a926e7a0232eef1826357fedf6ea61f945f2.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/History*',
            '*/Library/Application Support/Google/Chrome/*/History*',
            '*/.config/google-chrome/*/History*',
            '*/AppData/Local/Chromium/User Data/*/History*',
            '*/Library/Application Support/Chromium/*/History*',
            '*/.config/chromium/*/History*',
            '*/snap/chromium/common/chromium/*/History*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/History*',
            '*/webbrowser/chrome/*/History*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/History*',
            '*/Library/Application Support/Microsoft Edge/*/History*',
            '*/.config/microsoft-edge/*/History*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/History*',
            '*/Library/Application Support/BraveSoftware/Brave-Browser/*/History*',
            '*/.config/BraveSoftware/Brave-Browser/*/History*',
            '*/AppData/Local/Vivaldi/User Data/*/History*',
            '*/Library/Application Support/Vivaldi/*/History*',
            '*/.config/vivaldi/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/*/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/*/History*',
            '*/Library/Application Support/com.operasoftware.Opera/*/History*',
            '*/.config/opera/*/History*',
            '*/AppData/Roaming/Opera Software/Opera Stable/History*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/History*',
            '*/Library/Application Support/com.operasoftware.Opera/History*',
            '*/.config/opera/History*',
        ),
        "output_types": ['html', 'tsv', 'lava'],
        "artifact_icon": "link",
        "sample_data": {
            "john_whitaker_pc_ccleaner_unige2026": "Windows, Chrome and Microsoft Edge profiles, acquired after cleaning tools were run | 47 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 0 rows (its History databases have no visited_links table)",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (its History database has no visited_links table)",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (no member matches the declared paths)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "ubuntu2604_arm64_chromium": "Ubuntu 26.04 LTS aarch64, Chromium 153.0.8010.47 (snap) and 154.0.8037.57 (Flatpak) | 0 rows (the matched files held nothing this artifact reports)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 0 rows (the matched files held nothing this artifact reports)",
            "mvs2026_macbookpro_macos15": "macOS 15.4 logical extraction | 45 rows",
        },
    },
}

import sqlite3

from scripts.chromium.browser_profiles import (enum_label, open_store, page_transition,
                                               profile_stores, row_tail, select_list,
                                               table_columns, webkit_time)
from scripts.ilapfuncs import artifact_processor, logfunc

# components/history/core/browser/history_types.h, lines 50 to 59.
_VISIT_SOURCES = {
    0: 'SYNCED', 1: 'BROWSED', 2: 'EXTENSION', 3: 'FIREFOX_IMPORTED', 4: 'IE_IMPORTED',
    5: 'SAFARI_IMPORTED', 6: 'ACTOR', 7: 'OS_MIGRATION_IMPORTED',
}

# components/history/core/browser/download_constants.h, lines 15 to 55.
_DOWNLOAD_STATES = {0: 'IN_PROGRESS', 1: 'COMPLETE', 2: 'CANCELLED', 3: 'BUG_140687', 4: 'INTERRUPTED'}
_DANGER_TYPES = {
    0: 'NOT_DANGEROUS', 1: 'DANGEROUS_FILE', 2: 'DANGEROUS_URL', 3: 'DANGEROUS_CONTENT',
    4: 'MAYBE_DANGEROUS_CONTENT', 5: 'UNCOMMON_CONTENT', 6: 'USER_VALIDATED',
    7: 'DANGEROUS_HOST', 8: 'POTENTIALLY_UNWANTED', 9: 'ALLOWLISTED_BY_POLICY',
    10: 'ASYNC_SCANNING', 11: 'BLOCKED_PASSWORD_PROTECTED', 12: 'BLOCKED_TOO_LARGE',
    13: 'SENSITIVE_CONTENT_WARNING', 14: 'SENSITIVE_CONTENT_BLOCK', 15: 'DEEP_SCANNED_SAFE',
    16: 'DEEP_SCANNED_OPENED_DANGEROUS', 17: 'PROMPT_FOR_SCANNING',
    18: 'BLOCKED_UNSUPPORTED_FILETYPE', 19: 'DANGEROUS_ACCOUNT_COMPROMISE',
    20: 'DEEP_SCANNED_FAILED', 21: 'PROMPT_FOR_LOCAL_PASSWORD_SCANNING',
    22: 'ASYNC_LOCAL_PASSWORD_SCANNING', 23: 'BLOCKED_SCAN_FAILED', 24: 'FORCED_SAVE_TO_GDRIVE',
    25: 'FORCED_SAVE_TO_ONEDRIVE',
}
# components/download/public/common/download_interrupt_reasons.h, line 17 (NONE), and
# download_interrupt_reason_values.h, lines 16 to 148.
_INTERRUPT_REASONS = {
    0: 'NONE', 1: 'FILE_FAILED', 2: 'FILE_ACCESS_DENIED', 3: 'FILE_NO_SPACE',
    5: 'FILE_NAME_TOO_LONG', 6: 'FILE_TOO_LARGE', 7: 'FILE_VIRUS_INFECTED',
    10: 'FILE_TRANSIENT_ERROR', 11: 'FILE_BLOCKED', 12: 'FILE_SECURITY_CHECK_FAILED',
    13: 'FILE_TOO_SHORT', 14: 'FILE_HASH_MISMATCH', 15: 'FILE_SAME_AS_SOURCE',
    20: 'NETWORK_FAILED', 21: 'NETWORK_TIMEOUT', 22: 'NETWORK_DISCONNECTED',
    23: 'NETWORK_SERVER_DOWN', 24: 'NETWORK_INVALID_REQUEST', 30: 'SERVER_FAILED',
    31: 'SERVER_NO_RANGE', 32: 'SERVER_PRECONDITION', 33: 'SERVER_BAD_CONTENT',
    34: 'SERVER_UNAUTHORIZED', 35: 'SERVER_CERT_PROBLEM', 36: 'SERVER_FORBIDDEN',
    37: 'SERVER_UNREACHABLE', 38: 'SERVER_CONTENT_LENGTH_MISMATCH',
    39: 'SERVER_CROSS_ORIGIN_REDIRECT', 40: 'USER_CANCELED', 41: 'USER_SHUTDOWN', 50: 'CRASH',
    51: 'LOCAL_DOWNLOAD_BLOCKED',
}


def _yes_no(value):
    if value is None or value == '':
        return ''
    return 'Yes' if int(value) else 'No'


def _seconds(microseconds):
    if microseconds is None or microseconds == '':
        return ''
    return int(microseconds) / 1_000_000


@artifact_processor
def chromiumWebVisits(context):
    data_list = []
    sources = []
    for store in profile_stores(context, {'History'}, 'Chromium Web Visits'):
        db = open_store(store, 'Chromium Web Visits')
        if db is None:
            continue
        try:
            has_source = bool(table_columns(db, 'visit_source'))
            source_columns = 'visit_source.id, visit_source.source' if has_source else 'NULL, NULL'
            source_join = ('LEFT JOIN visit_source ON visit_source.id = visits.id'
                           if has_source else '')
            rows = db.execute(f'''
                SELECT visits.id, visits.visit_time, urls.url, urls.title, visits.transition,
                       {source_columns}, visits.visit_duration, referrer_urls.url
                FROM visits
                LEFT JOIN urls ON urls.id = visits.url
                {source_join}
                LEFT JOIN visits AS referrer
                       ON referrer.id = visits.from_visit AND visits.from_visit > 0
                LEFT JOIN urls AS referrer_urls ON referrer_urls.id = referrer.url
                ORDER BY visits.visit_time, visits.id''').fetchall()
        except sqlite3.Error as ex:
            logfunc(f'Chromium Web Visits: could not read {store.relative}: {ex}')
            continue
        finally:
            db.close()
        sources.append(store.path)
        for (visit_id, visit_time, url, title, transition, source_row, source, duration,
             referrer_url) in rows:
            core, qualifiers = page_transition(transition)
            if not has_source:
                visit_source = ''
            elif source_row is None:
                visit_source = 'BROWSED (no visit_source row)'
            else:
                visit_source = enum_label(_VISIT_SOURCES, source)
            data_list.append((webkit_time(visit_time), url, title, core, qualifiers,
                              visit_source, _seconds(duration), referrer_url or '',
                              visit_id) + row_tail(store))
    data_headers = (('Visit Time', 'datetime'), 'URL', 'Title', 'Transition',
                    'Transition Qualifiers', 'Visit Source', 'Visit Duration (seconds)',
                    'Referring URL', 'Visit ID', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def chromiumUrls(context):
    data_list = []
    sources = []
    for store in profile_stores(context, {'History'}, 'Chromium URLs'):
        db = open_store(store, 'Chromium URLs')
        if db is None:
            continue
        try:
            rows = db.execute('''
                SELECT last_visit_time, url, title, visit_count, typed_count, hidden, id
                FROM urls ORDER BY last_visit_time, id''').fetchall()
        except sqlite3.Error as ex:
            logfunc(f'Chromium URLs: could not read {store.relative}: {ex}')
            continue
        finally:
            db.close()
        sources.append(store.path)
        for last_visit, url, title, visit_count, typed_count, hidden, url_id in rows:
            data_list.append((webkit_time(last_visit), url, title, visit_count, typed_count,
                              _yes_no(hidden), url_id) + row_tail(store))
    data_headers = (('Last Visit Time', 'datetime'), 'URL', 'Title', 'Visit Count',
                    'Typed Count', 'Hidden', 'URL ID', 'Browser', 'Profile', 'User',
                    'Source File')
    return data_headers, data_list, '\n'.join(sources)


_DOWNLOAD_COLUMNS = ('id', 'start_time', 'end_time', 'last_access_time', 'target_path',
                     'current_path', 'tab_url', 'referrer', 'mime_type', 'received_bytes',
                     'total_bytes', 'state', 'danger_type', 'interrupt_reason', 'opened', 'etag',
                     'last_modified')


@artifact_processor
def chromiumDownloads(context):
    data_list = []
    sources = []
    for store in profile_stores(context, {'History'}, 'Chromium Downloads'):
        db = open_store(store, 'Chromium Downloads')
        if db is None:
            continue
        try:
            present = table_columns(db, 'downloads')
            if not present:
                continue
            rows = db.execute(f'SELECT {select_list(present, _DOWNLOAD_COLUMNS)} '
                              f'FROM downloads ORDER BY start_time, id').fetchall()
            chains = {}
            if table_columns(db, 'downloads_url_chains'):
                for download_id, _, url in db.execute(
                        'SELECT id, chain_index, url FROM downloads_url_chains '
                        'ORDER BY id, chain_index'):
                    chains.setdefault(download_id, []).append(url)
        except sqlite3.Error as ex:
            logfunc(f'Chromium Downloads: could not read {store.relative}: {ex}')
            continue
        finally:
            db.close()
        sources.append(store.path)
        for (download_id, start, end, last_access, target_path, current_path, tab_url,
             referrer, mime_type, received, total, state, danger, interrupt,
             opened, etag, last_modified) in rows:
            chain = chains.get(download_id, [])
            data_list.append((webkit_time(start), webkit_time(end), webkit_time(last_access),
                              target_path, current_path, chain[-1] if chain else '',
                              chain[0] if chain else '', len(chain), tab_url or '',
                              referrer or '', mime_type or '', received, total, etag or '',
                              last_modified or '',
                              enum_label(_DOWNLOAD_STATES, state),
                              enum_label(_DANGER_TYPES, danger),
                              enum_label(_INTERRUPT_REASONS, interrupt), _yes_no(opened),
                              download_id) + row_tail(store))
    data_headers = (('Start Time', 'datetime'), ('End Time', 'datetime'),
                    ('Last Access Time', 'datetime'), 'Target Path', 'Current Path',
                    'Final URL', 'Original URL', 'URL Chain Length', 'Tab URL', 'Referrer',
                    'MIME Type', 'Received Bytes', 'Total Bytes', 'ETag (as stored)',
                    'Last-Modified (as stored)', 'State', 'Danger Type',
                    'Interrupt Reason', 'Opened', 'Download ID', 'Browser', 'Profile', 'User',
                    'Source File')
    return data_headers, data_list, '\n'.join(sources)


def _search_engines(stores):
    """Keyword id to (short name, keyword) from each profile's Web Data, keyed by profile."""
    engines = {}
    read = {}
    for store in stores:
        db = open_store(store, 'Chromium Search Terms')
        if db is None:
            continue
        try:
            if table_columns(db, 'keywords'):
                engines[store.container] = {
                    row[0]: (row[1], row[2]) for row in
                    db.execute('SELECT id, short_name, keyword FROM keywords')}
                read[store.container] = store.path
        except sqlite3.Error as ex:
            logfunc(f'Chromium Search Terms: could not read {store.relative}: {ex}')
        finally:
            db.close()
    return engines, read


@artifact_processor
def chromiumSearchTerms(context):
    data_list = []
    sources = []
    engines, web_data = _search_engines(
        profile_stores(context, {'Web Data'}, 'Chromium Search Terms'))
    for store in profile_stores(context, {'History'}, 'Chromium Search Terms'):
        db = open_store(store, 'Chromium Search Terms')
        if db is None:
            continue
        try:
            if not table_columns(db, 'keyword_search_terms'):
                continue
            rows = db.execute('''
                SELECT urls.last_visit_time, keyword_search_terms.term,
                       keyword_search_terms.keyword_id, urls.url, urls.visit_count
                FROM keyword_search_terms
                LEFT JOIN urls ON urls.id = keyword_search_terms.url_id
                ORDER BY urls.last_visit_time, keyword_search_terms.url_id''').fetchall()
        except sqlite3.Error as ex:
            logfunc(f'Chromium Search Terms: could not read {store.relative}: {ex}')
            continue
        finally:
            db.close()
        sources.append(store.path)
        profile_engines = engines.get(store.container, {})
        if store.container in web_data:
            sources.append(web_data[store.container])
        for last_visit, term, keyword_id, url, visit_count in rows:
            short_name, keyword = profile_engines.get(keyword_id, ('', ''))
            data_list.append((webkit_time(last_visit), term, short_name, keyword, url or '',
                              visit_count, keyword_id) + row_tail(store))
    data_headers = (('URL Last Visit Time', 'datetime'), 'Search Term', 'Search Engine',
                    'Search Engine Keyword', 'Search URL', 'URL Visit Count', 'Keyword ID',
                    'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, '\n'.join(sources)


# components/history/core/browser/url_row.h, lines 240 to 244.
_PASSWORD_STATES = {0: 'kUnknown', 1: 'kNoPasswordField', 2: 'kHasPasswordField'}
# components/page_load_metrics/common/page_end_reason.h, lines 17 to 62.
_PAGE_END_REASONS = {
    0: 'END_NONE', 1: 'END_RELOAD', 2: 'END_FORWARD_BACK', 3: 'END_CLIENT_REDIRECT',
    4: 'END_NEW_NAVIGATION', 5: 'END_STOP', 6: 'END_CLOSE', 7: 'END_PROVISIONAL_LOAD_FAILED',
    8: 'END_RENDER_PROCESS_GONE', 9: 'END_OTHER', 10: 'END_HIDDEN',
    11: 'END_APP_ENTER_BACKGROUND',
}
# components/history/core/browser/history_types.h, lines 1086 to 1093.
_INTERACTION_STATES = {0: 'kDefault', 1: 'kHidden', 2: 'kDone'}

_CONTENT_COLUMNS = ('visit_id', 'search_terms', 'search_normalized_url', 'alternative_title',
                    'password_state')
_CONTEXT_COLUMNS = ('visit_id', 'task_id', 'total_foreground_duration',
                    'duration_since_last_visit', 'page_end_reason', 'response_code', 'tab_id',
                    'window_id')
_CLUSTER_VISIT_COLUMNS = ('visit_id', 'cluster_id', 'normalized_url', 'interaction_state')


def _recorded_seconds(microseconds):
    """A TimeDelta column in seconds, blank for Chromium's -1 second 'not recorded' value."""
    if microseconds is None or microseconds == '' or int(microseconds) < 0:
        return ''
    return int(microseconds) / 1_000_000


def _session_id(value):
    """A SessionID as stored, blank for the -1 the table defaults to."""
    if value is None or value == '' or int(value) == -1:
        return ''
    return value


def _rows_by_visit(db, table, wanted):
    present = table_columns(db, table)
    if 'visit_id' not in present:
        return {}
    return {row[0]: row[1:] for row in
            db.execute(f'SELECT {select_list(present, wanted)} FROM "{table}"')}


def _clusters_by_visit(db):
    """Visit ID to (cluster IDs, normalized URL, interaction states); a visit can be in several."""
    present = table_columns(db, 'clusters_and_visits')
    if 'visit_id' not in present:
        return {}
    clusters = {}
    for visit_id, cluster_id, normalized_url, interaction in db.execute(
            f'SELECT {select_list(present, _CLUSTER_VISIT_COLUMNS)} FROM clusters_and_visits '
            f'ORDER BY visit_id, cluster_id'):
        ids, url, states = clusters.setdefault(visit_id, ([], normalized_url, []))
        ids.append('' if cluster_id is None else str(cluster_id))
        states.append(enum_label(_INTERACTION_STATES, interaction))
        if not url and normalized_url:
            clusters[visit_id] = (ids, normalized_url, states)
    return {visit_id: (', '.join(ids), url, ', '.join(states))
            for visit_id, (ids, url, states) in clusters.items()}


def read_visit_annotations(db):
    """One row per visit ID in the three annotation tables, or None when none of them exists."""
    if not (table_columns(db, 'content_annotations') or table_columns(db, 'context_annotations')
            or table_columns(db, 'clusters_and_visits')):
        return None
    content = _rows_by_visit(db, 'content_annotations', _CONTENT_COLUMNS)
    context_rows = _rows_by_visit(db, 'context_annotations', _CONTEXT_COLUMNS)
    clustered = _clusters_by_visit(db)
    has_visits = bool(table_columns(db, 'visits'))
    visits = {}
    if has_visits:
        url_join = 'LEFT JOIN urls ON urls.id = visits.url' if table_columns(db, 'urls') else ''
        url_column = 'urls.url' if url_join else 'NULL'
        visits = {row[0]: row[1:] for row in db.execute(
            f'SELECT visits.id, visits.visit_time, {url_column} FROM visits {url_join}')}
    rows = []
    for visit_id in sorted(set(content) | set(context_rows) | set(clustered)):
        search_terms, search_url, alternative_title, password_state = content.get(
            visit_id, (None,) * 4)
        (task_id, foreground, since_last, end_reason, response_code, tab_id,
         window_id) = context_rows.get(visit_id, (None,) * 7)
        cluster_ids, normalized_url, interaction = clustered.get(visit_id, (None,) * 3)
        visit_row = visits.get(visit_id)
        visit_time, url = visit_row if visit_row else (None, None)
        if url:
            url_source = 'urls'
        elif normalized_url:
            url, url_source = normalized_url, 'clusters_and_visits.normalized_url'
        elif search_url:
            url, url_source = search_url, 'content_annotations.search_normalized_url'
        else:
            url, url_source = '', ''
        if has_visits:
            present = 'Yes' if visit_row else 'No'
        else:
            present = ''
        rows.append((webkit_time(visit_time), webkit_time(task_id), url, url_source,
                     search_terms or '', alternative_title or '',
                     enum_label(_PASSWORD_STATES, password_state),
                     _recorded_seconds(foreground), _recorded_seconds(since_last),
                     enum_label(_PAGE_END_REASONS, end_reason),
                     '' if response_code is None else response_code,
                     _session_id(tab_id), _session_id(window_id), cluster_ids or '',
                     interaction or '', present, visit_id))
    return rows


def read_visited_links(db):
    """The visited_links rows with the link URL where urls still holds it, or None."""
    if not table_columns(db, 'visited_links'):
        return None
    url_join = ('LEFT JOIN urls ON urls.id = visited_links.link_url_id'
                if table_columns(db, 'urls') else '')
    url_column = 'urls.url' if url_join else 'NULL'
    rows = db.execute(
        f'SELECT visited_links.id, visited_links.link_url_id, {url_column}, '
        f'visited_links.top_level_url, visited_links.frame_url, visited_links.visit_count '
        f'FROM visited_links {url_join} ORDER BY visited_links.id').fetchall()
    return [(url or '', top_level_url, frame_url, visit_count, link_url_id, row_id)
            for row_id, link_url_id, url, top_level_url, frame_url, visit_count in rows]


def _profile_rows(context, label, reader):
    data_list = []
    sources = []
    for store in profile_stores(context, {'History'}, label):
        db = open_store(store, label)
        if db is None:
            continue
        try:
            rows = reader(db)
        except sqlite3.Error as ex:
            logfunc(f'{label}: could not read {store.relative}: {ex}')
            continue
        finally:
            db.close()
        if rows is None:
            continue
        sources.append(store.path)
        data_list.extend(row + row_tail(store) for row in rows)
    return data_list, '\n'.join(sources)


@artifact_processor
def chromiumVisitAnnotations(context):
    data_list, sources = _profile_rows(context, 'Chromium Visit Annotations',
                                       read_visit_annotations)
    data_headers = (('Visit Time', 'datetime'), ('Task ID Time', 'datetime'), 'URL',
                    'URL Source', 'Search Terms', 'Alternative Title', 'Password State',
                    'Foreground Duration (seconds)', 'Seconds Since Last Visit to URL',
                    'Page End Reason', 'Response Code (as stored)', 'Tab ID', 'Window ID',
                    'Cluster ID', 'Cluster Interaction State', 'Visits Row Present',
                    'Visit ID', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, sources


@artifact_processor
def chromiumVisitedLinks(context):
    data_list, sources = _profile_rows(context, 'Chromium Link History', read_visited_links)
    data_headers = ('Link URL', 'Top-Level URL', 'Frame URL', 'Visit Count', 'URL ID',
                    'Visited Link ID', 'Browser', 'Profile', 'User', 'Source File')
    return data_headers, data_list, sources
