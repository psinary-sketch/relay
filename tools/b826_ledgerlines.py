# -*- coding: utf-8 -*-
"""tools/b826_ledgerlines.py -- b826, (R436)(9)(a): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
b823's ledger-lines tool under this act's name, carried by tools/standing/carry.py (data/b826_carry_ledgerlines.txt) and set by scratch
mk_ledger826.py (exact replacements, each count printed); its form kept; committed before its run.

CHANGED FROM b823's: (a) the texts bank is data/b826_texts.txt, its line [L1] at :7, its sha256 opening b0be87cd. (b) THE SEAT'S FIGURES,
naming only what the banks show: the 41 keys of part 2 in three papers by group, none returned, each composition equal to part 2's digest;
the re-pin reader's dispositions SAME; the builder refusing none; the reader's scan with no hit and its planted controls; the readings of
(5)(d) of the six rows each SAME; the refcompare's one DIFFERS at a line no key wrote; the three gates printing items 2, 6 and 3, the one
question of (6)(e) and the author's answer, each edition entered on it; the twenty inside the gated repository at 4e86408c; the three
dated lines of ERRATA, no entry filed, read from data/b826_errata.json. (c) The sources of the figures each read at the relay's HEAD,
holding its disposition line as many times as stated. (d) The gated tree's check reads the three editions inside and none of their
predecessors at the tip, and the predecessors inside before the entries (2dd3b097). (e) OPEN_TRAILS.md ends at :20986, b825's line.

  python -X utf8 -I -u tools/b826_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b826_ledgerlines.txt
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
import b826_worklist as K   # noqa: E402
import b826_keys as KT      # noqa: E402
import b826_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b826_texts.txt')
TEXTS_SHA = 'b0be87cd'
AT = {'L1': 7}
SUFFIX = ' Entered at b826 under `(R436)`(9).'
OT = 'OPEN_TRAILS.md'
OT_END = 20986
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = '4e86408c'
BEFORE = '2dd3b097'
INSIDE = tuple(GT.EDITIONS[k].split('/')[-1] for k in GT.ORDER)
GONE = tuple(GT.EARLIER[k] for k in GT.ORDER)
THREE = ('WSC', 'ALP', 'APTS')
ENTERED = 'ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.'
# ### the needles each bank must hold, and how many times, each the words of its bank's line
NEEDLES = {
    'data/b826_editions.txt': ('### ### **EDITIONS WRITTEN 3 OF 3, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 3 ; SOURCES UNCHANGED 3.**', 1),
    'data/b826_editions.txt#keys': ('KEYS 41 IN 3 PAPERS (GROUP C 30 ; GROUP M 7 ; VERSION 4) ; APPLIED 41 ; RETURNED UNDER (4)(b) 0 ; RETURNED UNDER (4)(d) 0 ; EDITIONS EQUAL TO PART 2 3, COMPOSED UNDER (4)(d) 0', 1),
    'data/b826_repin.txt': ('ROWS 121 ; DISPOSITIONS 170: SAME 170, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0 ; CITING ANOTHER TAG 87', 1),
    'data/b826_builder_check.txt': ('THE THREE EDITIONS REFUSED 0, THE ACT GOES ON', 1),
    'data/b826_reader_scan.txt': ('THE PLANTED CONTROLS AS WANTED ; THE CONTROL OF (5)(c) AS WANTED ; TABLE D HITS 0 ; TABLE E STRINGS 0', 1),
    'data/b826_rows.txt': ('ROWS 6 OF 6 ; READINGS 24 ; SAME 24 ; DIFFERS 0', 1),
    'data/b826_refcompare.txt': ('PAPERS 3 ; ROWS 69 ; AGREES 0 ; DIFFERS 1', 1),
    'data/b826_author_answers.txt': ('Do the three enter the gated repository?"="Enter each, items carried (Recommended)"', 1),
}
WANT_ITEMS = {'WSC': 2, 'ALP': 6, 'APTS': 3}
for _k in GT.ORDER:
    NEEDLES['data/b826_safe.txt#%s' % _k] = ('%s %s' % (_k, ENTERED), 1)
    NEEDLES['data/b826_gate_read_%s.txt' % _k] = ('## THE ITEMS: %d -- in ' % WANT_ITEMS[_k], 1)


def errata_figure():
    j = json.load(io.open(os.path.join(RELAY, 'data', 'b826_errata.json'), encoding='utf-8'))
    dl = [r for r in j['rows'] if r['item'].startswith('dated line ')]
    ents = [r for r in j['rows'] if r['item'].startswith('entry ')]
    return j, len(dl), len(ents)


def fig():
    _j, ndl, _ne = errata_figure()
    return (" THE SEAT'S FIGURES FROM THE BANKS at b826: the 41 keys of part 2 applied in the three papers (group C 30, group M 7, the version "
            "keys 4), none returned, each composition equal to part 2's digest (relay `data/b826_editions.txt`); the re-pin reader found each of "
            "the 170 citations of 121 rows the same at the tags they cite (relay `data/b826_repin.txt`), the map's builder in its check mode "
            "refused none of the three editions (relay `data/b826_builder_check.txt`), and the reader's scan printed no hit, its planted controls "
            "as wanted (relay `data/b826_reader_scan.txt`). The 24 readings of the six rows at v0.62 were each the same (relay "
            "`data/b826_rows.txt`), and the comparison of the reference lines printed one difference, at a line no key wrote (relay "
            "`data/b826_refcompare.txt`). The gates of the three editions printed items, 2, 6 and 3, nine of the eleven a row or a name at v0.62 "
            "cited for the Dedekind zeta function or for L(s, ψ), where its grade cell says the identification is not stated in Lean; on the "
            "author's answer to the one question, each entered with its items carried to a short papers act (relay `data/b826_author_answers.txt`), "
            "and the twenty stand inside the gated repository at its %s (relay `data/b826_safe.txt`). The dated lines of ERRATA %d, and no entry "
            "filed (relay `data/b826_errata.txt`). No edition is struck." % (GATED, ndl))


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
        if '(R436)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b826_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    j, ndl, ne = errata_figure()
    case(j.get('act') == 'b826' and j.get('read_back') is True and ndl == 3 and ne == 0
         and git('cat-file', '-e', 'HEAD:data/b826_errata.json', repo=RELAY)[0] == 0,
         'the ERRATA bank committed at the relay`s HEAD, read back EQUAL, 3 dated lines, no entry filed')
    F = fig()
    paras = compose(L, F)
    D = dict(paras)
    case([k for k, _p in paras] == ['L1'], 'one paragraph: [L1]')
    case(all('b826' in p and '(R436)' in p for _k, p in paras), 'the paragraph names b826 and (R436)')
    case(all(SUFFIX not in D[k] for k in D), 'it does not take the suffix, naming (R436) in its own words')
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
        t = io.open(os.path.join(RELAY, 'data', 'b826_gate_read_%s.txt' % k), encoding='utf-8').read()
        il = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
        items += int(il[0].split()[3]) if len(il) == 1 else 999
    case(items == 11, 'the three gates` lines THE ITEMS sum to 11 (read %d)' % items)
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode('utf-8').split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the three editions and none of their predecessors' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n') and ot.count(b'\n') == OT_END,
         'OPEN_TRAILS.md ends with one line end, its last line :%d (wanted :%d, b825`s ledger line)' % (ot.count(b'\n'), OT_END))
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
    print('b826 -- (R436)(9)(a): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b826 -- (R436)(9)(a): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b826_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b826_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b826_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b826', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
