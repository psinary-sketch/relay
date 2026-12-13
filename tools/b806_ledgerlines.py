# -*- coding: utf-8 -*-
"""tools/b806_ledgerlines.py -- b806, (R416)(9)(a): THE TWO LEDGER LINES [L1] AND [L2] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
From tools/b803_ledgerlines.py, its form kept, under this act's name; written by the Write tool and committed before its run.

CHANGED FROM b803's: (a) the texts bank is data/b806_texts.txt (its lines :6 and :7), two lines and not three. (b) (9)(a) says the lines'
"figures and dispositions set by the seat from the banks": each takes one sentence of the seat's after its words, THE SEAT'S FIGURES,
naming only what the banks show -- for [L1] the Control's edition written by its 103 keys (groups T and R and its version key), none
returned, the re-pin reader's 98 of 98 SAME at v0.58 and the builder refusing none, its gate read printing no item, and its entry at the
gated repository; for [L2] the two editions written by their 8 keys, none returned, each gate read printing no item, each entered, and the
title of Chapter 16 and the word of Chapter 24 left standing. (c) Both lines name (R416) in their words; the suffix is kept for a line that
does not, and none takes it. (d) b803's checks of OPEN_TRAILS :20916 and FINDINGS :16834 to :16842 are dropped: [L1] and [L2] name no line
of either. Each paragraph ends with its source.

  python -X utf8 -I -u tools/b806_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b806_ledgerlines.txt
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
import b806_worklist as K   # noqa: E402
import b806_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b806_texts.txt')
TEXTS_SHA = '80c60e9b2478a290'
AT = {'L1': 6, 'L2': 7}
SUFFIX = ' Entered at b806 under `(R416)`(9).'
OT = 'OPEN_TRAILS.md'
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = 'a47cd3c3'
INSIDE = ('THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_9.md', 'A_Place_to_Stand_v7_8.md', 'PATHS_TO_THE_CRITICAL_LINE_v1_11.md')
GONE = ('THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_8.md', 'A_Place_to_Stand_v7_7.md', 'PATHS_TO_THE_CRITICAL_LINE_v1_10.md')
KEYS = ('EPS', 'APTS', 'PATHS')
# ### the needles each bank must hold, and how many times; the dispositions the figures sentences state
NEEDLES = dict(('data/b806_gate_read_%s.txt' % k, ('## THE ITEMS: 0 -- ', 1)) for k in KEYS)
NEEDLES.update({
    'data/b806_safe.txt': ('ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.', 3),
    'data/b806_editions.txt': ('### ### **EDITIONS WRITTEN 3 OF 3, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 3 ; SOURCES UNCHANGED 3.**', 1),
    'data/b806_repin.txt': ('DISPOSITIONS 98: SAME 98, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 1),
    'data/b806_builder_check.txt': ('THE THREE REFUSED 0, THE ACT GOES ON', 1),
})
FIG = {
    'L1': (" THE SEAT'S FIGURES FROM THE BANKS at b806: The Control at Discriminant −23 v1.9 written by its 103 keys of part 2 (group T 9, "
           "group R 93, its version line 1), none returned and none carried (relay `data/b806_editions.txt`); the re-pin reader found each "
           "of its rows' 98 citations the same at v0.58 (relay `data/b806_repin.txt`) and the map's builder in its check mode refused no "
           "row (relay `data/b806_builder_check.txt`); its gate read printed no item (relay `data/b806_gate_read_EPS.txt`); it entered "
           "the gated repository without a question in v1.8's place, standing at its %s (relay `data/b806_safe.txt`). No edition is "
           "NOT WRITTEN or carried." % GATED),
    'L2': (" THE SEAT'S FIGURES FROM THE BANKS at b806: A Place to Stand v7.8 written by its four keys and its two version lines, and "
           "Paths to the Critical Line v1.11 by its one key and its version line, none returned and none carried (relay "
           "`data/b806_editions.txt`); the gate read of each printed no item (relay `data/b806_gate_read_APTS.txt`, "
           "`data/b806_gate_read_PATHS.txt`); each entered the gated repository without a question in its predecessor's place (relay "
           "`data/b806_safe.txt`). The title of Chapter 16 and the word of Chapter 24 stand in v7.8 as in v7.7, on the author's word."),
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
        if '(R416)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b806_texts.txt` :%d)' % AT[k]))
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
    case(all('b806' in p and '(R416)' in p for _k, p in paras), 'each paragraph names b806 and (R416)')
    case(all(SUFFIX not in D[k] for k in D), 'neither takes the suffix, each naming (R416) in its own words')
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
    case(bad, 'PLANTED: a texts bank whose :6 opens [L2] refused by compose')
    case(git('ls-tree', '--name-only', GATED, repo=SAFE)[1].decode().split(NL).count(GONE[0]) == 0
         and git('ls-tree', '--name-only', '16354e7e', repo=SAFE)[1].decode().split(NL).count(GONE[0]) == 1,
         'PLANTED (negative): the gated tree before the entries (16354e7e) holds v1.8 and the tip does not (the check can fail)')
    print('b806 -- (R416)(9)(a): THE LEDGER LINES FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b806 -- (R416)(9)(a): THE TWO LEDGER LINES [L1] AND [L2] APPENDED TO OPEN_TRAILS.md BY tools/b806_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 2 ENTERED ; OPEN_TRAILS.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, n - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b806_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b806_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b806', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
