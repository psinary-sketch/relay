# -*- coding: utf-8 -*-
"""b870_saves.py -- (R480)(2)(ir), (3)(e), (6): THE READ OF THE RUNNER'S SAVES OF SIDE-explicit-formula, ONE NEW TOOL UNDER THIS ACT'S NAME.

It reads the platform's list of the caches of SIDE-explicit-formula by the sign-in the sends use (the gh command, run in the kernel's clone,
the repository named by gh's own placeholders, so that no account is typed here or printed), every page of it, and writes one bank,
data/b870_saves.txt: each entry with the ref it stands under, its key, its size, the time it was made and the time it was last read; the
count of entries and the sum of their sizes; and beside the list the three saves the record expects -- main's of b793 (run 48536568865,
data/b793_dispatch_rows.json) and the last two of the branch push-b829-psi (runs 50243701095 and 50246606552, data/b831_dispatch_rows.json),
each FOUND or NOT THERE, by its key as those rows bank it. THE READ IS A READ: no call but GET is made, nothing is deleted and no setting is
changed. No credential is read, printed or stored; a line of the reply that carries an address of the platform or an account is refused
before anything is written. Where the platform refuses the list, the refusal is printed in one line and banked as such ((3)(e)).

  python -X utf8 -u tools/b870_saves.py read dry       prints the reading, writes nothing
  python -X utf8 -u tools/b870_saves.py read first     writes data/b870_saves.txt (new)
  python -X utf8 -u tools/b870_saves.py read again     appends the reading of (6) after the bank's last line
"""
import datetime as DT
import io
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
EF = 'D:/SIDE-explicit-formula'
BANK = os.path.join(D, 'b870_saves.txt')
NL = '\n'
EXPECT = (('main`s of b793', 'data/b793_dispatch_rows.json', '48536568865'),
          ('push-b829-psi`s last but one (b831)', 'data/b831_dispatch_rows.json', '50243701095'),
          ('push-b829-psi`s last (b831)', 'data/b831_dispatch_rows.json', '50246606552'))
KEY = re.compile(r'^kernel-build-[0-9a-f]{64}-[0-9a-f]{40}$')


def expected():
    out = []
    for word, f, run in EXPECT:
        rows = json.load(io.open(os.path.join(ROOT, f), encoding='utf-8'))
        keys = sorted(set(r['cache']['key'] for r in rows if str(r.get('run')) == run and isinstance(r.get('cache'), dict)
                          and r['cache'].get('save') == 'success'))
        if len(keys) != 1:
            sys.exit('### THE EXPECTED SAVE OF RUN %s NOT READ ONCE IN %s (%d keys) -- NOTHING WRITTEN' % (run, f, len(keys)))
        out.append((word, f, run, keys[0]))
    return out


def read_list():
    """[(entry dict)], or (None, the refusal's one line)."""
    r = subprocess.run(['gh', 'api', '--method', 'GET', '--paginate', '--jq', '.actions_caches[] | tojson', 'repos/{owner}/{repo}/actions/caches?per_page=100'], cwd=EF,
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode != 0:
        msg = (r.stderr or r.stdout or '').strip().split(NL)[0]
        msg = re.sub(r'(github\.com[/:])[A-Za-z0-9][A-Za-z0-9-]*', r'\1<account>', msg)
        msg = re.sub(r'repos/[^/\s]+/', 'repos/<account>/', msg)
        return None, 'THE PLATFORM REFUSED THE LIST: gh api exit %d: %s' % (r.returncode, msg[:200])
    out = []
    for line in r.stdout.split(NL):
        if not line.strip():
            continue
        c = json.loads(line)
        out.append(dict(id=c.get('id'), ref=c.get('ref'), key=c.get('key'), size=int(c.get('size_in_bytes') or 0),
                        created=c.get('created_at'), last=c.get('last_accessed_at')))
    return out, None


def main(argv):
    if len(argv) != 2 or argv[0] != 'read' or argv[1] not in ('dry', 'first', 'again'):
        sys.exit(__doc__)
    mode = argv[1]
    exp = expected()
    now = DT.datetime.now(DT.timezone.utc).replace(microsecond=0).strftime('%Y-%m-%dT%H:%M:%SZ')
    ents, refusal = read_list()
    L = ['## THE READING OF %s (%s), by tools/b870_saves.py read %s' % (now, '(R480)(3)(e), at step zero' if mode != 'again' else '(R480)(6), after (5)', mode)]
    if refusal:
        L += ['  ' + refusal, '### ### **THE LIST NOT READ: THE REFUSAL ABOVE ; THE ACT GOES ON BY (4) ((3)(e)).**']
    else:
        for e in ents:
            for v in (e['ref'], e['key']):
                if v and ('github.com' in v or '@' in v):
                    sys.exit('### AN ENTRY CARRIES AN ADDRESS -- NOTHING WRITTEN')
        ents.sort(key=lambda e: (e['created'] or '', e['key'] or ''))
        L.append('  THE ENTRIES, by the time made: ref | key | size in bytes | made | last read')
        for e in ents:
            L.append('    %s | %s | %d | %s | %s%s' % (e['ref'], e['key'], e['size'], e['created'], e['last'], '' if KEY.match(e['key'] or '') else ' (A KEY OUTSIDE THE KERNEL`S FORM)'))
        tot = sum(e['size'] for e in ents)
        L.append('  THE COUNT %d ; THE SUM %d bytes (%.1f MB)' % (len(ents), tot, tot / 1048576.0))
        L.append('  THE THREE SAVES THE RECORD EXPECTS, each by its key as its rows bank it:')
        held = dict((e['key'], e) for e in ents)
        nf = 0
        for word, f, run, k in exp:
            e = held.get(k)
            nf += 1 if e else 0
            L.append('    %s, run %s (%s): %s -- %s' % (word, run, f, k, ('FOUND, under %s, %d bytes, made %s, last read %s' % (e['ref'], e['size'], e['created'], e['last'])) if e else 'NOT THERE'))
        L.append('### ### **THE SAVES: ENTRIES %d, %.1f MB ; THE THREE EXPECTED: FOUND %d, NOT THERE %d ; NOTHING DELETED, NO SETTING CHANGED.**' % (
            len(ents), tot / 1048576.0, nf, 3 - nf))
    text = NL.join(L) + NL
    print(text)
    if mode == 'first':
        head = ('b870 -- THE RUNNER`S SAVES OF SIDE-explicit-formula, (R480)(3)(e) and (6), by tools/b870_saves.py (GET alone, by the sign-in the sends use; '
                'no account printed; nothing deleted)' + NL + NL)
        with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(head + text)
        print('WRITTEN data/b870_saves.txt')
    elif mode == 'again':
        prior = io.open(BANK, encoding='utf-8').read()
        with open(BANK, 'a', encoding='utf-8', newline='\n') as fh:
            fh.write(('' if prior.endswith(NL) else NL) + NL + text)
        print('APPENDED to data/b870_saves.txt')


if __name__ == '__main__':
    main(sys.argv[1:])
