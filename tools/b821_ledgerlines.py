# -*- coding: utf-8 -*-
"""tools/b821_ledgerlines.py -- b821, (R431)(9)(a): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
b820's ledger-lines tool under this act's name ((R431)(2)(da)), written whole for this act by the Write tool; its form kept; committed
before its run.

CHANGED FROM b820's: (a) the texts bank is data/b821_texts.txt, its line [L1] at :104, its sha256 opening 352b3fa8. (b) THE SEAT'S FIGURES,
naming only what the banks show: the 23 keys of part 2 in ten papers by group, none returned, each composition equal to part 2's digest;
the re-pin reader's dispositions SAME; the builder refusing none; the reader's scan with no hit and its planted control; the eight rows of
(7) each HELD THERE; the seven gates printing no item and their entries without a question; the three with one item each, entered on the
author's answer to the question of (6)(e); the twenty inside the gated repository at cf3b29ad; the dated lines of ERRATA with [D1] and the
entries filed, read from data/b821_errata.json. (c) The sources of the figures each read at the relay's HEAD, holding its disposition line
as many times as stated, each needle the words of its bank's line. (d) The gated tree's check reads the ten editions inside and none of
their predecessors at the tip, and the predecessors inside before the entries (da3f3b6f). (e) No script copy at this act: its needle gone.

  python -X utf8 -I -u tools/b821_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b821_ledgerlines.txt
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
import b821_worklist as K   # noqa: E402
import b821_keys as KT      # noqa: E402
import b821_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b821_texts.txt')
TEXTS_SHA = '352b3fa8'
AT = {'L1': 104}
SUFFIX = ' Entered at b821 under `(R431)`(9).'
OT = 'OPEN_TRAILS.md'
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = 'cf3b29ad'
BEFORE = 'da3f3b6f'
INSIDE = tuple(GT.EDITIONS[k].split('/')[-1] for k in GT.ORDER)
GONE = tuple(GT.EARLIER[k] for k in GT.ORDER)
THREE = ('INV', 'BAL', 'EXCL')
ENTERED = 'ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.'
# ### the needles each bank must hold, and how many times, each the words of its bank's line; the dispositions the figures sentence states
NEEDLES = {
    'data/b821_editions.txt': ('### ### **EDITIONS WRITTEN 10 OF 10, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 10 ; SOURCES UNCHANGED 10.**', 1),
    'data/b821_editions.txt#keys': ('KEYS 23 IN 10 PAPERS (GROUP P 8 ; GROUP M 4 ; VERSION 11) ; APPLIED 23 ; RETURNED UNDER (4)(b) 0 ; RETURNED UNDER (4)(d) 0 ; EDITIONS EQUAL TO PART 2 10, COMPOSED UNDER (4)(d) 0', 1),
    'data/b821_repin.txt': ('ROWS 362 ; DISPOSITIONS 429: SAME 429, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0 ; CITING ANOTHER TAG 0', 1),
    'data/b821_builder_check.txt': ('THE TEN EDITIONS REFUSED 0, THE ACT GOES ON', 1),
    'data/b821_reader_scan2.txt': ('THE PLANTED CONTROL OF (5)(c) OVER THE TWENTY AS THEY STAND INSIDE NOW: PAPERS 20 ; TOKENS 100, FOUND AT THEIR LINES 100 ; AS WANTED.', 1),
    'data/b821_reader_scan2.txt#hits': ('TABLE D HITS 0 ; TABLE E STRINGS 0', 1),
    'data/b821_rows7.txt': ('NOT HELD THERE 0 ; (N4) IN ITS OPENING PART HOLDS.', 1),
    'data/b821_author_answers.txt': ('Do the three enter the gated repository?"="Enter each, items carried (Recommended)"', 1),
}
for _k in GT.ORDER:
    NEEDLES['data/b821_safe.txt#%s' % _k] = ('%s %s' % (_k, ENTERED), 1)
    if _k not in THREE:
        NEEDLES['data/b821_gate_read_%s.txt' % _k] = ('## THE ITEMS: 0 ', 1)


def errata_figure():
    j = json.load(io.open(os.path.join(RELAY, 'data', 'b821_errata.json'), encoding='utf-8'))
    ents = [r for r in j['rows'] if r['item'].startswith('entry ')]
    dl = [r for r in j['rows'] if r['item'].startswith('dated line ')]
    nf = sum(1 for r in ents if r.get('filed'))
    return j, len(dl), nf, len(ents)


def fig():
    _j, ndl, nf, ne = errata_figure()
    return (" THE SEAT'S FIGURES FROM THE BANKS at b821: the 23 keys of part 2 applied in the ten papers (group P 8, group M 4, the version "
            "keys 11), none returned, each composition equal to part 2's digest (relay `data/b821_editions.txt`); the re-pin reader found each "
            "of the 429 citations of 362 rows the same at the tags they cite (relay `data/b821_repin.txt`), the map's builder in its check mode "
            "refused no row (relay `data/b821_builder_check.txt`), and the reader's scan printed no hit over the twenty, its planted control "
            "finding each of its 100 tokens at its line (relay `data/b821_reader_scan2.txt`); the eight statements of `(R431)`(7) each read "
            "HELD THERE at the place named (relay `data/b821_rows7.txt`). The gates of seven editions printed no item and each entered without a "
            "question; the gates of three printed one item each, and on the author's answer to the question of `(R431)`(6)(e) the three "
            "entered, their items carried to a short papers act (relay `data/b821_author_answers.txt`); the twenty stand inside the gated "
            "repository at its %s (relay `data/b821_safe.txt`). The dated lines of ERRATA %d, [D1] among them, and its entries filed %d of %d "
            "(relay `data/b821_errata.txt`). No edition is struck or carried." % (GATED, ndl, nf, ne))


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def compose(L, F):
    """the one paragraph from the texts' lines L, [L1], with its figures F"""
    out = []
    for k in sorted(AT, key=lambda x: int(x[1:])):
        line = L[AT[k] - 1]
        if not line.startswith('[%s] ' % k):
            raise SystemExit('### THE TEXTS :%d DO NOT OPEN [%s]' % (AT[k], k))
        p = line + F
        if '(R431)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b821_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    j, ndl, nf, ne = errata_figure()
    case(j.get('act') == 'b821' and j.get('read_back') is True and ndl == 11 and ne == 4
         and git('cat-file', '-e', 'HEAD:data/b821_errata.json', repo=RELAY)[0] == 0,
         'the ERRATA bank committed at the relay`s HEAD, read back EQUAL, 10 dated lines and [D1], and 4 entries disposed (%d filed)' % nf)
    F = fig()
    paras = compose(L, F)
    D = dict(paras)
    case([k for k, _p in paras] == ['L1'], 'one paragraph: [L1]')
    case(all('b821' in p and '(R431)' in p for _k, p in paras), 'the paragraph names b821 and (R431)')
    case(all(SUFFIX not in D[k] for k in D), 'it does not take the suffix, naming (R431) in its own words')
    case(F in D['L1'], "[L1] takes its own THE SEAT'S FIGURES")
    case(len(INSIDE) == 10 and len(set(INSIDE)) == 10 and len(set(GONE)) == 10 and not set(INSIDE) & set(GONE),
         'ten editions and ten predecessors, none the same')
    for r, (needle, n) in NEEDLES.items():
        r = r.split('#')[0]
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        case(t.count(needle) == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line %d time(s) (read %d)' % (r, n, t.count(needle)))
    items = 0
    for k in THREE:
        t = io.open(os.path.join(RELAY, 'data', 'b821_gate_read_%s.txt' % k), encoding='utf-8').read()
        il = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
        items += int(il[0].split()[3]) if len(il) == 1 else 999
    case(items == 3, 'the three gates` lines THE ITEMS sum to three (read %d)' % items)
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode('utf-8').split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the ten editions and none of their predecessors' % GATED)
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
        compose(['[L2] x'] * 120, F)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :104 opens [L2] refused by compose')
    before = git('ls-tree', '--name-only', BEFORE, repo=SAFE)[1].decode('utf-8').split(NL)
    case(all(n not in names for n in GONE) and all(n in before for n in GONE),
         'PLANTED (negative): the gated tree before the entries (%s) holds the predecessors and the tip not (the check can fail)' % BEFORE)
    print('b821 -- (R431)(9)(a): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b821 -- (R431)(9)(a): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b821_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b821_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b821_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b821', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
