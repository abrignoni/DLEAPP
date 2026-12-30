import hashlib
import json
import argparse
import getpass
import io
import os
import os.path
import pathlib
import typing
import scripts.report as report
import scripts.artifact_report as artifact_report
import traceback
import sys

import scripts.plugin_loader as plugin_loader
import leapp_functions.app.history as history

from scripts.search_files import *
from scripts.raw_image import FileSeekerRaw, cli_raw_input, input_text, logical_among, logical_refusal
from scripts.ilapfuncs import *
from scripts.html_safe import esc
from leapp_functions.app.output import validate_output_folder_available
from leapp_functions.app.platform import full_path, long_path, short_path
from leapp_functions import leapp
from leapp_functions.app import heic_check
from time import process_time, gmtime, strftime, perf_counter
from scripts.lavafuncs import *
from scripts.context import Context
from scripts.utf16_halves import HALVES
from scripts.lavafuncs import lava_json_name

# Sentinel meaning "--signal-key was given with no value", which asks for a
# prompt instead. Secrets are gathered here, before processing starts, never
# from inside an artifact: artifacts run in a loop and, under the GUI, off the
# main thread, so a prompt there would stall the run or deadlock the interface.
PROMPT_FOR_SECRET = object()


# A DLEAPP profile file is JSON naming the artifacts to run. Releases up to
# v2026.4.1 saved it with RLEAPP's extension, so those files still load. What
# makes a file a DLEAPP profile is its "leapp": "dleapp" value, not its name.
PROFILE_EXTENSION = leapp.profile_extension
LEGACY_PROFILE_EXTENSIONS = ('.rlprofile',)
# File dialog patterns for opening a profile: the current extension and the old one.
PROFILE_OPEN_PATTERNS = tuple('*' + extension for extension in
                              (PROFILE_EXTENSION,) + LEGACY_PROFILE_EXTENSIONS)


def profile_file_name(name):
    '''Return name with the DLEAPP profile extension, adding it only if missing.'''
    if name.lower().endswith(PROFILE_EXTENSION):
        return name
    return name + PROFILE_EXTENSION


def write_profile(filename, plugins):
    '''Save the names of the artifacts to run as a DLEAPP profile file.'''
    with open(filename, 'wt', encoding='utf-8') as profile_file:
        json.dump({'leapp': leapp.name.lower(), 'format_version': 1, 'plugins': list(plugins)},
                  profile_file)


def read_profile(filename):
    '''Read a DLEAPP profile file.

    Returns (set of artifact names, None) for a DLEAPP profile, or
    (None, error message) for anything else, whatever the file is called.
    '''
    with open(filename, 'rt', encoding='utf-8') as profile_file:
        try:
            profile = json.load(profile_file)
        except ValueError:
            return None, 'File was not a valid profile file: invalid format'
    if not isinstance(profile, dict):
        return None, 'File was not a valid profile file: invalid format'
    if profile.get('leapp') != leapp.name.lower() or profile.get('format_version') != 1:
        return None, 'File was not a valid profile file: incorrect LEAPP or version'
    return set(profile.get('plugins', [])), None


# How many of the slowest artifacts to list at the end of a run. Enough to show a
# pattern, short enough that nobody has to scroll past it.
SLOWEST_ARTIFACTS_TO_REPORT = 10


def resolve_supplied_secret(value, label, read_limit=None):
    '''Turn a --<app>-key argument into the secret itself.

    The argument may be the secret, the path to a file holding it, or the
    sentinel asking for an interactive prompt. Reading from a file, or being
    prompted, keeps the secret out of shell history and the process list.
    A file is read up to 4096 characters, or, given read_limit, up to that many, and a
    longer one is refused rather than cut.
    '''
    if value is None:
        return None
    if value is PROMPT_FOR_SECRET:
        if sys.stdin is None or not sys.stdin.isatty():
            raise argparse.ArgumentError(
                None, f'{label} was given with no value, but this is not an interactive '
                      'terminal so there is nothing to prompt. Pass the value or a file path.')
        entered = getpass.getpass(f'{label} (input hidden): ').strip()
        if not entered:
            raise argparse.ArgumentError(None, f'No {label} was entered.')
        return entered
    if os.path.isfile(value):
        with open(value, 'r', encoding='utf-8', errors='replace') as secret_file:
            contents = secret_file.read(4096 if read_limit is None else read_limit + 1)
        if read_limit is not None and len(contents) > read_limit:
            raise argparse.ArgumentError(
                None, f'The file given for {label} holds more than {read_limit} characters: '
                      f'{value}')
        contents = contents.strip()
        if not contents:
            raise argparse.ArgumentError(None, f'The file given for {label} is empty: {value}')
        return contents
    return value.strip()


# The secrets an examiner may give, by the name artifacts ask Context for: the option of the
# command line that gives each one, and the name messages and the run log give it.
APP_SECRETS = {
    'signal': ('signal_key', 'Signal key'),
    'threema': ('threema_key', 'Threema key'),
    'threema_password': ('threema_password', 'Threema password'),
    'windows_user_password': ('windows_user_password', 'Windows user password'),
    'exodus_password': ('exodus_password', 'Exodus password'),
}


# The secrets that may be given more than once, one per line of the value or of the file
# it names, or by repeating the option. A computer can have several accounts to open. The
# artifacts get a tuple of them, in the order given, without repeats.
MULTI_VALUE_SECRETS = frozenset({'signal', 'threema', 'threema_password', 'windows_user_password',
                                 'exodus_password'})
# The most read from a file of several secrets, one per line.
MULTI_VALUE_READ_LIMIT = 65536


def resolve_multi_value_secret(value, label):
    '''The secrets a multi-value option was given, as a tuple, or None.

    value is one item or a list of them (a repeated command line option). Each item is a
    secret, the path of a file holding them, or the sentinel asking for a prompt. Each line
    is one secret: spaces around it and empty lines are dropped, and a repeat is kept once.
    Lines end in LF or CRLF only, so a secret holding another line or paragraph separator
    stays whole.
    '''
    if value is None:
        return None
    items = value if isinstance(value, (list, tuple)) else [value]
    secrets = []
    for item in items:
        resolved = resolve_supplied_secret(item, label, read_limit=MULTI_VALUE_READ_LIMIT)
        for line in (resolved or '').split('\n'):
            line = line.strip()
            if line and line not in secrets:
                secrets.append(line)
    return tuple(secrets) or None


def set_app_secrets(values):
    '''Give the artifacts the secrets of this run, the CLI's and the window's alike.

    values maps a name of APP_SECRETS to what was given for it: the secret, the path of a
    file holding it, or None; for a name of MULTI_VALUE_SECRETS also a list of those. A
    secret left out is cleared. Raises argparse.ArgumentError, as resolve_supplied_secret
    does.
    '''
    for name, (_option, label) in APP_SECRETS.items():
        if name in MULTI_VALUE_SECRETS:
            secret = resolve_multi_value_secret(values.get(name), label)
        else:
            secret = resolve_supplied_secret(values.get(name), label)
        Context.set_app_secret(name, secret)
    # A database decrypted in one run is not reused in the next: its secrets, key files or
    # key storage may have changed in between.
    from scripts import signal_desktop, threema_desktop  # pylint: disable=import-outside-toplevel
    signal_desktop.clear_decrypted_copies()
    threema_desktop.clear_decrypted_copies()


def check_supplied_secret(text):
    '''Raise ValueError when the run would refuse text: a path to an empty file.

    The window's check of a secret ("check" in data/leapp_config.json). Its message never
    holds the text, which may be the secret.
    '''
    try:
        resolve_supplied_secret(text, 'The secret')
    except argparse.ArgumentError as error:
        raise ValueError('the file it names is empty.') from error


def log_supplied_secrets():
    '''Write the secrets given for this run in the run log, as iLEAPP writes a backup's
    password. A list is written whole, so the log records every secret tried, not which
    one opened the data.'''
    for name, (_option, label) in APP_SECRETS.items():
        value = Context.get_app_secret(name)
        if isinstance(value, tuple) and len(value) == 1:
            logfunc(f'{label}: {value[0]}')
        elif isinstance(value, tuple):
            for number, secret in enumerate(value, start=1):
                logfunc(f'{label} {number} of {len(value)}: {secret}')
        elif value:
            logfunc(f'{label}: {value}')


def validate_args(args):
    if args.artifact_paths or args.create_profile_casedata:
        return  # Skip further validation if --artifact_paths is used

    # Ensure other arguments are provided
    mandatory_args = ['input_path', 'output_path', 't']
    for arg in mandatory_args:
        value = getattr(args, arg)
        if value is None:
            raise argparse.ArgumentError(None, f'No {arg.upper()} provided. Run the program again.')

    # Check existence of paths
    if not os.path.exists(args.input_path):
        raise argparse.ArgumentError(None, f'INPUT path \'{args.input_path}\' does not exist! Run the program again.')
    # Several images are read together only as a raw image set (the members of a RAID set)
    more_paths = getattr(args, 'input_paths', [args.input_path])[1:]
    if more_paths and args.t != 'raw':
        raise argparse.ArgumentError(None, 'Several INPUT paths are read together only with -t raw, as '
                                           'the member images of a RAID set. Run the program again.')
    for more_path in more_paths:
        if not os.path.exists(more_path):
            raise argparse.ArgumentError(None, f'INPUT path \'{more_path}\' does not exist! Run the program again.')
    logical = logical_among(getattr(args, 'input_paths', [args.input_path]))
    if logical is not None:
        raise argparse.ArgumentError(None, logical_refusal(logical))

    if not os.path.exists(args.output_path):
        raise argparse.ArgumentError(None, f'OUTPUT path \'{args.output_path}\' does not exist! Run the program again.')
    if not os.path.isdir(os.path.abspath(args.output_path)):
        raise argparse.ArgumentError(None, f'OUTPUT path \'{args.output_path}\' must be a directory! Run the program again.')

    # Validate new folder name for output path
    output_folder_valid, output_folder_error = validate_output_folder_available(
        os.path.abspath(args.output_path), args.custom_output_folder)
    if not output_folder_valid:
        raise argparse.ArgumentError(None, output_folder_error)

    # Validate input_path based on type
    abs_input_path = full_path(args.input_path)
    if args.t == 'fs': # Filesystem input type
        # Check if input path is a directory
        if not os.path.isdir(abs_input_path):
            raise argparse.ArgumentError(None, f'INPUT path \'{args.input_path}\' is not a directory. Type "fs" requires '
                                               f'a directory input. Run the program again.')
        # Check if directory is empty
        if not os.listdir(abs_input_path):
            raise argparse.ArgumentError(None, f'Input directory \'{args.input_path}\' is empty. Run the program again.')
    elif args.t == 'file': # Single file input type
        if not os.path.isfile(abs_input_path):
            raise argparse.ArgumentError(None, f'INPUT path \'{args.input_path}\' is not a file. Type "file" requires a '
                                               f'single file input. Run the program again.')

    if args.load_case_data and not os.path.exists(args.load_case_data):
        raise argparse.ArgumentError(None, 'LEAPP Case Data file not found! Run the program again.')

    if args.load_profile and not os.path.exists(args.load_profile):
        raise argparse.ArgumentError(
            None, f'{leapp.name} Profile file not found! Run the program again.')


def create_profile(plugins, path):
    available_modules = [(module_data.category, module_data.name) for module_data in plugins]
    available_modules.sort()
    modules_in_profile = {}

    user_choice = ''
    print(f'--- {leapp.name} Profile file creation ---\n')
    instructions = 'You can type:\n'
    instructions += '   - \'a\' to add or remove modules in the profile file\n'
    instructions += '   - \'l\' to display the list of all available modules with their number\n'
    instructions += '   - \'p\' to display the modules added into the profile file\n'
    instructions += '   - \'q\' to quit and save\n'
    while not user_choice:
        print(instructions)
        user_choice = input('Please enter your choice: ').lower()
        print()
        if user_choice == "l":
            print('Available modules:')
            for number, available_module in enumerate(available_modules):
                print(number + 1, available_module)
            print()
            user_choice = ''
        elif user_choice == "p":
            if modules_in_profile:
                for number, module in modules_in_profile.items():
                    print(number, module)
                print()
            else:
                print('No module added to the profile file\n')
            user_choice = ''
        elif user_choice == 'a':
            modules_numbers = input('Enter the numbers of modules, seperated by a comma, to add or remove in the profile file: ')
            modules_numbers = modules_numbers.split(',')
            modules_numbers = [module_number.strip() for module_number in modules_numbers]
            for module_number in modules_numbers:
                if module_number.isdigit():
                    module_number = int(module_number)
                    if module_number > 0 and module_number <= len(available_modules):
                        if module_number not in modules_in_profile:
                            module_to_add = available_modules[module_number - 1]
                            modules_in_profile[module_number] = module_to_add
                            print(f'module number {module_number} {module_to_add} was added')
                        else:
                            module_to_remove = modules_in_profile[module_number]
                            print(f'module number {module_number} {module_to_remove} was removed')
                            del modules_in_profile[module_number]
                    else:
                        print('Please enter the number of a module!!!\n')
            print()
            user_choice = ''
        elif user_choice == "q":
            if modules_in_profile:
                modules = [module_info[1] for module_info in modules_in_profile.values()]
                profile_filename = ''
                while not profile_filename:
                    profile_filename = input('Enter the name of the profile: ')
                filename = os.path.join(path, profile_file_name(profile_filename))
                write_profile(filename, modules)
                print('\nProfile saved:', filename)
                print()
            else:
                print('No module added. The profile file was not created.\n')
                print()
            return
        else:
            print('Please enter a valid choice!!!\n')
            user_choice = ''

def create_casedata(path):
    case_data_values = {}
    print('--- LEAPP Case Data file creation ---\n')
    print('Enter the following information:')
    case_data_values['Case Number'] = input("Case Number: ")
    case_data_values['Agency'] = input("Agency: ")
    case_data_values['Examiner'] = input("Examiner : ")
    print()
    case_data_filename = ''
    while not case_data_filename:
        case_data_filename = input('Enter the name of the Case Data file: ')
    case_data_filename += leapp.casedata_extension
    filename = os.path.join(path, case_data_filename)
    with open(filename, "wt", encoding="utf-8") as case_data_file:
        json.dump({"leapp": "case_data", "case_data_values": case_data_values}, case_data_file)
    print('\nCase Data file saved:', filename)
    print()
    return

def profile_plugins_not_found(profile_plugins, available_plugins):
    """Names a profile lists that match no available artifact, sorted.

    Profiles select artifacts by exact name. A name that was later changed, even only in
    case, selected nothing and said nothing, so a profile could run fewer artifacts than it
    lists without the examiner knowing.
    """
    available = {plugin.name for plugin in available_plugins}
    return sorted(name for name in profile_plugins if name not in available)


def main():
    parser = argparse.ArgumentParser(
        description=f'{leapp.name} v{leapp.version}: {leapp.description}.')
    parser.add_argument('-t', choices=['fs', 'tar', 'zip', 'gz', 'file', 'raw'], required=False, action="store",
                        help=("Specify the input type. "
                              "'fs' for a folder containing extracted files with normal paths and names, "
                              "'tar', 'zip', or 'gz' for compressed packages containing files with normal names, "
                              "'raw' for a disk image (.img, .dd, .bin, or any numbered .001 segment of a split "
                              "set) or an acquisition (EnCase/EWF .E01, SMART .s01, EWF2 .Ex01, AFF .aff, AFM "
                              ".afm, or any .aff in an AFD folder, AFF4 .aff4, an Apple .dmg, with any "
                              ".dmgpart files beside it, .sparseimage, or .sparsebundle folder, or a virtual "
                              "machine disk, .vhd, .vhdx, .vmdk or .qcow2), read in "
                              "place without mounting (logical evidence, an EnCase .L01 or .Lx01 or FTK Imager "
                              ".ad1, is read as the files it holds): its "
                              "NTFS, FAT32, FAT16, FAT12, exFAT, ext2/3/4, F2FS, HFS+, APFS, QNX6, QNX4, "
                              "ETFS, EFS, SquashFS, JFFS2, UBI/UBIFS, YAFFS and QNX IFS volumes "
                              "are searched directly, "
                              "'file' for a single file input."))
    parser.add_argument('-o', '--output_path', required=False, action="store",
                        help='Path to base output folder (this must exist)')
    parser.add_argument('-i', '--input_path', required=False, action="store", nargs='+',
                        help='Path to input file/folder. With -t raw, several disk images can be given, '
                             'the member images of a RAID set (Linux md, or LVM2 across disks), and they '
                             'are read together')
    parser.add_argument('--no-find-members', dest='no_find_members', required=False, action='store_true',
                        help='With -t raw and one image that holds a RAID member: read only that image. '
                             'Without this, the other members are looked for in its folder, by what each '
                             'file records about itself, listed with what was left out and why, and read '
                             'with it')
    parser.add_argument('--image_password_file', required=False, action="store",
                        help='For an encrypted image (-t raw; an Apple disk image, an encrypted '
                             'AFF or an FTK Imager AD-encrypted set), or a BitLocker, encrypted '
                             'APFS or LUKS volume in an image: read its password (for BitLocker, a '
                             'password or recovery password; for APFS, a password or personal '
                             'recovery key; for LUKS, a passphrase) from the first line of this '
                             'file')
    parser.add_argument('--image_password_env', required=False, action="store",
                        help='For an encrypted image, or a BitLocker, encrypted APFS or LUKS '
                             'volume in one (-t raw): take its password from this environment '
                             'variable. Without either, it is asked for at a terminal')
    parser.add_argument('--image_private_key', required=False, action="store",
                        help='For an image sealed to a certificate (-t raw; an Apple disk image, '
                             'an AFF or an FTK Imager AD-encrypted set): the certificate\'s RSA '
                             'private key file, unencrypted, as PEM or DER')
    parser.add_argument('--bitlocker_key', required=False, action="append", default=[],
                        help='For a BitLocker volume in an image (-t raw): its startup key '
                             '(.BEK) file. Repeatable')
    parser.add_argument('-w', '--wrap_text', required=False, action="store_false", default=True,
                        help='Do not wrap text for output of data files')
    parser.add_argument('-m', '--load_profile', required=False, action="store",
                        help=(f"Path to {leapp.name} Profile file ({leapp.profile_extension}, or "
                              f"{', '.join(LEGACY_PROFILE_EXTENSIONS)} from earlier releases)."))
    parser.add_argument('-d', '--load_case_data', required=False, action="store",
                        help=f"Path to LEAPP Case Data file ({leapp.casedata_extension}).")
    parser.add_argument('-c', '--create_profile_casedata', required=False, action="store",
                        help=(f"Generate a {leapp.name} Profile file ({leapp.profile_extension}) or "
                              f"LEAPP Case Data file ({leapp.casedata_extension}) into the specified path. "
                              "This argument is meant to be used alone, without any other arguments."))
    parser.add_argument('-p', '--artifact_paths', required=False, action="store_true",
                        help=("Generate a text file list of artifact paths. "
                              "This argument is meant to be used alone, without any other arguments."))
    parser.add_argument('--custom_output_folder', required=False, action="store", help="Custom name for the output folder")
    parser.add_argument('--html_row_limit', required=False, action="store", type=int,
                        default=artifact_report.HTML_TABLE_ROW_LIMIT,
                        help="Rows above which an artifact's table is left off its HTML page, which then points at "
                             "the LAVA database and the TSV export instead (default %(default)s). 0 writes every table.")
    parser.add_argument('--hash', required=False, action='store_true',
                        help="Hash each staged file (SHA-256) after it is staged and before any "
                             "artifact opens it, and record the times its archive or image records "
                             "for it (UTC; a zip member's DOS date and time and a FAT or exFAT "
                             "entry's times are kept as text with no zone, and exFAT's UTC offsets "
                             "as stored, not applied) and where they came from, into LAVA's "
                             "_file_path_list and "
                             "'_TSV Exports/_Staged files SHA-256.tsv'. A folder or single-file input "
                             "records no times. Off by default; links and folders are recorded by "
                             "kind without a digest.")
    parser.add_argument('--custom_artifacts_path', required=False, action="store", help="Additional path to load artifacts from (e.g., scripts/alternate_artifacts)")
    parser.add_argument('--version', action='version', version=f'{leapp.name} {leapp.version}')
    parser.add_argument('--signal-key', dest='signal_key', required=False, nargs='?',
                        action='append', const=PROMPT_FOR_SECRET, default=None, metavar='VALUE_OR_FILE',
                        help=("Credential for a current Signal Desktop profile, needed because "
                              "Signal encrypts its database and attachments (older profiles store "
                              "the key in the clear and need nothing). Accepts the 'Signal Safe "
                              "Storage' password from the macOS login Keychain, the libsecret or "
                              "kwallet secret Signal stored on Linux, the 64 character "
                              "database key itself (the only option for a Windows profile, whose "
                              "key DLEAPP does not unwrap), or the path to a file holding either. A macOS "
                              "account login password will not work. For several profiles, repeat "
                              "the flag or put one value per line in the file; each is tried on "
                              "every Signal profile found in the extraction. Give the flag with no "
                              "value to be prompted without the secret reaching your shell history."))
    parser.add_argument('--threema-password', dest='threema_password', required=False, nargs='?',
                        action='append', const=PROMPT_FOR_SECRET, default=None, metavar='VALUE_OR_FILE',
                        help=("Local password for a Threema Desktop profile. DLEAPP runs the "
                              "Argon2id key derivation from keystorage.bin to recover the database "
                              "key. Accepts the password itself or a path to a file holding it. "
                              "For several profiles, repeat the flag or put one password per line "
                              "in the file; each is tried on every Threema profile found. "
                              "Give the flag with no value to be prompted without it reaching your "
                              "shell history. Needs the argon2-cffi and PyNaCl packages."))
    parser.add_argument('--threema-key', dest='threema_key', required=False, nargs='?',
                        action='append', const=PROMPT_FOR_SECRET, default=None, metavar='VALUE_OR_FILE',
                        help=("The 64 character hexadecimal SQLCipher database key for Threema "
                              "Desktop, for when it was recovered by other means. Accepts the key "
                              "itself or a path to a file holding it, repeated or one per line for "
                              "several profiles. Prefer --threema-password. "
                              "An already-decrypted threema.sqlite needs neither."))
    parser.add_argument('--windows-user-password', dest='windows_user_password', required=False,
                        action='append', nargs='?', const=PROMPT_FOR_SECRET, default=None,
                        metavar='VALUE_OR_FILE',
                        help=("Cleartext password of a Windows user account, used to recover that "
                              "account's DPAPI master keys, which artifacts that read "
                              "DPAPI-protected data need. Accepts the password itself or a path "
                              "to a file holding it. "
                              "For several accounts, repeat the flag or put one password per line "
                              "in the file; each password is tried on the master keys of every "
                              "account found in the extraction. Give the flag with no value to be "
                              "prompted without it reaching your shell history."))
    parser.add_argument('--exodus-password', dest='exodus_password', required=False,
                        nargs='?', action='append', const=PROMPT_FOR_SECRET, default=None, metavar='VALUE_OR_FILE',
                        help=("Password for an Exodus desktop wallet, tried as the passphrase for "
                              "seed.seco. A wallet that kept its "
                              "auto-generated passphrase needs nothing. Accepts the password itself "
                              "or a path to a file holding it. For several wallets, repeat the flag "
                              "or put one password per line in the file; each is tried on every "
                              "wallet found. Give the flag with no value to be "
                              "prompted without it reaching your shell history."))


    # Check if no arguments were provided
    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit()

    args = parser.parse_args()
    # -i takes one path, or with -t raw the several images of a RAID set
    args.input_paths = [full_path(path) for path in args.input_path or []]
    args.input_path = args.input_paths[0] if args.input_paths else None
    if args.html_row_limit < 0:
        parser.error('--html_row_limit must be 0 or a positive number of rows')
    artifact_report.set_html_row_limit(args.html_row_limit)

    available_plugins = []
    loader_paths = [plugin_loader.PLUGINPATH]
    if args.custom_artifacts_path:
        loader_paths.append(pathlib.Path(args.custom_artifacts_path))
    loader = plugin_loader.PluginLoader(plugin_paths=loader_paths)
    for plugin in sorted(loader.plugins, key=lambda p: p.category):
        if (plugin.module_name == 'iTunesBackupInfo'
                or plugin.name == 'last_build'
                or plugin.module_name == 'logarchive' and plugin.name != 'logarchive'):
            continue
        else:
            available_plugins.append(plugin)
    selected_plugins = available_plugins.copy()
    profile_filename = None
    casedata = {}

    extracttype = args.t

    try:
        validate_args(args)
    except argparse.ArgumentError as e:
        parser.error(str(e))

    if args.artifact_paths:
        print('Artifact path list generation started.')
        print('')
        path_list = set()
        for plugin in loader.plugins:
            if plugin.module_name == 'logarchive':
                continue
            if isinstance(plugin.search, tuple):
                for x in plugin.search:
                    path_list.add(x)
            elif isinstance(plugin.search, str):
                path_list.add(plugin.search)
            else:
                continue
        with open('path_list.txt', 'w') as paths:
            for path in sorted(path_list):
                paths.write(f'{path}\n')
                print(path)
        print('')
        print('Artifact path list generation completed')
        return

    if args.create_profile_casedata:
        if os.path.isdir(args.create_profile_casedata):
            create_choice = ''
            print('-' * 55)
            print(f'Welcome to {leapp.name} Profile or Case Data file creation\n')
            instructions = 'You can type:\n'
            instructions += (f"   - '1' to create a {leapp.name} Profile file "
                             f"({leapp.profile_extension})\n")
            instructions += (f"   - '2' to create a LEAPP Case Data file "
                             f"({leapp.casedata_extension})\n")
            instructions += '   - \'q\' to quit\n'
            while not create_choice:
                print(instructions)
                create_choice = input('Please enter your choice: ').lower()
                print()
                if create_choice == '1':
                    create_profile(available_plugins, args.create_profile_casedata)
                    create_choice = ''
                elif create_choice == '2':
                    create_casedata(args.create_profile_casedata)
                    create_choice = ''
                elif create_choice == 'q':
                    return
                else:
                    print('Please enter a valid choice!!!\n')
                    create_choice = ''
        else:
            print(f'OUTPUT folder for storing {leapp.name} Profile file does not exist!\n'
                  'Run the program again.')
            sys.exit(1)

    if args.load_case_data:
        case_data_filename = args.load_case_data
        case_data_load_error = None
        with open(case_data_filename, "rt", encoding="utf-8") as case_data_file:
            try:
                case_data = json.load(case_data_file)
            except:
                case_data_load_error = "File was not a valid case data file: invalid format"
                print(case_data_load_error)
                sys.exit(1)

        if not case_data_load_error:
            if isinstance(case_data, dict):
                if case_data.get("leapp") != "case_data":
                    case_data_load_error = "File was not a valid case data file"
                    print(case_data_load_error)
                    sys.exit(1)
                else:
                    print(f'Case Data loaded: {case_data_filename}')
                    casedata = case_data.get('case_data_values', {})
            else:
                case_data_load_error = "File was not a valid case data file: invalid format"
                print(case_data_load_error)
                sys.exit(1)

    if args.load_profile:
        profile_filename = args.load_profile
        profile_plugins, profile_load_error = read_profile(profile_filename)
        if profile_load_error:
            print(profile_load_error)
            sys.exit(1)
        selected_plugins = [selected_plugin for selected_plugin in available_plugins
                            if selected_plugin.name in profile_plugins]
        unknown = profile_plugins_not_found(profile_plugins, available_plugins)
        if unknown:
            print(f"Warning: the profile names {len(unknown)} artifact(s) this version "
                  f"does not have, which will not run: {', '.join(unknown)}")

    input_path = args.input_path
    wrap_text = args.wrap_text
    output_path = os.path.abspath(args.output_path)
    custom_output_folder = args.custom_output_folder

    # Gather any application secrets now, while the terminal is still ours
    try:
        set_app_secrets({name: getattr(args, option)
                         for name, (option, _label) in APP_SECRETS.items()})
    except argparse.ArgumentError as secret_error:
        print(secret_error)
        sys.exit(1)

    # File system extractions contain paths > 260 char, which causes problems
    # This fixes the problem by prefixing \\?\ (\\?\UNC\ for a share) on each windows path.
    if is_platform_windows():
        if extracttype == 'fs':
            input_path = long_path(input_path)
        output_path = long_path(output_path)

    # An encrypted image opens only with what locked it, and a BitLocker, APFS or LUKS
    # volume in an image with its own key: from a file, an environment variable or the options
    # naming key files, or asked for at a terminal, and checked before the run.
    # One image that holds a RAID member has the other members looked for beside it,
    # unless --no-find-members, and what was found and left out is printed first.
    image_password = None
    found_members = None
    if extracttype == 'raw':
        try:
            raw_input = cli_raw_input(args.input_paths, args.image_password_file,
                                      args.image_password_env, args.image_private_key,
                                      args.bitlocker_key, look_beside=not args.no_find_members)
        except ValueError as exc:
            print(exc)
            sys.exit(1)
        image_password = raw_input.keys
        input_path = raw_input.input_path
        # what was found beside the image given, and any image given twice
        found_members = raw_input

    heic_check.start(heic_check.print_steps)

    out_params = OutputParameters(output_path, custom_output_folder)
    Context.set_output_params(out_params)

    initialize_lava(input_text(input_path, found_members),
                    out_params.output_folder_base, extracttype, profile_filename, casedata)

    # Record history if enabled
    if isinstance(input_path, list):
        history.record_input_set(input_path, getattr(found_members, 'found', found_members))
    else:
        history.record_input_path(input_path)
    history.record_output_path(output_path)

    crunch_successful = crunch_artifacts(selected_plugins, extracttype, input_path, out_params, wrap_text, loader, casedata, profile_filename,
        image_password=image_password, found_members=found_members, hash_files=args.hash)

    lava_finalize_output(out_params.output_folder_base)
    if crunch_successful:
        # _lava_data.lava exists only after finalize; recording earlier is a no-op.
        lava_project_path = os.path.join(out_params.output_folder_base, lava_json_name)
        history.record_recent_run(leapp.name.lower(), leapp.version, lava_project_path)
    else:
        sys.exit(1)

def staged_file_record(seeker, staged, file_info, hash_files):
    """(SHA-256 or None, kind) for one staged path, as _file_path_list records it.

    Only the kinds whose staged copy holds what the evidence holds under that name
    are hashed (HASHED_KINDS); a link or a folder is recorded by kind alone. A file a
    raw image read with zeros where its acquisition's data ran out is hashed and its
    kind says so, so the digest is not read as the evidence's."""
    base = getattr(file_info, 'kind', 'file')
    kind = base
    if staged in getattr(seeker, 'padded_files', {}):
        kind += "; read with zeros where the acquisition's data ran out"
    if not hash_files or base not in HASHED_KINDS:
        return None, kind
    if getattr(file_info, 'sha256', None) is None:
        digest = hashlib.sha256()
        try:
            with open(staged, 'rb') as handle:
                for chunk in iter(lambda: handle.read(1 << 20), b''):
                    digest.update(chunk)
        except OSError as ex:
            logfunc(f'Could not hash {file_info.source_path}: {ex}')
            return None, kind
        file_info.sha256 = digest.hexdigest()
    return file_info.sha256, kind


class FilesFoundLog:
    """Records what each search staged, for the artifact it was made for: in ProcessedFilesLog,
    in LAVA's file list and, when files are hashed, in the list of hashes.

    An artifact can also search for files itself while it runs. follow_artifact_searches()
    has those recorded as they are staged, before the artifact gets them to open. Only the
    ones that find something are: an artifact may look for many names and expect few."""

    def __init__(self, seeker, log, hashes, hash_files):
        self.seeker = seeker
        self.search = seeker.search
        self.log = log
        self.hashes = hashes
        self.hash_files = hash_files
        self.hash_counts = {}
        self.plugin = None              # the artifact running; None records no search
        self.pattern_id = 0
        self.recorded = {}              # id: FileInfo, kept so that no id is used twice
        self.listed = {}                # {pattern: paths listed} of the artifact running

    def follow_artifact_searches(self):
        self.seeker.search = self._artifact_search

    def artifact_starts(self, plugin):
        self.plugin = plugin
        self.listed = {}

    def artifacts_done(self):
        self.plugin = None

    def _artifact_search(self, filepattern, *args, **kwargs):
        found = self.search(filepattern, *args, **kwargs)
        if found and self.plugin is not None:
            # one path with return_on_first_hit, or else a list of them
            paths = [found] if isinstance(found, str) else found
            listed = self.listed.setdefault(filepattern, set())
            new = [path for path in paths if path not in listed]
            if new:
                listed.update(new)
                self.add(self.plugin, filepattern, new, "found by the artifact's own search for")
        return found

    def add(self, plugin, pattern, found, how='for regex'):
        """ Records one search of an artifact and the files it found, if any. """
        self.pattern_id += 1
        lava_insert_sqlite_artifact_search_pattern(
            self.pattern_id, plugin.module_name, plugin.name, pattern)
        if not found:
            self.log.write(f'<ul><li>No file found for regex <i>{esc(pattern)}</i></li></ul>')
            return
        self.log.write(f'<ul><li>{len(found)} {"files" if len(found) > 1 else "file"} {how} '
                       f'<i>{esc(pattern)}</i> located at:')
        for path in found:
            # Strip \\?\ only for log display; file_infos is keyed with the
            # original long-path form on Windows.
            display_path = short_path(path)
            self.log.write(f'<ul><li>{esc(Context.get_relative_path(display_path))}</li></ul>')
            file_info = self.seeker.file_infos.get(path)
            if file_info:
                self._add_file(path, file_info)
                lava_insert_sqlite_artifact_link_pattern_to_file(self.pattern_id, id(file_info))
        self.log.write('</li></ul>')

    def _add_file(self, path, file_info):
        if id(file_info) in self.recorded:
            return
        digest, kind = staged_file_record(self.seeker, path, file_info, self.hash_files)
        lava_insert_sqlite_file_path(id(file_info), file_info.source_path, digest, kind,
                                     staged_time_values(file_info) if self.hash_files else None)
        if self.hashes is not None:
            self.hashes.write(staged_files_tsv_line(file_info, kind, digest))
            self.hash_counts[digest is not None] = self.hash_counts.get(digest is not None, 0) + 1
        self.recorded[id(file_info)] = file_info


@screen_log_session
def crunch_artifacts(
        plugins: typing.Sequence[plugin_loader.PluginSpec], extracttype, input_path, out_params, wrap_text,
        loader: plugin_loader.PluginLoader, casedata, profile_filename, image_password=None,
        found_members=None, hash_files=False):
    # input_path is one path, or for -t raw the list of images read together; then
    # found_members says what was found beside the image given (a RawInput, a MemberSearch, or paths)
    start = process_time()
    start_wall = perf_counter()

    logfunc('Processing started. Please wait. This may take a few minutes...')

    logfunc('\n--------------------------------------------------------------------------------------')
    logfunc(f'{leapp.name} v{leapp.version}: {leapp.description}')
    logfunc(f'Objective: {leapp.objective}')
    logfunc('By: Alexis Brignoni | @AlexisBrignoni | abrignoni.com')
    logfunc('--------------------------------------------------------------------------------------')
    log_supplied_secrets()

    seeker = None
    try:
        if extracttype == 'fs':
            seeker = FileSeekerDir(input_path, out_params.data_folder)

        elif extracttype == 'file':
            seeker = FileSeekerFile(input_path, out_params.data_folder)

        elif extracttype in ('tar', 'gz'):
            seeker = FileSeekerTar(input_path, out_params.data_folder)

        elif extracttype == 'zip':
            seeker = FileSeekerZip(input_path, out_params.data_folder)

        elif extracttype == 'raw':
            seeker = FileSeekerRaw(input_path, out_params.data_folder, password=image_password,
                                   found=found_members)

        else:
            logfunc('Error on argument -o (input type)')
            return False
    except Exception as ex:
        logfunc('Had an exception in Seeker - see details below. Terminating Program!')
        temp_file = io.StringIO()
        traceback.print_exc(file=temp_file)
        logfunc(temp_file.getvalue())
        temp_file.close()
        return False

    try:
        # Now ready to run
        logfunc('--------------------------------------------------------------------------------------')
        logfunc('Run')
        logfunc(f'  Modules loaded: {len(loader):,}')
        if profile_filename:
            logfunc(f'  Profile: {profile_filename}')
        logfunc(f'  Artifacts to parse: {len(plugins):,}')
        # From here on it is only shown: the seeker has its own.
        input_path = short_path(input_text(input_path, found_members))
        logfunc(f'  Input: {input_path}')
        hashes = None
        if hash_files:
            # opt in (--hash): each staged file is hashed once, after it is staged and
            # before any artifact opens it, so the digest is of the bytes staged
            logfunc("Staged files are hashed (SHA-256) as they are staged, and their recorded "
                    "times kept: in LAVA's _file_path_list and _TSV Exports/_Staged files SHA-256.tsv")
            tsv_folder = os.path.join(out_params.output_folder_base, '_TSV Exports')
            os.makedirs(tsv_folder, exist_ok=True)
            hashes = open(os.path.join(tsv_folder, '_Staged files SHA-256.tsv'), 'w',
                          encoding='utf8', errors=HALVES, newline='')
            hashes.write(STAGED_FILES_TSV_HEADER)
            lava_add_file_path_columns(STAGED_TIME_SQL_COLUMNS)
        logfunc('\n--------------------------------------------------------------------------------------')

        log = open(os.path.join(out_params.output_folder_base, '_HTML', '_Script_Logs', 'ProcessedFilesLog.html'), 'w+', encoding='utf8', errors=HALVES)
        log.write(f'Extraction/Path selected: {esc(input_path)}<br><br>')
        
        # Search for the files per the arguments
        plugin_run_times = []
        stopped_note = ''
        lava_only = False
        files_log = FilesFoundLog(seeker, log, hashes, hash_files)
        files_log.follow_artifact_searches()

        for plugin_number, plugin in enumerate(plugins, start=1):
            GuiWindow.SetProgressBar(plugin_number - 1, len(plugins))
            if GuiWindow.stop_requested:
                GuiWindow.stopped = True
                not_run = plugins[plugin_number - 1:]
                stopped_note = (f'Stopped by the user: {len(not_run)} of '
                                f'{len(plugins)} artifacts were not run.')
                logfunc(f'\n{stopped_note}')
                for left in not_run:
                    lava_add_module(left.module_name, "Not run", 0, left.name)
                break
            # Timed from here, before the file search, because the search runs after the
            # "artifact started" line is printed and is itself a place a run can sit.
            plugin_start = perf_counter()
            logfunc()
            logfunc('[{}/{}] {} [{}] artifact started at {} UTC'.format(plugin_number, len(plugins),
                                                                  plugin.name, plugin.module_name,
                                                                  strftime('%H:%M:%S', gmtime())))
            output_types = plugin.artifact_info.get('output_types', '')
            if isinstance(plugin.search, list) or isinstance(plugin.search, tuple):
                search_regexes = plugin.search
            elif plugin.search is None:
                search_regexes = plugin.search
            else:
                search_regexes = [plugin.search]
            files_found = []
            found_already = set()
            log.write(f'<b>For {esc(plugin.name)} artifact</b>')
            if search_regexes is None:
                log.write(f'<ul><li>No search regexes provided for {esc(plugin.name)} artifact.')
                log.write("<ul><li><i>'_lava_artifacts.db'</i> used as source file.</li></ul></li></ul>")
                files_found = [os.path.join(out_params.output_folder_base, '_lava_artifacts.db')]
            else:
                for artifact_search_regex in search_regexes:
                    found = files_log.search(artifact_search_regex)
                    files_log.add(plugin, artifact_search_regex, found)
                    # a file two of the artifact's patterns match is handed to it once
                    files_found.extend(path for path in found if path not in found_already)
                    found_already.update(found)
            if files_found:
                if not lava_only and 'lava_only' in output_types:
                    lava_only = True
                category_folder = os.path.join(out_params.output_folder_base, '_HTML',
                                               sanitize_report_name(plugin.category, 'category'))
                if not os.path.exists(category_folder):
                    try:
                        os.makedirs(category_folder)
                    except (FileExistsError, FileNotFoundError) as ex:
                        logfunc('Error creating {} report directory at path {}'.format(plugin.name, category_folder))
                        logfunc('Error was {}'.format(str(ex)))
                        lava_add_module(plugin.module_name, "Error", len(files_found), plugin.name)
                        continue  # cannot do work
                try:
                    files_log.artifact_starts(plugin)
                    plugin.method(files_found, category_folder, seeker, wrap_text)
                    lava_commit()
                except Exception as ex:
                    logfunc('Reading {} artifact had errors!'.format(plugin.name))
                    logfunc('Error was {}'.format(str(ex)))
                    logfunc('Exception Traceback: {}'.format(traceback.format_exc()))
                    plugin_elapsed = perf_counter() - plugin_start
                    plugin_run_times.append((plugin.name, plugin_elapsed))
                    logfunc('{} [{}] artifact failed after {:.1f}s'.format(
                        plugin.name, plugin.module_name, plugin_elapsed))
                    lava_add_module(plugin.module_name, "Error", len(files_found), plugin.name)
                    lava_commit()
                    continue  # nope
                lava_add_module(plugin.module_name, "Complete", len(files_found), plugin.name)
            else:
                lava_add_module(plugin.module_name, "No files found", 0, plugin.name)
                logfunc(f"No file found")
            plugin_elapsed = perf_counter() - plugin_start
            plugin_run_times.append((plugin.name, plugin_elapsed))
            logfunc('{} [{}] artifact completed in {:.1f}s'.format(
                plugin.name, plugin.module_name, plugin_elapsed))
            log.flush()
        if not GuiWindow.stopped:
            GuiWindow.SetProgressBar(len(plugins), len(plugins))
        files_log.artifacts_done()
        log.close()
        if hashes is not None:
            hashes.close()
            logfunc(f'Staged files hashed: {files_log.hash_counts.get(True, 0):,}; recorded without a '
                    f'digest (folders, links): {files_log.hash_counts.get(False, 0):,}')

        if lava_only:
            write_lava_only_log()
        logfunc('')
        logfunc('Processes stopped.' if GuiWindow.stopped else 'Processes completed.')
        end = process_time()
        end_wall = perf_counter()
        run_time_secs =  end - start
        run_time_HMS = strftime('%H:%M:%S', gmtime(run_time_secs))
        logfunc("Processing time (CPU) = {}".format(run_time_HMS))
        run_time_secs =  end_wall - start_wall
        run_time_HMS = strftime('%H:%M:%S', gmtime(run_time_secs))
        logfunc("Run time (wall clock) = {}".format(run_time_HMS))
        GuiWindow.run_time = run_time_HMS
        GuiWindow.losses = seeker.losses

        # Filtered on the rounded value so the list holds exactly what the per-artifact
        # lines showed as 1.0s or more, with no artifact visible above the cut but missing here.
        slowest = sorted((entry for entry in plugin_run_times if round(entry[1], 1) >= 1.0),
                         key=lambda item: item[1], reverse=True)[:SLOWEST_ARTIFACTS_TO_REPORT]
        if slowest:
            logfunc('')
            logfunc('Slowest artifacts:')
            for artifact_name, elapsed in slowest:
                logfunc('  {:>8.1f}s  {}'.format(elapsed, artifact_name))

        logfunc('')
        logfunc('Report generation started.')
        # The output folder keeps the \\?\ prefix to the end of the run: on Windows its files can
        # pass 260 characters, which only the prefix opens. What is shown goes without it.
        report.generate_report(out_params.output_folder_base, run_time_secs, run_time_HMS,
                               extracttype, input_path, casedata, profile_filename, icons, lava_only,
                               stopped_note, seeker.losses)
        logfunc('Report generation Completed.')

        logfunc('')
        report_location = short_path(out_params.output_folder_base)
        logfunc(f'Report location: {report_location}')
        for loss in seeker.losses:
            logfunc(f'{loss} The lines above name them.')
        if GuiWindow.heic_in_part:
            logfunc(f'HEIC photos shown only in part: {GuiWindow.heic_in_part:,}. '
                    'The missing parts are striped.')
        if GuiWindow.heic_not_converted:
            logfunc('HEIC photos that could not be converted: '
                    f'{GuiWindow.heic_not_converted:,}. The report links the originals.')

        return True
    finally:
        # A raw image seeker holds the image open and the other seekers hold an
        # archive handle; cleanup() releases whatever the seeker holds. Nothing
        # else does, so run it on every exit path, not just the success return.
        seeker.cleanup()

if __name__ == '__main__':
    main()
