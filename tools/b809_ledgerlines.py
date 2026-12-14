# -*- coding: utf-8 -*-
"""tools/b809_ledgerlines.py -- b809, (R419)(9)(a): THE TWO LEDGER LINES [L1] AND [L2] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
From tools/b806_ledgerlines.py, its form kept, under this act's name; written by the Write tool and committed before its run.

CHANGED FROM b806's: (a) the texts bank is data/b809_texts.txt (its lines :8 and :9). (b) (9)(a) says the lines' "figures and dispositions
set by the seat from the banks": each takes one sentence of the seat's after its words, THE SEAT'S FIGURES, naming only what the banks show --
for [L1] the Control's edition written by its 110 keys (groups F and R and its version key), none returned, the lines of the axioms file 14 of
14 within, the re-pin reader's 110 of 110 SAME at v0.60 and the builder refusing none, its gate read printing no item, its entry at the gated
repository, and where the seat's read of whether W-ORD-ZQ-FAMILY closes stands; for [L2] the two editions written by their 5 keys of group C
and their 3 version lines, none returned, each gate read printing no item, each entered. (c) Both lines name (R419) in their words; the
suffix is kept for a line that does not, and none takes it. (d) The axioms bank joins the figures' sources. Each paragraph ends with its
source.

  python -X utf8 -I -u tools/b809_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b809_ledgerlines.txt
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
import b809_worklist as K   # noqa: E402
import b809_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b809_texts.txt')
TEXTS_SHA = '5f868ab4109faa96'
AT = {'L1': 8, 'L2': 9}
SUFFIX = ' Entered at b809 under `(R419)`(9).'
OT = 'OPEN_TRAILS.md'
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = '47586653'
BEFORE = 'a47cd3c3'
INSIDE = ('THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_10.md', 'A_Place_to_Stand_v7_9.md', 'PATHS_TO_THE_CRITICAL_LINE_v1_12.md')
GONE = ('THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_9.md', 'A_Place_to_Stand_v7_8.md', 'PATHS_TO_THE_CRITICAL_LINE_v1_11.md')
KEYS = ('EPS', 'APTS', 'PATHS')
# ### the needles each bank must hold, and how many times; the dispositions the figures sentences state
NEEDLES = dict(('data/b809_gate_read_%s.txt' % k, ('## THE ITEMS: 0 -- ', 1)) for k in KEYS)
NEEDLES.update({
    'data/b809_safe.txt': ('ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.', 3),
    'data/b809_editions.txt': ('### ### **EDITIONS WRITTEN 3 OF 3, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 3 ; SOURCES UNCHANGED 3.**', 1),
    'data/b809_repin.txt': ('DISPOSITIONS 110: SAME 110, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 1),
    'data/b809_builder_check.txt': ('THE THREE REFUSED 0, THE ACT GOES ON', 1),
    'data/b809_axioms_read.txt': ('### ### **THE LINES OF (4)(c): 14 OF 14 WITHIN THE THREE STANDARD AXIOMS', 1),
})
FIG = {
    'L1': (" THE SEAT'S FIGURES FROM THE BANKS at b809: The Control at Discriminant −23 v1.10 written by its 110 keys of part 2 (group F 17, "
           "group R 92, its version line 1), none returned and none carried (relay `data/b809_editions.txt`), on the lines of the axioms file "
           "of (R419)(4)(c), 14 of 14 within the three standard axioms (relay `data/b809_axioms_read.txt`); the re-pin reader found each of "
           "its rows' 110 citations the same at v0.60 (relay `data/b809_repin.txt`) and the map's builder in its check mode refused no row "
           "(relay `data/b809_builder_check.txt`); its gate read printed no item (relay `data/b809_gate_read_EPS.txt`); it entered the gated "
           "repository without a question in v1.9's place, standing at its %s (relay `data/b809_safe.txt`). No edition is NOT WRITTEN or "
           "carried. The seat's read of whether W-ORD-ZQ-FAMILY closes with this line, on the order's body (OPEN_TRAILS :17716) and its line "
           "of b808 (:20948), stands in relay `data/b809_closing.txt`." % GATED),
    'L2': (" THE SEAT'S FIGURES FROM THE BANKS at b809: A Place to Stand v7.9 written by its three keys of group C and its two version "
           "lines, and Paths to the Critical Line v1.12 by its two keys of group C and its version line, none returned and none carried "
           "(relay `data/b809_editions.txt`); the gate read of each printed no item (relay `data/b809_gate_read_APTS.txt`, "
           "`data/b809_gate_read_PATHS.txt`); each entered the gated repository without a question in its predecessor's place (relay "
           "`data/b809_safe.txt`). Row T9 of A Place to Stand and row R9 of Paths to the Critical Line now give `structural_exhaustiveness_proved` "
           "the grade row M5 of Exhaustive Enumeration gives it."),
}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def compose(L):
    """the two paragraphs from the texts' lines L, in the order [L1], [L2]"""
    out = []
    for k in sorted(AT, key=lambda x: int(x[1:])):
        line = L[AT[k] - 1]
        if not line.startswith('[%s] ' % k):
            raise SystemExit('### THE TEXTS :%d DO NOT OPEN [%s]' % (AT[k], k))
        p = line + FIG.get(k, '')
        if '(R419)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b809_texts.txt` :%d)' % AT[k]))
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
    case([k for k, _p in paras] == ['L1', 'L2'], 'two paragraphs: [L1] and [L2] in order')
    case(all('b809' in p and '(R419)' in p for _k, p in paras), 'each paragraph names b809 and (R419)')
    case(all(SUFFIX not in D[k] for k in D), 'neither takes the suffix, each naming (R419) in its own words')
    case(FIG['L1'] in D['L1'] and FIG['L2'] in D['L2'] and FIG['L1'] not in D['L2'] and FIG['L2'] not in D['L1'],
         "[L1] and [L2] each take their own THE SEAT'S FIGURES")
    for r, (needle, n) in NEEDLES.items():
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        case(t.count(needle) == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line %d time(s)' % (r, n))
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode().split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the three editions and none of their predecessors' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n'), 'OPEN_TRAILS.md ends with one line end (its last paragraph :%d)' % ot.count(b'\n'))
    ots = ot.decode('utf-8')
    case(all(p.split(' (relay')[0][:90] not in ots for _k, p in paras), 'no line already in OPEN_TRAILS.md (its first 90 characters found in none)')
    add = ''.join(NL + p + NL for _k, p in paras)
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 4, 'the file a prefix of the composition, 4 line ends added (2 paragraphs, '
         'each after one blank line)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    try:
        compose(['[L2] x'] * 20)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :8 opens [L2] refused by compose')
    case(git('ls-tree', '--name-only', GATED, repo=SAFE)[1].decode().split(NL).count(GONE[0]) == 0
         and git('ls-tree', '--name-only', BEFORE, repo=SAFE)[1].decode().split(NL).count(GONE[0]) == 1,
         'PLANTED (negative): the gated tree before the entries (%s) holds v1.9 and the tip does not (the check can fail)' % BEFORE)
    print('b809 -- (R419)(9)(a): THE LEDGER LINES FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
        print('### ### **LEDGER LINES 2 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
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
    bank = ['b809 -- (R419)(9)(a): THE TWO LEDGER LINES [L1] AND [L2] APPENDED TO OPEN_TRAILS.md BY tools/b809_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 2 ENTERED ; OPEN_TRAILS.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, n - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b809_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b809_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b809', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
