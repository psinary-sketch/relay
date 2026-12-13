# -*- coding: utf-8 -*-
"""tools/b803_ledgerlines.py -- b803, (R413)(9)(a): THE THREE LEDGER LINES [L1] TO [L3] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
From tools/b796_ledgerlines.py, its form kept, under this act's name; written by the Write tool and committed before its run.

CHANGED FROM b796's: (a) the texts bank is data/b803_texts.txt (its lines :42 to :44). (b) (9)(a) says the lines' "figures and dispositions
set by the seat from the banks": [L1] and [L2] each take one sentence of the seat's after their words, THE SEAT'S FIGURES, naming only what
the banks show -- for [L1] the eleven editions written, none returned and none carried, the eleven gate reads with no item, and the eleven
entries at the gated repository's tip; for [L2] the seven papers written and entered, none carried or not written, and the two counts,
seven and four. [L3] stands as written. (c) A line that does not name (R413) gets "Entered at b803 under `(R413)`(9)." ([L2] names (R406)
and b803; [L3] names neither). (d) [L2] names OPEN_TRAILS :20916, b796's [L2]; it is read as opening so. [L3] names FINDINGS :16834 to
:16842; the five lines are read as the scores of (P-e), (P-b), (P-a), (P-d) and (P-c). Each paragraph ends with its source.

  python -X utf8 -I -u tools/b803_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b803_ledgerlines.txt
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
import b803_worklist as K   # noqa: E402
import b803_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b803_texts.txt')
TEXTS_SHA = 'bf1fb448693ea269'
AT = {'L1': 42, 'L2': 43, 'L3': 44}
SUFFIX = ' Entered at b803 under `(R413)`(9).'
OT = 'OPEN_TRAILS.md'
FINDINGS = 'FINDINGS.md'
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = '16354e7e'
INSIDE = ('THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_8.md', 'A_Place_to_Stand_v7_7.md', 'SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_6.md',
          'THE_RESIDUE_OF_RH_v2_9.md', 'Which_Structure_Confines_v3_1_5.md', 'Spectral_Inertness_v3_4.md', 'Silence_of_Foundations_v3_4.md',
          'Exhaustive_Enumeration_v3_5.md', 'Third_Identity_Element_v4_5.md', 'PATHS_TO_THE_CRITICAL_LINE_v1_10.md',
          'BALANCE_AND_POSITIVITY_v1_0_6.md')
GONE = ('THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_7.md', 'A_Place_to_Stand_v7_6.md', 'SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_5.md',
        'THE_RESIDUE_OF_RH_v2_8.md', 'Which_Structure_Confines_v3_1_4.md', 'Spectral_Inertness_v3_3.md', 'Silence_of_Foundations_v3_3.md',
        'Exhaustive_Enumeration_v3_4.md', 'Third_Identity_Element_v4_4.md', 'PATHS_TO_THE_CRITICAL_LINE_v1_9.md',
        'BALANCE_AND_POSITIVITY_v1_0_5.md')
KEYS = ('EPS', 'APTS', 'SIMP', 'RES', 'WSC', 'SI', 'SIL', 'EXH', 'THIRD', 'PATHS', 'BAL')
# ### the needles each bank must hold, and how many times; the dispositions the figures sentences state
NEEDLES = dict(('data/b803_gate_read_%s.txt' % k, ('## THE ITEMS: 0 -- ', 1)) for k in KEYS)
NEEDLES.update({
    'data/b803_safe.txt': ('ENTERED IN PLACE OF ITS EARLIER EDITION, THE MAPS REBUILT WHOLE, THE REMOTE`S MAIN READ BACK EQUAL, 20 PAPERS INSIDE, THE REPOSITORY PRIVATE.', 11),
    'data/b803_editions.txt': ('### ### **EDITIONS WRITTEN 11 OF 11, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL 11 ; SOURCES UNCHANGED 11.**', 1),
})
FIG = {
    'L1': (" THE SEAT'S FIGURES FROM THE BANKS at b803: the eleven editions written by the 121 keys of part 2, none returned and none carried "
           "(relay `data/b803_editions.txt`); the gate read of each printed no item, The Control at Discriminant −23's among them with the "
           "row of group F (relay `data/b803_gate_read_EPS.txt` and the ten beside it); the eleven entered the gated repository without a "
           "question, each in its predecessor's place, at its %s (relay `data/b803_safe.txt`)." % GATED),
    'L2': (" THE SEAT'S FIGURES FROM THE BANKS at b803: the seven papers written and entered, none carried and none not written (relay "
           "`data/b803_editions.txt`, `data/b803_safe.txt`); the two counts seven that took the move at b803 and four that wait."),
}
SCORES = ((16834, '(P-e)'), (16836, '(P-b)'), (16838, '(P-a)'), (16840, '(P-d)'), (16842, '(P-c)'))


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
        if '(R413)' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b803_texts.txt` :%d)' % AT[k]))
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
    case(all('b803' in p and '(R413)' in p for _k, p in paras), 'each paragraph names b803 and (R413)')
    case(SUFFIX not in D['L1'] and all(D[k].endswith(SUFFIX + ' (relay `data/b803_texts.txt` :%d)' % AT[k]) for k in ('L2', 'L3')),
         '[L2] and [L3] take the suffix, naming no (R413) in their words; [L1] names (R413) in its words')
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
         'the gated clone`s HEAD %s, its tree holding the eleven editions and none of their predecessors' % GATED)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n'), 'OPEN_TRAILS.md ends with one line end (its last paragraph :%d)' % ot.count(b'\n'))
    ots = ot.decode('utf-8')
    OL = ots.split(NL)
    case(OL[20915].startswith('[L2] THE PLACE OF THE CONTRIBUTION STATEMENT'), '[L2] names OPEN_TRAILS :20916: it opens [L2] THE PLACE OF THE CONTRIBUTION STATEMENT')
    rcf, fi = git('show', 'HEAD:%s' % FINDINGS)
    FL = fi.decode('utf-8').split(NL)
    case(rcf == 0 and all(FL[n - 1].startswith('**b800, (R410)(5): the prediction %s of 20 November' % p) for n, p in SCORES),
         '[L3] names FINDINGS :16834 to :16842: the five lines score (P-e), (P-b), (P-a), (P-d) and (P-c), in that order')
    case(all(p.split(' (relay')[0][:90] not in ots for _k, p in paras), 'no line already in OPEN_TRAILS.md (its first 90 characters found in none)')
    add = ''.join(NL + p + NL for _k, p in paras)
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 6, 'the file a prefix of the composition, 6 line ends added (3 paragraphs, '
         'each after one blank line)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    try:
        compose(['[L3] x'] * 60)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :42 opens [L3] refused by compose')
    case(not OL[20914].startswith('[L2] ') and not FL[16834].startswith('**b800, (R410)(5): the prediction'),
         'PLANTED (negative): the line before :20916 opens no [L2], and FINDINGS :16835 no score (the checks can fail)')
    print('b803 -- (R413)(9)(a): THE LEDGER LINES FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b803 -- (R413)(9)(a): THE THREE LEDGER LINES [L1] TO [L3] APPENDED TO OPEN_TRAILS.md BY tools/b803_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ['  [%s] texts :%d%s -> OPEN_TRAILS.md :%d, sha256 %s' % (r['key'], r['texts_line'], " with THE SEAT'S FIGURES" if r['key'] in FIG else '', r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 3 ENTERED ; OPEN_TRAILS.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, n - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b803_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b803_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b803', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
