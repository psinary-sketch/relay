# -*- coding: utf-8 -*-
"""b874_saves.py -- (R484)(2)(jd), (3)(e), (6)(b): THE READ OF THE RUNNER'S SAVES OF SIDE-explicit-formula, carried from b873 by the fold.

It reads the platform's list of the caches of SIDE-explicit-formula by the sign-in the sends use (the gh command, run in the kernel's clone,
the repository named by gh's own placeholders, so that no account is typed here or printed), every page of it, and writes one bank,
data/b874_saves.txt: each entry with the ref it stands under, its key, its size, the time it was made and the time it was last read; the
count of entries and the sum of their sizes; and beside the list the two questions (R484)(3)(e) asks -- whether a save stands under main
whose key ends in the whole hash of the commit of v0.65, 48e0b264 in its opening letters, which b872's opening run made, FOUND or NOT THERE
(this one decides the opening), and whether one stands under main at main's head, e3c0ed39 (the commit of v0.67), FOUND or NOT THERE (set at
b874 step zero, scratch-free by Edit, the carry's shift of b872's names onto b873's set back: the key's last part is the built commit's whole
hash, as b872's mend of the predicate read it, b872 defects (b)). Beside them, read and governing nothing, the save b872's opening run
53059089822 made (data/b872_dispatch_rows.json), its key as that row banks it, 244,759,200 bytes (data/b873_closing.txt :91), STANDING or GONE. THE READ IS A READ: no call but GET is made, nothing is deleted and no setting is
changed. No credential is read, printed or stored; a line of the reply that carries an address of the platform or an account is refused
before anything is written. Where the platform refuses the list, the refusal is printed in one line and banked as such ((3)(e)).

  python -X utf8 -u tools/b874_saves.py read dry       prints the reading, writes nothing
  python -X utf8 -u tools/b874_saves.py read first     writes data/b874_saves.txt (new)
  python -X utf8 -u tools/b874_saves.py read mended    appends the step-zero reading after the mend of its predicate (defects (b))
  python -X utf8 -u tools/b874_saves.py read again     appends the reading of (6) after the bank's last line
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
BANK = os.path.join(D, 'b874_saves.txt')
NL = '\n'
EXPECT = (('the save b872`s opening run made under main', 'data/b872_dispatch_rows.json', '53059089822'),)   # ### beside, governing nothing: the save the record names (b874 step zero: set back from the carry's shift onto b873, whose rows hold no such run)
EXPECT_REF, EXPECT_TAIL, EXPECT_SIZE = 'refs/heads/main', '48e0b264', 244759200   # ### that save, as data/b873_closing.txt's one line for the act after reads it (:91)
MAIN_REF, MAIN_HEAD = 'refs/heads/main', '48e0b2649045e1d60d96b4820ea9a8d731a038ae'   # ### (R484)(3)(e): the commit of v0.65, whose save under main decides the opening, read at b874 step zero
HEAD_NOW = 'e3c0ed392506b5e1ae1212a1f6770fcfefc7e51e'   # ### (R484)(3)(e): main's head at b874 step zero, the commit of v0.67 (read by rev-parse at step zero); its save under main asked beside the one that decides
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
    k0 = 'kernel-build-x-' + MAIN_HEAD[:12]
    t0 = 'TAIL' if k0.rsplit('-', 1)[-1].startswith(EXPECT_TAIL) and not k0.endswith(EXPECT_TAIL) else 'NOT AS WANTED'
    print('THE CONTROL OF THE MEND: a key ending in the whole hash read by its opening tail: %s' % ('AS WANTED' if t0 == 'TAIL' else t0))
    if t0 != 'TAIL':
        sys.exit('### THE CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    mode = argv[1]
    exp = expected()
    now = DT.datetime.now(DT.timezone.utc).replace(microsecond=0).strftime('%Y-%m-%dT%H:%M:%SZ')
    ents, refusal = read_list()
    L = ['## THE READING OF %s (%s), by tools/b874_saves.py read %s' % (now, {'again': '(R484)(6), after (5)', 'mended': '(R484)(3)(e), at step zero, read again after the mend of the predicate (defects (b)); this reading governs the opening'}.get(mode, '(R484)(3)(e), at step zero'), mode)]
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
        # ### mended at b873 step zero (b873 defects (a)): the label named 48e0b264 main's head; 48e0b264 is v0.65's commit (main's head at b874 step zero e3c0ed39, HEAD_NOW)
        L.append('  THE QUESTION OF (R484)(3)(e), WHICH DECIDES THE OPENING: A SAVE UNDER %s WHOSE KEY ENDS IN THE WHOLE HASH OF v0.65`S COMMIT %s: %s' % (
            MAIN_REF, MAIN_HEAD[:8], ('FOUND: ' + ' ; '.join('%s, %d bytes, made %s, last read %s' % (e['key'], e['size'], e['created'], e['last']) for e in hm)) if hm else 'NOT THERE'))
        hn = [e for e in ents if e['ref'] == MAIN_REF and (e['key'] or '').endswith('-' + HEAD_NOW)]
        L.append('  AND BESIDE IT ((R484)(3)(e)): A SAVE UNDER %s WHOSE KEY ENDS IN THE WHOLE HASH OF MAIN`S HEAD %s: %s' % (
            MAIN_REF, HEAD_NOW[:8], ('FOUND: ' + ' ; '.join('%s, %d bytes, made %s, last read %s' % (e['key'], e['size'], e['created'], e['last']) for e in hn)) if hn else 'NOT THERE'))
        L.append('  BESIDE THEM, GOVERNING NOTHING: the save b872`s opening run made, under %s, the key ending in %s`s whole hash, %d bytes:' % (EXPECT_REF, EXPECT_TAIL, EXPECT_SIZE))
        nf = 0
        for word, f, run, k in exp:
            # ### mended at b874 step zero (defects (b)): the key ends in the commit's whole hash, which the tail opens; and one key may
            # ### stand under two refs (b872's branch and main), so the entry is the one under the ref named
            same = [e for e in ents if e['key'] == k]
            e = ([x for x in same if x['ref'] == EXPECT_REF] or same or [None])[0]
            ok = bool(e) and e['ref'] == EXPECT_REF and k.rsplit('-', 1)[-1].startswith(EXPECT_TAIL)
            if len(same) > 1:
                L.append('    (the key stands under %d refs: %s)' % (len(same), ', '.join('%s %d bytes' % (x['ref'], x['size']) for x in same)))
            nf += 1 if ok else 0
            L.append('    %s, run %s (%s): %s -- %s' % (word, run, f, k, ('STANDING, under %s, %d bytes%s, made %s, last read %s' % (
                e['ref'], e['size'], '' if e['size'] == EXPECT_SIZE else ' (THE SIZE DIFFERS FROM THE BANK`S)', e['created'], e['last'])) if ok else
                ('GONE' if not e else 'HELD BUT NOT AS NAMED (under %s)' % e['ref'])))
        L.append('### ### **THE SAVES: ENTRIES %d, %.1f MB ; THE SAVE UNDER MAIN AT %s: %s ; UNDER MAIN AT MAIN`S HEAD %s: %s ; NOTHING DELETED, NO SETTING CHANGED.**' % (
            len(ents), tot / 1048576.0, MAIN_HEAD[:8], 'FOUND' if hm else 'NOT THERE', HEAD_NOW[:8], 'FOUND' if hn else 'NOT THERE'))
    text = NL.join(L) + NL
    print(text)
    if mode == 'first':
        head = ('b874 -- THE RUNNER`S SAVES OF SIDE-explicit-formula, (R484)(3)(e) and (6), by tools/b874_saves.py (GET alone, by the sign-in the sends use; '
                'no account printed; nothing deleted)' + NL + NL)
        with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(head + text)
        print('WRITTEN data/b874_saves.txt')
    elif mode in ('again', 'mended'):
        prior = io.open(BANK, encoding='utf-8').read()
        with open(BANK, 'a', encoding='utf-8', newline='\n') as fh:
            fh.write(('' if prior.endswith(NL) else NL) + NL + text)
        print('APPENDED to data/b874_saves.txt')


if __name__ == '__main__':
    main(sys.argv[1:])
