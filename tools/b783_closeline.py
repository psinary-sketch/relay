# -*- coding: utf-8 -*-
"""tools/b783_closeline.py -- b783, (R393)(4)(a): THE ORDER'S CLOSING LINE. "Compiles: the order takes its closing line naming the statement
and its print" -- one line at OPEN_TRAILS' end for W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP (its entry :13443), in b774's form of an order
discharged by a compiled row (OPEN_TRAILS :19939, `W-ORD-ROUTE-DE-EQUIV` ... DISCHARGED at b774: ...).

tools/b783_ledgers.py's form under this purpose, written by the Write tool and committed before its run: the line composed from the banks
(data/b783_second_cut.txt (4)(a)'s disposition, data/b783_axiom_prints.txt's print of the statement at the tag v0.48); the order's entry read
at its line; the order OPEN at HEAD and not OPEN after the write by tools/standing/orders.py's rule, no other order moved; OPEN_TRAILS'
working bytes equal to its bytes at HEAD, the old bytes a prefix of the new; the identifiers, the card's screens and the host forms over the
appended text. A control not as wanted holds the write.

  closeline dry|write    write: OPEN_TRAILS.md in the papers' repository, at its end, a blank line before the text;
                         data/b783_closeline.txt and .json.

No PLACE-papers line is printed but the text appended and the order's entry; the identifiers and the account are counted, never printed; no
git write; nothing fetched.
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
import b783_worklist as K   # noqa: E402

ACT, NL, PP = 'b783', '\n', K.PP
OT = 'OPEN_TRAILS.md'
ORDER, ENTRY_LINE = 'W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP', 13443
PP_AT = '463e0802'      # ### the papers' head after (10)'s ledger lines (step 23); no papers commit since
CBANK, CJSON = os.path.join(D, 'b783_closeline.txt'), os.path.join(D, 'b783_closeline.json')
NAME = 'SIDEExplicitFormula.StripPremise.nontrivialZeroExistsInStrip'
THREE = ('propext', 'Classical.choice', 'Quot.sound')
P_LINE = re.compile(r'^\s+(\S+): axioms (none|\[[^\]]*\]), (SIDE-[\w-]+) at ([0-9a-f]{8}), run (\d+); read at (\S+) :(\d+)$')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    sys.exit('### %s -- NOTHING WRITTEN' % msg)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def rel_lines(name):
    p = os.path.join(D, name)
    return open(p, encoding='utf-8').read().replace('\r', '').split(NL) if os.path.isfile(p) else []


def the_print():
    """the statement's print at the tag v0.48 from the prints bank: (profile, kernel, commit, run, file, line) or None."""
    for l in rel_lines('b783_axiom_prints.txt'):
        m = P_LINE.match(l)
        if m and m.group(1) == NAME:
            return m.groups()[1:]
    return None


def the_cut():
    """(4)(a)'s line of the second cut bank: (label, disposition) or None."""
    for l in rel_lines('b783_second_cut.txt'):
        m = re.match(r'^  \(4\)\(a\) (.+?): ([A-Z][A-Z ,=0-9]*?)\. ', l)
        if m:
            return m.groups()
    return None


def ids():
    import b779_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def compose(pr):
    prof = pr[0]
    return ('`%s` (its entry :%d), dated 2026-12-06 at b783 under `(R393)`(4)(a): DISCHARGED at b783: nontrivialZeroExistsInStrip compiled in '
            'SIDE-explicit-formula at v0.48 (%s), SIDEExplicitFormula/StripPremise.lean :%s, proved from zeta_box at real part 1/2, with '
            'is_xi_zero and NontrivialZeroExistsInStrip restated there with their bodies unchanged as SIDEExplicitFormula/ResidueDischarge.lean '
            'restates its definitions; its print at that tag: axioms %s, run %s; the premise in SIDELvConservation/RegisterPentagon.lean stands '
            'in its file, no file of SIDE-lv-conservation edited by this row.' % (ORDER, ENTRY_LINE, pr[2], pr[5], prof, pr[3]))


def closeline(mode):
    import card as C
    import hostmask as HM
    import orders as O
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    origin = g(PP, 'rev-parse', 'origin/main')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    base, rc = g(PP, 'show', 'HEAD:%s' % OT)
    if rc != 0:
        die('%s ABSENT AT THE PAPERS` HEAD' % OT)
    work = open(os.path.join(PP, OT), 'rb').read()
    BL = base.split(NL)
    entry = BL[ENTRY_LINE - 1] if len(BL) >= ENTRY_LINE else ''
    pr, cut = the_print(), the_cut()
    if pr is None or cut is None:
        die('THE PRINT OF %s OR (4)(a)`S LINE OF THE SECOND CUT NOT READ' % NAME)
    text = compose(pr)
    new = base + NL + text + NL
    prof = [] if pr[0] == 'none' else [x.strip() for x in pr[0].strip('[]').split(',')]
    ob, oa = dict(O.read(base.split(NL))), dict(O.read(new.split(NL)))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    plant = base + NL + text.replace('DISCHARGED at b783: ', 'read at b783: ') + NL   # ### PLANTED: the line without its status word moves nothing
    op = dict(O.read(plant.split(NL)))
    p_moved = sorted(n for n in set(ob) | set(op) if (ob.get(n) or {}).get('status') != (op.get(n) or {}).get('status'))
    I = ids()
    low = (text + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines([text], sc).values())
    ctl = [('the papers on main at %s, origin/main %s, the head after (10)`s lines %s' % (pp_head[:8], origin[:8], PP_AT),
            branch == 'main' and pp_head.startswith(PP_AT) and origin.startswith(PP_AT)),
           ('OPEN_TRAILS` working file its bytes at HEAD, no carriage return, a final line end', work == base.encode('utf-8') and b'\r' not in work
            and base.endswith(NL)),
           ('the order`s entry at :%d names the order and the premise' % ENTRY_LINE, ('**%s**' % ORDER) in entry and 'NontrivialZeroExistsInStrip' in entry),
           ('(4)(a)`s line of the second cut: %s, %s' % cut, cut[0] == 'ROW 12, SIDE-explicit-formula' and cut[1] == 'COMPILED'),
           ('the print of %s at the tag: %s, %s at %s, run %s, read at %s :%s, within the three standard axioms' % ((NAME,) + pr),
            pr[1] == 'SIDE-explicit-formula' and pr[2] == '3ab82ec1' and pr[3] == '47598596941' and set(prof) <= set(THREE)),
           ('the order at HEAD by tools/standing/orders.py`s rule: %s' % (ob.get(ORDER) or {}).get('status'), (ob.get(ORDER) or {}).get('status') == 'OPEN'),
           ('after the write: %s ; moved %s ; wanted the order alone, not OPEN' % ((oa.get(ORDER) or {}).get('status'), moved or 'none'),
            moved == [ORDER] and (oa.get(ORDER) or {}).get('status') not in (None, 'OPEN') and set(oa) == set(ob)),
           ('PLANTED: the line without its status word moves %s (wanted none)' % (p_moved or 'none'), p_moved == []),
           ('the text one line, absent at HEAD, its backticks paired', NL not in text and base.count(text) == 0 and text.count('`') % 2 == 0),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (no line moves)', new.startswith(base)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(text), HM.count(text) == 0)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R393)(4)(a): THE ORDER`S CLOSING LINE, READ %s by tools/b783_closeline.py %s; the papers` repository at HEAD %s' % (
        ACT, utc(), mode, pp_head[:8]),
         '### "Compiles: the order takes its closing line naming the statement and its print" ((R393)(4)(a), data/b783_ferry.txt :19); the line in',
         '### b774`s form of an order discharged by a compiled row (OPEN_TRAILS :19939); composed from the second cut and the prints banks.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ORDER`S ENTRY (OPEN_TRAILS :%d at HEAD)' % ENTRY_LINE, '    ' + entry,
          '', '## THE PLACE: at OPEN_TRAILS` end (its last line :%d), a blank line before it' % (len(BL) - 1), '', '## THE TEXT', '    ' + text]
    P += ['', '### ### **(4)(a)`S CLOSING LINE: THE ORDER %s ; AT HEAD %s ; AFTER %s ; MOVED %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        ORDER, (ob.get(ORDER) or {}).get('status'), (oa.get(ORDER) or {}).get('status'), len(moved), sum(1 for _w, o in ctl if o), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED')
    for p in (CBANK, CJSON):
        if os.path.exists(p):
            die('%s STANDS ALREADY' % os.path.basename(p))
    p = os.path.join(PP, OT)
    data = new.encode('utf-8')
    with open(p + '.tmp', 'wb') as f:
        f.write(data)
    os.replace(p + '.tmp', p)
    if open(p, 'rb').read() != data:
        die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)' % OT)
    line = len(new.split(NL)) - 1
    LP = P + ['', '### ### **WRITTEN: OPEN_TRAILS %d TO %d LINES, sha256 %s ; THE LINE :%d, sha256 %s.**' % (
        len(BL) - 1, line, sha(new)[:16], line, sha(text)[:16])]
    out = NL.join(LP) + NL
    lw = out.lower()
    if sum(lw.count(x.lower()) for x in I) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILE WRITTEN; READ IT)')
    with open(CBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    with open(CJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, order=ORDER, entry_line=ENTRY_LINE, line=line, sha256=sha(text),
                                trail_sha256=sha(new), print=list(pr), moved=moved, controls=[[w, o] for w, o in ctl]),
                           ensure_ascii=False, indent=1) + NL)
    print(LP[-1])
    print('written OPEN_TRAILS.md in the papers` repository; data/b783_closeline.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'closeline' and argv[1] in ('dry', 'write'):
        return closeline(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
