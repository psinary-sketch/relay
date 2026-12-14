# -*- coding: utf-8 -*-
"""tools/b811_ledgerlines.py -- b811, (R421)(9)(a): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
From tools/b809_ledgerlines.py, its form kept, under this act's name; written by the Write tool and committed before its run.

CHANGED FROM b809's: (a) the texts bank is data/b811_texts.txt, its one line [L1] at :8. (b) (9)(a) says the line's "figures and dispositions
set by the seat from the banks": it takes one sentence of the seat's after its words, THE SEAT'S FIGURES, naming only what the banks show --
the two editions written by the 64 keys of part 2 (groups F, R and S and the two version lines), none returned; the entries of the axioms
file 7 of 7 within; the re-pin reader's 59 dispositions SAME over 49 rows and the builder refusing none; the gate of Weil Positivity
printing no item and its entry without a question; the gate of Which Structure printing one item, the clause at its :104, its entry on the
author's answer to the one question of (6)(e) and the item carried to its next edition; both inside the gated repository at da0dad01.
(c) The line names (R421) in its words; the suffix is kept for a line that does not. (d) The sources of the figures each read at the relay's
HEAD, holding its disposition line as many times as stated. The paragraph ends with its source.

  python -X utf8 -I -u tools/b811_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b811_ledgerlines.txt
                                                              and .json

No identifier or host form in what it appends (counted, never printed); no git write; nothing fetched. A control not as wanted holds the
whole write.
"""
import hashlib
import io
import json
import os
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b811_worklist as K   # noqa: E402
import b811_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b811_texts.txt')
TEXTS_SHA = '5ee9fc70'
AT = {'L1': 8}
SUFFIX = ' Entered at b811 under `(R421)`(9).'
OT = 'OPEN_TRAILS.md'
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = 'da0dad01'
BEFORE = '47586653'
INSIDE = ('WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS_v3_6.md', 'Which_Structure_Confines_v3_1_6.md')
GONE = ('WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS_v3_5.md', 'Which_Structure_Confines_v3_1_5.md')
# ### the needles each bank must hold, and how many times; the dispositions the figures sentence states
NEEDLES = {
    'data/b811_gate_read_OPP.txt': ('## THE ITEMS: 0 -- ', 1),
    'data/b811_gate_read_WSC.txt': ('## THE ITEMS: 1 -- :104`s clause'.replace('`', "'"), 1),
    'data/b811_safe.txt': ('ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.', 2),
    'data/b811_editions.txt': ('### ### **EDITIONS WRITTEN 2 OF 2, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 2 ; SOURCES UNCHANGED 2.**', 1),
    'data/b811_repin.txt': ('ROWS 49 ; DISPOSITIONS 59: SAME 59, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 1),
    'data/b811_builder_check.txt': ('THE TWO REFUSED 0, THE ACT GOES ON', 1),
    'data/b811_axioms_read.txt': ('### ### **THE ENTRIES OF (4)(c): 7 OF 7 WITHIN THE THREE STANDARD AXIOMS', 1),
    'data/b811_author_answers.txt': ('Does Which Structure Confines the Zeros? v3.1.6 enter the gated repository?"="Enter it, item carried (Recommended)"', 1),
}
FIG = {
    'L1': (" THE SEAT'S FIGURES FROM THE BANKS at b811: Which Structure Confines the Zeros? v3.1.6 and Weil Positivity Is Equivalent to the "
           "Riemann Hypothesis v3.6 written by the 64 keys of part 2 (group F 14, group R 46, group S 2, a version line in each), none returned "
           "and none carried (relay `data/b811_editions.txt`), on the entries of the axioms file of (R421)(4)(c), 7 of 7 within the three "
           "standard axioms (relay `data/b811_axioms_read.txt`); the re-pin reader found each of the 59 citations of their 49 rows the same at "
           "the tags (relay `data/b811_repin.txt`) and the map's builder in its check mode refused no row (relay "
           "`data/b811_builder_check.txt`). The gate read of Weil Positivity printed no item (relay `data/b811_gate_read_OPP.txt`) and it "
           "entered without a question in v3.5's place; the gate read of Which Structure printed one item, the clause of its :104 that says the "
           "explicit formula holds at every form of the family where row E13 has it at the forms that represent 1 (relay "
           "`data/b811_gate_read_WSC.txt`), and it entered in v3.1.5's place on the author's answer to the one question of (R421)(6)(e), the "
           "item carried to its next edition (relay `data/b811_author_answers.txt`). Both stand inside the gated repository at its %s (relay "
           "`data/b811_safe.txt`). No edition is NOT WRITTEN." % GATED),
}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def compose(L):
    """the one paragraph from the texts' lines L, [L1]"""
    out = []
    for k in sorted(AT, key=lambda x: int(x[1:])):
        line = L[AT[k] - 1]
        if not line.startswith('[%s] ' % k):
            raise SystemExit('### THE TEXTS :%d DO NOT OPEN [%s]' % (AT[k], k))
        p = line + FIG.get(k, '')
        if '(R421)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b811_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    paras = compose(L)
    D = dict(paras)
    case([k for k, _p in paras] == ['L1'], 'one paragraph: [L1]')
    case(all('b811' in p and '(R421)' in p for _k, p in paras), 'the paragraph names b811 and (R421)')
    case(all(SUFFIX not in D[k] for k in D), 'it does not take the suffix, naming (R421) in its own words')
    case(FIG['L1'] in D['L1'], "[L1] takes its own THE SEAT'S FIGURES")
    for r, (needle, n) in NEEDLES.items():
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        case(t.count(needle) == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line %d time(s)' % (r, n))
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode().split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the two editions and none of their predecessors' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n'), 'OPEN_TRAILS.md ends with one line end (its last paragraph :%d)' % ot.count(b'\n'))
    ots = ot.decode('utf-8')
    case(all(p.split(' (relay')[0][:90] not in ots for _k, p in paras), 'no line already in OPEN_TRAILS.md (its first 90 characters found in none)')
    add = ''.join(NL + p + NL for _k, p in paras)
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 2, 'the file a prefix of the composition, 2 line ends added (1 paragraph, '
         'after one blank line)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not any(c.isdigit() and len(c) > 4 for c in __import__('re').findall(r'\d+\.(\d+)', add)),
         'no figure with five or more places in what is appended (no value of a zero)')
    try:
        compose(['[L2] x'] * 20)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :8 opens [L2] refused by compose')
    case(git('ls-tree', '--name-only', GATED, repo=SAFE)[1].decode().split(NL).count(GONE[0]) == 0
         and git('ls-tree', '--name-only', BEFORE, repo=SAFE)[1].decode().split(NL).count(GONE[0]) == 1,
         'PLANTED (negative): the gated tree before the entries (%s) holds v3.5 and the tip does not (the check can fail)' % BEFORE)
    print('b811 -- (R421)(9)(a): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for k, p in paras:
        print('  [%s] %d characters ; %s' % (k, len(p), p[:150]))
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **LEDGER LINES 1 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
        return 0
    p = os.path.join(K.PP, OT)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    back = open(p, 'rb').read()
    eq = back == new
    first = ot.count(b'\n') + 2
    rows = []
    n = first
    for k, para in paras:
        rows.append(dict(key=k, texts_line=AT[k], ot_line=n, sha=sha(para)[:16]))
        n += 2
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b811 -- (R421)(9)(a): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b811_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b811_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b811_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b811', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
