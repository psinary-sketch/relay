# -*- coding: utf-8 -*-
"""tools/b827_ledgerlines.py -- b827, (R437)(9)(a): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
b826's ledger-lines tool under this act's name, carried by tools/standing/carry.py (data/b827_carry_ledgerlines.txt; b826 -> b827,
R436 -> R437) and set by scratch mk_ledger827.py (exact replacements, each count printed); its form kept; committed before its run.

CHANGED FROM b826's: (a) the texts bank is data/b827_texts.txt, its line [L1] at :8, its sha256 opening 39a12ed6. (b) THE SEAT'S FIGURES,
naming only what the banks show: the 19 keys of part 2 in three papers by group, none returned, each composition equal to part 2's digest;
the re-pin reader's dispositions SAME; the builder refusing none; the reader's scan with no hit and its planted controls, its keys control
VACUOUS; the 23 readings of (5)(d) of the eleven repaired sentences, 21 SAME and 2 DIFFERS; the refcompare's one DIFFERS at a line no key
wrote; the three gates printing items 1, 1 and 0, the one question of (6)(e) and the author's answer, A Place to Stand by (6)(d); the
twenty inside the gated repository at ad802dd6; the three dated lines of ERRATA, no entry filed, read from data/b827_errata.json. (c) The
sources of the figures each read at the relay's HEAD, holding its disposition line as many times as stated. (d) The gated tree's check
reads the three editions inside and none of their predecessors at the tip, and the predecessors inside before the entries (4e86408c).
(e) OPEN_TRAILS.md ends at :20988, b826's line.

  python -X utf8 -I -u tools/b827_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b827_ledgerlines.txt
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
import b827_worklist as K   # noqa: E402
import b827_keys as KT      # noqa: E402
import b827_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b827_texts.txt')
TEXTS_SHA = '39a12ed6'
AT = {'L1': 8}
SUFFIX = ' Entered at b827 under `(R437)`(9).'
OT = 'OPEN_TRAILS.md'
OT_END = 20988
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = 'ad802dd6'
BEFORE = '4e86408c'
INSIDE = tuple(GT.EDITIONS[k].split('/')[-1] for k in GT.ORDER)
GONE = tuple(GT.EARLIER[k] for k in GT.ORDER)
THREE = ('WSC', 'ALP', 'APTS')
ENTERED = 'ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.'
# ### the needles each bank must hold, and how many times, each the words of its bank's line
NEEDLES = {
    'data/b827_editions.txt': ('### ### **EDITIONS WRITTEN 3 OF 3, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 3 ; SOURCES UNCHANGED 3.**', 1),
    'data/b827_editions.txt#keys': ('KEYS 19 IN 3 PAPERS (GROUP R 15 ; VERSION 4) ; APPLIED 19 ; RETURNED UNDER (4)(b) 0 ; RETURNED UNDER (4)(d) 0 ; EDITIONS EQUAL TO PART 2 3, COMPOSED UNDER (4)(d) 0', 1),
    'data/b827_repin.txt': ('ROWS 121 ; DISPOSITIONS 170: SAME 170, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0 ; CITING ANOTHER TAG 87', 1),
    'data/b827_builder_check.txt': ('THE THREE EDITIONS REFUSED 0, THE ACT GOES ON', 1),
    'data/b827_reader_scan.txt': ('THE PLANTED CONTROLS AS WANTED ; THE CONTROL OF (5)(c) AS WANTED ; TABLE D HITS 0 ; TABLE E STRINGS 0', 1),
    'data/b827_sentences.txt': ('(5)(d): SENTENCES 11 ; READINGS 23 ; SAME 21 ; DIFFERS 2 ; UNREAD 0', 1),
    'data/b827_refcompare.txt': ('PAPERS 3 ; ROWS 69 ; AGREES 0 ; DIFFERS 1', 1),
    'data/b827_author_answers.txt': ('Do the two enter the gated repository?"="Enter each, items carried (Recommended)"', 1),
}
WANT_ITEMS = {'WSC': 1, 'ALP': 1, 'APTS': 0}
for _k in GT.ORDER:
    NEEDLES['data/b827_safe.txt#%s' % _k] = ('%s %s' % (_k, ENTERED), 1)
    NEEDLES['data/b827_gate_read_%s.txt' % _k] = ('## THE ITEMS: %d -- in ' % WANT_ITEMS[_k], 1)


def errata_figure():
    j = json.load(io.open(os.path.join(RELAY, 'data', 'b827_errata.json'), encoding='utf-8'))
    dl = [r for r in j['rows'] if r['item'].startswith('dated line ')]
    ents = [r for r in j['rows'] if r['item'].startswith('entry ')]
    return j, len(dl), len(ents)


def fig():
    _j, ndl, _ne = errata_figure()
    return (" THE SEAT'S FIGURES FROM THE BANKS at b827: the 19 keys of part 2 applied in the three papers (group R 15, the version keys 4), "
            "none returned, each composition equal to part 2's digest (relay `data/b827_editions.txt`); the re-pin reader found each of the 170 "
            "citations of 121 rows the same at the tags they cite (relay `data/b827_repin.txt`), the map's builder in its check mode refused none "
            "of the three editions (relay `data/b827_builder_check.txt`), and the reader's scan printed no hit, its planted controls as wanted; "
            "its control on the keys of group R could not fire, none of the fifteen taking out a token, and is VACUOUS (relay "
            "`data/b827_reader_scan.txt`). Of the 23 readings of the eleven repaired sentences set beside their rows, 21 were the same and 2 "
            "differed, at AL-R4 and AL-R6, by the reading for \"classical\" in the same sentence (relay `data/b827_sentences.txt`); the read by "
            "hand at the gate held AL-R6, its two sentences read apart. The comparison of the reference lines printed one difference, at a line no "
            "key wrote (relay `data/b827_refcompare.txt`). The gates of the three editions printed items 1, 1 and 0: in Which Structure Confines "
            "the Zeros? a sentence gives the two signs of the coefficients of the logarithmic derivative of L(s, ψ) as in Lean, and in the paper on "
            "the Alpöge archive a sentence cites T33 for the Dedekind zeta function's form without saying the identification is classical; on the "
            "author's answer to the one question the two entered with their items carried to a short papers act (relay "
            "`data/b827_author_answers.txt`), A Place to Stand entered with no item, and the twenty stand inside the gated repository at its %s "
            "(relay `data/b827_safe.txt`). The dated lines of ERRATA %d, and no entry filed (relay `data/b827_errata.txt`). No edition is "
            "struck." % (GATED, ndl))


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
        if '(R437)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b827_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    j, ndl, ne = errata_figure()
    case(j.get('act') == 'b827' and j.get('read_back') is True and ndl == 3 and ne == 0
         and git('cat-file', '-e', 'HEAD:data/b827_errata.json', repo=RELAY)[0] == 0,
         'the ERRATA bank committed at the relay`s HEAD, read back EQUAL, 3 dated lines, no entry filed')
    F = fig()
    paras = compose(L, F)
    D = dict(paras)
    case([k for k, _p in paras] == ['L1'], 'one paragraph: [L1]')
    case(all('b827' in p and '(R437)' in p for _k, p in paras), 'the paragraph names b827 and (R437)')
    case(all(SUFFIX not in D[k] for k in D), 'it does not take the suffix, naming (R437) in its own words')
    case(F in D['L1'], "[L1] takes its own THE SEAT'S FIGURES")
    case(len(INSIDE) == 3 and len(set(INSIDE)) == 3 and len(set(GONE)) == 3 and not set(INSIDE) & set(GONE),
         'three editions and three predecessors, none the same')
    for r, (needle, n) in NEEDLES.items():
        r = r.split('#')[0]
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        c = t.count(needle)
        case(c == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line %d time(s) (read %d)' % (r, n, c))
    items = 0
    for k in THREE:
        t = io.open(os.path.join(RELAY, 'data', 'b827_gate_read_%s.txt' % k), encoding='utf-8').read()
        il = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
        items += int(il[0].split()[3]) if len(il) == 1 else 999
    case(items == 2, 'the three gates` lines THE ITEMS sum to 2 (read %d)' % items)
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode('utf-8').split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the three editions and none of their predecessors' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n') and ot.count(b'\n') == OT_END,
         'OPEN_TRAILS.md ends with one line end, its last line :%d (wanted :%d, b826`s ledger line)' % (ot.count(b'\n'), OT_END))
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
    case(bad, 'PLANTED: a texts bank whose :8 opens [L2] refused by compose')
    before = git('ls-tree', '--name-only', BEFORE, repo=SAFE)[1].decode('utf-8').split(NL)
    case(all(n not in names for n in GONE) and all(n in before for n in GONE),
         'PLANTED (negative): the gated tree before the entries (%s) holds the predecessors and the tip not (the check can fail)' % BEFORE)
    print('b827 -- (R437)(9)(a): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b827 -- (R437)(9)(a): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b827_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b827_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b827_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b827', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
