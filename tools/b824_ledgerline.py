# -*- coding: utf-8 -*-
"""tools/b824_ledgerline.py -- b824, (R434)(9): THE LEDGER LINE [L1] OF BLOCK [L], APPENDED TO OPEN_TRAILS.md, no dated line rewritten,
read back. New at this act in b823's form (tools/b823_ledgerlines.py), written whole by the Write tool and committed before its run.

[L1] is taken from data/b824_texts.txt :11 (the bank at sha256 opening 0b5cc27c) and given THE SEAT'S FIGURES FROM THE BANKS, each figure
read from the committed bank line that states it (the needle held once, the bank at the relay's HEAD). No line of ERRATA and no row of
REGISTRY is written ((9)). OPEN_TRAILS.md ends at :20982, b823's line.

  python -X utf8 -I -u tools/b824_ledgerline.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b824_ledgerline.txt and .json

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
import b824_plan as PL   # noqa: E402

NL = '\n'
PP = PL.PP
TEXTS = os.path.join(RELAY, 'data', 'b824_texts.txt')
TEXTS_SHA = '0b5cc27c'
AT = 11
OT = 'OPEN_TRAILS.md'
OT_END = 20982
NEEDLES = {
    'records_a': ('data/b824_records.txt', '(4)(a) THE KERNELS: BLOCKS 18 ; TAGS AT THE REMOTE NAMING THE MAP`S COMMIT 18 ; ARCHIVES THE SAME AT TWO MAKINGS 18 ; '
                  'A NEW RECORD 14, A NEW VERSION 4 ; TREES WITH A HIT 7 ; CELLS NOT READ 2'),
    'records_b': ('data/b824_records.txt', '(4)(b) THE PAPERS: BLOCKS 20 ; THE SAME AS b823`S LIST 20 ; COMPANIONS BY (P3) 7 ; FILES CALLED FOR 2, ABSENT 0 ; '
                  'A DEPOSITED EDITION 8 ; CELLS NOT READ 0'),
    'records_c': ('data/b824_records.txt', 'FILES 9 (THE MONOGRAPH 1, COMPANIONS 7, ERRATA.md 1) ; THE NEWEST PUBLIC VERSION`S FILES 11: REPLACED BY 9, '
                  'STANDING WITH THE EARLIER VERSIONS 2, NO WORD 0 ; CELLS NOT READ 0'),
    'no_readme': ('data/b824_records.txt', 'title, the README`s head line at the tag: NOT READ: no README at the tag'),
    'relations': ('data/b824_relations.txt', '(5)(a) RELATIONS 222:'),
    'order': ('data/b824_relations.txt', '(5)(b) THE ORDER OF OPENING: STEPS 39 (KERNELS 18, PAPERS 19, THE MONOGRAPH`S NEW VERSION 1, THE RELATED IDENTIFIERS 1) ; '
              'THE THREE READINGS: RESERVE READ, METADATA READ, FILES READ'),
    'checks_a': ('data/b824_checks.txt', '(6)(a): PAPERS 20 ; EQUAL 20 ; DIFFERS 0 ; NOT READ 0.'),
    'checks_b': ('data/b824_checks.txt', 'RELAY PATHS CITED 56: PRESENT 56, ABSENT 0.'),
    'checks_c': ('data/b824_checks.txt', '(6)(c): THE PLANTED CONTROL AS WANTED ; PAPERS 20 WITH A HIT 0 ; FILES CALLED FOR WITH A HIT 0 ; ERRATA.md NO HIT ; '
                 'THE LIST NO HIT ; KERNEL TREES WITH A HIT 7 OF 18.'),
    'checks_d': ('data/b824_checks.txt', '(6)(d): ERRATA.md LINES 2036 ; LINES WITH A KIND OF TABLE D 690:'),
    'checks_e': ('data/b824_checks.txt', 'THE HOST`S OWN PROFILE FOLDER BY NAME 38806 LINE(S) IN 1129 FILE(S) ; THE HISTORY`S PATH LOCATED BY ITS BANK`S LINE'),
    'matters': ('data/b824_records.txt', '(7) THE MATTERS: BLOCK [P]`S 7, EACH ANSWERED AHEAD, AS RECOMMENDED ; CONDITIONS READ 4, HOLDING 2, A FIGURE FOR THE '
                'AUTHOR`S READ 2 ; THE SEAT`S 2, NO ANSWER'),
}
COUNT = {'no_readme': 2}
FIG = (" THE SEAT'S FIGURES FROM THE BANKS at b824: eighteen kernel blocks, each tag at its remote naming the gated map's commit and each "
       "archive the same at two makings, fourteen new records and four new versions of records that exist; twenty paper blocks, each file the "
       "same as b823's list, the two files a paper calls for present beside its copy of record; the monograph's new version of nine files, the "
       "eleven files of its newest public version read as replaced by nine and standing with the earlier versions two, none without a word "
       "(relay `data/b824_records.txt`). The two cells NOT READ are the README head lines of SIDE-fano-darkness and SIDE-li-map, neither tree "
       "holding a README at its tag. The relations 222 by name and an order of opening of 39 steps, the three readings of Zenodo's documentation "
       "read (relay `data/b824_relations.txt`). The checks: the twenty gated files equal to their copies of record, the 56 relay paths the "
       "papers cite present at the relay's remote head, no hit in a paper, a file it calls for, ERRATA.md or the files list, hits in seven "
       "kernel trees, and the relay's tree at its remote head holding the host's own profile folder by name in 1129 files, the history's path "
       "located by its bank's line (relay `data/b824_checks.txt`). The seven matters printed as answered ahead, two with a figure for the "
       "author's read, (Q1) and (Q5), and two added as the seat's.")


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def compose(L):
    line = L[AT - 1]
    if not line.startswith('[L1] '):
        raise SystemExit('### THE TEXTS :%d DO NOT OPEN [L1]' % AT)
    return line + FIG + ' (relay `data/b824_texts.txt` :%d)' % AT


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    p = compose(L)
    case('b824' in p and '(R434)' in p, 'the paragraph names b824 and (R434) in [L1]`s own words')
    for k, (r, needle) in NEEDLES.items():
        rc, b = git('show', 'HEAD:%s' % r, repo=RELAY)
        c = b.decode('utf-8').count(needle) if rc == 0 else -1
        case(c == COUNT.get(k, 1), 'the figure %s: its source %s committed at the relay`s HEAD, holding its line %d time(s) (read %d)' % (
            k, r, COUNT.get(k, 1), c))
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n') and ot.count(b'\n') == OT_END,
         'OPEN_TRAILS.md ends with one line end, its last line :%d (wanted :%d, b823`s ledger line)' % (ot.count(b'\n'), OT_END))
    case(p.split(' THE SEAT')[0][:90] not in ot.decode('utf-8'), 'the line not already in OPEN_TRAILS.md (its first 90 characters found nowhere)')
    add = NL + p + NL
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 2, 'the file a prefix of the composition, 2 line ends added (1 paragraph after one blank line)')
    I = PL.idents()
    case(bool(I) and not PL.leak(add, I) and not re.search(r'(?i)github\.com/', add), 'no identifier (%d read), no host form, no address and no '
         'account link in what is appended' % len(I))
    case(not any(len(c) > 4 for c in re.findall(r'\d+\.(\d+)', add)), 'no figure with five or more places in what is appended (no value of a zero)')
    try:
        compose(['[L2] x'] * 20)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :11 opens [L2] refused by compose')
    case(PL.leak('see C:\\Users\\Planted\\x', ['Planted Person']) != [] and PL.leak('by Planted Person', ['Planted Person']) != [],
         'PLANTED: a host folder and an identifier, none real, each found by the leak check that guards the append')
    print('b824 -- (R434)(9): THE LEDGER LINE FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    print('  [L1] %d characters ; %s' % (len(p), p if mode != 'write' else p[:150]))
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **LEDGER LINES 1 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
        return 0
    path = os.path.join(PP, OT)
    with open(path + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(path + '.tmp', path)
    back = open(path, 'rb').read()
    eq = back == new
    first = ot.count(b'\n') + 2
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b824 -- (R434)(9): THE LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b824_ledgerline.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16],
                                                                                                    'EQUAL' if eq else 'DIFFERS'), '',
            "  [L1] texts :%d with THE SEAT'S FIGURES -> OPEN_TRAILS.md :%d, sha256 %s" % (AT, first, sha(p)[:16]), '']
    bank += ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ENTERED ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED ; NO LINE OF ERRATA AND NO ROW OF '
             'REGISTRY WRITTEN.**' % (first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b824_ledgerline.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b824_ledgerline.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b824', ot_line=first, sha=sha(p), before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
