# -*- coding: utf-8 -*-
"""tools/b811_errata.py -- b811, (R421)(9)(b): A DATED LINE FOR EACH OF THE TWO EDITIONS, APPENDED TO ERRATA.md, AND NO ENTRY.
From tools/b809_errata.py, its dated lines' form and checks kept, under this act's name; written by the Write tool and committed before its
run.

CHANGED FROM b809's: (9)(b) files no entry ("No entry of ERRATA is filed: group F states what was compiled since the last editions, and the
one cell it changes, which gave the family's functional equation as classical, was true and stays true beside the row that now carries it;
group R moves a tag and no statement; group S states a build"); each dated line closes "No entry is filed by this line." THE DATED LINES,
one for each edition in part 2's order (Which Structure Confines the Zeros?, Weil Positivity Is Equivalent to the Riemann Hypothesis), in
the form of ERRATA :1557 to :1561 as (9)(b) names it: each paper has a deposited edition and names it, the line of its own section "For
readers of the deposited edition" that names it and the REGISTRY row that gives that version. Which Structure's section names v2.3 of 24
July 2026 (REGISTRY d1-3, :85); the criterion paper's section names the edition deposited in July 2026 and REGISTRY d1-8 (:90) gives its
version, v1.0. The editions are the papers' edc3147 (b811 component 1), each equal at HEAD. Each paper's check reads its own section's
heading where it stands, and the version cell of its row, in place of b809's fixed offset and fixed cell.

  python -X utf8 -I -u tools/b811_errata.py dry|write    write: ERRATA.md in the papers' repository; data/b811_errata.txt and .json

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
import b811_worklist as K   # noqa: E402
import b811_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
DATE = '2026-12-14'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
EDCOMMIT = 'edc3147'
# ### part 2's order: (key, path, title, deposited edition, its date as said, the line of its own section that names it, the line of that
# ### section's heading, the line's needle, the REGISTRY row, the row's line)
PAPERS = (
    ('WSC', 'day1/Which_Structure_Confines_v3_1_6.md', 'Which Structure Confines the Zeros?', 'v2.3', 'of 24 July 2026', 215, 213, 'v2.3',
     'd1-3', 85),
    ('OPP', 'day1/WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS_v3_6.md', 'Weil Positivity Is Equivalent to the Riemann Hypothesis',
     'v1.0', 'deposited in July 2026', 89, 87, 'July 2026', 'd1-8', 90),
)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def version(path):
    m = re.search(r'_v(\d+(?:_\d+)*)\.md$', path)
    return 'v' + m.group(1).replace('_', '.')


def dated(P):
    key, path, title, dep, when, at, head, needle, row, rowline = P
    v = version(path)
    h = '**Dated line (%s, b811, `(R421)`(9)(b)) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (DATE, title.upper(), v, dep)
    body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R421)`; its deposited edition is %s, %s, the one its own section '
            '"For readers of the deposited edition" names (`%s:%d`), and REGISTRY row %s gives that version (`REGISTRY.md:%d`). '
            'No entry is filed by this line.' % (title, v, path, EDCOMMIT, dep, when, path, at, row, rowline))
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
    ACT_RX = re.compile(r'\bb811\b')
    case(not ACT_RX.search(ers) and not ACT_RX.search('`2b234fcdb1b811750d`') and bool(ACT_RX.search('(2026-12-14, b811, `(R421)`(9)(b))')),
         'ERRATA.md holds no line of b811 (the name read as a word: %d substring hit(s), each inside a longer token) ; PLANTED: a hash holding '
         'the letters passes, a dated line of b811 is found' % ers.count('b811'))
    case(EL[1556].startswith('**Dated line (2026-12-14, b809, `(R419)`(9)(b)) — THE CONTROL AT DISCRIMINANT −23 v1.10: NO DEPOSITED EDITION.**')
         and EL[1558].startswith('**Dated line (2026-12-14, b809, `(R419)`(9)(b)) — A PLACE TO STAND v7.9: ITS DEPOSITED EDITION IS v5.10.2.**')
         and EL[1560].startswith('**Dated line (2026-12-14, b809, `(R419)`(9)(b)) — PATHS TO THE CRITICAL LINE v1.12: NO DEPOSITED EDITION.**'),
         'ERRATA :1557 to :1561 the form`s lines, as (9)(b) names them, :1559 the form of a paper with a deposited edition')
    rr, reg = git('show', 'HEAD:%s' % REG)
    RL = reg.decode('utf-8').split(NL)
    lines = []
    for P in PAPERS:
        key, path, title, dep, when, at, head, needle, row, rowline = P
        rcp, pb = git('show', '%s:%s' % (EDCOMMIT, path))
        rch, ph = git('show', 'HEAD:%s' % path)
        PL = pb.decode('utf-8').split(NL)
        case(rcp == 0 and rch == 0 and pb == ph, '%s: the edition at the papers` %s and at HEAD, equal' % (key, EDCOMMIT))
        case(PL[head - 1] == '## For readers of the deposited edition' and 'deposited' in PL[at - 1] and needle in PL[at - 1]
             and all(not l.startswith('#') for l in PL[head:at - 1]),
             '%s: its :%d names the deposited edition (%s), under its heading For readers of the deposited edition at :%d' % (key, at, needle, head))
        cells = [c.strip() for c in RL[rowline - 1].split('|')]
        case(len(cells) > 5 and cells[1] == row and cells[4] == dep,
             '%s: REGISTRY :%d is row %s and its version cell gives %s' % (key, rowline, row, dep))
        lines.append(dated(P))
    case(len(lines) == 2 and len(set(l.split('—')[1].split(':')[0] for l in lines)) == 2, 'two dated lines, one for each edition')
    case(all(l.endswith('No entry is filed by this line.') for l in lines), 'each dated line says no entry is filed by it ((9)(b))')
    case(all(l.count('`') % 2 == 0 for l in lines) and '`a` b`'.count('`') % 2 == 1,
         'each dated line`s code spans closed (an even count of backticks) ; PLANTED: an odd count is found')
    add = ''.join(NL + p + NL for p in lines)
    new = er + add.encode('utf-8')
    case(new.startswith(er) and new.count(b'\n') == er.count(b'\n') + 4, 'the file a prefix of the composition, 4 line ends added')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    PLb = git('show', '%s:%s' % (EDCOMMIT, PAPERS[0][1]))[1].decode('utf-8').split(NL)
    case(not ('deposited' in PLb[0] and 'v2.3' in PLb[0]), 'PLANTED (negative): Which Structure`s :1 names no deposited edition (the check can fail)')
    cells_bad = [c.strip() for c in RL[PAPERS[1][9] - 1].split('|')]
    case(cells_bad[4] != PAPERS[0][3], 'PLANTED (negative): REGISTRY :90 read for v2.3 fails (the row check can fail)')
    print('b811 -- (R421)(9)(b): THE DATED LINES OF ERRATA, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
        print('### ### **ENTRIES 0 ; DATED LINES 2 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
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
    bank = ['b811 -- (R421)(9)(b): THE TWO DATED LINES APPENDED TO ERRATA.md, NO ENTRY FILED, BY tools/b811_errata.py write (%s)' % stamp, '',
            '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ['  %s -> ERRATA.md :%d (%d line(s)), sha256 %s' % (r['item'], r['er_line'], r['lines'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **ENTRIES 0 ; DATED LINES 2 ; ERRATA.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, n - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b811_errata.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b811_errata.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b811', rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
