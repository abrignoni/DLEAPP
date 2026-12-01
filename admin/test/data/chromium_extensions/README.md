# Chromium extension store fixtures

| folder | what it holds | expected values written by |
| --- | --- | --- |
| `extension_state_k3` | the Extension State LevelDB folder (000003.log, CURRENT, MANIFEST-000001) of Google Chrome 157.0.8103.51's Default profile after Video DownloadHelper was installed, present while five test pages were loaded, and removed: 13 writes of `lmjnegcaeklhafolokijcfjliaokphfk.context_menus` and the deletion of that key, sequence numbers 1 to 14 | ccl_leveldb as vendored in scripts/vendor/ccl, and Python's json, read by hand before the tests were written |

`extension_state_k3` is taken unchanged from the known data `windows11_arm_chrome_extensions_k3_known_20261201`
(zip member `Users/kd/AppData/Local/Google/Chrome/User Data/Default/Extension State/`), made on a lab VM with
fictional pages; the corpus registry allows fixtures from it. SHA-256: 000003.log
0c7f834f11a9a52e03563ec7f1aa00d73fd3a2f9af530ca4292a8427ee53c641, CURRENT
0f1bad70c7bd1e0a69562853ec529355462fcd0423263a3d39d6d0d70b780443, MANIFEST-000001
f9d31b278e215eb0d0e9cd709edfa037e828f36214ab7906f612160fead4b2b4.

The `.log` file is kept by an exception in `.gitignore`, which otherwise ignores every `*.log`.
