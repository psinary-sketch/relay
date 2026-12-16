# -*- coding: utf-8 -*-
"""tools/b819_ledgerlines.py -- b819, (R429)(9): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md.
Carried from tools/b818_ledgerlines.py by (R429)(2)(cu) ("the ledger-line tool"), its form kept; written whole for this act by the Write tool;
committed before its run.

CHANGED FROM b818's: (a) the texts bank is data/b819_texts.txt, its line [L1] at :6, its sha256 opening c938806a. (b) THE SEAT'S FIGURES are
counted from the committed prints banks: the one name of (R429)(4) from this act's (data/b819_axiom_prints.txt), each other name of the
twelve kernels from b818's (data/b818_axiom_prints.txt), each by its first line; a count that disagrees with the banks' foot lines holds the
write. (c) Where the name reads PRINTED the sentence says the order's trigger is met at every name and that what remains of the order is the
papers' rows at their next edition ((R429)(9)); where it reads NOT PRINTED it says so with the cause, the order standing open for it. (d) The
table as it now stands from data/b819_print_rows.txt's foot. (e) No gate, no edition: the gated tree's check reads its HEAD at 3f7b6a00.

  python -X utf8 -I -u tools/b819_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b819_ledgerlines.txt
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
import b819_worklist as K   # noqa: E402
import b817_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b819_texts.txt')
TEXTS_SHA = 'c938806a'
AT = {'L1': 6}
OT = 'OPEN_TRAILS.md'
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
GATED = '3f7b6a00'
PRINTS = 'data/b819_axiom_prints.txt'
PRINTS818 = 'data/b818_axiom_prints.txt'
ROWS = 'data/b819_print_rows.txt'
LIST = 'data/b818_print_list.json'
NAME = 'SIDEGRHTransfer.grh_structural_exhaustiveness_proved'
TWELVE = ('SIDE-dirichlet-mod-24', 'SIDE-archimedean', 'SIDE-bijection', 'SIDE-class-number-anomaly', 'SIDE-cosmo', 'SIDE-grh-transfer',
          'SIDE-li-map', 'SIDE-rcurve', 'SIDE-spinor', 'SIDE-trivium', 'SIDE-meta', 'SIDE-frobenius')
STD = ('propext', 'Classical.choice', 'Quot.sound')
PROFILES = ('none', '[propext]', '[propext, Quot.sound]', '[propext, Classical.choice, Quot.sound]')
NEEDLES = {
    PRINTS: ('### ### **b819 THE AXIOM PRINT OF SIDEGRHTransfer.grh_structural_exhaustiveness_proved: PRINTED ; RUNS READ 1 ; THE SECOND COURSE '
             'NOT USED ; LINES PRINTING A NAME AS UNKNOWN 0 ; OUTSIDE THE STANDARD THREE 0.**', 1),
    PRINTS818: ('### ### **b818 THE AXIOM PRINTS: PRINTED 19 ; PRINTED OVER THE TAG`S SOURCES 5 ; STANDING FROM b783 AND b793 7 ; NOT PRINTED 1 ; '
                'OUTSIDE THE STANDARD THREE 0.**', 1),
    ROWS: ('### ### **b819 THE TABLE AS IT NOW STANDS: ROWS 38 ; STANDS 5 ; TAKES THE PRINT 27 ; TAKES THE PRINT OVER THE TAG`S SOURCES 6.**', 1),
}
RUN = '49736347808'
CAUSE = {}   # ### none: the one name printed at b819; a name read NOT PRINTED with no cause here holds the write


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def first_lines(path):
    bank = io.open(os.path.join(RELAY, *path.split('/')), encoding='utf-8').read().split(NL)
    first = {}
    for i, l in enumerate(bank, 1):
        m = re.match(r'^    (\S+): (.*)$', l)
        if m and m.group(1) not in first:
            first[m.group(1)] = (i, m.group(2))
    return first


def count():
    """the counts of the twelve kernels' names: the one name from this act's bank, each other from b818's, each by its first line"""
    J = json.load(io.open(os.path.join(RELAY, *LIST.split('/')), encoding='utf-8'))
    names = [(n['name'], n['kernel']) for n in J['names'] if n['kernel'] in TWELVE]
    f818, f819 = first_lines(PRINTS818), first_lines(PRINTS)
    C = dict(printed=[], over=[], not_printed=[], outside=[], profile={p: 0 for p in PROFILES}, other_profile=[], unread=[], this=None)
    for name, k in names:
        src = f819 if name == NAME else f818
        if name not in src:
            C['unread'].append(name)
            continue
        i, text = src[name]
        if name == NAME:
            C['this'] = (i, text)
        if text.startswith('NOT PRINTED'):
            C['not_printed'].append((name, k, i))
            continue
        m = re.match(r'^axioms (none|\[[^\]]*\])', text)
        if not m:
            C['unread'].append(name)
            continue
        prof = m.group(1)
        if 'PRINTED OVER THE TAG`S SOURCES' in text:
            C['over'].append(name)
        else:
            C['printed'].append(name)
        if prof in C['profile']:
            C['profile'][prof] += 1
        else:
            C['other_profile'].append((name, prof))
        if prof != 'none' and any(a.strip() not in STD for a in prof.strip('[]').split(',')):
            C['outside'].append((name, prof))
    C['names'] = len(names)
    C['kernels'] = len(set(k for _n, k in names))
    return C


def figures(C):
    prof = ', '.join('%s %d' % (p, C['profile'][p]) for p in PROFILES)
    this = C['this'][1] if C['this'] else ''
    m = re.match(r'^axioms (none|\[[^\]]*\])', this)
    s = (" THE SEAT'S FIGURES FROM THE BANKS at b819: `%s` %s. Of the %d names the papers inside the gated repository cite in the %d kernels "
         "the order names, %d read PRINTED at the commit of the cited tag (19 at b818, by nine runs and SIDE-meta built at the seat, and this one "
         "at b819) and %d PRINTED OVER THE TAG'S SOURCES (SIDE-frobenius, at b818); by profile %s; %s outside the three standard axioms." % (
             NAME, ('PRINTED, axioms %s, at 6e149db3 (the commit of v0.5.1), run %s, the kernel`s 14 modules by name its target; the second '
                    'course of (R429)(5)(d) not used' % (m.group(1), RUN)) if m else 'NOT PRINTED, %s' % CAUSE.get(NAME, 'its cause as the bank gives it'),
             C['names'], C['kernels'], len(C['printed']), len(C['over']), prof,
             'none' if not C['outside'] else '%d (%s)' % (len(C['outside']), ', '.join('`%s` %s' % x for x in C['outside']))))
    if C['not_printed']:
        s += ' NOT PRINTED %d: %s; the order stands open for %s, and its trigger is met for the other %d.' % (
            len(C['not_printed']),
            '; '.join('`%s` (%s at its cited tag), %s' % (n, k, CAUSE.get(n, 'its cause as the bank gives it')) for n, k, _i in C['not_printed']),
            'it' if len(C['not_printed']) == 1 else 'each', len(C['printed']) + len(C['over']))
    else:
        s += (" Every name reads PRINTED or PRINTED OVER THE TAG'S SOURCES: the order's trigger is met at every name, and what remains of the "
              "order is the papers' rows at their next edition.")
    s += (" The table as it now stands holds 38 rows of the papers: 27 take the print, 6 take it over the tag's sources, 5 stand and none "
          "waits (relay `data/b819_axiom_prints.txt` and `data/b819_print_rows.txt`; b818's in `data/b818_axiom_prints.txt` and "
          "`data/b818_print_rows.txt`).")
    return s


def compose(L, fig):
    out = []
    for k in sorted(AT, key=lambda x: int(x[1:])):
        line = L[AT[k] - 1]
        if not line.startswith('[%s] ' % k):
            raise SystemExit('### THE TEXTS :%d DO NOT OPEN [%s]' % (AT[k], k))
        out.append((k, line + fig + ' (relay `data/b819_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    C = count()
    case(C['names'] == 25 and C['kernels'] == 12, 'the list of (R428)(4) holds 25 names in the twelve kernels (read %d in %d)' % (C['names'], C['kernels']))
    case(not C['unread'] and not C['other_profile'], 'every name of the twelve has a line in its prints bank with a profile of the four '
         '(unread %d, other profiles %d)' % (len(C['unread']), len(C['other_profile'])))
    case(len(C['printed']) == 20 and len(C['over']) == 5 and len(C['not_printed']) == 0 and len(C['outside']) == 0,
         'the counts equal the two banks` feet: printed %d (b818`s 19 and this act`s 1), over %d, not printed %d, outside %d' % (
             len(C['printed']), len(C['over']), len(C['not_printed']), len(C['outside'])))
    case(sum(C['profile'].values()) == len(C['printed']) + len(C['over']), 'the profiles sum to the names printed (%d)' % sum(C['profile'].values()))
    case(C['this'] is not None and C['this'][1].startswith('axioms ') and ('run %s' % RUN) in C['this'][1],
         'the one name read from this act`s bank at :%s with run %s' % (C['this'][0] if C['this'] else '-', RUN))
    case(all(n in CAUSE for n, _k, _i in C['not_printed']), 'each name not printed has its cause')
    fig = figures(C)
    paras = compose(L, fig)
    D = dict(paras)
    case([k for k, _p in paras] == ['L1'], 'one paragraph: [L1]')
    case('b819' in D['L1'] and '(R429)' in D['L1'], 'the paragraph names b819 and (R429)')
    case("the order's trigger is met at every name" in D['L1'] and 'stands open for it' not in D['L1'].split("THE SEAT'S FIGURES")[1],
         'it says the trigger is met at every name and, in the figures, nothing stands open')
    for r, (needle, n) in NEEDLES.items():
        t = io.open(os.path.join(RELAY, *r.split('/')), encoding='utf-8').read()
        case(t.count(needle) == n and git('cat-file', '-e', 'HEAD:%s' % r, repo=RELAY)[0] == 0,
             'the figures` source %s committed at the relay`s HEAD, holding its line %d time(s) (read %d)' % (r, n, t.count(needle)))
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    case(rcs == 0 and tip.decode().strip().startswith(GATED), 'the gated clone`s HEAD %s, as the act found it' % GATED)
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
    case(not any(len(c) > 4 for c in re.findall(r'\d+\.(\d+)', add)), 'no figure with five or more places in what is appended (no value of a zero)')
    try:
        compose(['[L2] x'] * 20, fig)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :6 opens [L2] refused by compose')
    C2 = dict(C, not_printed=[(NAME, 'SIDE-grh-transfer', 1)], printed=C['printed'][:-1], this=(1, 'NOT PRINTED, x'))
    f2 = figures(C2)
    case('stands open for it' in f2 and "trigger is met at every name" not in f2,
         'PLANTED: with the name not printed the figures say the order stands open for it and not that the trigger is met at every name')
    print('b819 -- (R429)(9): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    rows = [dict(key=k, texts_line=AT[k], ot_line=first, sha=sha(para)[:16]) for k, para in paras]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b819 -- (R429)(9): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b819_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (
                len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b819_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b819_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b819', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
