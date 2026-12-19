# -*- coding: utf-8 -*-
"""tools/b836_ledgerlines.py -- b836, (R446)(9)(a): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
b835's ledger-lines tool under this act's name, carried by tools/standing/carry.py (data/b836_carry_ledgerlines.txt; b835 -> b836,
R445 -> R446, --shifted) and set by hand (Edit); its form kept; committed before its run. Its history before b835 stands in
tools/b833_ledgerlines.py's, tools/b834_ledgerlines.py's and tools/b835_ledgerlines.py's docstrings.

CHANGED FROM b835's: (a) the texts bank is data/b836_texts.txt, its line [L1] at :11, its sha256 opening 94691bbf. (b) THE SEAT'S
FIGURES, naming only what the banks show, each needle the words of its bank's own foot: the 439 keys of part 2 in twenty papers by group
(X 22, S 34, R 362, version 21), none returned; the re-pin reader's 767 dispositions of 590 rows SAME, every row of SIDE-explicit-formula at
v0.63; the builder refusing none; the reader's scan with no hit, its keys control unable to fire and read by its planted control; the 66
readings of (5)(d), 49 SAME, 17 NOT APPLICABLE and 0 DIFFERS; the refcompare's 42 DIFFERS among 316 rows, read at the gates; the search of
(7), 66 lines and no item, 0 beside, its earlier-tag count 46 equal to the navigator's; the twenty gates with no item, the places beside
counted from the gate reads' own lines; no question put; the twenty inside at the gated 34827532; the twenty dated lines of ERRATA, read
from data/b836_errata.json. (c) Twenty entries by their own read-back lines in data/b836_safe.txt. (d) The gated tree's check reads the
twenty editions inside and none of their predecessors at the tip, and the predecessors inside before the entries (ed271dba). (e)
OPEN_TRAILS.md ends at :21006, b835's line (read at the papers' HEAD dec20483).

  python -X utf8 -I -u tools/b836_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b836_ledgerlines.txt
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
import b836_worklist as K   # noqa: E402
import b836_keys as KT      # noqa: E402
import b836_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b836_texts.txt')
TEXTS_SHA = '94691bbf'
AT = {'L1': 11}
SUFFIX = ' Entered at b836 under `(R446)`(9).'
OT = 'OPEN_TRAILS.md'
OT_END = 21006
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = '34827532'
BEFORE = 'ed271dba'
INSIDE = tuple(GT.EDITIONS[k].split('/')[-1] for k in GT.ORDER)
GONE = tuple(GT.EARLIER[k] for k in GT.ORDER)
SEVEN = tuple(GT.ORDER)   # ### b836: the twenty keys (the name kept from b834's form)
ENTERED = 'ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.'
BESIDE_RX = re.compile(r'^## PRINTED BESIDE THE ITEMS FOR THE NAVIGATOR \(no item\): (\d+)\s*$')
# ### the needles each bank must hold, and how many times, each the words of its bank's line (read by Grep at 07:3xZ, each foot)
NEEDLES = {
    'data/b836_editions.txt': ('### ### **EDITIONS WRITTEN 20 OF 20, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 20 ; SOURCES UNCHANGED 20.**', 1),
    'data/b836_editions.txt#keys': ('KEYS 439 IN 20 PAPERS (GROUP X 22 ; GROUP S 34 ; GROUP R 362 ; VERSION 21) ; APPLIED 439 ; RETURNED UNDER (4)(b) 0 ; RETURNED UNDER (4)(d) 0 ; EDITIONS EQUAL TO PART 2 20, COMPOSED UNDER (4)(d) 0', 1),
    'data/b836_repin.txt': ('ROWS 590 ; DISPOSITIONS 767: SAME 767, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0 ; CITING ANOTHER TAG 0', 1),
    'data/b836_builder_check.txt': ('THE TWENTY EDITIONS REFUSED 0, THE ACT GOES ON', 1),
    'data/b836_reader_scan.txt': ('THE PLANTED CONTROLS AS WANTED ; THE CONTROL OF (5)(c) AS WANTED ; TABLE D HITS 0 ; TABLE E STRINGS 0', 1),
    'data/b836_reader_scan.txt#cannot': ('CANNOT FIRE: NO KEY OF THIS ACT TAKES OUT A TOKEN OF THE FIVE KINDS -- READ BY THE PLANTED CONTROL BELOW', 1),
    'data/b836_sentences.txt': ('(5)(d): KEYS OF GROUP X 22 ; READINGS 66 (THREE PARTS A KEY) ; SAME 49 ; DIFFERS 0 ; NOT APPLICABLE 17 (at (ii), counted apart) ; UNREAD 0', 1),
    'data/b836_refcompare.txt': ('PAPERS 20 ; ROWS 316 ; AGREES 30 ; DIFFERS 42 ;', 1),
    'data/b836_search.txt': ('; LINES 66 ; EARLIER TAG 46 (THE NAVIGATOR 46) ; ITEMS 0 ; BESIDE 0 ; UNREAD 0 ; (N5) HOLDS.**', 1),
}
for _k in GT.ORDER:
    NEEDLES['data/b836_safe.txt#%s' % _k] = ('### ### **' + _k + ' ' + ENTERED, 1)
WANT_ITEMS = dict((_k, 0) for _k in GT.ORDER)
for _k in GT.ORDER:
    NEEDLES['data/b836_gate_read_%s.txt' % _k] = ('## THE ITEMS: %d -- ' % WANT_ITEMS[_k], 1)


def beside():
    """the places each gate read printed beside its items for the navigator, from its own line; None where the line stands not once"""
    out = {}
    for k in GT.ORDER:
        t = io.open(os.path.join(RELAY, 'data', 'b836_gate_read_%s.txt' % k), encoding='utf-8').read()
        m = [BESIDE_RX.match(l) for l in t.split(NL)]
        m = [x for x in m if x]
        out[k] = int(m[0].group(1)) if len(m) == 1 else None
    return out


def errata_figure():
    j = json.load(io.open(os.path.join(RELAY, 'data', 'b836_errata.json'), encoding='utf-8'))
    dl = [r for r in j['rows'] if r['item'].startswith('dated line ')]
    ents = [r for r in j['rows'] if r['item'].startswith('entry ')]
    return j, len(dl), len(ents)


def fig():
    _j, ndl, _ne = errata_figure()
    B = beside()
    nb = sum(v for v in B.values() if v is not None)
    pb = sum(1 for v in B.values() if v)
    return (" THE SEAT'S FIGURES FROM THE BANKS at b836: the 439 keys of part 2 applied in the twenty papers (group X 22, group S 34, group R "
            "362, the version keys 21), none returned, each composition equal to part 2's digest (relay `data/b836_editions.txt`); the re-pin "
            "reader found each of the 767 citations of 590 rows the same, and every row of SIDE-explicit-formula cited at v0.63 and none at another "
            "tag (relay `data/b836_repin.txt`), the map's builder in its check mode refused none of the twenty editions (relay "
            "`data/b836_builder_check.txt`), and the reader's scan printed no hit over the twenty, its planted controls as wanted; its control on "
            "the keys of groups X and S could not fire, none of the 56 taking out a token, and was read by its planted control instead (relay "
            "`data/b836_reader_scan.txt`). Of the 66 readings of the cells, sentences and entries the 22 keys of group X wrote, each set beside "
            "its row and beside the kernel at v0.63, 49 were the same, 17 were not applicable, the key naming no zeta function or product beside "
            "a compiled thing, and none differed (relay `data/b836_sentences.txt`); the comparison of the reference lines printed 42 differences "
            "among 316 rows, each read at its paper's gate (relay `data/b836_refcompare.txt`); and the search of the twenty editions printed 66 "
            "lines, none an item and none printed beside the items, 46 of them naming an earlier tag in a form that reads true, the navigator's "
            "count (relay `data/b836_search.txt`). The gates printed no item in any of the twenty papers, and %d places beside the items for the "
            "navigator in %d gate reads; each paper entered by its gate read alone, no question put. The twenty stand inside the gated repository "
            "at its %s, the two maps rebuilt there at the last entry (relay `data/b836_safe.txt`). The dated lines of ERRATA %d, and no entry "
            "filed (relay `data/b836_errata.txt`). No edition is struck." % (nb, pb, GATED, ndl))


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
        if '(R446)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b836_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    j, ndl, ne = errata_figure()
    case(j.get('act') == 'b836' and j.get('read_back') is True and ndl == 20 and ne == 0
         and git('cat-file', '-e', 'HEAD:data/b836_errata.json', repo=RELAY)[0] == 0,
         'the ERRATA bank committed at the relay`s HEAD, read back EQUAL, 20 dated lines, no entry filed')
    B = beside()
    case(all(v is not None for v in B.values()) and len(B) == 20,
         'each of the twenty gate reads holds its line PRINTED BESIDE once: %s, sum %d' % (B, sum(v or 0 for v in B.values())))
    case(BESIDE_RX.match('## PRINTED BESIDE THE ITEMS FOR THE NAVIGATOR (no item): 3') and not BESIDE_RX.match('## PRINTED BESIDE THE ITEMS: 3'),
         'PLANTED: the beside line read in its own words, another form not')
    F = fig()
    paras = compose(L, F)
    D = dict(paras)
    case([k for k, _p in paras] == ['L1'], 'one paragraph: [L1]')
    case(all('b836' in p and '(R446)' in p for _k, p in paras), 'the paragraph names b836 and (R446)')
    case(all(SUFFIX not in D[k] for k in D), 'it does not take the suffix, naming (R446) in its own words')
    case(F in D['L1'], "[L1] takes its own THE SEAT'S FIGURES")
    case(len(INSIDE) == 20 and len(set(INSIDE)) == 20 and len(set(GONE)) == 20 and not set(INSIDE) & set(GONE),
         'twenty editions and twenty predecessors, none the same')
    for r, (needle, n) in NEEDLES.items():
        r = r.split('#')[0]
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        c = t.count(needle)
        case(c == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line %d time(s) (read %d)' % (r, n, c))
    items = 0
    for k in SEVEN:
        t = io.open(os.path.join(RELAY, 'data', 'b836_gate_read_%s.txt' % k), encoding='utf-8').read()
        il = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
        items += int(il[0].split()[3]) if len(il) == 1 else 999
    case(items == 0, 'the twenty gates` lines THE ITEMS sum to 0 (read %d)' % items)
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode('utf-8').split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the twenty editions and none of their predecessors' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n') and ot.count(b'\n') == OT_END,
         'OPEN_TRAILS.md ends with one line end, its last line :%d (wanted :%d, b835`s ledger line)' % (ot.count(b'\n'), OT_END))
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
    print('b836 -- (R446)(9)(a): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b836 -- (R446)(9)(a): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b836_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b836_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b836_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b836', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
