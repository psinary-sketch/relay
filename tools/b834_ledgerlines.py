# -*- coding: utf-8 -*-
"""tools/b834_ledgerlines.py -- b834, (R444)(9)(a): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
b833's ledger-lines tool under this act's name, carried by tools/standing/carry.py (b833 -> b834, R443 -> R444, --shifted) and set by
hand (Edit); its form kept; committed before its run. Its history before b834 stands in tools/b833_ledgerlines.py's docstring.

CHANGED FROM b833's: (a) the texts bank is data/b834_texts.txt, its line [L1] at :7, its sha256 opening 07498166. (b) THE SEAT'S
FIGURES, naming only what the banks show: the 42 keys of part 2 in seven papers by group, none returned; the re-pin reader's 486
dispositions SAME; the builder refusing none; the reader's scan with no hit, its keys control unable to fire and read by its planted
control; the 82 readings of (5)(d), 77 SAME and 5 DIFFERS; the refcompare's 24 DIFFERS among 165 rows, read at the gates; the search of
(7), 81 lines and no item, 2 beside; the seven gates with 6 items in four papers; the question of (6)(e) and its answer; the twenty
inside at a1c07ba7; the seven dated lines of ERRATA, read from data/b834_errata.json. (c) Five entries by their own read-back lines in
data/b834_safe.txt; EPS's and WSC's by the gated push capture, the next push moving main from each one's commit (e260b8c..cebbed0,
d5e11f0..10aebbc), their own read-backs having met an empty remote (events of the act). (d) The gated tree's check reads the seven
editions inside and none of their predecessors at the tip, and the predecessors inside before the entries (7b0ce998). (e) OPEN_TRAILS.md
ends at :21002, b833's line.

  python -X utf8 -I -u tools/b834_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b834_ledgerlines.txt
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
import b834_worklist as K   # noqa: E402
import b834_keys as KT      # noqa: E402
import b834_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b834_texts.txt')
TEXTS_SHA = '07498166'
AT = {'L1': 7}
SUFFIX = ' Entered at b834 under `(R444)`(9).'
OT = 'OPEN_TRAILS.md'
OT_END = 21002
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = 'a1c07ba7'
BEFORE = '7b0ce998'
INSIDE = tuple(GT.EDITIONS[k].split('/')[-1] for k in GT.ORDER)
GONE = tuple(GT.EARLIER[k] for k in GT.ORDER)
SEVEN = tuple(GT.ORDER)   # ### b834: the seven keys
ENTERED = 'ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.'
CAPTURE = 'data/b834_Leveled-Foundations-Safe_push-b834-safe_push_out.txt'
# ### the needles each bank must hold, and how many times, each the words of its bank's line
NEEDLES = {
    'data/b834_editions.txt': ('### ### **EDITIONS WRITTEN 7 OF 7, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 7 ; SOURCES UNCHANGED 7.**', 1),
    'data/b834_editions.txt#keys': ('KEYS 42 IN 7 PAPERS (GROUP U 34 ; VERSION 8) ; APPLIED 42 ; RETURNED UNDER (4)(b) 0 ; RETURNED UNDER (4)(d) 0 ; EDITIONS EQUAL TO PART 2 7, COMPOSED UNDER (4)(d) 0', 1),
    'data/b834_repin.txt': ('ROWS 358 ; DISPOSITIONS 486: SAME 486, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 1),
    'data/b834_builder_check.txt': ('THE SEVEN EDITIONS REFUSED 0, THE ACT GOES ON', 1),
    'data/b834_reader_scan.txt': ('THE PLANTED CONTROLS AS WANTED ; THE CONTROL OF (5)(c) AS WANTED ; TABLE D HITS 0 ; TABLE E STRINGS 0', 1),
    'data/b834_reader_scan.txt#cannot': ('CANNOT FIRE: NO KEY OF THIS ACT TAKES OUT A TOKEN OF THE FIVE KINDS -- READ BY THE PLANTED CONTROL BELOW', 1),
    'data/b834_sentences.txt': ('(5)(d): KEYS 34 (STATING A COMPILED THING 24, READ AT THREE PARTS ; STATING NONE 10, READ AT (i)) ; READINGS 82 ; SAME 77 ; DIFFERS 5 ; UNREAD 0', 1),
    'data/b834_refcompare.txt': ('PAPERS 7 ; ROWS 165 ; AGREES 14 ; DIFFERS 24 ;', 1),
    'data/b834_search.txt': ('(7): CP LINES 8, ITEMS 0, BESIDE 0 ; CT LINES 12, ITEMS 0, BESIDE 0 ; IB LINES 8, ITEMS 0, BESIDE 1 ; PA LINES 7, ITEMS 0, BESIDE 0 ; WS LINES 14, ITEMS 0, BESIDE 0 ; AL LINES 15, ITEMS 0, BESIDE 1 ; PS LINES 17, ITEMS 0, BESIDE 0 ; UNREAD 0', 1),
    'data/b834_author_answers.txt': ('"="Enter each, items carried (Recommended)"', 1),   # ### the RESULT line (:18); the option list (:10) holds the words too
    CAPTURE + '#EPS': ('   e260b8c..cebbed0  push-b834-safe -> main', 1),
    CAPTURE + '#WSC': ('   d5e11f0..10aebbc  push-b834-safe -> main', 1),
}
for _k in ('OPP', 'INV', 'PATHS', 'ALP', 'APTS'):
    NEEDLES['data/b834_safe.txt#%s' % _k] = (_k + ' ' + ENTERED, 1)
WANT_ITEMS = {'OPP': 1, 'EPS': 2, 'INV': 2, 'PATHS': 0, 'WSC': 0, 'ALP': 1, 'APTS': 0}
for _k in GT.ORDER:
    NEEDLES['data/b834_gate_read_%s.txt' % _k] = ('## THE ITEMS: %d -- ' % WANT_ITEMS[_k], 1)


def errata_figure():
    j = json.load(io.open(os.path.join(RELAY, 'data', 'b834_errata.json'), encoding='utf-8'))
    dl = [r for r in j['rows'] if r['item'].startswith('dated line ')]
    ents = [r for r in j['rows'] if r['item'].startswith('entry ')]
    return j, len(dl), len(ents)


def fig():
    _j, ndl, _ne = errata_figure()
    return (" THE SEAT'S FIGURES FROM THE BANKS at b834: the 42 keys of part 2 applied in the seven papers (group U 34, the version keys 8), "
            "none returned, each composition equal to part 2's digest (relay `data/b834_editions.txt`); the re-pin reader found each of the 486 "
            "citations of 358 rows the same at the tags they cite, at v0.61, v0.62 and v0.63 (relay `data/b834_repin.txt`), the map's "
            "builder in its check mode refused none of the seven editions (relay `data/b834_builder_check.txt`), and the reader's scan printed no "
            "hit over the twenty, its planted controls as wanted; its control on the keys of group U could not fire, none of the 34 taking out a "
            "token, and was read by its planted control instead (relay `data/b834_reader_scan.txt`). Of the 82 readings of the sentences the 34 keys "
            "of group U wrote, each set beside its row, 77 were the same and 5 differed, each a sentence naming the Dedekind zeta function or the "
            "field's zeta function beside a compiled statement without saying in that sentence that the identification is classical (relay "
            "`data/b834_sentences.txt`); the comparison of the reference lines printed 24 differences among 165 rows, each read at its paper's gate "
            "(relay `data/b834_refcompare.txt`); and the search of the seven editions printed 81 lines, none an item and 2 printed beside the items "
            "(relay `data/b834_search.txt`). The gates printed 6 items in four papers: one in the criterion paper, two in The Control at "
            "Discriminant −23, two in Invariance Barriers in Analytic Number Theory, five of these the differences of the sentences, and one in "
            "the paper on the Alpöge archive, a pointer to the re-cut opening of Which Structure Confines the Zeros? that no longer agrees with it; "
            "no item reads a key's sentence as saying more than its row. Paths to the Critical Line, Which Structure Confines the Zeros? and A Place "
            "to Stand entered by their gate reads alone; the four with items entered on the author's answer to the one question put, \"Enter each, "
            "items carried\" (relay `data/b834_put_1.json`, `data/b834_author_answers.txt`), the six items carried by the closing. The twenty "
            "stand inside the gated repository at its %s, the two maps rebuilt there (relay `data/b834_safe.txt`; the entries of The Control at "
            "Discriminant −23 and of Which Structure Confines the Zeros? read in the gated push capture, the next push moving main from each one's "
            "commit). The dated lines of ERRATA %d, and no entry filed (relay `data/b834_errata.txt`). No edition is struck." % (GATED, ndl))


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
        if '(R444)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b834_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    j, ndl, ne = errata_figure()
    case(j.get('act') == 'b834' and j.get('read_back') is True and ndl == 7 and ne == 0
         and git('cat-file', '-e', 'HEAD:data/b834_errata.json', repo=RELAY)[0] == 0,
         'the ERRATA bank committed at the relay`s HEAD, read back EQUAL, 7 dated lines, no entry filed')
    F = fig()
    paras = compose(L, F)
    D = dict(paras)
    case([k for k, _p in paras] == ['L1'], 'one paragraph: [L1]')
    case(all('b834' in p and '(R444)' in p for _k, p in paras), 'the paragraph names b834 and (R444)')
    case(all(SUFFIX not in D[k] for k in D), 'it does not take the suffix, naming (R444) in its own words')
    case(F in D['L1'], "[L1] takes its own THE SEAT'S FIGURES")
    case(len(INSIDE) == 7 and len(set(INSIDE)) == 7 and len(set(GONE)) == 7 and not set(INSIDE) & set(GONE),
         'seven editions and seven predecessors, none the same')
    for r, (needle, n) in NEEDLES.items():
        r = r.split('#')[0]
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        c = t.count(needle)
        case(c == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line %d time(s) (read %d)' % (r, n, c))
    items = 0
    for k in SEVEN:
        t = io.open(os.path.join(RELAY, 'data', 'b834_gate_read_%s.txt' % k), encoding='utf-8').read()
        il = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
        items += int(il[0].split()[3]) if len(il) == 1 else 999
    case(items == 6, 'the seven gates` lines THE ITEMS sum to 6 (read %d)' % items)
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode('utf-8').split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the seven editions and none of their predecessors' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n') and ot.count(b'\n') == OT_END,
         'OPEN_TRAILS.md ends with one line end, its last line :%d (wanted :%d, b833`s ledger line)' % (ot.count(b'\n'), OT_END))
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
    case(bad, 'PLANTED: a texts bank whose :7 opens [L2] refused by compose')
    before = git('ls-tree', '--name-only', BEFORE, repo=SAFE)[1].decode('utf-8').split(NL)
    case(all(n not in names for n in GONE) and all(n in before for n in GONE),
         'PLANTED (negative): the gated tree before the entries (%s) holds the predecessors and the tip not (the check can fail)' % BEFORE)
    print('b834 -- (R444)(9)(a): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b834 -- (R444)(9)(a): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b834_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b834_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b834_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b834', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
