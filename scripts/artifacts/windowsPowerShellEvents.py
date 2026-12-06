"""Windows PowerShell event log parser for DLEAPP.

Author: @AlexisBrignoni, Claude.

Reads three logs: the classic "Windows PowerShell" log (Windows PowerShell.evtx),
where the PowerShell engine records its engine and provider lifecycle and
pipeline execution details, Microsoft-Windows-PowerShell/Operational, where
it records script blocks (4104), pipeline execution detail (4103) and console
start-up (40961, 40962, 53504), and PowerShellCore/Operational, where PowerShell 7
writes the same three kinds of event. Event IDs and field names are sourced in the
notes.
"""

import re

from scripts.ilapfuncs import artifact_processor
from scripts.windows_evtx import classic_strings, read_event_records

_CLASSIC_LOG = 'Windows PowerShell.evtx'
_OPERATIONAL_LOG = 'Microsoft-Windows-PowerShell%4Operational.evtx'
_CLASSIC_PROVIDER = 'PowerShell'
_OPERATIONAL_PROVIDER = 'Microsoft-Windows-PowerShell'
# PowerShell 7 writes the same events under its own provider, to its own log.
_CORE_LOG = 'PowerShellCore%4Operational.evtx'
_CORE_PROVIDER = 'PowerShellCore'

# Engine lifecycle (400 to 403) and provider lifecycle (600, 601) event IDs,
# as PowerShell's EventLogLogProvider assigns them (see notes).
_LIFECYCLE_EVENTS = {
    '400': 'Engine lifecycle', '401': 'Engine lifecycle',
    '402': 'Engine lifecycle', '403': 'Engine lifecycle',
    '600': 'Provider lifecycle', '601': 'Provider lifecycle',
}

# Console start-up events, with the message text PowerShell's instrumentation
# manifest gives them.
_CONSOLE_EVENTS = {
    '40961': 'PowerShell console is starting up',
    '40962': 'PowerShell console is ready for user input',
    '53504': 'PowerShell has started an IPC listening thread',
}

# Keys of the "\tKey=Value" context block in classic events. A line that does
# not start with one of them continues the previous value.
_CLASSIC_KEYS = (
    'NewEngineState', 'PreviousEngineState', 'ProviderName', 'NewProviderState',
    'DetailSequence', 'DetailTotal', 'SequenceNumber', 'UserId', 'HostName',
    'HostVersion', 'HostId', 'HostApplication', 'EngineVersion', 'RunspaceId',
    'PipelineId', 'CommandName', 'CommandType', 'ScriptName', 'CommandPath',
    'CommandLine')
_CLASSIC_LINE = re.compile(r'^\t?(' + '|'.join(_CLASSIC_KEYS) + r')=(.*)$')

# Keys of the "Key = Value" ContextInfo block in 4103 events.
_CONTEXT_KEYS = (
    'Severity', 'Host Name', 'Host Version', 'Host ID', 'Host Application',
    'Engine Version', 'Runspace ID', 'Pipeline ID', 'Command Name', 'Command Type',
    'Script Name', 'Command Path', 'Sequence Number', 'User', 'Connected User',
    'Shell ID')
_CONTEXT_LINE = re.compile(r'^\s*(' + '|'.join(re.escape(k) for k in _CONTEXT_KEYS)
                           + r') = ?(.*)$')

# Standard event levels (winmeta.xml, see notes).
_LEVELS = {'1': 'Critical', '2': 'Error', '3': 'Warning', '4': 'Information',
           '5': 'Verbose'}

__artifacts_v2__ = {
    "powershellEngineEvents": {
        "name": "PowerShell Engine and Provider Events",
        "description": "Engine and provider lifecycle events from the Windows "
                       "PowerShell event log, with the host application command "
                       "line and engine version each event stores.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-09-27",
        "requirements": "python-evtx",
        "category": "Windows - Command Line",
        "platforms": ("Windows",),
        "notes": "Read from Windows PowerShell.evtx, named in the report's located-at line. "
                 "Only records of the PowerShell provider with Event ID 400 to 403 (engine "
                 "lifecycle) or 600 and 601 (provider lifecycle) are read. Microsoft's "
                 "documentation for Windows PowerShell 5.1 describes engine lifecycle events "
                 "as logging the start and stop of PowerShell and provider lifecycle events "
                 "the start and stop of PowerShell providers (about_Eventlogs, "
                 "https://github.com/MicrosoftDocs/PowerShell-Docs/blob/"
                 "5f0f622fc6579cf4b635eb4ac6b99ceef091460e/reference/5.1/"
                 "Microsoft.PowerShell.Core/About/about_Eventlogs.md#L96-L98). PowerShell's "
                 "event log writer assigns 400 to the engine state Available, 401 Degraded, "
                 "402 OutOfService and 403 Stopped, and 600 and 601 to a provider Started and "
                 "Stopped (PowerShell repository at v6.0.0, EventLogLogProvider.cs, "
                 "https://github.com/PowerShell/PowerShell/blob/"
                 "2f818615bed15141c062dd185f659ed110d9c6ba/src/System.Management.Automation/"
                 "logging/eventlog/EventLogLogProvider.cs#L183-L207 and #L467-L485); the "
                 "tested records come from Windows PowerShell 5.1, whose source is not "
                 "published, and New State held Available on every 400 row and Stopped on "
                 "every 403 row on the registered images. New State, Previous State and "
                 "Provider Name are NewEngineState or NewProviderState, PreviousEngineState "
                 "and ProviderName from the context block the record stores; Previous State "
                 "is blank on 600 rows and Provider Name on 400 to 403 rows, which carry "
                 "neither. Host Application is HostApplication, which PowerShell fills with "
                 "the host process's command-line arguments joined by spaces (MshLog.cs, "
                 "https://github.com/PowerShell/PowerShell/blob/"
                 "2f818615bed15141c062dd185f659ed110d9c6ba/src/System.Management.Automation/"
                 "logging/MshLog.cs#L786). Host Name, Host Version, Engine Version, Host ID "
                 "and Runspace ID are HostName, HostVersion, EngineVersion, HostId and "
                 "RunspaceId as stored; PowerShell's source describes HostId as the ID of the "
                 "host hosting the engine (LogContext.cs, https://github.com/PowerShell/"
                 "PowerShell/blob/2f818615bed15141c062dd185f659ed110d9c6ba/src/"
                 "System.Management.Automation/logging/LogContext.cs#L42-L46). Engine "
                 "Version and Runspace ID were filled on every 400 and 403 row on the "
                 "registered images, on 2 of the 118 600 rows on af_case2_win10, 1 of 435 on "
                 "hexordia_mvs2025_win11 and 15 of 1,789 on ou_ransomware_server2022, and on none of the 600 rows "
                 "on lonewolf_win10, pc_mus_001_win11, szechuan_win10 and szechuan_dc01_server2012r2, and every Engine Version stored began "
                 "with 5 except on szechuan_dc01_server2012r2, where each began with 4. Host Name held one value on every row of pc_mus_001_win11, "
                 "lonewolf_win10 and szechuan_win10. These records store no account: the user "
                 "SID in the record "
                 "was empty and the context block had no user field on every row on the "
                 "registered images. Event Time (UTC) is the record's TimeCreated SystemTime, "
                 "which scripts/windows_evtx.py renders from the FILETIME the record stores "
                 "with integer arithmetic, counted in UTC and cut to whole microseconds, in "
                 "place of python-evtx 0.8.1's conversion through a floating-point number, "
                 "which can differ by microseconds ("
                 "https://github.com/williballenthin/python-evtx/blob/"
                 "cab997af04b6caae68b306e5c2c40b3aa751454e/Evtx/BinaryParser.py#L105-L113). "
                 "Record ID is the record's EventRecordID. Computer is the machine name the "
                 "record stores: it held one value on every row of af_case2_win10, "
                 "pc_mus_001_win11 and szechuan_win10 and two values on lonewolf_win10. A "
                 "record python-evtx "
                 "cannot render, or whose XML does not parse, is counted in the run log and "
                 "not reported; every record in this log rendered on the registered images. "
                 "Not reported: the context block's SequenceNumber, PipelineId, CommandName, "
                 "CommandType, ScriptName, CommandPath and CommandLine lines, 7 records on "
                 "af_case2_win10 written to this log by another "
                 "event source (Event ID 104), and pipeline execution details (800), which "
                 "the PowerShell Pipeline Execution Details artifact reports. Events 401, 402 "
                 "and 601 are read but appear on none of the registered images. Reading needs "
                 "the python-evtx package (pip install python-evtx)."
                 " On evtx_baseline_nextron_085_win7_x86 Host Application was empty on all 127 rows: the context text "
                 "of none of its records holds a HostApplication line.",
        "paths": ("*/Windows/System32/winevt/Logs/Windows PowerShell.evtx",),
        "output_types": ["standard"],
        "artifact_icon": "terminal",
        "sample_data": {
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 157 rows",
            "af_case2_win10": "Windows 10 1809 build 17763 | 154 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 48 rows",
            "szechuan_win10": "Windows 10 2004 build 19041 | 15 rows",
            "evtx_baseline_nextron_085_win7_x86": "Windows 7 x86 (per the asset name) | 127 rows",
            "evtx_baseline_nextron_085_win10_client": "Windows 10 client (per the asset name) | 47 rows",
            "evtx_baseline_nextron_085_win11_client": "Windows 11 client (per the asset name) | 64 rows",
            "evtx_baseline_nextron_085_win11_client_2023": "Windows 11 client, 2023 capture (per the asset name) | 309 rows",
            "evtx_baseline_nextron_085_win2022_0_20348_azure": "Windows Server 2022 build 20348 on Azure (per the asset name) | 122 rows",
            "evtx_baseline_nextron_085_win2022_ad": "Windows Server 2022 domain controller (per the asset name) | 110 rows",
            "evtx_baseline_nextron_085_win2022_evtx": "Windows Server 2022 (per the asset name) | 54 rows",
            "szechuan_dc01_server2012r2": "Windows Server 2012 R2 Standard Evaluation build 9600 | 114 rows",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601 | 0 rows (the matched logs hold no records)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100 | 565 rows",
            "alihadi_challenge3_win81": "Windows 8.1 Enterprise build 9600 | 0 rows (the matched logs hold no records)",
            "ou_ransomware_server2022": "Windows Server 2022 Standard build 20348 | 2,365 rows",
            "alihadi_threatsim_server2019": "Windows Server 2019 Standard build 17763 | 1 row",
        },
    },
    "powershellPipelineExecution": {
        "name": "PowerShell Pipeline Execution Details",
        "description": "Pipeline execution detail events (800 in the Windows "
                       "PowerShell log, 4103 in the Windows PowerShell and PowerShell 7 Operational logs) "
                       "with the command, script, user and invocation details "
                       "they store.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-12-06",
        "requirements": "python-evtx",
        "category": "Windows - Command Line",
        "platforms": ("Windows",),
        "notes": "Read from Windows PowerShell.evtx (PowerShell provider, Event ID 800) and "
                 "Microsoft-Windows-PowerShell%4Operational.evtx (Microsoft-Windows-PowerShell "
                 "provider, Event ID 4103) and PowerShellCore%4Operational.evtx (PowerShellCore "
                 "provider, Event ID 4103), all named in the report's located-at line; "
                 "Channel is the log each record stores. PowerShell's event log writer "
                 "assigns 800 to pipeline execution detail and splits a long detail across "
                 "several 800 events (EventLogLogProvider.cs at v6.0.0, "
                 "https://github.com/PowerShell/PowerShell/blob/"
                 "2f818615bed15141c062dd185f659ed110d9c6ba/src/System.Management.Automation/"
                 "logging/eventlog/EventLogLogProvider.cs#L310-L327). PowerShell's "
                 "instrumentation manifest defines 4103 with the fields ContextInfo, UserData "
                 "and Payload (https://github.com/PowerShell/PowerShell/blob/"
                 "0817ada8e7b95717fda4483054ee8ed0f1367ac8/src/PowerShell.Core.Instrumentation/"
                 "PowerShell.Core.Instrumentation.man#L900-L911 and #L3927-L3940); that "
                 "manifest is PowerShell 7's, for its PowerShellCore provider, and the 4103 records on af_case2_win10 and windows11_arm_powershell7_known_20261206 "
                 "carry the same field names. For 800, Command Line, Script "
                 "Name, User, Host Application and Host Name are CommandLine, ScriptName, "
                 "UserId, HostApplication and HostName from the record's context block, "
                 "Details is the pipeline execution detail text and Detail Part is "
                 "DetailSequence of DetailTotal. For 4103, Command Name, Command Type, Script "
                 "Name, User, Host Application and Host Name come from the ContextInfo block "
                 "and Details is Payload with any white space at either end removed (the 4103 record on af_case2_win10 stores a line feed at the end of its Payload, "
                 "and the 6 on windows11_arm_powershell7_known_20261206 store white space at an end of theirs); Command Line and Detail Part "
                 "are blank because 4103 "
                 "stores neither. Event Time (UTC) is the record's TimeCreated SystemTime, "
                 "which scripts/windows_evtx.py renders from the FILETIME the record stores with integer "
                 "arithmetic, counted in UTC and cut to whole microseconds, in place of python-evtx 0.8.1's "
                 "conversion through a floating-point number, which can differ by microseconds "
                 "(https://github.com/williballenthin/python-evtx/"
                 "blob/cab997af04b6caae68b306e5c2c40b3aa751454e/Evtx/BinaryParser.py"
                 "#L105-L113). Record ID is the record's EventRecordID and Computer the "
                 "machine name it stores. Measured: af_case2_win10 carries one 800 and one "
                 "4103 record, and pc_mus_001_win11, lonewolf_win10 and szechuan_win10 carry "
                 "neither. A record "
                 "python-evtx cannot render, or whose XML does not parse, is counted in the run "
                 "log and not reported; every record in these logs rendered on the registered "
                 "images. The absence of these events does not establish that no command "
                 "ran. Reading needs the python-evtx package (pip install python-evtx)."
                 " On hexordia_mvs2025_win11 Command Name and Command Type are empty on all 4 rows: the context text of its 800 records holds no CommandName or CommandType line."
                 " PowerShellCore%4Operational.evtx, the PowerShell 7 Operational log, is read as well: PowerShell 7's manifest names its provider PowerShellCore (https://github.com/PowerShell/PowerShell/blob/16ac95d24d87c61a5d8300dae2d0619db06c555c/src/PowerShell.Core.Instrumentation/PowerShell.Core.Instrumentation.man#L36) and its channel PowerShellCore/Operational (https://github.com/PowerShell/PowerShell/blob/16ac95d24d87c61a5d8300dae2d0619db06c555c/src/PowerShell.Core.Instrumentation/PowerShell.Core.Instrumentation.man#L2272), and the Channel column holds the channel each record stores, which tells the logs apart. Only PowerShellCore records are read from it. On windows11_arm_powershell7_known_20261206 (PowerShell 7.6.10 on Windows 11: one log of 23 records from three pwsh processes, the last two started after Script Block Logging and Module Logging were set by policy under Software\\Policies\\Microsoft\\PowerShellCore, as the record kept with the capture states (the zip holds no registry hive), keys PowerShell 7 documents in https://github.com/PowerShell/PowerShell/blob/16ac95d24d87c61a5d8300dae2d0619db06c555c/src/System.Management.Automation/engine/PSConfiguration.cs#L660-L663) this artifact gave 6 rows, all 4103 from the two processes that ran with Module Logging and none from the first; Script Name held the -File script's path on 2 of the 3 rows from the -File process and was blank on the third. Event ID, Channel, User, Host Name and Computer each held one value on all 6 rows (4103, PowerShellCore/Operational, one account, ConsoleHost, one machine name).",
        "paths": ("*/Windows/System32/winevt/Logs/Windows PowerShell.evtx",
                  "*/Windows/System32/winevt/Logs/Microsoft-Windows-PowerShell%4Operational.evtx",
                  "*/Windows/System32/winevt/Logs/PowerShellCore%4Operational.evtx"),
        "output_types": ["standard"],
        "artifact_icon": "terminal",
        "sample_data": {
            "af_case2_win10": "Windows 10 1809 build 17763 | 2 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 0 rows (no 800 or 4103 records)",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (no 800 or 4103 records)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (the matched files held nothing this artifact reports)",
            "evtx_baseline_nextron_085_win7_x86": "Windows 7 x86 (per the asset name) | 0 rows (the matched logs hold no record of these events)",
            "evtx_baseline_nextron_085_win10_client": "Windows 10 client (per the asset name) | 0 rows (the matched logs hold no record of these events)",
            "evtx_baseline_nextron_085_win11_client": "Windows 11 client (per the asset name) | 0 rows (the matched logs hold no record of these events)",
            "evtx_baseline_nextron_085_win11_client_2023": "Windows 11 client, 2023 capture (per the asset name) | 159 rows",
            "evtx_baseline_nextron_085_win2022_0_20348_azure": "Windows Server 2022 build 20348 on Azure (per the asset name) | 95 rows",
            "evtx_baseline_nextron_085_win2022_ad": "Windows Server 2022 domain controller (per the asset name) | 52 rows",
            "evtx_baseline_nextron_085_win2022_evtx": "Windows Server 2022 (per the asset name) | 0 rows (the matched logs hold no record of these events)",
            "szechuan_dc01_server2012r2": "Windows Server 2012 R2 Standard Evaluation build 9600 | 0 rows (the matched logs hold no record this artifact reads)",
            "cfreds_leakage_win7": "Windows 7 Ultimate SP1 build 7601 | 0 rows (the matched logs hold no records)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100 | 4 rows",
            "alihadi_challenge3_win81": "Windows 8.1 Enterprise build 9600 | 0 rows (the matched logs hold no records)",
            "ou_ransomware_server2022": "Windows Server 2022 Standard build 20348 | 0 rows (the matched logs hold no record this artifact reads)",
            "alihadi_threatsim_server2019": "Windows Server 2019 Standard build 17763 | 0 rows (the matched logs hold no record this artifact reads)",
            "windows11_arm_powershell7_known_20261206": "Windows 11 build 26200 (ARM64), PowerShell 7.6.10 | 6 rows",
        },
    },
    "powershellScriptBlocks": {
        "name": "PowerShell Script Blocks",
        "description": "Script block text from event 4104 in the Windows PowerShell and "
                       "PowerShell 7 Operational logs, with the parts of each script block "
                       "joined in order.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-12-06",
        "requirements": "python-evtx",
        "category": "Windows - Command Line",
        "platforms": ("Windows",),
        "notes": "Read from Microsoft-Windows-PowerShell%4Operational.evtx and PowerShellCore%4Operational.evtx, named in the "
                 "report's located-at line; only Event ID 4104 records of each log's own provider (Microsoft-Windows-PowerShell, PowerShellCore) are read. Microsoft documents 4104 as the event PowerShell "
                 "writes to this log for Script Block Logging, at Verbose level "
                 "(about_Logging for Windows PowerShell 5.1, "
                 "https://github.com/MicrosoftDocs/PowerShell-Docs/blob/5f0f622fc6579cf4b635eb4ac6b99ceef091460e/reference/5.1/Microsoft.PowerShell.Core/About/about_Logging.md#L41-L48). "
                 "PowerShell's instrumentation manifest defines its fields as "
                 "MessageNumber, MessageTotal, ScriptBlockText, ScriptBlockId and Path, "
                 "with the message 'Creating Scriptblock text (%1 of %2)' "
                 "(https://github.com/PowerShell/PowerShell/blob/0817ada8e7b95717fda4483054ee8ed0f1367ac8/src/PowerShell.Core.Instrumentation/PowerShell.Core.Instrumentation.man#L912-L923, "
                 "#L3941-L3962 and #L5467-L5468; PowerShell 7's manifest, whose field "
                 "names the tested records carry). The PowerShell team's 2015 post states "
                 "that Windows PowerShell breaks a script too large for one event into "
                 "multiple parts, recombined by sorting on MessageNumber and joining "
                 "ScriptBlockText, and that it also logs, without Script Block Logging "
                 "enabled, script blocks with content often used by malicious scripts "
                 "(https://web.archive.org/web/20260831174647/https://devblogs.microsoft.com/powershell/powershell-the-blue-team/); "
                 "in PowerShell 7's source a script block with suspicious content is "
                 "written at Warning level and any other at Verbose "
                 "(CompiledScriptBlock.cs, "
                 "https://github.com/PowerShell/PowerShell/blob/0817ada8e7b95717fda4483054ee8ed0f1367ac8/src/System.Management.Automation/engine/runtime/CompiledScriptBlock.cs#L1553-L1580). "
                 "One row per Channel and ScriptBlockId: Script Block Text is the ScriptBlockText of "
                 "its parts joined in MessageNumber order, and Parts is how many parts "
                 "were found of the MessageTotal the parts store. Checked against a "
                 "separate join of the raw records, the text matched for the 47, 4, 1 and 3 script blocks on af_case2_win10, pc_mus_001_win11, lonewolf_win10 and szechuan_win10, "
                 "and every block had every part; af_case2_win10 had 9 blocks split into 2 "
                 "to 12 parts. First Part Time (UTC) and Last Part Time (UTC) are the "
                 "earliest and latest TimeCreated SystemTime of the parts, which "
                 "scripts/windows_evtx.py renders from the FILETIME each record stores with integer arithmetic, "
                 "counted in UTC and cut to whole microseconds, in place of python-evtx 0.8.1's conversion through a "
                 "floating-point number, which can differ by microseconds ("
                 "https://github.com/williballenthin/python-evtx/blob/cab997af04b6caae68b306e5c2c40b3aa751454e/Evtx/BinaryParser.py#L105-L113). "
                 "First Part Time and Last Part Time are the same for a block stored in "
                 "one part, as on all 4 rows of pc_mus_001_win11. Level is the record's "
                 "level with Microsoft's name for it "
                 "(https://github.com/MicrosoftDocs/win32/blob/e103fa4e8810bd8d42c4777e17081e24dbe62dbd/desktop-src/WES/eventmanifestschema-leveltype-complextype.md#L70-L76): "
                 "it held 3 (Warning) on every row of the registered Windows PowerShell logs and 5 (Verbose) on all 8 rows of windows11_arm_powershell7_known_20261206. Path is the "
                 "script file the record names and is blank when it names none (10 of 47 rows on af_case2_win10 and 3 of 3 on szechuan_win10). User SID is the SID in the record's "
                 "Security "
                 "element and Process ID the process ID in its Execution element, both "
                 "from the first part; User SID held one value on every row of af_case2_win10, pc_mus_001_win11 and szechuan_win10. On pc_mus_001_win11 the Script Block Text of "
                 "the 4 rows is the same text under four Script Block IDs, "
                 "and Parts held 1 of 1 on every row. Record IDs are the EventRecordIDs of "
                 "the parts. Computer is the machine name the record stores and held one value on every row of af_case2_win10, pc_mus_001_win11 and szechuan_win10. A record "
                 "python-evtx cannot render, or whose XML does not parse, is counted in "
                 "the run log and not reported; every record in these logs rendered on the "
                 "registered images. A script block records text PowerShell compiled; it "
                 "does not by itself establish who ran it or that it finished. Reading "
                 "needs the python-evtx package (pip install python-evtx)."
                 " PowerShellCore%4Operational.evtx, the PowerShell 7 Operational log, is read as well: PowerShell 7's manifest names its provider PowerShellCore (https://github.com/PowerShell/PowerShell/blob/16ac95d24d87c61a5d8300dae2d0619db06c555c/src/PowerShell.Core.Instrumentation/PowerShell.Core.Instrumentation.man#L36) and its channel PowerShellCore/Operational (https://github.com/PowerShell/PowerShell/blob/16ac95d24d87c61a5d8300dae2d0619db06c555c/src/PowerShell.Core.Instrumentation/PowerShell.Core.Instrumentation.man#L2272), and the Channel column holds the channel each record stores, which tells the logs apart. Only PowerShellCore records are read from it. On windows11_arm_powershell7_known_20261206 (PowerShell 7.6.10 on Windows 11: one log of 23 records from three pwsh processes, the last two started after Script Block Logging and Module Logging were set by policy under Software\\Policies\\Microsoft\\PowerShellCore, as the record kept with the capture states (the zip holds no registry hive), keys PowerShell 7 documents in https://github.com/PowerShell/PowerShell/blob/16ac95d24d87c61a5d8300dae2d0619db06c555c/src/System.Management.Automation/engine/PSConfiguration.cs#L660-L663) this artifact gave 8 rows, all with Level 5 (Verbose) and Parts 1 of 1: the -Command text, the -File script's text with its Path, and for each of those two processes two blocks whose Path names a .psd1 module manifest in PowerShell 7's own Modules folder and a block of the text $global:?; the first process, which the capture's record places before the policies were set, wrote none. A block is one row per Channel and Script Block ID. Channel held PowerShellCore/Operational on all 8 rows.",
        "paths": ("*/Windows/System32/winevt/Logs/Microsoft-Windows-PowerShell%4Operational.evtx",
                  "*/Windows/System32/winevt/Logs/PowerShellCore%4Operational.evtx"),
        "output_types": ["standard"],
        "artifact_icon": "file-text",
        "sample_data": {
            "af_case2_win10": "Windows 10 1809 build 17763 | 47 rows",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 4 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 1 row",
            "szechuan_win10": "Windows 10 2004 build 19041 | 3 rows",
            "evtx_baseline_nextron_085_win7_x86": "Windows 7 x86 (per the asset name) | 0 rows (the matched logs hold no records)",
            "evtx_baseline_nextron_085_win10_client": "Windows 10 client (per the asset name) | 42 rows",
            "evtx_baseline_nextron_085_win11_client": "Windows 11 client (per the asset name) | 20 rows",
            "evtx_baseline_nextron_085_win11_client_2023": "Windows 11 client, 2023 capture (per the asset name) | 68 rows",
            "evtx_baseline_nextron_085_win2022_0_20348_azure": "Windows Server 2022 build 20348 on Azure (per the asset name) | 3 rows",
            "evtx_baseline_nextron_085_win2022_ad": "Windows Server 2022 domain controller (per the asset name) | 4 rows",
            "evtx_baseline_nextron_085_win2022_evtx": "Windows Server 2022 (per the asset name) | 2 rows",
            "szechuan_dc01_server2012r2": "Windows Server 2012 R2 Standard Evaluation build 9600 | 0 rows (the matched logs hold no record this artifact reads)",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100 | 15 rows",
            "ou_ransomware_server2022": "Windows Server 2022 Standard build 20348 | 30 rows",
            "alihadi_threatsim_server2019": "Windows Server 2019 Standard build 17763 | 0 rows (the matched logs hold no records)",
            "windows11_arm_powershell7_known_20261206": "Windows 11 build 26200 (ARM64), PowerShell 7.6.10 | 8 rows",
        },
    },
    "powershellConsoleEvents": {
        "name": "PowerShell Console Start-up Events",
        "description": "PowerShell console start-up events (40961, 40962) and IPC listening thread "
                       "events (53504) from the Windows PowerShell and PowerShell 7 Operational logs, with the process ID "
                       "and account SID each record stores.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-09-23",
        "last_update_date": "2026-12-06",
        "requirements": "python-evtx",
        "category": "Windows - Command Line",
        "platforms": ("Windows",),
        "notes": "Read from Microsoft-Windows-PowerShell%4Operational.evtx and PowerShellCore%4Operational.evtx, named in the "
                 "report's located-at line; only Event ID 40961, 40962 or 53504 records of each log's own provider (Microsoft-Windows-PowerShell, PowerShellCore) are read. Event is the message "
                 "PowerShell's instrumentation manifest gives each, for 53504 only as far "
                 "as 'listening thread': 40961 (0xA001) 'PowerShell console is starting "
                 "up', 40962 (0xA002) 'PowerShell console is ready for user input' and "
                 "53504 (0xD100) 'PowerShell has started an IPC listening thread on "
                 "process: %1 in AppDomain: %2' "
                 "(https://github.com/PowerShell/PowerShell/blob/0817ada8e7b95717fda4483054ee8ed0f1367ac8/src/PowerShell.Core.Instrumentation/PowerShell.Core.Instrumentation.man#L1746-L1767, "
                 "#L1091-L1102, #L5371-L5376 and #L5823-L5824; PowerShell 7's manifest, "
                 "whose event IDs and 53504 fields param1 and param2 the tested records "
                 "carry). Process ID is the process ID in the record's Execution element, "
                 "and for 53504 its param1, which equalled the Execution process ID on all "
                 "52 53504 rows on the registered images other than windows11_arm_powershell7_known_20261206, and on its 3. AppDomain is the 53504 param2 "
                 "and is blank on 40961 and 40962 rows; it held DefaultAppDomain on every "
                 "53504 row of the four public images and ou_ransomware_server2022, and on 40 of the 42 on "
                 "hexordia_mvs2025_win11. User SID is the SID in the record's "
                 "Security element and held one value on every row of af_case2_win10 and szechuan_win10. "
                 "Event Time (UTC) is the record's TimeCreated SystemTime, which "
                 "scripts/windows_evtx.py renders from the FILETIME the record stores with integer "
                 "arithmetic, counted in UTC and cut to whole microseconds, in place of python-evtx "
                 "0.8.1's conversion through a floating-point number, which can differ by microseconds ("
                 "https://github.com/williballenthin/python-evtx/blob/cab997af04b6caae68b306e5c2c40b3aa751454e/Evtx/BinaryParser.py#L105-L113). "
                 "Record ID is the record's EventRecordID. Computer is the machine name "
                 "the record stores: it held one value on every row of af_case2_win10, pc_mus_001_win11 "
                 "and szechuan_win10 and two values on lonewolf_win10. A record python-evtx "
                 "cannot render, or whose XML does not parse, is counted in the run log "
                 "and not reported; every record in these logs rendered on the registered "
                 "images. On the four public images the other records in this log were 4104 "
                 "(the PowerShell Script Blocks artifact) and 4103 (the PowerShell "
                 "Pipeline Execution Details artifact); szechuan_dc01_server2012r2, hexordia_mvs2025_win11 and "
                 "ou_ransomware_server2022 also hold other Event IDs of this provider, which are not read. Reading needs the python-evtx "
                 "package (pip install python-evtx)."
                 " PowerShellCore%4Operational.evtx, the PowerShell 7 Operational log, is read as well: PowerShell 7's manifest names its provider PowerShellCore (https://github.com/PowerShell/PowerShell/blob/16ac95d24d87c61a5d8300dae2d0619db06c555c/src/PowerShell.Core.Instrumentation/PowerShell.Core.Instrumentation.man#L36) and its channel PowerShellCore/Operational (https://github.com/PowerShell/PowerShell/blob/16ac95d24d87c61a5d8300dae2d0619db06c555c/src/PowerShell.Core.Instrumentation/PowerShell.Core.Instrumentation.man#L2272), and the Channel column holds the channel each record stores, which tells the logs apart. Only PowerShellCore records are read from it. On windows11_arm_powershell7_known_20261206 (PowerShell 7.6.10 on Windows 11: one log of 23 records from three pwsh processes, the last two started after Script Block Logging and Module Logging were set by policy under Software\\Policies\\Microsoft\\PowerShellCore, as the record kept with the capture states (the zip holds no registry hive), keys PowerShell 7 documents in https://github.com/PowerShell/PowerShell/blob/16ac95d24d87c61a5d8300dae2d0619db06c555c/src/System.Management.Automation/engine/PSConfiguration.cs#L660-L663) this artifact gave 9 rows: 40961, 53504 and 40962 once for each of the three pwsh processes, with AppDomain DefaultAppDomain on the three 53504 rows. Channel held PowerShellCore/Operational on all 9 rows. The other events of that log (4103 and 4104) are not read by this artifact; PowerShell 7's manifest defines other events for this channel, 53506 (0xD102) among them (https://github.com/PowerShell/PowerShell/blob/16ac95d24d87c61a5d8300dae2d0619db06c555c/src/PowerShell.Core.Instrumentation/PowerShell.Core.Instrumentation.man#L1115-L1126), which are not read; this log holds none.",
        "paths": ("*/Windows/System32/winevt/Logs/Microsoft-Windows-PowerShell%4Operational.evtx",
                  "*/Windows/System32/winevt/Logs/PowerShellCore%4Operational.evtx"),
        "output_types": ["standard"],
        "artifact_icon": "terminal",
        "sample_data": {
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 61 rows",
            "af_case2_win10": "Windows 10 1809 build 17763 | 56 rows",
            "lonewolf_win10": "Windows 10 Education build 16299 | 19 rows",
            "szechuan_win10": "Windows 10 2004 build 19041 | 6 rows",
            "evtx_baseline_nextron_085_win7_x86": "Windows 7 x86 (per the asset name) | 0 rows (the matched logs hold no records)",
            "evtx_baseline_nextron_085_win10_client": "Windows 10 client (per the asset name) | 18 rows",
            "evtx_baseline_nextron_085_win11_client": "Windows 11 client (per the asset name) | 24 rows",
            "evtx_baseline_nextron_085_win11_client_2023": "Windows 11 client, 2023 capture (per the asset name) | 118 rows",
            "evtx_baseline_nextron_085_win2022_0_20348_azure": "Windows Server 2022 build 20348 on Azure (per the asset name) | 22 rows",
            "evtx_baseline_nextron_085_win2022_ad": "Windows Server 2022 domain controller (per the asset name) | 6 rows",
            "evtx_baseline_nextron_085_win2022_evtx": "Windows Server 2022 (per the asset name) | 9 rows",
            "szechuan_dc01_server2012r2": "Windows Server 2012 R2 Standard Evaluation build 9600 | 10 rows",
            "hexordia_mvs2025_win11": "Windows 11 24H2 build 26100 | 112 rows",
            "ou_ransomware_server2022": "Windows Server 2022 Standard build 20348 | 857 rows",
            "alihadi_threatsim_server2019": "Windows Server 2019 Standard build 17763 | 0 rows (the matched logs hold no records)",
            "windows11_arm_powershell7_known_20261206": "Windows 11 build 26200 (ARM64), PowerShell 7.6.10 | 9 rows",
        },
    },
}


def _classic_context(text):
    """Parse a classic event's "\\tKey=Value" block; continuation lines append."""
    context = {}
    key = None
    for line in (text or '').split('\n'):
        match = _CLASSIC_LINE.match(line)
        if match:
            key = match.group(1)
            context[key] = match.group(2).rstrip('\r')
        elif key is not None and line.strip():
            context[key] += '\n' + line.rstrip('\r')
    return context


def _info_context(text):
    """Parse a 4103 ContextInfo "Key = Value" block."""
    context = {}
    for line in (text or '').split('\n'):
        match = _CONTEXT_LINE.match(line)
        if match:
            context[match.group(1)] = match.group(2).strip()
    return context


def _level(value):
    label = _LEVELS.get(value)
    return f'{value} ({label})' if label else value


def _read_operational_by_log(context, label, event_ids):
    """Read the events from each Operational log, as (log file name, records) pairs and the sources."""
    found = []
    sources = []
    for log_name, provider in ((_OPERATIONAL_LOG, _OPERATIONAL_PROVIDER), (_CORE_LOG, _CORE_PROVIDER)):
        records, log_sources = read_event_records(
            context, log_name, label, event_ids=event_ids, provider=provider)
        found.append((log_name, records))
        sources += log_sources
    return found, sources


def _read_operational(context, label, event_ids):
    """Read the events from the Windows PowerShell and the PowerShell 7 Operational logs."""
    found, sources = _read_operational_by_log(context, label, event_ids)
    return [record for _log, records in found for record in records], sources


@artifact_processor
def powershellEngineEvents(context):
    data_headers = (('Event Time (UTC)', 'datetime'), 'Event ID', 'Event', 'New State',
                    'Previous State', 'Provider Name', 'Host Application', 'Host Name',
                    'Host Version', 'Engine Version', 'Host ID', 'Runspace ID',
                    'Record ID', 'Computer')
    records, sources = read_event_records(
        context, _CLASSIC_LOG, 'PowerShell Engine and Provider Events',
        event_ids=set(_LIFECYCLE_EVENTS), provider=_CLASSIC_PROVIDER)
    data_list = []
    for record in records:
        strings = classic_strings(record.values)
        info = _classic_context(strings[2] if len(strings) > 2 else '')
        if record.event_id.startswith('4'):
            new_state = info.get('NewEngineState', '')
            previous_state = info.get('PreviousEngineState', '')
            provider_name = ''
        else:
            new_state = info.get('NewProviderState', '')
            previous_state = ''
            provider_name = info.get('ProviderName', '')
        data_list.append((
            record.time, record.event_id, _LIFECYCLE_EVENTS[record.event_id], new_state,
            previous_state, provider_name, info.get('HostApplication', ''),
            info.get('HostName', ''), info.get('HostVersion', ''),
            info.get('EngineVersion', ''), info.get('HostId', ''),
            info.get('RunspaceId', ''), record.record_id, record.computer))
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def powershellPipelineExecution(context):
    data_headers = (('Event Time (UTC)', 'datetime'), 'Event ID', 'Channel', 'Command Name',
                    'Command Type', 'Command Line', 'Script Name', 'User',
                    'Host Application', 'Details', 'Detail Part', 'Host Name',
                    'Record ID', 'Computer')
    label = 'PowerShell Pipeline Execution Details'
    classic, classic_sources = read_event_records(
        context, _CLASSIC_LOG, label, event_ids={'800'}, provider=_CLASSIC_PROVIDER)
    operational, operational_sources = _read_operational(context, label, {'4103'})
    data_list = []
    for record in classic:
        strings = classic_strings(record.values)
        info = _classic_context(strings[1] if len(strings) > 1 else '')
        sequence, total = info.get('DetailSequence', ''), info.get('DetailTotal', '')
        data_list.append((
            record.time, record.event_id, record.channel, info.get('CommandName', ''),
            info.get('CommandType', ''), info.get('CommandLine', '').strip(),
            info.get('ScriptName', ''), info.get('UserId', ''),
            info.get('HostApplication', ''),
            (strings[2] if len(strings) > 2 else '').strip(),
            f'{sequence} of {total}' if sequence and total else '',
            info.get('HostName', ''), record.record_id, record.computer))
    for record in operational:
        info = _info_context(record.get('ContextInfo'))
        data_list.append((
            record.time, record.event_id, record.channel, info.get('Command Name', ''),
            info.get('Command Type', ''), '', info.get('Script Name', ''),
            info.get('User', ''), info.get('Host Application', ''),
            record.get('Payload'), '', info.get('Host Name', ''), record.record_id,
            record.computer))
    return data_headers, data_list, '\n'.join(classic_sources + operational_sources)


@artifact_processor
def powershellScriptBlocks(context):
    data_headers = (('First Part Time (UTC)', 'datetime'), ('Last Part Time (UTC)', 'datetime'),
                    'Channel', 'Script Block ID', 'Parts', 'Level', 'Path', 'Script Block Text',
                    'User SID', 'Process ID', 'Record IDs', 'Computer')
    found, sources = _read_operational_by_log(context, 'PowerShell Script Blocks', {'4104'})
    blocks = {}
    order = []
    for log_name, records in found:
        for record in records:
            block_key = (log_name, record.get('ScriptBlockId'))
            if block_key not in blocks:
                blocks[block_key] = []
                order.append(block_key)
            blocks[block_key].append(record)
    data_list = []
    for block_key in order:
        parts = {}
        for record in blocks[block_key]:
            try:
                number = int(record.get('MessageNumber'))
            except ValueError:
                number = 0
            parts.setdefault(number, record)
        ordered = [parts[number] for number in sorted(parts)]
        block_id = block_key[1]
        first = ordered[0]
        totals = sorted({record.get('MessageTotal') for record in ordered})
        times = [record.time for record in ordered if record.time]
        data_list.append((
            min(times) if times else '', max(times) if times else '', first.channel, block_id,
            f"{len(ordered)} of {'/'.join(totals)}",
            ', '.join(sorted({_level(record.level) for record in ordered})),
            first.get('Path'),
            ''.join(record.fields.get('ScriptBlockText') or '' for record in ordered),
            first.user_sid, first.process_id,
            ', '.join(record.record_id for record in ordered), first.computer))
    return data_headers, data_list, '\n'.join(sources)


@artifact_processor
def powershellConsoleEvents(context):
    data_headers = (('Event Time (UTC)', 'datetime'), 'Event ID', 'Channel', 'Event', 'Process ID',
                    'AppDomain', 'User SID', 'Record ID', 'Computer')
    records, sources = _read_operational(
        context, 'PowerShell Console Start-up Events', set(_CONSOLE_EVENTS))
    data_list = []
    for record in records:
        process_id = record.process_id
        app_domain = ''
        if record.event_id == '53504':
            process_id = record.get('param1') or process_id
            app_domain = record.get('param2')
        data_list.append((
            record.time, record.event_id, record.channel, _CONSOLE_EVENTS[record.event_id], process_id,
            app_domain, record.user_sid, record.record_id, record.computer))
    return data_headers, data_list, '\n'.join(sources)
