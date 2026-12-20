# -*- coding: utf-8 -*-
"""tools/b838_ledgerlines.py -- b838, (R448)(9): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md UNDER THE ORDER
W-ORD-ZETA23-SERIAL-BUILD. b837's ledger-lines tool (tools/b837_ledgerlines.py) in its form, under this act's name ((R448)(2)(ez)):
the texts bank's line read and checked at its banked bytes, THE SEAT'S figures set from the build's committed bank and the axioms'
committed bank alone, the paragraph appended after one blank line to OPEN_TRAILS.md in the papers' repository with its working file
equal to its blob at the papers' HEAD, the controls printed and any control not as wanted holding the whole write; banks
data/b838_ledgerlines.txt and .json, mode x. Its labels set from (R448)'s own words: b837's papers, keys, gates and ERRATA figures are
gone, this act writing none ((15)); [L2] is gone, (R448)'s block [L] holding [L1] alone.

THE SENTENCE OF (7). The bank shows the closure built (112 of 112 at this act) and the read of the axioms of (6) stopped by its process
id at the floor of 2,560 MB before any line was printed (data/b838_zeta23_axioms.txt, NOT READ). Neither BUILT sentence of (7) can be
given, each naming the axioms as read; no sentence of (7) names this outcome. The line says so in the seat's words, names the conflict,
and keeps the order open by [L1]'s own last sentence ("The order is closed where the closure is built and its axioms are read, and stays
open ... where it is not"), naming the read of the axioms as what stays.

  python -X utf8 -I -u tools/b838_ledgerlines.py dry|write

No identifier or host form in what it appends (counted, never printed); no git write; nothing fetched.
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
import b838_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b838_texts.txt')
TEXTS_SHA = '8e1d4274'
AT = 9   # [L1] at the texts' :9 (Grep, 04:0xZ)
OT = 'OPEN_TRAILS.md'
OT_END = 21012   # b837's [L2], read at the papers' HEAD 1a1e72ef (scratch l9read838.py)
BUILD = os.path.join(RELAY, 'data', 'b838_zeta23_build.txt')
AXIOMS = os.path.join(RELAY, 'data', 'b838_zeta23_axioms.txt')
NAMED = 'Zeta23.Taper.Norms'
AX_VERDICT = '### THE AXIOMS OF Zeta23.thmB\u2080_mult IN THIS BUILD AND IN THE RECORDED RUN: NOT READ (the call stopped)'
AX_READ = 'LEAN_NUM_THREADS=1, begun 2026-12-20T03:57:35Z, 16 s, free at start 5345 MB, least free 2520 MB, the floor of 2,560 MB REACHED, THE CALL STOPPED BY ITS PROCESS ID.'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def calls():
    t = io.open(BUILD, encoding='utf-8').read()
    out = []
    for l in t.split(NL):
        if l.startswith('CALL | '):
            c = [x.strip() for x in l.split(' | ')]
            out.append(dict(at=c[1], module=c[2], secs=int(c[3].split()[0]), exit=c[4], least=int(c[5].split()[2]),
                            floor=int(c[6].split()[1]), outcome=c[7], start=int(c[9].split()[3])))
    return out


def figures():
    C = calls()
    built = [c for c in C if c['outcome'] == 'BUILT']
    low = [c for c in built if c['floor'] == 1024]
    stops = [c for c in C if c['outcome'] == 'STOPPED AT THE FLOOR']
    stop_low = [c for c in C if c['outcome'] != 'BUILT' and c['floor'] == 1024]
    secs = sum(c['secs'] for c in C)
    n = [c for c in C if c['module'] == NAMED]
    return C, built, low, stops, stop_low, secs, n


def sentence():
    C, built, low, stops, stop_low, secs, n = figures()
    n1 = [c for c in n if c['floor'] == 2560][0]
    n2 = [c for c in n if c['floor'] == 1024][0]
    leastlow = min(low, key=lambda c: c['least'])
    return (" THE SEAT'S SENTENCE FOR THE OUTCOME, at the write of this line: THE CLOSURE BUILT, ITS AXIOMS NOT READ, a case no sentence of "
            "(7) names. The clone at its commit 3635e748, the commit the order names, and its cache as b837 found them; every call with "
            "LEAN_NUM_THREADS=1 by the author's word of 19 December 2026 at 23:36Z. %d calls in %d seconds built the %d modules of the closure "
            "of Zeta23.FinalMult that b837 left, one module a call, alone on the host, so that the closure's 135 modules stand built in the "
            "clone (4 before b837, 19 at b837, %d at b838). The named module %s was stopped at the floor of 2,560 MB after %d s (least free "
            "%d MB) and built at its one attempt at 1,024 MB in %d s, the least free memory read under that call %d MB and the free memory at "
            "its start %d MB. By (5)(d) %d further modules stopped at the floor of 2,560 MB each took one attempt at 1,024 MB and each was "
            "built there, the least free memory read under any such call %d MB (%s); no module was stopped at the lowered floor (%d). The read "
            "of the axioms of the main theorem Zeta23.thmB\u2080_mult by the name the order gives, begun at 03:57:35Z after the hour (3)(c) "
            "set for it, was stopped by its own process id at the floor of 2,560 MB after 16 s, its least free memory 2,520 MB, before any "
            "line was printed (relay `data/b838_zeta23_axioms.txt`): no axiom of this build is printed, and the recorded run b628 cited "
            "(AUDIT.md :80 at 3635e748: [propext, Classical.choice, Quot.sound]) stands beside it unmatched. Neither BUILT sentence of (7) "
            "is given, each naming the axioms as read, and (R448) sets no floor for that read and no second attempt; the order stays open "
            "with the read of the axioms named, and the next act takes it up. The modules built are kept in the clone, outside every "
            "repository. No paper took a word of the build."
            % (len(C), secs, len(built), len(built), NAMED, n1['secs'], n1['least'], n2['secs'], n2['least'], n2['start'],
               len(low) - 1, leastlow['least'], leastlow['module'], len(stop_low)))


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    line = L[AT - 1]
    case(line.startswith('[L1] `W-ORD-ZETA23-SERIAL-BUILD`') and '(R448)' in line, 'the texts :%d open [L1] with the order and name (R448)' % AT)
    C, built, low, stops, stop_low, secs, n = figures()
    case(git('cat-file', '-e', 'HEAD:data/b838_zeta23_build.txt', repo=RELAY)[0] == 0
         and git('diff', '--quiet', 'HEAD', '--', 'data/b838_zeta23_build.txt', repo=RELAY)[0] == 0,
         'the build`s bank committed at the relay`s HEAD, its working file its blob')
    foot = [l for l in io.open(BUILD, encoding='utf-8').read().split(NL) if l.startswith('### AT ')][-1]
    case(len(built) == 112 and len(set(c['module'] for c in built)) == 112 and 'MODULES BUILT AT THIS ACT 112 OF 112' in foot
         and ('SECONDS OF CALLS %d' % secs) in foot,
         'built %d (wanted 112, distinct %d), seconds %d, each the bank`s last foot' % (len(built), len(set(c['module'] for c in built)), secs))
    case(len(stops) == len(low) and set(c['module'] for c in stops) == set(c['module'] for c in low) and not stop_low,
         'each of the %d stops at 2,560 MB followed by its one build at 1,024 MB, %d builds there, none stopped there' % (len(stops), len(low)))
    case(len(n) == 2 and n[0]['floor'] == 2560 and n[1]['floor'] == 1024 and n[1]['outcome'] == 'BUILT',
         'the named module: once at 2,560 MB, once at 1,024 MB, built')
    ax = io.open(AXIOMS, encoding='utf-8').read()
    case(git('cat-file', '-e', 'HEAD:data/b838_zeta23_axioms.txt', repo=RELAY)[0] == 0 and ax.count(AX_VERDICT) == 1 and ax.count(AX_READ) == 1
         and "'Zeta23.thmB\u2080_mult' depends on axioms: [propext, Classical.choice, Quot.sound]" in ax,
         'the axioms` bank committed, its verdict NOT READ, its read line and the recorded run each once')
    p = line + sentence() + ' (relay `data/b838_texts.txt` :%d)' % AT
    case('b838' in p and '(R448)' in p and 'NOT READ' in p and 'stays open' in p, 'the paragraph names b838, (R448), the read not made and the order open')
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n') and ot.count(b'\n') == OT_END,
         'OPEN_TRAILS.md ends with one line end, its last line :%d (wanted :%d, b837`s [L2])' % (ot.count(b'\n'), OT_END))
    case(p.split(' (relay')[0][:90] not in ot.decode('utf-8'), 'the line not already in OPEN_TRAILS.md (its first 90 characters found nowhere)')
    add = NL + p + NL
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 2, 'the file a prefix of the composition, 2 line ends added')
    case(HM.count(add) == 0, 'no host form in what is appended')
    case(not any(len(c) > 4 for c in re.findall(r'\d+\.(\d+)', add)), 'no figure with five or more places in what is appended')
    case(HM.count(os.path.join(HM.paths()[0], 'x')) > 0, 'PLANTED: the papers` repository`s own path, read at run time and never printed, '
         'counted by the mask (the check can fire)')
    home = os.path.expanduser('~').replace('\\', '/').lower()
    case(home not in add.replace('\\', '/').lower(), 'no form of the profile folder in what is appended')
    case(home in (os.path.join(os.path.expanduser('~'), 'x')).replace('\\', '/').lower(),
         'PLANTED: the profile folder`s own form found by that check (the check can fire)')
    print('b838 -- (R448)(9): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    print('  [L1] %d characters ; %s' % (len(p), p))
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **LEDGER LINES 1 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
        return 0
    path = os.path.join(K.PP, OT)
    with open(path + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(path + '.tmp', path)
    back = open(path, 'rb').read()
    eq = back == new
    first = ot.count(b'\n') + 2
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b838 -- (R448)(9): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b838_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (
                len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '',
            "  [L1] texts :%d with THE SEAT'S SENTENCE -> OPEN_TRAILS.md :%d, sha256 %s" % (AT, first, sha(p)[:16]), '']
    bank += ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b838_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b838_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b838', rows=[dict(key='L1', texts_line=AT, ot_line=first, sha=sha(p)[:16])], before=sha(ot), after=sha(new),
                       read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
