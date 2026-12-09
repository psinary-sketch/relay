# -*- coding: utf-8 -*-
"""tools/b789_ledgers.py -- b789, (R399)(2) with (R397)(2)(l) as it stands there, (4) PART E, (5), (6): THE LINES THIS ACT WRITES TO PLACE-papers,
AND NO OTHER.
Lines of FINDINGS and fact items (and closing lines) of OPEN_TRAILS, each appended at its ledger's end with a blank line before it (the
form of b786's closing lines, OPEN_TRAILS :20792 to :20800), read from data/b789_ledger_lines.json (written by the seat, committed before
the run), by component or a comma list of components. tools/b787_ledgers.py under this act's name by scratch mk_ledgers789.py, its
controls unchanged, committed before its run.

  ledgers dry|write <component>[,<component>...]   write: FINDINGS.md and/or OPEN_TRAILS.md in the papers' repository;
                                   data/b789_ledgers_c<components joined by ->.txt
                                   (created once, refused where it stands), each text by its file, its line and its sha256.

No PLACE-papers line is printed but the texts appended; the identifiers and the account are counted, never printed; no git write; nothing
fetched. A control not as wanted holds the whole write. No figure is carried to five or more decimal places ((13): no value of a zero of the
control or of a test field's form printed in a report beyond the height to the unit and the real part to four places).
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b789_worklist as K   # noqa: E402

ACT, NL, PP = 'b789', '\n', K.PP
SPEC = os.path.join(D, 'b789_ledger_lines.json')
FILES = ('FINDINGS.md', 'OPEN_TRAILS.md')
FIVE = re.compile(r'(?<![0-9A-Za-z_.])\d+\.\d{5,}')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    sys.exit('### %s -- NOTHING WRITTEN' % msg)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def at_rev(rev, rel):
    t, rc = g(PP, 'show', '%s:%s' % (rev, rel))
    if rc != 0:
        die('%s ABSENT AT %s' % (rel, rev))
    return t


def ids():
    import b789_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def ledgers(mode, comp):
    import card as C
    import hostmask as HM
    import orders as O
    spec_b = open(SPEC, 'rb').read()
    spec = json.loads(spec_b.decode('utf-8'))
    comps = comp.split(',')
    lines = [x for x in spec['lines'] if str(x['component']) in comps]
    tag = '-'.join(comps)
    if not lines:
        die('NO LINE OF COMPONENT %s IN data/b789_ledger_lines.json' % comp)
    spec_committed = g(RELAY, 'show', 'HEAD:data/b789_ledger_lines.json')[0].encode('utf-8') == spec_b
    out_bank = os.path.join(D, 'b789_ledgers_c%s.txt' % tag)
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    base, work, new, added = {}, {}, {}, {}
    for f in FILES:
        base[f] = at_rev('HEAD', f)
        work[f] = open(os.path.join(PP, f), 'rb').read()
        mine = [x['text'] for x in lines if x['file'] == f]
        added[f] = mine
        # ### mended before the write (the dry of 20:13:00Z held: FINDINGS.md at HEAD ends without a line end, its last line :16818, where
        # ### OPEN_TRAILS.md ends with one): each ledger keeps the ending it has -- a blank line before each text, and the final line end
        # ### present after the texts where it was present at HEAD, absent where it was absent
        if base[f].endswith(NL):
            new[f] = base[f] + ''.join(NL + t + NL for t in mine)
        else:
            new[f] = base[f] + ''.join(NL + NL + t for t in mine)
    app_all = NL.join(x['text'] for x in lines)
    ob, oa = dict(O.read(base['OPEN_TRAILS.md'].split(NL))), dict(O.read(new['OPEN_TRAILS.md'].split(NL)))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    I = ids()
    low = (app_all + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(app_all.split(NL), sc).values())
    ticks = [x['key'] for x in lines if x['text'].count('`') % 2]
    p_ticks = '`a` b`'.count('`') % 2 == 1
    five = [(x['key'], m) for x in lines for m in FIVE.findall(x['text'])]
    p_five = bool(FIVE.findall('a root near 0.953362 + 16.290141 i')) and not FIVE.findall('real part 0.9533, height 16')
    once = all(base[x['file']].count(x['text']) == 0 for x in lines) and all(new[x['file']].count(x['text']) == 1 for x in lines)
    shape = all(x['file'] in FILES and x['text'] and NL not in x['text'] and '\r' not in x['text'] and x['text'] == x['text'].strip()
                for x in lines)
    keys = [x['key'] for x in lines]
    ctl = [('the line bank data/b789_ledger_lines.json committed at HEAD as it stands (sha256 %s): %d lines of component %s' % (
               sha(spec_b)[:16], len(lines), comp), spec_committed),
           ('each line a ledger of %s, one line, no carriage return, no edge space; the keys distinct' % '/'.join(FILES),
            shape and len(set(keys)) == len(keys)),
           ('the papers on main at %s' % pp_head[:8], branch == 'main'),
           ('FINDINGS` and OPEN_TRAILS` working files their bytes at HEAD, no carriage return; the final line end kept as HEAD has it (%s)' % (
               ' ; '.join('%s %s' % (f, 'present' if base[f].endswith(NL) else 'absent') for f in FILES)),
            all(work[f] == base[f].encode('utf-8') and b'\r' not in work[f] and new[f].endswith(NL) == base[f].endswith(NL) for f in FILES)),
           ('each text entered one time, absent at HEAD', once),
           ('each ledger`s bytes at HEAD a prefix of its new bytes', all(new[f].startswith(base[f]) for f in FILES)),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d ; after the write %d ; moved %s ; wanted none moved' % (
               len(ob), len(oa), moved or 'none'), not moved and set(oa) == set(ob)),
           ('each appended line`s backticks paired (odd: %s)' % (ticks or 'none'), not ticks),
           ('PLANTED: an odd backtick count read as odd', p_ticks),
           ('no figure to five or more decimal places in the texts (found: %s)' % (five or 'none'), not five),
           ('PLANTED: a zero`s figure to six places found, its four-place form not', p_five),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(app_all), HM.count(app_all) == 0),
           ('the bank data/b789_ledgers_c%s.txt not yet written' % tag, not os.path.exists(out_bank))]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R399)(2), (R397)(2)(l): THE LINES OF COMPONENT %s TO PLACE-papers, READ %s by tools/b789_ledgers.py %s; the papers` repository at HEAD %s'
         % (ACT, comp, utc(), mode, pp_head[:8]),
         '### each line appended at its ledger`s end, a blank line before it; no folder, file name or path of the author`s.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '### ### **COMPONENT %s: LINES %d (FINDINGS %d, OPEN_TRAILS %d) ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        comp, len(lines), len(added['FINDINGS.md']), len(added['OPEN_TRAILS.md']), sum(1 for _w, o in ctl if o), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE TEXT TO BE SET')
    for x in lines:
        print('    [%s] %s: %s' % (x['key'], x['file'], x['text']))
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED')
    for f in FILES:
        if not added[f]:
            continue
        p = os.path.join(PP, f)
        data = new[f].encode('utf-8')
        with open(p + '.tmp', 'wb') as fh:
            fh.write(data)
        os.replace(p + '.tmp', p)
        if open(p, 'rb').read() != data:
            die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILES WRITTEN; READ THEM)' % f)
    led = []
    for x in lines:
        NLs = new[x['file']].split(NL)
        led.append(dict(key=x['key'], file=x['file'], line=NLs.index(x['text'], len(base[x['file']].split(NL)) - 1) + 1, sha256=sha(x['text'])))
    LP = P + ['', '## THE LINES WRITTEN: key | file | line | sha256 of the text']
    LP += ['  [%s] | %s | :%d | %s' % (r['key'], r['file'], r['line'], r['sha256'][:16]) for r in led]
    def nlines(s):
        return len(s.split(NL)) - (1 if s.endswith(NL) else 0)
    LP += ['', '### ### **WRITTEN: %s.**' % ' ; '.join('%s %d TO %d LINES, sha256 %s' % (
        f, nlines(base[f]), nlines(new[f]), sha(new[f])[:16]) for f in FILES if added[f])]
    with open(out_bank, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(NL.join(LP) + NL)
    print('written data/b789_ledgers_c%s.txt' % tag)
    return 0


def main(argv):
    if len(argv) == 3 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1], argv[2])
    sys.exit('usage: tools/b789_ledgers.py ledgers dry|write <component>[,<component>...]')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
