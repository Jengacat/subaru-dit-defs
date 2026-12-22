#!/usr/bin/env python3
"""Release builder for this repository (run by .github/workflows/release.yml; also works locally).
    python3 .github/scripts/release.py version [VERSION]    which version to release, as GitHub Actions outputs
    python3 .github/scripts/release.py build VERSION OUT     the five zips and OUT/notes.md
version: with no VERSION, the newest dated heading in CHANGELOG.md ("## v0.9.1-beta (2026-12-01)"; "Unreleased" and
undated headings never release). Prints version=... and release=true, or release=false when that tag already exists.
build: one zip per tool, each split into a folder per ECU family, plus a Universal zip with everything:
    EcuFlash-Imperial, EcuFlash-Metric   the EcuFlash / FastECU definitions
    RomRaider                            the RomRaider definitions with their checksum plug-ins
    Logging                              the RomRaider logger definitions (SSM and SUBUDS)
    Universal                            the whole repository layout (READMEs, guide, CAN extras and the above)
  family folders:
    FA20DIT   2014-2021 WRX and WRX S4, 2015-2018 Forester XT / tS, 2015-2017 Legacy / Outback, Levorg 2.0, and the
              2019-2022 Ascent and 2020-2022 Legacy / Outback XT (FA24DIT on the SH72544R ECU: same ECU family and files)
    FB16DIT   2014-2020 Levorg 1.6
    FA24DIT   2022+ WRX, 2023+ Ascent and Legacy / Outback XT (Renesas RH850 ECU)
    FA20_Early  2013-2015 Forester XT (1.5 MB SH7059 ECU)
    CB18DIT   1.8 DIT, Japanese-market cars from 2020 (MPC5746R ECU): RomRaider and logger only
Only files tracked by git are packed, so nothing local can leak into a zip. The retired logging patch (tools/logpatch
and the *_LogPatch logger files, removed after v0.9.5.1-beta) is kept out of the zips should it ever come back.
notes.md is the zip table followed by the version's CHANGELOG section.
"""
import fnmatch
import os
import re
import subprocess
import sys
import zipfile

REPO = 'Jengacat/subaru-dit-defs'
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
HEADING = re.compile(r'^## (v\d+\.\d+\.\d+[\w.-]*) \((\d{4}-\d{2}-\d{2})\)\s*$', re.M)
NO_PATCH = ['tools/logpatch/*', 'logger/*_LogPatch*']          # the retired logging patch: never in a zip
CALID = re.compile(r'_(L[A-Za-z0-9]{7}|A[A-Za-z0-9]{7})_EcuFlash\.xml$')

FAMILIES = [
    ('FA20DIT', '2014–2021 WRX and WRX S4, 2015–2018 Forester XT and tS, 2015–2017 Legacy and Outback, Levorg 2.0, '
                'and the 2019–2022 Ascent and 2020–2022 Legacy / Outback XT (SH72544R ECU; calibration IDs LT8…, LG7…)'),
    ('FB16DIT', '2014–2020 Levorg 1.6'),
    ('FA24DIT', '2022+ WRX, 2023+ Ascent and Legacy / Outback XT (Renesas RH850 ECU)'),
    ('FA20_Early', '2013–2015 Forester XT (1.5 MB SH7059 ECU; calibration IDs AF5…, AF6A…, LF61…, LF6A…, LF7B…)'),
    ('CB18DIT', 'Japanese-market cars with the 1.8 DIT, 2020 and later (MPC5746R ECU; calibration IDs ADEI…, ADEJ…, ADEK…). '
                'RomRaider and logger only'),
]
CHECKSUM_TOOLS = ['tools/checksum.py', 'tools/checksum.ps1']
RR_SUM = {'FA20DIT': 'FA20Sum16', 'FB16DIT': 'FA20Sum16', 'FA24DIT': 'RH850Sum16', 'FA20_Early': 'FA20Sum16'}


def ecuflash(unit):
    """family -> [(repo file, path inside the family folder)]"""
    e = 'definitions/ecuflash/%s/' % unit
    read = [(e + 'read_subaruhitachish72544.xml', 'read_subaruhitachish72544.xml')]
    return {
        'FA20DIT': [(f, None) for f in (e + 'FA20DIT_*', e + 'FA24_Early_*')] + read,
        'FB16DIT': [(e + 'FB16DIT_*', None)] + read,
        'FA24DIT': [(e + 'FA24DIT_*', None), ('docs/WRX_2022plus.md', None)],
        'FA20_Early': [(e + 'FA20_Early_*', None)],
    }


def romraider():
    r = 'definitions/romraider/'
    out = {fam: [(r + '%s_RomRaider.xml' % ('FA20DIT' if fam == 'FA20DIT' else fam), None),
                  (r + 'checksum/%s.java' % RR_SUM[fam], 'checksum/%s.java' % RR_SUM[fam]),
                  (r + 'checksum/com/*/%s.class' % RR_SUM[fam], 'KEEP:' + r)]
            for fam in ('FA20DIT', 'FB16DIT', 'FA24DIT', 'FA20_Early')}
    out['CB18DIT'] = [(r + 'CB18DIT_RomRaider.xml', None)]     # RomRaider's own checksum code covers this ECU
    return out


def logging():
    return {
        'SUBUDS': [('logger/DIT_Logger_SUBUDS.xml', None)],
        'FA20DIT': [('logger/FA20DIT_Logger.xml', None), ('logger/FA24_Early_Logger.xml', None)],
        'FB16DIT': [('logger/FA20DIT_Logger.xml', None)],
        'FA20_Early': [('logger/FA20_Early_Logger.xml', None)],
        'CB18DIT': [('logger/CB18_Logger_SUBUDS_Experimental.xml', None)],
    }


KINDS = {
    'EcuFlash-Imperial': (lambda: ecuflash('Imperial'), 'definitions/ecuflash/README.md'),
    'EcuFlash-Metric': (lambda: ecuflash('Metric'), 'definitions/ecuflash/README.md'),
    'RomRaider': (romraider, 'definitions/romraider/README.md'),
    'Logging': (logging, 'logger/README.md'),
}

START = """# subaru-dit-defs {version}: {kind}

{what} The full repository, with the ROM lists and the tuning guide, is at https://github.com/{repo}
(or in the Universal zip).

**Status: beta.** Keep a stock read of your ECU, and read "Known issues" in the repository README first.

Pick the folder for your ECU:

{families}

Find your ROM's calibration ID in the ROM lists first: a ROM that isn't listed is not supported.
{steps}
`README.md` here is this tool's own README from the repository; its links point into the repository.
"""
WHAT = {
    'EcuFlash-Imperial': 'EcuFlash / FastECU definitions, imperial units.',
    'EcuFlash-Metric': 'EcuFlash / FastECU definitions, metric units.',
    'RomRaider': 'RomRaider definitions with their checksum plug-ins (RomRaider 1.1.1 or later).',
    'Logging': 'RomRaider logger definitions.',
}
STEPS = {
    'EcuFlash': """
Copy the whole folder for your ECU into one folder under your EcuFlash metadata folder: the base file(s) and your
calibration ID's file must sit together (the 2019–2022 Ascent and 2020–2022 Legacy / Outback XT files build on the FA20DIT
base, which is in the same folder). The RH850 (FA24DIT) files are for FastECU only: EcuFlash can't open
those ROMs (see `WRX_2022plus.md`). The 2013–2015 Forester XT (FA20_Early) files use EcuFlash's built-in SH7059
memory model.

Before every flash, fix and check the checksum with `checksum/checksum.py fix edited.bin fixed.bin`, then
`checksum.py verify fixed.bin` (Windows without Python: `checksum.ps1`, same arguments).
""",
    'RomRaider': """
In RomRaider's Definition Manager, add the `*_RomRaider.xml` from your ECU's folder, and keep its `checksum` folder
next to it (it holds the checksum plug-in RomRaider uses when it saves; the CB18DIT file needs none). The 2019–2022 Ascent and 2020–2022 Legacy / Outback XT
ROMs are in the FA20DIT file.

Before every flash, check the checksum with `checksum/checksum.py verify fixed.bin` (Windows: `checksum.ps1`). The tool
doesn't cover the CB18DIT ROMs.
""",
    'Logging': """
- `SUBUDS/DIT_Logger_SUBUDS.xml`: every SH and RH850 ECU, on a stock ROM, with trouble codes and learned values. It
  needs RomRaider 1.2.0 or later.
- `FA20DIT/`, `FB16DIT/` and `FA20_Early/`: the stock SSM logger files for RomRaider 1.1.1 (the 1.6 uses the FA20DIT
  file; `FA24_Early_Logger.xml` is the 2019–2022 Ascent's). The Legacy / Outback XT has no SSM: use SUBUDS.
- FA24DIT (RH850): SUBUDS only.
- `CB18DIT/CB18_Logger_SUBUDS_Experimental.xml`: SUBUDS for the 1.8 DIT, on its own and experimental: not tested on a
  car.
""",
}


def git(*a):
    return subprocess.run(['git', '-C', ROOT] + list(a), check=True, capture_output=True, text=True).stdout


def changelog():
    return open(os.path.join(ROOT, 'CHANGELOG.md'), encoding='utf-8').read()


def section(version):
    text = changelog()
    m = re.search(r'^## ' + re.escape(version) + r' \(.*$', text, re.M)
    if not m:
        sys.exit('CHANGELOG.md has no dated heading for %s' % version)
    rest = text[m.end():]
    n = re.search(r'^## ', rest, re.M)
    return rest[:n.start() if n else len(rest)].strip()


def cmd_version(wanted):
    found = [m.group(1) for m in HEADING.finditer(changelog())]
    version = wanted or (found[0] if found else '')
    if not version:
        print('release=false')
        return
    if version not in found:
        sys.exit('CHANGELOG.md has no dated heading for %s' % version)
    tags = git('tag', '--list', version).split()
    print('version=%s' % version)
    print('release=%s' % ('false' if version in tags else 'true'))


def pick(files, pats):
    out = []
    for pat in pats:
        hit = [f for f in files if fnmatch.fnmatch(f, pat)]
        if not hit:
            sys.exit('nothing matches %s' % pat)
        out += [f for f in hit if f not in out]
    return out


def no_patch(f):
    return not any(fnmatch.fnmatch(f, p) for p in NO_PATCH)


def family_rows(files):
    """family -> number of ROMs (from the Imperial EcuFlash files: one per calibration ID; CB18DIT from its RomRaider file)"""
    n = {}
    for fam, pats in ecuflash('Imperial').items():
        n[fam] = len({CALID.search(f).group(1) for f in pick(files, [p for p, _ in pats]) if CALID.search(f)})
    n['CB18DIT'] = len(re.findall(r'<rom base="CB18DIT_BASE">', open(os.path.join(
        ROOT, 'definitions/romraider/CB18DIT_RomRaider.xml'), encoding='utf-8').read()))    # RomRaider only
    return n


def cmd_build(version, out):
    os.makedirs(out, exist_ok=True)
    files = [f for f in git('ls-files').split('\n')[:-1] if no_patch(f)]
    counts = family_rows(files)
    famline = {f: '- `%s/`: %s (%d ROMs)' % (f, cars, counts[f]) for f, cars in FAMILIES}
    fams = '\n'.join(famline.values())
    rows = []
    for kind, (layout, readme) in KINDS.items():
        top = 'subaru-dit-defs_%s_%s' % (version, kind)
        zp = os.path.join(out, top + '.zip')
        start = START.format(version=version, kind=kind, what=WHAT[kind], repo=REPO,
                             families='\n'.join(famline[f] for f in famline if f in layout()) if kind != 'Logging'
                             else '\n'.join(famline.values()) + '\n- `SUBUDS/`: all of the above except CB18DIT',
                             steps=STEPS[kind.split('-')[0]])
        packed = 0
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            z.writestr(top + '/START_HERE.md', start)
            z.write(os.path.join(ROOT, readme), top + '/README.md')
            if kind != 'Logging':
                for f in CHECKSUM_TOOLS:
                    z.write(os.path.join(ROOT, f), top + '/checksum/' + os.path.basename(f))
            for fam, entries in layout().items():
                for pat, dest in entries:
                    for f in pick(files, [pat]):
                        if dest is None:
                            arc = os.path.basename(f)
                        elif dest.startswith('KEEP:'):
                            arc = f[len(dest) - 5:]          # keep the path below the given prefix
                        else:
                            arc = dest
                        z.write(os.path.join(ROOT, f), '%s/%s/%s' % (top, fam, arc))
                        packed += 1
            if kind == 'Logging':
                z.writestr(top + '/FA24DIT/README.md', 'The RH850 ECUs have no SSM logger: use '
                           '`../SUBUDS/DIT_Logger_SUBUDS.xml` with RomRaider 1.2.0 or later.\n')
        rows.append('| %s | `%s.zip` |' % (WHAT[kind], top))
        print('%s: %d files, %.1f MB' % (zp, packed, os.path.getsize(zp) / 1e6))
    top = 'subaru-dit-defs_%s_Universal' % version
    zp = os.path.join(out, top + '.zip')
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr(top + '/START_HERE.md', START.format(
            version=version, kind='Universal', repo=REPO, families=fams, steps='',
            what='Everything: EcuFlash (imperial and metric), RomRaider and logger definitions, the tuning guide and '
                 'the CAN extras, in the repository\'s own layout, so every README link works.').replace(
            '`README.md` here is this tool\'s own README from the repository; its links point into the repository.\n',
            'Start with `README.md`.\n'))
        uni = [f for f in files if not f.startswith('.github/')]
        for f in uni:
            z.write(os.path.join(ROOT, f), top + '/' + f)
    rows.append('| Everything above plus the READMEs, tuning guide and CAN extras | `%s.zip` |' % top)
    print('%s: %d files, %.1f MB' % (zp, len(uni), os.path.getsize(zp) / 1e6))
    total = sum(counts.values())
    notes = ['Beta: keep a stock read of your ECU and read the README\'s known issues first.', '',
             'Download the zip for the tool you use, or Universal for everything. Inside each, pick the folder for '
             'your ECU: FA20DIT (2014–2021 2.0, and the 2019–2022 Ascent and 2020–2022 Legacy / Outback XT), FB16DIT '
             '(Levorg 1.6), FA24DIT (2022+ RH850), FA20_Early (2013–2015 Forester XT) or CB18DIT (1.8 DIT, Japanese market; '
             'RomRaider and logger only). %d ROMs: find your calibration ID in the '
             '[ROM lists](https://github.com/%s#rom-lists) first; a ROM that isn\'t listed isn\'t supported.'
             % (total, REPO), '', '| Contents | Zip |', '|---|---|'] + rows + \
            ['', '## What\'s new', '', section(version), '',
             'Free and optional: if these definitions helped, you can [donate via PayPal](https://paypal.me/jengacat).', '']
    open(os.path.join(out, 'notes.md'), 'w', encoding='utf-8').write('\n'.join(notes))


def main():
    a = sys.argv[1:]
    if a[:1] == ['version']:
        cmd_version(a[1] if len(a) > 1 else '')
    elif a[:1] == ['build'] and len(a) == 3:
        cmd_build(a[1], a[2])
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
