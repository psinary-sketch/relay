# -*- coding: utf-8 -*-
"""tools/b817_errata.py -- b817, (R427)(9)(b) AND (c): TWO DATED LINES, FOR THE CRITERION PAPER v3.9 AND INDEX ARITY AT THE CRITICAL LINE
v1.9, APPENDED TO ERRATA.md; NO ENTRY.
From tools/b816_errata.py, carried by tools/standing/fold.py carry and written whole for this act by the Write tool ((R427)(2)(co)): its
dated line's form and checks kept for two editions, one with a deposited edition and one with none; committed before its run.

(9)(b): "For each edition this act writes, a dated line in ERRATA.md in the form of its dated lines of 15 December 2026 (ERRATA.md :1611 to
:1623 and :1639), saying which deposited edition the paper has or that it has none, and in a sentence what the edition changes."

THE DATED LINES, each in the form of the paper's own dated lines before it (ERRATA :1573, b814, the criterion paper v3.8, ITS DEPOSITED
EDITION IS v1.0; ERRATA :1621, b815, Index Arity v1.8, NO DEPOSITED EDITION): the deposited edition and the line of the paper's own section
that names it, with the REGISTRY row; or the section that names no deposit and the row that names none; then the sentence of what the
edition changes, by its keys as part 2's head and (R427)(4)(c) name them, and "No entry is filed by this line." The editions are the papers'
0fc03312, equal at HEAD. The date is the act's, 2026-12-16.

  python -X utf8 -I -u tools/b817_errata.py dry|write    write: ERRATA.md in the papers' repository; data/b817_errata.txt and .json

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
import b817_worklist as K   # noqa: E402
import b817_keys as KT      # noqa: E402
import b817_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
DATE = '2026-12-16'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
ED1 = '0fc03312'   # ### the papers' commit of the two editions (data/b817_steps.json, step 6)
CHANGE = {
    'OPP': ('The edition says in its body what its rows C29 to C33 hold (keys WP-K1 and WP-K2), gives the control\'s family its own '
            'paragraph (WP-K3), states what the kernel holds at ζ with no premise in its own terms (WP-K4), names the Alpöge archive in one '
            'sentence as context for the row C10 and in its Placement (WP-K1, WP-K5), takes out a count its text gave no list for (WP-K6), and '
            'opens its References with the contribution statement and lists the note that accompanied the archive\'s release (WP-K7, WP-K8). '
            'Its gate printed no item (relay `data/b817_gate_read_OPP.txt`); its text is otherwise as it stood in v3.8, its version lines apart.'),
    'ARITY': ('The edition says in its table\'s row for ζ in §3 what is compiled of the positivity, Weil\'s, a form on pairs, and of its '
              'equivalence (A1), the same criterion compiled at each binary form that represents 1, with the negative verdict at the control '
              'among them (A3), whose zero off the line A2 holds, and names the criterion paper for where the Hypothesis stands (key IA-H1); '
              'the verdict is set beside A3 here, where the row cites A2 (the seat\'s note of its gate read). Its gate printed no item (relay '
              '`data/b817_gate_read_ARITY.txt`); its text is otherwise as it stood in v1.8, its version lines apart.'),
}
# ### (key, the title as the dated lines give it, the deposited edition or None, its date as said, the line of its own section that names the
# ### deposit or the section's heading line, the section's heading, the REGISTRY row, the row's line)
PAPERS = (
    ('OPP', 'Weil Positivity Is Equivalent to the Riemann Hypothesis', 'v1.0', 'deposited in July 2026', 95,
     '## For readers of the deposited edition', 'd1-8', 90),
    ('ARITY', 'Index Arity at the Critical Line', None, None, 123, '## For readers of the edition of 1 October 2026', '1.5a-7', 146),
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
    key, title, dep, when, at, head, row, rowline = P
    path = GT.EDITIONS[key]
    v = version(path)
    if dep:
        h = '**Dated line (%s, b817, `(R427)`(9)(b)) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (DATE, upper(title), v, dep)
        body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R427)`; its deposited edition is %s, %s, the one its own '
                'section "For readers of the deposited edition" names (`%s:%d`), and REGISTRY row %s gives that version (`REGISTRY.md:%d`).'
                % (title, v, path, ED1, dep, when, path, at, row, rowline))
    else:
        h = '**Dated line (%s, b817, `(R427)`(9)(b)) — %s %s: NO DEPOSITED EDITION.**' % (DATE, upper(title), v)
        body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R427)`; the paper has none: its own section "%s" (`%s:%d`) '
                'names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, ED1, head[3:], path, at, row))
    return h + ' ' + body + ' ' + CHANGE[key] + ' No entry is filed by this line.'


def section(PL, at):
    """the section's lines from its heading at :at to the next heading or the end"""
    out = []
    for l in PL[at:]:
        if l.startswith('## '):
            break
        out.append(l)
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    case([P[0] for P in PAPERS] == list(GT.ORDER) == ['OPP', 'ARITY'], 'the two papers, the gate tool`s ORDER')
    case(all(P[1].lower() in GT.TITLES[P[0]].lower() for P in PAPERS), 'each short title read inside its edition`s own head title')
    rc, er = git('show', 'HEAD:%s' % ER)
    work = open(os.path.join(K.PP, ER), 'rb').read()
    case(rc == 0 and work == er, 'ERRATA.md: its working file its blob at the papers` HEAD')
    case(er.endswith(b'\n') and not er.endswith(b'\n\n'), 'ERRATA.md ends with one line end (its last line :%d)' % er.count(b'\n'))
    ers = er.decode('utf-8')
    EL = ers.split(NL)
    ACT_RX = re.compile(r'\bb817\b')
    case(not ACT_RX.search(ers) and bool(ACT_RX.search('(2026-12-16, b817, `(R427)`(9)(b))')) and not ACT_RX.search('`2b234fcdb817750d`'),
         'ERRATA.md holds no line of b817 (the name read as a word: %d substring hit(s)) ; PLANTED: a dated line of b817 is found, a hash '
         'holding the letters passes' % ers.count('b817'))
    case(EL[1610].startswith('**Dated line (2026-12-15, b815, `(R425)`(9)(b)) — A PLACE TO STAND v7.11: ITS DEPOSITED EDITION IS v5.10.2.**')
         and EL[1620].startswith('**Dated line (2026-12-15, b815, `(R425)`(9)(b)) — INDEX ARITY AT THE CRITICAL LINE v1.8: NO DEPOSITED EDITION.**')
         and EL[1638].startswith('**Dated line (2026-12-15, b816, `(R426)`(9)(b)) — A PLACE TO STAND v7.12: ITS DEPOSITED EDITION IS v5.10.2.**')
         and EL[1572].startswith('**Dated line (2026-12-15, b814, `(R424)`(9)(b)) — WEIL POSITIVITY IS EQUIVALENT TO THE RIEMANN HYPOTHESIS v3.8: ITS DEPOSITED EDITION IS v1.0.**'),
         'ERRATA :1611, :1621 and :1639 the form`s lines, as (9)(b) names them, and :1573 the criterion paper`s own dated line before')
    rr, reg = git('show', 'HEAD:%s' % REG)
    RL = reg.decode('utf-8').split(NL)
    lines = []
    for P in PAPERS:
        key, title, dep, when, at, head, row, rowline = P
        path = GT.EDITIONS[key]
        rcp, pb = git('show', '%s:%s' % (ED1, path))
        rch, ph = git('show', 'HEAD:%s' % path)
        PL = pb.decode('utf-8').split(NL)
        case(rcp == 0 and rch == 0 and pb == ph and bool(pb), '%s: the edition at the papers` %s and at HEAD, equal' % (key, ED1))
        cells = [c.strip() for c in RL[rowline - 1].split('|')]
        if dep:
            case(PL[at - 3] == head and when in PL[at - 1],
                 '%s: its :%d names the deposit (%s), under its heading For readers of the deposited edition at :%d' % (key, at, when, at - 2))
            case(len(cells) > 5 and cells[1] == row and cells[4] == dep,
                 '%s: REGISTRY :%d is row %s and gives the version %s' % (key, rowline, row, dep))
        else:
            sec = section(PL, at)
            case(PL[at - 1] == head and not any('deposit' in l.lower() for l in sec),
                 '%s: its :%d is the heading %s, and its section (%d lines) names no deposit' % (key, at, head[3:], len(sec)))
            case(len(cells) > 3 and cells[1] == row and 'zenodo' not in RL[rowline - 1].lower() and 'published' not in RL[rowline - 1].lower(),
                 '%s: REGISTRY :%d is row %s and names no deposit' % (key, rowline, row))
        lines.append(dated(P))
    case(len(lines) == 2, 'two dated lines, one for each edition')
    case('ITS DEPOSITED EDITION IS v1.0' in lines[0].split('**')[1] and 'NO DEPOSITED EDITION' in lines[1].split('**')[1],
         'the first names the deposited edition, the second says it has none')
    case(all(CHANGE[P[0]] in l for P, l in zip(PAPERS, lines)), 'each dated line says in its sentence what the edition changes')
    case(all(l.endswith('No entry is filed by this line.') for l in lines), 'each dated line says no entry is filed by it')
    case(all(l.count('`') % 2 == 0 for l in lines) and '`a` b`'.count('`') % 2 == 1,
         'the appended paragraphs` code spans closed (an even count of backticks) ; PLANTED: an odd count is found')
    add = ''.join(NL + p + NL for p in lines)
    case(not re.search(r'^## E-', add, re.M), '(9)(c): no entry in what is appended')
    new = er + add.encode('utf-8')
    case(new.startswith(er) and new.count(b'\n') == er.count(b'\n') + 4, 'the file a prefix of the composition, 4 line ends added (2 lines, '
         'each after one blank line)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    PLb = git('show', '%s:%s' % (ED1, GT.EDITIONS['OPP']))[1].decode('utf-8').split(NL)
    case(PLb[90] != '## For readers of the deposited edition',
         'PLANTED (negative): the criterion paper v3.9 :91 is not the deposited edition`s heading (the check can fail)')
    cells_bad = [c.strip() for c in RL[86].split('|')]
    case(cells_bad[1] != 'd1-8', 'PLANTED (negative): REGISTRY :87 read for row d1-8 fails (the row check can fail)')
    PLa = git('show', '%s:%s' % (ED1, GT.EDITIONS['ARITY']))[1].decode('utf-8').split(NL)
    case(any('deposit' in l.lower() for l in section(PLb, 93)),
         'PLANTED (negative): the criterion paper`s own section read by the no-deposit check names a deposit (the check can fail)')
    print('b817 -- (R427)(9)(b): THE DATED LINES OF ERRATA, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for p in lines:
        print('  ' + (p if mode != 'write' else p[:200]))   # ### the dry prints each paragraph whole, for the read by hand before the write
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl) or not PLa:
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
    rows = [dict(item='dated line %s' % P[0], er_line=first + 2 * k, lines=1, deposited=P[2] or 'NONE', sha=sha(para)[:16])
            for k, (P, para) in enumerate(zip(PAPERS, lines))]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b817 -- (R427)(9)(b), (c): THE TWO DATED LINES APPENDED TO ERRATA.md BY tools/b817_errata.py write, NO ENTRY FILED (%s)' % stamp, '',
            '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ['  %s (deposited %s) -> ERRATA.md :%d (1 line), sha256 %s' % (r['item'], r['deposited'], r['er_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **ENTRIES 0 ; DATED LINES 2 ; ERRATA.md :%d AND :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, first + 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b817_errata.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b817_errata.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b817', rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
