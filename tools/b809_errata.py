# -*- coding: utf-8 -*-
"""tools/b809_errata.py -- b809, (R419)(9)(b): A DATED LINE FOR EACH OF THE THREE EDITIONS, APPENDED TO ERRATA.md, AND NO ENTRY.
From tools/b806_errata.py, its dated lines' form and checks kept, under this act's name; written by its maker (scratch mk_errata809.py)
and committed before its run.

CHANGED FROM b806's: (9)(b) files no entry ("No entry of ERRATA is filed: group F states what was compiled since the last edition, and
the sentence of that edition it removes ... was true and is no longer needed; group R moves a tag and no statement; group C sets a grade in
two rows to the grade a gated companion already gives the same declaration"); each dated line closes "No entry is filed by this line."
THE DATED LINES, one for each edition in part 2's order (The Control at Discriminant −23, A Place to Stand, Paths to the Critical Line),
in the form of ERRATA :1551 to :1555 as (9)(b) names it: a paper with a deposited edition names it, the line of its own section that
names it and the REGISTRY row that gives that version; a paper with none names its own section, which names no deposit, and its REGISTRY
row, which names no deposit read with its row updates. The editions are the papers' 142ccf0 (b809 component 1), each equal at HEAD.

  python -X utf8 -I -u tools/b809_errata.py dry|write    write: ERRATA.md in the papers' repository; data/b809_errata.txt and .json

No identifier or host form in what it appends (counted, never printed); no value of a zero; no git write; nothing fetched. A control not as
wanted holds the whole write.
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
import b809_worklist as K   # noqa: E402
import b809_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
DATE = '2026-12-14'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
EDCOMMIT = '142ccf0'
# ### part 2's order: (key, path, title, deposited edition or None, the line of its own section that names it, the REGISTRY row, the row's line or None)
PAPERS = (
    ('EPS', 'phase1.5/spectral/THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_10.md', 'The Control at Discriminant −23', None, 567, '1.5c-24', None),
    ('APTS', 'day1/A_Place_to_Stand_v7_9.md', 'A Place to Stand', 'v5.10.2', 2041, 'd1-1', 83),
    ('PATHS', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_12.md', 'Paths to the critical line', None, 343, '1.5a-5', None),
)
DEPOSIT_RX = re.compile(r'deposit|Zenodo|DOI', re.I)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def version(path):
    m = re.search(r'_v(\d+(?:_\d+)*)\.md$', path)
    return 'v' + m.group(1).replace('_', '.')


def dated(P, PL):
    key, path, title, dep, at, row, rowline = P
    v = version(path)
    tail = 'No entry is filed by this line.'
    if dep:
        h = '**Dated line (%s, b809, `(R419)`(9)(b)) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (DATE, title.upper(), v, dep)
        body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R419)`; its deposited edition is %s, deposited in July 2026, '
                'the one its own section "For readers of the deposited edition" names (`%s:%d`), and REGISTRY row %s gives that version '
                '(`REGISTRY.md:%d`). %s' % (title, v, path, EDCOMMIT, dep, path, at, row, rowline, tail))
    else:
        sec = PL[at - 1].lstrip('#').strip()
        h = '**Dated line (%s, b809, `(R419)`(9)(b)) — %s %s: NO DEPOSITED EDITION.**' % (DATE, title.upper(), v)
        body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R419)`; the paper has none: its own section "%s" (`%s:%d`) '
                'names no deposit, and REGISTRY row %s, read with its row updates, names no deposit. %s'
                % (title, v, path, EDCOMMIT, sec, path, at, row, tail))
    return h + ' ' + body


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    rc, er = git('show', 'HEAD:%s' % ER)
    work = open(os.path.join(K.PP, ER), 'rb').read()
    case(rc == 0 and work == er, 'ERRATA.md: its working file its blob at the papers` HEAD')
    case(er.endswith(b'\n') and not er.endswith(b'\n\n'), 'ERRATA.md ends with one line end (its last line :%d)' % er.count(b'\n'))
    ers = er.decode('utf-8')
    EL = ers.split(NL)
    # ### b809 mend after its first dry: the act's name read as a word, not a substring -- ERRATA :111 holds the hash 2b234fcd...1b809750...,
    # ### whose letters b809 are no line of this act; the planted pair shows the word test passes that shape and refuses a dated line of b809
    ACT_RX = re.compile(r'\bb809\b')
    case(not ACT_RX.search(ers) and not ACT_RX.search('`2b234fcdb1b809750d`') and bool(ACT_RX.search('(2026-12-14, b809, `(R419)`(9)(b))')),
         'ERRATA.md holds no line of b809 (the name read as a word: %d substring hit(s), each inside a longer token) ; PLANTED: a hash holding '
         'the letters passes, a dated line of b809 is found' % ers.count('b809'))
    case(EL[1550].startswith('**Dated line (2026-12-13, b806, `(R416)`(9)(b)) — THE CONTROL AT DISCRIMINANT −23 v1.9: NO DEPOSITED EDITION.**')
         and EL[1554].startswith('**Dated line (2026-12-13, b806, `(R416)`(9)(b)) — PATHS TO THE CRITICAL LINE v1.11: NO DEPOSITED EDITION.**'),
         'ERRATA :1551 and :1555 the form`s first and last lines, as (9)(b) names them')
    rr, reg = git('show', 'HEAD:%s' % REG)
    RL = reg.decode('utf-8').split(NL)
    lines = []
    for P in PAPERS:
        key, path, title, dep, at, row, rowline = P
        rcp, pb = git('show', '%s:%s' % (EDCOMMIT, path))
        rch, ph = git('show', 'HEAD:%s' % path)
        PL = pb.decode('utf-8').split(NL)
        case(rcp == 0 and rch == 0 and pb == ph, '%s: the edition at the papers` %s and at HEAD, equal' % (key, EDCOMMIT))
        if dep:
            case(('deposited' in PL[at - 1]) and (dep in PL[at - 1]) and PL[at - 3].startswith('## For readers of the deposited edition'),
                 '%s: its :%d names the deposited edition %s, under its heading For readers of the deposited edition' % (key, at, dep))
            case(RL[rowline - 1].startswith('| %s | ' % row) and '| v5.18 |' in RL[rowline - 1] and dep in RL[rowline - 1],
                 '%s: REGISTRY :%d is row %s and gives the version %s' % (key, rowline, row, dep))
        else:
            j = at
            while j < len(PL) and not PL[j].startswith('#'):
                j += 1
            sect = NL.join(PL[at - 1:j])
            case(PL[at - 1].startswith('#') and not DEPOSIT_RX.search(sect),
                 '%s: its section at :%d to :%d names no deposit (no "deposit", "Zenodo" or "DOI")' % (key, at, j))
            rows_of = [l for l in RL if re.search(r'(\(|\| )%s(;|\s\|)' % re.escape(row), l)]
            case(bool(rows_of) and not any(re.search(r'Zenodo|DOI|PUBLISHED|deposited as', l) for l in rows_of),
                 '%s: REGISTRY row %s with its row updates (%d lines) names no deposit' % (key, row, len(rows_of)))
        lines.append(dated(P, PL))
    case(len(lines) == 3 and len(set(l.split('—')[1].split(':')[0] for l in lines)) == 3, 'three dated lines, one for each edition')
    case(all(l.endswith('No entry is filed by this line.') for l in lines), 'each dated line says no entry is filed by it ((9)(b))')
    add = ''.join(NL + p + NL for p in lines)
    new = er + add.encode('utf-8')
    case(new.startswith(er) and new.count(b'\n') == er.count(b'\n') + 6, 'the file a prefix of the composition, 6 line ends added')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    PLb = git('show', '%s:%s' % (EDCOMMIT, PAPERS[1][1]))[1].decode('utf-8').split(NL)
    case(not ('deposited' in PLb[0] and 'v5.10.2' in PLb[0]), 'PLANTED (negative): A Place to Stand`s :1 names no deposited edition (the check can fail)')
    print('b809 -- (R419)(9)(b): THE DATED LINES OF ERRATA, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for p in lines:
        print('  ' + p[:240])
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **ENTRIES 0 ; DATED LINES 3 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
        return 0
    p = os.path.join(K.PP, ER)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    back = open(p, 'rb').read()
    eq = back == new
    first = er.count(b'\n') + 2
    rows = []
    n = first
    for P, para in zip(PAPERS, lines):
        rows.append(dict(item='dated line %s' % P[0], er_line=n, lines=1, sha=sha(para)[:16]))
        n += 2
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b809 -- (R419)(9)(b): THE THREE DATED LINES APPENDED TO ERRATA.md, NO ENTRY FILED, BY tools/b809_errata.py write (%s)' % stamp, '',
            '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ['  %s -> ERRATA.md :%d (%d line(s)), sha256 %s' % (r['item'], r['er_line'], r['lines'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **ENTRIES 0 ; DATED LINES 3 ; ERRATA.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, n - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b809_errata.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b809_errata.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b809', rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
