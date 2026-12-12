"""Records from twenty-two macOS Biome streams, for DLEAPP.

Author: @AlexisBrignoni, Claude.

Each stream is a folder of SEGB files whose records hold one protobuf message. Field numbers
come from iLEAPP's Biome modules, BiomeLibrary.framework or CoreDuet.framework where an artifact's
notes say so.
Where neither applies the notes say the fields are reported as stored.
"""

__artifacts_v2__ = {
    "macosBiomeAppInFocus": {
        "name": "Biome App In Focus",
        "description": "Records from the App.InFocus Biome stream: record time, bundle ID, the "
                       "starting flag, the launch reason and transition reason where a record holds "
                       "one, and the app's version strings.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-11-20",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Reads the App.InFocus Biome stream. Each file in the stream's local folder, "
                 "and in each folder under its remote folder, other than one whose name begins "
                 "with a dot, is read as a SEGB file with the vendored ccl_segb package, one row "
                 "per record the file marks as written whose data ccl_segb can still read, and "
                 "each such record"
                 " is read as one protobuf message whose fields are taken by number without a schema; "
                 "a record that does not read as one is counted in the run log and not reported. "
                 "Records the file does not mark as written are not reported; those ccl_segb "
                 "returns are counted in the run log, and it returns none of the entries a "
                 "version 2 file marks as empty. Files under a tombstone folder are not read. "
                 "Record Time (UTC) is the "
                 "time the SEGB file stores with each record, which ccl_segb reads from a "
                 "version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports "
                 "as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, "
                 "and ccl_segb/ccl_segb_common.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21);"
                 " every file of the stream on the tested extraction is SEGB version 2. User is "
                 "the folder after Users in the source path, or root under private/var/root, and "
                 "is blank when the input is one user's home folder whose path names no user. Sync"
                 " Origin is Local for the local folder, or Remote with the name of the folder "
                 "under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from. Record Offset is "
                 "where the record begins in its file: in a version 2 file that is the record's "
                 "8-byte header, which starts with its stored CRC, and the record's data begins "
                 "8 bytes later. When a logical extraction holds the stream under "
                 "Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and"
                 " bytes in both is reported once, and the run log counts the repeats. On "
                 "dleapp_macos_bigsur no Biome stream folder exists. Bundle ID is field 6 and Starting"
                 " is field 3, the fields iLEAPP's biomeInfocus module reads (Reference: "
                 "iLEAPP, scripts/artifacts/biomeInfocus.py, "
                 "https://github.com/abrignoni/iLEAPP/blob/f4af0947555d8bbf894975aab1c9e19ab3a05903/scripts/artifacts/biomeInfocus.py#L94-L97);"
                 " iLEAPP shows 1 and 0 as Foreground and Background, and its notes call those labels "
                 "an interpretation of the stream name. Field names are those of the BMAppInFocus "
                 "class, read from BiomeLibrary.framework on macOS 27.2.1 (26B131); those names come from a newer macOS than the tested image, which is macOS 15.4. Starting is "
                 "field 3, which the class types as a bool: 1 is shown as True and 0 as False; it was "
                 "reported before as Field 3 (as stored). Launch Reason (as stored) is field 1, which "
                 "the class names launchReason and that module does not read; it was reported before "
                 "as Transition Reason (as stored). Transition Reason (as stored) is field 14, which "
                 "the class names transitionReason; no record of the tested image holds field 14, so "
                 "it is blank on all 642 rows there. The description of the stream that Mattia Epifani "
                 "quotes from the System Events plist in '84 Streams Later, Part 2: Inside Apple "
                 "Biome' "
                 "(https://blog.digital-forensics.it/2026/07/84-streams-later-part-2-inside-apple.html)"
                 " says the stream includes the reason for transition. What a launch reason or "
                 "transition reason value means beyond its field name is not established. App Version "
                 "(as stored) and Bundle Version (as stored) are fields 9 and 10, which the class "
                 "names shortVersionString and exactVersionString: on 373 of the 501 local records of "
                 "the MacBook Pro they equal the CFBundleShortVersionString and CFBundleVersion of an "
                 "Info.plist in that extraction with the same CFBundleIdentifier, on 80 more they are "
                 "lower version numbers than that Info.plist holds, and the bundle IDs of the other 48"
                 " records were not among the Info.plists compared, those of the application bundles "
                 "in the extraction whose path holds no dot before .app. Fields 2, 4, 11, 12 and 13 "
                 "(type, absoluteTimestamp, dyldPlatform, isNativeArchitecture and displayType in the "
                 "class) are not reported: field 4, read as seconds since 1 January 2001, was within 1 microsecond of Record Time on all 642 records of the MacBook Pro, and what the others record is not "
                 "established. On the public MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 642 rows, 501 from the local folder and 141 "
                 "from one of 3 remote folders; the other 2 hold, outside their tombstone "
                 "folders, only records not marked as written. "
                 "The one DevicePeer row in the MacBook Pro's Biome sync.db, whose me column is 1, "
                 "names none of the remote folders. Launch Reason has a value on 60 of the remote "
                 "rows and on no local row, and 33 of those values begin "
                 "com.apple.SpringBoard.transitionReason. In the local rows, taken in time order, "
                 "Starting True and False alternate for each bundle ID on 23 of 24 bundle IDs, and 226 "
                 "of the 248 rows with False share their Record Time with a row with True for another "
                 "bundle ID. All rows "
                 "there come from one user, so User holds one value there.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/App.InFocus/local/*', '*/Biome/streams/*/App.InFocus/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "focus-2",
    },
    "macosBiomeAppWebUsage": {
        "name": "Biome App Web Usage",
        "description": "Records from the App.WebUsage Biome stream: record time, URL, domain, "
                       "the bundle ID of the app the stream names, and the usage state.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-11-18",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Reads the App.WebUsage Biome stream. Each file in the stream's local folder, "
                 "and in each folder under its remote folder, other than one whose name begins "
                 "with a dot, is read as a SEGB file with the vendored ccl_segb package, one row "
                 "per record the file marks as written whose data ccl_segb can still read, and "
                 "each such record"
                 " is read as one protobuf message whose fields are taken by number without a schema; "
                 "a record that does not read as one is counted in the run log and not reported. "
                 "Records the file does not mark as written are not reported; those ccl_segb "
                 "returns are counted in the run log, and it returns none of the entries a "
                 "version 2 file marks as empty. Files under a tombstone folder are not read. "
                 "Record Time (UTC) is the "
                 "time the SEGB file stores with each record, which ccl_segb reads from a "
                 "version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports "
                 "as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, "
                 "and ccl_segb/ccl_segb_common.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21);"
                 " every file of the stream on the tested extraction is SEGB version 2. User is "
                 "the folder after Users in the source path, or root under private/var/root, and "
                 "is blank when the input is one user's home folder whose path names no user. Sync"
                 " Origin is Local for the local folder, or Remote with the name of the folder "
                 "under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from. Record Offset is "
                 "where the record begins in its file: in a version 2 file that is the record's "
                 "8-byte header, which starts with its stored CRC, and the record's data begins "
                 "8 bytes later. When a logical extraction holds the stream under "
                 "Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and"
                 " bytes in both is reported once, and the run log counts the repeats. On "
                 "dleapp_macos_bigsur no Biome stream folder exists. URL, Domain, Bundle ID and GUID "
                 "(as stored) are fields 4, 5, 6 and 1, and Usage State is field 3, as "
                 "iLEAPP's biomeAppWebUsage module reads them (Reference: iLEAPP, "
                 "scripts/artifacts/biomeAppWebUsage.py, "
                 "https://github.com/abrignoni/iLEAPP/blob/f4af0947555d8bbf894975aab1c9e19ab3a05903/scripts/artifacts/biomeAppWebUsage.py#L60-L65)."
                 " Field and usage state names are those of the BMAppWebUsage class, read from BiomeLibrary.framework on macOS 27.2.1 (26B131); those names come from a newer macOS than the tested image, which is macOS 15.4,"
                 " and it names fields 4, 5, 6 and 1 webpageURL, webDomain, applicationID and uniqueID."
                 " Usage State (raw) is field 3 as stored and Usage State is the class's name for it "
                 "(0 Unknown, 1 NotInUse, 2 InUse, 3 InFocus). Whether macOS 15.4 numbered the values "
                 "the same way is not established. A number outside that list leaves Usage State "
                 "blank. The framework itself shows such a number as Unknown. Both were reported before as one column, Field 3 (as stored). "
                 "What each state means beyond its name is not established. Field 2, read as seconds since 1 January "
                 "2001, was within one millisecond of Record Time on all 121 records of the MacBook "
                 "Pro, and field 8 held one value on all of them; neither is reported. On the public "
                 "MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream "
                 "gives 121 rows; Bundle ID held one value, com.apple.Safari, on all 121 rows, GUID "
                 "(as stored) took 47 distinct values, and Usage State (raw) took the values 1, 2 "
                 "and 3, on 47, 32 and 42 rows. The URLs of 119 of the 121 records are in the history_items table of the same"
                 " user's Safari History.db in that extraction, but only 33 of the records fall within"
                 " one second of a visit to the same URL there, so a record's time is not established "
                 "as the time of a visit. All rows there come from one user's local folder, so User "
                 "and Sync Origin each held one value there.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/App.WebUsage/local/*', '*/Biome/streams/*/App.WebUsage/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "world",
    },
    "macosBiomeSafariNavigations": {
        "name": "Biome Safari Navigations",
        "description": "Records from the Safari.Navigations Biome stream: record time, URL, host and "
                       "country code as stored.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-09-26",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Reads the Safari.Navigations Biome stream. Each file in the stream's local "
                 "folder, and in each folder under its remote folder, other than one whose name "
                 "begins with a dot, is read as a SEGB file with the vendored ccl_segb package, "
                 "one row per record the file marks as written whose data ccl_segb can still "
                 "read, and each such "
                 "record is read as one protobuf message whose fields are taken by number without a "
                 "schema; a record that does not read as one is counted in the run log and not "
                 "reported. Records the file does not mark as written are not reported; those "
                 "ccl_segb returns are counted in the run log, and it returns none of the "
                 "entries a version 2 file marks as empty. Files under a tombstone folder are "
                 "not read. Record Time (UTC) is "
                 "the time the SEGB file stores with each record, which ccl_segb reads from a "
                 "version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports "
                 "as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, "
                 "and ccl_segb/ccl_segb_common.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21);"
                 " every file of the stream on the tested extraction is SEGB version 2. User is "
                 "the folder after Users in the source path, or root under private/var/root, and "
                 "is blank when the input is one user's home folder whose path names no user. Sync"
                 " Origin is Local for the local folder, or Remote with the name of the folder "
                 "under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from. Record Offset is "
                 "where the record begins in its file: in a version 2 file that is the record's "
                 "8-byte header, which starts with its stored CRC, and the record's data begins "
                 "8 bytes later. When a logical extraction holds the stream under "
                 "Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and"
                 " bytes in both is reported once, and the run log counts the repeats. On "
                 "dleapp_macos_bigsur no Biome stream folder exists. URL, Host and Country Code (as "
                 "stored) are fields 8, 1 and 5, as iLEAPP's biomeSafariNavigations module reads them "
                 "(Reference: iLEAPP, scripts/artifacts/biomeSafariNavigations.py, "
                 "https://github.com/abrignoni/iLEAPP/blob/f4af0947555d8bbf894975aab1c9e19ab3a05903/scripts/artifacts/biomeSafariNavigations.py#L103-L106)."
                 " Field 2 is not reported: read as Unix seconds it equaled Record Time rounded up to "
                 "the next 30-minute boundary on 26 of the 26 records of the MacBook Pro, the rounding"
                 " the notes of that module describe. Fields 3, 4, 6, 7 and 9 each held one value on "
                 "all 26 records there and are not reported. On the public MacBook Pro logical "
                 "extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 26 rows, and "
                 "Country Code (as stored) held one value on all 26 rows. The URLs of 24 of the 26 "
                 "records are in the history_items table of the same user's Safari History.db in that "
                 "extraction, and 22 of the records fall within one second of a visit to the same URL "
                 "there. All rows there come from one user's local folder, so User and Sync Origin "
                 "each held one value there.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/Safari.Navigations/local/*',
                  '*/Biome/streams/*/Safari.Navigations/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "compass",
    },
    "macosBiomeNotificationUsage": {
        "name": "Biome Notification Usage",
        "description": "Records from the Notification.Usage Biome stream: record time, absolute "
                       "timestamp, and the bundle ID, usage type and UUID each record holds.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-11-20",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Reads the Notification.Usage Biome stream. Each file in the stream's local "
                 "folder, and in each folder under its remote folder, other than one whose name "
                 "begins with a dot, is read as a SEGB file with the vendored ccl_segb package, "
                 "one row per record the file marks as written whose data ccl_segb can still "
                 "read, and each such "
                 "record is read as one protobuf message whose fields are taken by number without a "
                 "schema; a record that does not read as one is counted in the run log and not "
                 "reported. Records the file does not mark as written are not reported; those "
                 "ccl_segb returns are counted in the run log, and it returns none of the "
                 "entries a version 2 file marks as empty. Files under a tombstone folder are "
                 "not read. Record Time (UTC) is "
                 "the time the SEGB file stores with each record, which ccl_segb reads from a "
                 "version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports "
                 "as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, "
                 "and ccl_segb/ccl_segb_common.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21);"
                 " every file of the stream on the tested extraction is SEGB version 2. User is "
                 "the folder after Users in the source path, or root under private/var/root, and "
                 "is blank when the input is one user's home folder whose path names no user. Sync"
                 " Origin is Local for the local folder, or Remote with the name of the folder "
                 "under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from. Record Offset is "
                 "where the record begins in its file: in a version 2 file that is the record's "
                 "8-byte header, which starts with its stored CRC, and the record's data begins "
                 "8 bytes later. When a logical extraction holds the stream under "
                 "Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and"
                 " bytes in both is reported once, and the run log counts the repeats. On "
                 "dleapp_macos_bigsur no Biome stream folder exists. Bundle ID is field 4 and UUID (as"
                 " stored) is field 5. On the public MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 13 rows, whose records hold fields 2, 3, 4 "
                 "and 5 only; iLEAPP's biomeNotificationUsage module reads an application name and "
                 "notification content from fields 14, 8 and 12 (Reference: iLEAPP, "
                 "scripts/artifacts/biomeNotificationUsage.py, "
                 "https://github.com/abrignoni/iLEAPP/blob/f4af0947555d8bbf894975aab1c9e19ab3a05903/scripts/artifacts/biomeNotificationUsage.py#L77-L79),"
                 " and no record there holds those fields. One of the 13 UUIDs equals the uuid of a "
                 "record in the Notification Center database db2/db, whose app identifier is the same "
                 "Bundle ID in lower case, and that record's delivered_date is 0.19 seconds before the"
                 " time in field 2 of the Biome record; the Users/ copy of db2/db holds 2 "
                 "records there and the System/Volumes/Data/ copy 1, and both hold the matching "
                 "record. "
                 "Absolute Timestamp (UTC) is field 2, which BMNotificationUsage names absoluteTimestamp, read from BiomeLibrary.framework on macOS 27.2.1 (26B131), a newer macOS than the tested image (macOS 15.4); it was not reported before. It is read as a double of seconds since 1 January 2001 UTC, the reference that class applies to a stored double. A stored 0, or the NSDate distantPast or distantFuture value, leaves it blank, as iLEAPP's biomeNotificationUsage module and its timestamp conversion do (Reference: iLEAPP, scripts/artifacts/biomeNotificationUsage.py, https://github.com/abrignoni/iLEAPP/blob/e062e23da92a2a22785faff2f89a9302b5a2db5a/scripts/artifacts/biomeNotificationUsage.py#L103-L106). On the 13 rows of the tested macOS image it held a value and was 2.4 to 23.1 milliseconds before Record Time. On 21 iOS images measured for comparison (not run through DLEAPP), field 2 was a stored 0 on 84 of the 31,444 written records. On 22,621 of the other 31,360 it was more than 60 seconds from the SEGB record time, earlier on all but 4. Which of the two times marks the usage event is not established. Usage Type (raw) is field 3, which that class names usageType, as stored, and Usage Type is the name the class gives the number (0 to 27, for example 1 Receive and 4 Clear); neither was reported before. A number outside that list leaves Usage Type blank. The framework itself shows such a number as Unknown. The second integer of each record's SEGB entry header, read here as the Biome data version, is 1 on the 13 records. That is the latest version BMNotificationUsage declares on macOS 27.2.1. Whether macOS 15.4 numbered the values the same way is not established. Usage Type held one value on this image, Receive (stored as 1), on the 13 rows, and what a type means beyond its name is not established. "
                 "All rows there come from one user's local folder, so User and Sync Origin each held "
                 "one value there.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/Notification.Usage/local/*',
                  '*/Biome/streams/*/Notification.Usage/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "bell",
    },
    "macosBiomeNowPlaying": {
        "name": "Biome Now Playing",
        "description": "Records from the Media.NowPlaying Biome stream: record time, title, artist, "
                       "the bundle ID or process name as stored, and the playback state.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-11-18",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Reads the Media.NowPlaying Biome stream. Each file in the stream's local "
                 "folder, and in each folder under its remote folder, other than one whose name "
                 "begins with a dot, is read as a SEGB file with the vendored ccl_segb package, "
                 "one row per record the file marks as written whose data ccl_segb can still "
                 "read, and each such record"
                 " is read as one protobuf message whose fields are taken by number without a schema; "
                 "a record that does not read as one is counted in the run log and not reported. "
                 "Records the file does not mark as written are not reported; those ccl_segb "
                 "returns are counted in the run log, and it returns none of the entries a "
                 "version 2 file marks as empty. Files under a tombstone folder are not read. "
                 "Record Time (UTC) is the "
                 "time the SEGB file stores with each record, which ccl_segb reads from a "
                 "version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports "
                 "as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, "
                 "and ccl_segb/ccl_segb_common.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21);"
                 " every file of the stream on the tested extraction is SEGB version 2. User is "
                 "the folder after Users in the source path, or root under private/var/root, and "
                 "is blank when the input is one user's home folder whose path names no user. Sync"
                 " Origin is Local for the local folder, or Remote with the name of the folder "
                 "under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from. Record Offset is "
                 "where the record begins in its file: in a version 2 file that is the record's "
                 "8-byte header, which starts with its stored CRC, and the record's data begins "
                 "8 bytes later. When a logical extraction holds the stream under "
                 "Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and"
                 " bytes in both is reported once, and the run log counts the repeats. On "
                 "dleapp_macos_bigsur no Biome stream folder exists. Title, Artist and Bundle ID or "
                 "Process (as stored) are fields 8, 5 and 15, as iLEAPP's biomeNowplaying module reads"
                 " them as title, artist and bundle ID (Reference: iLEAPP, "
                 "scripts/artifacts/biomeNowplaying.py, "
                 "https://github.com/abrignoni/iLEAPP/blob/f4af0947555d8bbf894975aab1c9e19ab3a05903/scripts/artifacts/biomeNowplaying.py#L119-L138),"
                 " and Playback State is field 3, which that module does not report. Field and "
                 "playback state names are those of the BMMediaNowPlaying class, read from BiomeLibrary.framework on macOS 27.2.1 (26B131); those names come from a newer macOS than the tested image, which is macOS 15.4, "
                 "and it names fields 8, 5 and 15 title, artist and bundleID. Playback State (raw) is "
                 "field 3 as stored and Playback State is the class's name for it (0 Unknown, 1 "
                 "Playing, 2 Paused, 3 Stopped, 4 Interrupted, 5 Seeking). Whether macOS 15.4 numbered "
                 "the values the same way is not established. A number outside that list leaves "
                 "Playback State blank. The framework itself shows such a number as Unknown. Both were reported before as one column, Field 3 "
                 "(as stored). The media "
                 "type and output device that module reads from fields 10 and 14 are in no record of "
                 "the MacBook Pro and are not read. Field 2, read as seconds since 1 January 2001, was"
                 " within 9 milliseconds of Record Time on all 40 records there, and fields 4, 6, 13, "
                 "20 and 21 (album, duration, isAirPlayVideo, itemMediaType and itemMediaSubtype in "
                 "the class) are not reported. On the public "
                 "MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream "
                 "gives 40 rows. Field 15 held app_mode_loader on 34 records, com.apple.WebKit.GPU on "
                 "4 and an empty string on 2, so it is not always a bundle identifier. Artist has no "
                 "value on any of the 40 rows there, and Playback State (raw) took the values 0, 1, "
                 "2 and 3, on 2, 20, 2 and 16 rows. All rows there come from one user's local folder, so User and Sync Origin "
                 "each held one value there.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/Media.NowPlaying/local/*',
                  '*/Biome/streams/*/Media.NowPlaying/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "music",
    },
    "macosBiomeWifi": {
        "name": "Biome Wi-Fi Connections",
        "description": "Records from the Device.Wireless.WiFi Biome stream: record time, SSID and "
                       "whether the record marks a connection or a disconnection.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-09-26",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Reads the Device.Wireless.WiFi Biome stream. Each file in the stream's local "
                 "folder, and in each folder under its remote folder, other than one whose name "
                 "begins with a dot, is read as a SEGB file with the vendored ccl_segb package, "
                 "one row per record the file marks as written whose data ccl_segb can still "
                 "read, and each "
                 "such record is read as one protobuf message whose fields are taken by number without"
                 " a schema; a record that does not read as one is counted in the run log and not "
                 "reported. Records the file does not mark as written are not reported; those "
                 "ccl_segb returns are counted in the run log, and it returns none of the "
                 "entries a version 2 file marks as empty. Files under a tombstone folder are "
                 "not read. Record Time (UTC) is "
                 "the time the SEGB file stores with each record, which ccl_segb reads from a "
                 "version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports "
                 "as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, "
                 "and ccl_segb/ccl_segb_common.py, "
                 "https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21);"
                 " every file of the stream on the tested extraction is SEGB version 2. User is "
                 "the folder after Users in the source path, or root under private/var/root, and "
                 "is blank when the input is one user's home folder whose path names no user. Sync"
                 " Origin is Local for the local folder, or Remote with the name of the folder "
                 "under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from. Record Offset is "
                 "where the record begins in its file: in a version 2 file that is the record's "
                 "8-byte header, which starts with its stored CRC, and the record's data begins "
                 "8 bytes later. When a logical extraction holds the stream under "
                 "Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and"
                 " bytes in both is reported once, and the run log counts the repeats. On "
                 "dleapp_macos_bigsur no Biome stream folder exists. SSID is field 1, and Status shows"
                 " field 2 as Connected for 1 and Disconnected for 0, as iLEAPP's biomeDevWifi module "
                 "reads them (Reference: iLEAPP, scripts/artifacts/biomeDevWifi.py, "
                 "https://github.com/abrignoni/iLEAPP/blob/f4af0947555d8bbf894975aab1c9e19ab3a05903/scripts/artifacts/biomeDevWifi.py#L42-L67);"
                 " any other value is shown as stored. On the public MacBook Pro logical extraction "
                 "(macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 35 rows naming 4 SSIDs, "
                 "all 4 of which /Library/Preferences/com.apple.wifi.known-networks.plist lists. For 5"
                 " of the 8 JoinedBySystemAt and JoinedByUserAt times that plist records for those "
                 "networks, a row with Connected falls in the same second, and for 3 of their 4 "
                 "LastDisconnectTimestamp values a row with Disconnected falls within one second. All "
                 "rows there come from one user's local folder, so User and Sync Origin each held one "
                 "value there.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/Device.Wireless.WiFi/local/*',
                  '*/Biome/streams/*/Device.Wireless.WiFi/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "wifi",
    },
    "macosBiomeSiriInteractionHistory": {
        "name": 'Biome Siri Interaction History',
        "description": 'Records from the Siri.Remembers.InteractionHistory Biome stream: record time, the interaction time, the app bundle ID, and the intent class and identifiers as stored.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-25",
        "last_update_date": "2026-09-26",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Reads the Siri.Remembers.InteractionHistory Biome stream. Each file in the stream's local folder, and in each folder under its remote folder, other than one whose name begins with a dot, is read as a SEGB file with the vendored ccl_segb package, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); every file of the stream on the tested extraction is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. "
                 "Sync Origin is Local for the local folder, or Remote with the name of the folder"
                 " under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from."
                 " Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. On dleapp_macos_bigsur no Biome stream folder exists. Each written record holds one field 1 submessage. Interaction Time (UTC) is that submessage's field 8, eight bytes read as a little-endian double of seconds since 1 January 1970 UTC; Bundle ID, Intent Class (as stored), GUID (as stored) and Interaction GUID (as stored) are its fields 4, 2, 1 and 13, as iLEAPP's biomeSiriRemembersInteractionHistory module reads them (Reference: iLEAPP, scripts/artifacts/biomeSiriRemembersInteractionHistory.py, https://github.com/abrignoni/iLEAPP/blob/8d6a44d946a2c79cecf196c2599e21e2d42ba2e2/scripts/artifacts/biomeSiriRemembersInteractionHistory.py#L139-L149). What each field records beyond the field name is not established, and the submessage's other fields are not reported. On the public MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 129 rows, all from one user's local folder, so User and Sync Origin each held one value there; Bundle ID held one value, com.apple.news, on all 129 rows; Interaction Time fell in 2025 on the rows checked. The Device.Wireless.Bluetooth and Siri.Remembers.CallHistory streams were also examined and held no written records on that extraction or on the extraction this artifact was built against, so no artifact is added for them here.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/Siri.Remembers.InteractionHistory/local/*', '*/Biome/streams/*/Siri.Remembers.InteractionHistory/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": 'message-circle',
    },
    "macosBiomeSiriMessageHistory": {
        "name": 'Biome Siri Message History',
        "description": 'Records from the Siri.Remembers.MessageHistory Biome stream: record time, the message time, the direction, the status, the app bundle ID, chat and message identifiers, and the entities the record lists by key (sender and recipient entries among them).',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-25",
        "last_update_date": "2026-11-20",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Reads the Siri.Remembers.MessageHistory Biome stream. Each file in the stream's local folder, and in each folder under its remote folder, other than one whose name begins with a dot, is read as a SEGB file with the vendored ccl_segb package, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); every file of the stream on the tested extraction is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. "
                 "Sync Origin is Local for the local folder, or Remote with the name of the folder"
                 " under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from."
                 " Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. On dleapp_macos_bigsur no Biome stream folder exists. Each written record holds one field 1 submessage and, at the top level, repeated field 2 items. Message Time (UTC) is the submessage's field 8, eight bytes read as a little-endian double of seconds since 1 January 1970 UTC; Direction, Bundle ID, Intent Class (as stored), Chat ID (as stored) and Message GUID (as stored) are its fields 6, 4, 2, 12 and 13, as iLEAPP's biomeSiriRemembersMessageHistory module reads them (Reference: iLEAPP, scripts/artifacts/biomeSiriRemembersMessageHistory.py, https://github.com/abrignoni/iLEAPP/blob/8d6a44d946a2c79cecf196c2599e21e2d42ba2e2/scripts/artifacts/biomeSiriRemembersMessageHistory.py#L148-L154). The direction names are those of BMSiriRemembersInteraction, the class BMSiriMessageHistory gives field 1, read from BiomeLibrary.framework on macOS 27.2.1 (26B131); those names come from a newer macOS than the tested image, which is macOS 15.4. That class names fields 8, 2, 12 and 13 startDate, type, groupIdentifier and appIntentInteractionIdentifier. The column names Message Time, Intent Class, Chat ID and Message GUID follow the iLEAPP module. Direction (raw) is field 6 as stored and Direction is the class's name for it (0 Unknown, 1 Incoming, 2 Outgoing, 3 Bidirectional). A number outside that list leaves Direction blank. The framework itself shows such a number as Unknown. Both were reported before as one column, Direction (as stored). That numbering differs from the INInteraction.h one the Biome App Intents artifact uses, where 1 is Outgoing. On the tested image (corpus key mvs2026_macbookpro_macos15) the Message GUID of each of the 4 rows names a message row in the same user's Messages chat.db, read with its -wal, whose is_from_me is 0, which agrees with Incoming; all 4 rows carry the intent class INSendMessageIntent, so the intent class alone does not give the direction. Status (raw) is field 5 of the same submessage, which BMSiriRemembersInteraction names status, as stored, and Status is the name that class gives the number (0 Unknown, 1 Unspecified, 2 Ready, 3 InProgress, 4 Success, 5 Failure, 6 DeferredToApplication, 7 UserConfirmationRequired); neither was reported before. A number outside that list leaves Status blank. The framework itself shows such a number as Unknown. The second integer of each record's SEGB entry header, read here as the Biome data version, is 0 on the 4 records. That is the latest version BMSiriMessageHistory and BMSiriRemembersInteraction declare on macOS 27.2.1. Whether macOS 15.4 numbered the values the same way is not established. Status held one value, Success (stored as 4), on the 4 tested rows, and what a status means beyond its name is not established. Field 7 of the submessage (isDonatedBySiri) held 0 on those 4 rows and is not reported. Entities joins each top-level field 2 item, which BMSiriMessageHistory names entities, as its field 1 key and the field 1 identifier of every entity in its repeated field 2, the identifiers separated by commas and the items by semicolons; that module reads them as the parameter names and values (for example sender and recipients), and what a value denotes is not established. It was reported before as Participants (as stored). On the 4 tested rows the keys were sender, senderHandle, recipientHandles and sentMessages. Not every entry is a participant. Only each entity's identifier is shown. Each of the 16 field 2 items on the 4 tested records held one entity. On the public MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 4 rows from one user's local folder, so User and Sync Origin each held one value there, and on those 4 rows Direction (Incoming, stored as 1), Bundle ID (com.apple.MobileSMS), Intent Class (INSendMessageIntent) and Chat ID each held one value; Message Time fell in 2025 on all 4 rows.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/Siri.Remembers.MessageHistory/local/*', '*/Biome/streams/*/Siri.Remembers.MessageHistory/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": 'message-2',
    },
    "macosBiomeDKWifi": {
        "name": 'Biome Wi-Fi Connection Events',
        "description": 'Records from the _DKEvent.Wifi.Connection Biome stream: record time, the event time, the time zone offset, the event, and the device and GUID as stored.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-25",
        "last_update_date": "2026-11-20",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Reads the _DKEvent.Wifi.Connection Biome stream. Each file in the stream's local folder, and in each folder under its remote folder, other than one whose name begins with a dot, is read as a SEGB file with the vendored ccl_segb package, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); every file of the stream on the tested extraction is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. "
                 "Sync Origin is Local for the local folder, or Remote with the name of the folder"
                 " under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from."
                 " Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. On dleapp_macos_bigsur no Biome stream folder exists. Event Time (UTC) is field 2, eight bytes read as a little-endian double of seconds since 1 January 2001 UTC (the same reference DLEAPP reports the record time in); Event (as stored) is field 1's field 1, Device (as stored) is field 4's field 3, and GUID (as stored) is field 5, as iLEAPP's biomeWifi module reads them (Reference: iLEAPP, scripts/artifacts/biomeWifi.py, https://github.com/abrignoni/iLEAPP/blob/8d6a44d946a2c79cecf196c2599e21e2d42ba2e2/scripts/artifacts/biomeWifi.py#L116-L124). Time Zone Offset (seconds) is field 10, read as a signed integer. The _DKPREvent class of CoreDuet.framework on macOS 27.2.1 (26B131), a newer macOS than the tested image (macOS 15.4), names it timeZone and reads it as seconds from GMT: a stored 3600 is shown as GMT+0100. It was not reported before. It held one value on the 37 rows of the tested image. This is a DuetKnowledge event stream, separate from the Device.Wireless.WiFi stream the Biome Wi-Fi Connections artifact reads. On the public MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 37 rows from one user's local folder, so User and Sync Origin each held one value there; Event (as stored) held /wifi/connection on the rows checked and Event Time fell in 2025.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/_DKEvent.Wifi.Connection/local/*', '*/Biome/streams/*/_DKEvent.Wifi.Connection/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": 'wifi',
    },
    "macosBiomeScreenTimeAppUsage": {
        "name": 'Biome ScreenTime App Usage',
        "description": 'Per-app usage events from the ScreenTime.AppUsage Biome stream: record time, the app bundle ID, and the event code as stored.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-25",
        "last_update_date": "2026-09-26",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Each file in the stream's local folder, and in each folder under its remote folder, other than one whose name begins with a dot, is read as a SEGB file with the vendored ccl_segb package, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); every file of the stream on the tested extraction is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. "
                 "Sync Origin is Local for the local folder, or Remote with the name of the folder"
                 " under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from."
                 " Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. On dleapp_macos_bigsur no Biome stream folder exists. Each written record is one protobuf message. Bundle ID is field 3 and Event (as stored) is field 1, as iLEAPP's biomeScreenTimeAppUsage module reads them (Reference: iLEAPP, scripts/artifacts/biomeStreams.py, https://github.com/abrignoni/iLEAPP/blob/ea591113284c3e2e48bff4bee934fe45827a5c22/scripts/artifacts/biomeStreams.py#L249-L259). Event (as stored) held an integer on every record measured and is reported as stored; its meaning is not documented, and iLEAPP's notes for the same stream say the same. On the public MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 370 rows from one user's local folder, so User and Sync Origin each held one value there; the rows name 18 distinct bundle IDs, Event (as stored) held 0 on 202 rows and 1 on 168, and Record Time fell in 2025 on every row.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/ScreenTime.AppUsage/local/*', '*/Biome/streams/*/ScreenTime.AppUsage/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": 'chart-bar',
    },
    "macosBiomeBluetoothUseCase": {
        "name": 'Biome Bluetooth Use Case',
        "description": 'Records from the Device.Wireless.BluetoothUseCase Biome stream: record time and the two integer fields each record holds, reported as stored.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-26",
        "last_update_date": "2026-09-26",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Each file in the stream's local folder, and in each folder under its remote folder, other than one whose name begins with a dot, is read as a SEGB file with the vendored ccl_segb package, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); every file of the stream on the tested extraction is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. "
                 "Sync Origin is Local for the local folder, or Remote with the name of the folder"
                 " under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from."
                 " Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. On dleapp_macos_bigsur no Biome stream folder exists. Each written record is one protobuf message holding two integer fields. Field 1 (as stored) is field 1 and Field 2 (as stored) is field 2, both reported as stored: no source documents what either records, so neither is named or interpreted. iLEAPP has no reader for this stream; its biomeBluetooth module reads the separate Device.Wireless.Bluetooth stream, which holds a device MAC and name and is not this one. On the public MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 3,707 rows from one user's local folder, so User and Sync Origin each held one value there; Field 1 (as stored) held 0 on 1,849 rows and 1 on 1,858, Field 2 (as stored) held five distinct values (131090 on 3,346 rows, then 65553 on 167, 65544 on 162, 6 on 22 and 22 on 10), and Record Time fell in 2025 on every row.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/Device.Wireless.BluetoothUseCase/local/*', '*/Biome/streams/*/Device.Wireless.BluetoothUseCase/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": 'bluetooth',
    },
    "macosBiomeAppIntent": {
        "name": 'Biome App Intents',
        "description": 'Records from the App.Intent Biome stream: record time, the interaction start time, the app bundle ID, the intent class and action as stored, direction, handling status, and the group and interaction identifiers as stored.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-26",
        "last_update_date": "2026-11-20",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Each file in the stream's local folder, and in each folder under its remote folder, other than one whose name begins with a dot, is read as a SEGB file with the vendored ccl_segb package, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); every file of the stream on the tested extraction is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. "
                 "Sync Origin is Local for the local folder, or Remote with the name of the folder"
                 " under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from."
                 " Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. On dleapp_macos_bigsur no Biome stream folder exists. Bundle ID is field 2, Intent Class (as stored) is field 4 and Action (as stored) is field 5, and field 8 is read as an NSKeyedArchiver plist, as iLEAPP's biomeIntents module reads them (Reference: iLEAPP, scripts/artifacts/biomeIntents.py, https://github.com/abrignoni/iLEAPP/blob/ea591113284c3e2e48bff4bee934fe45827a5c22/scripts/artifacts/biomeIntents.py#L94-L127). On every record of the tested extraction the root object of that plist is an INInteraction, and the remaining columns are INInteraction properties that Apple's Intents framework declares in INInteraction.h (read from the macOS 27.0 SDK, where both enumerations below are marked available from macOS 11): Interval Start (UTC) is the start date of dateInterval, Direction is direction, Handling Status is intentHandlingStatus, Group ID (as stored) is groupIdentifier and Interaction ID (as stored) is identifier. Direction and Handling Status show the name INInteraction.h gives the stored number (INInteractionDirection: 0 Unspecified, 1 Outgoing, 2 Incoming; INIntentHandlingStatus: 0 Unspecified, 1 Ready, 2 In Progress, 3 Success, 4 Failure, 5 Deferred To Application, 6 User Confirmation Required) with the number beside it, and a number outside those lists is shown alone. When field 8 is absent or does not read as a keyed archive, those columns are blank and the run log counts the record. The intent's own payload (its backing store bytes) and the intent response are not reported: their content is written by each app, and iLEAPP's notes for the same stream say the fields inside it are not documented. Intent Class (as stored) is not always the class of the archived intent object: on 129 of the 135 records of the tested extraction the archived object is INIntent while field 4 names TodayIntent or TagIntent, and on the other 6 the two are equal. The end date of dateInterval equalled its start on all 135 records of the tested extraction and its duration was 0, so only the start is reported. Field 10, which the BMAppIntent class of BiomeLibrary.framework on macOS 27.2.1 (26B131) names donatedBySiri, held 0 on the 135 records and is not reported. On the public MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 135 rows from one user's local folder, so User and Sync Origin each held one value there. Bundle ID was com.apple.news on 129 rows, com.apple.MobileSMS on 4 and com.apple.parsecd on 2, and Action (as stored) was filled on 6 rows. On the 4 com.apple.MobileSMS rows Direction was Incoming (2), Handling Status was Success (3), Group ID (as stored) was filled, and Record Time was later than Interval Start by up to 2,345,339 seconds (about 27 days); on the other 131 rows Direction and Handling Status were Unspecified (0), Group ID (as stored) was blank and Record Time was within one second of Interval Start. Both times fell in 2025 on every row.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/App.Intent/local/*', '*/Biome/streams/*/App.Intent/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": 'bolt',
    },
    "macosBiomeDiscoverabilitySignals": {
        "name": 'Biome Discoverability Signals',
        "description": 'Records from the Discoverability.Signals Biome stream: record time, the content identifier, and the context and OS build where a record holds them.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-26",
        "last_update_date": "2026-11-18",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Each file in the stream's local folder, and in each folder under its remote folder, other than one whose name begins with a dot, is read as a SEGB file with the vendored ccl_segb package, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); every file of the stream on the tested extraction is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. "
                 "Sync Origin is Local for the local folder, or Remote with the name of the folder"
                 " under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from."
                 " Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. On dleapp_macos_bigsur no Biome stream folder exists. Content Identifier is field 1 and Context is field 2, the fields iLEAPP's biomeDiscoverabilitySignals module reads as a signal and its value (Reference: iLEAPP, scripts/artifacts/biomeDiscoverabilitySignals.py, https://github.com/abrignoni/iLEAPP/blob/ea591113284c3e2e48bff4bee934fe45827a5c22/scripts/artifacts/biomeDiscoverabilitySignals.py#L93-L100). Field names are those of the BMDiscoverabilitySignals class, read from BiomeLibrary.framework on macOS 27.2.1 (26B131); those names come from a newer macOS than the tested image, which is macOS 15.4: contentIdentifier, context, osBuild and userInfo for fields 1 to 4. Content Identifier, Context and OS Build were reported before as Signal, Value and Field 3 (as stored). OS Build is field 3: that module reads field 3 as a submessage, but on every record of the tested extraction that holds it, field 3 is a plain string, macOS-24E248, and 24E248 is the ProductBuildVersion in that extraction's System/Library/CoreServices/SystemVersion.plist. That module also reads field 4 as a payload; no record of the tested extraction holds a field 4, so it is not reported. What each content identifier records beyond its name is not established. On the public MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 30 rows from one user's local folder, so User and Sync Origin each held one value there; Content Identifier held five distinct names: two in the com.apple.Safari namespace, on 13 rows and on 8, spotlightWillAppear on 6, com.apple.notificationcenter.opened on 2 and com.apple.controlcenter.presented on 1, Context was filled on 23 rows and OS Build on 9, and Record Time fell in 2025 on every row.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/Discoverability.Signals/local/*', '*/Biome/streams/*/Discoverability.Signals/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": 'radio',
    },
    "macosBiomeMediaUsage": {
        "name": 'Biome App Media Usage',
        "description": 'Records from the App.MediaUsage Biome stream: record time and the fields each record holds as stored, including an app bundle ID, URLs where present and a UUID.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-26",
        "last_update_date": "2026-09-26",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Each file in the stream's local folder, and in each folder under its remote folder, other than one whose name begins with a dot, is read as a SEGB file with the vendored ccl_segb package, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); every file of the stream on the tested extraction is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. "
                 "Sync Origin is Local for the local folder, or Remote with the name of the folder"
                 " under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from."
                 " Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. On dleapp_macos_bigsur no Biome stream folder exists. No iLEAPP module reads this stream, so the fields are reported as stored and each column is named for the form of its value, not for a meaning. Field 1 (as stored) is field 1. Bundle ID (as stored) is field 2, which held a reverse-DNS app identifier on every record. URL (as stored) is field 3 and Blob URL (as stored) is field 4, which held an https URL and a blob: URL where present. Field 5 (as stored) is field 5 and UUID (as stored) is field 8. Field 6, read as eight bytes of a little-endian double of seconds since 1 January 1970 UTC, was within 0.012 seconds of Record Time on every record of the tested extraction, so it is not reported separately. What each field records is not established. On the public MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 14 rows from one user's local folder, so User and Sync Origin each held one value there; Bundle ID (as stored) was com.apple.AppStore on 10 rows and com.apple.Safari on 4, URL (as stored) and Blob URL (as stored) were filled on the 4 com.apple.Safari rows only, Field 5 (as stored) held 1 on every row, and each of the 7 UUID (as stored) values appeared on two rows with the same Bundle ID (as stored), the earlier with Field 1 (as stored) 1 and the later with 0, between 2 and 301 seconds apart. Record Time fell in 2025 on every row.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/App.MediaUsage/local/*', '*/Biome/streams/*/App.MediaUsage/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": 'player-play',
    },
    "macosBiomeSafariAutoPlay": {
        "name": 'Biome Safari AutoPlay',
        "description": 'Records from the Safari.AutoPlay Biome stream: record time, a host name, the signal, the country code and the privacy proxy flag.',
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-26",
        "last_update_date": "2026-11-18",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Each file in the stream's local folder, and in each folder under its remote folder, other than one whose name begins with a dot, is read as a SEGB file with the vendored ccl_segb package, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); every file of the stream on the tested extraction is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. "
                 "Sync Origin is Local for the local folder, or Remote with the name of the folder"
                 " under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from."
                 " Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. On dleapp_macos_bigsur no Biome stream folder exists. No iLEAPP module reads this stream. Field and signal names are those of the BMSafariAutoPlay class, read from BiomeLibrary.framework on macOS 27.2.1 (26B131); those names come from a newer macOS than the tested image, which is macOS 15.4: domain, signal, countryCode and privacyProxy for fields 1, 3, 4 and 5. Host (as stored) is field 1, which held a host name on every record. Signal (raw) is field 3 as stored and Signal is the class's name for it (0 Unknown, 1 DidNotWant, 2 MayNotWant, 3 MayWant). Whether macOS 15.4 numbered the values the same way is not established. A number outside that list leaves Signal blank. The framework itself shows such a number as Unknown. Country Code (as stored) is field 4. Privacy Proxy is field 5, which the class types as a bool: 1 is shown as True and 0 as False. Signal and Signal (raw), Country Code (as stored) and Privacy Proxy were reported before as Field 3 (as stored), Field 4 (as stored) and Field 5 (as stored). Field 2, read as eight bytes of a little-endian double of seconds since 1 January 1970 UTC, was the first half-hour boundary after Record Time on every record of the tested extraction, so it is not reported separately. What each signal means beyond its name is not established. On the public MacBook Pro logical extraction (macOS 15.4, corpus key mvs2026_macbookpro_macos15) the stream gives 8 rows from one user's local folder, so User and Sync Origin each held one value there; Host (as stored) held three distinct host names, Signal, Country Code (as stored) and Privacy Proxy held MayNotWant (stored as 2), US and False on every row, and Record Time fell in 2025 on every row.",
        "sample_data": {
                     "dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)",
                 },
        "paths": ('*/Biome/streams/*/Safari.AutoPlay/local/*', '*/Biome/streams/*/Safari.AutoPlay/remote/*'),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": 'brand-safari',
    },
    "macosBiomeSystemSettingsSearchTerms": {
        "name": "Biome System Settings Search Terms",
        "description": "Records from the SystemSettings.SearchTerms Biome stream: record time, the search term, and any result URIs and labels stored with it.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-26",
        "last_update_date": "2026-09-26",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Each file in the stream's local folder, and in each folder under its remote folder, other than one whose name begins with a dot, is read as a SEGB file with the vendored ccl_segb package, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); every file of the stream on the tested extraction is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. "
                 "Sync Origin is Local for the local folder, or Remote with the name of the folder"
                 " under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from."
                 " Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. On dleapp_macos_bigsur no Biome stream folder exists. Search Term is field 1, and Result URIs and Result Labels are fields 1 and 2 of each field 2 submessage, joined with '; ', as iLEAPP's biomeSystemSettingsSearchTerms module reads them (Reference: iLEAPP, scripts/artifacts/biomeSystemSettingsSearchTerms.py, https://github.com/abrignoni/iLEAPP/blob/ea591113284c3e2e48bff4bee934fe45827a5c22/scripts/artifacts/biomeSystemSettingsSearchTerms.py#L78-L89). Result URIs and Result Labels are blank on a record that holds no field 2. What each record says about how the term was entered is not established; the values are reported as stored. Sync Origin is Local on every row when the extraction holds no remote folder for the stream.",
        "sample_data": {"dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)"},
        "paths": ("*/Biome/streams/*/SystemSettings.SearchTerms/local/*",
                  "*/Biome/streams/*/SystemSettings.SearchTerms/remote/*"),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "search",
    },
    "macosBiomeAppIntentsTranscript": {
        "name": "Biome App Intents Transcript",
        "description": "Records from the App.Intents.Transcript Biome stream: record and intent times, the donating bundle, the intent class, its parameters, entity types and titles, app URL and phrase template.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-26",
        "last_update_date": "2026-09-26",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": "Each file in the stream's local folder, and in each folder under its remote folder, other than one whose name begins with a dot, is read as a SEGB file with the vendored ccl_segb package, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); every file of the stream on the tested extraction is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. "
                 "Sync Origin is Local for the local folder, or Remote with the name of the folder"
                 " under remote the record came from. Sync Origin does not separate two files of "
                 "one folder, and every file in a folder is read, so Source File names the file "
                 "each row came from and the file its Record Offset counts from."
                 " Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. On dleapp_macos_bigsur no Biome stream folder exists. Bundle ID is field 1 and Intent Time is field 4 read as a double of seconds since 1970 UTC, as iLEAPP's biomeAppIntentsTranscript module reads them (Reference: iLEAPP, scripts/artifacts/biomeAppIntentsTranscript.py, https://github.com/abrignoni/iLEAPP/blob/ea591113284c3e2e48bff4bee934fe45827a5c22/scripts/artifacts/biomeAppIntentsTranscript.py#L147-L149). That module takes the intent message from field 5 and falls back to field 6; this artifact takes it from field 6 and falls back to field 5, so a record whose parameters are held under field 6 and not under field 5 keeps them, and a record holding both reports field 6. Intent Class is field 1 of the intent message, and for each of its field 7 submessages Parameters is field 1, Entity Types is field 1 of field 3 of field 1 of field 2, Entity Titles is field 1 of field 1 of field 3 of field 2, and App URL is field 4 of that same message, each list joined with '; ' and App URL without repeats, as that module reads them (https://github.com/abrignoni/iLEAPP/blob/ea591113284c3e2e48bff4bee934fe45827a5c22/scripts/artifacts/biomeAppIntentsTranscript.py#L69-L97). Phrase Template is field 1 of field 1 of field 2 of field 8 (https://github.com/abrignoni/iLEAPP/blob/ea591113284c3e2e48bff4bee934fe45827a5c22/scripts/artifacts/biomeAppIntentsTranscript.py#L137-L145). Each of those columns is blank on a record that lacks the field. What an intent in this stream records beyond its stored values is not established. Sync Origin is Local on every row when the extraction holds no remote folder for the stream.",
        "sample_data": {"dleapp_macos_bigsur": "macOS Big Sur (Josh Hickman public test image, thisisdfir) | 0 rows (no member matches the declared paths)"},
        "paths": ("*/Biome/streams/*/App.Intents.Transcript/local/*",
                  "*/Biome/streams/*/App.Intents.Transcript/remote/*"),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "bolt",
    },
    "macosBiomeSafariPageViews": {
        "name": "Biome Safari Page Views",
        "description": "Records from the ProactiveHarvesting.Safari.PageView Biome stream: page and record times, "
                       "URL, title and the page text the record holds.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-11-11",
        "last_update_date": "2026-11-11",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": (
            "Each file under the stream's local folder and under its remote folder is read as a SEGB file with "
            'the vendored ccl_segb package, except a file whose name begins with a dot and a file named lock, one'
            ' row per record the file marks as written whose data ccl_segb can still read, and each such record '
            'is read as one protobuf message whose fields are taken by number without a schema; a record that '
            'does not read as one is counted in the run log and not reported. Records the file does not mark as '
            'written are not reported; those ccl_segb returns are counted in the run log, and it returns none of '
            'the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Page Time '
            '(UTC) is the first column and the time the timeline uses. Record Time (UTC) is the time the SEGB '
            'file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 '
            'on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, '
            'ccl_segb/ccl_segb2.py, '
            'https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142,'
            ' and ccl_segb/ccl_segb_common.py, '
            'https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21);'
            ' the stream file on each of the two tested images that hold one is SEGB version 2. User is the '
            'folder after Users in the source path, or root under private/var/root, and is blank when the input '
            "is one user's home folder whose path names no user. Sync Origin is Local for the local folder, or "
            'Remote with the name of the folder under remote the record came from. Sync Origin does not separate '
            'two files of one folder, and every file in a folder is read, so Source File names the file each row '
            'came from and the file its Record Offset counts from. Record Offset is the offset ccl_segb gives for'
            " the record. In a version 2 file that is the record's 8-byte header, which starts with its stored "
            "CRC, and the record's data begins 8 bytes later. In a version 1 file it is where the record's data "
            'begins, and ccl_segb reads two times per record, of which Record Time is the first. No version 1 '
            'file, remote folder, tombstone folder or two-view repeat of a written record of this stream was in '
            'the tested data. When a logical extraction holds the stream under Users/ and under '
            'System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, '
            'and the run log counts the repeats. Reads the ProactiveHarvesting.Safari.PageView Biome stream. '
            'Unique ID, Domain ID, Page Time (UTC), Title, Content, Content Is Reader Text (as stored), URL, '
            'Content Protection and Persona ID are fields 1 to 9, which the BMProactiveHarvestingPageView class '
            'of BiomeLibrary on macOS 27.2 (build 26B123) names uniqueID, domainID, absoluteTimestamp, title, '
            'content, contentIsReaderText, url, contentProtection and personaId when asked for its protoFields. '
            'BiomeLibrary on that macOS gives that class as the event class of this stream. Those names come from'
            ' a newer macOS than the tested image, which is macOS 26.2; each of the 7 reported records held '
            'exactly fields 1 to 9, once each, with wire types that fit them. Page Time is field 3 read as a '
            'double of seconds since 00:00:00 on 1 January 2001 UTC: the class exposes absoluteTimestamp as a '
            'date, the epoch is taken from that name and from the values, which fall 68 to 93 seconds before '
            "their record's Record Time on the tested image, and each of the 7 values on that image is within a "
            "tenth of a second of a visit to the same URL in the same user's Safari History.db, as the Safari "
            'History artifact reports it. Content is the text the record holds for the page, up to 6,052 bytes on'
            ' the tested records, and is shown whole. What Unique ID, Domain ID, Content Is Reader Text, Content '
            'Protection and Persona ID mean beyond their names is not sourced here. What decides whether a page '
            'gets a record is not established, and earlier records in the file were no longer marked as written, '
            'so the absence of a record does not show a page was not visited. On the tested image History.db gave'
            ' 380 visit rows in all, 40 of them from the first Page Time to the last. Domain ID and Content '
            'Protection each held one value on all 7 rows of the macOS 26.2 image, and User and Sync Origin each '
            "held one value on all 7 rows. That image's stream file also held 39 records not marked as written, "
            'all with zeroed data. On the macOS 15.4 image the stream file held 17 records, none marked as '
            'written and all with zeroed data, so it gives no rows. On the other three tested images no file '
            'matches the declared paths.'
        ),
        "sample_data": {
            "magnet2021_macos_bigsur": "macOS 11.2.1 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "evidencelocker_macos14": "macOS 14.6.1 | 0 rows (no member matches the declared paths)",
            "mvs2026_macbookpro_macos15": "macOS 15.4 | 0 rows (the one stream file holds 17 records, none marked "
                                          "as written)",
            "adams_macbookpro_macos26": "macOS 26.2 | 7 rows",
        },
        "paths": ("*/Biome/streams/*/ProactiveHarvesting.Safari.PageView/local/*",
                  "*/Biome/streams/*/ProactiveHarvesting.Safari.PageView/remote/*"),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "globe",
    },
    "macosBiomeNotesHarvest": {
        "name": "Biome Notes Harvest",
        "description": "Records from the ProactiveHarvesting.Notes Biome stream: the record time and the "
                       "absolute timestamp, title, content and identifier fields each record holds.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-11-12",
        "last_update_date": "2026-11-12",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": (
            "Reads the ProactiveHarvesting.Notes Biome stream. Every file matched under the stream's local and "
            'remote folders is read, except a file whose name begins with a dot, a file named lock, and '
            'anything under a tombstone folder; each is read as a SEGB file with the vendored ccl_segb package,'
            ' and a file that does not read as SEGB is named in the run log and skipped. One row per record the'
            ' file marks as written whose data ccl_segb can still read, each read as one protobuf message whose'
            ' fields are taken by number without a schema; a record that does not read as one is counted in the'
            ' run log and not reported. Records ccl_segb returns that are not marked as written are counted in '
            'the run log and not reported; ccl_segb itself leaves out empty trailer slots and entries whose '
            'data was overwritten, which are not counted, and in the tested files it returned every trailer '
            "entry. The field numbers are the ones BiomeLibrary's BMProactiveHarvestingNotes class names in its"
            ' protoFields on macOS 27.2 (build 26B123): 1 uniqueID, 2 domainID, 3 absoluteTimestamp, 4 title, 5'
            ' content, 6 contentProtection, 7 personaId; BiomeLibrary on that macOS gives that class as the '
            'event class of the ProactiveHarvesting.Notes stream. Those names come from a newer macOS than the '
            'tested image, which is macOS 26.2. The 12 reported records held only fields 1, 2, 3, 5, 6 and 7, '
            'once each, with wire types that fit. Record Time (UTC) is the time the SEGB file stores with each '
            'record, read as seconds since 2001-01-01 UTC; it leads and drives the timeline because field 3 '
            'held 0 on 11 of the 12 tested records. Absolute Timestamp (UTC) is field 3 read as a double of '
            'seconds since 2001-01-01 UTC; the epoch is taken from the field name and from the one non-zero '
            "value, which falls about 25 minutes before its record's Record Time, and what moment the field "
            'records is not established. Field 3 was a stored 0, shown as 2001-01-01, on 11 of the 12 records '
            'and a non-zero value on one. Title is field 4, which no tested record held, so Title is blank on '
            'all 12. Content is field 5, the text the record holds, up to 26 characters on the tested records. '
            'Unique ID, Domain ID, Content Protection and Persona ID are fields 1, 2, 6 and 7 read as UTF-8 '
            'text; what they mean beyond their names is not sourced here. The 12 records held 6 distinct Unique'
            ' ID values, each with one Content value, on 1 to 4 records each, so 12 rows are not 12 notes. '
            'Domain ID was absent from 5 records. Content Protection, Sync Origin and User each held one value '
            'on all 12, and Persona ID a different value on each of the 12; what Persona ID identifies is not '
            'sourced. The tested records held no field beyond these; what decides whether a note gets a record,'
            ' or a further one, is not established, so the absence of a record does not show a note did not '
            'exist. Record Offset is the offset ccl_segb gives for the record: in a version 2 file, which the '
            "tested files are, that is the record's 8-byte header, and the data begins 8 bytes later; in a "
            'version 1 file it is where the data begins. Sync Origin is Local for the local folder or Remote '
            'with the folder name under remote; every tested row was Local, and no remote folder, version 1 '
            'file or tombstone folder of this stream was in the tested data. Source File names the file each '
            'row came from, the file its Record Offset counts from; every file in a folder is read. User is the'
            ' folder after Users in the source path, root under private/var/root, otherwise blank. When a '
            'logical extraction holds the stream under more than one volume view, a written record with the '
            'same offset, time and bytes is reported once and the run log counts the repeats; no such repeat '
            'was in the tested data, because the one image with two views held no written record. Only '
            'adams_macbookpro_macos26 held written records (12); mvs2026_macbookpro_macos15 held the stream '
            'file with 34 records, all unwritten with zeroed data; on the other three tested images no file '
            'matches the declared paths.'
        ),
        "sample_data": {
            "magnet2021_macos_bigsur": "macOS 11.2.1 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "evidencelocker_macos14": "macOS 14.6.1 | 0 rows (no member matches the declared paths)",
            "mvs2026_macbookpro_macos15": "macOS 15.4 | 0 rows (the stream file holds 34 records, none written)",
            "adams_macbookpro_macos26": "macOS 26.2 | 12 rows",
        },
        "paths": ("*/Biome/streams/*/ProactiveHarvesting.Notes/local/*",
                  "*/Biome/streams/*/ProactiveHarvesting.Notes/remote/*"),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "edit-3",
    },
    "macosBiomeAppDocumentInteraction": {
        "name": "Biome App Document Interaction",
        "description": "Records from the App.DocumentInteraction Biome stream: record time, interaction type, "
                       "the item path or URL as stored, its content type, and the bundle ID and URL of the app.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-11",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": (
            "Each file under the stream's local folder and under its remote folder is read as a SEGB file with the vendored ccl_segb package, except a file whose name begins with a dot and a file named lock, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); the stream file on the tested guest is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. Sync Origin is Local for the local folder, or Remote with the name of the folder under remote the record came from. Sync Origin does not separate two files of one folder, and every file in a folder is read, so Source File names the file each row came from and the file its Record Offset counts from. Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. No file under a remote or tombstone folder, no version 1 file and no two-view repeat of a written record of this stream was in the tested data. "
            "Reads the App.DocumentInteraction Biome stream, whose event class BiomeLibrary.framework on "
            "macOS 27.2.1 (26B131) gives as BMAppDocumentInteraction. Type is field 1, which the class "
            "names type and types as an enum of 0 Unknown, 1 Open, 2 Focus, 3 Edit and 4 Save; Type (raw) is "
            "the stored number. Item URL (as stored) is field 1 of the message in field 2, which the class "
            "names fileIdentity with the field itemURL: on all 4 records of the tested guest it held a file "
            "system path with no scheme, so it is reported as stored and not as a URL. Content Type "
            "Identifier is field 3, contentTypeIdentifier. App Bundle ID and App Bundle URL are fields 1 and "
            "2 of the message in field 4, the class's appIdentity with bundleIdentifier and bundleURL. "
            "Not reported: field 2's second field, the class's itemURLBookmarkData, which held 876 to 880 "
            "bytes of bookmark data on all 4 records. Also not reported: field 4's third field "
            "(bundleURLBookmarkData) and field 5 (remoteUser). No record of the tested guest held either. The class names "
            "come from macOS 27.2.1 (26B131); the tested guest is macOS 27.2.1 build 26B131. Known data "
            "from that guest, corpus key macos27_biome_docmenuscreenshot_known_20261211: 4 files were "
            "opened with open -a, two plain text and one Markdown file in TextEdit and one PNG in Preview, "
            "and each gave one record with Type 1, the file's path in Item URL (as stored), the file's "
            "content type (public.plain-text, net.daringfireball.markdown, public.png) and the opening "
            "app's bundle ID and file URL, The record times of the last three are 2 seconds apart. No separate time was logged for each open, so how close a record time is to the open is not measured. "
            "No document was edited or saved from inside an app on that guest, and no record held Type 2, 3 or 4, so which actions write "
            "Type 2, 3 or 4, whether an open from inside an app is recorded the same way, and whether the "
            "stream records every open are not established, and a file with no record here was not "
            "necessarily not opened. Type (raw) held 1 on all 4 rows, App Bundle URL held a file URL of the "
            "app on all 4 rows, and User and Sync Origin each held one value on all 4 rows. On four of the five other tested macOS images "
            "no file matches the declared paths. On adams_macbookpro_macos26 the stream file holds 1 record, not marked as written, so it gives no row."
        ),
        "sample_data": {
            "macos27_biome_docmenuscreenshot_known_20261211": "macOS 27.2.1 (26B131) | 4 rows",
            "magnet2021_macos_bigsur": "macOS 11.2.1 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "evidencelocker_macos14": "macOS 14.6.1 | 0 rows (no member matches the declared paths)",
            "mvs2026_macbookpro_macos15": "macOS 15.4 | 0 rows (no member matches the declared paths)",
            "adams_macbookpro_macos26": "macOS 26.2 | 0 rows (the stream file holds 1 record, not marked as written)",
        },
        "paths": ("*/Biome/streams/*/App.DocumentInteraction/local/*",
                  "*/Biome/streams/*/App.DocumentInteraction/remote/*"),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "file-description",
    },
    "macosBiomeAppMenuItem": {
        "name": "Biome App Menu Item",
        "description": "Records from the App.MenuItem Biome stream: record time, the bundle ID of the app, and "
                       "the stored path values of the item.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-11",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": (
            "Each file under the stream's local folder and under its remote folder is read as a SEGB file with the vendored ccl_segb package, except a file whose name begins with a dot and a file named lock, one row per record the file marks as written whose data ccl_segb can still read, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); the stream file on the tested guest is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. Sync Origin is Local for the local folder, or Remote with the name of the folder under remote the record came from. Sync Origin does not separate two files of one folder, and every file in a folder is read, so Source File names the file each row came from and the file its Record Offset counts from. Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. No file under a remote or tombstone folder, no version 1 file and no two-view repeat of a written record of this stream was in the tested data. "
            "Reads the App.MenuItem Biome stream, whose event class BiomeLibrary.framework on macOS 27.2.1 "
            "(26B131) gives as BMAppMenuItem. Bundle ID, Bundle URL and Menu Path are fields 1, 2 and 3, "
            "which the class names bundleID, bundleURL and path; it marks path as a repeated field, and "
            "DLEAPP joins its values with ' > ' in the order stored. The class names come from macOS "
            "27.2.1 (26B131); the tested guest is macOS 27.2.1 build 26B131, and those names come from a newer macOS than adams_macbookpro_macos26, which is macOS 26.2. Known data from that guest, "
            "corpus key macos27_biome_docmenuscreenshot_known_20261211: three clicks in Calculator's View "
            "menu, on Scientific, Programmer and Basic in that order, gave 3 records whose Bundle ID is "
            "com.apple.calculator and whose Menu Path is View > Scientific, View > Programmer and View > "
            "Basic, 2 to 3 seconds apart; each held 2 path values, the menu's name and then the item's. On "
            "adams_macbookpro_macos26 (macOS 26.2) the stream gives 39 rows from one user's local folder, "
            "with 12 distinct bundle IDs and 35 distinct menu paths, of which 31 rows hold one path value and "
            "8 hold two, so a path can hold one value, and what a one-value path names is "
            "not established; Bundle URL was empty on all 39 and User and Sync Origin each held one value. "
            "The earliest of the 4 records on the known-data guest has the bundle ID com.apple.SetupAssistant and one path value. It was written during Setup Assistant and was not a planned event. Whether a menu bar item, a "
            "keyboard shortcut and a context menu item each write a record, how a submenu item or a menu "
            "item with a changing title is recorded, and what decides whether a chosen item is recorded at "
            "all are not established; no record means nothing about whether an item was chosen. Bundle URL "
            "was empty on all 4 rows of the tested guest, which never held field 2, and User and Sync Origin each held "
            "one value on all 4 rows there. On the four other tested "
            "macOS images no file matches the declared paths."
        ),
        "sample_data": {
            "macos27_biome_docmenuscreenshot_known_20261211": "macOS 27.2.1 (26B131) | 4 rows",
            "magnet2021_macos_bigsur": "macOS 11.2.1 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "evidencelocker_macos14": "macOS 14.6.1 | 0 rows (no member matches the declared paths)",
            "mvs2026_macbookpro_macos15": "macOS 15.4 | 0 rows (no member matches the declared paths)",
            "adams_macbookpro_macos26": "macOS 26.2 | 39 rows",
        },
        "paths": ("*/Biome/streams/*/App.MenuItem/local/*",
                  "*/Biome/streams/*/App.MenuItem/remote/*"),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "list-details",
    },
    "macosBiomeScreenshots": {
        "name": "Biome Screenshots",
        "description": "Records from the Screenshots.Screenshot Biome stream: record time, the stored location, style and source "
                       "values with the framework's names for them, the file path as stored and its content hash.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-11",
        "last_update_date": "2026-12-11",
        "requirements": "none",
        "category": "macOS - Biome",
        "platforms": ("macOS",),
        "notes": (
            "Each file under the stream's local folder and under its remote folder is read as a SEGB file with the vendored ccl_segb package, except a file whose name begins with a dot and a file named lock, each written record that ccl_segb can still read gives one row for each screenshots value it holds, a record that holds none gives one row with those columns blank, and rows from one record share its Record Time and Record Offset, and each such record is read as one protobuf message whose fields are taken by number without a schema; a record that does not read as one is counted in the run log and not reported. Records the file does not mark as written are not reported; those ccl_segb returns are counted in the run log, and it returns none of the entries a version 2 file marks as empty. Files under a tombstone folder are not read. Record Time (UTC) is the time the SEGB file stores with each record, which ccl_segb reads from a version 2 file as seconds since 00:00:00 on 1 January 2001 and DLEAPP reports as UTC (Reference: CCL Solutions Group, ccl-segb, ccl_segb/ccl_segb2.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb2.py#L133-L142, and ccl_segb/ccl_segb_common.py, https://github.com/cclgroupltd/ccl-segb/blob/23c3f7d3d969a79627b738ba0a2486c31d675753/ccl_segb/ccl_segb_common.py#L5-L21); the stream file on the tested guest is SEGB version 2. User is the folder after Users in the source path, or root under private/var/root, and is blank when the input is one user's home folder whose path names no user. Sync Origin is Local for the local folder, or Remote with the name of the folder under remote the record came from. Sync Origin does not separate two files of one folder, and every file in a folder is read, so Source File names the file each row came from and the file its Record Offset counts from. Record Offset is where the record begins in its file: in a version 2 file that is the record's 8-byte header, which starts with its stored CRC, and the record's data begins 8 bytes later. When a logical extraction holds the stream under Users/ and under System/Volumes/Data/Users/, a record with the same offset, time and bytes in both is reported once, and the run log counts the repeats. No remote folder, tombstone folder, version 1 file or two-view repeat of a written record of this stream was in the tested data. "
            "Reads the Screenshots.Screenshot Biome stream, whose event class BiomeLibrary.framework on "
            "macOS 27.2.1 (26B131) gives as BMScreenshotsScreenshot, one field, screenshots, repeated, of "
            "the class BMScreenshot; DLEAPP reports one row for each screenshots value, and each record of "
            "the tested guest held one. Screenshot Source, Screenshot Location and Screenshot Style are "
            "fields 1, 2 and 6 of that message, which the class names screenshotSource, screenshotLocation "
            "and screenshotStyle and types as enums: source 0 Unknown, 1 EmbeddedScreen, 2 ExternalDisplay, "
            "3 CarPlay; location 0 Unknown, 1 PhotosLibrary, 2 FileSystem, 3 QuickNote, 4 Clipboard; style 0 "
            "Unknown, 1 EntireScreen, 2 SelectedWindow, 3 SelectedPortion. Each (raw) column is the stored "
            "number. File System URL (as stored) and Content Hash are fields 1 and 3 of the message in field "
            "4, the class's fileSystemId with fileSystemURL and contentHash; the file system path on the "
            "tested guest has no scheme, so it is reported as stored. Content Hash is shown as hexadecimal: "
            "on both records of the tested guest it equals the SHA-256 of the PNG file the path names, "
            "which was hashed on the guest after the capture, but the class does not state the algorithm "
            "and two records are the whole test, so match it against a file's hash with that in mind. Not "
            "reported: the second field of that message, the class's fileSystemBookmark, which held 729 bytes beginning with the binary plist signature on both records. Also not reported: the Photos library and Quick Note identifiers of the class (fields 3 and 5). No record held either. The class names come from macOS 27.2.1 (26B131); the tested guest is "
            "macOS 27.2.1 build 26B131. Known data from that guest, corpus key "
            "macos27_biome_docmenuscreenshot_known_20261211: 2 captures made with the Screenshot app's "
            "Capture button on its selection rectangle, 52 seconds apart, saved to the Desktop, gave 2 "
            "records, each with Source 2, Location 2 and Style 3 (the framework's ExternalDisplay, FileSystem and "
            "SelectedPortion), the saved file's path and the file's SHA-256 as Content Hash, between 6 "
            "and 7 seconds after the time in the saved file's name on both. The name gives the time to the second in the guest's time zone, UTC-8. The guest has one virtual display, so what "
            "ExternalDisplay means for a Source of 2 there is not established. Which screenshot tool or key combination, a selected window or the whole screen, "
            "a screenshot kept on the clipboard or in the Photos library or Quick Notes, and a screenshot "
            "of an external display each write which values were not exercised, so what Source, Location "
            "and Style hold for them is the framework's naming only, and whether a deleted screenshot "
            "keeps its record is not established. Screenshot Source, Location and Style each held one value "
            "on both rows of the tested guest. On the five other tested macOS images no file matches "
            "the declared paths."
        ),
        "sample_data": {
            "macos27_biome_docmenuscreenshot_known_20261211": "macOS 27.2.1 (26B131) | 2 rows",
            "magnet2021_macos_bigsur": "macOS 11.2.1 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "evidencelocker_macos14": "macOS 14.6.1 | 0 rows (no member matches the declared paths)",
            "mvs2026_macbookpro_macos15": "macOS 15.4 | 0 rows (no member matches the declared paths)",
            "adams_macbookpro_macos26": "macOS 26.2 | 0 rows (no member matches the declared paths)",
        },
        "paths": ("*/Biome/streams/*/Screenshots.Screenshot/local/*",
                  "*/Biome/streams/*/Screenshots.Screenshot/remote/*"),
        "output_types": ["html", "tsv", "timeline", "lava"],
        "artifact_icon": "screenshot",
    },
}

import plistlib
from datetime import datetime, timedelta, timezone

from scripts.ilapfuncs import artifact_processor, logfunc, webkit_timestampsconv
from scripts.macos_biome import double, fields, first, stream_records, text
from scripts.macos_plists import mac_absolute_utc, resolve_keyed_archive

def _as_stored(value):
    return '' if value is None else str(value)


def _bool(value):
    """A stored bool as True or False; any other stored value as stored."""
    if value == 1:
        return 'True'
    if value == 0:
        return 'False'
    return _as_stored(value)


def _enum_name(value, names):
    """The framework name for a stored integer, or '' when the number has no name."""
    if isinstance(value, bool) or not isinstance(value, int):
        return ''
    return names.get(value, '')


# usageState names, read from BiomeLibrary.framework BMAppWebUsage on macOS 27.2.1 (26B131).
_USAGE_STATES = {0: 'Unknown', 1: 'NotInUse', 2: 'InUse', 3: 'InFocus'}
# playbackState names, read from BiomeLibrary.framework BMMediaNowPlaying on macOS 27.2.1 (26B131).
_PLAYBACK_STATES = {0: 'Unknown', 1: 'Playing', 2: 'Paused', 3: 'Stopped', 4: 'Interrupted', 5: 'Seeking'}
# signal names, read from BiomeLibrary.framework BMSafariAutoPlay on macOS 27.2.1 (26B131).
_AUTOPLAY_SIGNALS = {0: 'Unknown', 1: 'DidNotWant', 2: 'MayNotWant', 3: 'MayWant'}
# usageType names, read from BiomeLibrary.framework BMNotificationUsage on macOS 27.2.1 (26B131).
_NOTIFICATION_USAGE_TYPES = {
    0: 'Unknown', 1: 'Receive', 2: 'DefaultAction', 3: 'SuppAction', 4: 'Clear', 5: 'ClearAll',
    6: 'IndirectClear', 7: 'Hidden', 8: 'Orb', 9: 'Dismiss', 10: 'AppLaunch', 11: 'Expired',
    12: 'TapCoalesce', 13: 'Deduped', 14: 'DevActivated', 15: 'DevUnlocked', 16: 'Pulldown',
    17: 'ReceivedAndDeliveredActively', 18: 'ReceivedAndDeliveredPassively', 19: 'Modified',
    20: 'TapExpand', 21: 'ShortLookDefaultAction', 22: 'ShortLookDismiss', 23: 'ShortLookClear',
    24: 'LongLookDefaultAction', 25: 'LongLookCustomAction', 26: 'LongLookDismiss', 27: 'LongLookRepark'}
# status names, read from BiomeLibrary.framework BMSiriRemembersInteraction on macOS 27.2.1 (26B131).
_SIRI_STATUSES = {0: 'Unknown', 1: 'Unspecified', 2: 'Ready', 3: 'InProgress', 4: 'Success', 5: 'Failure',
                  6: 'DeferredToApplication', 7: 'UserConfirmationRequired'}
# direction names, read from BiomeLibrary.framework BMSiriRemembersInteraction on macOS 27.2.1 (26B131).
# This numbering differs from INInteraction.h's (_DIRECTIONS below), where 1 is Outgoing.
_SIRI_DIRECTIONS = {0: 'Unknown', 1: 'Incoming', 2: 'Outgoing', 3: 'Bidirectional'}


def _signed64(value):
    """A varint read as unsigned, returned as the signed 64-bit integer it encodes."""
    if isinstance(value, bool) or not isinstance(value, int):
        return None
    return value - (1 << 64) if value >= (1 << 63) else value


def _read(context, label, row_for):
    """(rows, source path) for one stream: one row per written record that reads as a message."""
    records, sources = stream_records(context, label)
    rows = []
    unreadable = 0
    for record in records:
        try:
            found = fields(record.data)
        except ValueError:
            unreadable += 1
            continue
        made = row_for(found)
        for one in (made if isinstance(made, list) else [made]):
            rows.append((record.time,) + one + (record.user, record.origin, record.source, record.offset))
    if unreadable:
        logfunc(f'{label}: {unreadable} written record(s) did not read as a protobuf message and '
                'are not reported')
    rows.sort(key=lambda row: (row[0], str(row[-2]), row[-1]))
    return rows, '\n'.join(sources)


@artifact_processor
def macosBiomeAppInFocus(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'Bundle ID', 'Starting',
                    'Launch Reason (as stored)', 'Transition Reason (as stored)', 'App Version (as stored)',
                    'Bundle Version (as stored)', 'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome App In Focus', lambda f: (
        text(first(f, 6)), _bool(first(f, 3)), text(first(f, 1)), text(first(f, 14)),
        text(first(f, 9)), text(first(f, 10))))
    return data_headers, rows, source


@artifact_processor
def macosBiomeAppWebUsage(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'URL', 'Domain', 'Bundle ID', 'GUID (as stored)',
                    'Usage State', 'Usage State (raw)', 'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome App Web Usage', lambda f: (
        text(first(f, 4)), text(first(f, 5)), text(first(f, 6)), text(first(f, 1)),
        _enum_name(first(f, 3), _USAGE_STATES), _as_stored(first(f, 3))))
    return data_headers, rows, source


@artifact_processor
def macosBiomeSafariNavigations(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'URL', 'Host', 'Country Code (as stored)',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome Safari Navigations', lambda f: (
        text(first(f, 8)), text(first(f, 1)), text(first(f, 5))))
    return data_headers, rows, source


@artifact_processor
def macosBiomeNotificationUsage(context):
    data_headers = (('Record Time (UTC)', 'datetime'), ('Absolute Timestamp (UTC)', 'datetime'),
                    'Bundle ID', 'Usage Type', 'Usage Type (raw)', 'UUID (as stored)', 'User', 'Sync Origin',
                    'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome Notification Usage', lambda f: (
        _notification_time(first(f, 2)), text(first(f, 4)),
        _enum_name(first(f, 3), _NOTIFICATION_USAGE_TYPES), _as_stored(first(f, 3)), text(first(f, 5))))
    return data_headers, rows, source


@artifact_processor
def macosBiomeNowPlaying(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'Title', 'Artist',
                    'Bundle ID or Process (as stored)', 'Playback State', 'Playback State (raw)', 'User',
                    'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome Now Playing', lambda f: (
        text(first(f, 8)), text(first(f, 5)), text(first(f, 15)),
        _enum_name(first(f, 3), _PLAYBACK_STATES), _as_stored(first(f, 3))))
    return data_headers, rows, source


def _wifi_status(value):
    if value == 1:
        return 'Connected'
    if value == 0:
        return 'Disconnected'
    return _as_stored(value) + ' (as stored)' if value is not None else ''


@artifact_processor
def macosBiomeWifi(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'SSID', 'Status', 'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome Wi-Fi Connections', lambda f: (
        text(first(f, 1)), _wifi_status(first(f, 2))))
    return data_headers, rows, source


def _submessage(value):
    """Re-parse a length-delimited value as a nested message, or {} on failure."""
    if isinstance(value, (bytes, bytearray)):
        try:
            return fields(value)
        except ValueError:
            return {}
    return {}


_UNIX_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)


def _unix_double(value):
    """An 8-byte little-endian double read as seconds since 1970 UTC, or ''."""
    seconds = double(value)
    if seconds is None:
        return ''
    # Added to the epoch rather than passed to datetime.fromtimestamp, which on Windows fails
    # before 1970 and after the year 3000, so every platform gives the same result.
    try:
        return _UNIX_EPOCH + timedelta(seconds=seconds)
    except (OverflowError, ValueError):
        return ''


def _mac2001_double(value):
    """An 8-byte little-endian double read as seconds since 2001 UTC, or ''."""
    seconds = double(value)
    if seconds is None:
        return ''
    try:
        return webkit_timestampsconv(seconds)
    except (OverflowError, OSError, ValueError):
        return ''


# NSDate.distantPast and distantFuture as Cocoa seconds, the values iLEAPP's conversion blanks.
_COCOA_DISTANT = (-63114076800, 63113904000)


def _notification_time(value):
    """Field 2 as a UTC datetime; '' for an absent value, a stored 0 or an NSDate sentinel."""
    seconds = double(value)
    if not seconds or seconds in _COCOA_DISTANT:
        return ''
    return _mac2001_double(value)


def _participants(found):
    """Join each top-level field 2 item as 'key: identifiers' from its field 1 and every field 2 entity."""
    parts = []
    for item in found.get(2, []):
        entry = _submessage(item)
        name = text(first(entry, 1))
        value = ', '.join(v for v in (text(first(_submessage(entity), 1)) for entity in entry.get(2, []))
                          if v)
        if name or value:
            parts.append(f'{name}: {value}' if name else value)
    return '; '.join(parts)


@artifact_processor
def macosBiomeSiriInteractionHistory(context):
    data_headers = (('Record Time (UTC)', 'datetime'), ('Interaction Time (UTC)', 'datetime'),
                    'Bundle ID', 'Intent Class (as stored)', 'GUID (as stored)',
                    'Interaction GUID (as stored)', 'User', 'Sync Origin',
                    'Source File', 'Record Offset')

    def row_for(f):
        meta = _submessage(first(f, 1))
        return (_unix_double(first(meta, 8)), text(first(meta, 4)), text(first(meta, 2)),
                text(first(meta, 1)), text(first(meta, 13)))
    rows, source = _read(context, 'Biome Siri Interaction History', row_for)
    return data_headers, rows, source


@artifact_processor
def macosBiomeSiriMessageHistory(context):
    data_headers = (('Record Time (UTC)', 'datetime'), ('Message Time (UTC)', 'datetime'),
                    'Direction', 'Direction (raw)', 'Status', 'Status (raw)', 'Bundle ID',
                    'Intent Class (as stored)', 'Chat ID (as stored)', 'Message GUID (as stored)', 'Entities',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')

    def row_for(f):
        meta = _submessage(first(f, 1))
        return (_unix_double(first(meta, 8)), _enum_name(first(meta, 6), _SIRI_DIRECTIONS),
                _as_stored(first(meta, 6)), _enum_name(first(meta, 5), _SIRI_STATUSES),
                _as_stored(first(meta, 5)), text(first(meta, 4)),
                text(first(meta, 2)), text(first(meta, 12)), text(first(meta, 13)),
                _participants(f))
    rows, source = _read(context, 'Biome Siri Message History', row_for)
    return data_headers, rows, source


@artifact_processor
def macosBiomeDKWifi(context):
    data_headers = (('Record Time (UTC)', 'datetime'), ('Event Time (UTC)', 'datetime'),
                    'Time Zone Offset (seconds)', 'Event (as stored)', 'Device (as stored)', 'GUID (as stored)', 'User',
                    'Sync Origin', 'Source File', 'Record Offset')

    def row_for(f):
        return (_mac2001_double(first(f, 2)), _as_stored(_signed64(first(f, 10))),
                text(first(_submessage(first(f, 1)), 1)),
                text(first(_submessage(first(f, 4)), 3)), text(first(f, 5)))
    rows, source = _read(context, 'Biome Wi-Fi Connection Events', row_for)
    return data_headers, rows, source


@artifact_processor
def macosBiomeScreenTimeAppUsage(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'Bundle ID', 'Event (as stored)',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome ScreenTime App Usage', lambda f: (
        text(first(f, 3)), text(first(f, 1))))
    return data_headers, rows, source


@artifact_processor
def macosBiomeBluetoothUseCase(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'Field 1 (as stored)', 'Field 2 (as stored)',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome Bluetooth Use Case', lambda f: (
        _as_stored(first(f, 1)), _as_stored(first(f, 2))))
    return data_headers, rows, source


_DIRECTIONS = {0: 'Unspecified', 1: 'Outgoing', 2: 'Incoming'}
_HANDLING_STATUSES = {0: 'Unspecified', 1: 'Ready', 2: 'In Progress', 3: 'Success', 4: 'Failure',
                      5: 'Deferred To Application', 6: 'User Confirmation Required'}


def _named(value, names):
    """The INInteraction.h name for a stored number, with the number beside it."""
    if isinstance(value, bool) or not isinstance(value, int):
        return ''
    name = names.get(value)
    return f'{name} ({value})' if name else str(value)


def _interaction(found):
    """The INInteraction archived in field 8 as a plain dict, or None."""
    raw = first(found, 8)
    if not isinstance(raw, (bytes, bytearray)):
        return None
    try:
        archive = plistlib.loads(bytes(raw))
    except (plistlib.InvalidFileException, ValueError, TypeError, OverflowError):
        return None
    root = resolve_keyed_archive(archive)
    return root if isinstance(root, dict) else None


@artifact_processor
def macosBiomeAppIntent(context):
    data_headers = (('Record Time (UTC)', 'datetime'), ('Interval Start (UTC)', 'datetime'), 'Bundle ID',
                    'Intent Class (as stored)', 'Action (as stored)', 'Direction', 'Handling Status',
                    'Group ID (as stored)', 'Interaction ID (as stored)',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')
    unread = []

    def row_for(f):
        interaction = _interaction(f)
        if interaction is None:
            unread.append(1)
            interaction = {}
        interval = interaction.get('dateInterval')
        start = interval.get('NS.startDate') if isinstance(interval, dict) else None
        group, identifier = interaction.get('groupIdentifier'), interaction.get('identifier')
        return (start if isinstance(start, datetime) else '', text(first(f, 2)), text(first(f, 4)),
                text(first(f, 5)), _named(interaction.get('direction'), _DIRECTIONS),
                _named(interaction.get('intentHandlingStatus'), _HANDLING_STATUSES),
                group if isinstance(group, str) else '', identifier if isinstance(identifier, str) else '')

    rows, source = _read(context, 'Biome App Intents', row_for)
    if unread:
        logfunc(f'Biome App Intents: field 8 of {len(unread)} record(s) did not read as a keyed '
                'archive; their interaction columns are blank')
    return data_headers, rows, source


@artifact_processor
def macosBiomeDiscoverabilitySignals(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'Content Identifier', 'Context', 'OS Build',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome Discoverability Signals', lambda f: (
        text(first(f, 1)), text(first(f, 2)), text(first(f, 3))))
    return data_headers, rows, source


@artifact_processor
def macosBiomeMediaUsage(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'Field 1 (as stored)', 'Bundle ID (as stored)',
                    'URL (as stored)', 'Blob URL (as stored)', 'Field 5 (as stored)', 'UUID (as stored)',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome App Media Usage', lambda f: (
        _as_stored(first(f, 1)), text(first(f, 2)), text(first(f, 3)), text(first(f, 4)),
        _as_stored(first(f, 5)), text(first(f, 8))))
    return data_headers, rows, source


@artifact_processor
def macosBiomeSafariAutoPlay(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'Host (as stored)', 'Signal', 'Signal (raw)',
                    'Country Code (as stored)', 'Privacy Proxy',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome Safari AutoPlay', lambda f: (
        text(first(f, 1)), _enum_name(first(f, 3), _AUTOPLAY_SIGNALS), _as_stored(first(f, 3)),
        text(first(f, 4)), _bool(first(f, 5))))
    return data_headers, rows, source


def _joined(values):
    return '; '.join(v for v in values if v)


def _search_results(found):
    uris, labels = [], []
    for result in found.get(2, []):
        sub = _submessage(result)
        uris.append(text(first(sub, 1)))
        labels.append(text(first(sub, 2)))
    return _joined(uris), _joined(labels)


@artifact_processor
def macosBiomeSystemSettingsSearchTerms(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'Search Term', 'Result URIs', 'Result Labels',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome System Settings Search Terms', lambda f: (
        (text(first(f, 1)),) + _search_results(f)))
    return data_headers, rows, source


def _intent_row(found):
    intent = _submessage(first(found, 6)) or _submessage(first(found, 5))
    params, types, titles, urls = [], [], [], []
    for slot in intent.get(7, []):
        slot = _submessage(slot)
        params.append(text(first(slot, 1)))
        payload = _submessage(first(slot, 2))
        types.append(text(first(_submessage(first(_submessage(first(payload, 1)), 3)), 1)))
        display = _submessage(first(_submessage(first(payload, 3)), 1))
        titles.append(text(first(display, 1)))
        urls.append(text(first(display, 4)))
    phrase = _submessage(first(_submessage(first(_submessage(first(found, 8)), 2)), 1))
    return (_unix_double(first(found, 4)), text(first(found, 1)), text(first(intent, 1)), _joined(params),
            _joined(types), _joined(titles), _joined(sorted(set(u for u in urls if u))),
            text(first(phrase, 1)))


@artifact_processor
def macosBiomeAppIntentsTranscript(context):
    data_headers = (('Record Time (UTC)', 'datetime'), ('Intent Time', 'datetime'), 'Bundle ID',
                    'Intent Class', 'Parameters', 'Entity Types', 'Entity Titles', 'App URL',
                    'Phrase Template', 'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome App Intents Transcript', _intent_row)
    return data_headers, rows, source


@artifact_processor
def macosBiomeSafariPageViews(context):
    data_headers = (('Page Time (UTC)', 'datetime'), ('Record Time (UTC)', 'datetime'), 'URL', 'Title', 'Content',
                    'Content Is Reader Text (as stored)', 'Unique ID', 'Domain ID', 'Content Protection',
                    'Persona ID', 'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome Safari Page Views', lambda f: (
        mac_absolute_utc(double(first(f, 3))), text(first(f, 7)), text(first(f, 4)), text(first(f, 5)),
        _as_stored(first(f, 6)), text(first(f, 1)), text(first(f, 2)), text(first(f, 8)), text(first(f, 9))))
    # _read leads each row with the record time and sorts on it; the page time leads here.
    rows = [(row[1], row[0]) + row[2:] for row in rows]
    rows.sort(key=lambda row: (str(row[0]), row[1], str(row[-2]), row[-1]))
    return data_headers, rows, source


@artifact_processor
def macosBiomeNotesHarvest(context):
    data_headers = (('Record Time (UTC)', 'datetime'), ('Absolute Timestamp (UTC)', 'datetime'), 'Title',
                    'Content',
                    'Unique ID', 'Domain ID', 'Content Protection', 'Persona ID', 'User', 'Sync Origin',
                    'Source File', 'Record Offset')
    # Record Time leads and drives the timeline because field 3 (Absolute Timestamp) was 0 on most records.
    rows, source = _read(context, 'Biome Notes Harvest', lambda f: (
        mac_absolute_utc(double(first(f, 3))), text(first(f, 4)), text(first(f, 5)), text(first(f, 1)),
        text(first(f, 2)), text(first(f, 6)), text(first(f, 7))))
    return data_headers, rows, source


# type names, read from BiomeLibrary.framework BMAppDocumentInteraction on macOS 27.2.1 (26B131).
_DOCUMENT_TYPES = {0: 'Unknown', 1: 'Open', 2: 'Focus', 3: 'Edit', 4: 'Save'}
# screenshotSource, screenshotLocation and screenshotStyle names, read from BiomeLibrary.framework
# BMScreenshot on macOS 27.2.1 (26B131).
_SCREENSHOT_SOURCES = {0: 'Unknown', 1: 'EmbeddedScreen', 2: 'ExternalDisplay', 3: 'CarPlay'}
_SCREENSHOT_LOCATIONS = {0: 'Unknown', 1: 'PhotosLibrary', 2: 'FileSystem', 3: 'QuickNote', 4: 'Clipboard'}
_SCREENSHOT_STYLES = {0: 'Unknown', 1: 'EntireScreen', 2: 'SelectedWindow', 3: 'SelectedPortion'}


@artifact_processor
def macosBiomeAppDocumentInteraction(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'Type', 'Type (raw)', 'Item URL (as stored)',
                    'Content Type Identifier', 'App Bundle ID', 'App Bundle URL',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')

    def row_for(found):
        item = _submessage(first(found, 2))
        app = _submessage(first(found, 4))
        return (_enum_name(first(found, 1), _DOCUMENT_TYPES), _as_stored(first(found, 1)),
                text(first(item, 1)), text(first(found, 3)), text(first(app, 1)), text(first(app, 2)))

    rows, source = _read(context, 'Biome App Document Interaction', row_for)
    return data_headers, rows, source


@artifact_processor
def macosBiomeAppMenuItem(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'Bundle ID', 'Menu Path', 'Bundle URL',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')
    rows, source = _read(context, 'Biome App Menu Item', lambda f: (
        text(first(f, 1)), ' > '.join(text(v) for v in f.get(3, [])), text(first(f, 2))))
    return data_headers, rows, source


@artifact_processor
def macosBiomeScreenshots(context):
    data_headers = (('Record Time (UTC)', 'datetime'), 'Screenshot Location', 'Screenshot Location (raw)',
                    'Screenshot Style', 'Screenshot Style (raw)', 'File System URL (as stored)',
                    'Content Hash (hex)', 'Screenshot Source', 'Screenshot Source (raw)',
                    'User', 'Sync Origin', 'Source File', 'Record Offset')

    def row_for(found):
        entries = []
        for value in found.get(1, []):
            shot = _submessage(value)
            where = _submessage(first(shot, 4))
            digest = first(where, 3)
            entries.append((
                _enum_name(first(shot, 2), _SCREENSHOT_LOCATIONS), _as_stored(first(shot, 2)),
                _enum_name(first(shot, 6), _SCREENSHOT_STYLES), _as_stored(first(shot, 6)),
                text(first(where, 1)), bytes(digest).hex() if isinstance(digest, (bytes, bytearray)) else '',
                _enum_name(first(shot, 1), _SCREENSHOT_SOURCES), _as_stored(first(shot, 1))))
        return entries or [('', '', '', '', '', '', '', '')]

    rows, source = _read(context, 'Biome Screenshots', row_for)
    return data_headers, rows, source
