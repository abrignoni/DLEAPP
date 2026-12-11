"""Windows NTFS disk space summary parser for DLEAPP.

Author: @AlexisBrignoni, Claude.

Reads Microsoft-Windows-Ntfs event 142 of the Ntfs Operational event log: a summary of
a volume's free space since the previous summary, as the record stores it. The field
names and the message text are sourced in the notes.
"""

from scripts.ilapfuncs import artifact_processor
from scripts.windows_evtx import read_event_records

_LABEL = 'NTFS Volume Free Space'
_LOG = 'Microsoft-Windows-Ntfs%4Operational.evtx'
_PROVIDER = 'Microsoft-Windows-Ntfs'
_MANIFEST = ('https://github.com/nasbench/EVTX-ETW-Resources/blob/065476ce28fa290d088214b94ba698ee3558fe06/'
             'ETWProvidersManifests/')

__artifacts_v2__ = {
    "ntfsVolumeFreeSpace": {
        "name": "NTFS Volume Free Space",
        "description": "Microsoft-Windows-Ntfs disk space summaries (event 142) of the Ntfs Operational event log: "
                       "one row per record: the lowest and highest free space (version 0) or available space "
                       "(version 3) the record states since the last event, with the volume's size and cluster "
                       "size where the record carries them.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-11",
        "last_update_date": "2026-12-11",
        "requirements": "python-evtx",
        "category": "Windows - File System",
        "platforms": ("Windows",),
        "notes": (
            "Reads every Microsoft-Windows-Ntfs%4Operational.evtx the paths match with python-evtx and reports, one row per record, the records whose provider is Microsoft-Windows-Ntfs and whose Event ID is 142. The provider's manifest describes event 142 as a 'Summary of disk space usage, since last event' (Microsoft-Windows-Ntfs manifest as registered on Windows 11 build 22621.819, version 3, published in nasbench's EVTX-ETW-Resources repository, https://github.com/nasbench/EVTX-ETW-Resources/blob/065476ce28fa290d088214b94ba698ee3558fe06/ETWProvidersManifests/Windows11/22H2/W11_22H2_Pro_20221115_22621.819/WEPExplorer/Microsoft-Windows-Ntfs.xml#L1230-L1289; and on Windows 10 build 17763.107, version 0, https://github.com/nasbench/EVTX-ETW-Resources/blob/065476ce28fa290d088214b94ba698ee3558fe06/ETWProvidersManifests/Windows10/1809/W10_1809_Pro_20181113_17763.107/WEPExplorer/Microsoft-Windows-Ntfs.xml#L417-L443). "
            "In version 3, which every event 142 record of the logs of windows11_arm_ntfs_known_20261004, evtx_baseline_nextron_085_win11_client_2023 and evtx_baseline_nextron_085_win2022_evtx is, the message reads: Available space was between two values (Available Space Min and Max, the record's AvailabeSpaceMinStr and AvailabeSpaceMaxStr, the field names as the provider spells them, as stored text, a number followed by a unit (MB, GB or TB on the known data)), the change in available space (Change In Available Space, AvailabeSpaceDeltaStr), available clusters between two values (Available Clusters Min and Max, AvailableClustersMin and AvailableClustersMax), elapsed seconds (Elapsed Seconds, ElapsedSeconds), bytes per cluster (Bytes Per Cluster, ClusterSize), and the volume GUID, volume name and whether it is the boot volume (Volume GUID, Volume Name and Is Boot Volume, as python-evtx renders the stored values). The record also stores the volume size in bytes (Volume Size (Bytes), VolumeSizeInBytes), which the message does not show; the message shows the volume size text instead. In version 0, which every event 142 record of the log of evtx_baseline_nextron_085_win10_client is, the message gives the lowest and highest free space in bytes (Lowest Free Space (Bytes) and Highest Free Space (Bytes), LowestFreeSpaceInBytes and HighestFreeSpaceInBytes) and no other stored figure (its page file size line is a fixed 0 in the message text), so the columns of the other layout are blank on those rows and these two are blank on every version 3 row. "
            "The columns hold what the record states. Neither the manifest nor this artifact says what the writer counts as available space or how it samples it. A difference between two summaries does not say what was written or deleted, and the Elapsed Seconds figure can be far longer than an hour (on the known data below, 0 on 267 rows, 3,600 to 3,699 on 312 and the other 93 up to 1,425,168). Event Time (UTC) is the record's TimeCreated SystemTime, which scripts/windows_evtx.py renders from the FILETIME the record stores. "
            "Volume Name is as stored: a drive letter on 514 of the known data's 672 rows and a volume path of the form \\\\?\\Volume{GUID} on the other 158. Is Boot Volume was True on 476 rows and False on 196. Record ID is the record's EventRecordID and Computer the machine name the record stores, which held two values on that image. Rows are in the order the file holds them. An event log can drop its oldest records once it reaches its size limit, and no tested log had done so (each starts at record 1). No row for a volume does not show that none was written. A record python-evtx cannot render is counted in the run log and not reported. A log marked dirty is read past the chunks its header counts, and the run log says how many records came from there. Reading needs the python-evtx package (pip install python-evtx). "
            "Not read from these records: the unallocated, reserved and Txf abort reserved cluster counts, the page file size, the volume size text, the volume name length and the cached runs miss counts, which version 3 also stores. Known data (windows11_arm_ntfs_known_20261004, Windows 11 build 26200): 672 rows over 35 volume GUIDs from 2025-08-06 to 2026-10-04, all version 3, the same number as the log's records of Event ID 142. Mounts, dismounts and deletions in the same log are read by NTFS Volume Mounts and NTFS File Deletion Summaries. Only versions 0 and 3 of event 142 occur in the tested logs; versions 1, 2 and 4 are defined in the manifest and were not seen."),
        "sample_data": {
            "af_case2_win10": "Windows 10 1809 build 17763 | 25 rows",
            "alihadi_challenge3_win81": "Windows 8.1 Enterprise build 9600 | 14 rows",
            "alihadi_threatsim_server2019": "Windows Server 2019 Standard build 17763 | 0 rows (the matched log holds no records)",
            "evtx_baseline_nextron_085_win10_client": "Windows 10 client (per the asset name) | 20 rows",
            "evtx_baseline_nextron_085_win11_client": "Windows 11 client (per the asset name) | 9 rows",
            "evtx_baseline_nextron_085_win11_client_2023": "Windows 11 client, 2023 capture (per the asset name) | 29 rows",
            "evtx_baseline_nextron_085_win2022_0_20348_azure": "Windows Server 2022 build 20348 on Azure (per the asset name) | 23 rows",
            "evtx_baseline_nextron_085_win2022_ad": "Windows Server 2022 domain controller (per the asset name) | 10 rows",
            "evtx_baseline_nextron_085_win2022_evtx": "Windows Server 2022 (per the asset name) | 27 rows",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100 | 375 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 26 rows",
            "ou_ransomware_server2022": "Windows Server 2022 Standard build 20348 | 3125 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 79 rows",
            "szechuan_dc01_server2012r2": "Windows Server 2012 R2 Standard Evaluation build 9600 | 23 rows",
            "szechuan_win10": "Windows 10 2004 build 19041 | 15 rows",
            "windows11_arm_4688_known": "Windows 11 build 26200 | 0 rows (no member matches the declared paths)",
            "windows11_arm_known_20261001": "Windows 11 build 26200 | 0 rows (no member matches the declared paths)",
            "windows11_arm_ntfs_known_20261004": "Windows 11 build 26200 | 672 rows",
        },
        "paths": ('*/Windows/System32/winevt/Logs/Microsoft-Windows-Ntfs%4Operational.evtx',),
        "output_types": ["standard"],
        "artifact_icon": "hard-drive",
    },
}


def free_space_row(record):
    get = record.get
    return (record.time, get('VolumeName'), get('VolumeGuid'), get('IsBootVolume'), get('ElapsedSeconds'),
            get('AvailabeSpaceMinStr'), get('AvailabeSpaceMaxStr'), get('AvailabeSpaceDeltaStr'),
            get('AvailableClustersMin'), get('AvailableClustersMax'),
            get('LowestFreeSpaceInBytes'), get('HighestFreeSpaceInBytes'),
            get('VolumeSizeInBytes'), get('ClusterSize'), record.record_id, record.computer)


@artifact_processor
def ntfsVolumeFreeSpace(context):
    data_headers = (('Event Time (UTC)', 'datetime'), 'Volume Name', 'Volume GUID', 'Is Boot Volume',
                    'Elapsed Seconds', 'Available Space Min', 'Available Space Max', 'Change In Available Space',
                    'Available Clusters Min', 'Available Clusters Max', 'Lowest Free Space (Bytes)',
                    'Highest Free Space (Bytes)', 'Volume Size (Bytes)', 'Bytes Per Cluster', 'Record ID',
                    'Computer')
    records, sources = read_event_records(context, _LOG, _LABEL, event_ids={'142'}, provider=_PROVIDER)
    data_list = [free_space_row(record) for record in records]
    return data_headers, data_list, '\n'.join(sources)
