# -*- coding: utf-8 -*-
"""b872_saves.py -- (R482)(2)(ix), (3)(e), (6): THE READ OF THE RUNNER'S SAVES OF SIDE-explicit-formula, carried from b871 by the fold.

It reads the platform's list of the caches of SIDE-explicit-formula by the sign-in the sends use (the gh command, run in the kernel's clone,
the repository named by gh's own placeholders, so that no account is typed here or printed), every page of it, and writes one bank,
data/b872_saves.txt: each entry with the ref it stands under, its key, its size, the time it was made and the time it was last read; the
count of entries and the sum of their sizes; and beside the list the one question (R482)(3)(e) asks -- whether a save stands under main
whose key ends in the whole hash of main's head, 48e0b264 in its opening letters -- FOUND or NOT THERE (set at b872 step zero: the key's
last part is the built commit's whole hash, as b871's mend of the predicate read it, defects (b)). Beside it, read and governing nothing,
the save under main that b871 restored from, b870's run 52918710538 (data/b870_dispatch_rows.json), the key ending in 8228e207's whole hash,
244,025,385 bytes, STANDING or GONE. THE READ IS A READ: no call but GET is made, nothing is deleted and no setting is
changed. No credential is read, printed or stored; a line of the reply that carries an address of the platform or an account is refused
before anything is written. Where the platform refuses the list, the refusal is printed in one line and banked as such ((3)(e)).

  python -X utf8 -u tools/b872_saves.py read dry       prints the reading, writes nothing
  python -X utf8 -u tools/b872_saves.py read first     writes data/b872_saves.txt (new)
  python -X utf8 -u tools/b872_saves.py read mended    appends the step-zero reading after the mend of its predicate (defects (b))
  python -X utf8 -u tools/b872_saves.py read again     appends the reading of (6) after the bank's last line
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
BANK = os.path.join(D, 'b872_saves.txt')
NL = '\n'
EXPECT = (('the save under main of b870', 'data/b870_dispatch_rows.json', '52918710538'),)   # ### beside, governing nothing: the save b871 restored from
EXPECT_REF, EXPECT_TAIL, EXPECT_SIZE = 'refs/heads/main', '8228e207', 244025385   # ### that save, as data/b871_saves.txt :104 read it
MAIN_REF, MAIN_HEAD = 'refs/heads/main', '48e0b2649045e1d60d96b4820ea9a8d731a038ae'   # ### (R482)(3)(e): main's head, the commit of v0.65, read at b872 step zero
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
    if len(argv) != 2 or argv[0] != 'read' or argv[1] not in ('dry', 'first', 'mended', 'again'):
        sys.exit(__doc__)
    t0 = 'TAIL' if 'kernel-build-x-8228e2070ed1'.rsplit('-', 1)[-1].startswith(EXPECT_TAIL) and not 'kernel-build-x-8228e2070ed1'.endswith(EXPECT_TAIL) else 'NOT AS WANTED'
    print('THE CONTROL OF THE MEND: a key ending in the whole hash read by its opening tail: %s' % ('AS WANTED' if t0 == 'TAIL' else t0))
    if t0 != 'TAIL':
        sys.exit('### THE CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    mode = argv[1]
    exp = expected()
    now = DT.datetime.now(DT.timezone.utc).replace(microsecond=0).strftime('%Y-%m-%dT%H:%M:%SZ')
    ents, refusal = read_list()
    L = ['## THE READING OF %s (%s), by tools/b872_saves.py read %s' % (now, {'again': '(R482)(6), after (5)', 'mended': '(R482)(3)(e), at step zero, read again after the mend of the predicate (defects (b)); this reading governs the opening'}.get(mode, '(R482)(3)(e), at step zero'), mode)]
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
        hm = [e for e in ents if e['ref'] == MAIN_REF and (e['key'] or '').endswith('-' + MAIN_HEAD)]
        L.append('  THE QUESTION OF (R482)(3)(e): A SAVE UNDER %s WHOSE KEY ENDS IN THE WHOLE HASH OF MAIN`S HEAD %s: %s' % (
            MAIN_REF, MAIN_HEAD[:8], ('FOUND: ' + ' ; '.join('%s, %d bytes, made %s, last read %s' % (e['key'], e['size'], e['created'], e['last']) for e in hm)) if hm else 'NOT THERE'))
        L.append('  BESIDE IT, GOVERNING NOTHING: the save b871 restored from, under %s, the key ending in %s`s whole hash, %d bytes:' % (EXPECT_REF, EXPECT_TAIL, EXPECT_SIZE))
        nf = 0
        for word, f, run, k in exp:
            # ### mended at b872 step zero (defects (b)): the key ends in the commit's whole hash, which the tail opens; and one key may
            # ### stand under two refs (b871's branch and main), so the entry is the one under the ref named
            same = [e for e in ents if e['key'] == k]
            e = ([x for x in same if x['ref'] == EXPECT_REF] or same or [None])[0]
            ok = bool(e) and e['ref'] == EXPECT_REF and k.rsplit('-', 1)[-1].startswith(EXPECT_TAIL)
            if len(same) > 1:
                L.append('    (the key stands under %d refs: %s)' % (len(same), ', '.join('%s %d bytes' % (x['ref'], x['size']) for x in same)))
            nf += 1 if ok else 0
            L.append('    %s, run %s (%s): %s -- %s' % (word, run, f, k, ('STANDING, under %s, %d bytes%s, made %s, last read %s' % (
                e['ref'], e['size'], '' if e['size'] == EXPECT_SIZE else ' (THE SIZE DIFFERS FROM THE BANK`S)', e['created'], e['last'])) if ok else
                ('GONE' if not e else 'HELD BUT NOT AS NAMED (under %s)' % e['ref'])))
        L.append('### ### **THE SAVES: ENTRIES %d, %.1f MB ; THE SAVE UNDER MAIN AT MAIN`S HEAD %s: %s ; NOTHING DELETED, NO SETTING CHANGED.**' % (
            len(ents), tot / 1048576.0, MAIN_HEAD[:8], 'FOUND' if hm else 'NOT THERE'))
    text = NL.join(L) + NL
    print(text)
    if mode == 'first':
        head = ('b872 -- THE RUNNER`S SAVES OF SIDE-explicit-formula, (R482)(3)(e) and (6), by tools/b872_saves.py (GET alone, by the sign-in the sends use; '
                'no account printed; nothing deleted)' + NL + NL)
        with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(head + text)
        print('WRITTEN data/b872_saves.txt')
    elif mode in ('again', 'mended'):
        prior = io.open(BANK, encoding='utf-8').read()
        with open(BANK, 'a', encoding='utf-8', newline='\n') as fh:
            fh.write(('' if prior.endswith(NL) else NL) + NL + text)
        print('APPENDED to data/b872_saves.txt')


if __name__ == '__main__':
    main(sys.argv[1:])
