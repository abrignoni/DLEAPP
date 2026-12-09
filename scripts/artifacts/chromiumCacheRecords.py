__artifacts_v2__ = {
    "chromiumCacheRecords": {
        "name": "Chromium Cache Records",
        "description": "Entries of the HTTP disk cache of Google Chrome, Microsoft Edge, Brave, Vivaldi, Opera, "
                       "Opera GX, 360 Safe Browser and Chromium profiles on Windows: cached URL, HTTP status, content type, body size, the name of the cache file its body address points to, the "
                       "entry's created and last used times, the request, response and original response times, the "
                       "remote socket address and port stored for the response, the subject, issuer and validity of the "
                       "stored server certificate, the stored truncated, prefetch and proxy flags and the stored proxy chain, and the cached "
                       "picture, video or audio, and whether the entry is in the normal or evicted state.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-11-03",
        "last_update_date": "2026-12-09",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows",),
        "notes": "One row per entry of the HTTP disk cache of a Chromium-based browser profile on Windows, "
                 "read from the blockfile cache (an index file with data_0 to data_3 and f_ files) in the "
                 "profile's Cache/Cache_Data folder or, on the older tested builds, its Cache folder. Every "
                 "entry the index reaches through its hash chains is read. Entry State is Normal for an entry "
                 "in the ENTRY_NORMAL state and Evicted for one in the ENTRY_EVICTED state; an entry in any "
                 "other state is not reported "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/disk_cache/blockfile/disk_format.h#L117-L144). "
                 "When Chromium trims its HTTP disk cache with its newer eviction, the default for that cache (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/disk_cache/blockfile/backend_impl.cc#L282-L285), it deletes an evicted entry's streams, keeps its EntryStore with the key and creation time, sets ENTRY_EVICTED and puts its rankings node on the deleted list (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/disk_cache/blockfile/eviction.cc#L278-L288, https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/disk_cache/blockfile/entry_impl.cc#L512-L525; https://github.com/chromium/chromium/blob/108.0.5359.125/net/disk_cache/blockfile/eviction.cc#L293-L303 at Chrome 108). When the whole cache is emptied, or the older eviction is in use, the entry is doomed instead (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/disk_cache/blockfile/eviction.cc#L278-L279). Rankings::Insert stamps the node's last_used with the current time (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/disk_cache/blockfile/rankings.cc#L184-L189 and #L295; https://github.com/chromium/chromium/blob/108.0.5359.125/net/disk_cache/blockfile/rankings.cc#L189-L194 and #L287). So, read from the source and not tested against a logged eviction, on an Evicted row the URL and Created are the entry's own and Last Used is the stored last_used of its rankings node, which is the time of eviction once Chromium has put the node on the deleted list; Chromium stores the evicted state just before that step (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/disk_cache/blockfile/eviction.cc#L286-L288), so a row captured between the two, or left by a crash there, keeps its earlier last-used time; the response columns, Body File and Cached Media are blank and Body Size (bytes) is 0. When an entry with the same key is created again, Chromium reuses the evicted record and sets it back to the normal state (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/disk_cache/blockfile/backend_impl.cc#L1896-L1908, https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/disk_cache/blockfile/eviction.cc#L428-L438). Two tested images hold evicted entries, each in one Chrome profile: pc_mus_001_win11 has 1,747 (1,745 keyed 1/0/ and 2 Range_ children, on 94 hosts), with Reuse Count 0 on all and Last Used within 15 hours of one UTC date, and lonewolf_win10 has 7,078 (7,075 with no Key Prefix and 3 with a numeric one, on 645 hosts), with Reuse Count 0 to 9 (0 on 4,148) and Last Used across 29 hours on two UTC dates. On all 8,825 the response columns and Cached Media are blank, Body Size (bytes) is 0 and Created is earlier than Last Used. The other profiles on pc_mus_001_win11 and the other six tested images (both known data images, windows11_arm_chrome_media_k8_known_20261206, cfreds_leakage_win7, hexordia_mvs2025_win11 and ou_ransomware_server2022) have no evicted entry, the normal-state row counts of every tested image are those recorded before evicted entries were read, and on pc_mus_001_win11 the 18,673 rows in the normal state hold the same values in every column, Cached Media included (set on 6,315 rows in both runs), as before. When Chromium deletes an entry it overwrites the entry's block with zeros (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/disk_cache/blockfile/block_files.cc#L353-L354, https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/disk_cache/blockfile/entry_impl.cc#L537), so nothing of it is left there to report. An entry still in the ENTRY_DOOMED state is not reported. "
                 "Created is the entry's creation_time and Last Used the last_used of its rankings node, "
                 "base::Time values, microseconds since 1601-01-01 UTC "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/disk_cache/blockfile/disk_format.h#L154-L162). "
                 "Reuse Count is the entry's reuse_count as stored, which disk_format.h describes as how often "
                 "the entry is used. On windows11_arm_chromium_cache_known_20261103, where Chrome 157 and Edge "
                 "156 each loaded three URLs in two rounds, the second round starting 60 seconds after the "
                 "first ended, Created fell 0.01 to 0.14 seconds after each logged first load of those URLs "
                 "began and Last Used 0.007 to 0.018 seconds after each second load began; Reuse Count held 1 "
                 "on the six entries of the logged URLs and on one script entry per browser whose Last Used "
                 "fell 78 seconds after Created, and 0 on the other three entries per browser, whose Last Used "
                 "fell within 0.4 seconds of Created. On no tested row was Last Used earlier than Created. "
                 "Response Time and Request Time are the response_time and request_time of the entry's "
                 "HttpResponseInfo, read as Chromium writes it: a pickle of flags, extra flags when flag bit "
                 "31 is set, the request time, the response time, an original response time when extra flag "
                 "bit 2 is set, then the raw headers "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/http/http_response_info.cc#L168-L209, "
                 "and "
                 "https://github.com/chromium/chromium/blob/65.0.3325.181/net/http/http_response_info.cc#L130-L158 "
                 "for Chrome 65). On that known data Request Time fell 0.01 to 0.24 seconds and Response Time "
                 "0.10 to 0.28 seconds after each first load began, and neither moved after the second load. A "
                 "response info whose version is not 3, the only version Chromium reads "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/http/http_response_info.cc#L48-L51), "
                 "or whose pickle is shorter than its header states, leaves Response Time, Request Time, HTTP "
                 "Status and Content Type blank: 286 of the 42,160 tested entries in the normal state: 244 held no response info "
                 "(3 of them quicserverinfo entries), 41 were quicserverinfo entries whose stored data is not "
                 "a response info of version 3, and 1 on lonewolf_win10 was 4 bytes shorter than its header "
                 "states. On the other 41,874 the times, status line and headers equal what DLEAPP's other "
                 "cache reader takes from the same bytes. HTTP Status is the code in the stored status line, "
                 "as stored, and Content Type the media type of the content-type header, lower-cased. Body "
                 "Size (bytes) is the size stored for the body stream. URL is the entry key's URL: Chrome 65 "
                 "keys are the URL, preceded by an upload id for an upload "
                 "(https://github.com/chromium/chromium/blob/65.0.3325.181/net/http/http_cache.cc#L570-L583); "
                 "current keys carry a credential and upload id prefix and, when the cache is split by site, "
                 "an isolation key after _dk_, and the URL is the text after the key's rightmost space, as "
                 "Chromium reads it "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/http/http_cache.cc#L783-L893). "
                 "Isolation Key is that isolation key, with its s_ or cn_ marker kept, and Key Prefix the text "
                 "before it, both as stored; 236 tested keys of entries in the normal state, and 2 of evicted ones, began with Range_, the key Chromium gives a child entry holding up to one MiB of a "
                 "sparse entry's data, Range_<parent key>:<signature>:<child number>, both numbers in "
                 "hexadecimal "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/disk_cache/blockfile/sparse_control.cc#L54-L65 and #L538-L541), and a key that names no resource URL, such as a quicserverinfo entry, is kept "
                 "whole in Key Prefix with URL blank. Host is the URL's host. Body File is the base name of the file the entry's body address points to, built from the address; a name here does not show that the file is in the extraction. An address with a separate file gives f_ and at least six hexadecimal digits (six on every tested row), and one in a block file gives data_ and a number, which several bodies share, so a data_ name says the body is not in an f_ file and does not single one body out "
                 "(address layout https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/disk_cache/blockfile/addr.h#L36-L59, names https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/disk_cache/blockfile/backend_impl.cc#L744-L752 and https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/disk_cache/blockfile/block_files.cc#L28 and #L658). It is blank where Body Size (bytes) is 0, which includes a sparse entry whose data is in its Range_ children, and when the body address is not set or has a file type the reader does not read; no tested row had that last case. On "
                 "windows11_arm_chromium_cache_known_20261103 its 3 f_ rows (Chrome f_000001; Edge f_000001 and "
                 "f_000002) each name a file in that browser's Cache_Data folder in the zip whose size equals "
                 "Body Size (bytes) and whose first bytes are a PNG signature for the two image/png rows and the "
                 "start of a JSON object for the application/json row; on windows11_arm_opera_360_cache_known_20261120, "
                 "of its 261 rows, 57 have an f_ name, 191 a data_ name and 13 are blank, each blank with Body Size (bytes) 0. "
                 "On windows11_arm_chrome_media_k8_known_20261206 (Chrome 157.0.8103.51, one 3 second audio file requested by a page's autoplay audio element from a local web server, 4 rows) the audio/wav row, Body Size (bytes) 48044, shows f_000001, "
                 "a member of the zip of the same size whose SHA-1 is the one in the name of its Cached Media file, and the three small rows (335, 79 and 81 bytes) show data_1. "
                 "The column was not run on a Media Cache folder, whose rows come from the same code: Chrome 157.0.8103.51 on Windows (k8) and Chromium 157.0.8103.38 on Ubuntu (ubuntu2604_arm64_chromium_cmdline_k7_known_20261206) each cached an audio file and created no Media Cache folder, "
                 "and among the registered images only lonewolf_win10 and cfreds_leakage_win7 hold one (see the notes of Chromium Media Cache Records). It was not run on the "
                 "other registered images. Cached Media is the body of an "
                 "image, video or audio entry, with its Content-Encoding (gzip, deflate, br, and zstd on "
                 "Python 3.14 or with the zstandard package) undone; Chromium also zstd-compresses some bodies "
                 "on disk, marked by extra flag bit 4 "
                 "(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/http/http_response_info.cc#L140-L157), "
                 "which is undone first, a branch no tested entry exercised (exercised on a constructed body "
                 "only). A body whose data is not in the cache files is absent, and a body that does not "
                 "decode is shown as stored. A picture, video or audio entry stored as a "
                 "sparse entry, whose data is in Range_ children, is shown when its children hold all of it, read "
                 "as the notes of Chromium Media Cache Records describe: 35 of the 41 such entries on the tested "
                 "images (1 of 1 on hexordia_mvs2025_win11, 16 of 22 on ou_ransomware_server2022, 18 of 18 on "
                 "pc_mus_001_win11); its Body Size (bytes) stays 0 as stored. Each of the 35 decodes in ffmpeg "
                 "with no error, and each of the 31 among them that begins as an MP4 or WebM container (23 by "
                 "Content Type, plus 8 labelled audio/mpeg) ends exactly where its top-level boxes or its EBML "
                 "Segment say it does. Every image, video and audio entry with a stored body, or a sparse body held whole, "
                 "on the tested images was shown: 14,257 rows, 13,992 of them images. Browser, Profile and User come "
                 "from the path, as in the other Chromium artifacts, and separate every cache folder on the "
                 "tested images; the folder's index file is in the source list of the report. Tested: "
                 "windows11_arm_chromium_cache_known_20261103 (Chrome 157.0.8103.39 and Edge 156.0.4314.58, 14 "
                 "rows), cfreds_leakage_win7 (2,345), hexordia_mvs2025_win11 (5,273), lonewolf_win10 (Chrome "
                 "65.0.3325.181, 12,962), ou_ransomware_server2022 (2,893) and pc_mus_001_win11 (Chrome "
                 "108.0.5359.125 and Edge 108.0.1462.54, 18,673), counting entries in the normal state, plus the evicted entries above; on pc_mus_001_win11 the Guest Profile and "
                 "System Profile caches held no entry. Isolation Key had no value on any row of "
                 "cfreds_leakage_win7 or lonewolf_win10, whose keys are not split by site. Every count of entries in the normal state and of response info above was "
                 "taken on those six images (the evicted-entry counts cover the eight images named with them) and leaves out Opera, Opera GX and 360 Safe Browser, which were tested on "
                 "windows11_arm_opera_360_cache_known_20261120: Opera 140.0.6074.36 (57 rows), Opera GX "
                 "139.0.6053.63 (198) and 360 Safe Browser 16.1.2000.64 (6). Each loaded two local test pages. "
                 "Opera and Opera GX also loaded https://example.com/ and made their own start-page requests, so 4 "
                 "of Opera's 57 rows and 6 of Opera GX's 198 are the local test pages. All 6 of 360 Safe Browser's "
                 "are. All three wrote a blockfile cache in Cache/Cache_Data. On that image Opera and Opera GX kept "
                 "that folder under AppData/Local/Opera Software, apart from the rest of the profile in "
                 "AppData/Roaming, and 360 Safe Browser kept it under AppData/Roaming/360se6/User Data. On that "
                 "image ccl_chromium_reader 0.3.19 returned the same set of entry keys for each browser's cache. "
                 "The test picture from all three, and the test video from Opera GX and 360 Safe Browser, stored as "
                 "a sparse entry, were shown byte-identical to the files served. The test server logged no request "
                 "for the video from Opera, and its cache holds no entry for it. The zip holds no Media Cache or "
                 "Application Cache folder for any of the three. Profile held Default and User one "
                 "value on all 261 rows of that image. "
                 "Original Response Time is the original_response_time stored when extra flag bit 2 is set, blank otherwise (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_response_info.cc#L152-L153 and #L203-L209). Truncated, Unused Since Prefetch and Proxy Flag give bits 12, 21 and 15 of the stored flags as Yes or No, blank where the response info does not parse (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_response_info.cc#L74-L75, #L83-L85 and #L104). Chromium's comment says bit 12 is set if the request was cancelled before completion, so a row with Truncated Yes can show a partial body in Cached Media. Chromium sets bit 21 on a response fetched by a request carrying its prefetch load flag. When a request reads the entry and its prefetch flag does not match the stored bit, Chromium flips the bit in storage: a request without the flag clears it and a request with the flag sets it (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_network_transaction.cc#L471-L473, https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_cache_transaction.cc#L1813-L1821 and #L2222). Yes says the last request that fetched or read the entry carried the prefetch load flag. It does not show that a prefetch first stored the entry, or that anyone saw it. Bit 15 is marked deprecated at that commit and nothing there sets it (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_response_info.cc#L83-L85 and #L451-L508), while Chrome 65 and 108 set it for a response fetched through an explicit proxy (https://github.com/chromium/chromium/blob/65.0.3325.181/net/http/http_response_info.cc#L300-L301, https://github.com/chromium/chromium/blob/108.0.5359.125/net/http/http_response_info.cc#L430-L431). Proxy Flag No therefore does not show that no proxy was used. Proxy Chain is the proxy chain Chromium stores with the response when extra flag bit 1 is set, which Chromium describes as the proxy chain used to fetch this response and sets from the request's proxy info (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_response_info.h#L118-L119, https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_network_transaction.cc#L2957, https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_response_info.cc#L388-L395 and #L568-L570). It is read in the order ProxyChain::InitFromPickle and ProxyServer::CreateFromPickle read it: an int, a count, then each proxy's scheme and host:port (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/base/proxy_chain.cc#L59-L82, https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/base/proxy_server.cc#L121-L135), with the scheme named from ProxyServer::Scheme (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/base/proxy_server.h#L32-L41), and a scheme value outside that list is shown as its number. Chromium's validity checks on the chain are not applied, and a negative count leaves the column blank. Direct is a stored chain with no proxies, which Chromium calls a direct chain (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/base/proxy_chain.h#L71-L72 and #L145-L149) and does not count as fetched through a proxy (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_response_info.cc#L633-L635); otherwise each proxy is listed in order as scheme and host:port. Chromium's own comment says a transparent proxy cannot be known from this (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_response_info.h#L113-L116), so Direct says the browser used no explicit proxy, not that nothing sat between it and the server. Proxy Chain is blank when no chain is stored, when the response info does not parse, when Remote IP and Remote Port are blank because a field before them could not be read (signed certificate timestamps among them), or when the fields after the address do not end exactly at the end of the pickle. On any row without Direct in Proxy Chain, Remote IP may be the address of a proxy. Remote IP and Remote Port are the socket host string and the uint16 port stored after the headers, found by reading the fields before them in the order HttpResponseInfo::InitFromPickle reads them: the certificate chain (bit 8), certificate status (bit 10), security bits (bit 9), SSL connection status (bit 16), signed certificate timestamps (bit 20) and vary data (bit 11) (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_response_info.cc#L211-L277). Both are blank when the stored host is empty and the port 0, which is what Chromium writes for an unset endpoint (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_response_info.cc#L540-L541). Chromium's header comment says this is the address the content originally came from, even if the response was later revalidated from another address (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_response_info.h#L143-L149), while a 304 or 206 update replaces the stored certificate (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_cache_transaction.cc#L2203-L2224), so the address and the certificate on one row can come from different connections. Vary data is read as HttpVaryData stores it: since chromium d6771aa2ab7ec664799434a8b84015039272d0bb an int hash type, 0 before a 16-byte MD5 digest and 1 before a 32-byte SHA-256 digest (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_vary_data.cc#L148-L175), and before that commit the 16-byte digest alone (https://github.com/chromium/chromium/blob/108.0.5359.125/net/http/http_vary_data.cc#L56-L69); a hash type other than 0 or 1 is read as the older layout, and the run log counts each layout (hash type values https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_vary_data.h#L50-L52). An older digest's first four bytes can also read as 0 or 1, so for those values both layouts are tried and the one whose remaining fields, read as InitFromPickle reads them up to the proxy chain and stored body sizes (http_response_info.cc#L286-L414), end exactly at the end of the pickle is kept; when neither or both do, the newer layout is kept only if the older one cannot hold the address and port, and otherwise Remote IP and Remote Port are blank and the run log says so. No entry on the three images below reached that last case. An entry with signed certificate timestamps stored (bit 20), whose format is not read, keeps its flags, Original Response Time and certificate columns but has Remote IP and Remote Port blank, counted in the run log; the same holds for any field that cannot be read after a fully read leaf certificate; Chrome 65 stored them (https://github.com/chromium/chromium/blob/65.0.3325.181/net/http/http_response_info.cc#L308-L309), and no entry of the three images below had that bit. Certificate Subject, Certificate Issuer, Certificate Valid From and Certificate Valid To come from the first certificate of the stored chain, the one X509Certificate stores first (https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/cert/x509_certificate.cc#L235-L251 and #L345-L354), decoded with the X.509 reader of the cryptography package, which DLEAPP installs as a requirement of pdfminer.six; subject and issuer are in RFC 4514 form. A certificate that does not decode leaves those four columns blank and keeps the address; without the cryptography package they are blank and the run log says so. These columns were run on three images. Proxy Chain held Direct on 14 of 14 rows of windows11_arm_chromium_cache_known_20261103 and 259 of 261 of windows11_arm_opera_360_cache_known_20261120 (the other 2 hold no response info), and was blank on every row of pc_mus_001_win11. Chromium 108.0.5359.125 writes no extra flags word (https://github.com/chromium/chromium/blob/108.0.5359.125/net/http/http_response_info.cc#L453), so an entry written by that build holds no proxy chain. On windows11_arm_chromium_cache_known_20261103, Remote IP was set on 14 of 14 rows, Remote Port held 443 on all 14 rows, and a certificate was read on 14; samples.json names no server for that image, which loaded public URLs, so the address was not compared with known data. On that image HTTP Status held 200 and Key Prefix held 1/0/ on all 14 rows. On windows11_arm_opera_360_cache_known_20261120, Remote IP was set on 259 of 261 rows (the other 2 hold no response info) and a certificate on 245 (none on the 16 http rows, 14 of which hold a response info); the 14 local test page rows that hold a response info, of 16, hold the address and port the image's README gives for its test server, and the other 2 are Range_ child rows. On pc_mus_001_win11, Remote IP was set on 18,645 of the 18,673 rows in the normal state (the other 28 hold no response info, and the 1,747 evicted rows hold none either), 18,643 with port 443 and 2 with port 80, and a certificate on 18,643 (none on the 2 http rows). On all three every stored host was an IP address. Truncated was Yes on 0, 0 and 3 rows, Unused Since Prefetch Yes on 0, 0 and 181, and Proxy Flag held No on every row with a response info on all three. On windows11_arm_opera_360_cache_known_20261120 Truncated, Unused Since Prefetch and Proxy Flag are identical on all 261 rows: No on 259 and blank on the 2 without a response info. The 3 truncated entries on pc_mus_001_win11 are 2 images, both shown in Cached Media, and 1 application entry, and each stored a body shorter than its Content-Length header. Original Response Time was set on all 14 rows of windows11_arm_chromium_cache_known_20261103 and 259 of windows11_arm_opera_360_cache_known_20261120, equal to Response Time on all but 1, and on no row of pc_mus_001_win11. Chromium 108.0.5359.125 writes no extra flags, and no Chrome 108 or Edge 108 entry there had the column set. The SHA-256 vary layout was read on 2 and 49 entries of the two known data images and the 16-byte layout on 11,274 entries of pc_mus_001_win11. Checked with separate scripts, not by the artifact, on every entry with a response info on the three images (14, 259 and 18,645): reading the fields after the port ended exactly at the end of the pickle; ccl_chromium_reader 0.4.0 returned the same leaf certificate bytes for every one, and the same host and port for all but the 51 entries with the SHA-256 vary layout, which it reads as a 16-byte digest; and on every row with a certificate the leaf certificate named the URL's host and its validity covered Response Time. The new columns were not run on the other images in the sample data. "
                 "Not read: the signed "
                 "certificate timestamps and the fields stored after the remote port in the response "
                 "info other than the proxy chain; the Media Cache and Application Cache folders of the older tested builds, which "
                 "Chromium Media Cache Records and Chromium Application Cache read; GPUCache and Code Cache; "
                 "No_Vary_Search; the simple cache format (one file per "
                 "entry); Opera's System Cache folder, which on windows11_arm_opera_360_cache_known_20261120 held 5 "
                 "entries for Opera and 7 for Opera GX, every one with a URL on a host under opera.com, operacdn.com "
                 "or opera-api.com (what Opera uses that folder for is not sourced here); a cache directly "
                 "in an Opera user data folder with no profile folder; and WebView2 or Electron app caches.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Cache/*',
            '*/AppData/Local/Chromium/User Data/*/Cache/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Cache/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Cache/*',
            '*/AppData/Local/Vivaldi/User Data/*/Cache/*',
            '*/AppData/Local/Opera Software/Opera Stable/*/Cache/*',
            '*/AppData/Local/Opera Software/Opera GX Stable/*/Cache/*',
            '*/AppData/Roaming/360se6/User Data/*/Cache/*',
        ),
        "output_types": "standard",
        "artifact_icon": "database",
        "sample_data": {
            "windows11_arm_chromium_cache_known_20261103": "Windows 11 build 26200 (ARM64), Chrome 157.0.8103.39 and Edge 156.0.4314.58 | 14 rows (Remote IP 14, certificate 14, Truncated Yes 0, Unused Since Prefetch Yes 0, Proxy Flag Yes 0, Proxy Chain Direct 14)",
            "windows11_arm_operagx_360se_known_20261107": "Windows 11 build 26200 (ARM64), Opera GX 139.0.6053.42 and 360 Safe Browser 16.1.2000.64 | 0 rows (the zip holds no Cache folder)",
            "windows11_arm_opera_360_cache_known_20261120": "Windows 11 build 26200 (ARM64), Opera 140.0.6074.36, Opera GX 139.0.6053.63 and 360 Safe Browser 16.1.2000.64 | 261 rows (Remote IP 259, certificate 245, Truncated Yes 0, Unused Since Prefetch Yes 0, Proxy Flag Yes 0, Proxy Chain Direct 259)",
            "windows11_arm_chrome_media_k8_known_20261206": "Windows 11 build 26200 (ARM64), Google Chrome 157.0.8103.51, headless run that requested and cached one audio file | 4 rows",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601 | 2345 rows",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100 | 5273 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 20040 rows (Entry State Evicted 7078)",
            "ou_ransomware_server2022": "Windows Server 2022 build 20348 | 2893 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 20420 rows (Entry State Evicted 1747, Remote IP 18645, certificate 18643, Truncated Yes 3, Unused Since Prefetch Yes 181, Proxy Flag Yes 0, Proxy Chain blank on all)",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (no member matches the declared paths)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (no member matches the declared paths)",
        },
    },
    "chromiumMediaCacheRecords": {
        "name": "Chromium Media Cache Records",
        "description": "Entries of the separate HTTP disk cache older Google Chrome and Chromium builds kept "
                       "for media requests, in a profile's Media Cache folder on Windows: cached URL, HTTP "
                       "status, content type, body size, the entry's created and last used times, the "
                       "request and response times, and the cached picture, video or audio, put back together "
                       "from the pieces the cache stores it in when no piece is missing.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-11-08",
        "last_update_date": "2026-12-09",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("Windows",),
        "notes": "Reads the Media Cache folder of a Chromium-based browser profile on Windows with the same reader, and gives the same columns read the same way, as Chromium Cache Records, whose notes give the sources for each column. Chrome 65 keeps this folder as a separate HTTP disk cache for the profile's media requests (https://github.com/chromium/chromium/blob/65.0.3325.181/chrome/browser/profiles/profile_impl_io_data.cc#L494-L497 and #L637-L656, https://github.com/chromium/chromium/blob/65.0.3325.181/chrome/common/chrome_constants.cc#L155); Chromium's chrome_constants.cc at d5e871096c2c285b2f93f7922b69c2edce5b1de1 names no Media Cache folder. Most entries are the child entries Chromium writes for a sparse entry, whose key is Range_<parent key>:<signature>:<child number>, both numbers in hexadecimal, and each of which holds up to one MiB of the parent's data from offset child number times one MiB (https://github.com/chromium/chromium/blob/65.0.3325.181/net/disk_cache/blockfile/sparse_control.cc#L49-L59 and #L518-L521): 222 of 323 rows on lonewolf_win10 (children of 86 parent entries) and 6 of 8 on cfreds_leakage_win7 (children of 2), and on both every child's parent key is an entry of the same cache. A child row holds no response info, so its Response Time, Request Time, HTTP Status and Content Type are blank, Key Prefix holds Range_, URL holds the rest of the child key (the parent key, then its signature and child number) and Host the host of the parent's URL; its Body Size (bytes) is the size of its own data. The parent row carries the response info and a Body Size (bytes) of 0, since its data is in its children. For a picture, video or audio parent, Cached Media is its data put back together from its children as SparseControl reads them: only children whose own header carries the parent's signature and kIndexMagic, and in each only the 1 KiB blocks its bitmap marks and the part-filled block its header records (https://github.com/chromium/chromium/blob/65.0.3325.181/net/disk_cache/blockfile/sparse_control.cc#L476-L501, #L586-L619 and #L659-L665, https://github.com/chromium/chromium/blob/65.0.3325.181/net/disk_cache/blockfile/disk_format_base.h#L99-L126). It is shown only when those blocks hold every byte from 0 to the parent's stored Content-Length, which Chromium sets to the size of the whole resource when it stores the response and reads back as that size (https://github.com/chromium/chromium/blob/65.0.3325.181/net/http/http_cache_transaction.cc#L1871-L1873, https://github.com/chromium/chromium/blob/65.0.3325.181/net/http/partial_data.cc#L225-L229 and #L360-L363); Body Size (bytes) stays 0 as stored. 85 of the 87 picture, video or audio entries on lonewolf_win10 and both on cfreds_leakage_win7 are sparse parents, and the other two are redirects with no body. 63 of the 85 and both of the 2 were put back together; the children of the other 22 leave a gap (on two, the last child holds 91 and 781 bytes past the blocks its bitmap marks, which are not read; the other 20 are missing whole children). Each of the 65 decodes in ffmpeg with no error, and each of the 61 MP4 and WebM files among them ends exactly where its top-level boxes or its EBML Segment say it does. Reuse Count held 0 and Isolation Key no value on every row of both images, whose keys are not split by site; Host held one value on all 8 rows of cfreds_leakage_win7, and Browser, Profile and User one value on every row of both, which each hold one profile with a Media Cache. Tested: lonewolf_win10 (Chrome 65.0.3325.181, 323 rows) and cfreds_leakage_win7 (8 rows); no other Windows image in the corpus listings holds a Media Cache folder. Not read: the GPUCache folder, Chromium's shader cache (https://github.com/chromium/chromium/blob/65.0.3325.181/gpu/ipc/host/shader_disk_cache.cc#L562), whose entries are not keyed by URL, and the Application Cache, read by Chromium Application Cache. The Body File column was not run on a Media Cache folder, and neither were Original Response Time, Remote IP, Remote Port, Truncated, the four certificate columns, Unused Since Prefetch, Proxy Flag and Proxy Chain; on Chrome 65, which stored signed certificate timestamps, Remote IP and Remote Port are blank on every entry that has them.",
        "paths": (
            '*/AppData/Local/Google/Chrome/User Data/*/Media Cache/*',
            '*/AppData/Local/Chromium/User Data/*/Media Cache/*',
            '*/AppData/Local/Microsoft/Edge/User Data/*/Media Cache/*',
            '*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Media Cache/*',
            '*/AppData/Local/Vivaldi/User Data/*/Media Cache/*',
        ),
        "output_types": "standard",
        "artifact_icon": "film",
        "sample_data": {
            "lonewolf_win10": "Windows 10 Education build 16299, Google Chrome 65.0.3325.181 | 323 rows",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601, Google Chrome | 8 rows",
        },
    },
    "chromiumSimpleCacheRecords": {
        "name": "Chromium Simple Cache Records",
        "description": "Entries of the HTTP cache Google Chrome, Chromium, Microsoft Edge and Opera keep on macOS, one file per "
                       "entry: the URL, the request, response and original response times, the remote socket address "
                       "and port stored for the response, the HTTP status, the content type, the stored body's size, "
                       "the subject, issuer and validity of the stored server certificate, the stored truncated, "
                       "prefetch and proxy flags and the stored proxy chain. A picture, video or audio body stored in the entry file "
                       "is shown.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-11-11",
        "last_update_date": "2026-12-09",
        "requirements": "none",
        "category": "Browsers",
        "platforms": ("macOS",),
        "notes": ("Reads the Cache/Cache_Data folder of each Google Chrome, Chromium, Microsoft Edge and Opera profile's cache folder on "
                  'macOS. Chromium keeps that folder outside the user data folder there: Library/Caches plus the '
                  "profile's path below Application Support, Library/Caches/Google/Chrome/Default for Chrome's default "
                  'profile '
                  '(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/docs/user_data_dir.md#L188-L205). '
                  "On the private system described below, with Opera 137 installed, the default profile's cache was at "
                  'Library/Caches/com.operasoftware.Opera/Default. On edge_macos_cache_known_20261122, Microsoft Edge '
                  "158 kept its default profile's cache at Library/Caches/Microsoft Edge/Default. "
                  'Chromium uses its Simple Cache backend by default on macOS '
                  '(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/disk_cache/backend_experiment.h#L14-L19), '
                  'one file per entry; Chromium Cache Records reads the blockfile format. One row per file named '
                  '<hash>_0 that reads as an entry with scripts/chromium/simple_cache.py, which gives the layout it '
                  'reads; a file of that name that does not read as an entry is counted in the run log. URL, Isolation '
                  "Key and Key Prefix are the parts of the entry's key, split as Chromium Cache Records splits a key. "
                  "Response Time and Request Time are the response_time and request_time of the entry's stored response "
                  'information, microseconds since 1601-01-01 UTC; Original Response Time is stored the same way. '
                  "Host is the URL's host. HTTP Status is the status code of the stored status line, Content "
                  'Type the stored Content-Type header without its parameters, in lower case, and Body Size (bytes) the '
                  'size of the body as stored, before any Content-Encoding is undone. Cached Media shows the body of an '
                  'entry whose Content Type starts with image/, video/ or audio/ and that has a stored body, with its '
                  'Content-Encoding (gzip, deflate, br, and zstd where the Python in use can decode it) undone; a body '
                  "that does not decode is shown as stored. Chromium's own zstd storage of a body is not undone, and no "
                  "entry of mvs2026_macbookpro_macos15 had it. "
                  "Original Response Time, Remote IP, Remote Port, Truncated, Certificate Subject, Certificate "
                  "Issuer, Certificate Valid From, Certificate Valid To, Unused Since Prefetch, Proxy Flag and Proxy "
                  "Chain are read from the stored response information with the code Chromium Cache Records uses, "
                  "since the HTTP cache writes the same pickled HttpResponseInfo to stream 0 whatever the backend "
                  "(https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_cache_transaction.cc#L3815-L3835 "
                  "and https://github.com/chromium/chromium/blob/b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b/net/http/http_cache.h#L460-L462), and mean what "
                  "Chromium Cache Records' notes say they mean. On mvs2026_macbookpro_macos15, Remote IP and Remote "
                  "Port were set on all 6,183 rows and equalled, on every row, the address and port that the reader of ALEAPP's "
                  "Chromium Browsers - HTTP Cache Entries returns for the same files (separate code by the same "
                  "authors); the SHA-256 vary layout was read on 4,220 entries; the "
                  "certificate columns were set on 6,181, Original Response Time differed from Response Time on 310, "
                  "Unused Since Prefetch was Yes on 18, Truncated and Proxy Flag were Yes on none, and Proxy Chain "
                  "was Direct on all 6,183. On edge_macos_cache_known_20261122, whose pages came from a server on "
                  "127.0.0.1 over plain HTTP, Remote IP was 127.0.0.1 and Remote Port the port in the URL on all 7 "
                  "rows (the known data does not record the server's port), the certificate columns were blank on all 7, "
                  "and Proxy Chain was Direct on all 7. Certificate Valid From and Certificate Valid To are the "
                  "certificate's notBefore and notAfter, in UTC. "
                  "Entry File is the entry's file name, and Browser, Profile and User come from "
                  "its path. The report's source path names the folder's index file, or its first <hash>_0 file when "
                  'there is none, to identify the folder. Not read: the <hash>_1 file (stream 2, '
                  'https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/disk_cache/simple/simple_entry_format.h#L20-L40) '
                  'and the <hash>_s file (sparse data, which on mvs2026_macbookpro_macos15 sat beside every status 206 entry), '
                  "the index files, which hold each entry's last-used time "
                  '(https://github.com/chromium/chromium/blob/33f34ef179f55596f6c2fc8a55878b7ccf6276e4/net/disk_cache/simple/simple_index.h#L100-L113), '
                  'so no last-used time is reported, the Code Cache and No_Vary_Search folders, a cache kept directly '
                  "in Cache without Cache_Data, the caches under a profile's Storage folder, Opera's System Cache folder, "
                  'whose role is not sourced here, a Cache folder directly in com.operasoftware.Opera with no profile '
                  'folder between them, an Opera cache folder under any name other than com.operasoftware.Opera (where '
                  'other Opera channels keep their cache on macOS is not sourced here), an Edge cache folder under any name other than Microsoft Edge (where other Edge '
                  'channels keep their cache on macOS is not sourced here), and the cache folders of other '
                  'Chromium-based browsers on macOS, '
                  'whose location is not sourced here. No tested extraction holds a Cache/Cache_Data folder under '
                  'Library/Caches for another browser. A cache folder that is '
                  'also present under System/Volumes/Data with the same bytes is read once. Measured on '
                  'mvs2026_macbookpro_macos15 (macOS 15.4): 6,183 rows from one Chrome profile, every one of its 6,183 '
                  '<hash>_0 files. For those entries ccl_chromium_reader 0.3.18 returned the same set of keys and, for '
                  'each, the same request time, response time, status line, content type and stored body bytes. '
                  'Response Time ran from 2025-12-01 to 2025-12-10. HTTP Status was 200 on 5,938 rows, 204 on 141, 302 '
                  'on 69, 206 on 15, 404 on 13, 303 on 5 and 301 and 400 on 1 each; Content Type was blank on 114. Of '
                  'the 2,582 rows with a picture, video or audio type, 2,559 show the media and 23 had no stored body, '
                  '15 of them the status 206 rows, each of which has a <hash>_s file beside it. Every shown item was a '
                  'picture: the 13 video and 2 audio rows were the 15 status 206 rows, so no video or audio was shown '
                  'on that input, on the Edge known data or in the tests. Of the 2,559 shown bodies 110 were stored with br and 60 with gzip. '
                  'Key Prefix (1/0/), Browser, Profile and User each held one value on all 6,183 rows, and no Isolation '
                  'Key was blank. The Chromium folder and a second profile are exercised by the tests only, and a '
                  'second user is not exercised. The four inputs below with 0 rows matched no file. The Opera folder was '
                  'run on a copy of the cache folder from a private macOS 27.2.1 system with Opera 137 installed; counts and values are not '
                  'published. There, every <hash>_0 file gave a row, and for every entry ccl_chromium_reader 0.3.18 '
                  'returned the same key, request time, response time, status code, content type and stored body '
                  'bytes. No log of the browsing was available, so this shows that two readers agree on what the '
                  'entry files hold. It does not show when each page was visited. On '
                  'edge_macos_cache_known_20261122, Microsoft Edge 158.0.4370.33 ran once, headless, as x86_64 '
                  'under Rosetta on macOS 27.2.1, with a throwaway home folder and its user data folder set to '
                  'Library/Application Support/Microsoft Edge inside it, and loaded generated pages from a local server that logged each '
                  'request: 7 rows, one for each of the 7 logged requests, including a status 404 favicon request. '
                  'URL path, HTTP Status, Content Type and Body Size (bytes) equalled the log on all 7, Request Time '
                  "fell 0.0002 to 0.003 seconds before the server's logged time and Response Time less than 0.0001 to 0.012 "
                  'seconds after it, and ccl_chromium_reader 0.3.18 returned the '
                  'same keys, times and stored body bytes. Both PNG responses show as Cached Media.'),
        "paths": (
            '*/Library/Caches/Google/Chrome/*/Cache/Cache_Data/*',
            '*/Library/Caches/Chromium/*/Cache/Cache_Data/*',
            '*/Library/Caches/Microsoft Edge/*/Cache/Cache_Data/*',
            '*/Library/Caches/com.operasoftware.Opera/*/Cache/Cache_Data/*',
        ),
        "output_types": "standard",
        "artifact_icon": "database",
        "sample_data": {
            "mvs2026_macbookpro_macos15": "macOS 15.4, Google Chrome | 6183 rows (Remote IP 6183, certificate 6181, Truncated Yes 0, Unused Since Prefetch Yes 18, Proxy Flag Yes 0, Proxy Chain Direct 6183)",
            "edge_macos_cache_known_20261122": "macOS 27.2.1 build 26B131, Microsoft Edge 158.0.4370.33 | 7 rows (Remote IP 7, certificate 0, Truncated Yes 0, Unused Since Prefetch Yes 0, Proxy Flag Yes 0, Proxy Chain Direct 7)",
            "adams_macbookpro_macos26": "macOS 26.2 build 25C56 | 0 rows (no member matches the declared paths)",
            "dleapp_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "magnet2021_macos_bigsur": "macOS 11.2.1 build 20D74 | 0 rows (no member matches the declared paths)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100 | 0 rows (no member matches the declared paths)",
        },
    },
}

import os
import struct
from collections import Counter
from datetime import timezone
from urllib.parse import urlsplit

from scripts.chromium import blockfile_cache
from scripts.chromium.http_cache import parse_response_info, split_key, stored_body
from scripts.chromium import simple_cache
from scripts.chromium.simple_cache import base_time_to_datetime
from scripts.chromium.web_storage import profile_folders
from scripts.ilapfuncs import artifact_processor, check_in_embedded_media, logfunc

try:
    # Installed with pdfminer.six, which requires it; the certificate columns stay
    # blank without it.
    from cryptography import x509
except ImportError:  # pragma: no cover
    x509 = None

# The cache folder inside a profile: Cache_Data inside Cache on the newer tested
# builds, Cache itself on the older ones.
_CACHE_FOLDERS = ('Cache/Cache_Data', 'Cache')
_MEDIA_TYPES = ('image/', 'video/', 'audio/')

# Flags of a pickled HttpResponseInfo, net/http/http_response_info.cc lines 47-161
# at chromium b58e1c55fc891d91f5ea7566a26c6cb4064a2e1b.
_HAS_CERT = 1 << 8
_HAS_SECURITY_BITS = 1 << 9
_HAS_CERT_STATUS = 1 << 10
_HAS_VARY_DATA = 1 << 11
_TRUNCATED = 1 << 12
_WAS_PROXY = 1 << 15
_HAS_SSL_CONNECTION_STATUS = 1 << 16
_HAS_SIGNED_CERTIFICATE_TIMESTAMPS = 1 << 20
_UNUSED_SINCE_PREFETCH = 1 << 21
_HAS_EXTRA_FLAGS = 1 << 31
_EXTRA_HAS_ORIGINAL_RESPONSE_TIME = 1 << 2
# Fields InitFromPickle reads after the port, http_response_info.cc lines 286-414.
_HAS_ALPN_NEGOTIATED_PROTOCOL = 1 << 17
_HAS_CONNECTION_INFO = 1 << 18
_HAS_KEY_EXCHANGE_GROUP = 1 << 22
_HAS_STALENESS = 1 << 24
_HAS_PEER_SIGNATURE_ALGORITHM = 1 << 25
_HAS_DNS_ALIASES = 1 << 27
_BROWSER_RUN_ID = 1 << 30
_EXTRA_HAS_PROXY_CHAIN = 1 << 1
_EXTRA_HAS_ENCODED_BODY_SIZE = 1 << 3
# ProxyServer::Scheme, net/base/proxy_server.h lines 32-41 at the commit above
_PROXY_SCHEMES = {1 << 2: 'HTTP', 1 << 3: 'SOCKS4', 1 << 4: 'SOCKS5', 1 << 5: 'HTTPS', 1 << 6: 'QUIC'}
_EXTRA_HAS_ZSTD_UNCOMPRESSED_BODY_SIZE = 1 << 4
# HttpVaryData::HashType, net/http/http_vary_data.h at the same commit.
_VARY_MD5, _VARY_SHA256 = 0, 1


class _Skip(Exception):
    """The fields after the headers cannot be read; the argument names why."""


class _Pickle:
    """Reads a base::Pickle as PickleIterator does: every read is padded to four bytes
    and none may pass the end of the payload (base/pickle.cc lines 71-146 at the commit above)."""

    def __init__(self, data):
        if len(data) < 4:
            raise _Skip('response info shorter than its pickle header')
        payload_size, = struct.unpack_from('<I', data, 0)
        self.data = data
        self.offset = 4
        self.end = 4 + payload_size
        self.extra_flags = 0
        self.leaf = None
        self.proxy_chain = []
        self.proxy_chain_read = False
        if self.end > len(data):
            raise _Skip('response info shorter than its pickle header states')

    def bytes(self, count, reason):
        if count < 0 or self.offset + count > self.end:
            raise _Skip(reason)
        value = self.data[self.offset:self.offset + count]
        self.offset = min(self.offset + ((count + 3) & ~3), self.end)
        return value

    def int32(self, reason):
        return struct.unpack('<i', self.bytes(4, reason))[0]

    def uint32(self, reason):
        return struct.unpack('<I', self.bytes(4, reason))[0]

    def int64(self, reason):
        return struct.unpack('<q', self.bytes(8, reason))[0]

    def uint16(self, reason):
        return struct.unpack('<H', self.bytes(2, reason))[0]

    def string(self, reason):
        length = self.int32(reason)
        if length < 0:
            raise _Skip(reason)
        return self.bytes(length, reason)


def _response_head(stream0):
    """(flags, request time, response time, original response time, reader at the end of the
    headers) of a response info.

    Walks HttpResponseInfo::InitFromPickle (http_response_info.cc lines 172-214 at the
    commit above) up to the end of the raw headers. Raises _Skip when the pickle does not
    hold those fields.
    """
    reader = _Pickle(stream0)
    flags = reader.uint32('no flags')
    extra_flags = reader.uint32('no extra flags') if flags & _HAS_EXTRA_FLAGS else 0
    if flags & 0xFF != 3:
        raise _Skip('response info version is not 3')
    request_time = reader.int64('no request time')
    response_time = reader.int64('no response time')
    original = None
    if extra_flags & _EXTRA_HAS_ORIGINAL_RESPONSE_TIME:
        original = reader.int64('no original response time')
    reader.string('headers run past the payload')
    reader.extra_flags = extra_flags
    return flags, request_time, response_time, original, reader


def _ends_at_payload_end(reader, flags, extra_flags):
    """Whether the fields InitFromPickle reads after the port end exactly at the payload end.

    http_response_info.cc lines 286-414 at the commit above; the proxy chain is read as
    ProxyChain::InitFromPickle and ProxyServer::CreateFromPickle read it
    (net/base/proxy_chain.cc and net/base/proxy_server.cc at the same commit).
    """
    try:
        if flags & _HAS_ALPN_NEGOTIATED_PROTOCOL:
            reader.string('')
        for bit in (_HAS_CONNECTION_INFO, _HAS_KEY_EXCHANGE_GROUP):
            if flags & bit:
                reader.int32('')
        if flags & _HAS_STALENESS:
            reader.int64('')
        if flags & _HAS_PEER_SIGNATURE_ALGORITHM:
            reader.int32('')
        if flags & _HAS_DNS_ALIASES:
            for _ in range(max(reader.int32(''), 0)):
                reader.string('')
        if flags & _BROWSER_RUN_ID:
            reader.int64('')
        if extra_flags & _EXTRA_HAS_PROXY_CHAIN:
            reader.int32('')
            servers = []
            count = reader.int32('')
            if count < 0:  # ReadLength refuses a negative length (proxy_chain.cc line 68)
                raise _Skip('')
            for _ in range(count):
                scheme = reader.int32('')
                servers.append((scheme, reader.string('').decode('latin-1')))
            reader.proxy_chain = servers
            reader.proxy_chain_read = True
        for bit in (_EXTRA_HAS_ENCODED_BODY_SIZE, _EXTRA_HAS_ZSTD_UNCOMPRESSED_BODY_SIZE):
            if extra_flags & bit:
                reader.int64('')
    except _Skip:
        return False
    return reader.offset == reader.end


def _endpoint_after_vary(reader, flags, layouts):
    """Step over the vary data and read the host and port after it.

    Since chromium d6771aa2ab7ec664799434a8b84015039272d0bb the writer stores an int
    HashType, 0 before a 16-byte MD5 and 1 before a 32-byte SHA-256 digest
    (http_vary_data.cc lines 148-188 at the commit above). Before it the writer stored the
    16-byte digest alone (http_vary_data.cc lines 56-69 at 108.0.5359.125), whose first four
    bytes can also read as 0 or 1. So when the first int is 0 or 1 both layouts are tried, and
    the one whose remaining fields end exactly at the payload end is kept; when neither or
    both do, the newer layout is kept only if the older one cannot even hold the host and
    port. Any other first int is read as the older layout.
    """
    start = reader.offset
    hash_type = reader.int32('vary data runs past the payload')
    layouts_to_try = []
    if hash_type in (_VARY_MD5, _VARY_SHA256):
        layouts_to_try.append(('MD5 with hash type' if hash_type == _VARY_MD5 else 'SHA-256 with hash type',
                               4 + (16 if hash_type == _VARY_MD5 else 32)))
    layouts_to_try.append(('16-byte digest without hash type', 16))
    readable = []
    for name, size in layouts_to_try:
        trial = _Pickle(reader.data)
        trial.offset = start
        try:
            trial.bytes(size, '')
            host = trial.string('').decode('latin-1')
            port = trial.uint16('')
        except _Skip:
            continue
        if not host and port:
            # MakePickle writes an empty host only with port 0, for an unset endpoint
            # (http_response_info.cc lines 540-541), so this layout is not the stored one.
            continue
        after = trial.offset
        readable.append((name, host, port, after, _ends_at_payload_end(trial, flags, reader.extra_flags)))
    exact = [item for item in readable if item[4]]
    if len(exact) == 1:
        chosen = exact[0]
    elif len(readable) == 1:
        chosen = readable[0]
    elif not readable:
        raise _Skip('remote address runs past the payload')
    else:
        raise _Skip('vary data layout could not be decided')
    name, host, port, after, _exact = chosen
    reader.offset = after
    layouts[name] += 1
    return host, port


def _leaf_certificate(der):
    """(subject, issuer, valid from, valid to) of a DER certificate, or None if it does not decode."""
    if x509 is None:
        return None
    try:
        cert = x509.load_der_x509_certificate(der)
        subject = cert.subject.rfc4514_string()
        issuer = cert.issuer.rfc4514_string()
        if hasattr(cert, 'not_valid_before_utc'):
            valid_from, valid_to = cert.not_valid_before_utc, cert.not_valid_after_utc
        else:  # cryptography before 42 returns naive UTC datetimes
            valid_from = cert.not_valid_before.replace(tzinfo=timezone.utc)
            valid_to = cert.not_valid_after.replace(tzinfo=timezone.utc)
    except (ValueError, TypeError):
        return None
    return subject, issuer, valid_from, valid_to


def _response_tail(reader, flags, layouts):
    """The server address and leaf certificate stored after the headers.

    Follows HttpResponseInfo::InitFromPickle (http_response_info.cc lines 216-284 at the
    commit above) field by field: certificate chain, certificate status, security bits, SSL
    connection status, signed certificate timestamps, vary data, then the socket host string
    and its uint16 port. Raises _Skip on a field it does not read.
    """
    leaf = None
    if flags & _HAS_CERT:
        # X509Certificate::Persist writes a count, then each certificate of the chain,
        # leaf first, as a string (x509_certificate.cc lines 235-251 and 345-354).
        count = reader.int32('certificate chain count unreadable')
        if count < 0:
            raise _Skip('certificate chain count unreadable')
        for index in range(count):
            der = reader.string('certificate chain runs past the payload')
            if index == 0:
                leaf = der
                reader.leaf = der
    if flags & _HAS_CERT_STATUS:
        reader.uint32('certificate status runs past the payload')
    if flags & _HAS_SECURITY_BITS:
        reader.int32('security bits run past the payload')
    if flags & _HAS_SSL_CONNECTION_STATUS:
        reader.int32('SSL connection status runs past the payload')
    if flags & _HAS_SIGNED_CERTIFICATE_TIMESTAMPS:
        raise _Skip('signed certificate timestamps stored (not read)')
    if flags & _HAS_VARY_DATA:
        host, port = _endpoint_after_vary(reader, flags, layouts)
    else:
        host = reader.string('remote address runs past the payload').decode('latin-1')
        port = reader.uint16('remote port runs past the payload')
    return host, port, leaf


def _host(url):
    try:
        return urlsplit(url).hostname or ''
    except ValueError:
        return ''


def _sparse_media(entry, children, status, headers):
    """A sparse entry's data put back together from its children, or None.

    Chromium stores a 206 response as a sparse entry (net/http/partial_data.cc#L393-L395)
    and replaces its Content-Length with the size of the whole resource, which it reads
    back as that size
    (https://github.com/chromium/chromium/blob/65.0.3325.181/net/http/http_cache_transaction.cc#L1871-L1873,
    net/http/partial_data.cc#L225-L229 and #L360-L363, all at the same tag).
    """
    if status != '206' or entry.sparse_size <= 0:
        return None
    length = headers.get('content-length', '').strip()
    if not length.isdigit():
        return None
    return blockfile_cache.sparse_body(entry, children, int(length))


def _media(entry, folder, content_type, headers, extra_flags, status, children):
    """The checked-in body of a picture, video or audio entry, or ''."""
    if not content_type.startswith(_MEDIA_TYPES):
        return ''
    if entry.body_size > 0:
        raw = entry.read_body()
    else:
        raw = _sparse_media(entry, children, status, headers)
        if raw is None:
            return ''
    body = stored_body(raw, extra_flags,
                       headers.get('content-encoding', '').strip().lower())
    if not body:
        return ''
    extension = content_type.split('/', 1)[1].split('+')[0] or None
    return check_in_embedded_media(entry.body_source or folder, body,
                                   force_type=content_type, force_extension=extension) or ''


def _yes_no(flags, bit):
    return 'Yes' if flags & bit else 'No'


def _proxy_chain(reader, flags):
    """The stored proxy chain as text: Direct for an empty chain, blank when none is stored.

    Read from the position after the port with the same walk that checks the fields end
    exactly at the payload end; a walk that does not end there leaves it blank.
    """
    if not reader.extra_flags & _EXTRA_HAS_PROXY_CHAIN:
        return ''
    trial = _Pickle(reader.data)
    trial.offset = reader.offset
    if not _ends_at_payload_end(trial, flags, reader.extra_flags) or not trial.proxy_chain_read:
        return ''
    if not trial.proxy_chain:
        return 'Direct'
    return '; '.join(f"{_PROXY_SCHEMES.get(scheme, f'scheme {scheme}')} {host_port}"
                     for scheme, host_port in trial.proxy_chain)


def _response_columns(parsed, stream0, skips, layouts, cert_failures):
    """Original Response Time, the three flags, and the server and certificate columns.

    All blank when the response info does not parse. The flags and the original response
    time come before the headers, so they are kept when the fields after the headers are
    skipped; only the server and certificate columns are blanked then.
    """
    blank = ('',) * 11
    if parsed is None:
        return blank
    try:
        flags, request_time, response_time, original, reader = _response_head(stream0)
    except _Skip as reason:
        skips[f'response info walk failed: {reason}'] += 1
        return blank
    if (request_time or None, response_time or None) != (parsed[0], parsed[1]):
        skips['response info walk disagrees with the response info reader'] += 1
        return blank
    head = (base_time_to_datetime(original) if original is not None else '',
            _yes_no(flags, _TRUNCATED), _yes_no(flags, _UNUSED_SINCE_PREFETCH), _yes_no(flags, _WAS_PROXY))
    chain = ''
    try:
        host, port, leaf = _response_tail(reader, flags, layouts)
        chain = _proxy_chain(reader, flags)
    except _Skip as reason:
        # The certificate chain is framed by its own count and lengths, so a leaf read
        # before the failing field is kept.
        skips[str(reason)] += 1
        host, port, leaf = '', 0, reader.leaf
    cert = ('',) * 4
    if leaf is not None:
        decoded = _leaf_certificate(leaf)
        if decoded is None:
            cert_failures['no X.509 reader' if x509 is None else 'leaf certificate did not decode'] += 1
        else:
            cert = decoded
    # An empty host with port 0 is what MakePickle writes for an unset remote endpoint
    # (http_response_info.cc lines 540-541).
    address = (host, port) if host or port else ('', '')
    return head + address + cert + (chain,)


def _cache_records(context, folder_names, label, include_evicted=False):
    data_list = []
    sources = []
    skips = Counter()
    layouts = Counter()
    cert_failures = Counter()
    for folder_name in folder_names:
        for store in profile_folders(context, folder_name, label):
            index = os.path.join(store.path, 'index')
            if not os.path.isfile(index):
                continue
            files = [os.path.join(store.path, name) for name in sorted(os.listdir(store.path))]
            rows = 0
            entries = list(blockfile_cache.iter_entries(files, folder_names=(os.path.basename(store.path),),
                                                        include_evicted=include_evicted))
            # an evicted child holds no data, so only entries in the normal state rebuild a body
            children = blockfile_cache.sparse_children(
                [e for e in entries if e.state == blockfile_cache.ENTRY_NORMAL])
            for entry in entries:
                prefix, isolation, url = split_key(entry.key)
                parsed = parse_response_info(entry.response_info)
                if parsed is None:
                    request_time = response_time = None
                    status_line, headers, extra_flags = '', {}, 0
                else:
                    request_time, response_time, status_line, headers, extra_flags = parsed
                content_type = headers.get('content-type', '').split(';')[0].strip().lower()
                pieces = status_line.split()
                status = pieces[1] if len(pieces) > 1 and pieces[0].startswith('HTTP/') else ''
                (original, truncated, prefetch, proxy, server_ip, server_port,
                 subject, issuer, valid_from, valid_to, proxy_chain) = _response_columns(
                     parsed, entry.response_info, skips, layouts, cert_failures)
                data_list.append((entry.last_used, entry.created, base_time_to_datetime(response_time),
                                  base_time_to_datetime(request_time), original, url, _host(url),
                                  'Evicted' if entry.state == blockfile_cache.ENTRY_EVICTED else 'Normal',
                                  server_ip, server_port, status,
                                  content_type, entry.body_size, os.path.basename(entry.body_source or '') if entry.body_size > 0 else '',
                                  _media(entry, store.path, content_type, headers, extra_flags, status, children),
                                  truncated, entry.reuse_count, subject, issuer, valid_from, valid_to,
                                  prefetch, proxy, proxy_chain, isolation, prefix, store.browser, store.profile, store.user))
                rows += 1
            if rows:
                sources.append(index)
            else:
                logfunc(f'{label}: {store.relative} has no blockfile index with entries')
    for reason, count in sorted(skips.items()):
        logfunc(f'{label}: address columns left blank on {count} entries: {reason}')
    for reason, count in sorted(cert_failures.items()):
        logfunc(f'{label}: certificate columns left blank on {count} entries: {reason}'
                + (' (install the cryptography package)' if reason == 'no X.509 reader' else ''))
    if layouts:
        logfunc(f'{label}: vary data read as ' + ', '.join(
            f'{layout} on {count} entries' for layout, count in sorted(layouts.items())))
    if not include_evicted:
        # every row is in the normal state, so the column would say nothing
        column = _HEADERS.index('Entry State')
        return (_HEADERS[:column] + _HEADERS[column + 1:],
                [row[:column] + row[column + 1:] for row in data_list], '\n'.join(sources))
    return _HEADERS, data_list, '\n'.join(sources)


_HEADERS = (('Last Used', 'datetime'), ('Created', 'datetime'), ('Response Time', 'datetime'),
            ('Request Time', 'datetime'), ('Original Response Time', 'datetime'), 'URL', 'Host',
            'Entry State', 'Remote IP', ('Remote Port', 'number'), 'HTTP Status', 'Content Type',
            'Body Size (bytes)', 'Body File', ('Cached Media', 'media'), 'Truncated', 'Reuse Count',
            'Certificate Subject', 'Certificate Issuer', ('Certificate Valid From', 'datetime'),
            ('Certificate Valid To', 'datetime'), 'Unused Since Prefetch', 'Proxy Flag', 'Proxy Chain',
            'Isolation Key', 'Key Prefix', 'Browser', 'Profile', 'User')


@artifact_processor
def chromiumCacheRecords(context):
    return _cache_records(context, _CACHE_FOLDERS, 'Chromium Cache Records', include_evicted=True)


@artifact_processor
def chromiumMediaCacheRecords(context):
    return _cache_records(context, ('Media Cache',), 'Chromium Media Cache Records')


_SIMPLE_HEADERS = (('Response Time', 'datetime'), ('Request Time', 'datetime'), ('Original Response Time', 'datetime'),
                   'URL', 'Host', 'Remote IP', ('Remote Port', 'number'), 'HTTP Status', 'Content Type',
                   'Body Size (bytes)', ('Cached Media', 'media'), 'Truncated', 'Certificate Subject',
                   'Certificate Issuer', ('Certificate Valid From', 'datetime'),
                   ('Certificate Valid To', 'datetime'), 'Unused Since Prefetch', 'Proxy Flag', 'Proxy Chain',
                   'Isolation Key', 'Key Prefix', 'Entry File', 'Browser', 'Profile', 'User')


def _simple_media(entry, content_type):
    """The checked-in body of a picture, video or audio entry, or ''."""
    if not content_type.startswith(_MEDIA_TYPES) or not entry.body_size:
        return ''
    body = entry.decoded_body()
    if not body:
        return ''
    extension = content_type.split('/', 1)[1].split('+')[0] or None
    return check_in_embedded_media(entry.path, body, force_type=content_type, force_extension=extension) or ''


@artifact_processor
def chromiumSimpleCacheRecords(context):
    label = 'Chromium Simple Cache Records'
    data_list = []
    sources = []
    skips = Counter()
    layouts = Counter()
    cert_failures = Counter()
    for store in profile_folders(context, 'Cache/Cache_Data', label):
        files = [os.path.join(store.path, name) for name in sorted(os.listdir(store.path))]
        candidates = [path for path in files if path.endswith('_0')]
        rows = 0
        for entry in simple_cache.iter_entries(candidates):
            prefix, isolation, url = split_key(entry.key)
            content_type = entry.content_type.split(';')[0].strip().lower()
            # the same pickle walk as the blockfile records: stream 0 is the same HttpResponseInfo
            (original, truncated, prefetch, proxy, server_ip, server_port,
             subject, issuer, valid_from, valid_to, proxy_chain) = _response_columns(
                 parse_response_info(entry.response_info), entry.response_info, skips, layouts, cert_failures)
            data_list.append((base_time_to_datetime(entry.response_time), base_time_to_datetime(entry.request_time),
                              original, url, _host(url), server_ip, server_port,
                              '' if entry.status_code is None else str(entry.status_code),
                              content_type, entry.body_size, _simple_media(entry, content_type), truncated,
                              subject, issuer, valid_from, valid_to, prefetch, proxy, proxy_chain,
                              isolation, prefix, os.path.basename(entry.path), store.browser, store.profile,
                              store.user))
            rows += 1
        if rows:
            index = os.path.join(store.path, 'index')
            sources.append(index if os.path.isfile(index) else candidates[0])
        if len(candidates) != rows:
            logfunc(f'{label}: {len(candidates) - rows} of {len(candidates)} files named <hash>_0 in '
                    f'{store.relative} did not read as a cache entry')
    for reason, count in sorted(skips.items()):
        logfunc(f'{label}: address columns left blank on {count} entries: {reason}')
    for reason, count in sorted(cert_failures.items()):
        logfunc(f'{label}: certificate columns left blank on {count} entries: {reason}'
                + (' (install the cryptography package)' if reason == 'no X.509 reader' else ''))
    if layouts:
        logfunc(f'{label}: vary data read as ' + ', '.join(
            f'{layout} on {count} entries' for layout, count in sorted(layouts.items())))
    data_list.sort(key=lambda row: (row[0] is None or row[0] == '', str(row[0]), row[3]))
    return _SIMPLE_HEADERS, data_list, '\n'.join(sources)
