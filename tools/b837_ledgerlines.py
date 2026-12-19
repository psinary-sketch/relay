# -*- coding: utf-8 -*-
"""tools/b837_ledgerlines.py -- b837, (R447)(9)(a) and (d): THE LEDGER LINES [L1] AND [L2] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
b837's own: carried from b836's and set by the Edit tool: the texts at a06a555e, [L1] at :10 and [L2] at :11; OPEN_TRAILS ending at
:21008; the gated tip 494fbfdc, 34827532 before; seventeen papers, five items; each needle b837's bank's own foot; [L2] given the sentence
of (3)(g) for NOT BUILT BY THE CLOSE from the build's committed bank. The words below are b836's as carried.
b835's ledger-lines tool under this act's name, carried by tools/standing/carry.py (data/b837_carry_ledgerlines.txt; b835 -> b837,
R445 -> R447, --shifted) and set by hand (Edit); its form kept; committed before its run. Its history before b835 stands in
tools/b833_ledgerlines.py's, tools/b834_ledgerlines.py's and tools/b835_ledgerlines.py's docstrings.

CHANGED FROM b835's: (a) the texts bank is data/b837_texts.txt, its line [L1] at :11, its sha256 opening 94691bbf. (b) THE SEAT'S
FIGURES, naming only what the banks show, each needle the words of its bank's own foot: the 439 keys of part 2 in twenty papers by group
(X 22, S 34, R 362, version 21), none returned; the re-pin reader's 767 dispositions of 590 rows SAME, every row of SIDE-explicit-formula at
v0.63; the builder refusing none; the reader's scan with no hit, its keys control unable to fire and read by its planted control; the 66
readings of (5)(d), 49 SAME, 17 NOT APPLICABLE and 0 DIFFERS; the refcompare's 42 DIFFERS among 316 rows, read at the gates; the search of
(7), 66 lines and no item, 0 beside, its earlier-tag count 46 equal to the navigator's; the twenty gates with no item, the places beside
counted from the gate reads' own lines; no question put; the twenty inside at the gated 34827532; the twenty dated lines of ERRATA, read
from data/b837_errata.json. (c) Twenty entries by their own read-back lines in data/b837_safe.txt. (d) The gated tree's check reads the
twenty editions inside and none of their predecessors at the tip, and the predecessors inside before the entries (ed271dba). (e)
OPEN_TRAILS.md ends at :21006, b835's line (read at the papers' HEAD dec20483).

  python -X utf8 -I -u tools/b837_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b837_ledgerlines.txt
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
import b837_worklist as K   # noqa: E402
import b837_keys as KT      # noqa: E402
import b837_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b837_texts.txt')
TEXTS_SHA = 'a06a555e'
AT = {'L1': 10, 'L2': 11}   # ### b837: [L1] at the texts' :10 and [L2] at :11 (Grep, 21:5xZ); [L2] is (9)(d)'s line for the order
SUFFIX = ' Entered at b837 under `(R447)`(9).'
OT = 'OPEN_TRAILS.md'
OT_END = 21008   # ### b837: b836's ledger line, read at the papers' HEAD bb37a1f1 (scratch l9read837.py)
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = '494fbfdc'   # ### b837: the gated tip after the seventeenth entry and the maps
BEFORE = '34827532'   # ### b837: the gated tip before this act's entries
BUILD = os.path.join(RELAY, 'data', 'b837_zeta23_build.txt')
ITEMED = ('APTS', 'EXCL', 'SEVEN', 'OPP', 'WSC')
INSIDE = tuple(GT.EDITIONS[k].split('/')[-1] for k in GT.ORDER)
GONE = tuple(GT.EARLIER[k] for k in GT.ORDER)
SEVEN = tuple(GT.ORDER)   # ### b837: the seventeen keys (the name kept from b834's form)
ENTERED = 'ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.'
BESIDE_RX = re.compile(r'^## PRINTED BESIDE THE ITEMS FOR THE NAVIGATOR \(no item\): (\d+)\s*$')
# ### the needles each bank must hold, and how many times, each the words of its bank's line (read by Grep at 07:3xZ, each foot)
NEEDLES = {
    'data/b837_editions.txt': ('### ### **EDITIONS WRITTEN 17 OF 17, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 17 ; SOURCES UNCHANGED 17.**', 1),
    'data/b837_editions.txt#keys': ('KEYS 76 IN 17 PAPERS (GROUP Y 58 ; VERSION 18) ; APPLIED 76 ; RETURNED UNDER (4)(b) 0 ; RETURNED UNDER (4)(d) 0 ; EDITIONS EQUAL TO PART 2 17, COMPOSED UNDER (4)(d) 0', 1),
    'data/b837_repin.txt': ('ROWS 528 ; DISPOSITIONS 687: SAME 687, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0 ; CITING ANOTHER TAG 0', 1),
    'data/b837_builder_check.txt': ('THE SEVENTEEN EDITIONS REFUSED 0, THE ACT GOES ON', 1),
    'data/b837_reader_scan.txt': ('THE PLANTED CONTROLS AS WANTED ; THE CONTROL OF (5)(c) AS WANTED ; TABLE D HITS 0 ; TABLE E STRINGS 0', 1),
    'data/b837_reader_scan.txt#cannot': ('CANNOT FIRE: NO KEY OF THIS ACT TAKES OUT A TOKEN OF THE FIVE KINDS -- READ BY THE PLANTED CONTROL BELOW', 1),
    'data/b837_sentences.txt': ('(5)(d): KEYS OF GROUP Y 58 ; READINGS 174 (THREE PARTS A KEY) ; SAME 89 ; DIFFERS 3 ; NOT APPLICABLE 82 (at (i) 27, at (ii) 55, counted apart) ; UNREAD 0', 1),
    'data/b837_refcompare.txt': ('PAPERS 17 ; ROWS 275 ; AGREES 22 ; DIFFERS 29 ;', 1),
    'data/b837_search.txt': ('; LINES 25 ; ITEMS 0 ; BESIDE 25 ; UNREAD 0 ;', 1),
    'data/b837_statements.txt': ('; STATEMENTS PRINTED 5 OF 5 ; NOT PRINTED 0 ; NAMED BY NO ROW 0 ; CONTROLS 13 OF 13 AS WANTED ; BANKED.**', 1),
}
for _k in GT.ORDER:
    NEEDLES['data/b837_safe.txt#%s' % _k] = ('### ### **' + _k + ' ' + ENTERED, 1)
WANT_ITEMS = dict((_k, 1 if _k in ITEMED else 0) for _k in GT.ORDER)
for _k in GT.ORDER:
    NEEDLES['data/b837_gate_read_%s.txt' % _k] = ('## THE ITEMS: %d -- ' % WANT_ITEMS[_k], 1)


def beside():
    """the places each gate read printed beside its items for the navigator, from its own line; None where the line stands not once"""
    out = {}
    for k in GT.ORDER:
        t = io.open(os.path.join(RELAY, 'data', 'b837_gate_read_%s.txt' % k), encoding='utf-8').read()
        m = [BESIDE_RX.match(l) for l in t.split(NL)]
        m = [x for x in m if x]
        out[k] = int(m[0].group(1)) if len(m) == 1 else None
    return out


def errata_figure():
    j = json.load(io.open(os.path.join(RELAY, 'data', 'b837_errata.json'), encoding='utf-8'))
    dl = [r for r in j['rows'] if r['item'].startswith('dated line ')]
    ents = [r for r in j['rows'] if r['item'].startswith('entry ')]
    return j, len(dl), len(ents)


def build_figure():
    """b837: the build's bank as committed: modules built, seconds of calls, the module it stands at and its stops at the hold"""
    t = io.open(BUILD, encoding='utf-8').read()
    calls = [l.split(' | ') for l in t.split(NL) if l.startswith('CALL | ')]
    built = [c for c in calls if c[-1].strip() == 'BUILT']
    secs = sum(int(c[4].split()[0]) for c in calls)
    last = calls[-1][2] if calls else None
    stops = sum(1 for c in calls if c[2] == last and c[-1].strip() == 'STOPPED AT THE HOLD')
    return len(built), secs, last, stops


def fig():
    _j, ndl, _ne = errata_figure()
    B = beside()
    nb = sum(v for v in B.values() if v is not None)
    pb = sum(1 for v in B.values() if v)
    return (" THE SEAT'S FIGURES FROM THE BANKS at b837: the 76 keys of part 2 applied in the seventeen papers (group Y 58, the version keys "
            "18), none returned, each composition equal to part 2's digest (relay `data/b837_editions.txt`); the criterion paper's edition prints "
            "the five statements whole, each copied from the kernel at the tag of its row, its control equal (relay `data/b837_statements.txt`); "
            "the re-pin reader found each of the 687 citations of 528 rows the same, and every row of SIDE-explicit-formula cited at v0.63 and "
            "none at another tag (relay `data/b837_repin.txt`), the map's builder in its check mode refused none of the seventeen editions (relay "
            "`data/b837_builder_check.txt`), and the reader's scan printed no hit over the twenty, its planted controls as wanted; its control on "
            "the keys of group Y could not fire, none of the 58 taking out a token, and was read by its planted control instead (relay "
            "`data/b837_reader_scan.txt`). Of the 174 readings of the cells, sentences and entries the 58 keys of group Y wrote, each set beside "
            "its row and beside the kernel, 89 were the same, 82 were not applicable, counted apart, and 3 differed, each read at its paper's "
            "gate (relay `data/b837_sentences.txt`); the comparison of the reference lines printed 29 differences among 275 rows, each read at its "
            "paper's gate (relay `data/b837_refcompare.txt`); and the search of the twenty printed 25 lines, none an item and each printed beside "
            "the items for the navigator (relay `data/b837_search.txt`). The gates printed one item in each of five papers (A Place to Stand, The "
            "Exclusion Argument for ξ(s), The Instructions in the Specification of ξ(s), the criterion paper and Which Structure Confines the "
            "Zeros?), and %d places beside the items for the navigator in %d gate reads; twelve papers entered by their gate reads alone, and the "
            "five on the author's answer to the one question of (6)(e), \"Enter each, items carried\", their items carried by the closing to the "
            "navigator. The seventeen stand inside the gated repository at its %s, twenty papers there, the two maps rebuilt at the last entry "
            "(relay `data/b837_safe.txt`). The dated lines of ERRATA %d, and no entry filed (relay `data/b837_errata.txt`). No edition is struck."
            % (nb, pb, GATED, ndl))


def fig2():
    nb, secs, last, stops = build_figure()
    return (" THE SEAT'S SENTENCE FOR THE OUTCOME, at the write of this line: NOT BUILT BY THE CLOSE. The clone at its commit 3635e748 and its "
            "cache were found where the order keeps them; the closure of Zeta23.FinalMult counted 135 modules, 4 built at b628 and 131 to build. "
            "One module a call, in dependency order, under the hold of 2,560 MB, %d of the 131 were built at this act, in %d seconds of calls; "
            "the build stands at %s, which stopped at the hold %d times, each call stopped by its own process and the module tried again alone, "
            "the driver waiting for memory before the next try. The modules built are kept in the clone, outside every repository. The order "
            "stays open with %s named, and the next act continues from it; no axiom was printed, the closure not being built. No paper took a "
            "word of the build." % (nb, secs, last, stops, last))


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
        p = line + F[k]   # ### b837: F a dict, one figures' text a line
        if '(R447)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b837_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    j, ndl, ne = errata_figure()
    case(j.get('act') == 'b837' and j.get('read_back') is True and ndl == 17 and ne == 0
         and git('cat-file', '-e', 'HEAD:data/b837_errata.json', repo=RELAY)[0] == 0,
         'the ERRATA bank committed at the relay`s HEAD, read back EQUAL, 17 dated lines, no entry filed')
    B = beside()
    case(all(v is not None for v in B.values()) and len(B) == 17 and sum(B.values()) == 10 and sum(1 for v in B.values() if v) == 7,
         'each of the seventeen gate reads holds its line PRINTED BESIDE once: %s, sum %d (wanted 10 in 7)' % (B, sum(v or 0 for v in B.values())))
    nbm, secs, last, stops = build_figure()
    case(git('cat-file', '-e', 'HEAD:data/b837_zeta23_build.txt', repo=RELAY)[0] == 0 and nbm == 19 and secs == 7930
         and last == 'Zeta23.Taper.Norms' and stops == 6,
         'the build`s bank committed: built %d (wanted 19), seconds %d (wanted 7930, its foot), at %s (wanted Zeta23.Taper.Norms), stops %d (wanted 6)'
         % (nbm, secs, last, stops))
    case(BESIDE_RX.match('## PRINTED BESIDE THE ITEMS FOR THE NAVIGATOR (no item): 3') and not BESIDE_RX.match('## PRINTED BESIDE THE ITEMS: 3'),
         'PLANTED: the beside line read in its own words, another form not')
    F = {'L1': fig(), 'L2': fig2()}
    paras = compose(L, F)
    D = dict(paras)
    case([k for k, _p in paras] == ['L1', 'L2'], 'two paragraphs: [L1], [L2]')
    case(all('b837' in p and '(R447)' in p for _k, p in paras), 'each paragraph names b837 and (R447)')
    case(all(SUFFIX not in D[k] for k in D), 'neither takes the suffix, each naming (R447) in its own words')
    case(F['L1'] in D['L1'] and F['L2'] in D['L2'], "each takes its own THE SEAT'S FIGURES or sentence")
    case(D['L2'].startswith('[L2] `W-ORD-ZETA23-SERIAL-BUILD`') and 'NOT BUILT BY THE CLOSE' in D['L2'],
         '[L2] names the order at its head and gives the sentence of (3)(g) for NOT BUILT BY THE CLOSE')
    case(len(INSIDE) == 17 and len(set(INSIDE)) == 17 and len(set(GONE)) == 17 and not set(INSIDE) & set(GONE),
         'seventeen editions and seventeen predecessors, none the same')
    for r, (needle, n) in NEEDLES.items():
        r = r.split('#')[0]
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        c = t.count(needle)
        case(c == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line %d time(s) (read %d)' % (r, n, c))
    items = 0
    for k in SEVEN:
        t = io.open(os.path.join(RELAY, 'data', 'b837_gate_read_%s.txt' % k), encoding='utf-8').read()
        il = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
        items += int(il[0].split()[3]) if len(il) == 1 else 999
    case(items == 5, 'the seventeen gates` lines THE ITEMS sum to 5 (read %d)' % items)
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode('utf-8').split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the seventeen editions and none of their predecessors' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n') and ot.count(b'\n') == OT_END,
         'OPEN_TRAILS.md ends with one line end, its last line :%d (wanted :%d, b835`s ledger line)' % (ot.count(b'\n'), OT_END))
    ots = ot.decode('utf-8')
    case(all(p.split(' (relay')[0][:90] not in ots for _k, p in paras), 'no line already in OPEN_TRAILS.md (its first 90 characters found in none)')
    add = ''.join(NL + p + NL for _k, p in paras)
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 4, 'the file a prefix of the composition, 4 line ends added (2 paragraphs, '
         'each after one blank line)')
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
    print('b837 -- (R447)(9)(a): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b837 -- (R447)(9)(a), (d): THE LEDGER LINES [L1] AND [L2] APPENDED TO OPEN_TRAILS.md BY tools/b837_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 2 ENTERED ; OPEN_TRAILS.md :%d AND :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, first + 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b837_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b837_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b837', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
