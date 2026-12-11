# -*- coding: utf-8 -*-
"""tools/b795_ledgerlines.py -- b795, (R405)(9): THE THREE LEDGER LINES [L1] TO [L3] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
From tools/b794_ledgerlines.py, its form kept, under this act's name by (R405)(2)(u); written by the Write tool and committed before its run.

CHANGED FROM b794's: (a) the texts bank is data/b795_texts.txt (its lines :10 to :12). (b) No closing lines: (R405) orders none. (c) (9) says
the lines' "figures and dispositions set by the seat from the banks": [L1] takes one sentence of the seat's after its words, THE SEAT'S
FIGURES, naming only what the banks show -- the thirteen items' dispositions by the three gate reads and the read of (5)(b), the three
entries at the gated repository's tip, and the one item the Alpöge paper's gate printed. [L2] and [L3] stand as written. (d) A line that
does not name b795 gets "Entered at b795 under `(R405)`(9)." ([L2] alone). Each paragraph ends with its source.

  python -X utf8 -I -u tools/b795_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b795_ledgerlines.txt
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
import b795_worklist as K   # noqa: E402
import b795_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b795_texts.txt')
TEXTS_SHA = '7f289263'
AT = {'L1': 10, 'L2': 11, 'L3': 12}
SUFFIX = ' Entered at b795 under `(R405)`(9).'
OT = 'OPEN_TRAILS.md'
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = '4c44b50e'
INSIDE = ('THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_2.md', 'THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP_v1_2.md', 'Silence_of_Foundations_v3_3.md')
READS = ('data/b795_gate_read_ALP.txt', 'data/b795_gate_read_EXCL.txt', 'data/b795_gate_read_SIL.txt', 'data/b795_titchmarsh_read.txt')
# ### the needles each read must hold once, the dispositions the figures sentence states
NEEDLES = {
    'data/b795_gate_read_ALP.txt': "## THE ITEMS: 1 -- ITEM 1 (:315 names A Place to Stand at v7.4 and The Instructions at v5.2, (6)(b)(vi)). b794's four: ITEM 1 READ BY (6)(b)(i)",
    'data/b795_gate_read_EXCL.txt': "## THE ITEMS: 0. b794's two: ITEM 1 READ BY (6)(b)(i); ITEM 2 CLOSED BY EX-H1 TO EX-H6 AND EX-H9.",
    'data/b795_gate_read_SIL.txt': "## THE ITEMS: 0. b794's three: ITEM 1 READ BY (6)(b)(iii); ITEM 2 CLOSED BY SF-H2",
    'data/b795_titchmarsh_read.txt': 'BORNE OUT 1, BORNE OUT WITH A DIFFERENCE THAT CHANGES NO SENSE 2, NOT BORNE OUT 0',
}
FIGURES = (" THE SEAT'S FIGURES FROM THE BANKS at b795: of the thirteen items, the Alpöge paper's four, The Exclusion Argument's two and The "
           "Silence of Foundations' three each closed by a key or read by (6)(b) (relay `data/b795_gate_read_ALP.txt`, `_EXCL`, `_SIL`); The Third "
           "Identity Element's closed by the read of (5)(b), its three verdicts borne out, two with a difference that changes no sense (relay "
           "`data/b795_titchmarsh_read.txt`); the three others read by (6)(b)(iii), (iv) and (v); none carried. The three editions entered the "
           "gated repository at its %s, each in its predecessor's place. The Alpöge paper's gate printed one item of its own, the cell at :315 "
           "naming two companions at their editions ((6)(b)(vi)); it entered on the author's answer and the item is carried to its next edition." % GATED)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def compose(L):
    """the three paragraphs from the texts' lines L, in the order [L1] to [L3]"""
    out = []
    for k in sorted(AT, key=lambda x: int(x[1:])):
        line = L[AT[k] - 1]
        if not line.startswith('[%s] ' % k):
            raise SystemExit('### THE TEXTS :%d DO NOT OPEN [%s]' % (AT[k], k))
        p = line + (FIGURES if k == 'L1' else '')
        if 'b795' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b795_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    paras = compose(L)
    case([k for k, _p in paras] == ['L1', 'L2', 'L3'], 'three paragraphs: [L1] to [L3] in order')
    case(all('b795' in p and '(R405)' in p for _k, p in paras), 'each paragraph names b795 and (R405)')
    case(sum(1 for k, p in paras if p.endswith(SUFFIX + ' (relay `data/b795_texts.txt` :%d)' % AT[k])) == 1
         and SUFFIX not in dict(paras)['L1'] and SUFFIX not in dict(paras)['L3'], '[L2] alone takes the suffix; [L1] and [L3] name b795 in their words')
    case(FIGURES in dict(paras)['L1'] and FIGURES not in dict(paras)['L2'] + dict(paras)['L3'], "[L1] alone takes THE SEAT'S FIGURES")
    for r in READS:
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        case(t.count(NEEDLES[r]) == 1 and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line once' % r)
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in rtree.decode().split(NL) for n in INSIDE),
         'the gated clone`s HEAD %s, its tree holding the three editions' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n'), 'OPEN_TRAILS.md ends with one line end (its last paragraph :%d)' % ot.count(b'\n'))
    ots = ot.decode('utf-8')
    OL = ots.split(NL)
    case(OL[20702].startswith('[K7] '), '[L2] names OPEN_TRAILS :20703: it opens [K7]')
    case(all(p.split(' (relay')[0][:90] not in ots for _k, p in paras), 'no line already in OPEN_TRAILS.md (its first 90 characters found in none)')
    add = ''.join(NL + p + NL for _k, p in paras)
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 6, 'the file a prefix of the composition, 6 line ends added (3 paragraphs, '
         'each after one blank line)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    try:
        compose(['[L3] x'] * 20)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :10 opens [L3] refused by compose')
    case(not OL[20701].startswith('[K7] '), 'PLANTED (negative): the line before :20703 does not open [K7] (the check of :20703 can fail)')
    print('b795 -- (R405)(9): THE LEDGER LINES FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
        print('### ### **LEDGER LINES 3 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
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
    bank = ['b795 -- (R405)(9): THE THREE LEDGER LINES [L1] TO [L3] APPENDED TO OPEN_TRAILS.md BY tools/b795_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ['  [%s] texts :%d%s -> OPEN_TRAILS.md :%d, sha256 %s' % (r['key'], r['texts_line'], " with THE SEAT'S FIGURES" if r['key'] == 'L1' else '', r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 3 ENTERED ; OPEN_TRAILS.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, n - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b795_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b795_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b795', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
