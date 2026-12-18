# -*- coding: utf-8 -*-
"""tools/b833_ledgerlines.py -- b833, (R443)(9)(a): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
b828's ledger-lines tool under this act's name, carried by tools/standing/carry.py (data/b833_carry_ledgerlines.txt; b828 -> b833,
R438 -> R443) and set by scratch mk_ledger833.py (exact replacements, each count printed); its form kept; committed before its run.

CHANGED FROM b828's: (a) the texts bank is data/b833_texts.txt, its line [L1] at :9, its sha256 opening a6ffe241. (b) THE SEAT'S
FIGURES, naming only what the banks show: the 32 keys of part 2 in three papers by group, none returned; the re-pin reader's 200
dispositions SAME; the builder refusing none; the reader's scan with no hit, its keys control unable to fire and read by its planted
control; the 52 readings of (5)(d), 52 SAME; the refcompare with one DIFFERS, a reference line no key wrote ((12)); the search of (7),
71 lines and no item; the three gates printing no item, each entered by (6)(d), no question put; the twenty inside at 7b0ce998; the
three dated lines of ERRATA, read from data/b833_errata.json. (c) Each entry by its own read-back line in data/b833_safe.txt. (d) The
gated tree's check reads the three editions inside and none of their predecessors at the tip, and the predecessors inside before the
entries (6b4e434e). (e) OPEN_TRAILS.md ends at :21000, b832's line. b828's words, as carried: CHANGED FROM b827's: (a) the texts bank is data/b833_texts.txt, its line [L1] at :7, its sha256 opening 799178b0. (b) THE SEAT'S FIGURES,
naming only what the banks show: the 6 keys of part 2 in two papers by group, none returned, each composition equal to part 2's digest;
the re-pin reader's dispositions SAME; the builder refusing none; the reader's scan with no hit, its keys control unable to fire and read
by its planted control; the 8 readings of (5)(d) of the four sentences, 8 SAME; the refcompare with no DIFFERS; the two gates printing no
item, each paper entered by (6)(d), no question put; the twenty inside the gated repository at 6b4e434e; the two dated lines of ERRATA, no
entry filed, read from data/b833_errata.json. (c) The sources of the figures each read at the relay's HEAD, holding its disposition line
as many times as stated; WSC's entry by the gated push capture's read-back of main at its commit 62183876, its own read-back route having
run before the push (an event of the act). (d) The gated tree's check reads the two editions inside and none of their predecessors at the
tip, and the predecessors inside before the entries (ad802dd6). (e) OPEN_TRAILS.md ends at :20990, b827's line.

  python -X utf8 -I -u tools/b833_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b833_ledgerlines.txt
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
import b833_worklist as K   # noqa: E402
import b833_keys as KT      # noqa: E402
import b833_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b833_texts.txt')
TEXTS_SHA = 'a6ffe241'
AT = {'L1': 9}
SUFFIX = ' Entered at b833 under `(R443)`(9).'
OT = 'OPEN_TRAILS.md'
OT_END = 21000
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = '7b0ce998'
BEFORE = '6b4e434e'
INSIDE = tuple(GT.EDITIONS[k].split('/')[-1] for k in GT.ORDER)
GONE = tuple(GT.EARLIER[k] for k in GT.ORDER)
THREE = ('WSC', 'ALP', 'APTS')   # ### b833: the three keys
ENTERED = 'ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.'
# ### the needles each bank must hold, and how many times, each the words of its bank's line
NEEDLES = {
    'data/b833_editions.txt': ('### ### **EDITIONS WRITTEN 3 OF 3, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 3 ; SOURCES UNCHANGED 3.**', 1),
    'data/b833_editions.txt#keys': ('KEYS 32 IN 3 PAPERS (GROUP T 28 ; VERSION 4) ; APPLIED 32 ; RETURNED UNDER (4)(b) 0 ; RETURNED UNDER (4)(d) 0 ; EDITIONS EQUAL TO PART 2 3, COMPOSED UNDER (4)(d) 0', 1),
    'data/b833_repin.txt': ('ROWS 130 ; DISPOSITIONS 200: SAME 200, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 1),
    'data/b833_builder_check.txt': ('THE THREE EDITIONS REFUSED 0, THE ACT GOES ON', 1),
    'data/b833_reader_scan.txt': ('THE PLANTED CONTROLS AS WANTED ; THE CONTROL OF (5)(c) AS WANTED ; TABLE D HITS 0 ; TABLE E STRINGS 0', 1),
    'data/b833_reader_scan.txt#cannot': ('CANNOT FIRE: NO KEY OF THIS ACT TAKES OUT A TOKEN OF THE FIVE KINDS -- READ BY THE PLANTED CONTROL BELOW', 1),
    'data/b833_sentences.txt': ('(5)(d): KEYS 28 (STATING A COMPILED THING 12, READ AT THREE PARTS ; STATING NONE 16, READ AT (i)) ; READINGS 52 ; SAME 52 ; DIFFERS 0 ; UNREAD 0', 1),
    'data/b833_refcompare.txt': ('PAPERS 3 ; ROWS 69 ; AGREES 0 ; DIFFERS 1 ;', 1),
    'data/b833_search.txt': ('(7): WS LINES 20, ITEMS 0 ; AL LINES 29, ITEMS 0 ; PS LINES 22, ITEMS 0 ; UNREAD 0', 1),
    'data/b833_safe.txt#WSC': ('WSC ' + ENTERED, 1),
    'data/b833_safe.txt#ALP': ('ALP ' + ENTERED, 1),
    'data/b833_safe.txt#APTS': ('APTS ' + ENTERED, 1),
}
WANT_ITEMS = {'WSC': 0, 'ALP': 0, 'APTS': 0}
for _k in GT.ORDER:
    NEEDLES['data/b833_gate_read_%s.txt' % _k] = ('## THE ITEMS: %d -- the gate of ' % WANT_ITEMS[_k], 1)


def errata_figure():
    j = json.load(io.open(os.path.join(RELAY, 'data', 'b833_errata.json'), encoding='utf-8'))
    dl = [r for r in j['rows'] if r['item'].startswith('dated line ')]
    ents = [r for r in j['rows'] if r['item'].startswith('entry ')]
    return j, len(dl), len(ents)


def fig():
    _j, ndl, _ne = errata_figure()
    return (" THE SEAT'S FIGURES FROM THE BANKS at b833: the 32 keys of part 2 applied in the three papers (group T 28, the version keys 4), "
            "none returned, each composition equal to part 2's digest (relay `data/b833_editions.txt`); the re-pin reader found each of the 200 "
            "citations of 130 rows the same at the tags they cite, the nine rows at v0.63 among them (relay `data/b833_repin.txt`), the map's "
            "builder in its check mode refused none of the three editions (relay `data/b833_builder_check.txt`), and the reader's scan printed no "
            "hit over the twenty, its planted controls as wanted; its control on the keys of group T could not fire, none of the 28 taking out a "
            "token, and was read by its planted control instead (relay `data/b833_reader_scan.txt`). The 52 readings of the sentences the 28 keys "
            "of group T wrote, each set beside its row, were each the same (relay `data/b833_sentences.txt`); the comparison of the reference lines "
            "printed one difference, a reference line of A Place to Stand that no key wrote, carried to the navigator (relay "
            "`data/b833_refcompare.txt`); and the search of the three editions printed 71 lines, 20, 29 and 22, none an item (relay "
            "`data/b833_search.txt`). The gates of the three editions printed no item, the read by hand finding each sentence saying what is "
            "compiled and what is classical; each entered by its gate read alone, no question put, and the twenty stand inside the gated "
            "repository at its %s (relay `data/b833_safe.txt`). The dated lines of ERRATA %d, and no entry filed (relay `data/b833_errata.txt`). "
            "No edition is struck." % (GATED, ndl))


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
        if '(R443)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b833_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    j, ndl, ne = errata_figure()
    case(j.get('act') == 'b833' and j.get('read_back') is True and ndl == 3 and ne == 0
         and git('cat-file', '-e', 'HEAD:data/b833_errata.json', repo=RELAY)[0] == 0,
         'the ERRATA bank committed at the relay`s HEAD, read back EQUAL, 3 dated lines, no entry filed')
    F = fig()
    paras = compose(L, F)
    D = dict(paras)
    case([k for k, _p in paras] == ['L1'], 'one paragraph: [L1]')
    case(all('b833' in p and '(R443)' in p for _k, p in paras), 'the paragraph names b833 and (R443)')
    case(all(SUFFIX not in D[k] for k in D), 'it does not take the suffix, naming (R443) in its own words')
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
        t = io.open(os.path.join(RELAY, 'data', 'b833_gate_read_%s.txt' % k), encoding='utf-8').read()
        il = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
        items += int(il[0].split()[3]) if len(il) == 1 else 999
    case(items == 0, 'the three gates` lines THE ITEMS sum to 0 (read %d)' % items)
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode('utf-8').split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the three editions and none of their predecessors' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n') and ot.count(b'\n') == OT_END,
         'OPEN_TRAILS.md ends with one line end, its last line :%d (wanted :%d, b832`s ledger line)' % (ot.count(b'\n'), OT_END))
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
    print('b833 -- (R443)(9)(a): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b833 -- (R443)(9)(a): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b833_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b833_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b833_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b833', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
