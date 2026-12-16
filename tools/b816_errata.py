# -*- coding: utf-8 -*-
"""tools/b816_errata.py -- b816, (R426)(9)(b) AND (c): ONE DATED LINE, FOR THE EDITION A PLACE TO STAND v7.12, APPENDED TO ERRATA.md; NO ENTRY.
From tools/b815_errata.py, carried by tools/standing/fold.py carry and set by hand for this act ((R426)(2)(cl)): its dated line's form and
checks kept, the entry and its checks taken out ((9)(c): "No entry of ERRATA is filed at this act"); committed before its run.

(9)(b): "For the edition this act writes, a dated line in ERRATA.md in the form of its dated lines of 15 December 2026 (ERRATA.md :1611 to
:1623), saying which deposited edition the paper has and in a sentence what the edition changes."

THE DATED LINE, in the form of ERRATA :1611 (A Place to Stand v7.11, b815): the deposited edition v5.10.2, the line of the paper's own section
"For readers of the deposited edition" that names it (v7.12 :2045, under its heading at :2043) and the REGISTRY row that gives that version
(d1-1, :83); then the sentence of what the edition changes, by its keys as part 2's head and (R426)(4)(c) name them, and "No entry is filed by
this line." The edition is the papers' 2d9f93c6, equal at HEAD; the section and the row read at the papers' HEAD by read-only scratch
errread816.py (masked by (15) whole). The date is the act's, 2026-12-15 (data/b816_misses.txt, step zero, the second reading).

  python -X utf8 -I -u tools/b816_errata.py dry|write    write: ERRATA.md in the papers' repository; data/b816_errata.txt and .json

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
import b816_worklist as K   # noqa: E402
import b816_keys as KT      # noqa: E402
import b816_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
DATE = '2026-12-15'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
ED1 = '2d9f93c6'   # ### the papers' commit of the edition v7.12 (data/b816_steps.json, step 7)
CHANGE = {
    'APTS': ('The edition re-cuts the four sentences that b815\'s gate printed as calling the seven classes, or the constraints they are, '
             'independent of one another: in §15.1 each stage of the specification chain contributes a determinate number of mechanism '
             'classes (key PS-J1); in step (9) of §19.1 the inert couplings add no condition on zero locations and each class is examined on '
             'its own (PS-J2); in §28.4 the problems the method addresses are those with independent structural constraints in the sense of '
             '§9.3 (PS-J3); and in the view of the layers the framework\'s third part is the interfaces that carry no condition of their own '
             '(PS-J4). Its gate printed no item (relay `data/b816_gate_read_APTS.txt`); its text is otherwise as it stood in v7.11, its version '
             'lines apart. Its deposited edition is read for the word by the navigator before an entry on it is drafted, as `(R426)`(7) leaves it.'),
}
# ### (key, the short title, the deposited edition, its date as said, the line of its own section that names the deposit, the REGISTRY row,
# ### the row's line)
PAPERS = (
    ('APTS', 'A Place to Stand', 'v5.10.2', 'deposited in July 2026', 2045, 'd1-1', 83),
)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def version(path):
    m = re.search(r'_v(\d+(?:_\d+)*)\.md$', path)
    return 'v' + m.group(1).replace('_', '.')


def upper(title):
    """the heading's capitals; xi and xi(s) kept in small letters (b815's mend)"""
    return title.upper().replace('Ξ(S)', 'ξ(s)').replace('Ξ', 'ξ')


def dated(P):
    key, title, dep, when, at, row, rowline = P
    path = GT.EDITIONS[key]
    v = version(path)
    h = '**Dated line (%s, b816, `(R426)`(9)(b)) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (DATE, upper(title), v, dep)
    body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R426)`; its deposited edition is %s, %s, the one its own '
            'section "For readers of the deposited edition" names (`%s:%d`), and REGISTRY row %s gives that version (`REGISTRY.md:%d`).'
            % (title, v, path, ED1, dep, when, path, at, row, rowline))
    return h + ' ' + body + ' ' + CHANGE[key] + ' No entry is filed by this line.'


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    case([P[0] for P in PAPERS] == list(GT.ORDER) == ['APTS'], 'the one paper, the gate tool`s ORDER')
    case(all(P[1].lower() in GT.TITLES[P[0]].lower() for P in PAPERS), 'the short title read inside its edition`s own head title')
    rc, er = git('show', 'HEAD:%s' % ER)
    work = open(os.path.join(K.PP, ER), 'rb').read()
    case(rc == 0 and work == er, 'ERRATA.md: its working file its blob at the papers` HEAD')
    case(er.endswith(b'\n') and not er.endswith(b'\n\n'), 'ERRATA.md ends with one line end (its last line :%d)' % er.count(b'\n'))
    ers = er.decode('utf-8')
    EL = ers.split(NL)
    ACT_RX = re.compile(r'\bb816\b')
    case(not ACT_RX.search(ers) and bool(ACT_RX.search('(2026-12-15, b816, `(R426)`(9)(b))')) and not ACT_RX.search('`2b234fcdb816750d`'),
         'ERRATA.md holds no line of b816 (the name read as a word: %d substring hit(s)) ; PLANTED: a dated line of b816 is found, a hash '
         'holding the letters passes' % ers.count('b816'))
    case(EL[1610].startswith('**Dated line (2026-12-15, b815, `(R425)`(9)(b)) — A PLACE TO STAND v7.11: ITS DEPOSITED EDITION IS v5.10.2.**')
         and EL[1622].startswith('**Dated line (2026-12-15, b815, `(R425)`(9)(b)) — INVARIANCE BARRIERS v2.8: NO DEPOSITED EDITION.**'),
         'ERRATA :1611 to :1623 the form`s lines, as (9)(b) names them, :1611 the monograph`s own')
    rr, reg = git('show', 'HEAD:%s' % REG)
    RL = reg.decode('utf-8').split(NL)
    lines = []
    for P in PAPERS:
        key, title, dep, when, at, row, rowline = P
        path = GT.EDITIONS[key]
        rcp, pb = git('show', '%s:%s' % (ED1, path))
        rch, ph = git('show', 'HEAD:%s' % path)
        PL = pb.decode('utf-8').split(NL)
        case(rcp == 0 and rch == 0 and pb == ph and bool(pb), '%s: the edition at the papers` %s and at HEAD, equal' % (key, ED1))
        case(PL[at - 3] == '## For readers of the deposited edition' and 'deposited' in PL[at - 1] and dep in PL[at - 1],
             '%s: its :%d names the deposited edition (%s), under its heading For readers of the deposited edition at :%d' % (key, at, dep, at - 2))
        cells = [c.strip() for c in RL[rowline - 1].split('|')]
        case(len(cells) > 5 and cells[1] == row and cells[4] == 'v5.18' and 'v5.10.2' in RL[rowline - 1],
             '%s: REGISTRY :%d is row %s and gives the version %s' % (key, rowline, row, dep))
        lines.append(dated(P))
    case(len(lines) == 1, 'one dated line, for the one edition')
    case(all('ITS DEPOSITED EDITION IS v5.10.2' in l.split('**')[1] for l in lines), 'it names the deposited edition')
    case(all(CHANGE[P[0]] in l for P, l in zip(PAPERS, lines)), 'the dated line says in its sentence what the edition changes')
    case(all(l.endswith('No entry is filed by this line.') for l in lines), 'the dated line says no entry is filed by it')
    case(all(l.count('`') % 2 == 0 for l in lines) and '`a` b`'.count('`') % 2 == 1,
         'the appended paragraph`s code spans closed (an even count of backticks) ; PLANTED: an odd count is found')
    add = ''.join(NL + p + NL for p in lines)
    case(not re.search(r'^## E-', add, re.M), '(9)(c): no entry in what is appended')
    new = er + add.encode('utf-8')
    case(new.startswith(er) and new.count(b'\n') == er.count(b'\n') + 2, 'the file a prefix of the composition, 2 line ends added (1 line, '
         'after one blank line)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    PLb = git('show', '%s:%s' % (ED1, GT.EDITIONS['APTS']))[1].decode('utf-8').split(NL)
    case(not PLb[2040].startswith('## For readers of the deposited edition'),
         'PLANTED (negative): A Place to Stand v7.12 :2041 is not the deposited edition`s heading (the check can fail)')
    cells_bad = [c.strip() for c in RL[86].split('|')]
    case(cells_bad[4] != 'v5.18', 'PLANTED (negative): REGISTRY :87 read for v5.18 fails (the row check can fail)')
    print('b816 -- (R426)(9)(b): THE DATED LINE OF ERRATA, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for p in lines:
        print('  ' + (p if mode != 'write' else p[:200]))   # ### the dry prints the paragraph whole, for the read by hand before the write
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **ENTRIES 0 ; DATED LINES 1 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
        return 0
    p = os.path.join(K.PP, ER)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    back = open(p, 'rb').read()
    eq = back == new
    first = er.count(b'\n') + 2
    rows = [dict(item='dated line %s' % P[0], er_line=first, lines=1, deposited=P[2], sha=sha(para)[:16]) for P, para in zip(PAPERS, lines)]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b816 -- (R426)(9)(b), (c): THE ONE DATED LINE APPENDED TO ERRATA.md BY tools/b816_errata.py write, NO ENTRY FILED (%s)' % stamp, '',
            '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ['  %s (deposited %s) -> ERRATA.md :%d (1 line), sha256 %s' % (r['item'], r['deposited'], r['er_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **ENTRIES 0 ; DATED LINES 1 ; ERRATA.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b816_errata.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b816_errata.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b816', rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
