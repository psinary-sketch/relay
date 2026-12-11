# -*- coding: utf-8 -*-
"""tools/b796_ledgerlines.py -- b796, (R406)(9): THE THREE LEDGER LINES [L1] TO [L3] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
From tools/b795_ledgerlines.py, its form kept, under this act's name by (R406)(2)(u); written by the Write tool and committed before its run.

CHANGED FROM b795's: (a) the texts bank is data/b796_texts.txt (its lines :10 to :12). (b) (9) says the lines' "figures and dispositions
set by the seat from the banks": [L1] and [L2] each take one sentence of the seat's after their words, THE SEAT'S FIGURES, naming only what
the banks show -- for [L1] the seven rows of (4)(c) borne out by six gate reads with no item, none carried, the item of b795's gate closed
by AL-H1 by the seventh, and the seven entries at the gated repository's tip; for [L2] the six papers written and entered, none carried or
not written, and the two counts, six and eleven. [L3] stands as written. (c) A line that does not name (R406) gets "Entered at b796 under
`(R406)`(9)." ([L2] and [L3]: each names b796 in its words and (R405) alone). (d) The lines [L2] and [L3] name OPEN_TRAILS :20912 and
:20910, b795's [L3] and [L2]; each is read as opening so. Each paragraph ends with its source.

  python -X utf8 -I -u tools/b796_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b796_ledgerlines.txt
                                                              and .json

No identifier or host form in what it appends (counted, never printed); no git write; nothing fetched. A control not as wanted holds the
whole write.
"""
import hashlib
import io
import json
import os
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b796_worklist as K   # noqa: E402
import b796_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b796_texts.txt')
TEXTS_SHA = 'f8ade1cd'
AT = {'L1': 10, 'L2': 11, 'L3': 12}
SUFFIX = ' Entered at b796 under `(R406)`(9).'
OT = 'OPEN_TRAILS.md'
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = '6cb5f3f1'
INSIDE = ('A_Place_to_Stand_v7_6.md', 'THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_4.md', 'Third_Identity_Element_v4_4.md',
          'INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_6.md', 'THE_UNCONDITIONAL_SURROUND_v1_7.md', 'PATHS_TO_THE_CRITICAL_LINE_v1_9.md',
          'THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_3.md')
GONE = ('A_Place_to_Stand_v7_5.md', 'THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_3.md', 'Third_Identity_Element_v4_3.md',
        'INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_5.md', 'THE_UNCONDITIONAL_SURROUND_v1_6.md', 'PATHS_TO_THE_CRITICAL_LINE_v1_8.md',
        'THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_2.md')
# ### the needles each bank must hold, and how many times; the dispositions the figures sentences state
NEEDLES = {
    'data/b796_gate_read_APTS.txt': ('## THE ITEMS: 0 -- the keys BK-H1 and BK-H2 borne out', 1),
    'data/b796_gate_read_SEVEN.txt': ('## THE ITEMS: 0 -- the key IN-H1 borne out', 1),
    'data/b796_gate_read_THIRD.txt': ('## THE ITEMS: 0 -- the key TI-H1 borne out', 1),
    'data/b796_gate_read_ARITY.txt': ('## THE ITEMS: 0 -- the key IA-H1 borne out', 1),
    'data/b796_gate_read_US.txt': ('## THE ITEMS: 0 -- the key US-H1 borne out', 1),
    'data/b796_gate_read_PATHS.txt': ('## THE ITEMS: 0 -- the key PA-H1 borne out', 1),
    'data/b796_gate_read_ALP.txt': ("## THE ITEMS: 0 -- b795's item at :315 closed by AL-H1", 1),
    'data/b796_safe.txt': ('ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.', 7),
    'data/b796_editions.txt': ('### ### **EDITIONS WRITTEN 7 OF 7, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 7 ; SOURCES UNCHANGED 7.**', 1),
}
FIG = {
    'L1': (" THE SEAT'S FIGURES FROM THE BANKS at b796: the seven rows each carry the grade of (4)(c) in the edition its key wrote, each "
           "borne out by its paper's gate read with no item (relay `data/b796_gate_read_APTS.txt`, `_SEVEN`, `_THIRD`, `_ARITY`, `_US`, "
           "`_PATHS`); none carried. The item of b795's gate, the cell at :315 of The Alpöge Archive Beside Weil's Criterion, closed by "
           "AL-H1 (relay `data/b796_gate_read_ALP.txt`). The seven editions entered the gated repository without a question, each in its "
           "predecessor's place, at its %s (relay `data/b796_safe.txt`)." % GATED),
    'L2': (" THE SEAT'S FIGURES FROM THE BANKS at b796: the six papers written and entered, none carried and none not written (relay "
           "`data/b796_editions.txt`, `data/b796_safe.txt`); the two counts six that took the move at b796 and eleven that wait."),
}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def compose(L):
    """the three paragraphs from the texts' lines L, in the order [L1] to [L3]"""
    out = []
    for k in sorted(AT, key=lambda x: int(x[1:])):
        line = L[AT[k] - 1]
        if not line.startswith('[%s] ' % k):
            raise SystemExit('### THE TEXTS :%d DO NOT OPEN [%s]' % (AT[k], k))
        p = line + FIG.get(k, '')
        if '(R406)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b796_texts.txt` :%d)' % AT[k]))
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
    case([k for k, _p in paras] == ['L1', 'L2', 'L3'], 'three paragraphs: [L1] to [L3] in order')
    case(all('b796' in p and '(R406)' in p for _k, p in paras), 'each paragraph names b796 and (R406)')
    case(SUFFIX not in D['L1'] and all(D[k].endswith(SUFFIX + ' (relay `data/b796_texts.txt` :%d)' % AT[k]) for k in ('L2', 'L3')),
         '[L2] and [L3] take the suffix, naming (R405) alone in their words; [L1] names (R406) in its words')
    case(FIG['L1'] in D['L1'] and FIG['L2'] in D['L2'] and FIG['L1'] not in D['L2'] + D['L3'] and FIG['L2'] not in D['L1'] + D['L3'],
         "[L1] and [L2] each take their own THE SEAT'S FIGURES, [L3] none")
    for r, (needle, n) in NEEDLES.items():
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        case(t.count(needle) == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its disposition line %d time(s)' % (r, n))
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    rcr, rtree = git('ls-tree', '--name-only', GATED, repo=SAFE)
    names = rtree.decode().split(NL)
    case(rcs == 0 and tip.decode().strip().startswith(GATED) and rcr == 0 and all(n in names for n in INSIDE) and not any(n in names for n in GONE),
         'the gated clone`s HEAD %s, its tree holding the seven editions and none of their predecessors' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n'), 'OPEN_TRAILS.md ends with one line end (its last paragraph :%d)' % ot.count(b'\n'))
    ots = ot.decode('utf-8')
    OL = ots.split(NL)
    case(OL[20911].startswith('[L3] THE PLACE OF THE CONTRIBUTION STATEMENT'), '[L2] names OPEN_TRAILS :20912: it opens [L3] THE PLACE OF THE CONTRIBUTION STATEMENT')
    case(OL[20909].startswith('[L2] [K7] AT OPEN_TRAILS :20703'), '[L3] names OPEN_TRAILS :20910: it opens [L2] [K7] AT OPEN_TRAILS :20703')
    case(all(p.split(' (relay')[0][:90] not in ots for _k, p in paras), 'no line already in OPEN_TRAILS.md (its first 90 characters found in none)')
    add = ''.join(NL + p + NL for _k, p in paras)
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 6, 'the file a prefix of the composition, 6 line ends added (3 paragraphs, '
         'each after one blank line)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    try:
        compose(['[L3] x'] * 20)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :10 opens [L3] refused by compose')
    case(not OL[20910].startswith('[L3] ') and not OL[20908].startswith('[L2] '),
         'PLANTED (negative): the lines before :20912 and :20910 open neither (the two checks can fail)')
    print('b796 -- (R406)(9): THE LEDGER LINES FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
        print('### ### **LEDGER LINES 3 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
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
    bank = ['b796 -- (R406)(9): THE THREE LEDGER LINES [L1] TO [L3] APPENDED TO OPEN_TRAILS.md BY tools/b796_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ['  [%s] texts :%d%s -> OPEN_TRAILS.md :%d, sha256 %s' % (r['key'], r['texts_line'], " with THE SEAT'S FIGURES" if r['key'] in FIG else '', r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 3 ENTERED ; OPEN_TRAILS.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, n - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b796_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b796_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b796', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
