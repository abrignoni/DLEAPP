"""Windows NTFS volume mount and dismount event parser for DLEAPP.

Author: @AlexisBrignoni, Claude.

Reads Microsoft-Windows-Ntfs events 4, 300, 303 and 305 of the Ntfs Operational
event log: a volume mounted, a dismount started, a volume dismounted and a mount
that failed, with the device the volume is on as the record stores it. The
Event IDs, field names and message text are sourced in the notes.
"""

from scripts.ilapfuncs import artifact_processor
from scripts.windows_evtx import read_event_records

_LABEL = 'NTFS Volume Mounts'
_LOG = 'Microsoft-Windows-Ntfs%4Operational.evtx'
_PROVIDER = 'Microsoft-Windows-Ntfs'
_EVENTS = {
    '4': 'The NTFS volume has been successfully mounted.',
    '300': 'NTFS volume dismount has started.',
    '303': 'The NTFS volume has successfully dismounted.',
    '305': 'NTFS failed to mount the volume.',
}

__artifacts_v2__ = {
    "ntfsVolumeMounts": {
        "name": "NTFS Volume Mounts",
        "description": "Microsoft-Windows-Ntfs records of the Ntfs Operational event log for a volume mounted, a "
                       "dismount started, a volume dismounted or a mount that failed, with the device the volume is "
                       "on as the record stores it.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-10-03",
        "last_update_date": "2026-10-03",
        "requirements": "python-evtx",
        "category": "Windows - File System",
        "platforms": ("Windows",),
        "notes": "Reads every Microsoft-Windows-Ntfs%4Operational.evtx the paths match with python-evtx and reports, "
                 "one row per record, the records whose provider is Microsoft-Windows-Ntfs and whose Event ID is 4, "
                 "300, 303 or 305. Event is the first line of the event's message in the provider's manifest: 4 'The "
                 "NTFS volume has been successfully mounted.', 300 'NTFS volume dismount has started.', 303 'The NTFS"
                 " volume has successfully dismounted.' and 305 'NTFS failed to mount the volume.' "
                 "(Microsoft-Windows-Ntfs manifest as registered on Windows 11 build 22621.819, published in "
                 "nasbench's EVTX-ETW-Resources repository, "
                 "https://github.com/nasbench/EVTX-ETW-Resources/blob/065476ce28fa290d088214b94ba698ee3558fe06/ETWProvidersManifests/Windows11/22H2/W11_22H2_Pro_20221115_22621.819/WEPExplorer/Microsoft-Windows-Ntfs.xml#L342-L415,"
                 " "
                 "https://github.com/nasbench/EVTX-ETW-Resources/blob/065476ce28fa290d088214b94ba698ee3558fe06/ETWProvidersManifests/Windows11/22H2/W11_22H2_Pro_20221115_22621.819/WEPExplorer/Microsoft-Windows-Ntfs.xml#L3917-L3974,"
                 " "
                 "https://github.com/nasbench/EVTX-ETW-Resources/blob/065476ce28fa290d088214b94ba698ee3558fe06/ETWProvidersManifests/Windows11/22H2/W11_22H2_Pro_20221115_22621.819/WEPExplorer/Microsoft-Windows-Ntfs.xml#L4029-L4086"
                 " and "
                 "https://github.com/nasbench/EVTX-ETW-Resources/blob/065476ce28fa290d088214b94ba698ee3558fe06/ETWProvidersManifests/Windows11/22H2/W11_22H2_Pro_20221115_22621.819/WEPExplorer/Microsoft-Windows-Ntfs.xml#L4183-L4235)."
                 " In version 1 of those events, which every tested record of Windows 11 build 22621 is, the message "
                 "labels the fields the columns read: Volume Name is VolumeId ('Volume name'), Volume Label "
                 "VolumeLabel, Device Manufacturer VendorId ('Device manufacturer'), Device Model ProductId ('Device "
                 "model'), Device Revision ProductRevision, Device Serial Number DeviceSerialNumber, Bus Type (as "
                 "stored) BusType ('Bus type'), Adapter Serial Number AdapterSerialNumber, Device Name DeviceName, "
                 "Volume Correlation ID VolumeCorrelationId and Device GUID DeviceGuid; on 300 and 303, Process ID, "
                 "Process Name and Reason are ProcessId, ProcessName and DismountReason ('Process Id', 'Process name'"
                 " and 'Reason'), and on 4 Mount Duration is MountDuration ('Total mount duration'), text as stored "
                 "such as '62 ms'. Version 0 of 305, which every tested record of Windows 10 build 17763 is, carries "
                 "only Error, VolumeGuid and VolumeName ('Error', 'Volume GUID' and 'Volume Name', "
                 "https://github.com/nasbench/EVTX-ETW-Resources/blob/065476ce28fa290d088214b94ba698ee3558fe06/ETWProvidersManifests/Windows10/1809/W10_1809_Pro_20181113_17763.107/WEPExplorer/Microsoft-Windows-Ntfs.xml#L1170-L1195),"
                 " read into Error, Volume GUID and Volume Name, so the device columns are blank on those rows. Each value is as python-evtx "
                 "renders it with any white space at either end removed; no value of the four images had any, and on the capture described below"
                 " Device Manufacturer, Device Model, Device Revision and Device Serial Number were stored with spaces at the end on 134, 133, "
                 "117 and 4 rows. Tested on the Ntfs Operational logs of four public images: af_case2_win10 (build 17763) gave "
                 "68 rows, all of 305, and pc_mus_001_win11 (build 22621) gave 79, 47 of 4, 16 of 300 and 16 of 303. "
                 "The logs of lonewolf_win10 (build 16299) and szechuan_win10 (build 19041) hold no record of these "
                 "events, and two earlier captures of a Windows 11 build 26200 machine hold no such log. A later capture of that machine, "
                 "windows11_arm_ntfs_known_20261004, holds the log as wevtutil exported it at the end of a known session, and gave 406 rows: 300"
                 " of 4, 53 of 300 and 53 of 303. There 4 is version 3 and 300 and 303 are version 2, which carry the field names read here and "
                 "others that are not read, such as DeviceNumber, IsBootVolume, NativeNVMe and, on 4, the duration of each mount stage; no "
                 "manifest of that build was read. In the session a 64 MB virtual disk was attached and formatted NTFS with the label "
                 "DLEAPPKNOWN, and one row of 4 with that label is timed inside the step that did it, with a \\\\?\\Volume{GUID} path as Volume "
                 "Name, Device Manufacturer Msft, Device Model Virtual Disk, Bus Type 15 and Mount Duration '4 ms'. The step meant to detach the"
                 " disk, 28.8 seconds after that row, found it already detached, and the log holds no row of 300 or 303 from the session's start"
                 " to the export more than 65 minutes later, so what removed the volume, and why no dismount was recorded for it, is not established"
                 " here. Every "
                 "af_case2_win10 row names the volume E: and one Volume GUID, and Error is the NTSTATUS the record "
                 "stores: 0xc0210000 on 52 rows and 0xc000000e on 16, which Microsoft's [MS-ERREF] gives as "
                 "STATUS_FVE_LOCKED_VOLUME, 'The volume must be unlocked before it can be used.', and "
                 "STATUS_NO_SUCH_DEVICE, 'A device that does not exist was specified.' "
                 "(https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-erref/596a1078-e883-4972-9bbc-49e60bebca55)."
                 " On af_case2_win10 Event ID, Event, Volume Name and Volume GUID each held one value on all 68 rows,"
                 " and Volume Label, Device Manufacturer, Device Model, Device Revision, Device Serial Number, Bus "
                 "Type, Adapter Serial Number, Process ID, Process Name, Reason, Mount Duration, Device Name, Volume "
                 "Correlation ID and Device GUID were blank on every row. Bus Type is a number for which the manifest gives no names. In the "
                 "capture's known session Windows's own disk listing (Get-Disk) gave bus type 15, 'File Backed Virtual', for each of the three "
                 "Msft Virtual Disk disks then attached, and all 117 capture rows naming Msft and Virtual Disk store 15; it gave 11, 'SATA', for"
                 " the system disk, whose model all 237 rows of 11 store. Microsoft's STORAGE_BUS_TYPE enumeration lists its members in order "
                 "from BusTypeUnknown at 0, which puts BusTypeUsb at 7, BusTypeSata at 11, BusTypeFileBackedVirtual at 15 and BusTypeNvme at 17 "
                 "(https://github.com/MicrosoftDocs/sdk-api/blob/c12073e417d5780fe796278ada21b90cef1b0568/sdk-api-src/content/winioctl/ne-winioctl-storage_bus_type.md?plain=1#L60-L120);"
                 " that the field holds that enumeration is not stated by the manifest. The capture's other rows store 7 on 17 rows naming three"
                 " device models and 0 on the 35 rows with no manufacturer or model. On pc_mus_001_win11 it was 7 on the 4 rows of a NORELSYS "
                 "106X volume, D: with the "
                 "label New Volume, 17 on the 23 rows of a LITEON CA1-8D256-HP and 0 on the rest. The same image's "
                 "Partition Diagnostic log, which the Partition Diagnostic Disk Events artifact reads, records a disk"
                 " with that manufacturer and model, bus type 7, a Parent ID beginning USB\\ and the same serial "
                 "number. The two mounts of D: are 3.37 and 2.29 seconds after a record of that disk there with a "
                 "capacity, and its dismount started 0.07 seconds after a record of the disk with capacity 0. Volume "
                 "Name is a drive letter, a \\\\?\\Volume{GUID} path or blank; it is blank on the 24 rows of 4 and the "
                 "14 each of 300 and 303 whose Device Name begins \\Device\\HarddiskVolumeShadowCopy, which leave "
                 "Volume Label and every Device column but Device Name blank, with a Bus Type of 0 and a Device GUID "
                 "of zeros. On every pc_mus_001_win11 dismount the process and reason were System and 'Surprise removal' (3 "
                 "pairs: the NORELSYS volume, the LITEON volume and one shadow copy) or svchost.exe and 'User "
                 "request' (13 pairs, all shadow copies); which service in svchost.exe asked is not recorded. On the capture the 53 dismounts were by vds.exe with 'Explicit lock' (31) "
                 "or 'User request' (7), svchost.exe with 'User request' (8), and System with 'Surprise removal' (5) or 'Explicit lock' (2). Each of the 16 rows of 300, and each of the "
                 "capture's 53, is followed by a row of 303 with the same Volume Correlation ID. Mount Duration"
                 " was '0 µs' on 5 mounts of the LITEON volumes; what that marks is not established here. Event Time "
                 "(UTC) is the record's TimeCreated SystemTime, which scripts/windows_evtx.py renders from the "
                 "FILETIME the record stores with integer arithmetic, counted in UTC and cut to whole microseconds, "
                 "in place of python-evtx 0.8.1's conversion through a floating-point number, which can differ by "
                 "microseconds "
                 "(https://github.com/williballenthin/python-evtx/blob/cab997af04b6caae68b306e5c2c40b3aa751454e/Evtx/BinaryParser.py#L105-L113)."
                 " Record ID is the record's EventRecordID and Computer the machine name the record stores, which held one value on each image and two on the capture. Rows are in the "
                 "order the file holds them, which was rising Record ID and time on both images; on the capture Record ID rose on every row and the time fell once. A record python-evtx "
                 "cannot render, or whose XML does not parse, is "
                 "counted in the run log and not reported; every record of the tested logs rendered. A log marked "
                 "dirty is read past the chunks its header counts, and the run log says how many records came from "
                 "there. Reading needs the python-evtx package (pip install python-evtx). Not read: the log's other "
                 "events, such as disk space summaries (142, read by NTFS Volume Free Space), deletions from known folders (151) and a USN journal "
                 "created or deleted (500, 501).",
        "sample_data": {
            "af_case2_win10": "Windows 10 1809 build 17763 | 68 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (the log holds no record of these events)",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 79 rows",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (the log holds no record of these events)",
            "windows11_arm_4688_known": "Windows 11 build 26200 | 0 rows (no member matches the declared paths)",
            "windows11_arm_known_20261001": "Windows 11 build 26200 | 0 rows (no member matches the declared paths)",
            "windows11_arm_ntfs_known_20261004": "Windows 11 build 26200 | 406 rows",
            "evtx_baseline_nextron_085_win10_client": "Windows 10 client (per the asset name) | 0 rows (the matched logs hold no record of these events)",
            "evtx_baseline_nextron_085_win11_client": "Windows 11 client (per the asset name) | 7 rows",
            "evtx_baseline_nextron_085_win11_client_2023": "Windows 11 client, 2023 capture (per the asset name) | 26 rows",
            "evtx_baseline_nextron_085_win2022_0_20348_azure": "Windows Server 2022 build 20348 on Azure (per the asset name) | 15 rows",
            "evtx_baseline_nextron_085_win2022_ad": "Windows Server 2022 domain controller (per the asset name) | 10 rows",
            "evtx_baseline_nextron_085_win2022_evtx": "Windows Server 2022 (per the asset name) | 18 rows",
            "szechuan_dc01_server2012r2": "Windows Server 2012 R2 Standard Evaluation build 9600 | 0 rows (the matched logs hold no record this artifact reads)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100 | 201 rows",
            "alihadi_challenge3_win81": "Windows 8.1 Enterprise build 9600 | 0 rows (the matched logs hold no record this artifact reads)",
            "ou_ransomware_server2022": "Windows Server 2022 Standard build 20348 | 102 rows",
            "alihadi_threatsim_server2019": "Windows Server 2019 Standard build 17763 | 0 rows (the matched logs hold no records)",
        },
        "paths": ('*/Windows/System32/winevt/Logs/Microsoft-Windows-Ntfs%4Operational.evtx',),
        "output_types": ["standard"],
        "artifact_icon": "hard-drive",
    },
}


def mount_row(record):
    get = record.get
    return (record.time, record.event_id, _EVENTS.get(record.event_id, ''),
            get('VolumeId') or get('VolumeName'), get('VolumeLabel'), get('VendorId'), get('ProductId'),
            get('ProductRevision'), get('DeviceSerialNumber'), get('BusType'), get('AdapterSerialNumber'),
            get('ProcessId'), get('ProcessName'), get('DismountReason'), get('MountDuration'), get('Error'),
            get('DeviceName'), get('VolumeCorrelationId'), get('VolumeGuid'), get('DeviceGuid'),
            record.record_id, record.computer)


@artifact_processor
def ntfsVolumeMounts(context):
    data_headers = (('Event Time (UTC)', 'datetime'), 'Event ID', 'Event', 'Volume Name', 'Volume Label',
                    'Device Manufacturer', 'Device Model', 'Device Revision', 'Device Serial Number',
                    'Bus Type (as stored)', 'Adapter Serial Number', 'Process ID', 'Process Name', 'Reason',
                    'Mount Duration', 'Error', 'Device Name', 'Volume Correlation ID', 'Volume GUID', 'Device GUID',
                    'Record ID', 'Computer')
    records, sources = read_event_records(context, _LOG, _LABEL, event_ids=set(_EVENTS), provider=_PROVIDER)
    data_list = [mount_row(record) for record in records]
    return data_headers, data_list, '\n'.join(sources)
