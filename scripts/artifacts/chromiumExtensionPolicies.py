"""Chromium browser extension policies in the Windows registry, for DLEAPP.

Author: @AlexisBrignoni, Claude.
"""

import json
import os

from scripts.ilapfuncs import artifact_processor, logfunc
from scripts.windows_registry import found_hives, key_written_utc, open_hive, open_key, user_from_path

__artifacts_v2__ = {
    "chromiumExtensionPolicies": {
        "name": "Chromium Extension Policies",
        "description": "Registry policy values that tell Google Chrome, Microsoft Edge, Chromium or Brave which "
                       "extensions to install without asking, allow or block, and the addresses extensions may be "
                       "installed from.",
        "author": "@AlexisBrignoni, Claude",
        "creation_date": "2026-12-22",
        "last_update_date": "2026-12-22",
        "requirements": "none (vendored regfprobe)",
        "category": "Browsers",
        "platforms": ("Windows",),
        "notes": "One row for each extension a policy item or entry names. An item of ExtensionInstallSources, and "
                 "an ExtensionSettings entry for the extensions of one update address, gives one row with the "
                 "address and no Extension ID. The rows show what the registry tells a browser to do with an "
                 "extension. Chromium Extensions shows the extension entries a profile's Preferences files hold, "
                 "and both have an Extension ID column; no tested image has rows in both. The keys are "
                 "Policies\\Google\\Chrome and Policies\\Chromium "
                 "(https://github.com/chromium/chromium/blob/94b14dcac7c61028a855a1b4221fe16b8424e31f/components/policy/tools/generate_policy_source.py#L28-L30), "
                 "Policies\\Microsoft\\Edge "
                 "(https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/ExtensionInstallForcelist, "
                 "read in December 2026) and Policies\\BraveSoftware\\Brave "
                 "(https://github.com/brave/brave-core/blob/6a81a8aed6c31978eb5af14929adaeebe7269c54/chromium_src/chrome/install_static/user_data_dir.cc#L33), "
                 "in the SOFTWARE hive (Scope Machine) and under Software in each NTUSER.DAT (Scope User, with the "
                 "folder name under Users in User). Source File is the hive's path in the extraction. It separates "
                 "the rows of two Windows installations in one image, which no tested image has. Five policies are "
                 "read. Their meanings here are from Chromium's definitions; Microsoft documents the same five "
                 "names for Edge. ExtensionInstallForcelist: installed without asking, and the user cannot "
                 "uninstall or turn it off through the browser's interface "
                 "(https://github.com/chromium/chromium/blob/94b14dcac7c61028a855a1b4221fe16b8424e31f/components/policy/resources/templates/policy_definitions/Extensions/ExtensionInstallForcelist.yaml#L5). "
                 "ExtensionInstallAllowlist: exempt from the blocklist "
                 "(https://github.com/chromium/chromium/blob/94b14dcac7c61028a855a1b4221fe16b8424e31f/components/policy/resources/templates/policy_definitions/Extensions/ExtensionInstallAllowlist.yaml#L3). "
                 "ExtensionInstallBlocklist: not allowed, where * is every extension "
                 "(https://github.com/chromium/chromium/blob/94b14dcac7c61028a855a1b4221fe16b8424e31f/components/policy/resources/templates/policy_definitions/Extensions/ExtensionInstallBlocklist.yaml#L3-L5). "
                 "ExtensionInstallSources: address patterns extensions may be installed from "
                 "(https://github.com/chromium/chromium/blob/94b14dcac7c61028a855a1b4221fe16b8424e31f/components/policy/resources/templates/policy_definitions/Extensions/ExtensionInstallSources.yaml#L3-L5). "
                 "ExtensionSettings: settings for each extension, where * is the default for the others "
                 "(https://github.com/chromium/chromium/blob/94b14dcac7c61028a855a1b4221fe16b8424e31f/components/policy/resources/templates/policy_definitions/Extensions/ExtensionSettings.yaml#L5). "
                 "Installation Mode is the installation_mode of an ExtensionSettings entry, as stored. Address is "
                 "the update address of a Forcelist item or an ExtensionSettings entry, or the pattern of an "
                 "ExtensionInstallSources item. When a Forcelist item has none, Chromium uses the Chrome Web Store "
                 "and Microsoft's page says Edge uses the Edge Add-ons website. Other Settings holds the rest of "
                 "an ExtensionSettings entry as JSON built by this artifact, or the stored data as text when it is "
                 "not the JSON expected; a trailing comma, which Chromium accepts, is not accepted here. Lists are "
                 "read from the values of the policy's key, whatever their names, or from JSON text; Chromium "
                 "ignores a value whose name is not a number, so compare Value Name. ExtensionSettings is read "
                 "from JSON text or subkeys "
                 "(https://github.com/chromium/chromium/blob/94b14dcac7c61028a855a1b4221fe16b8424e31f/components/policy/core/common/registry_dict.cc#L111-L141, "
                 "https://github.com/chromium/chromium/blob/94b14dcac7c61028a855a1b4221fe16b8424e31f/components/policy/core/common/registry_dict.cc#L353-L418). "
                 "Policy names, and installation_mode and update_url in an ExtensionSettings key, are matched "
                 "whatever their case, as Chromium does since a change of July 2026 "
                 "(https://github.com/chromium/chromium/blob/94b14dcac7c61028a855a1b4221fe16b8424e31f/components/policy/core/common/registry_dict.cc#L312-L349); "
                 "how earlier builds treat another case was not checked. Key Last Written (UTC) belongs to the "
                 "key, so it changes when any value in it is written and is not established as the time of one "
                 "value. A value shows that the policy is set. It does not show who set it, since an "
                 "administrator, a program and malware write the same values, or that the browser applied it. On "
                 "Windows, Chromium's definition says extensions from outside the Chrome Web Store are only force "
                 "installed when the computer is joined to an Active Directory domain or to Azure Active Directory "
                 "(now Entra ID), or enrolled in Chrome Enterprise Core "
                 "(https://github.com/chromium/chromium/blob/94b14dcac7c61028a855a1b4221fe16b8424e31f/components/policy/resources/templates/policy_definitions/Extensions/ExtensionInstallForcelist.yaml#L17). "
                 "windows11_arm_logon_extpolicy_known_20261222 is known data made with made-up values on a Windows "
                 "11 virtual machine that was not joined to either. Chrome 157's own policy page listed the five "
                 "machine policies and marked the Forcelist item and the ExtensionSettings entry with an address "
                 "outside the Chrome Web Store as blocked, and Edge 159's page listed its three policies. All 13 "
                 "rows match the values written, with Key Last Written (UTC) in the second logged for the last "
                 "write to each key. Chrome's page reported a conflict for ExtensionSettings, which was also set "
                 "for the user as subkeys, so applying that form was not confirmed. Chromium and Brave keys, lists "
                 "stored as JSON text, entries for several extensions or for an update address, names in another "
                 "case or that are not numbers, and damaged JSON were tested with constructed input only. The "
                 "SOFTWARE and NTUSER.DAT hives read from the other images in sample_data hold none of the five "
                 "policies. Not read: other extension policies, the Recommended subkey, policies under "
                 "WOW6432Node, policies from a cloud account or an update service, Group Policy's own Registry.pol "
                 "files, and the policy files used on macOS and Linux.",
        "paths": ('*/Windows/System32/config/SOFTWARE',
                  '*/Windows/System32/config/[Ss][Oo][Ff][Tt][Ww][Aa][Rr][Ee].[Ll][Oo][Gg][12]',
                  '*/Users/*/NTUSER.DAT',
                  '*/Users/*/[Nn][Tt][Uu][Ss][Ee][Rr].[Dd][Aa][Tt].[Ll][Oo][Gg][12]'),
        "output_types": ["standard"],
        "artifact_icon": "shield",
        "sample_data": {
            "windows11_arm_logon_extpolicy_known_20261222": "Windows 11 build 26300, Chrome 157.0.8103.51, Edge 159.0.4402.55 | 13 rows",
            "cfreds_hacking_case_winxp": "Windows XP build 2600 | 0 rows (none of the five policies in SOFTWARE; no NTUSER.DAT matched the declared paths)",
            "windows11_arm_known_20261001": "Windows 11 build 26200 | 0 rows (none of the five policies in the hives read)",
            "windows11_arm_known_20261010": "Windows 11 build 26200 | 0 rows (none of the five policies in the hives read)",
            "windows11_arm_logon_banner_known_20261104": "Windows 11 build 26200 | 0 rows (none of the five policies in SOFTWARE; the image has no NTUSER.DAT)",
            "pc_mus_001_win11": "Windows 11 22H2 build 22621 | 0 rows (none of the five policies in the hives read)",
            "af_case2_win10": "Windows 10 1809 build 17763 | 0 rows (none of the five policies in the hives read)",
            "lonewolf_win10": "Windows 10 Education build 16299 | 0 rows (none of the five policies in the hives read)",
            "szechuan_win10": "Windows 10 2004 build 19041 | 0 rows (none of the five policies in the hives read)",
            "null404_turkey_triage_ws01_build22621": "Windows build 22621 | 0 rows (none of the five policies in the hives read; one NTUSER.DAT read without its transaction log)",
            "null404_turkey_triage_dc01_server2019": "Windows Server 2019 | 0 rows (none of the five policies in the hives read)",
            "null404_turkey_triage_srv01_server2019": "Windows Server 2019 | 0 rows (none of the five policies in the hives read)",
            "null404_turkey_triage_srv02_server2019": "Windows Server 2019 | 0 rows (none of the five policies in the hives read)",
        },
    },
}

# (Browser, policy key under Software\Policies)
_BROWSERS = (
    ('Google Chrome', r'Google\Chrome'),
    ('Microsoft Edge', r'Microsoft\Edge'),
    ('Chromium', 'Chromium'),
    ('Brave', r'BraveSoftware\Brave'),
)
_LISTS = ('ExtensionInstallForcelist', 'ExtensionInstallAllowlist', 'ExtensionInstallBlocklist',
          'ExtensionInstallSources')
_SETTINGS = 'ExtensionSettings'
_FOR_ADDRESS = 'update_url:'
_NAMES = {name: name for name in ('installation_mode', 'update_url')}


def _text(data):
    return data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, default=str)


def _parsed(data, kind):
    """A policy stored as JSON text, or None when it is not JSON of that kind."""
    try:
        parsed = json.loads(data)
    except (TypeError, ValueError):
        return None
    return parsed if isinstance(parsed, kind) else None


def _list_row(policy, item):
    """(extension id, installation mode, address, other settings) for one item of a list policy."""
    item = _text(item)
    if policy == 'ExtensionInstallSources':
        return '', '', item, ''
    extension, _, address = item.partition(';')
    return extension, '', address, ''


def _settings_rows(name, settings):
    """The same for one ExtensionSettings entry: a row for each extension id its name lists. An entry can instead be
    for the extensions of one update address, and then has the address and no id."""
    ids, address = [item.strip() for item in name.split(',') if item.strip()] or [name], ''
    if name.startswith(_FOR_ADDRESS):
        ids, address = [''], name[len(_FOR_ADDRESS):]
    if not isinstance(settings, dict):
        return [(extension, '', address, _text(settings)) for extension in ids]
    rest = dict(settings)
    mode = rest.pop('installation_mode', '')
    if not address:
        address = rest.pop('update_url', '')
    return [(extension, _text(mode), _text(address), _text(rest) if rest else '') for extension in ids]


def _tree(key):
    """A key's values and subkeys as a dictionary, the way Chromium reads a policy stored as keys. It takes the names
    of settings in a key whatever their case (registry_dict.cc, linked in the notes)."""
    tree = {_NAMES.get(value.name().lower(), value.name()): value.value() for value in key.values()}
    tree.update((sub.name(), _tree(sub)) for sub in key.subkeys())
    return tree


def policy_rows(browser_key):
    """The rows for one browser's policy key: (key last written, policy, extension id, installation mode, address,
    other settings, value name, key path under the browser's)."""
    rows = []
    for value in browser_key.values():
        policy = next((name for name in _LISTS + (_SETTINGS,) if name.lower() == value.name().lower()), None)
        if policy is None:
            continue
        data = value.value()
        if policy == _SETTINGS:
            parsed = _parsed(data, dict)
            found = [row for item in parsed.items() for row in _settings_rows(*item)] if parsed is not None else None
        else:
            parsed = _parsed(data, list)
            found = [_list_row(policy, item) for item in parsed] if parsed is not None else None
        if found is None:
            logfunc(f'Chromium Extension Policies: a {policy} value is not the JSON expected and is shown as stored')
            found = [('', '', '', _text(data))]
        rows.extend((key_written_utc(browser_key), policy) + row + (value.name(), '') for row in found)
    for sub in browser_key.subkeys():
        policy = next((name for name in _LISTS + (_SETTINGS,) if name.lower() == sub.name().lower()), None)
        if policy is None:
            continue
        path = '\\' + sub.name()
        for value in sub.values():
            data = value.value()
            if policy == _SETTINGS:
                parsed = _parsed(data, dict)
                found = _settings_rows(value.name(), data if parsed is None else parsed)
            else:
                found = [_list_row(policy, data)]
            rows.extend((key_written_utc(sub), policy) + row + (value.name(), path) for row in found)
        if policy == _SETTINGS:
            rows.extend((key_written_utc(entry), policy) + row + ('', path + '\\' + entry.name())
                        for entry in sub.subkeys() for row in _settings_rows(entry.name(), _tree(entry)))
    return rows


@artifact_processor
def chromiumExtensionPolicies(context):
    data_headers = (('Key Last Written (UTC)', 'datetime'), 'Browser', 'Policy', 'Extension ID', 'Installation Mode',
                    'Address', 'Other Settings', 'Scope', 'User', 'Value Name', 'Registry Key', 'Source File')
    data_list, sources = [], []
    for source in sorted(found_hives(context, 'SOFTWARE', 'NTUSER.DAT')):
        relative = context.get_relative_path(source)
        machine = os.path.basename(source).upper() == 'SOFTWARE'
        root = 'Policies\\' if machine else 'Software\\Policies\\'
        scope, user = ('Machine', '') if machine else ('User', user_from_path(relative))
        rows = []
        try:
            reg = open_hive(source, context)
            for browser, path in _BROWSERS:
                key = open_key(reg, root + path)
                if key is not None:
                    rows.extend((row[0], browser) + row[1:6] + (scope, user, row[6], root + path + row[7], relative)
                                for row in policy_rows(key))
        except Exception as exc:  # pylint: disable=broad-exception-caught
            logfunc(f'Chromium Extension Policies: could not read {relative}: {exc}')
            continue
        sources.append(source)
        data_list.extend(rows)
    return data_headers, data_list, '\n'.join(sources)
