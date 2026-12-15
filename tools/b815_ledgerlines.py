# -*- coding: utf-8 -*-
"""tools/b815_ledgerlines.py -- b815, (R425)(9)(a): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
From tools/b814_ledgerlines.py, its form kept, under this act's name ((R425)(2)(ci)); written by the Write tool and committed before its run.

CHANGED FROM b814's: (a) the texts bank is data/b815_texts.txt, its line [L1] at :8. (b) (9)(a) says the line's "figures and dispositions
set by the seat from the banks": it takes one sentence of the seat's after its words, THE SEAT'S FIGURES, naming only what the banks show --
the 36 keys of part 2 by group, none returned, the seven compositions equal to part 2's digests; the read of (4)(e) in its case; the re-pin
reader's dispositions SAME over the seven; the builder over the seven refusing none; the gate of six printing no item and each entry without
a question, the gate of A Place to Stand printing 4 items and its entry on the author's answer to the one question of (6)(e), the items
carried; the seven inside the gated repository at b5b9459f. (c) The line names (R425) in its words; the suffix is kept for a line that does
not. (d) The sources of the figures each read at the relay's HEAD, holding its disposition line as many times as stated. The paragraph ends
with its source. (e) The gated tree's check reads the seven editions inside and none of their predecessors at the tip, and the predecessors
inside before the entries (318e0a5f).

  python -X utf8 -I -u tools/b815_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b815_ledgerlines.txt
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
import b815_worklist as K   # noqa: E402
import b815_keys as KT      # noqa: E402
import b815_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b815_texts.txt')
TEXTS_SHA = 'e5f58ba7'
AT = {'L1': 8}
SUFFIX = ' Entered at b815 under `(R425)`(9).'
OT = 'OPEN_TRAILS.md'
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = 'b5b9459f'
BEFORE = '318e0a5f'
INSIDE = tuple(GT.EDITIONS[k].split('/')[-1] for k in GT.ORDER)
GONE = tuple(GT.EARLIER[k] for k in GT.ORDER)
ANSWER = 'Does A Place to Stand v7.11 enter the gated repository?"="Enter it, items carried (Recommended)"'
# ### the needles each bank must hold, and how many times; the dispositions the figures sentence states
NEEDLES = dict(('data/b815_gate_read_%s.txt' % k, ('## THE ITEMS: 0', 1)) for k in GT.ORDER if k != 'APTS')
NEEDLES.update({
    'data/b815_gate_read_APTS.txt': ('## THE ITEMS: 4', 1),
    'data/b815_author_answers.txt': (ANSWER, 1),
    'data/b815_safe.txt': ('ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.', 7),
    'data/b815_editions.txt': ('### ### **EDITIONS WRITTEN 7 OF 7, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 7 ; SOURCES UNCHANGED 7.**', 1),
    'data/b815_editions.txt#keys': ('KEYS 36 IN 7 PAPERS (GROUP I 14 ; GROUP B 4 ; GROUP G 7 ; GROUP R 2 ; GROUP E 1 ; VERSION 8) ; APPLIED 36 ; RETURNED UNDER (4)(b) 0', 1),
    'data/b815_editions.txt#equal': ('EDITIONS EQUAL TO PART 2 7, COMPOSED UNDER (4)(d) 0', 1),
    'data/b815_editions.txt#synthetic': ('SYNTHETIC: INSERT-AFTER a line followed by a blank line goes after a blank line', 1),
    'data/b815_tate_read.txt': ('THE TEXT NAMES SO A THEOREM THAT IT DERIVES FROM ITS POISSON FORMULA FOR THE ADELES AND USES FOR THE FUNCTIONAL EQUATION.', 1),
    'data/b815_repin.txt': ('ROWS 290 ; DISPOSITIONS 336: SAME 336, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 1),
    'data/b815_builder_check.txt': ('THE SEVEN REFUSED 0, THE ACT GOES ON', 1),
})
FIG = {
    'L1': (" THE SEAT'S FIGURES FROM THE BANKS at b815: the 36 keys of part 2 applied in the seven papers (group I 14, group B 4, group G 7, "
           "group R 2, group E 1, the version keys 8), none returned, each of the seven compositions equal to part 2's digest, the synthetic "
           "rows of (R425)(2)(ci) as wanted (relay `data/b815_editions.txt`); the read of Tate's thesis at its text found the theorem it names "
           "for Riemann and Roch, derived from its Poisson formula for the adeles and used for the functional equation, and Invariance "
           "Barriers was written with group R (relay `data/b815_tate_read.txt`); the re-pin reader found each of the 336 citations of 290 rows "
           "of the seven the same at the tags they cite (relay `data/b815_repin.txt`), and the map's builder in its check mode refused no row "
           "of the seven (relay `data/b815_builder_check.txt`). The gate read of six of the seven printed no item, the read by hand of "
           "(R425)(6)(b) among its reads, and each entered without a question in its predecessor's place; the gate read of A Place to Stand "
           "printed 4 items, four sentences of the monograph's own that no key touched, calling the classes or their constraints independent "
           "of one another (its §15.1, §19.1, §28.4 and the view of the layers), and on the author's answer to the one question of (R425)(6)(e) "
           "it entered with the four carried to its next edition (relay `data/b815_gate_read_APTS.txt`, `data/b815_author_answers.txt`); the "
           "seven stand inside the gated repository at its %s (relay `data/b815_safe.txt`). No edition is struck or carried." % GATED),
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
        if '(R425)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b815_texts.txt` :%d)' % AT[k]))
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
    case(all('b815' in p and '(R425)' in p for _k, p in paras), 'the paragraph names b815 and (R425)')
    case(all(SUFFIX not in D[k] for k in D), 'it does not take the suffix, naming (R425) in its own words')
    case(FIG['L1'] in D['L1'], "[L1] takes its own THE SEAT'S FIGURES")
    case(len(INSIDE) == 7 and len(set(INSIDE)) == 7 and len(set(GONE)) == 7 and not set(INSIDE) & set(GONE),
         'seven editions and seven predecessors, none in both')
    for r, (needle, n) in NEEDLES.items():
        r = r.split('#')[0]
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        case(t.count(needle) == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line %d time(s)' % (r, n))
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode('utf-8').split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the seven editions and none of their predecessors' % GATED)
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
         'PLANTED (negative): the gated tree before the entries (%s) holds the seven predecessors and the tip none (the check can fail)' % BEFORE)
    print('b815 -- (R425)(9)(a): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for k, p in paras:
        print('  [%s] %d characters ; %s' % (k, len(p), p if mode != 'write' else p[:150]))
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
    bank = ['b815 -- (R425)(9)(a): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b815_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b815_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b815_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b815', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
