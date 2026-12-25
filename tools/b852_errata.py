# -*- coding: utf-8 -*-
"""tools/b852_errata.py -- b852, (R462)(9): THE DATED LINES OF ERRATA.md FOR THIS ACT'S SIXTEEN EDITIONS.

b852's own: carried from tools/b851_errata.py by the standing carry (data/b852_carry_errata.txt; b851 -> b852, b850 -> b851, R461 -> R462,
R460 -> R461) and set at step zero by scratch seterr852.py ((R462)(2)(gp), (9)) to this act's name, counts and page: one mode, own; ERRATA ends
at b851's dated line for The Exclusion Argument v1.16 (read at step zero, :2476). Its form is b851's, which (R462)(9) names -- one dated line
a paper, the deposited edition read from the paper's own section and from REGISTRY, the keys of group A counted beside the version keys, the
sentence of (9) for the paper (NINE, the seat's from (9) and (4)(c)), the gate's items and the route of entry said, no entry filed, each
control able to fail and a control not as wanted holding the whole write. No Glossary entry is written at this act.

  own  (R462)(9): a dated line for each edition this act writes, from b852's modules and banks (tools/b852_keys.py, tools/b852_gate.py,
       data/b852_keys.txt, data/b852_gate_read_<KEY>.txt, data/b852_author_answers.txt), the keys of group A (147) beside the version keys
       (17), 164 in sixteen papers; the sentence (9) names for each of the sixteen (NINE), A Place to Stand's saying that the code reading R6
       left with row B3 and the readings after it are renumbered, Paths to the Critical Line's giving its old section numbers beside the new;
       no paper carried by (3)(c), the gate having no default; no line of the one global step at this act (theta none). The gate tool's keys
       are read from the gate tool once it stands (b842's defect (h)). Banks data/b852_errata.txt and .json.

The papers' commit of the editions is read from the papers' history (the commit that added each edition), never typed.

  python -X utf8 -I -u tools/b852_errata.py own dry|write

No identifier or host form in what it appends (counted, never printed); no value of a zero; no git write; nothing fetched.
"""
import hashlib
import importlib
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
import b852_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
DEP_HEAD = '## For readers of the edition deposited in July 2026'
DEPOSIT_RX = re.compile(r'(?i:deposit|zenodo)|\bDOI\b')
NOTDEP_RX = re.compile(r'not deposited|and not in the deposit', re.I)   # ### b842 defects (i): The Control v1.20 :590, a key's new words for v1.19's "not deposited"
ROWDEP_RX = re.compile(r'Zenodo|DOI|PUBLISHED|deposited as')
LEVEL_CURRENCY = re.compile(r'currency → wave \([^)]*\)')
HEAD_ONLY = ('OPP',)
THETA = ("The earlier editions gave the one global step as an argument with no support named; what this edition says is that the step is "
         "argued on three supports, with the row of the determination at SIDE-lv-conservation v0.19.0.")
# ### b852, (R462)(9): the sentence of the clause for each of the sixteen papers, each the seat`s from (9) and (4)(c) (scratch seterr852.py at
# ### step zero), each closing on a bracket that names its own paper`s keys of group A by the first and the last (a control below); the line
# ### of Paths gives its old section numbers beside the new, set at component 4 from the edition when written, the marker refused at the write.
# ### Each read against (9)`s words and against the paper`s gate read before the write.
PATHS_MARK = '<THE OLD NUMBERS BESIDE THE NEW, SET AT COMPONENT 4 FROM THE EDITION>'
NINE = {
    'APTS': ('Its pages before Part I are re-cut whole, in the order On This Work, The Account in Brief, How to Read This Work, the method said by its steps; the passage on the sets of seven moves from Chapter 3 to Chapter 7; §25.7 leaves the body, its content standing in the back-matter table; the code reading R6 of its Appendix R left the monograph with row B3 of the Correspondence and the row of SIDE-cosmo in the table of pins, and the readings after it are renumbered, R7 to R10 taking R6 to R9; each citation of Paths to the Critical Line by section moves to its new number (PS-A1 to PS-A47).'),
    'PATHS': ('Its sections are renumbered, nine standing as six in the streamlined order with no result leaving, the old numbers beside the new: §1 and §2 → §1, §3 → §2, §4, §5 and §6 → §3, §7 → §4, §8 → §5, §9 → §6; its section on the registers is re-cut as the located statement in its other forms, and three denials are said as what is the case (PA-A1 to PA-A36).'),
    'OPP': ('The criterion across the family of binary forms that represent 1 is displayed as a theorem under a name, in the words of its row (WP-A1).'),
    'ALP': ("What the paper does with the archive's route is said as its own part (B) says it, with the archive's compile certified by others; the account's premise is named as in The Instructions, in its Section 2, its heading, one cell and its Glossary (AL-A1 to AL-A7)."),
    'EPS': ("The control's second job is said in its Summary; of the two decimal values, it says that the sign at Z is compiled and that the values are certified in ball arithmetic; Appendix A says unrepresented of a prime that splits and that the principal form does not represent (CT-A1 to CT-A13)."),
    'WSC': ('The criterion across the family of binary forms that represent 1 is displayed as a theorem under a name, in the words of its row, and its closing sentence leaves (WS-A1 and WS-A2).'),
    'RES': ("Its Summary's answers are said by their content; the type is said as a definition, with Weil's pairing its instance over a function field and none known over ℚ; the theorem of §7 is named where a premise was said to be assumed; Step 7 of Appendix A gives the two bounds it combines and the size of the bracket; each citation of Paths to the Critical Line by section moves to its new number (RS-A1 to RS-A8)."),
    'SEVEN': ('The premise that the catalogue covers is named, at each of its places, as the premise that remains once each class is checked, with no count of premises; a paragraph at its head states the criterion, the control at discriminant −23 and what a proof at ζ must use (IN-A1 to IN-A9).'),
    'EXH': ('In the place of a closing sentence, a paragraph at its head states the criterion, the control at discriminant −23 and what a proof at ζ must use; the name domain Ostrowski is given its source at its opening use, and three cells of the table of domains are said in a clause each (EE-A1 to EE-A4).'),
    'EXCL': ('A closing section, What the steps give, is written from its own sentences (EX-A1).'),
    'SI': ('In the place of a closing sentence, a paragraph at its head states the criterion, the control at discriminant −23 and what a proof at ζ must use; the monograph is named by its title, the classical theorem is called classical, and the paragraph on contributions to Mathlib leaves with its heading (SI-A1 to SI-A5).'),
    'SIL': ('In the place of a closing sentence, a paragraph at its head states the criterion, the control at discriminant −23 and what a proof at ζ must use; the scope is said as a definition, by which the two candidate counterexamples are outside it (SF-A1 to SF-A5).'),
    'THIRD': ('One sentence is said as what is proved and what is read beside it (TI-A1).'),
    'PAIR': ('One sentence is said as what is proved and what is read beside it, or as classical (PR-A1).'),
    'SIMP': ('One sentence is said as what is proved and what is read beside it, or as classical (SZ-A1).'),
    'ARITY': ("Its Summary's second paragraph is said in five sentences; Deligne's means are said as a family with a monodromy group; a paragraph in §3 says that the family of ζ has the shape of the rows that hold on a distinguished part, and its §6 leaves, its two paragraphs standing in §3; each citation of Paths to the Critical Line by section moves to its new number (IA-A1 to IA-A6)."),
}



ST = "Conservation of Spectra, with its parts s-darkness and Sealing Spectra, at the interfaces; Ostrowski's theorem, Tate's Poisson summation on the adeles and Hecke's theorem with the compiled determination of the theta kernel at the transformation stage; the characterization of the zero sets of entire functions of finite order at the output stage; and the two operations of a ring at the primitive stage"


def glossary_of(keys):
    """the Glossary entries a paper took, from its keys of group K: each key's words after 'the Glossary: ', with its id"""
    out = []
    for i, d in keys:
        if group(i) != 'K':
            continue
        m = re.match(r'the Glossary: (.*)$', d)
        out.append('%s (%s)' % (m.group(1) if m else d, i))
    return out


# ### (the short title, the deposited edition or None, the REGISTRY row, the row's line (deposited) or None): b840's INFO, with Exhaustive
# ### Enumeration (row d1-2, REGISTRY :84, its section naming v2.3), Index Arity at the Critical Line (row 1.5a-7, :146 and :896, no
# ### section) and Spectral Inertness (row d1-4, :86, its section naming v2.3), read at step zero (scratch, 2026-12-20 23:2xZ)
INFO = {
    'APTS': ('A Place to Stand', 'v5.10.2', 'd1-1', 83),
    'BAL': ('Balance and Positivity', None, '1.5c-16', None),
    'EXH': ('Exhaustive Enumeration', 'v2.3', 'd1-2', 84),
    'ARITY': ('Index Arity at the Critical Line', None, '1.5a-7', None),   # ### b842 defects (h): the gate tool's key, not IDX as set at step zero
    'SI': ('Spectral Inertness', 'v2.3', 'd1-4', 86),   # ### b842 defects (h): the gate tool's key, not SPEC as set at step zero
    'INV': ('Invariance Barriers in Analytic Number Theory', None, '1.5h-8', None),
    'PATHS': ('Paths to the critical line', None, '1.5a-5', None),
    'SIMP': ('Simplicity of Riemann Zeros', None, '1.5b-6', None),
    'SIL': ('The Silence of Foundations', 'v2.3', 'd1-7', 89),
    'ALP': ("The Alpöge Archive Beside Weil's Criterion and Its Control at Discriminant −23", None, '1.5a-12', None),
    'EPS': ('The Control at Discriminant −23', None, '1.5c-24', None),
    'EXCL': ('The Exclusion Argument for ξ(s), Step by Step', None, '1.5a-9', None),
    'SEVEN': ('The Instructions in the Specification of ξ(s)', 'v3.3', 'd1-5', 87),
    'LEVEL': ('The Level Curves of the Real Part of ξ', None, '1.5g-4', None),
    'PAIR': ('The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24', None, '1.5e-7', None),
    'RES': ('The Residue of the Riemann Hypothesis', None, '1.5a-8', None),
    'US': ('The Unconditional Surround of ξ', None, '1.5a-6', None),
    'THIRD': ('The Third Identity Element of Arithmetic', 'v2.3', 'd1-6', 88),
    'OPP': ('Weil Positivity Is Equivalent to the Riemann Hypothesis', 'v1.0', 'd1-8', 90),
    'WSC': ('Which Structure Confines the Zeros?', 'v2.3', 'd1-3', 85),
}
CFG = {
    'own': dict(
        act='b852', ruling='R462', date='2026-12-25', prose='A', entered='',
        keys_sha='32ae65bdcacd4ffd', n_keys=164, groups=dict(A=147, V=17),
        order=None, items=None, nogate=(), theta=(), ed=None,
        carried=(),   # ### b852 step zero, (R462)(3)(c): a gate read has no default, no paper carried; items read from each gate read
        last_rx=r'^\*\*Dated line \(2026-12-23, b851, `\(R461\)`\(9\)\) — THE EXCLUSION ARGUMENT FOR ξ\(s\), STEP BY STEP v1\.16: NO DEPOSITED EDITION\.\*\*',   # ### b852 step zero: ERRATA :2476
        bank='b852_errata'),
}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def version(path):
    m = re.search(r'_v(\d+(?:_\d+)*)\.md$', path)
    return 'v' + m.group(1).replace('_', '.')


def upper(title):
    return title.upper().replace('Ξ(S)', 'ξ(s)').replace('Ξ', 'ξ')


def group(i):
    m = re.search(r'-([A-Z])\d+$', i)
    return m.group(1) if m else None


def body_of(text):
    L = text.split(NL)
    out, skip, n = [], False, 0
    for l in L:
        if l.startswith('## '):
            skip = l.strip() == '## References'
        if skip:
            n += 1
            continue
        out.append(l)
    return NL.join(out), n


def run(mode, how):
    C = CFG[mode]
    A, R = C['act'], C['ruling']
    try:
        KT = importlib.import_module('%s_keys' % A)
        GT = importlib.import_module('%s_gate' % A)
    except Exception as e:
        print('%s -- (R462)(9): THE DATED LINES OF ERRATA, mode %s: NOT RUNNABLE: %s (%s)' % (A, mode, type(e).__name__, str(e)[:160]))
        print('### ### **NOT RUNNABLE AT THIS STEP: THE MODULE IT READS IS NOT YET CARRIED ; NOTHING WRITTEN.**')
        return 3
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    order = list(GT.ORDER)
    if C['order']:
        case(order == C['order'], 'the papers in (6)`s order, the gate tool`s ORDER (%d)' % len(order))
    case(set(order) <= set(INFO), 'each paper has its INFO row')
    case(all(INFO[k][0].lower() in GT.TITLES[k].lower() for k in order if k in INFO), 'each short title read inside its edition`s own head title')
    kpath = os.path.join(RELAY, 'data', '%s_keys.txt' % A)
    kraw = open(kpath, 'rb').read()
    case(sha(kraw).startswith(C['keys_sha']), 'part 2 at its banked bytes (%s)' % C['keys_sha'])

    def part2_keys(text):
        out, cur = {}, None
        for l in text.split(NL):
            m = re.match(r'==== (\S+) ====$', l)
            if m:
                # ### b852, (2)(gp): part 2 heads each paper by its source, the edition that stands inside, which stands inside (GT.EARLIER)
                # ### b852 component 4: a source not inside ((2)(gp), GT.SRC_NOT_INSIDE: The Third Identity Element`s v4.15) heads its paper by
                # ### the source, not the edition inside (v4.14); found at the dry run of 18:44Z, KeyError THIRD
                cur = [k for k in order if m.group(1).endswith('/' + (GT.SRC_NOT_INSIDE[k][0] if k in getattr(GT, 'SRC_NOT_INSIDE', {}) else GT.EARLIER[k]))]
                cur = cur[0] if len(cur) == 1 else None
                if cur:
                    out[cur] = []
                continue
            m = re.match(r'KEY (\S+) \| REPLACE-(?:PART|LINE) \| (.*)$', l)
            if m and cur:
                out[cur].append((m.group(1), m.group(2).split(' | ')[0]))
        return out
    PK = part2_keys(kraw.decode('utf-8'))
    NG = dict((g, sum(1 for v in PK.values() for i, _d in v if group(i) == g)) for g in C['groups'])
    nall = sum(len(v) for v in PK.values())
    case(set(PK) == set(order) and nall == C['n_keys'] and NG == C['groups'],
         'part 2 read: %d keys in %d papers, groups %s (wanted %d, %s)' % (nall, len(PK), NG, C['n_keys'], C['groups']))
    case(group('PS-Z1') == 'Z' and group('BP-A2') == 'A' and group('EE-V1') == 'V' and group('PS-1') is None,
         'PLANTED: the group read from the id`s letter, an id with no letter read as none')

    def items_of(key):
        # ### b852: a paper that went to no gate ((R462)(5)(b), the builder refusing its row) reads -1; an amendment bank of (6)(b), where
        # ### one stands beside the gate read, gives the items after it (data/b852_gate_read_<KEY>_amend.txt), the read banked standing
        gp = os.path.join(RELAY, 'data', '%s_gate_read_%s.txt' % (A, key))
        if key in C['nogate']:
            return -1 if not os.path.exists(gp) else None
        if key in C.get('carried', ()):   # ### b852 component 4: a paper not begun at the gate by its hour ((3)(c)) reads -2, no gate read banked
            return -2 if not os.path.exists(gp) else None
        ap = os.path.join(RELAY, 'data', '%s_gate_read_%s_amend.txt' % (A, key))
        if os.path.exists(ap):
            t = io.open(ap, encoding='utf-8').read()
            L = [l for l in t.split(NL) if l.startswith('## THE ITEMS AFTER THE AMENDMENT: ')]
            return int(L[0].split()[6]) if len(L) == 1 else None
        t = io.open(gp, encoding='utf-8').read()
        L = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
        return int(L[0].split()[3]) if len(L) == 1 else None
    IT = dict((k, items_of(k)) for k in order)
    if C['items'] is not None:
        case(all(IT[k] == C['items'].get(k, 0) for k in order), 'each gate read holds its line THE ITEMS once, as the closing gives them: %s' % IT)
    else:
        case(all(v is not None for v in IT.values()), 'each gate read holds its line THE ITEMS once: %s' % IT)
    eds = {}
    for k in order:
        rc_, out_ = git('log', '--diff-filter=A', '--abbrev=8', '--format=%h', '--', GT.EDITIONS[k])   # ### b852: 8 places, ERRATA's form (:1459 on)
        hs = out_.decode().split()
        eds[k] = hs[-1][:8] if hs else None
    ED = eds[order[0]]
    case(len(set(eds.values())) == 1 and ED and (C['ed'] is None or ED == C['ed']),
         'the papers` commit that added each edition: %s%s' % (sorted(set(eds.values()), key=str), '' if C['ed'] is None else ' (wanted %s)' % C['ed']))
    rc, er = git('show', 'HEAD:%s' % ER)
    work = open(os.path.join(K.PP, ER), 'rb').read()
    case(rc == 0 and work == er, 'ERRATA.md: its working file its blob at the papers` HEAD')
    ers = er.decode('utf-8')
    EL = ers.split(NL)
    case(er.endswith(b'\n') and not er.endswith(b'\n\n') and re.match(C['last_rx'], EL[-2] if len(EL) > 1 else ''),
         'ERRATA.md ends with one line end, its last line (:%d) the form`s line this mode follows' % er.count(b'\n'))
    case('(%s, b852, `(R462)`(9))' % C['date'] not in ers,
         'ERRATA.md holds no line this mode writes')
    case(not re.search(r'## E-2026-12-(1[89]|2\d)-\d+ -- ', ers), 'no entry filed after 2026-12-17 (none at this act)')
    rr, reg = git('show', 'HEAD:%s' % REG)
    RL = reg.decode('utf-8').split(NL)
    lines = []
    for key in order:
        title, depv, row, rowline = INFO[key]
        path = GT.EDITIONS[key]
        v = version(path)
        rcp, pb = git('show', '%s:%s' % (ED, path))
        rch, ph = git('show', 'HEAD:%s' % path)
        PL = pb.decode('utf-8').split(NL)
        case(rcp == 0 and rch == 0 and pb == ph and bool(pb), '%s: the edition at the papers` %s and at HEAD, equal' % (key, ED))
        title_h = upper(title)
        lab = '%s, %s, `(%s)`(9)%s' % (C['date'], A, R, C['entered'])
        if depv:
            hs = [j for j, l in enumerate(PL) if l == DEP_HEAD]
            j = hs[0] if len(hs) == 1 else None
            sect = []
            if j is not None:
                e = j + 1
                while e < len(PL) and not PL[e].startswith('#'):
                    e += 1
                sect = list(range(j, e))
            at = next((x + 1 for x in sect if depv in PL[x]), None)
            named = at is not None
            if j is not None and not named and key in HEAD_ONLY:
                at = j + 1
            case(j is not None and at is not None, '%s: its one heading For readers of the edition deposited in July 2026 at :%s, %s'
                 % (key, j + 1 if j is not None else None, ('naming %s at :%s' % (depv, at)) if named else ('the heading cited (HEAD_ONLY)' if at else 'naming no version')))
            cells = [c.strip() for c in RL[rowline - 1].split('|')]
            case(len(cells) > 5 and cells[1] == row and depv in RL[rowline - 1], '%s: REGISTRY :%d is row %s and gives the version %s' % (key, rowline, row, depv))
            h = '**Dated line (%s) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (lab, title_h, v, depv)
            body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(%s)`; its deposited edition is %s, deposited in July 2026, '
                    'the one its own section "For readers of the edition deposited in July 2026" names (`%s:%s`), and REGISTRY row %s gives that '
                    'version (`REGISTRY.md:%d`).' % (title, v, path, ED, R, depv, path, at, row, rowline))
        else:
            h = '**Dated line (%s) — %s %s: NO DEPOSITED EDITION.**' % (lab, title_h, v)
            heads = [j for j, l in enumerate(PL) if l.startswith('#') and ('For readers of' in l or l.lstrip('#').strip() == 'Errata')]
            if heads:
                at = heads[0] + 1
                e = at
                while e < len(PL) and not PL[e].startswith('#'):
                    e += 1
                sect = NL.join(PL[at - 1:e])
                case(len(heads) == 1 and not DEPOSIT_RX.search(NOTDEP_RX.sub('', sect)), '%s: its one section at :%d names no deposit' % (key, at))
                sec = PL[at - 1].lstrip('#').strip()
                body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(%s)`; the paper has none: its own section "%s" (`%s:%d`) '
                        'names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, ED, R, sec, path, at, row))
            else:
                whole, nref = body_of(pb.decode('utf-8'))
                case(not DEPOSIT_RX.search(NOTDEP_RX.sub('', whole)), '%s: no section for readers and no deposit named in the whole edition (References set aside, %d lines)' % (key, nref))
                body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(%s)`; the paper has none: it holds no section for readers '
                        'of an earlier edition and names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, ED, R, row))
            rows_of = [l for l in RL if re.search(r'(\(|\| )%s(;|\s\|)' % re.escape(row), l)]
            if key == 'LEVEL':
                rows_of = [LEVEL_CURRENCY.sub('', l) for l in rows_of]
            case(bool(rows_of) and not any(ROWDEP_RX.search(l) for l in rows_of), '%s: REGISTRY row %s with its row updates (%d lines) names no deposit' % (key, row, len(rows_of)))
        keys = PK[key]
        X = [i for i, _d in keys if group(i) and group(i) in C['prose']]
        nV = sum(1 for i, _d in keys if group(i) == 'V')
        s = ('The edition takes %d key%s of group %s of part 2 beside its version key%s.' % (
            len(X), '' if len(X) == 1 else 's', C['prose'], '' if nV == 1 else 's'))
        if key in C['theta']:
            s += ' ' + THETA
        if key in NINE:
            s += ' ' + NINE[key]
        gl = glossary_of(keys)
        if gl:
            s += ' Its Glossary: %s.' % '; '.join(gl)
        n = IT[key]
        if n == -1:
            s += (' It went to no gate: the builder\'s check refused a row of it or the re-pin reader read a row otherwise '
                  '(`(%s)`(5)(a), (b), relay `data/%s_builder_check.txt`); it did not enter the gated repository, its predecessor standing there, '
                  'and the closing carries the row to the navigator.' % (R, A))
        elif n == -2:
            s += (' It was not begun at the gate by the hour of the last gate (`(%s)`(3), (3)(c)): no gate read stands for it, it did not enter the '
                  'gated repository, its predecessor standing there, and the closing carries it to the next papers act.' % R)
        elif n == 0:
            s += (' Its gate printed no item, and it entered the gated repository by `(%s)`(6)(d) (relay `data/%s_gate_read_%s.txt`, '
                  '`data/%s_safe.txt`).' % (R, A, key, A))
        else:
            s += (' Its gate printed %d item%s, which the closing carries to the next papers act, and it entered the gated repository on the '
                  'author\'s answer to the question of `(%s)`(6)(e) (relay `data/%s_gate_read_%s.txt`, `data/%s_author_answers.txt`).'
                  % (n, '' if n == 1 else 's', R, A, key, A))
        lines.append(h + ' ' + body + ' ' + s + ' No entry is filed by this line.')
    N = len(order)
    case(len(lines) == N == 16 and all(('of group A of part 2' in l) for l in lines),
         'one dated line a paper (%d of 16), each naming its keys of group A' % N)
    case(sum(1 for l in lines if ' Its Glossary: ' in l) == 0 and sum(len(glossary_of(PK[k])) for k in order) == 0,
         'no line names a Glossary apart, no key of group K at this act')
    def bracket(k):
        m = re.search(r'\(([^()]*)\)\.$', NINE[k])
        return re.findall(r'[A-Z]{2}-A\d+', m.group(1)) if m else []
    ga = dict((k, sorted((i for i, _d in PK[k] if group(i) == 'A'), key=lambda i: int(re.search(r'\d+$', i).group()))) for k in order)
    case(set(NINE) == set(order) and all(sum(1 for l in lines if NINE[k] in l) == 1 and NINE[k] in lines[order.index(k)] for k in NINE)
         and all(bracket(k) and set(bracket(k)) <= set(ga[k]) and bracket(k)[0] == ga[k][0] and bracket(k)[-1] == ga[k][-1]
                 and (len(ga[k]) > 2 or set(bracket(k)) == set(ga[k])) and (len(ga[k]) <= 2 or ' to ' in NINE[k][NINE[k].rindex('('):]) for k in NINE),
         '(R462)(9): the sentence of the clause for each of the sixteen papers, each once and in its own paper`s line alone, each closing on a '
         'bracket that names its own paper`s keys of group A, the first and the last, by a range where there are more than two')
    case('R6' in NINE['APTS'] and 'row B3' in NINE['APTS'] and 'renumbered' in NINE['APTS'] and 'left the monograph' in NINE['APTS'],
         '(R462)(9): the line of A Place to Stand says that the code reading R6 of its Appendix R, with row B3, left the monograph and that the readings after it are renumbered')
    case('renumbered' in NINE['PATHS'] and 'the old numbers beside the new' in NINE['PATHS'] and PATHS_MARK not in NINE['PATHS'] and re.search(r'§\d.*→.*§\d', NINE['PATHS']),
         '(R462)(9): the line of Paths to the Critical Line says that its sections are renumbered and gives the old numbers beside the new (the marker set from the edition at component 4)')
    case(sum(1 for l in lines if THETA in l) == len(C['theta']), 'the theta law said in the lines of %s and no other' % (', '.join(C['theta']) or 'none'))
    case(all(('(6)(e)' in l) == (IT[k] > 0) for k, l in zip(order, lines)), 'the papers entered on the answer say so in their lines, and no other')
    case(all(('went to no gate' in l) == (IT[k] == -1) for k, l in zip(order, lines)) and sum(1 for v in IT.values() if v == -1) == len(C['nogate']),
         'the paper that went to no gate ((5)(b)) says so in its line, and no other (%s)' % ', '.join(C['nogate']))
    case(all(('by the hour of the last gate' in l) == (IT[k] == -2) for k, l in zip(order, lines))
         and [k for k in order if IT[k] == -2] == list(C.get('carried', ())),
         'the paper carried by (3)(c), not begun at the gate by its hour, says so in its line, and no other (%s)' % ', '.join(C.get('carried', ())))
    case(all(l.count('`') % 2 == 0 for l in lines) and '`a` b`'.count('`') % 2 == 1, 'each dated line`s code spans closed ; PLANTED: an odd count is found')
    add = ''.join(NL + p + NL for p in lines)
    new = er + add.encode('utf-8')
    case(new.startswith(er) and new.count(b'\n') == er.count(b'\n') + 2 * N, 'the file a prefix of the composition, %d line ends added (%d lines)' % (2 * N, N))
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    case('Ξ' not in add and '[D1]' not in add and 'E-2026-12-' not in add, 'no capital Xi, no line [D1] and no entry named in what is appended')
    case([c.strip() for c in RL[89].split('|')][1] != 'd1-1', 'PLANTED (negative): REGISTRY :90 read as row d1-1 fails')
    case(not re.match(C['last_rx'], EL[-4] if len(EL) > 3 else ''), 'PLANTED (negative): the line before the last read as the form`s line fails')
    case(not DEPOSIT_RX.search(NOTDEP_RX.sub('', 'which is in the papers repository and not in the deposit, holds'))
         and DEPOSIT_RX.search(NOTDEP_RX.sub('', 'its edition deposited in July 2026')) and DEPOSIT_RX.search(NOTDEP_RX.sub('', 'the deposit holds v1.0')),
         'PLANTED (b842 defects (i)): "and not in the deposit" stripped; a deposit named, and the deposit itself, still found')
    print('%s -- (R462)(9): THE DATED LINES OF ERRATA, mode %s, %s (%s)' % ('b852', mode, how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for p in lines:
        print('  ' + (p if how != 'write' else p[:200]))
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        print('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
        return 1
    if how != 'write':
        print('### ### **DATED LINES %d ; ENTRIES FILED 0 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (len(lines), good, len(ctl)))
        return 0
    p = os.path.join(K.PP, ER)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    back = open(p, 'rb').read()
    eq = back == new
    first = er.count(b'\n') + 2
    rows = []
    n_ = first
    for key, para in zip(order, lines):
        rows.append(dict(item='dated line %s' % key, er_line=n_, lines=1, deposited=INFO[key][1], sha=sha(para)[:16]))
        n_ += 2
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b852 -- (R462)(9): THE %d DATED LINES (this act`s own) APPENDED TO ERRATA.md BY tools/b852_errata.py %s write (%s)' % (
        len(rows), mode, stamp), '',
        '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    for r in rows:
        bank.append('  %s (%s) -> ERRATA.md :%d (1 line), sha256 %s' % (r['item'], 'deposited ' + r['deposited'] if r['deposited'] else 'none deposited', r['er_line'], r['sha']))
    bank += ['  no entry filed at this act']
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **DATED LINES %d ; ENTRIES FILED 0 ; ERRATA.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        len(rows), first, n_ - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', C['bank'] + '.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', C['bank'] + '.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b852', mode=mode, rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1, ensure_ascii=False)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] in CFG and sys.argv[2] in ('dry', 'write'):
        sys.exit(run(sys.argv[1], sys.argv[2]))
    sys.exit(__doc__)
