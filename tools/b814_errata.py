# -*- coding: utf-8 -*-
"""tools/b814_errata.py -- b814, (R424)(9)(b): A DATED LINE FOR EACH OF THE TWENTY EDITIONS, APPENDED TO ERRATA.md, AND NO ENTRY.
From tools/b812_errata.py and tools/b803_errata.py (the form of a paper with no deposited edition), their dated lines' form and checks kept,
under this act's name ((R424)(2)(cf)); written by the Write tool and committed before its run.

(9)(b): "For each edition this act writes, a dated line in ERRATA.md in the form of its dated lines of 14 December 2026 (ERRATA.md :1567 to
:1569), saying which deposited edition the paper has or that it has none. No entry of ERRATA is filed for the sentences on the criterion
... the dated line of each new edition says in a sentence what the kernel holds at v0.61; a paper that takes the re-pin alone says in its line
that its text is otherwise as it stood. THE CORRECTION IN THE INSTRUCTIONS: its dated line says in a sentence what the edition corrects;
where the registry shows a deposited edition of that paper holding the sentence, the closing says so by one line and the entry of ERRATA is
the navigator's to draft for the act after, none being filed at this act."

THE DATED LINES, one for each edition in (6)'s order (part 2's, the control paper first). A paper with a deposited edition (eight) names it,
the line of its own section "For readers of the deposited edition" that names it and the REGISTRY row that gives that version, as :1567
does; a paper with none (twelve) names its own section for readers of an earlier edition (or its Errata section), which names no deposit, and
its REGISTRY row, which with its row updates names no deposit, as :1557 does; the Alpoge paper holds no such section and its line says so.
Then one sentence by the paper's kind: GROUP F (thirteen papers) what SIDE-explicit-formula holds at v0.61; THE CORRECTION (The
Instructions) what the edition corrects, and that the deposited edition v3.3 holds the sentence; THE RE-PIN ALONE (six) that the text is
otherwise as it stood. Each closes "No entry is filed by this line." The editions are the papers' a3c4e33c (nineteen, component 1) and
09f1cc2c (the control paper, [W9]), each equal at HEAD. Sections and rows read at the papers' HEAD by scratch deposits814.py, heads814.py,
nodep814.py and seven814.py (read only); the Level Curves' REGISTRY row names the DOIs of the monograph and two kernels in its pins'
currency clause, none its own, and that clause is set aside by the row check (read by hand).

  python -X utf8 -I -u tools/b814_errata.py dry|write    write: ERRATA.md in the papers' repository; data/b814_errata.txt and .json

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
import b814_worklist as K   # noqa: E402
import b814_keys as KT      # noqa: E402
import b814_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
DATE = '2026-12-15'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
ED19, EDEPS = 'a3c4e33c', '09f1cc2c'
DEPOSIT_RX = re.compile(r'deposit|Zenodo|DOI', re.I)
ROWDEP_RX = re.compile(r'Zenodo|DOI|PUBLISHED|deposited as')
LEVEL_CURRENCY = re.compile(r'currency → wave \([^)]*\)')
# ### (key, the short title, its kind F | C | R, the deposited edition or None, its date as said, the line of its own section that names the
# ### deposit (or the heading of its section for readers of an earlier edition, or None), the REGISTRY row, the row's line (deposited) or None)
PAPERS = (
    ('EPS', 'The Control at Discriminant −23', 'F', None, None, 587, '1.5c-24', None),
    ('OPP', 'Weil Positivity Is Equivalent to the Riemann Hypothesis', 'F', 'v1.0', 'deposited in July 2026', 90, 'd1-8', 90),
    ('WSC', 'Which Structure Confines the Zeros?', 'F', 'v2.3', 'of 24 July 2026', 217, 'd1-3', 85),
    ('INV', 'Invariance Barriers', 'F', None, None, 182, '1.5h-8', None),
    ('SI', 'Spectral Inertness of the Product Formula', 'F', 'v2.3', 'of 24 July 2026', 156, 'd1-4', 86),
    ('PATHS', 'Paths to the critical line', 'F', None, None, 344, '1.5a-5', None),   # ### its own head's case, as ERRATA :1561 has it
    ('ALP', "The Alpöge Archive Beside Weil's Criterion and Its Control at Discriminant −23", 'F', None, None, None, '1.5a-12', None),
    ('EXCL', 'The Exclusion Argument for ξ(s), Step by Step', 'F', None, None, 182, '1.5a-9', None),
    ('US', 'The Unconditional Surround of ξ', 'F', None, None, 227, '1.5a-6', None),
    ('BAL', 'Balance and Positivity', 'F', None, None, 162, '1.5c-16', None),
    ('SEVEN', 'The Instructions in the Specification of ξ(s)', 'C', 'v3.3', 'of 24 July 2026', 238, 'd1-5', 87),
    ('PAIR', 'The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24', 'F', None, None, 134, '1.5e-7', None),
    ('ARITY', 'Index Arity at the Critical Line', 'F', None, None, 123, '1.5a-7', None),
    ('APTS', 'A Place to Stand', 'F', 'v5.10.2', 'deposited in July 2026', 2045, 'd1-1', 83),
    ('RES', 'The Residue of the Riemann Hypothesis', 'R', None, None, 279, '1.5a-8', None),
    ('LEVEL', 'The Level Curves of the Real Part of ξ', 'R', None, None, 145, '1.5g-4', None),
    ('SIL', 'The Silence of Foundations', 'R', 'v2.3', 'of 24 July 2026', 189, 'd1-7', 89),
    ('EXH', 'Exhaustive Enumeration as a Mathematical Method', 'R', 'v2.3', 'of 24 July 2026', 154, 'd1-2', 84),
    ('THIRD', 'The Third Identity Element of Arithmetic', 'R', 'v2.3', 'of 24 July 2026', 224, 'd1-6', 88),
    ('SIMP', 'Simplicity of Riemann Zeros', 'R', None, None, 147, '1.5b-6', None),
)
KERNEL = ('At v0.61 SIDE-explicit-formula holds that, at each positive definite binary form with integer coefficients that represents 1, the '
          'inequality on the arithmetic side of the form\'s explicit formula holds at every test function of the class exactly when every zero '
          'of the form\'s function, away from 0, 1 and the negative integers, has real part 1/2 (`fam_criterion_of_represents_one`): an '
          'equivalence, whose verdict is compiled at the control alone; the edition says so where it speaks of the control\'s family, and each '
          'of its rows that cites that kernel cites it at v0.61.')
DEPOSITED_SEVEN = 'outputs/DEPOSITED-v1.1.2/Seven_Mechanism_Classes.md'
DEPOSITED_SEVEN_AT = 67
DEPOSITED_SEVEN_NEEDLE = 'The Epstein zeta functions provide model-theoretic separation: they possess C₃ (functional equation) but lack C₅'
CORRECTION = ('The edition corrects the sentence of v5.4 that the Epstein zeta functions possess C₃ (functional equation) and lack C₅ '
              '(multiplicative spectral structure): a binary form of class number 1 has a series with an Euler product, and the edition says it '
              'of the Epstein zeta function of x² + xy + 6y², whose coefficients are not multiplicative (`zq_coeff_not_multiplicative`, row C13); '
              'its pin names SIDE-explicit-formula at v0.61. The deposited edition v3.3 holds the sentence it corrects (`%s:%d`), and its '
              'entry is the navigator\'s to draft for the act after.' % (DEPOSITED_SEVEN, DEPOSITED_SEVEN_AT))
REPIN = 'Its rows that cite SIDE-explicit-formula cite it at v0.61 and its pin names that tag; its text is otherwise as it stood in %s.'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def version(path):
    m = re.search(r'_v(\d+(?:_\d+)*)\.md$', path)
    return 'v' + m.group(1).replace('_', '.')


def upper(title):
    """the heading's capitals; xi and xi(s) kept in small letters, Riemann's capital Xi being another function (b814 mend after the dry of
    18:26:53Z)"""
    return title.upper().replace('Ξ(S)', 'ξ(s)').replace('Ξ', 'ξ')


def dated(P, PL):
    key, title, kind, dep, when, at, row, rowline = P
    title_h = upper(title)
    path = GT.EDITIONS[key]
    v = version(path)
    commit = EDEPS if key == 'EPS' else ED19
    accepted = ', its composition accepted in the place of part 2\'s digest by the author\'s word [W9]' if key == 'EPS' else ''
    if dep:
        h = '**Dated line (%s, b814, `(R424)`(9)(b)) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (DATE, title_h, v, dep)
        body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R424)`%s; its deposited edition is %s, %s, the one its own '
                'section "For readers of the deposited edition" names (`%s:%d`), and REGISTRY row %s gives that version (`REGISTRY.md:%d`).'
                % (title, v, path, commit, accepted, dep, when, path, at, row, rowline))
    elif at:
        sec = PL[at - 1].lstrip('#').strip()
        h = '**Dated line (%s, b814, `(R424)`(9)(b)) — %s %s: NO DEPOSITED EDITION.**' % (DATE, title_h, v)
        body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R424)`%s; the paper has none: its own section "%s" (`%s:%d`) '
                'names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, commit, accepted, sec, path, at, row))
    else:
        h = '**Dated line (%s, b814, `(R424)`(9)(b)) — %s %s: NO DEPOSITED EDITION.**' % (DATE, title_h, v)
        body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R424)`%s; the paper has none: it holds no section for readers of '
                'an earlier edition and names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, commit, accepted, row))
    said = KERNEL if kind == 'F' else CORRECTION if kind == 'C' else REPIN % version(GT.EARLIER[key])
    return h + ' ' + body + ' ' + said + ' No entry is filed by this line.'


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    case([P[0] for P in PAPERS] == list(GT.ORDER), 'the twenty papers in (6)`s order, the gate tool`s ORDER')
    case(all(P[1].lower() in GT.TITLES[P[0]].lower() for P in PAPERS), 'each short title read inside its edition`s own head title')
    case(sum(1 for P in PAPERS if P[2] == 'F') == 13 and [P[0] for P in PAPERS if P[2] == 'C'] == ['SEVEN']
         and [P[0] for P in PAPERS if P[2] == 'R'] == ['RES', 'LEVEL', 'SIL', 'EXH', 'THIRD', 'SIMP'],
         'the kinds: group F 13 papers, the correction The Instructions, the re-pin alone the six of (R424)(4)(c)')
    rc, er = git('show', 'HEAD:%s' % ER)
    work = open(os.path.join(K.PP, ER), 'rb').read()
    case(rc == 0 and work == er, 'ERRATA.md: its working file its blob at the papers` HEAD')
    case(er.endswith(b'\n') and not er.endswith(b'\n\n'), 'ERRATA.md ends with one line end (its last line :%d)' % er.count(b'\n'))
    ers = er.decode('utf-8')
    EL = ers.split(NL)
    ACT_RX = re.compile(r'\bb814\b')
    case(not ACT_RX.search(ers) and bool(ACT_RX.search('(2026-12-15, b814, `(R424)`(9)(b))')) and not ACT_RX.search('`2b234fcdb814750d`'),
         'ERRATA.md holds no line of b814 (the name read as a word: %d substring hit(s)) ; PLANTED: a dated line of b814 is found, a hash '
         'holding the letters passes' % ers.count('b814'))
    case(EL[1566].startswith('**Dated line (2026-12-14, b812, `(R422)`(9)(b)) — WHICH STRUCTURE CONFINES THE ZEROS? v3.1.7: ITS DEPOSITED EDITION IS v2.3.**')
         and EL[1568].startswith('**Dated line (2026-12-14, b812, `(R422)`(9)(b)) — WEIL POSITIVITY IS EQUIVALENT TO THE RIEMANN HYPOTHESIS v3.7: ITS DEPOSITED EDITION IS v1.0.**')
         and EL[1556].startswith('**Dated line (2026-12-14, b809, `(R419)`(9)(b)) — THE CONTROL AT DISCRIMINANT −23 v1.10: NO DEPOSITED EDITION.**'),
         'ERRATA :1567 and :1569 the form`s lines, as (9)(b) names them, and :1557 the form of a paper with none')
    rr, reg = git('show', 'HEAD:%s' % REG)
    RL = reg.decode('utf-8').split(NL)
    lines = []
    for P in PAPERS:
        key, title, kind, dep, when, at, row, rowline = P
        path = GT.EDITIONS[key]
        commit = EDEPS if key == 'EPS' else ED19
        rcp, pb = git('show', '%s:%s' % (commit, path))
        rch, ph = git('show', 'HEAD:%s' % path)
        PL = pb.decode('utf-8').split(NL)
        case(rcp == 0 and rch == 0 and pb == ph and bool(pb), '%s: the edition at the papers` %s and at HEAD, equal' % (key, commit))
        if dep:
            needle = 'July 2026' if key == 'OPP' else dep   # ### the criterion paper's :90 names its deposit by its month, as b812's check read it
            case(PL[at - 3] == '## For readers of the deposited edition' and 'deposited' in PL[at - 1] and needle in PL[at - 1],
                 '%s: its :%d names the deposited edition (%s), under its heading For readers of the deposited edition at :%d' % (key, at, needle, at - 2))
            cells = [c.strip() for c in RL[rowline - 1].split('|')]
            want = 'v5.18' if dep == 'v5.10.2' else dep
            case(len(cells) > 5 and cells[1] == row and cells[4] == want and (dep != 'v5.10.2' or 'v5.10.2' in RL[rowline - 1]),
                 '%s: REGISTRY :%d is row %s and gives the version %s' % (key, rowline, row, dep))
        else:
            if at:
                j = at
                while j < len(PL) and not PL[j].startswith('#'):
                    j += 1
                sect = NL.join(PL[at - 1:j])
                case(PL[at - 1].startswith('#') and (PL[at - 1].lstrip('#').strip().startswith('For readers of') or PL[at - 1].lstrip('#').strip() == 'Errata')
                     and not DEPOSIT_RX.search(sect), '%s: its section at :%d to :%d names no deposit' % (key, at, j))
            else:
                case(not any(l.startswith('#') and ('For readers of' in l or 'Errata' in l) for l in PL) and not DEPOSIT_RX.search(pb.decode('utf-8')),
                     '%s: no section for readers of an earlier edition or of errata, and no deposit named in the whole edition' % key)
            rows_of = [l for l in RL if re.search(r'(\(|\| )%s(;|\s\|)' % re.escape(row), l)]
            if key == 'LEVEL':
                rows_of = [LEVEL_CURRENCY.sub('', l) for l in rows_of]
            case(bool(rows_of) and not any(ROWDEP_RX.search(l) for l in rows_of),
                 '%s: REGISTRY row %s with its row updates (%d lines) names no deposit%s' % (
                     key, row, len(rows_of), ' (its pins` currency clause set aside)' if key == 'LEVEL' else ''))
        lines.append(dated(P, PL))
    # ### the deposited edition of The Instructions holds the sentence the edition corrects ((9)(b))
    rcd, db = git('show', 'HEAD:%s' % DEPOSITED_SEVEN)
    DL = db.decode('utf-8').split(NL)
    case(rcd == 0 and DEPOSITED_SEVEN_NEEDLE in DL[DEPOSITED_SEVEN_AT - 1],
         'The Instructions: the deposited copy %s holds the corrected sentence at :%d' % (DEPOSITED_SEVEN, DEPOSITED_SEVEN_AT))
    r87 = [c.strip() for c in RL[86].split('|')]
    case(r87[1] == 'd1-5' and r87[4] == 'v3.3', 'The Instructions: REGISTRY :87 is row d1-5 and gives the deposited version v3.3')
    rc55, b55 = git('show', 'HEAD:%s' % GT.EDITIONS['SEVEN'])
    case('The Epstein zeta function of x² + xy + 6y² is the separating example for one pair' in b55.decode('utf-8')
         and 'The Epstein zeta functions are the separating example' not in b55.decode('utf-8'),
         'The Instructions v5.5 holds the corrected sentence and not v5.4`s')
    case(len(lines) == 20 and len(set(l.split('—')[1].split(':')[0] for l in lines)) == 20, 'twenty dated lines, one for each edition')
    case(sum(1 for l in lines if 'ITS DEPOSITED EDITION IS' in l.split('**')[1]) == 8
         and sum(1 for l in lines if 'NO DEPOSITED EDITION' in l.split('**')[1]) == 12, 'eight name a deposited edition, twelve say the paper has none')
    case(sum(l.count(KERNEL) for l in lines) == 13 and sum(l.count(CORRECTION) for l in lines) == 1
         and sum(1 for l in lines if 'its text is otherwise as it stood in v' in l) == 6,
         'what the kernel holds at v0.61 in the thirteen of group F, the correction in The Instructions, the text as it stood in the six')
    case(all(l.endswith('No entry is filed by this line.') for l in lines), 'each dated line says no entry is filed by it ((9)(b))')
    case(all(l.count('`') % 2 == 0 for l in lines) and '`a` b`'.count('`') % 2 == 1,
         'each dated line`s code spans closed (an even count of backticks) ; PLANTED: an odd count is found')
    add = ''.join(NL + p + NL for p in lines)
    new = er + add.encode('utf-8')
    case(new.startswith(er) and new.count(b'\n') == er.count(b'\n') + 40, 'the file a prefix of the composition, 40 line ends added')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    case('Ξ' not in add and upper('The Unconditional Surround of ξ') == 'THE UNCONDITIONAL SURROUND OF ξ'
         and add.count('ξ(s)') >= 2, 'no capital Xi in what is appended, xi(s) kept in the headings ; PLANTED: a title with xi keeps it')
    PLb =git('show', '%s:%s' % (ED19, GT.EDITIONS['RES']))[1].decode('utf-8').split(NL)
    case(not (PLb[278].startswith('## For readers of the deposited edition')), 'PLANTED (negative): The Residue`s :279 is not a deposited edition`s heading (the check can fail)')
    cells_bad = [c.strip() for c in RL[89].split('|')]
    case(cells_bad[4] != 'v2.3', 'PLANTED (negative): REGISTRY :90 read for v2.3 fails (the row check can fail)')
    raw218 = [l for l in RL if re.search(r'(\(|\| )1\.5g-4(;|\s\|)', l)]
    case(any(ROWDEP_RX.search(l) for l in raw218), 'PLANTED (negative): the Level Curves` row with its currency clause kept names a DOI (the set-aside is needed)')
    print('b814 -- (R424)(9)(b): THE DATED LINES OF ERRATA, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for p in lines:
        print('  ' + (p if mode != 'write' else p[:200]))   # ### the dry prints each line whole, for the read by hand before the write
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **ENTRIES 0 ; DATED LINES 20 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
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
        rows.append(dict(item='dated line %s' % P[0], er_line=n, lines=1, kind=P[2], deposited=P[3], sha=sha(para)[:16]))
        n += 2
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b814 -- (R424)(9)(b): THE TWENTY DATED LINES APPENDED TO ERRATA.md, NO ENTRY FILED, BY tools/b814_errata.py write (%s)' % stamp, '',
            '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '',
            '### THE CORRECTION IN THE INSTRUCTIONS, (9)(b): the deposited edition v3.3 (REGISTRY d1-5, :87) holds the sentence the edition corrects',
            '### (%s:%d); the closing says so by one line and the entry of ERRATA is the navigator`s to draft for the act after.' % (DEPOSITED_SEVEN, DEPOSITED_SEVEN_AT), '']
    bank += ['  %s (%s%s) -> ERRATA.md :%d (%d line), sha256 %s' % (r['item'], r['kind'], ', deposited ' + r['deposited'] if r['deposited'] else ', none deposited',
                                                                    r['er_line'], r['lines'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **ENTRIES 0 ; DATED LINES 20 ; ERRATA.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, n - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b814_errata.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b814_errata.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b814', rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
