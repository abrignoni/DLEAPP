__artifacts_v2__ = {
    "chromiumExtensions": {
        "name": "Chromium Extensions",
        "description": "Extension entries that record an install location, other than the browser's own "
                       "components, from the extensions.settings and extensions.opsettings dictionaries in the "
                       "Preferences and Secure Preferences files of Chromium-based browser profiles (the "
                       "browsers are listed in the notes), with the stored manifest name and version, install "
                       "location, the path stored with the entry, install times, state, disable reasons and "
                       "the Developer Mode setting stored in the same file.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-12-06",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the extensions.settings dictionary "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/pref_names.h#L70-L72) "
                 "of each Chromium-based browser profile's Preferences and Secure Preferences files; one "
                 "row per file, dictionary and extension id, so an extension listed in both files has two rows, and "
                 "Preferences File names the file. On the Opera known data "
                 "(windows11_arm_operagx_360se_known_20261107 and windows11_arm_opera_360_cache_known_20261120), "
                 "Opera 140 and Opera GX 139 on Windows kept their entries in extensions.opsettings: in each of "
                 "their Secure Preferences files it held 29 entries, with the same location and manifest keys, "
                 "and extensions.settings was absent. No Opera source was found, so what extensions.opsettings "
                 "is for is not established, and the Chromium names shown for Location and Disable Reasons, and "
                 "the component filter below, are applied to its entries on the key names alone. That "
                 "dictionary is read for every browser, and its rows show (extensions.opsettings) after the "
                 "file name. An entry with no location is not reported. An entry "
                 "whose location is COMPONENT (5) or EXTERNAL_COMPONENT (10) is not reported either: the "
                 "source describes those as parts of the browser itself "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/common/mojom/manifest.mojom#L30-L32 "
                 "and "
                 "https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/common/mojom/manifest.mojom#L42-L45), "
                 "and the run log counts them per file. That left out 26 component entries on "
                 "pc_mus_001_win11 and 10 on lonewolf_win10, and 20 entries with no location in the "
                 "Microsoft Edge Secure Preferences of pc_mus_001_win11; on the Opera known data it left out 23 of the 29 "
                 "entries in each Opera GX Secure Preferences and 25 of 29 in the Opera one. Browser, Profile and User come "
                 "from the path: the browser from the user data folder, the profile from the folder inside "
                 "it, and the user from the home folder that holds it; Source File names the file "
                 "each row came from, since Browser, Profile and User do not separate two copies "
                 "of one profile, which a logical extraction can hold under Users/ and "
                 "System/Volumes/Data/Users/. A profile under User "
                 "Data/Snapshots/<version>/ is reported with that path as its Profile, so a snapshot copy "
                 "is not merged with the live profile; no registered image carries one, and that branch "
                 "was exercised on a constructed tree only. Name and Version are the name and version of "
                 "the manifest stored in the entry, which Chromium stores for every location other than "
                 "UNPACKED (4) and COMMAND_LINE (8) "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/extension_prefs.cc#L2402-L2408, "
                 "https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/common/manifest.h#L66-L69); "
                 "they are blank where the entry has no manifest. Location shows the stored "
                 "integer with its manifest.mojom name written in capitals with underscores, "
                 "kExternalPrefDownload as EXTERNAL_PREF_DOWNLOAD "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/common/mojom/manifest.mojom#L18-L46). "
                 "Install Time is install_time, which the Chrome 65 release wrote with "
                 "base::Time::ToInternalValue each time it populated the entry "
                 "(https://github.com/chromium/chromium/blob/abb5172872b726072a64dfabaf45894c6ecf7369/extensions/browser/extension_prefs.cc#L1813-L1824). "
                 "First Install Time and Last Update Time are first_install_time, kept from the first "
                 "write, and last_update_time, rewritten each time, as current Chromium writes them "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/extension_prefs.cc#L2354-L2361); "
                 "all three are microseconds since 1601-01-01 UTC, install_time through "
                 "base::Time::ToInternalValue, which base/time/time.h describes as microseconds "
                 "since the Windows epoch "
                 "(https://github.com/chromium/chromium/blob/abb5172872b726072a64dfabaf45894c6ecf7369/base/time/time.h#L5-L7). "
                 "The entries reported on pc_mus_001_win11 and lonewolf_win10 carry install_time only, so First "
                 "Install Time and Last Update Time are blank on every row of those images; the only entries on "
                 "ubuntu2604_arm64_chromium are component extensions, which are not reported. On the Windows 11 "
                 "known-data images windows11_arm_chrome_extensions_k1, k2, k3 (20261201) and k4 to k6 (20261206) and mvs2026_macbookpro_macos15 every row carries first_install_time and "
                 "last_update_time and no install_time, so Install Time is blank on every row there. State (as stored) is "
                 "the state key with its name "
                 "from the Chrome 65 extension.h "
                 "(https://github.com/chromium/chromium/blob/abb5172872b726072a64dfabaf45894c6ecf7369/extensions/common/extension.h#L50-L56). "
                 "Current Chromium lists state among the obsolete keys "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/extension_prefs.cc#L2700) "
                 "and removes those keys from every entry (same file, lines 2715 to 2724), so State is "
                 "blank where an entry no longer carries the key. Disable Reasons names each bit of the "
                 "stored disable_reasons, a number in the Chrome 65 release "
                 "(https://github.com/chromium/chromium/blob/abb5172872b726072a64dfabaf45894c6ecf7369/extensions/browser/extension_prefs.cc#L783-L788) "
                 "and a list in current Chromium "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/extension_prefs.cc#L2053-L2072), "
                 "from disable_reason.h "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/disable_reason.h#L26-L72). "
                 "Disable Reasons was blank on every row of pc_mus_001_win11; on lonewolf_win10 it was "
                 "EXTERNAL_EXTENSION (8192) on the one row whose State is DISABLED (0). From Web Store and "
                 "Installed By Default show from_webstore and was_installed_by_default as Yes or No, blank when the key "
                 "is absent. From Web "
                 "Store held one value, Yes, on every row of lonewolf_win10, and Preferences File held one "
                 "value, Secure Preferences, on every row of pc_mus_001_win11 and lonewolf_win10: their "
                 "Preferences files held no "
                 "extensions.settings entries. Browser, Profile and User each held one value on every row "
                 "of lonewolf_win10, which carries one Chrome profile in one home folder, and User held "
                 "one value on every row of pc_mus_001_win11, whose Chrome and Edge profiles sit in one "
                 "home folder. Tested: Chrome 108.0.5359.125 and Microsoft Edge 108.0.1462.54 on "
                 "pc_mus_001_win11, where Edge gave no row, Chrome 65.0.3325.181 on lonewolf_win10, and Chrome "
                 "157.0.8103.51, Opera 140.0.6074.36, Opera GX 139 and 360 Safe Browser 16.1.2000.64 on the Windows 11 "
                 "known data. The extension files under "
                 "a profile's Extensions folder are not read. No member of af_case2_win10, szechuan_win10 "
                 "or dleapp_macos_bigsur matched any of the declared paths. The user data folders read are "
                 "those of Google Chrome, Chromium, Microsoft Edge, Brave, Vivaldi and Opera (and Opera GX and 360 Safe Browser, Windows only) on Windows, "
                 "macOS and Linux, and a store directly inside an Opera user data folder is "
                 "reported with that folder as its Profile. Registered images exercised the Windows Google Chrome, "
                 "Microsoft Edge, Opera, Opera GX and 360 Safe Browser folders, the macOS Google Chrome folder and "
                 "the Linux Chromium snap and Flatpak folders, the last two by ubuntu2604_arm64_chromium; a "
                 "constructed tree exercised the Brave macOS, Vivaldi "
                 "Linux and Opera Windows folders, the last with its profile kept directly in the user "
                 "data folder, and the remaining folders were exercised by neither. "
                 "When a logical extraction holds a profile under Users/ and under "
                 "System/Volumes/Data/Users/, a store whose second copy is byte-identical "
                 "is read once and counted in the run log, and copies that differ are both "
                 "read. The macOS Google Chrome folder was also exercised, on the public "
                 "MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15"
                 "), where each store was byte-identical under the two paths. "
                 "Not read: other Chrome "
                 "channels (Beta, Dev, Canary), extension storage partitions under a profile's Storage "
                 "folder, and WebView2 or Electron app profiles such as EBWebView folders, which share the "
                 "layout but sit in other applications' folders. Secure Preferences.backup and Preferences.backup, "
                 "which Opera GX kept beside the live files on the Opera known data with a second copy of "
                 "extensions.opsettings, are staged and not read. Chromium source is cited at commit "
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
                 " Opera GX and 360 Safe Browser are read from their Windows user data folders, AppData/Roaming/Opera Software/Opera GX Stable and AppData/Roaming/360se6/User Data; on the known data windows11_arm_operagx_360se_known_20261107 (Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 on Windows 11, each opened three local test pages) this artifact gave 6 rows for Opera GX, all from extensions.opsettings, and 2 for 360 Safe Browser, and on windows11_arm_opera_360_cache_known_20261120 it gave 6 for Opera GX, 4 for Opera (Opera 140.0.6074.36) and none for 360 Safe Browser; before extensions.opsettings was read it gave no Opera or Opera GX rows on either image."
                 " Path (as stored) is the entry's path key, shown as written. Chromium writes it when it records an "
                 "extension's install information, relative to its extensions install directory when the folder is inside it and "
                 "as the full path otherwise "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/extensions/browser/extension_prefs.cc#L438-L452, "
                 "same file, lines 2398 to 2399); an entry loaded from a folder (UNPACKED (4), or COMMAND_LINE (8)) "
                 "caches no manifest, so Name and Version are blank on its row and the path is where this artifact "
                 "shows the folder it was loaded from. Developer Mode is extensions.ui.developer_mode "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/chrome/common/pref_names.h#L729-L732) "
                 "read from the same file as the row, as Yes or No, blank when the key is absent; on Google Chrome "
                 "157.0.8103.51 it was in Secure Preferences only (windows11_arm_chrome_extensions_k5_known_20261206 "
                 "and k6, where Developer Mode was switched on with chrome.developerPrivate.updateProfileConfiguration on the chrome://extensions page); on Chromium 157.0.8103.38 (snap, Ubuntu 26.04: ubuntu2604_arm64_chromium_cmdline_k7_known_20261206) the "
                 "extension entries and the key were in Preferences and Secure Preferences held none. Each row takes its value from its own "
                 "file and is blank where that file lacks the key (unit tests pin this: one with both files in one profile folder holding different values, one with the key absent; no registered image read here holds the key in both files). Tested on k6, where DevTools Extensions.loadUnpacked loaded a folder "
                 "extension: its row shows UNPACKED (4), the absolute folder path and blank Name and Version; "
                 "on k4, where Developer Mode was never switched on, and k5, where it was switched on with no folder "
                 "extension, the one row of k4 had a blank Developer Mode and the one row of k5 had Yes. Of the 232 registered images other than k4 to k8, scanned on 2026-12-06 by reading the files the declared paths matched, "
                 "those paths matched Preferences or Secure Preferences files on 18; no entry in the files that parsed was UNPACKED (4) or "
                 "COMMAND_LINE (8) and none of those files carried the Developer Mode key, so the folder-extension and Developer Mode columns were exercised only on "
                 "the k4 to k7 known data: UNPACKED (4) on k6 and Developer Mode Yes on k5 and k6 (Chrome 157 on Windows 11), COMMAND_LINE (8) and Developer Mode No on k7 (Chromium 157 on Linux). On k7, a headless Chromium run with --load-extension of a folder wrote one "
                 "COMMAND_LINE (8) entry to Preferences with the absolute folder path and no manifest metadata in that Preferences entry (the loaded folder held a manifest), so its Name and Version are blank; a second run without the flag, in which Developer Mode was switched on "
                 "and then off with chrome.developerPrivate.updateProfileConfiguration, left that entry in the file with extensions.ui.developer_mode false, and the row shows COMMAND_LINE (8), the path as stored, "
                 "Developer Mode No and Preferences File Preferences (3 component entries of the file were not reported). Chrome 157.0.8103.51 on Windows ignored --load-extension in the lab run (k4 to k6), so "
                 "no Windows COMMAND_LINE (8) row was produced. Developer Mode was not switched off in any Windows run, so no Windows row shows No. On k6, First Install Time and Last Update Time were equal on both rows, "
                 "and From Web Store and Installed By Default were equal on both rows (Yes and Yes on Google Docs "
                 "Offline, No and No on the folder extension). What a Yes or "
                 "No says about when Developer Mode was switched, or by whom, is not established.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Preferences*',
            '*/Library/Application Support/Google/Chrome/*/Preferences*',
            '*/.config/google-chrome/*/Preferences*',
            '*/AppData/Local/Chromium/User Data/*/Preferences*',
            '*/Library/Application Support/Chromium/*/Preferences*',
            '*/.config/chromium/*/Preferences*',
            '*/snap/chromium/common/chromium/*/Preferences*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Preferences*',
            '*/webbrowser/chrome/*/Preferences*',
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
            '*/AppData/Roaming/Opera Software/Opera Stable/Preferences*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/Preferences*',
            '*/AppData/Roaming/360se6/User Data/Preferences*',
            '*/Library/Application Support/com.operasoftware.Opera/Preferences*',
            '*/.config/opera/Preferences*',
            '*/AppData/Local/Google/Chrome/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Google/Chrome/*/Secure Preferences*',
            '*/.config/google-chrome/*/Secure Preferences*',
            '*/AppData/Local/Chromium/User Data/*/Secure Preferences*',
            '*/Library/Application Support/Chromium/*/Secure Preferences*',
            '*/.config/chromium/*/Secure Preferences*',
            '*/snap/chromium/common/chromium/*/Secure Preferences*',
            '*/.var/app/org.chromium.Chromium/config/chromium/*/Secure Preferences*',
            '*/webbrowser/chrome/*/Secure Preferences*',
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
            '*/AppData/Roaming/Opera Software/Opera Stable/Secure Preferences*',
            '*/AppData/Roaming/Opera Software/Opera GX Stable/Secure Preferences*',
            '*/AppData/Roaming/360se6/User Data/Secure Preferences*',
            '*/Library/Application Support/com.operasoftware.Opera/Secure Preferences*',
            '*/.config/opera/Secure Preferences*',
        ),
        "output_types": "standard",
        "artifact_icon": "puzzle",
        "sample_data": {
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 2 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 8 rows",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (no member matches the declared paths)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "ubuntu2604_arm64_chromium": "Ubuntu 26.04 LTS aarch64, Chromium 153.0.8010.47 (snap) and 154.0.8037.57 (Flatpak) | 0 rows (the matched files held nothing this artifact reports)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 8 rows",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36, Opera GX 139.0.6053.63 and 360 Safe Browser 16.1.2000.64 | 10 rows",
            "windows11_arm_chrome_extensions_k3_known_20261201": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51 | 2 rows",
            "windows11_arm_chrome_extensions_k4_known_20261206": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Developer Mode never switched on | 1 row",
            "windows11_arm_chrome_extensions_k5_known_20261206": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Developer Mode on, no folder extension | 1 row",
            "windows11_arm_chrome_extensions_k6_known_20261206": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, Developer Mode on and one folder extension | 2 rows",
            "windows11_arm_chrome_media_k8_known_20261206": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, headless run that requested and cached one audio file | 1 row",
            "ubuntu2604_arm64_chromium_cmdline_k7_known_20261206": "Ubuntu 26.04 LTS aarch64, Chromium 157.0.8103.38 (snap), one folder loaded with --load-extension, Developer Mode switched on then off | 1 row",
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome 142.0.7444.176 | 3 rows",
        },
    },
}

import json

from scripts.chromium.browser_profiles import (enum_label, profile_stores,
                                               row_tail, webkit_time)
from scripts.ilapfuncs import artifact_processor, logfunc

# extensions/common/mojom/manifest.mojom, lines 18 to 46,
# chromium 33f34ef179f55596f6c2fc8a55878b7ccf6276e4.
_LOCATIONS = {
    0: 'INVALID_LOCATION', 1: 'INTERNAL', 2: 'EXTERNAL_PREF', 3: 'EXTERNAL_REGISTRY',
    4: 'UNPACKED', 5: 'COMPONENT', 6: 'EXTERNAL_PREF_DOWNLOAD', 7: 'EXTERNAL_POLICY_DOWNLOAD',
    8: 'COMMAND_LINE', 9: 'EXTERNAL_POLICY', 10: 'EXTERNAL_COMPONENT',
}
# Parts of the browser itself, which the browser does not list as extensions.
_COMPONENT_LOCATIONS = (5, 10)

# extensions/common/extension.h, lines 50 to 56, chromium 65.0.3325.181.
_STATES = {0: 'DISABLED', 1: 'ENABLED', 2: 'EXTERNAL_EXTENSION_UNINSTALLED'}

# extensions/browser/disable_reason.h, lines 26 to 72,
# chromium 33f34ef179f55596f6c2fc8a55878b7ccf6276e4.
_DISABLE_REASONS = {
    1 << 0: 'USER_ACTION', 1 << 1: 'PERMISSIONS_INCREASE', 1 << 2: 'RELOAD',
    1 << 3: 'UNSUPPORTED_REQUIREMENT', 1 << 4: 'SIDELOAD_WIPEOUT',
    1 << 5: 'DEPRECATED_UNKNOWN_FROM_SYNC', 1 << 8: 'NOT_VERIFIED', 1 << 9: 'GREYLIST',
    1 << 10: 'CORRUPTED', 1 << 11: 'REMOTE_INSTALL', 1 << 13: 'EXTERNAL_EXTENSION',
    1 << 14: 'UPDATE_REQUIRED_BY_POLICY', 1 << 15: 'CUSTODIAN_APPROVAL_REQUIRED',
    1 << 16: 'BLOCKED_BY_POLICY', 1 << 19: 'REINSTALL', 1 << 20: 'NOT_ALLOWLISTED',
    1 << 21: 'DEPRECATED_NOT_ASH_KEEPLISTED', 1 << 22: 'PUBLISHED_IN_STORE_REQUIRED_BY_POLICY',
    1 << 23: 'UNSUPPORTED_MANIFEST_VERSION', 1 << 24: 'UNSUPPORTED_DEVELOPER_EXTENSION',
    1 << 25: 'UNKNOWN', 1 << 26: 'BLOCKED_BY_CLOUD_POLICY_CHECK',
    1 << 27: 'BY_ANOTHER_EXTENSION',
}


def _disable_reasons(value):
    """Name each disable reason in a stored bitmask (older releases) or list (newer)."""
    if value is None:
        return ''
    values = value if isinstance(value, list) else [value]
    names = []
    for item in values:
        try:
            bits = int(item)
        except (TypeError, ValueError):
            names.append(str(item))
            continue
        for bit in range(64):
            flag = 1 << bit
            if bits & flag:
                names.append(f'{_DISABLE_REASONS.get(flag, "unknown")} ({flag})')
    return ', '.join(names)


def _yes_no(value):
    if value is None:
        return ''
    return 'Yes' if value else 'No'


def _path(value):
    return value if isinstance(value, str) else ''


def _developer_mode(extensions):
    """Yes or No from extensions.ui.developer_mode of the file being read, blank when absent."""
    ui = extensions.get('ui') if isinstance(extensions, dict) else None
    value = ui.get('developer_mode') if isinstance(ui, dict) else None
    return _yes_no(value) if isinstance(value, bool) else ''


@artifact_processor
def chromiumExtensions(context):
    data_list = []
    sources = []
    for store in profile_stores(context, {'Preferences', 'Secure Preferences'},
                                'Chromium Extensions'):
        try:
            with open(store.path, 'r', encoding='utf-8') as handle:
                document = json.load(handle)
        except (OSError, UnicodeDecodeError, ValueError) as ex:
            logfunc(f'Chromium Extensions: could not read {store.relative}: {ex}')
            continue
        extensions = document.get('extensions') if isinstance(document, dict) else None
        sources.append(store.path)
        components = 0
        developer_mode = _developer_mode(extensions)
        # On the Opera known data, Opera and Opera GX kept their entries in
        # extensions.opsettings, with the same location and manifest keys, not in settings.
        for dictionary, file_label in (('settings', store.name),
                                       ('opsettings', f'{store.name} (extensions.opsettings)')):
            settings = extensions.get(dictionary) if isinstance(extensions, dict) else None
            if isinstance(settings, dict):
                components += _report(settings, file_label, store, data_list, developer_mode)
        if components:
            logfunc(f'Chromium Extensions: {components} component entries in '
                    f'{store.relative} not reported')
    data_headers = (('Install Time', 'datetime'), ('First Install Time', 'datetime'),
                    ('Last Update Time', 'datetime'), 'Extension ID', 'Name', 'Version',
                    'Location', 'Path (as stored)', 'From Web Store', 'Installed By Default', 'State (as stored)',
                    'Disable Reasons', 'Developer Mode', 'Preferences File', 'Browser', 'Profile', 'User',
                    'Source File')
    return data_headers, data_list, '\n'.join(sources)


def _report(settings, file_label, store, data_list, developer_mode):
    """Append a row per reported entry of one settings dictionary; return the component count."""
    components = 0
    for extension_id in sorted(settings):
        entry = settings[extension_id]
        if not isinstance(entry, dict) or entry.get('location') is None:
            continue
        if entry.get('location') in _COMPONENT_LOCATIONS:
            components += 1
            continue
        manifest = entry.get('manifest') if isinstance(entry.get('manifest'), dict) else {}
        data_list.append((webkit_time(entry.get('install_time')),
                          webkit_time(entry.get('first_install_time')),
                          webkit_time(entry.get('last_update_time')), extension_id,
                          manifest.get('name', ''), manifest.get('version', ''),
                          enum_label(_LOCATIONS, entry.get('location')),
                          _path(entry.get('path')),
                          _yes_no(entry.get('from_webstore')),
                          _yes_no(entry.get('was_installed_by_default')),
                          enum_label(_STATES, entry.get('state')),
                          _disable_reasons(entry.get('disable_reasons')), developer_mode,
                          file_label)
                         + row_tail(store))
    return components
