# -*- coding: utf-8 -*-
"""tools/b835_ledgerlines.py -- b835, (R445)(9)(a): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
b834's ledger-lines tool under this act's name, carried by tools/standing/carry.py (data/b835_carry_ledgerlines.txt; b834 -> b835,
R444 -> R445, --shifted) and set by hand (Edit); its form kept; committed before its run. Its history before b834 stands in
tools/b833_ledgerlines.py's and tools/b834_ledgerlines.py's docstrings.

CHANGED FROM b834's: (a) the texts bank is data/b835_texts.txt, its line [L1] at :9, its sha256 opening e77cddbe. (b) THE SEAT'S
FIGURES, naming only what the banks show: the 23 keys of part 2 in six papers by group, none returned; the re-pin reader's 442
dispositions SAME; the builder refusing none; the reader's scan with no hit, its keys control unable to fire and read by its planted
control; the 36 readings of (5)(d), 29 SAME, 7 VACUOUS and 0 DIFFERS; the refcompare's 1 DIFFERS among 116 rows, read at the gates; the
search of (7), 94 lines and no item, 3 beside; the six gates with no item; no question put; the twenty inside at ed271dba; the six dated
lines of ERRATA, read from data/b835_errata.json. (c) Six entries by their own read-back lines in data/b835_safe.txt, no empty remote
read met. (d) The gated tree's check reads the six editions inside and none of their predecessors at the tip, and the predecessors inside
before the entries (a1c07ba7). (e) OPEN_TRAILS.md ends at :21004, b834's line.

  python -X utf8 -I -u tools/b835_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b835_ledgerlines.txt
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
import b835_worklist as K   # noqa: E402
import b835_keys as KT      # noqa: E402
import b835_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b835_texts.txt')
TEXTS_SHA = 'e77cddbe'
AT = {'L1': 9}
SUFFIX = ' Entered at b835 under `(R445)`(9).'
OT = 'OPEN_TRAILS.md'
OT_END = 21004
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = 'ed271dba'
BEFORE = 'a1c07ba7'
INSIDE = tuple(GT.EDITIONS[k].split('/')[-1] for k in GT.ORDER)
GONE = tuple(GT.EARLIER[k] for k in GT.ORDER)
SEVEN = tuple(GT.ORDER)   # ### b835: the six keys (the name kept from b834's form)
ENTERED = 'ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.'
# ### the needles each bank must hold, and how many times, each the words of its bank's line
NEEDLES = {
    'data/b835_editions.txt': ('### ### **EDITIONS WRITTEN 6 OF 6, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 6 ; SOURCES UNCHANGED 6.**', 1),
    'data/b835_editions.txt#keys': ('KEYS 23 IN 6 PAPERS (GROUP W 16 ; VERSION 7) ; APPLIED 23 ; RETURNED UNDER (4)(b) 0 ; RETURNED UNDER (4)(d) 0 ; EDITIONS EQUAL TO PART 2 6, COMPOSED UNDER (4)(d) 0', 1),
    'data/b835_repin.txt': ('ROWS 315 ; DISPOSITIONS 442: SAME 442, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 1),
    'data/b835_builder_check.txt': ('THE SIX EDITIONS REFUSED 0, THE ACT GOES ON', 1),
    'data/b835_reader_scan.txt': ('THE PLANTED CONTROLS AS WANTED ; THE CONTROL OF (5)(c) AS WANTED ; TABLE D HITS 0 ; TABLE E STRINGS 0', 1),
    'data/b835_reader_scan.txt#cannot': ('CANNOT FIRE: NO KEY OF THIS ACT TAKES OUT A TOKEN OF THE FIVE KINDS -- READ BY THE PLANTED CONTROL BELOW', 1),
    'data/b835_sentences.txt': ('(5)(d): KEYS 16 (WITH A BODY SENTENCE 4, READ AT THREE PARTS ; OF A CELL ALONE 12, READ AT (i) AND (ii)) ; READINGS 36 ; SAME 29 ; VACUOUS 7 (at (ii), the key naming none of the names beside a compiled thing) ; DIFFERS 0 ; UNREAD 0', 1),
    'data/b835_refcompare.txt': ('PAPERS 6 ; ROWS 116 ; AGREES 0 ; DIFFERS 1 ;', 1),
    'data/b835_search.txt': ('(7): CP LINES 7, ITEMS 0, BESIDE 0 ; CT LINES 22, ITEMS 0, BESIDE 1 ; IB LINES 12, ITEMS 0, BESIDE 0 ; WS LINES 18, ITEMS 0, BESIDE 1 ; AL LINES 25, ITEMS 0, BESIDE 1 ; PS LINES 10, ITEMS 0, BESIDE 0 ; LINES 94 ; ITEMS 0 ; BESIDE 3 ; UNREAD 0', 1),
}
for _k in ('OPP', 'EPS', 'INV', 'WSC', 'ALP', 'APTS'):
    NEEDLES['data/b835_safe.txt#%s' % _k] = (_k + ' ' + ENTERED, 1)
WANT_ITEMS = {'OPP': 0, 'EPS': 0, 'INV': 0, 'WSC': 0, 'ALP': 0, 'APTS': 0}
for _k in GT.ORDER:
    NEEDLES['data/b835_gate_read_%s.txt' % _k] = ('## THE ITEMS: %d -- ' % WANT_ITEMS[_k], 1)


def errata_figure():
    j = json.load(io.open(os.path.join(RELAY, 'data', 'b835_errata.json'), encoding='utf-8'))
    dl = [r for r in j['rows'] if r['item'].startswith('dated line ')]
    ents = [r for r in j['rows'] if r['item'].startswith('entry ')]
    return j, len(dl), len(ents)


def fig():
    _j, ndl, _ne = errata_figure()
    return (" THE SEAT'S FIGURES FROM THE BANKS at b835: the 23 keys of part 2 applied in the six papers (group W 16, the version keys 7), "
            "none returned, each composition equal to part 2's digest (relay `data/b835_editions.txt`); the re-pin reader found each of the 442 "
            "citations of 315 rows the same at the tags they cite, at v0.61, v0.62 and v0.63 (relay `data/b835_repin.txt`), the map's "
            "builder in its check mode refused none of the six editions (relay `data/b835_builder_check.txt`), and the reader's scan printed no "
            "hit over the twenty, its planted controls as wanted; its control on the keys of group W could not fire, none of the 16 taking out a "
            "token, and was read by its planted control instead (relay `data/b835_reader_scan.txt`). Of the 36 readings of the sentences and cells "
            "the 16 keys of group W wrote, each set beside its row, 29 were the same, 7 were vacuous, the key naming no zeta function or product "
            "beside a compiled thing, and none differed (relay `data/b835_sentences.txt`); the comparison of the reference lines printed 1 "
            "difference among 116 rows, read at its paper's gate (relay `data/b835_refcompare.txt`); and the search of the six editions printed 94 "
            "lines, none an item and 3 printed beside the items (relay `data/b835_search.txt`). The gates printed no item in any of the six papers, "
            "and each entered by its gate read alone, no question put. The twenty stand inside the gated repository at its %s, the two maps "
            "rebuilt there at the last entry (relay `data/b835_safe.txt`). The dated lines of ERRATA %d, and no entry filed (relay "
            "`data/b835_errata.txt`). No edition is struck." % (GATED, ndl))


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
        if '(R445)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b835_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    j, ndl, ne = errata_figure()
    case(j.get('act') == 'b835' and j.get('read_back') is True and ndl == 6 and ne == 0
         and git('cat-file', '-e', 'HEAD:data/b835_errata.json', repo=RELAY)[0] == 0,
         'the ERRATA bank committed at the relay`s HEAD, read back EQUAL, 6 dated lines, no entry filed')
    F = fig()
    paras = compose(L, F)
    D = dict(paras)
    case([k for k, _p in paras] == ['L1'], 'one paragraph: [L1]')
    case(all('b835' in p and '(R445)' in p for _k, p in paras), 'the paragraph names b835 and (R445)')
    case(all(SUFFIX not in D[k] for k in D), 'it does not take the suffix, naming (R445) in its own words')
    case(F in D['L1'], "[L1] takes its own THE SEAT'S FIGURES")
    case(len(INSIDE) == 6 and len(set(INSIDE)) == 6 and len(set(GONE)) == 6 and not set(INSIDE) & set(GONE),
         'six editions and six predecessors, none the same')
    for r, (needle, n) in NEEDLES.items():
        r = r.split('#')[0]
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        c = t.count(needle)
        case(c == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line %d time(s) (read %d)' % (r, n, c))
    items = 0
    for k in SEVEN:
        t = io.open(os.path.join(RELAY, 'data', 'b835_gate_read_%s.txt' % k), encoding='utf-8').read()
        il = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
        items += int(il[0].split()[3]) if len(il) == 1 else 999
    case(items == 0, 'the six gates` lines THE ITEMS sum to 0 (read %d)' % items)
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode('utf-8').split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the six editions and none of their predecessors' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n') and ot.count(b'\n') == OT_END,
         'OPEN_TRAILS.md ends with one line end, its last line :%d (wanted :%d, b834`s ledger line)' % (ot.count(b'\n'), OT_END))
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
        compose(['[L2] x'] * 20, F)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :9 opens [L2] refused by compose')
    before = git('ls-tree', '--name-only', BEFORE, repo=SAFE)[1].decode('utf-8').split(NL)
    case(all(n not in names for n in GONE) and all(n in before for n in GONE),
         'PLANTED (negative): the gated tree before the entries (%s) holds the predecessors and the tip not (the check can fail)' % BEFORE)
    print('b835 -- (R445)(9)(a): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b835 -- (R445)(9)(a): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b835_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b835_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b835_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b835', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
