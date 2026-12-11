"""Firefox browser artifacts. Author: @AlexisBrignoni, Codex."""

__artifacts_v2__ = {'firefoxVisits': {'name': 'Firefox Visits',
                   'description': 'Visit records from Firefox places.sqlite, including URL, title, '
                                  'referring visit, transition, profile, and source file.',
                   'author': '@AlexisBrignoni, Codex',
                   'creation_date': '2026-09-24',
                   'last_update_date': '2026-09-24',
                   'requirements': 'none',
                   'category': 'Browsers',
                   'platforms': ('Windows', 'macOS', 'Linux'),
                   'notes': 'One row per moz_historyvisits record, including redirects and downloads. Times are Unix microseconds. Transition labels follow Mozilla constants. Source Code is stored without inferring synchronization or who initiated a visit. Titles are current URL metadata, not necessarily their value at visit time. SQLite WAL files are included. Profiles remain separate; User is blank when source paths do not identify an account. A copy under System/Volumes/Data whose database, and WAL where present, are byte-identical to the copy at the same path outside it is not read again. Public regression cases are independently authored synthetic data. Local private validation details are not published. Windows path coverage is synthetic. Linux rows were read from both .mozilla/firefox and .config/mozilla/firefox in known data (ubuntu2604_arm64_firefox_xdg_known_20261031). In that data Firefox 159, run in an empty home, created its profile under .config/mozilla/firefox; in a home where Firefox 146 had already created .mozilla/firefox, Firefox 159 kept that folder and created its own new profile there too. Firefox 159 uses .mozilla when that folder exists or MOZ_LEGACY_HOME is set, and otherwise XDG_CONFIG_HOME or .config (https://github.com/mozilla-firefox/firefox/blob/9a2dc53c369c7ae5172018b35988e1d2ffeff402/toolkit/xre/nsXREDirProvider.cpp#L1471-L1500).'
                            " A profile copied out by Firefox's Refresh is read too: Firefox puts a copy of the old"
                            ' profile folder, under its own name, made unique if taken, inside a Desktop folder named from the '
                            "resetBackupDirectory string, 'Old %S Data' in the en-US source with the application "
                            'name for %S, so the pattern matches a folder on the Desktop whose name contains '
                            'Firefox, and Profile names the folder a row came from; the located-at list of the report gives the full path of each file. A copy Firefox places in '
                            'the home folder because no Desktop is available is not matched. Refresh sources: '
                            'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L26-L27;'
                            ' '
                            'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L59-L96;'
                            ' '
                            'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/locales/en-US/chrome/mozapps/profile/profileSelection.properties#L55-L56.'
                            ' References: https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/components/places/nsINavHistoryService.idl#L595-L596; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/components/places/nsINavHistoryService.idl#L918-L977',
                   'paths': ('*/Library/Application Support/Firefox/Profiles/*/places.sqlite*',
                             '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/places.sqlite*',
                             '*/.mozilla/firefox/*/places.sqlite*',
                             '*/.config/mozilla/firefox/*/places.sqlite*',
                             '*/Desktop/*Firefox*/*/places.sqlite*'),
                   'output_types': 'standard',
                   'artifact_icon': 'browser',
                   'sample_data': {
                       'ubuntu2604_arm64_firefox_xdg_known_20261031': 'Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 5 rows',
                   }},
 'firefoxInputHistory': {'name': 'Firefox Input History',
                         'description': 'Text entered in the Firefox address bar and the page picked from its results, '
                                        'from moz_inputhistory in places.sqlite, with the use count Firefox keeps.',
                         'author': '@AlexisBrignoni, Claude',
                         'creation_date': '2026-11-04',
                         'last_update_date': '2026-11-04',
                         'requirements': 'none',
                         'category': 'Browsers',
                         'platforms': ('Windows', 'macOS', 'Linux'),
                         'notes': "One row per moz_inputhistory record of places.sqlite: the text entered in the address bar and the page picked from its results, joined to moz_places by place_id. Firefox writes a record when a result is picked in the address bar of a non-private window and the pick loads a URL; for a result other than the heuristic (default) one the text is the address bar's search string at that moment, and a heuristic result writes one only when it came from adaptive autofill, or from origin autofill while adaptive history autofill is enabled (https://github.com/mozilla-firefox/firefox/blob/6181e6b5f28a8fbae1d5c3ef6f6626b5a2180213/browser/components/urlbar/content/UrlbarInputBase.mjs#L2232-L2260). The write stores the text lower-cased and sets use_count to the old use_count times 0.9 plus 1, so a first pick gives 1 (https://github.com/mozilla-firefox/firefox/blob/6181e6b5f28a8fbae1d5c3ef6f6626b5a2180213/browser/components/urlbar/UrlbarUtils.sys.mjs#L541-L567, decay factor at #L62); a periodic decay later multiplies every use_count by a decay rate and deletes the records that fall below a threshold (https://github.com/mozilla-firefox/firefox/blob/6181e6b5f28a8fbae1d5c3ef6f6626b5a2180213/toolkit/components/places/PlacesFrecencyRecalculator.sys.mjs#L437-L457). Table: https://github.com/mozilla-firefox/firefox/blob/6181e6b5f28a8fbae1d5c3ef6f6626b5a2180213/toolkit/components/places/nsPlacesTables.h#L67-L75. Measured on the known data (corpus key windows11_arm_firefox_inputhistory_known_20261104, Firefox 159.0.1 on Windows 11): typing kd-al and picking a history result, then typing KD-AL and picking the same page in a later session, left one record, kd-al with use_count 1.9; one pick of a second page left its text with use_count 1; a pick in a private window added no record, and neither did a pick of a search result (a search result does not load a URL, https://github.com/mozilla-firefox/firefox/blob/6181e6b5f28a8fbae1d5c3ef6f6626b5a2180213/browser/components/urlbar/content/UrlbarShared.mjs#L601-L617). Entered Text (as stored) is the input column; it holds what was in the address bar at the pick, the search string the source names, lower-cased, not the full address. Use Count (as stored) is the use_count column, a weighted figure that decays, not a count of picks. URL and Title are the moz_places URL and current title of the page picked; Page Last Visit (UTC) is that page's last_visit_date (Unix microseconds, UTC), the page's last visit by any route, not the time the text was entered: the table records no time. Place ID is place_id. SQLite WAL files are included. Profiles remain separate; User is blank when source paths do not identify an account. A copy under System/Volumes/Data whose database, and WAL where present, are byte-identical to the copy at the same path outside it is not read again. A profile copied out by Firefox's Refresh into a Desktop folder whose name contains Firefox is read too, as in Firefox Visits, whose notes give the sources. On the tested corpus images no places.sqlite held a record (packt_dfc_linux_mint_usb and the earlier Firefox known data ubuntu2604_arm64_firefox_xdg_known_20261031). A row records that text entered in the address bar led to a picked page at least once, not who entered it.",
                         'paths': ('*/Library/Application Support/Firefox/Profiles/*/places.sqlite*',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/places.sqlite*',
                                   '*/.mozilla/firefox/*/places.sqlite*',
                                   '*/.config/mozilla/firefox/*/places.sqlite*',
                                   '*/Desktop/*Firefox*/*/places.sqlite*'),
                         'output_types': 'standard',
                         'artifact_icon': 'type',
                         'sample_data': {
                             'windows11_arm_firefox_inputhistory_known_20261104': 'Windows 11 build 26200 (ARM64), Firefox 159.0.1 | 2 rows',
                             'ubuntu2604_arm64_firefox_xdg_known_20261031': 'Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 0 rows (no records)',
                         }},
 'firefoxDownloads': {'name': 'Firefox Downloads',
                      'description': 'Firefox download annotations with source URL, destination '
                                     'URI, stored end time, state, and file size.',
                      'author': '@AlexisBrignoni, Codex',
                      'creation_date': '2026-09-24',
                      'last_update_date': '2026-09-24',
                      'requirements': 'none',
                      'category': 'Browsers',
                      'platforms': ('Windows', 'macOS', 'Linux'),
                      'notes': 'One row per place carrying download annotations. Metadata may be replaced by later downloads of the same URL and is not multiplied by visit rows. End Time is Unix milliseconds; annotation dates are Unix microseconds, not a download start time. State labels follow Mozilla constants. Deleted Flag is stored metadata, not a filesystem check. Invalid JSON is retained with a parse status. SQLite WAL files are included. Profiles remain separate; User is blank when source paths do not identify an account. A copy under System/Volumes/Data whose database, and WAL where present, are byte-identical to the copy at the same path outside it is not read again. Public regression cases are independently authored synthetic data. Local private validation details are not published. Windows and Linux path coverage is synthetic.'
                               " A profile copied out by Firefox's Refresh is read too: Firefox puts a copy of the old"
                               ' profile folder, under its own name, made unique if taken, inside a Desktop folder named from the '
                               "resetBackupDirectory string, 'Old %S Data' in the en-US source with the application "
                               'name for %S, so the pattern matches a folder on the Desktop whose name contains '
                               'Firefox, and Profile names the folder a row came from; the located-at list of the report gives the full path of each file. A copy Firefox places in '
                               'the home folder because no Desktop is available is not matched. Refresh sources: '
                               'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L26-L27;'
                               ' '
                               'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L59-L96;'
                               ' '
                               'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/locales/en-US/chrome/mozapps/profile/profileSelection.properties#L55-L56.'
                               ' References: https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/components/downloads/DownloadHistory.sys.mjs#L27-L36; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/components/downloads/DownloadHistory.sys.mjs#L125-L151'
                               ' The .config/mozilla/firefox location, where Firefox 159 put a new profile in known data (ubuntu2604_arm64_firefox_xdg_known_20261031), is matched beside .mozilla/firefox. In that data this artifact read no rows from either location; the matched stores held no records.',
                      'paths': ('*/Library/Application Support/Firefox/Profiles/*/places.sqlite*',
                                '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/places.sqlite*',
                                '*/.mozilla/firefox/*/places.sqlite*',
                                '*/.config/mozilla/firefox/*/places.sqlite*',
                                '*/Desktop/*Firefox*/*/places.sqlite*'),
                      'output_types': 'standard',
                      'artifact_icon': 'browser',
                      'sample_data': {}},
 'firefoxBookmarks': {'name': 'Firefox Bookmarks',
                      'description': 'Firefox URL bookmark records with stored titles, folder '
                                     'hierarchy, identifiers, and added and modified times.',
                      'author': '@AlexisBrignoni, Codex',
                      'creation_date': '2026-09-24',
                      'last_update_date': '2026-09-24',
                      'requirements': 'none',
                      'category': 'Browsers',
                      'platforms': ('Windows', 'macOS', 'Linux'),
                      'notes': 'Only type 1 URL bookmarks are reported. Folders supply hierarchy and separators are omitted. Times are Unix microseconds. Default and synchronized bookmarks may be present; a bookmark does not establish a local manual save or visit. Broken and cyclic hierarchy references are marked. SQLite WAL files are included. Profiles remain separate; User is blank when source paths do not identify an account. A copy under System/Volumes/Data whose database, and WAL where present, are byte-identical to the copy at the same path outside it is not read again. Public regression cases are independently authored synthetic data. Local private validation details are not published. Windows path coverage is synthetic. Linux rows were read from both .mozilla/firefox and .config/mozilla/firefox in known data (ubuntu2604_arm64_firefox_xdg_known_20261031). In that data Firefox 159, run in an empty home, created its profile under .config/mozilla/firefox; in a home where Firefox 146 had already created .mozilla/firefox, Firefox 159 kept that folder and created its own new profile there too. Firefox 159 uses .mozilla when that folder exists or MOZ_LEGACY_HOME is set, and otherwise XDG_CONFIG_HOME or .config (https://github.com/mozilla-firefox/firefox/blob/9a2dc53c369c7ae5172018b35988e1d2ffeff402/toolkit/xre/nsXREDirProvider.cpp#L1471-L1500).'
                               " A profile copied out by Firefox's Refresh is read too: Firefox puts a copy of the old"
                               ' profile folder, under its own name, made unique if taken, inside a Desktop folder named from the '
                               "resetBackupDirectory string, 'Old %S Data' in the en-US source with the application "
                               'name for %S, so the pattern matches a folder on the Desktop whose name contains '
                               'Firefox, and Profile names the folder a row came from; the located-at list of the report gives the full path of each file. A copy Firefox places in '
                               'the home folder because no Desktop is available is not matched. Refresh sources: '
                               'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L26-L27;'
                               ' '
                               'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L59-L96;'
                               ' '
                               'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/locales/en-US/chrome/mozapps/profile/profileSelection.properties#L55-L56.'
                               ' References: https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/components/places/nsINavHistoryService.idl#L140-L157',
                      'paths': ('*/Library/Application Support/Firefox/Profiles/*/places.sqlite*',
                                '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/places.sqlite*',
                                '*/.mozilla/firefox/*/places.sqlite*',
                                '*/.config/mozilla/firefox/*/places.sqlite*',
                                '*/Desktop/*Firefox*/*/places.sqlite*'),
                      'output_types': 'standard',
                      'artifact_icon': 'browser',
                      'sample_data': {
                          'ubuntu2604_arm64_firefox_xdg_known_20261031': 'Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 12 rows',
                      }},
 'firefoxCookies': {'name': 'Firefox Cookies',
                    'description': 'Firefox cookie records with host, name, value, path, origin '
                                   'attributes, and stored access, creation, update, and expiry '
                                   'times.',
                    'author': '@AlexisBrignoni, Codex',
                    'creation_date': '2026-09-24',
                    'last_update_date': '2026-09-24',
                    'requirements': 'none',
                    'category': 'Browsers',
                    'platforms': ('Windows', 'macOS', 'Linux'),
                    'notes': 'Access, creation and update times are Unix microseconds. Expiry is seconds before schema 16 and milliseconds from schema 16. The schema 17 migration initializes updateTime for existing rows, so it is not necessarily a server replacement time. Zero or invalid dates remain blank. Cookie access does not establish a top-level page visit. Origin attributes and flags are stored values. SQLite WAL files are included. Profiles remain separate; User is blank when source paths do not identify an account. A copy under System/Volumes/Data whose database, and WAL where present, are byte-identical to the copy at the same path outside it is not read again. Public regression cases are independently authored synthetic data. Local private validation details are not published. Windows and Linux path coverage is synthetic.'
                             " A profile copied out by Firefox's Refresh is read too: Firefox puts a copy of the old"
                             ' profile folder, under its own name, made unique if taken, inside a Desktop folder named from the '
                             "resetBackupDirectory string, 'Old %S Data' in the en-US source with the application "
                             'name for %S, so the pattern matches a folder on the Desktop whose name contains '
                             'Firefox, and Profile names the folder a row came from; the located-at list of the report gives the full path of each file. A copy Firefox places in '
                             'the home folder because no Desktop is available is not matched. Refresh sources: '
                             'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L26-L27;'
                             ' '
                             'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L59-L96;'
                             ' '
                             'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/locales/en-US/chrome/mozapps/profile/profileSelection.properties#L55-L56.'
                             ' References: https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/netwerk/cookie/CookiePersistentStorage.cpp#L1593-L1614; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/netwerk/cookie/nsICookie.idl#L118-L138'
                             ' The .config/mozilla/firefox location, where Firefox 159 put a new profile in known data (ubuntu2604_arm64_firefox_xdg_known_20261031), is matched beside .mozilla/firefox. In that data this artifact read no rows from either location; the matched stores held no records.',
                    'paths': ('*/Library/Application Support/Firefox/Profiles/*/cookies.sqlite*',
                              '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/cookies.sqlite*',
                              '*/.mozilla/firefox/*/cookies.sqlite*',
                              '*/.config/mozilla/firefox/*/cookies.sqlite*',
                              '*/Desktop/*Firefox*/*/cookies.sqlite*'),
                    'output_types': 'standard',
                    'artifact_icon': 'browser',
                    'sample_data': {}},
 'firefoxFormHistory': {'name': 'Firefox Form History',
                        'description': 'Firefox saved form-history entries with field names, '
                                       'values, usage counters, linked sources, and first and last '
                                       'used times.',
                        'author': '@AlexisBrignoni, Codex',
                        'creation_date': '2026-09-24',
                        'last_update_date': '2026-09-24',
                        'requirements': 'none',
                        'category': 'Browsers',
                        'platforms': ('Windows', 'macOS', 'Linux'),
                        'notes': 'One row per form-history entry with linked sources in a JSON list. First and last used dates are Unix microseconds. Stored counters do not reconstruct individual submissions. Deletion tombstones are outside this artifact. SQLite WAL files are included. Profiles remain separate; User is blank when source paths do not identify an account. A copy under System/Volumes/Data whose database, and WAL where present, are byte-identical to the copy at the same path outside it is not read again. Public regression cases are independently authored synthetic data. Local private validation details are not published. Windows and Linux path coverage is synthetic.'
                                 " A profile copied out by Firefox's Refresh is read too: Firefox puts a copy of the old"
                                 ' profile folder, under its own name, made unique if taken, inside a Desktop folder named from the '
                                 "resetBackupDirectory string, 'Old %S Data' in the en-US source with the application "
                                 'name for %S, so the pattern matches a folder on the Desktop whose name contains '
                                 'Firefox, and Profile names the folder a row came from; the located-at list of the report gives the full path of each file. A copy Firefox places in '
                                 'the home folder because no Desktop is available is not matched. Refresh sources: '
                                 'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L26-L27;'
                                 ' '
                                 'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L59-L96;'
                                 ' '
                                 'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/locales/en-US/chrome/mozapps/profile/profileSelection.properties#L55-L56.'
                                 ' References: https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/components/satchel/FormHistory.sys.mjs#L390-L430'
                                 ' The .config/mozilla/firefox location is listed beside .mozilla/firefox. In known data (ubuntu2604_arm64_firefox_xdg_known_20261031) neither location held this file, so this artifact was not exercised there.',
                        'paths': ('*/Library/Application '
                                  'Support/Firefox/Profiles/*/formhistory.sqlite*',
                                  '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/formhistory.sqlite*',
                                  '*/.mozilla/firefox/*/formhistory.sqlite*',
                                  '*/.config/mozilla/firefox/*/formhistory.sqlite*',
                                  '*/Desktop/*Firefox*/*/formhistory.sqlite*'),
                        'output_types': 'standard',
                        'artifact_icon': 'browser',
                        'sample_data': {}},
 'firefoxInteractions': {'name': 'Firefox Page Interactions',
                         'description': 'Firefox page-interaction records with URLs, stored view '
                                        'and typing durations, keypress counters, and scrolling '
                                        'measurements.',
                         'author': '@AlexisBrignoni, Codex',
                         'creation_date': '2026-09-24',
                         'last_update_date': '2026-09-24',
                         'requirements': 'none',
                         'category': 'Browsers',
                         'platforms': ('Windows', 'macOS', 'Linux'),
                         'notes': 'One row per moz_places_metadata record. Dates and durations use milliseconds; scrolling distance uses pixels. Browser measurements do not establish attention, typed text or a complete session. Document Type is a stored integer. Search-query joins are outside this artifact. SQLite WAL files are included. Profiles remain separate; User is blank when source paths do not identify an account. A copy under System/Volumes/Data whose database, and WAL where present, are byte-identical to the copy at the same path outside it is not read again. Public regression cases are independently authored synthetic data. Local private validation details are not published. Windows and Linux path coverage is synthetic.'
                                  " A profile copied out by Firefox's Refresh is read too: Firefox puts a copy of the old"
                                  ' profile folder, under its own name, made unique if taken, inside a Desktop folder named from the '
                                  "resetBackupDirectory string, 'Old %S Data' in the en-US source with the application "
                                  'name for %S, so the pattern matches a folder on the Desktop whose name contains '
                                  'Firefox, and Profile names the folder a row came from; the located-at list of the report gives the full path of each file. A copy Firefox places in '
                                  'the home folder because no Desktop is available is not matched. Refresh sources: '
                                  'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L26-L27;'
                                  ' '
                                  'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L59-L96;'
                                  ' '
                                  'https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/locales/en-US/chrome/mozapps/profile/profileSelection.properties#L55-L56.'
                                  ' References: https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/browser/components/places/Interactions.sys.mjs#L88-L113'
                                  ' The .config/mozilla/firefox location, where Firefox 159 put a new profile in known data (ubuntu2604_arm64_firefox_xdg_known_20261031), is matched beside .mozilla/firefox. In that data this artifact read no rows from either location; the matched stores held no records.',
                         'paths': ('*/Library/Application '
                                   'Support/Firefox/Profiles/*/places.sqlite*',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/places.sqlite*',
                                   '*/.mozilla/firefox/*/places.sqlite*',
                                   '*/.config/mozilla/firefox/*/places.sqlite*',
                                   '*/Desktop/*Firefox*/*/places.sqlite*'),
                         'output_types': 'standard',
                         'artifact_icon': 'browser',
                         'sample_data': {}},
                  'firefoxFavicons': {'name': 'Firefox Favicons',
                         'description': 'Page and icon records from Firefox favicons.sqlite: page URL, icon URL, icon and link expiry, width, root and flags as stored, icon size, profile, and source file.',
                         'author': '@AlexisBrignoni, Claude',
                         'creation_date': '2026-09-26',
                         'last_update_date': '2026-10-23',
                         'requirements': 'none',
                         'category': 'Browsers',
                         'platforms': ('Windows', 'macOS', 'Linux'),
                         'notes': "One row per link in moz_icons_to_pages between a page in moz_pages_w_icons and an icon in moz_icons, then one row for each icon in moz_icons that no link names, with Page URL and Link Expires blank. Firefox does not link root icons to pages: an icon whose host is the page's host and whose path is /favicon.ico is treated as valid for the whole origin, and no page URL or link is written for it (References: https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/nsFaviconService.cpp#L421-L427; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/FaviconHelpers.cpp#L778-L783). Icon Expires is moz_icons.expire_ms and Link Expires is moz_icons_to_pages.expire_ms, read as milliseconds since 1970 UTC: Firefox writes both as its microsecond time divided by 1000 (icons: https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/FaviconHelpers.cpp#L246 and https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/FaviconHelpers.cpp#L269; links: https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/FaviconHelpers.cpp#L828 and https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/FaviconHelpers.cpp#L1061-L1077) and reads the icon value back multiplied by 1000 (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/FaviconHelpers.cpp#L338-L341). A stored 0, the column default, is left blank. Width is the stored width; Firefox treats icons as square, keeps one size, and stores 65535 for an SVG icon (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/nsPlacesTables.h#L232-L236). Root (as stored) is moz_icons.root. Flags (as stored) is moz_icons.flags, a bitset whose bit 0 Firefox names ICONDATA_FLAGS_RICH (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/nsIFaviconService.idl#L18-L19); what makes an icon rich is not stated there. moz_icons.flags is added by Firefox's schema 78 migration, and the comment beside its call says Firefox 132 uses schema version 78 (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/Database.cpp#L1365-L1370; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/Database.cpp#L2274-L2286); a favicons.sqlite written by a Firefox at schema 77 or earlier, and not migrated since, has no flags column, and Flags (as stored) then has no value on any row. Each reported column is looked up in its table first, so one the table lacks reads blank instead of stopping the file being read; the id columns the joins use are required. Icon Size (bytes) is the length of the stored icon data; the image is not rendered. Icon ID is moz_icons.id. A row records that Firefox stored an icon for a page or an origin; it is not established as a visit, and Firefox's own comment says history removal also expires orphan icons (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/FaviconHelpers.cpp#L790-L792). Table definitions: https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/places/nsPlacesTables.h#L224-L263. SQLite WAL files are included. Profiles remain separate; User is blank when source paths do not identify an account. A copy under System/Volumes/Data whose database, and WAL where present, are byte-identical to the copy at the same path outside it is not read again. Public regression cases are independently authored synthetic data. Local private validation details are not published. Windows path coverage is synthetic. Linux rows were read from both .mozilla/firefox and .config/mozilla/firefox in known data (ubuntu2604_arm64_firefox_xdg_known_20261031). In that data Firefox 159, run in an empty home, created its profile under .config/mozilla/firefox; in a home where Firefox 146 had already created .mozilla/firefox, Firefox 159 kept that folder and created its own new profile there too. Firefox 159 uses .mozilla when that folder exists or MOZ_LEGACY_HOME is set, and otherwise XDG_CONFIG_HOME or .config (https://github.com/mozilla-firefox/firefox/blob/9a2dc53c369c7ae5172018b35988e1d2ffeff402/toolkit/xre/nsXREDirProvider.cpp#L1471-L1500). A profile copied out by Firefox's Refresh is read too: Firefox puts a copy of the old profile folder, under its own name, made unique if taken, inside a Desktop folder named from the resetBackupDirectory string, 'Old %S Data' in the en-US source with the application name for %S, so the pattern matches a folder on the Desktop whose name contains Firefox, and Profile names the folder a row came from; the located-at list of the report gives the full path of each file. A copy Firefox places in the home folder because no Desktop is available is not matched. Refresh sources: https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L26-L27; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L59-L96; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/locales/en-US/chrome/mozapps/profile/profileSelection.properties#L55-L56.",
                         'paths': ('*/Library/Application Support/Firefox/Profiles/*/favicons.sqlite*',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/favicons.sqlite*',
                                   '*/.mozilla/firefox/*/favicons.sqlite*',
                                   '*/.config/mozilla/firefox/*/favicons.sqlite*',
                                   '*/Desktop/*Firefox*/*/favicons.sqlite*'),
                         'output_types': 'standard',
                         'artifact_icon': 'photo',
                         'sample_data': {'packt_dfc_linux_mint_usb': 'Linux Mint 22, Firefox places schema 77 | 39 rows',
                                         'ubuntu2604_arm64_firefox_xdg_known_20261031': 'Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 16 rows'}},
                  'firefoxLocalStorage': {'name': 'Firefox Local Storage',
                         'description': 'Keys and values from each origin LocalStorage database in a Firefox profile, decoded from their stored compression and encoding, with origin, the add-on ID and name for add-on origins, stored lengths and types, profile, and source file.',
                         'author': '@AlexisBrignoni, Claude',
                         'creation_date': '2026-09-26',
                         'last_update_date': '2026-12-10',
                         'requirements': 'none',
                         'category': 'Browsers',
                         'platforms': ('Windows', 'macOS', 'Linux'),
                         'notes': "One row per key in the data table of each origin's LocalStorage database, storage/default/<origin>/ls/data.sqlite in a Firefox profile (table definitions: https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/localstorage/ActorsParent.cpp#L367-L374 and https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/localstorage/ActorsParent.cpp#L383-L389). Origin is the origin column of that database's database table. Value is the stored value decoded as Firefox's LSValue decodes it (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/localstorage/LSValue.h#L38-L48; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/localstorage/LSValue.cpp#L80-L90): a Compression Type of 1 is raw Snappy, which Firefox reads with snappy::RawUncompress (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/localstorage/SnappyUtils.cpp#L51-L75); it is decompressed here by a decoder written from Google's format description (https://github.com/google/snappy/blob/9c28114a38866f6deeaa826db918293bc28ae410/format_description.txt), which rejects a stream whose output is not exactly the length the stream declares. A Conversion Type of 1 means the value was stored as UTF-8; 0 means Firefox copied the UTF-16 code units' bytes unchanged, which it does only for a value that is not valid UTF-16 (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/localstorage/LSValue.cpp#L19-L31; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/localstorage/LSValue.cpp#L104-L118), and such a value is decoded here as little-endian UTF-16 with anything that is not valid UTF-16 replaced. A value that cannot be decoded is left blank, and the run log counts those values and any decoded value whose UTF-16 length differs from the utf16_length Firefox stored. UTF-16 Length (as stored), Conversion Type (as stored) and Compression Type (as stored) are the stored columns, and Stored Size (bytes) is the length of the stored value. The last_access_time column is not reported: in Firefox's LocalStorage source it appears where the table is created and where rows are copied from an older schema (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/localstorage/ActorsParent.cpp#L448-L464), and no code that updates it was found. Keys and values are written by each site's own scripts, and what they record is not established. Profile is the folder that holds storage/default in the store's path. SQLite WAL files are included. Profiles remain separate; User is blank when source paths do not identify an account. A copy under System/Volumes/Data whose database, and WAL where present, are byte-identical to the copy at the same path outside it is not read again. Public regression cases are independently authored synthetic data. Local private validation details are not published. Linux path coverage is synthetic. A profile copied out by Firefox's Refresh is read too: Firefox puts a copy of the old profile folder, under its own name, made unique if taken, inside a Desktop folder named from the resetBackupDirectory string, 'Old %S Data' in the en-US source with the application name for %S, so the pattern matches a folder on the Desktop whose name contains Firefox, and Profile names the folder a row came from; the located-at list of the report gives the full path of each file. A copy Firefox places in the home folder because no Desktop is available is not matched. Refresh sources: https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L26-L27; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L59-L96; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/locales/en-US/chrome/mozapps/profile/profileSelection.properties#L55-L56."
                                  ' The .config/mozilla/firefox location is listed beside .mozilla/firefox. In known data (ubuntu2604_arm64_firefox_xdg_known_20261031) neither location held this file, so this artifact was not exercised there.'
                                  " Add-on ID and Add-on Name are looked up only for an origin of the form moz-extension://<UUID>, with or without a ^ and origin attributes after it. Firefox gives each add-on a UUID for its moz-extension origin and keeps a JSON map of add-on ID to UUID in the extensions.webextensions.uuids pref (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L343-L409). The map is read from the same profile's prefs.js, whose user_pref strings are decoded following Firefox's pref parser, and the escapes Firefox writes are read the same way (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/modules/libpref/Preferences.cpp#L451-L497; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/modules/libpref/Preferences.cpp#L3963-L3964; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/modules/libpref/parser/src/lib.rs#L855-L974), and Add-on Name is the add-on's defaultLocale name in the same profile's extensions.json. Both are blank for any other origin, for a UUID the profile's map does not hold, and when the profile's prefs.js is missing or cannot be read; Add-on Name is blank when extensions.json is missing or unreadable, has no entry for the ID, the entry has no defaultLocale name, or the ID is listed more than once (once per install location) with names that differ. When an add-on is removed Firefox deletes its map entry unless extensions.webextensions.keepUuidOnUninstall is set (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L651-L654), so, unless that pref was set, a store left behind by a removed add-on gets blanks. By default, an add-on's storage.local data is the IndexedDB database webExtensions-storage-local under its origin with ^userContextId=4294967295 (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L25-L35; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L789-L793; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/modules/libpref/init/all.js#L3134-L3135). Add-on ID and Add-on Name come from prefs.js and extensions.json in the store's own profile folder; comments in prefs.js are skipped and only a complete user_pref statement is read, and the prefs.js and extensions.json files that named an add-on are added to the artifact's list of source files. Known data windows11_arm_firefox_ext_k1, k2 and k3_known_20261210 (Firefox 160.0.1 on Windows 11, OneTab, Tab Session Manager and Obsidian Web Clipper installed from addons.mozilla.org, no account; k2 is k1 after Clear Recent History with When set to Everything and the default boxes, k3 is k2 after the three add-ons were removed): 1 row on k1 and k2, from Tab Session Manager's origin, with Add-on ID and Add-on Name filled; removal deleted it (k3, no row).",
                         'paths': ('*/Library/Application Support/Firefox/Profiles/*/storage/default/*/ls/data.sqlite*',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/storage/default/*/ls/data.sqlite*',
                                   '*/.mozilla/firefox/*/storage/default/*/ls/data.sqlite*',
                                   '*/.config/mozilla/firefox/*/storage/default/*/ls/data.sqlite*',
                                   '*/Desktop/*Firefox*/*/storage/default/*/ls/data.sqlite*',
                                   '*/Library/Application Support/Firefox/Profiles/*/prefs.js',
                                   '*/Library/Application Support/Firefox/Profiles/*/extensions.json',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/prefs.js',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/extensions.json',
                                   '*/.mozilla/firefox/*/prefs.js',
                                   '*/.mozilla/firefox/*/extensions.json',
                                   '*/.config/mozilla/firefox/*/prefs.js',
                                   '*/.config/mozilla/firefox/*/extensions.json',
                                   '*/Desktop/*Firefox*/*/prefs.js',
                                   '*/Desktop/*Firefox*/*/extensions.json'),
                         'output_types': ['html', 'tsv', 'lava'],
                         'artifact_icon': 'database',
                         'sample_data': {'windows11_arm_firefox_ext_k1_known_20261210': 'Firefox 160.0.1 on Windows 11 (ARM64) | 1 row', 'windows11_arm_firefox_ext_k2_known_20261210': 'Firefox 160.0.1 on Windows 11 (ARM64) | 1 row', 'windows11_arm_firefox_ext_k3_known_20261210': 'Firefox 160.0.1 on Windows 11 (ARM64) | 0 rows'}},
                  'firefoxIndexedDB': {'name': 'Firefox IndexedDB',
                         'description': 'Records from the IndexedDB databases in a Firefox profile\'s origin storage, with origin, database, object store, key and value (decoded to JSON where the format allows), decode status, file references, the add-on ID and name for add-on origins, profile, and source file.',
                         'author': '@AlexisBrignoni, Claude',
                         'creation_date': '2026-09-26',
                         'last_update_date': '2026-12-10',
                         'requirements': 'none',
                         'category': 'Browsers',
                         'platforms': ('Windows', 'macOS', 'Linux'),
                         'notes': 'One row per record in the object_data table of each IndexedDB database, storage/default/<origin>/idb/<name>.sqlite in a Firefox profile. Origin and Database are the origin and name columns of that file\'s database table, and Object Store is the name of the record\'s object store (table definitions: https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/DBSchema.cpp#L91-L129). Key is the record\'s key decoded as Firefox\'s Key.cpp decodes it (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/Key.cpp#L467-L545; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/Key.cpp#L755-L848; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/Key.cpp#L872-L891; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/Key.cpp#L959-L982), written as JSON. Value is the record\'s value, which Firefox stores as a SpiderMonkey structured-clone buffer compressed with raw Snappy (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L19366-L19392); it is decompressed by a decoder written from Google\'s format description (https://github.com/google/snappy/blob/9c28114a38866f6deeaa826db918293bc28ae410/format_description.txt) and read by a reader that follows SpiderMonkey\'s own read loop (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/js/src/vm/StructuredClone.cpp#L4081-L4227; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/js/src/vm/StructuredClone.cpp#L3137-L3451), then written as JSON. A Date is written as {"$date": ...} in UTC, an ArrayBuffer as {"$arraybuffer": ...} in hex, a Map as {"$map": [[key, value], ...]}, a Set as {"$set": [...]}, undefined as {"$undefined": true}, a regular expression as {"$regexp": ..., "flags": ...}, a typed array as {"$typedarray": <the JavaScript class name, for example Uint8Array>, "hex": ...} and a DataView as {"$dataview": ...}, each holding in hex the bytes it views in its ArrayBuffer (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/js/src/vm/StructuredClone.cpp#L2706-L2856; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/js/public/ScalarType.h#L33-L52; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/js/public/experimental/TypedData.h#L49-L61), a number that is not finite as {"$number": ...}, and a reference to an object already read as {"$backref": n}, n being its position in read order; a Boolean, String or Number object is written as its value. Decode Status says whether the value was decoded. A value that uses a part of the format not read here is left blank and Decode Status names what stopped it, for example a Firefox DOM object tag such as SCTAG_DOM_BLOB, a typed array in the version 1 format, which it names by its tag number, 0xFFFF0100 to 0xFFFF0108, a BigInt, an error or saved frame object, or a transfer map (tag lists: https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/js/src/vm/StructuredClone.cpp#L101-L175; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/base/StructuredCloneTags.h#L17-L80). A value Firefox wrote to a separate file because it was over its size threshold is stored as an integer instead of a blob, holding flags in its upper 32 bits and a position in the record\'s file_ids in its lower 32 bits (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/dom/indexedDB/ActorsParent.cpp#L19348-L19362); it is not read here and Decode Status says so. The run log counts each kind of value not decoded. File IDs (as stored) is the file_ids column. What the keys and values record is not established; they are reported as stored. Profile is the folder that holds storage/default in the store\'s path. SQLite WAL files are included. Profiles remain separate; User is blank when source paths do not identify an account. A copy under System/Volumes/Data whose database, and WAL where present, are byte-identical to the copy at the same path outside it is not read again. Public regression cases are independently authored synthetic data. Local private validation details are not published. Linux path coverage is synthetic. A profile copied out by Firefox\'s Refresh is read too: Firefox puts a copy of the old profile folder, under its own name, made unique if taken, inside a Desktop folder named from the resetBackupDirectory string, \'Old %S Data\' in the en-US source with the application name for %S, so the pattern matches a folder on the Desktop whose name contains Firefox, and Profile names the folder a row came from; the located-at list of the report gives the full path of each file. A copy Firefox places in the home folder because no Desktop is available is not matched. Refresh sources: https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L26-L27; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L59-L96; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/locales/en-US/chrome/mozapps/profile/profileSelection.properties#L55-L56.'
                                  ' The .config/mozilla/firefox location is listed beside .mozilla/firefox. In known data (ubuntu2604_arm64_firefox_xdg_known_20261031) neither location held this file, so this artifact was not exercised there.'
                                  " Add-on ID and Add-on Name are looked up only for an origin of the form moz-extension://<UUID>, with or without a ^ and origin attributes after it. Firefox gives each add-on a UUID for its moz-extension origin and keeps a JSON map of add-on ID to UUID in the extensions.webextensions.uuids pref (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L343-L409). The map is read from the same profile's prefs.js, whose user_pref strings are decoded following Firefox's pref parser, and the escapes Firefox writes are read the same way (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/modules/libpref/Preferences.cpp#L451-L497; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/modules/libpref/Preferences.cpp#L3963-L3964; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/modules/libpref/parser/src/lib.rs#L855-L974), and Add-on Name is the add-on's defaultLocale name in the same profile's extensions.json. Both are blank for any other origin, for a UUID the profile's map does not hold, and when the profile's prefs.js is missing or cannot be read; Add-on Name is blank when extensions.json is missing or unreadable, has no entry for the ID, the entry has no defaultLocale name, or the ID is listed more than once (once per install location) with names that differ. When an add-on is removed Firefox deletes its map entry unless extensions.webextensions.keepUuidOnUninstall is set (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/Extension.sys.mjs#L651-L654), so, unless that pref was set, a store left behind by a removed add-on gets blanks. By default, an add-on's storage.local data is the IndexedDB database webExtensions-storage-local under its origin with ^userContextId=4294967295 (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L25-L35; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionStorageIDB.sys.mjs#L789-L793; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/modules/libpref/init/all.js#L3134-L3135). Add-on ID and Add-on Name come from prefs.js and extensions.json in the store's own profile folder; comments in prefs.js are skipped and only a complete user_pref statement is read, and the prefs.js and extensions.json files that named an add-on are added to the artifact's list of source files. Known data windows11_arm_firefox_ext_k1, k2 and k3_known_20261210 (Firefox 160.0.1 on Windows 11, OneTab, Tab Session Manager and Obsidian Web Clipper installed from addons.mozilla.org, no account; k2 is k1 after Clear Recent History with When set to Everything and the default boxes, k3 is k2 after the three add-ons were removed): 37 rows on k1 and 39 on k2, every one from an add-on origin and every one with Add-on ID and Add-on Name filled (OneTab 28, Tab Session Manager 5 on k1 and 7 on k2, Obsidian Web Clipper 4), from each add-on's storage.local database and from one other database under each of OneTab's and Tab Session Manager's own origin. On those rows Decode Status held Decoded on all rows, File IDs (as stored) held no value (no record was stored in a file), and Profile and User held one value each (one profile). Removal deleted the add-ons' storage folders and their map entries (k3, no row).",
                         'paths': ('*/Library/Application Support/Firefox/Profiles/*/storage/default/*/idb/*.sqlite*',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/storage/default/*/idb/*.sqlite*',
                                   '*/.mozilla/firefox/*/storage/default/*/idb/*.sqlite*',
                                   '*/.config/mozilla/firefox/*/storage/default/*/idb/*.sqlite*',
                                   '*/Desktop/*Firefox*/*/storage/default/*/idb/*.sqlite*',
                                   '*/Library/Application Support/Firefox/Profiles/*/prefs.js',
                                   '*/Library/Application Support/Firefox/Profiles/*/extensions.json',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/prefs.js',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/extensions.json',
                                   '*/.mozilla/firefox/*/prefs.js',
                                   '*/.mozilla/firefox/*/extensions.json',
                                   '*/.config/mozilla/firefox/*/prefs.js',
                                   '*/.config/mozilla/firefox/*/extensions.json',
                                   '*/Desktop/*Firefox*/*/prefs.js',
                                   '*/Desktop/*Firefox*/*/extensions.json'),
                         'output_types': ['html', 'tsv', 'lava'],
                         'artifact_icon': 'database',
                         'sample_data': {'windows11_arm_firefox_ext_k1_known_20261210': 'Firefox 160.0.1 on Windows 11 (ARM64) | 37 rows', 'windows11_arm_firefox_ext_k2_known_20261210': 'Firefox 160.0.1 on Windows 11 (ARM64) | 39 rows', 'windows11_arm_firefox_ext_k3_known_20261210': 'Firefox 160.0.1 on Windows 11 (ARM64) | 0 rows'}},
                  'firefoxSessionStore': {'name': 'Firefox Session Store',
                         'description': "Tabs recorded in a Firefox profile's session store files (open tabs, recently closed tabs and windows, and tab groups), one row per tab history entry, with last accessed and closed times, URL, title, container, session file, profile and source file.",
                         'author': '@AlexisBrignoni, Claude',
                         'creation_date': '2026-09-26',
                         'last_update_date': '2026-09-26',
                         'requirements': 'none',
                         'category': 'Browsers',
                         'platforms': ('Windows', 'macOS', 'Linux'),
                         'notes': "One row per session history entry of each tab in each session file of a Firefox profile: sessionstore.jsonlz4 in the profile folder, and previous.jsonlz4, recovery.jsonlz4, recovery.baklz4 and upgrade.jsonlz4-<platform build ID> in its sessionstore-backups folder (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/sessionstore/SessionFile.sys.mjs#L73-L121; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/sessionstore/SessionFile.sys.mjs#L129-L142). Older Firefox versions wrote the same files uncompressed with .js and .bak names (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/sessionstore/SessionFile.sys.mjs#L187-L189; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/sessionstore/SessionFile.sys.mjs#L211-L220), and those are read too. Each file is a separate copy of the session state, so one tab can appear in several files; Session File names the file a row came from. A compressed file holds the bytes mozLz40, the uncompressed size and one LZ4 block (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/xpcom/ioutils/IOUtils.h#L748-L766; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/xpcom/ioutils/IOUtils.cpp#L2661-L2710), decompressed by a decoder written from the LZ4 block format description (https://github.com/lz4/lz4/blob/0774d05537f9762f838f7ab541b7765f1a729cb5/doc/lz4_Block_format.md#L25-L136). Scope says where the tab sits in the state: Open tab is a window's tabs, Closed tab a window's _closedTabs, Tab in closed window and Closed tab in closed window the same two lists in _closedWindows, and Tab in closed group and Tab in saved group the tabs of closed and saved tab groups. The prefix Last session: marks tabs in lastSessionState, the previous session Firefox keeps in the file while its restore is deferred (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/sessionstore/SessionStore.sys.mjs#L5733-L5736). Structure definitions: https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/sessionstore/SessionStore.sys.mjs#L10-L86; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/sessionstore/TabState.sys.mjs#L7-L101; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/sessionstore/TabGroupState.sys.mjs#L10-L73. Last Accessed is the tab's lastAccessed, which the definition describes as when the tab was last selected, and Closed At the closedAt of the closed tab, of the window for a tab in a closed window, or of the group for a group tab that has none of its own; the definitions give both as Date.now() values, milliseconds since 1970. Session Updated is session.lastUpdate, the Date.now() value taken when the state was collected (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/sessionstore/SessionStore.sys.mjs#L5711-L5724). Window and Position are 1-based positions in the lists the file holds, and Window is blank for a saved group; the definition gives a window's closed tabs most recently closed first. Entry is the 1-based position in the tab's entries, which the definition gives oldest first, and Current Entry is Yes for the entry the tab's 1-based index names. URL, Title and Original URI are the entry's url, title and originalURI (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/modules/sessionstore/SessionHistory.sys.mjs#L153-L174). User Interaction (as stored) is the entry's hasUserInteraction, copied from session history (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/modules/sessionstore/SessionHistory.sys.mjs#L248); what it records is not established here. Subframe entries, held in an entry's children (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/modules/sessionstore/SessionHistory.sys.mjs#L275-L286), are not reported. Container ID is the tab's userContextId, 0 for the default container. Pinned and Hidden are the tab's pinned and hidden values as stored, blank when the file omits them. Tab Group is the name of the tab's group, blank for a tab that belongs to none. Form data, scroll positions, session storage and cookies the file holds are not reported. Profile is the folder that holds the file, or the folder above sessionstore-backups for a backup. Profiles remain separate; User is blank when source paths do not identify an account. A copy of a file under System/Volumes/Data that is byte-identical to the file at the same path outside it is not read again. Public regression cases are independently authored synthetic data. Local private validation details are not published. Windows path coverage is synthetic. Linux rows were read from both .mozilla/firefox and .config/mozilla/firefox in known data (ubuntu2604_arm64_firefox_xdg_known_20261031). In that data Firefox 159, run in an empty home, created its profile under .config/mozilla/firefox; in a home where Firefox 146 had already created .mozilla/firefox, Firefox 159 kept that folder and created its own new profile there too. Firefox 159 uses .mozilla when that folder exists or MOZ_LEGACY_HOME is set, and otherwise XDG_CONFIG_HOME or .config (https://github.com/mozilla-firefox/firefox/blob/9a2dc53c369c7ae5172018b35988e1d2ffeff402/toolkit/xre/nsXREDirProvider.cpp#L1471-L1500). A profile copied out by Firefox's Refresh is read too: Firefox puts a copy of the old profile folder, under its own name, made unique if taken, inside a Desktop folder named from the resetBackupDirectory string, 'Old %S Data' in the en-US source with the application name for %S, so the pattern matches a folder on the Desktop whose name contains Firefox, and Profile names the folder a row came from; the located-at list of the report gives the full path of each file. A copy Firefox places in the home folder because no Desktop is available is not matched. Refresh sources: https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L26-L27; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L59-L96; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/locales/en-US/chrome/mozapps/profile/profileSelection.properties#L55-L56.",
                         'paths': ('*/Library/Application Support/Firefox/Profiles/*/sessionstore.js*',
                                   '*/Library/Application Support/Firefox/Profiles/*/sessionstore-backups/*',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/sessionstore.js*',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/sessionstore-backups/*',
                                   '*/.mozilla/firefox/*/sessionstore.js*',
                                   '*/.config/mozilla/firefox/*/sessionstore.js*',
                                   '*/.mozilla/firefox/*/sessionstore-backups/*',
                                   '*/.config/mozilla/firefox/*/sessionstore-backups/*',
                                   '*/Desktop/*Firefox*/*/sessionstore.js*',
                                   '*/Desktop/*Firefox*/*/sessionstore-backups/*'),
                         'output_types': 'standard',
                         'artifact_icon': 'browser',
                         'sample_data': {
                             'ubuntu2604_arm64_firefox_xdg_known_20261031': 'Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 4 rows',
                         }},
                  'firefoxSavedLogins': {'name': 'Firefox Saved Logins',
                         'description': "Saved logins in a Firefox profile's logins.json, logins-backup.json and logins.db, with creation, last use and change times, use count, site and form fields; the encrypted username and password are not reported.",
                         'author': '@AlexisBrignoni, Claude',
                         'creation_date': '2026-09-26',
                         'last_update_date': '2026-09-26',
                         'requirements': 'none',
                         'category': 'Browsers',
                         'platforms': ('Windows', 'macOS', 'Linux'),
                         'notes': "One row per saved login in each Firefox profile's logins.json, its backup copy logins-backup.json, and the local table loginsL and mirror table loginsM of logins.db; Store names which one the row came from (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/passwordmgr/storage-json.sys.mjs#L105-L118; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/passwordmgr/LoginStore.sys.mjs#L117-L119; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/passwordmgr/storage-rust.sys.mjs#L458-L459). Firefox opens both logins.json and logins.db at startup and a migrator picks the store it uses (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/passwordmgr/storage-desktop.sys.mjs#L22-L39); this artifact reads both, and GUID is the value Firefox uses to identify a login (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/passwordmgr/nsILoginMetaInfo.idl#L20-L28). The logins.json fields hostname and formSubmitURL are reported as Origin and Form Action Origin, the names Firefox gives those values when it writes them (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/passwordmgr/storage-json.sys.mjs#L288-L308). Time Created, Time Last Used, Time Password Changed and Breach Alert Dismissed are timeCreated, timeLastUsed, timePasswordChanged and timeLastBreachAlertDismissed, which Firefox defines in Unix epoch milliseconds as the login's first creation, the last time it was submitted in a form or used to begin an HTTP auth session, the last time it was modified, which counts a change of username as well as of password, and the last time the user dismissed its breach alert, blank if it was never dismissed (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/passwordmgr/nsILoginMetaInfo.idl#L30-L59). Times Used is timesUsed, the number of times the login was submitted in a form or used to begin an HTTP auth session. The logins.db schema also stores its times in milliseconds (https://github.com/mozilla/application-services/blob/7f0fd9266205f4d88c657fa2e65a94c020f87963/components/logins/src/schema.rs#L99-L113). HTTP Realm is blank for a login obtained from an HTML form, and Form Action Origin for one obtained from HTTP or FTP authentication (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/passwordmgr/nsILoginInfo.idl#L36-L65). Local Modified is loginsL.local_modified, when the record was changed locally, blank if it never was; Server Modified is loginsM.server_modified, the most recent server modification time seen for the record; Deleted (as stored) is loginsL.is_deleted, set on a tombstone; Sync Status is loginsL.sync_status with its name, 0 Synced, 1 Changed and 2 New; and Mirror Overridden (as stored) is loginsM.is_overridden, set when the mirror copy is to be ignored in favour of loginsL (https://github.com/mozilla/application-services/blob/7f0fd9266205f4d88c657fa2e65a94c020f87963/components/logins/src/schema.rs#L28-L73). Local Modified, Server Modified, Deleted (as stored), Sync Status and Mirror Overridden (as stored) are blank on rows from logins.json, which has no such fields, and each is blank on rows from the logins.db table that lacks it. The encrypted username and password are not reported and not decrypted. Profile is the folder that holds the file. Profiles remain separate; User is blank when source paths do not identify an account. A copy of a file under System/Volumes/Data that, with its WAL where present, is byte-identical to the file at the same path outside it is not read again. Public regression cases are independently authored synthetic data. Local private validation details are not published. Windows and Linux path coverage is synthetic. A profile copied out by Firefox's Refresh is read too: Firefox puts a copy of the old profile folder, under its own name, made unique if taken, inside a Desktop folder named from the resetBackupDirectory string, 'Old %S Data' in the en-US source with the application name for %S, so the pattern matches a folder on the Desktop whose name contains Firefox, and Profile names the folder a row came from; the located-at list of the report gives the full path of each file. A copy Firefox places in the home folder because no Desktop is available is not matched. Refresh sources: https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L26-L27; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/xre/ProfileReset.cpp#L59-L96; https://github.com/mozilla-firefox/firefox/blob/3682546ac2c02610537306ca16849de2c24aea45/toolkit/locales/en-US/chrome/mozapps/profile/profileSelection.properties#L55-L56."
                                  ' The .config/mozilla/firefox location, where Firefox 159 put a new profile in known data (ubuntu2604_arm64_firefox_xdg_known_20261031), is matched beside .mozilla/firefox. In that data this artifact read no rows from either location; the matched stores held no records.',
                         'paths': ('*/Library/Application Support/Firefox/Profiles/*/logins.db*',
                                   '*/Library/Application Support/Firefox/Profiles/*/logins*.json',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/logins.db*',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/logins*.json',
                                   '*/.mozilla/firefox/*/logins.db*',
                                   '*/.config/mozilla/firefox/*/logins.db*',
                                   '*/.mozilla/firefox/*/logins*.json',
                                   '*/.config/mozilla/firefox/*/logins*.json',
                                   '*/Desktop/*Firefox*/*/logins.db*',
                                   '*/Desktop/*Firefox*/*/logins*.json'),
                         'output_types': 'standard',
                         'artifact_icon': 'key',
                         'sample_data': {}},
                  'firefoxTelemetryAddons': {'name': 'Firefox Telemetry Add-ons',
                         'description': "Add-ons listed in the pings of a Firefox profile's local telemetry archive, one row per add-on per ping, with the ping's creation time and the add-on's version. Pings from older Firefox versions also give the add-on's name, install day and update day.",
                         'author': '@AlexisBrignoni, Claude',
                         'creation_date': '2026-12-11',
                         'last_update_date': '2026-12-11',
                         'requirements': 'none',
                         'category': 'Browsers',
                         'platforms': ('Windows', 'macOS', 'Linux'),
                         'notes': "One row per add-on per archived telemetry ping of a Firefox profile. Firefox keeps a copy of each telemetry ping it builds in datareporting/archived/<YYYY-MM>/<creation time in ms>.<ping ID>.<type>.jsonlz4 (Firefox's archive scan also accepts .json) when toolkit.telemetry.archive.enabled is set, which it is by default, and removes archived pings older than 60 days or past 120 MB (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryStorage.sys.mjs#L16; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryStorage.sys.mjs#L35-L38; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryStorage.sys.mjs#L680-L706; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryStorage.sys.mjs#L1927; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryStorage.sys.mjs#L2128-L2139; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryArchive.sys.mjs#L61-L66; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/app/profile/firefox.js#L2600). In known data (windows11_arm_firefox_ext_k1_known_20261210, windows11_arm_firefox_ext_k2_known_20261210 and windows11_arm_firefox_ext_k3_known_20261210) a deletion-request ping, which Firefox sends when data upload is turned off (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryControllerParent.sys.mjs#L1020-L1023), was archived before the other pings, and later pings were still archived: turning upload off did not stop the local archive there. Ping Created is the ping's creationDate in UTC, the same instant the file name carries, which is used when creationDate is missing or cannot be read as a time with a zone. Ping Type is the ping's type, or the type in the file name when the ping has none. Ping Reason is payload.info.reason. A first-shutdown ping is a copy of the shutdown main ping of a profile's first session (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/pings/TelemetrySession.sys.mjs#L1034-L1065), so its rows repeat that ping's. Two lists are read. payload.info.addons, in main pings, lists the enabled add-ons as ID:version pairs with each value percent-encoded (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/pings/TelemetrySession.sys.mjs#L606-L609; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/pings/TelemetrySession.sys.mjs#L1153-L1155; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/mozapps/extensions/internal/XPIProvider.sys.mjs#L168-L179; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/mozapps/extensions/internal/XPIProvider.sys.mjs#L644-L646; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/mozapps/extensions/internal/XPIProvider.sys.mjs#L1819-L1827; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/mozapps/extensions/internal/XPIProvider.sys.mjs#L3091-L3106); IDs and versions are decoded. When either value of a pair does not decode as UTF-8, both are reported as stored. Firefox refreshes that list when an add-on is loaded or unloaded after startup, and at startup in builds with the crash reporter (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/mozapps/extensions/internal/XPIProvider.sys.mjs#L2116-L2128; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/mozapps/extensions/internal/XPIProvider.sys.mjs#L2165-L2168; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/mozapps/extensions/internal/XPIProvider.sys.mjs#L2793-L2806). Only enabled add-ons are listed, so an add-on missing from a later ping's list was not enabled when Firefox last refreshed it. Firefox does not set the list in safe mode (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/mozapps/extensions/internal/XPIProvider.sys.mjs#L3091-L3095), so a ping with no rows does not show that add-ons were removed. A row does not say when an add-on was installed. environment.addons.activeAddons and environment.addons.theme, which pings carried until the fields were removed from the Firefox source on 2026-08-24 (https://github.com/mozilla-firefox/firefox/commit/c7f5b0e32802ae9a3f7dfe5d9af528a8031bda15), give Name, Install Day, Update Day, Type, System (as stored) and Foreign Install (as stored), from the add-on's name, installDay, updateDay, type, isSystem and foreignInstall; a JSON true or false in the last two is shown as True or False and any other stored value blank (https://github.com/mozilla-firefox/firefox/blob/8be22887605524377b2efdb9c23b893d6d5f5803/toolkit/mozapps/extensions/AddonManager.sys.mjs#L5199-L5285; https://github.com/mozilla-firefox/firefox/blob/8be22887605524377b2efdb9c23b893d6d5f5803/toolkit/components/telemetry/docs/data/environment.md#L251-L288). Install Day and Update Day are whole days since 1970 counted in UTC (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryUtils.sys.mjs#L123-L125), blank where Firefox wrote 0, which it does when an add-on has no valid date, as built-in add-ons do; In the environment lists Firefox cuts name and version to 100 characters (https://github.com/mozilla-firefox/firefox/blob/8be22887605524377b2efdb9c23b893d6d5f5803/toolkit/mozapps/extensions/AddonManager.sys.mjs#L195). Version lists every version the ping gives for the add-on, separated by '; '. Listed In names the lists that hold the add-on: info.addons, environment, or environment theme for the active theme. Known data: on k3, the IDs and versions of the three test add-ons are in the main and first-shutdown pings made before they were removed and absent from the main ping made after, and extensions.json no longer lists them. Name, Install Day, Update Day, Type, System (as stored) and Foreign Install (as stored) were blank on every k1, k2 and k3 row, because the Firefox 160 pings there carry no environment add-on list. On ubuntu2604_arm64_firefox_xdg_known_20261031 one Firefox 146 update ping gave 8 rows from environment only: 7 add-ons with System (as stored) True, each with installDay and updateDay 0, so Install Day and Update Day were blank, and the default theme as environment theme, with Install Day and Update Day 2026-10-31, the day that data was made. Not read: pending pings in saved-telemetry-pings (on k1, k2 and k3 it held only the deletion-request ping), Glean's own store in datareporting/glean, and crashes/store.json.mozlz4 (no crashes recorded on k1, k2 and k3). Uniform columns in that known data: Profile and User held one value per image (one profile, with account kd on k1, k2 and k3 and ffxdg_upgraded on the Ubuntu data); Ping Reason held one value, shutdown, on k1, k2 and k3, and was empty on every Ubuntu row, whose update ping has no payload.info; Listed In held one value, info.addons, on k1, k2 and k3; Ping Created held one value on k1, where the two pings that gave rows were made at the same instant, and on the Ubuntu data, which has one ping; on the Ubuntu rows Ping Type held one value, update, and Foreign Install (as stored) one value, False; and Install Day and Update Day were identical on every Ubuntu row (both blank on 7 rows, both 2026-10-31 on 1). Profile is the profile folder; User is blank when paths do not identify an account. A copy under System/Volumes/Data that is byte-identical to the file at the same path outside it is not read again. Rows came from the Windows and Linux .mozilla/firefox paths in known data. The macOS and Refresh-copy patterns are checked by pattern-match tests only. The .config/mozilla/firefox pattern is not exercised.",
                         'paths': ('*/Library/Application Support/Firefox/Profiles/*/datareporting/archived/*/*.json*',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/datareporting/archived/*/*.json*',
                                   '*/.mozilla/firefox/*/datareporting/archived/*/*.json*',
                                   '*/.config/mozilla/firefox/*/datareporting/archived/*/*.json*',
                                   '*/Desktop/*Firefox*/*/datareporting/archived/*/*.json*'),
                         'output_types': 'standard',
                         'artifact_icon': 'package',
                         'sample_data': {
                             'windows11_arm_firefox_ext_k1_known_20261210': 'Firefox 160 on Windows 11 (ARM64) | 20 rows',
                             'windows11_arm_firefox_ext_k2_known_20261210': 'Firefox 160 on Windows 11 (ARM64) | 30 rows',
                             'windows11_arm_firefox_ext_k3_known_20261210': 'Firefox 160 on Windows 11 (ARM64) | 37 rows',
                             'ubuntu2604_arm64_firefox_xdg_known_20261031': 'Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 8 rows',
                         }},
                  'firefoxTelemetryToolbarChanges': {'name': 'Firefox Telemetry Toolbar Changes',
                         'description': "Toolbar widget changes counted in the pings of a Firefox profile's local telemetry archive, including add-on buttons added or removed when an add-on was installed, disabled or removed, with the ping's creation time and subsession length.",
                         'author': '@AlexisBrignoni, Claude',
                         'creation_date': '2026-12-11',
                         'last_update_date': '2026-12-11',
                         'requirements': 'none',
                         'category': 'Browsers',
                         'platforms': ('Windows', 'macOS', 'Linux'),
                         'notes': "One row per key of the browser.ui.customized_widgets keyed scalar in each archived telemetry ping (payload.processes.parent.keyedScalars), the copy Firefox keeps of the Glean metric of the same name (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/modules/metrics.yaml#L838-L853; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/Scalars.yaml#L939-L955). Firefox keeps a copy of each telemetry ping it builds in datareporting/archived/<YYYY-MM>/<creation time in ms>.<ping ID>.<type>.jsonlz4 (Firefox's archive scan also accepts .json) when toolkit.telemetry.archive.enabled is set, which it is by default, and removes archived pings older than 60 days or past 120 MB (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryStorage.sys.mjs#L16; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryStorage.sys.mjs#L35-L38; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryStorage.sys.mjs#L680-L706; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryStorage.sys.mjs#L1927; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryStorage.sys.mjs#L2128-L2139; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryArchive.sys.mjs#L61-L66; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/app/profile/firefox.js#L2600). In known data (windows11_arm_firefox_ext_k1_known_20261210, windows11_arm_firefox_ext_k2_known_20261210 and windows11_arm_firefox_ext_k3_known_20261210) a deletion-request ping, which Firefox sends when data upload is turned off (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/app/TelemetryControllerParent.sys.mjs#L1020-L1023), was archived before the other pings, and later pings were still archived: turning upload off did not stop the local archive there. Ping Created is the ping's creationDate in UTC, the same instant the file name carries, which is used when creationDate is missing or cannot be read as a time with a zone. Ping Type is the ping's type, or the type in the file name when the ping has none. Ping Reason is payload.info.reason. A first-shutdown ping is a copy of the shutdown main ping of a profile's first session (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/pings/TelemetrySession.sys.mjs#L1034-L1065), so its rows repeat that ping's. Firefox writes each key as widget_action_from area_to area_reason and counts how often it happened (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/modules/BrowserUsageTelemetry.sys.mjs#L1198-L1250). Widget, Action, From Area, To Area, Reason and Count are those parts, split at the first four underscores: Firefox turns underscores in a widget ID into hyphens (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/modules/BrowserUsageTelemetry.sys.mjs#L225-L270) and its area names have none (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/modules/BrowserUsageTelemetry.sys.mjs#L119-L141). A key without five parts is reported whole in Widget. na is written when Firefox has no area for that side: an add has From Area na and a remove has To Area na. An area outside the list Firefox reports is also written as na. For a toolbar's own visibility key, From Area and To Area hold the toolbar's state, not an area (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/modules/BrowserUsageTelemetry.sys.mjs#L1168-L1196). Firefox records Reason addon for an add-on's toolbar button when the button is created other than at Firefox startup, and when the add-on is disabled, uninstalled, or updated to a version without a button, and only when the button's recorded position changed, so a disable followed by an uninstall gives one key, not two (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/extensions/parent/ext-browserAction.js#L153-L182; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/extensions/parent/ext-browserAction.js#L473-L483). Widget for an add-on is built from the add-on ID: lowercased, characters other than letters, digits, underscore and hyphen replaced by underscores, then underscores by hyphens (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionCommon.sys.mjs#L201-L205; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/modules/BrowserUsageTelemetry.sys.mjs#L225-L270), so it cannot be turned back into the add-on ID. Firefox clears the scalar when a ping starts a new subsession (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/pings/TelemetrySession.sys.mjs#L520-L530); a shutdown ping does not clear it. In known data the main ping of the next session did not repeat the earlier keys. Subsession Length (s) is payload.info.subsessionLength, the length of that subsession in whole seconds on a monotonic clock (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/pings/TelemetrySession.sys.mjs#L597-L603). Firefox documents that this clock can differ from wall time and does not advance during sleep on macOS and Linux (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/telemetry/docs/data/main-ping.md#L77-L96), so it is an approximate bound on how long before Ping Created the change happened, not an exact one. Known data: on k3, the main ping made after the three test add-ons were removed holds remove keys from nav-bar-end with Reason addon for their three widgets, with Subsession Length 61, and the pings made after they were installed hold add keys into unified-extensions-area. On ubuntu2604_arm64_firefox_xdg_known_20261031 the only archived ping is an update ping, which carries no scalars, so there were no rows. Uniform columns in that known data: Profile and User held one value (one profile, account kd); Ping Reason, Reason and Count each held one value on every row, shutdown, addon and 1; and on k1 and k2 the only keys are the add keys of the first session's main ping and its first-shutdown copy, so on their rows Action, From Area, To Area, Ping Created and Subsession Length (s) each held one value: add, na, unified-extensions-area, one instant and 247. Profile is the profile folder; User is blank when paths do not identify an account. A copy under System/Volumes/Data that is byte-identical to the file at the same path outside it is not read again. Rows came from the Windows path in known data. One ping under the Linux .mozilla/firefox path was read and held no such keys. The macOS and Refresh-copy patterns are checked by pattern-match tests only. The .config/mozilla/firefox pattern is not exercised.",
                         'paths': ('*/Library/Application Support/Firefox/Profiles/*/datareporting/archived/*/*.json*',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/datareporting/archived/*/*.json*',
                                   '*/.mozilla/firefox/*/datareporting/archived/*/*.json*',
                                   '*/.config/mozilla/firefox/*/datareporting/archived/*/*.json*',
                                   '*/Desktop/*Firefox*/*/datareporting/archived/*/*.json*'),
                         'output_types': 'standard',
                         'artifact_icon': 'tool',
                         'sample_data': {
                             'windows11_arm_firefox_ext_k1_known_20261210': 'Firefox 160 on Windows 11 (ARM64) | 6 rows',
                             'windows11_arm_firefox_ext_k2_known_20261210': 'Firefox 160 on Windows 11 (ARM64) | 6 rows',
                             'windows11_arm_firefox_ext_k3_known_20261210': 'Firefox 160 on Windows 11 (ARM64) | 9 rows',
                             'ubuntu2604_arm64_firefox_xdg_known_20261031': 'Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 0 rows',
                         }},
                  'firefoxToolbarLayout': {'name': 'Firefox Toolbar Layout',
                         'description': "Add-on toolbar buttons recorded in a Firefox profile's saved toolbar layout (browser.uiCustomization.state in prefs.js), with whether an add-on in extensions.json produces each button's ID.",
                         'author': '@AlexisBrignoni, Claude',
                         'creation_date': '2026-12-11',
                         'last_update_date': '2026-12-11',
                         'requirements': 'none',
                         'category': 'Browsers',
                         'platforms': ('Windows', 'macOS', 'Linux'),
                         'notes': "One row per add-on toolbar button in the browser.uiCustomization.state pref of a profile's prefs.js, the JSON in which Firefox saves its toolbar layout (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/customizableui/CustomizableUI.sys.mjs#L33; https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/customizableui/CustomizableUI.sys.mjs#L3984-L3994). placements maps each toolbar area to its widget IDs in order, and seen lists widgets Firefox has already placed once, so that it does not put them back in their default place (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/customizableui/CustomizableUI.sys.mjs#L136-L141). Only widget IDs ending in -browser-action, the suffix Firefox adds to an add-on's toolbar button (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/browser/components/extensions/parent/ext-browserAction.js#L44-L46), are reported. Area and Position are the area and the 1-based position in it; both are blank for a widget that is in seen but in no area. In Seen List is Yes when seen lists the widget. The widget ID is built from the add-on ID by lowercasing it and replacing characters other than letters, digits, underscore and hyphen with underscores, which Firefox notes can collide (https://github.com/mozilla-firefox/firefox/blob/c32abda0190531351e22da36334f18f9e994d474/toolkit/components/extensions/ExtensionCommon.sys.mjs#L201-L205). Add-on In extensions.json is Yes when exactly one add-on in the extensions.json beside prefs.js produces the widget ID, and Add-on ID then names it; No when none does; Several add-ons when more than one does; and Not read when extensions.json is absent, could not be read, or holds no addons list. prefs.js is read with the same reader as the add-on names in Firefox Local Storage and Firefox IndexedDB. The layout holds no times. Known data: on k1 and k2 the three test add-ons' widgets were in nav-bar and seen with Add-on In extensions.json Yes; on k3, after the add-ons were removed, the same three widgets were still in nav-bar and seen, with Add-on In extensions.json No. On ubuntu2604_arm64_firefox_xdg_known_20261031 no prefs.js held an add-on widget, so there were no rows. Uniform columns in that known data: Profile and User held one value (one profile, account kd); Area was nav-bar and In Seen List Yes on every row; Add-on In extensions.json was Yes on every k1 and k2 row and No on every k3 row, where Add-on ID was therefore empty on every row. Profile is the profile folder; User is blank when paths do not identify an account. A copy under System/Volumes/Data that is byte-identical to the file at the same path outside it is not read again. Rows came from the Windows path in known data. prefs.js under the Linux .mozilla/firefox and .config/mozilla/firefox paths was read there and held no add-on widget. The macOS and Refresh-copy patterns are checked by pattern-match tests only.",
                         'paths': ('*/Library/Application Support/Firefox/Profiles/*/prefs.js',
                                   '*/Library/Application Support/Firefox/Profiles/*/extensions.json',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/prefs.js',
                                   '*/AppData/Roaming/Mozilla/Firefox/Profiles/*/extensions.json',
                                   '*/.mozilla/firefox/*/prefs.js',
                                   '*/.mozilla/firefox/*/extensions.json',
                                   '*/.config/mozilla/firefox/*/prefs.js',
                                   '*/.config/mozilla/firefox/*/extensions.json',
                                   '*/Desktop/*Firefox*/*/prefs.js',
                                   '*/Desktop/*Firefox*/*/extensions.json'),
                         'output_types': 'standard',
                         'artifact_icon': 'tool',
                         'sample_data': {
                             'windows11_arm_firefox_ext_k1_known_20261210': 'Firefox 160 on Windows 11 (ARM64) | 3 rows',
                             'windows11_arm_firefox_ext_k2_known_20261210': 'Firefox 160 on Windows 11 (ARM64) | 3 rows',
                             'windows11_arm_firefox_ext_k3_known_20261210': 'Firefox 160 on Windows 11 (ARM64) | 3 rows',
                             'ubuntu2604_arm64_firefox_xdg_known_20261031': 'Firefox 146.0 and 159.0 on Ubuntu 26.04 (aarch64) | 0 rows',
                         }}}

from scripts import firefox
from scripts import firefox_indexeddb
from scripts import firefox_logins
from scripts import firefox_session
from scripts import firefox_settings
from scripts import firefox_telemetry
from scripts.ilapfuncs import artifact_processor


@artifact_processor
def firefoxVisits(context):
    data_headers = (('Visit Time', 'datetime'),
     'Visit ID',
     'Place ID',
     'URL',
     'Title',
     'Transition Code',
     'Transition',
     'Source Code (as stored)',
     'Referring Visit ID',
     'Referring URL',
     'Profile',
     'User')
    data_list, source_path = firefox.read_artifact(
        context, 'places.sqlite', firefox.visits, 'Firefox Visits')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxInputHistory(context):
    data_headers = (('Page Last Visit (UTC)', 'datetime'),
     'Entered Text (as stored)',
     'URL',
     'Title',
     'Use Count (as stored)',
     'Place ID',
     'Profile',
     'User')
    data_list, source_path = firefox.read_artifact(
        context, 'places.sqlite', firefox.input_history, 'Firefox Input History')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxDownloads(context):
    data_headers = (('End Time', 'datetime'),
     ('Annotation Added', 'datetime'),
     ('Annotation Modified', 'datetime'),
     'Place ID',
     'URL',
     'Destination URI',
     'State Code',
     'State',
     'File Size (bytes)',
     'Deleted Flag (as stored)',
     'Metadata Status',
     'Metadata JSON',
     'Profile',
     'User')
    data_list, source_path = firefox.read_artifact(
        context, 'places.sqlite', firefox.downloads, 'Firefox Downloads')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxBookmarks(context):
    data_headers = (('Added Time', 'datetime'),
     ('Modified Time', 'datetime'),
     'Bookmark ID',
     'GUID',
     'Title',
     'URL',
     'Folder Path',
     'Position',
     'Profile',
     'User')
    data_list, source_path = firefox.read_artifact(
        context, 'places.sqlite', firefox.bookmarks, 'Firefox Bookmarks')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxCookies(context):
    data_headers = (('Last Accessed', 'datetime'),
     ('Created', 'datetime'),
     ('Updated', 'datetime'),
     ('Expires', 'datetime'),
     'Cookie ID',
     'Host',
     'Path',
     'Name',
     'Value',
     'Origin Attributes',
     'Secure Flag (as stored)',
     'HTTP Only Flag (as stored)',
     'SameSite Code (as stored)',
     'Profile',
     'User')
    data_list, source_path = firefox.read_artifact(
        context, 'cookies.sqlite', firefox.cookies, 'Firefox Cookies')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxFormHistory(context):
    data_headers = (('Last Used', 'datetime'),
     ('First Used', 'datetime'),
     'Entry ID',
     'GUID',
     'Field Name',
     'Value',
     'Times Used',
     'Sources (JSON)',
     'Profile',
     'User')
    data_list, source_path = firefox.read_artifact(
        context, 'formhistory.sqlite', firefox.form_history, 'Firefox Form History')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxInteractions(context):
    data_headers = (('Created', 'datetime'),
     ('Updated', 'datetime'),
     'Interaction ID',
     'Place ID',
     'URL',
     'Title',
     'Referring URL',
     'View Time (ms)',
     'Typing Time (ms)',
     'Keypress Count',
     'Scrolling Time (ms)',
     'Scrolling Distance (pixels)',
     'Document Type (as stored)',
     'Profile',
     'User')
    data_list, source_path = firefox.read_artifact(
        context, 'places.sqlite', firefox.interactions, 'Firefox Page Interactions')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxFavicons(context):
    data_headers = (('Icon Expires', 'datetime'),
     ('Link Expires', 'datetime'),
     'Page URL',
     'Icon URL',
     'Width',
     'Root (as stored)',
     'Flags (as stored)',
     'Icon Size (bytes)',
     'Icon ID',
     'Profile',
     'User')
    data_list, source_path = firefox.read_artifact(
        context, 'favicons.sqlite', firefox.favicons, 'Firefox Favicons')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxLocalStorage(context):
    data_headers = ('Origin',
     'Add-on ID',
     'Add-on Name',
     'Key',
     'Value',
     'UTF-16 Length (as stored)',
     'Conversion Type (as stored)',
     'Compression Type (as stored)',
     'Stored Size (bytes)',
     'Profile',
     'User')
    names = firefox_settings.extension_names(context)
    data_list, source_path = firefox.read_local_storage(context, 'Firefox Local Storage', names)
    return data_headers, data_list, '\n'.join(filter(None, [source_path] + sorted(names.used)))


@artifact_processor
def firefoxIndexedDB(context):
    data_headers = ('Origin',
     'Add-on ID',
     'Add-on Name',
     'Database',
     'Object Store',
     'Key',
     'Value',
     'Decode Status',
     'File IDs (as stored)',
     'Profile',
     'User')
    names = firefox_settings.extension_names(context)
    data_list, source_path = firefox_indexeddb.read_indexeddb(context, 'Firefox IndexedDB', names)
    return data_headers, data_list, '\n'.join(filter(None, [source_path] + sorted(names.used)))


@artifact_processor
def firefoxSessionStore(context):
    data_headers = (('Last Accessed', 'datetime'),
     ('Closed At', 'datetime'),
     ('Session Updated', 'datetime'),
     'Scope',
     'Window',
     'Position',
     'Entry',
     'Current Entry',
     'URL',
     'Title',
     'Original URI',
     'User Interaction (as stored)',
     'Container ID',
     'Pinned',
     'Hidden',
     'Tab Group',
     'Session File',
     'Profile',
     'User')
    data_list, source_path = firefox_session.read_session_store(context, 'Firefox Session Store')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxSavedLogins(context):
    data_headers = (('Time Created', 'datetime'),
     ('Time Last Used', 'datetime'),
     ('Time Password Changed', 'datetime'),
     ('Breach Alert Dismissed', 'datetime'),
     ('Local Modified', 'datetime'),
     ('Server Modified', 'datetime'),
     'Times Used',
     'Origin',
     'Form Action Origin',
     'HTTP Realm',
     'Username Field',
     'Password Field',
     'GUID',
     'Store',
     'Deleted (as stored)',
     'Sync Status',
     'Mirror Overridden (as stored)',
     'Profile',
     'User')
    data_list, source_path = firefox_logins.read_saved_logins(context, 'Firefox Saved Logins')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxTelemetryAddons(context):
    data_headers = (('Ping Created', 'datetime'),
     'Ping Type',
     'Ping Reason',
     'Add-on ID',
     'Version',
     'Name',
     ('Install Day', 'date'),
     ('Update Day', 'date'),
     'Type',
     'System (as stored)',
     'Foreign Install (as stored)',
     'Listed In',
     'Profile',
     'User')
    data_list, source_path = firefox_telemetry.read_addons(context, 'Firefox Telemetry Add-ons')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxTelemetryToolbarChanges(context):
    data_headers = (('Ping Created', 'datetime'),
     'Ping Type',
     'Ping Reason',
     ('Subsession Length (s)', 'number'),
     'Widget',
     'Action',
     'From Area',
     'To Area',
     'Reason',
     ('Count', 'number'),
     'Profile',
     'User')
    data_list, source_path = firefox_telemetry.read_toolbar_changes(context, 'Firefox Telemetry Toolbar Changes')
    return data_headers, data_list, source_path


@artifact_processor
def firefoxToolbarLayout(context):
    data_headers = ('Widget ID',
     'Area',
     ('Position', 'number'),
     'In Seen List',
     'Add-on In extensions.json',
     'Add-on ID',
     'Profile',
     'User')
    data_list, source_path = firefox_telemetry.read_toolbar_layout(context, 'Firefox Toolbar Layout')
    return data_headers, data_list, source_path
