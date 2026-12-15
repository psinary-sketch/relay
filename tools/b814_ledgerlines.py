# -*- coding: utf-8 -*-
"""tools/b814_ledgerlines.py -- b814, (R424)(9)(a): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
From tools/b812_ledgerlines.py, its form kept, under this act's name ((R424)(2)(cf)); written by the Write tool and committed before its run.

CHANGED FROM b812's: (a) the texts bank is data/b814_texts.txt, its one line [L1] at :8. (b) (9)(a) says the line's "figures and dispositions
set by the seat from the banks": it takes one sentence of the seat's after its words, THE SEAT'S FIGURES, naming only what the banks show --
the 464 keys of part 2 by group, none returned; nineteen editions equal to part 2's digests and the control paper's v1.11 at the composition
the author's word [W9] accepted; the re-pin reader's dispositions SAME over the nineteen and over v1.11; the builder over the twenty refusing
none; the gate of each of the twenty printing no item, the read by hand among its reads, and each entry without a question; the twenty
inside the gated repository at 318e0a5f. (c) The line names (R424) in its words; the suffix is kept for a line that does not. (d) The sources
of the figures each read at the relay's HEAD, holding its disposition line as many times as stated. The paragraph ends with its source.
(e) The gated tree's check reads the twenty editions inside and none of their predecessors at the tip, and the predecessors inside before
the entries (53f15d19).

  python -X utf8 -I -u tools/b814_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b814_ledgerlines.txt
                                                              and .json

No identifier or host form in what it appends (counted, never printed); no git write; nothing fetched. A control not as wanted holds the
whole write.
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b814_worklist as K   # noqa: E402
import b814_keys as KT      # noqa: E402
import b814_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b814_texts.txt')
TEXTS_SHA = '129ab0a8'
AT = {'L1': 8}
SUFFIX = ' Entered at b814 under `(R424)`(9).'
OT = 'OPEN_TRAILS.md'
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = '318e0a5f'
BEFORE = '53f15d19'
INSIDE = tuple(GT.EDITIONS[k].split('/')[-1] for k in GT.ORDER)
GONE = tuple(GT.EARLIER[k] for k in GT.ORDER)
# ### the needles each bank must hold, and how many times; the dispositions the figures sentence states
NEEDLES = dict(('data/b814_gate_read_%s.txt' % k, ('## THE ITEMS: 0', 1)) for k in GT.ORDER)
NEEDLES.update({
    'data/b814_safe.txt': ('ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.', 20),
    'data/b814_editions.txt': ('### ### **EDITIONS WRITTEN 19 OF 20, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 19 ; SOURCES UNCHANGED 19.**', 1),
    'data/b814_editions.txt#keys': ('KEYS 464 IN 20 PAPERS (GROUP F 52 ; GROUP R 362 ; GROUP S 29 ; VERSION 21) ; APPLIED 464 ; RETURNED UNDER (4)(b) 0', 1),
    'data/b814_editions.txt#synthetic': ('SYNTHETIC: INSERT-AFTER a line followed by a blank line goes after a blank line', 1),
    'data/b814_editions_accepted.txt': ('[W9]: THE CONTROL AT DISCRIMINANT -23 v1.11, KEYS 120 APPLIED 120 RETURNED 0', 1),
    'data/b814_repin.txt': ('ROWS 445 ; DISPOSITIONS 545: SAME 545, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 1),
    'data/b814_repin_accepted.txt': ('ROWS 113 ; DISPOSITIONS 121: SAME 121, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 1),
    'data/b814_builder_check_twenty.txt': ('THE TWENTY REFUSED 0, THE ACT GOES ON', 1),
})
FIG = {
    'L1': (" THE SEAT'S FIGURES FROM THE BANKS at b814: the 464 keys of part 2 applied in the twenty papers (group F 52, group R 362, group S 29, "
           "the version keys 21), none returned, the synthetic rows of (R424)(2)(cf) as wanted (relay `data/b814_editions.txt`); nineteen "
           "editions equal to part 2's digests, and The Control at Discriminant −23 v1.11 at the composition the author's word [W9] accepted in "
           "the place of part 2's digest, one blank line from it, held at first by (R424)(4)(a) (relay `data/b814_editions_accepted.txt`); "
           "the re-pin reader found each of the 545 citations of 445 rows of the nineteen, and each of the 121 of 113 rows of v1.11, the same "
           "at v0.61 (relay `data/b814_repin.txt`, `data/b814_repin_accepted.txt`), and the map's builder in its check mode refused no row of "
           "the twenty (relay `data/b814_builder_check_twenty.txt`). The gate read of each of the twenty printed no item, the read by hand of "
           "(R424)(6)(b) among its reads (relay `data/b814_gate_read_EPS.txt` and its nineteen companions), and each entered without a "
           "question in its predecessor's place; the twenty stand inside the gated repository at its %s (relay `data/b814_safe.txt`). No "
           "edition is struck or carried." % GATED),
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
        if '(R424)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b814_texts.txt` :%d)' % AT[k]))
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
    case(all('b814' in p and '(R424)' in p for _k, p in paras), 'the paragraph names b814 and (R424)')
    case(all(SUFFIX not in D[k] for k in D), 'it does not take the suffix, naming (R424) in its own words')
    case(FIG['L1'] in D['L1'], "[L1] takes its own THE SEAT'S FIGURES")
    case(len(INSIDE) == 20 and len(set(INSIDE)) == 20 and len(set(GONE)) == 20 and not set(INSIDE) & set(GONE),
         'twenty editions and twenty predecessors, none in both')
    for r, (needle, n) in NEEDLES.items():
        r = r.split('#')[0]
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        case(t.count(needle) == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line %d time(s)' % (r, n))
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode('utf-8').split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the twenty editions and none of their predecessors' % GATED)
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
    case(not any(len(c) > 4 for c in re.findall(r'\d+\.(\d+)', add)),
         'no figure with five or more places in what is appended (no value of a zero)')
    try:
        compose(['[L2] x'] * 20)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :8 opens [L2] refused by compose')
    before = git('ls-tree', '--name-only', BEFORE, repo=SAFE)[1].decode('utf-8').split(NL)
    case(all(n not in names for n in GONE) and all(n in before for n in GONE),
         'PLANTED (negative): the gated tree before the entries (%s) holds the twenty predecessors and the tip none (the check can fail)' % BEFORE)
    print('b814 -- (R424)(9)(a): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b814 -- (R424)(9)(a): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b814_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b814_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b814_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b814', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
