"""Commands saved in the history database of Atuin, the shell history tool, for DLEAPP.

Author: @AlexisBrignoni, Claude.
"""

__artifacts_v2__ = {
    "atuinHistory": {
        "name": "Atuin Shell History",
        "description": "Commands saved by the Atuin shell history tool, with the time, working directory, exit code, "
                       "duration, host and user recorded for each.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-13",
        "last_update_date": "2026-12-13",
        "requirements": "none",
        "category": "Multi-platform - Command Line",
        "platforms": ("Windows", "macOS", "Linux"),
        "notes": "Reads the history table of Atuin's history.db, one row per record. Atuin keeps it in "
                 "~/.atuin/data, or in atuin under $XDG_DATA_HOME, usually ~/.local/share/atuin, when only that "
                 "older folder exists "
                 "(https://github.com/atuinsh/atuin/blob/fb681dc1252676e2557a5c5c8e1badad794255bf/crates/atuin-common/src/dirs.rs#L302-L315); "
                 "a database the db_path setting puts elsewhere is not read. Time (UTC) is when the command was "
                 "run and Duration (Seconds) how long it ran, both stored in nanoseconds, and Working Directory "
                 "is the folder it was run in "
                 "(https://github.com/atuinsh/atuin/blob/fb681dc1252676e2557a5c5c8e1badad794255bf/crates/atuin-client/src/history.rs#L379-L393). "
                 "Host and User is the host and user name stored with the record, separated by a colon. Atuin "
                 "can sync history between machines, so a row can come from another machine. Session ID groups "
                 "the commands of one terminal session, an imported command carrying that of the shell that ran "
                 "the import, and Source File tells the databases apart. Author is the name Atuin stored as the "
                 "author, the user name unless the program that runs the command set another. Author Kind is "
                 "User or Agent when one was stored "
                 "(https://github.com/atuinsh/atuin/blob/fb681dc1252676e2557a5c5c8e1badad794255bf/crates/atuin-client/src/history.rs#L66-L73); "
                 "that program can set it, and Atuin stores Agent itself when the author set is the name of an "
                 "agent it knows "
                 "(https://github.com/atuinsh/atuin/blob/fb681dc1252676e2557a5c5c8e1badad794255bf/crates/atuin-client/src/history/builder.rs#L86-L101). "
                 "User was not seen in the test. Shell, Author, Author Kind and Intent are blank for a database "
                 "of an older version, which has no such columns, and Author Kind and Intent are also blank on "
                 "any row where none was stored. Status is worked out by this artifact. Finished: a duration is "
                 "stored. No end recorded: the duration is -1, which Atuin stores until a command ends, so Exit "
                 "Code and Duration (Seconds) are blank; in the test the exit that closed each shell stayed this "
                 "way. Imported from another history: duration and exit code are -1 and the folder is unknown, "
                 "the values Atuin gives an imported command "
                 "(https://github.com/atuinsh/atuin/blob/fb681dc1252676e2557a5c5c8e1badad794255bf/crates/atuin-client/src/history/builder.rs#L36-L39); "
                 "an import that brings its own folder or duration does not get this status. The time of an "
                 "imported command can be made up: from a .bash_history, a command with no time stamp is placed "
                 "1 ms after the one before it, counting back from the first time stamp in the file or from the "
                 "import when there is none "
                 "(https://github.com/atuinsh/atuin/blob/fb681dc1252676e2557a5c5c8e1badad794255bf/crates/atuin-client/src/import/bash.rs#L46-L93). "
                 "Marked deleted: Deleted (UTC) is set, the time Atuin marked the record, and Command is not "
                 "what was typed. Atuin 18.4.0 writes 32 random characters over it "
                 "(https://github.com/atuinsh/atuin/blob/dc7c26a640b1a134528caa894b3339c443b917b4/crates/atuin-client/src/database.rs#L617-L631): "
                 "for a delete when the sync.records setting is false, the record being removed otherwise "
                 "(https://github.com/atuinsh/atuin/blob/dc7c26a640b1a134528caa894b3339c443b917b4/crates/atuin/src/command/client/search.rs#L236-L241), "
                 "but also for a command that failed when store_failed is false "
                 "(https://github.com/atuinsh/atuin/blob/dc7c26a640b1a134528caa894b3339c443b917b4/crates/atuin/src/command/client/history.rs#L388-L392) "
                 "and for a delete received through the older sync "
                 "(https://github.com/atuinsh/atuin/blob/dc7c26a640b1a134528caa894b3339c443b917b4/crates/atuin-client/src/sync.rs#L109-L113), "
                 "so the status alone does not show that a user deleted the command. Atuin 15.0.0 blanks the "
                 "command instead "
                 "(https://github.com/atuinsh/atuin/blob/9e3fa8b88ac3c67c5b544475b624b94895220ddd/atuin-client/src/database.rs#L516-L524), "
                 "and 18.28.0 removes the record "
                 "(https://github.com/atuinsh/atuin/blob/fb681dc1252676e2557a5c5c8e1badad794255bf/crates/atuin-client/src/database.rs#L1132-L1135). "
                 "By default Atuin does not save a command that starts with a space or that looks like it holds "
                 "a secret "
                 "(https://github.com/atuinsh/atuin/blob/fb681dc1252676e2557a5c5c8e1badad794255bf/crates/atuin-client/src/history.rs#L834-L846). "
                 "records.db beside it holds encrypted copies of the records for sync and is not read. Tested on "
                 "ubuntu2604_arm64_shellhistory_known_20261213, known commands typed into fish with Atuin "
                 "18.28.0 in one home folder and 18.4.0 in two, where the 73 rows were compared with the log of "
                 "what was typed: 68 are typed commands, each with a time within 0.03 seconds of when it was "
                 "entered, 3 are from a .bash_history that was imported, and 2 are commands deleted with "
                 "sync.records set to false. With the default setting both versions removed a deleted command "
                 "from the table. Host and User held one value on all 73 rows, because the three home folders "
                 "were used from one account. Author Kind is Agent on 4 rows: 3 entered while an agent name and "
                 "the agent kind were both set, and 1 entered while only the name was. Databases from macOS and "
                 "Windows, synced databases and other Atuin versions were not tested.",
        "paths": ("*/.atuin/data/history.db*", "*/atuin/history.db*"),
        "output_types": "standard",
        "artifact_icon": "terminal",
        "sample_data": {
            "ubuntu2604_arm64_shellhistory_known_20261213": "Ubuntu 26.04 LTS aarch64, Atuin 18.28.0 and 18.4.0 | 73 rows",
        },
    },
}

from datetime import datetime, timedelta, timezone

from scripts.ilapfuncs import (artifact_processor, does_table_exist_in_db, get_sqlite_db_records, logfunc,
                               null_absent_columns, sqlite_databases)

_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
_AUTHOR_KINDS = {1: 'User', 2: 'Agent'}

# What Atuin stores for an exit code and a duration it does not have, and for an imported command's folder.
_NOT_RECORDED = -1
_UNKNOWN_FOLDER = 'unknown'

_QUERY = '''
SELECT timestamp, deleted_at, command, cwd, exit, duration, hostname, shell, author, author_kind, intent, session
FROM history
ORDER BY timestamp, id
'''


def _time(nanoseconds):
    if nanoseconds is None:
        return ''
    try:
        return _EPOCH + timedelta(microseconds=nanoseconds // 1000)
    except OverflowError:
        return ''


def _status(record):
    if record['deleted_at'] is not None:
        return 'Marked deleted'
    if record['duration'] != _NOT_RECORDED:
        return 'Finished'
    if record['exit'] == _NOT_RECORDED and record['cwd'] == _UNKNOWN_FOLDER:
        return 'Imported from another history'
    return 'No end recorded'


def _row(record):
    no_end = record['duration'] == _NOT_RECORDED
    kind = record['author_kind']
    return (_time(record['timestamp']),
            _time(record['deleted_at']),
            record['command'],
            record['cwd'],
            '' if no_end and record['exit'] == _NOT_RECORDED else record['exit'],
            '' if no_end else round(record['duration'] / 1_000_000_000, 3),
            _status(record),
            record['hostname'],
            record['shell'] or '',
            record['author'] or '',
            '' if kind is None else _AUTHOR_KINDS.get(kind, kind),
            record['intent'] or '',
            record['session'])


@artifact_processor
def atuinHistory(context):
    data_headers = (('Time (UTC)', 'datetime'), ('Deleted (UTC)', 'datetime'), 'Command', 'Working Directory',
                    'Exit Code', 'Duration (Seconds)', 'Status', 'Host and User', 'Shell', 'Author', 'Author Kind',
                    'Intent', 'Session ID', 'Source File')
    data_list = []
    read = []
    for path in sorted(sqlite_databases(context.get_files_found())):
        relative = context.get_relative_path(path)
        if not does_table_exist_in_db(path, 'history'):
            logfunc(f'Atuin Shell History: no history table read in {relative}')
            continue
        records = get_sqlite_db_records(path, null_absent_columns(path, _QUERY))
        data_list.extend(_row(record) + (relative,) for record in records)
        if records:
            read.append(path)
    return data_headers, data_list, '\n'.join(read)
