"""Commands saved in the history files of the fish shell, for DLEAPP.

Author: @AlexisBrignoni, Claude.
"""

__artifacts_v2__ = {
    "fishHistory": {
        "name": "fish Shell History",
        "description": "Commands saved in the history files of the fish shell, with the last time fish "
                       "recorded for each and the file arguments it stored.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-13",
        "last_update_date": "2026-12-13",
        "requirements": "none",
        "category": "Multi-platform - Command Line",
        "platforms": ("macOS", "Linux"),
        "notes": "Reads each history file of the fish shell the paths match, one row per entry in file order. "
                 "fish keeps the file in its folder under $XDG_DATA_HOME, usually "
                 "~/.local/share/fish/fish_history; the fish_history variable changes the first part of the file "
                 "name, so one user can have several "
                 "(https://github.com/fish-shell/fish-shell/blob/6cf31373e9468f1a261319aceb8730e5d1c47e58/doc_src/cmds/history.rst#L106-L108). "
                 "A data folder not named fish is not read. Each entry holds the command, when, added_when if it "
                 "differs from when, and paths "
                 "(https://github.com/fish-shell/fish-shell/blob/6cf31373e9468f1a261319aceb8730e5d1c47e58/src/history/file.rs#L265-L303). "
                 "Last Added (UTC) is when and First Added (UTC) is added_when, both seconds since 1970-01-01 "
                 "UTC. First Added (UTC) is blank when the entry has no added_when: added_when is in the source "
                 "of fish 4.8.0 "
                 "(https://github.com/fish-shell/fish-shell/blob/d573dd9f79df334baf879928c3733730e1762eec/src/history/yaml_backend.rs#L141-L142) "
                 "and not in that of 4.7.1 "
                 "(https://github.com/fish-shell/fish-shell/blob/efb0223da10367031b7c887a3e40eccdf9bf7b06/src/history/yaml_backend.rs#L173). "
                 "A row is not one run of a command: fish adds an entry at each run, and when it rewrites the "
                 "file it merges entries with the same text into one, keeping the first time of the entry it "
                 "reads first and the latest time of all "
                 "(https://github.com/fish-shell/fish-shell/blob/6cf31373e9468f1a261319aceb8730e5d1c47e58/src/history/history.rs#L133-L153, "
                 "https://github.com/fish-shell/fish-shell/blob/6cf31373e9468f1a261319aceb8730e5d1c47e58/src/history/history.rs#L529-L590). "
                 "When fish imports a .bash_history it gives every imported command the time of the import and "
                 "stores nothing that says it was imported "
                 "(https://github.com/fish-shell/fish-shell/blob/6cf31373e9468f1a261319aceb8730e5d1c47e58/src/history/history.rs#L889-L913), "
                 "so a group of commands sharing one time can be commands typed earlier in bash. Files Named "
                 "lists the arguments of the command that fish found to name an existing file or folder, as "
                 "typed, one per line "
                 "(https://github.com/fish-shell/fish-shell/blob/6cf31373e9468f1a261319aceb8730e5d1c47e58/src/history/history.rs#L1270-L1335, "
                 "https://github.com/fish-shell/fish-shell/blob/6cf31373e9468f1a261319aceb8730e5d1c47e58/src/history/history.rs#L1714-L1740); "
                 "a blank value does not mean the command named none. Source File tells the users and the "
                 "history names apart. Unindented lines that do not start an entry are counted in the run log "
                 "and not reported; the test files had none. Tested on "
                 "ubuntu2604_arm64_shellhistory_known_20261213, known commands typed into fish 4.9.3 in three "
                 "home folders, where the 75 rows were compared with the log of what was typed: 72 are typed "
                 "commands, each with a time in the second it was entered, and 3 are from a .bash_history that "
                 "fish imported when it first started, all with one time, within a second of the logged start, "
                 "although one had an older time stamp in .bash_history. First Added (UTC) is filled on 1 row, a "
                 "command run three times before a rewrite of the file; its fourth run, after the rewrite, is a "
                 "row of its own. Files Named is filled on 2 rows. There is no entry for a command removed with "
                 "history delete, one typed with a leading space or one typed in a fish --private session; the "
                 "text of the removed command is still there as the argument of the history delete command. "
                 "Files from fish on macOS and from other fish versions were not tested.",
        "paths": ("*/fish/*_history",),
        "output_types": "standard",
        "artifact_icon": "terminal",
        "sample_data": {
            "ubuntu2604_arm64_shellhistory_known_20261213": "Ubuntu 26.04 LTS aarch64, fish 4.9.3 | 75 rows",
        },
    },
}

import os
import re
from collections import Counter
from datetime import datetime, timedelta, timezone

from scripts.ilapfuncs import artifact_processor, logfunc

_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
_ESCAPE = re.compile(rb'\\([\\n])')
_SECONDS = re.compile(rb'-?\d+')


def _text(value):
    """fish writes a newline as \\n and a backslash as two; undo both and read the bytes as UTF-8."""
    value = _ESCAPE.sub(lambda match: b'\n' if match.group(1) == b'n' else b'\\', value)
    return value.decode('utf-8', errors='replace')


def _time(value):
    if not _SECONDS.fullmatch(value):
        return ''
    try:
        return _EPOCH + timedelta(seconds=int(value))
    except OverflowError:
        return ''


def _indent(line):
    return len(line) - len(line.lstrip(b' '))


def _entry(lines, start):
    """(command, last added, first added, paths) of the entry whose '- cmd' line is lines[start]."""
    command = _text(lines[start].partition(b':')[2].lstrip())
    last = first = ''
    paths = []
    number, indent = start + 1, None
    while number < len(lines):
        line = lines[number]
        this_indent = _indent(line)
        indent = this_indent if indent is None else indent
        key, colon, value = line.strip(b' ').partition(b':')
        if not this_indent or this_indent != indent or not colon:
            break
        number += 1
        if key == b'when':
            last = _time(value.strip())
        elif key == b'added_when':
            first = _time(value.strip())
        elif key == b'paths':
            while number < len(lines) and _indent(lines[number]) > indent \
                    and lines[number].lstrip(b' ').startswith(b'- '):
                paths.append(_text(lines[number].lstrip(b' ')[2:]))
                number += 1
    return command, last, first, paths


def history_entries(data, counts):
    """Each entry of a fish history file, in file order."""
    lines = data.split(b'\n')
    if lines[-1]:
        counts['files whose last line has no line end'] += 1
    else:
        lines.pop()
    entries = []
    for number, line in enumerate(lines):
        if line.startswith(b'- cmd') and b':' in line:
            entries.append(_entry(lines, number))
        elif line and not line.startswith((b' ', b'%', b'---', b'...')):
            counts['lines outside an entry, not reported'] += 1
    return entries


@artifact_processor
def fishHistory(context):
    data_headers = (('Last Added (UTC)', 'datetime'), ('First Added (UTC)', 'datetime'), 'Command', 'Files Named',
                    'Source File')
    data_list = []
    read = []
    problems = Counter()
    for path in sorted(str(p) for p in context.get_files_found() if not os.path.isdir(p)):
        try:
            with open(path, 'rb') as handle:
                data = handle.read()
        except OSError:
            problems['files that could not be read'] += 1
            continue
        entries = history_entries(data, problems)
        relative = context.get_relative_path(path)
        data_list.extend((last, first, command, '\n'.join(paths), relative)
                         for command, last, first, paths in entries)
        if entries:
            read.append(path)
    if problems:
        logfunc('fish Shell History: ' + ', '.join(f'{count} {kind}' for kind, count in sorted(problems.items())))
    return data_headers, data_list, '\n'.join(read)
