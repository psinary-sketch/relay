# -*- coding: utf-8 -*-
"""tools/b846_errata.py -- b846, (R456)(9): THE DATED LINES OF ERRATA.md FOR THIS ACT'S TWENTY EDITIONS.

b846's own: carried from tools/b845_errata.py by the standing carry (data/b846_carry_errata.txt; b845 -> b846, b844 -> b845, R455 -> R456,
R454 -> R455) and set at step zero by scratch seterr846.py ((R456)(2)(fx)) to this act's name, counts and page: one mode, own; ERRATA ends at
b845's dated line for Which Structure Confines (read at step zero, :2360). Its form is b845's, which (R456)(9) names -- one dated line a paper,
the deposited edition read from the paper's own section and from REGISTRY, the keys of groups M, C and L counted beside the version keys, the
sentence of (9) for the paper (NINE, the seat's from (4)(c) and (9) and its keys), the gate's items and the route of entry said, no entry
filed, each control able to fail and a control not as wanted holding the whole write. No Glossary entry is named apart: the two entries a key
of group C writes are said in their papers' sentences.

  own  (R456)(9): a dated line for each edition this act writes, from b846's modules and banks (tools/b846_keys.py, tools/b846_gate.py,
       data/b846_keys.txt, data/b846_gate_read_<KEY>.txt, data/b846_author_answers.txt), the keys of group M (9), C (90) and L (37) beside
       the version keys (16), 152 in fifteen papers; the sentence (9) names for each of the fifteen (NINE); no line of the one global step at
       this act (theta none). The gate tool's keys are read from the gate tool once it stands (b842's defect (h)). Banks data/b846_errata.txt
       and .json.

The papers' commit of the editions is read from the papers' history (the commit that added each edition), never typed.

  python -X utf8 -I -u tools/b846_errata.py own dry|write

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
import b846_worklist as K   # noqa: E402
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
# ### b846, (R456)(9): the sentence of the clause for each of the fifteen papers, each the seat's from (4)(c) and (9) and its keys in part 2
# ### (data/b846_keys.txt, read by scratch seterr846.py at step zero), each closing on a bracket that names a key of its own paper (a control
# ### below): each of the five papers of the catalogue's passages says each stage closed by a theorem, the theorem of each stage named; A Place
# ### to Stand its row N5b and the two sentences the lens raised; The Exclusion Argument its table of three columns; The Unconditional Surround
# ### Conservation of Spectra with its two parts; The Instructions the sentence on the independence as its source has it; Paths row S4 and
# ### the catalogue; The Residue the row of its table of reach; the others in their own words. Read against (9)'s words before the write.
NINE = {
    'APTS': ("Each stage of the catalogue is said closed by a theorem: Conservation of Spectra, with its parts s-darkness and Sealing Spectra, at the interfaces; Ostrowski's theorem, Tate's Poisson summation on the adeles and Hecke's theorem with the compiled determination of the theta kernel at the transformation stage; the characterization of the zero sets of entire functions of finite order at the output stage; and the two operations of a ring at the primitive stage (PS-C1 to PS-C44, PS-C47, PS-C48); its table of statements with "
             "no row in the Correspondence gains row N5b, the classical theorem of the output stage with its source, Boas's Entire Functions, and "
             "row N6 names the theorem of the transformation stage (PS-C45, PS-C46); the lens raised two sentences to the results that carry "
             "them: each link of the chain of its §22 from simplicity to the crossing is a theorem of §22.1 to §22.3, and the removal test shows "
             "the Euler product necessary to the confinement in concert with the rest of the specification (PS-L1, PS-L2)."),
    'EXH': ("Each stage of the catalogue is said closed by a theorem: Conservation of Spectra, with its parts s-darkness and Sealing Spectra, at the interfaces; Ostrowski's theorem, Tate's Poisson summation on the adeles and Hecke's theorem with the compiled determination of the theta kernel at the transformation stage; the characterization of the zero sets of entire functions of finite order at the output stage; and the two operations of a ring at the primitive stage, and counts of the laboratory's own items leave its summaries "
            "(EE-C1 to EE-C5); in a row of its table the cell that names the systems says what the records are, and the cell headed Where "
            "says where (EE-M1)."),
    'ARITY': ("In its body hedge words leave where a result carries the sentence, and counts of the laboratory's own items that announced a list leave, the list standing (IA-L1 to IA-L3)."),
    'INV': ("In one sentence of its body hedge words leave where a result carries the sentence, and counts of the laboratory's own items that announced a list leave, the list standing (IB-L1)."),
    'PATHS': ("Row S4 of its Correspondence now says in its Claim and its Status cells that the Mellin transform of the theta kernel at s/2, "
              "read literally, is 0 for Re s ≤ 1, because the integral diverges there and Lean's integral gives a divergent integral the value "
              "0, the grade DERIVES standing, and the body says that the integral converges for Re s > 1 and not for Re s ≤ 1, where the "
              "edition before had said that the transform vanishes there, which reads as a statement about the function and is none (PA-M1, "
              "PA-M2); the catalogue is said closed by a theorem at each stage, and in its body " "hedge words leave where a result carries the sentence, and counts of the laboratory's own items that announced a list leave, the list standing (PA-L1 to PA-L6)."),
    'SIMP': ("In its body hedge words leave where a result carries the sentence, and counts of the laboratory's own items that announced a list leave, the list standing, the bold opening words of a paragraph and of a list changing with them (SZ-L1 to SZ-L3)."),
    'SIL': ("One phrase of its body is said at the strength of the result that carries it (SF-L1)."),
    'SI': ("Each label of its summary follows the words of its own row, rows P3, P4 and P4b keeping their grades (SI-M1); in one sentence "
           "of its body " "hedge words leave where a result carries the sentence, and counts of the laboratory's own items that announced a list leave, the list standing (SI-L1)."),
    'ALP': ("The catalogue is said closed by a theorem at each stage, and a method whose inputs hold at functions with zeros off the line "
            "is said unable by itself to distinguish ζ from a function of the control's kind, a large share of zeros on the line not "
            "distinguishing them either, on Hejhal's computation and on Bombieri and Hejhal's theorem under the two hypotheses named before "
            "it (AL-L3, AL-L5); the count of the Lean developments it names leaves, the list standing, with the other counts of the lens "
            "(AL-L1, AL-L2, AL-L4); the cell of its table of statements with no Lean statement says at what level the comparison of its "
            "Section 7 is made (AL-M1)."),
    'EPS': ("In its body hedge words leave where a result carries the sentence, and counts of the laboratory's own items that announced a list leave, the list standing (CT-L1 to CT-L5)."),
    'EXCL': ("Each stage of the catalogue is said closed by a theorem: Conservation of Spectra, with its parts s-darkness and Sealing Spectra, at the interfaces; Ostrowski's theorem, Tate's Poisson summation on the adeles and Hecke's theorem with the compiled determination of the theta kernel at the transformation stage; the characterization of the zero sets of entire functions of finite order at the output stage; and the two operations of a ring at the primitive stage (EX-C1, EX-C2, EX-C9); the table of its §3 has three columns, "
             "its fourth column, headed Standing, leaving and what it held being said in the third (EX-C3 to EX-C8)."),
    'SEVEN': ("Each stage of the catalogue is said closed by a theorem: Conservation of Spectra, with its parts s-darkness and Sealing Spectra, at the interfaces; Ostrowski's theorem, Tate's Poisson summation on the adeles and Hecke's theorem with the compiled determination of the theta kernel at the transformation stage; the characterization of the zero sets of entire functions of finite order at the output stage; and the two operations of a ring at the primitive stage; the statement of the transformation stage is headed "
              "Theorem (Poisson Exhaustion) and that of the output stage Theorem (Output Bipartition), each with its proof, and its Glossary "
              "takes the entry Exhaustive (IN-C1 to IN-C6, IN-C8 to IN-C25); the sentence on the independence of the three instructions of "
              "the transformation stage is as its source, Theorem 3 of the research paper on Poisson Exhaustion, has it: the functional "
              "equation is not derivable from the spectral reading, since the Euler product does not imply it, and the inversion of the theta "
              "function gives it (IN-C7)."),
    'LEVEL': ("In its body hedge words leave where a result carries the sentence, and counts of the laboratory's own items that announced a list leave, the list standing, the bold opening words of a paragraph changing with them (LC-L1 to LC-L3)."),
    'RES': ("The row of its table of reach that named row T9, which b845's keys removed, names T5 alone (RS-M3); a label follows a word and "
            "not a symbol (RS-M1, RS-M2); the sentence on the standing of its enumeration leaves its paragraph, its table of statements with "
            "no Lean statement keeping that standing in its own row, and in its body " "hedge words leave where a result carries the sentence, and counts of the laboratory's own items that announced a list leave, the list standing (RS-L1 to RS-L4)."),
    'US': ("Conservation of Spectra stands with its two parts named, s-darkness and Sealing Spectra, proved from Tate's thesis where the "
           "edition before said argued, and each stage of the catalogue is said closed by a theorem: Conservation of Spectra, with its parts s-darkness and Sealing Spectra, at the interfaces; Ostrowski's theorem, Tate's Poisson summation on the adeles and Hecke's theorem with the compiled determination of the theta kernel at the transformation stage; the characterization of the zero sets of entire functions of finite order at the output stage; and the two operations of a ring at the primitive stage (US-C1 to US-C3); a label "
           "follows a word and not a symbol (US-M1); in its body " "hedge words leave where a result carries the sentence, and counts of the laboratory's own items that announced a list leave, the list standing (US-L1 to US-L3)."),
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
        act='b846', ruling='R456', date='2026-12-22', prose='MCL', entered='',
        keys_sha='fa17006c0d17cf18', n_keys=152, groups=dict(M=9, C=90, L=37, V=16),
        order=None, items=None, nogate=(), theta=(), ed=None,
        last_rx=r'^\*\*Dated line \(2026-12-21, b845, `\(R455\)`\(9\)\) — WHICH STRUCTURE CONFINES THE ZEROS\? v3\.1\.23: ITS DEPOSITED EDITION IS v2\.3\.\*\*',
        bank='b846_errata'),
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
        print('%s -- (R456)(9): THE DATED LINES OF ERRATA, mode %s: NOT RUNNABLE: %s (%s)' % (A, mode, type(e).__name__, str(e)[:160]))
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
                # ### b846, (2)(fx): part 2 heads each paper by its source, the edition b845 wrote, which stands inside (GT.EARLIER)
                cur = [k for k in order if m.group(1).endswith('/' + GT.EARLIER[k])]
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
        # ### b846: a paper that went to no gate ((R456)(5)(b), the builder refusing its row) reads -1; an amendment bank of (6)(b), where
        # ### one stands beside the gate read, gives the items after it (data/b846_gate_read_<KEY>_amend.txt), the read banked standing
        gp = os.path.join(RELAY, 'data', '%s_gate_read_%s.txt' % (A, key))
        if key in C['nogate']:
            return -1 if not os.path.exists(gp) else None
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
        rc_, out_ = git('log', '--diff-filter=A', '--abbrev=8', '--format=%h', '--', GT.EDITIONS[k])   # ### b846: 8 places, ERRATA's form (:1459 on)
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
    case('(%s, b846, `(R456)`(9))' % C['date'] not in ers,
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
        s = ('The edition takes %d key%s of groups M, C and L of part 2 beside its version key%s.' % (
            len(X), '' if len(X) == 1 else 's', '' if nV == 1 else 's'))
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
        elif n == 0:
            s += (' Its gate printed no item, and it entered the gated repository by `(%s)`(6)(d) (relay `data/%s_gate_read_%s.txt`, '
                  '`data/%s_safe.txt`).' % (R, A, key, A))
        else:
            s += (' Its gate printed %d item%s, which the closing carries to the next papers act, and it entered the gated repository on the '
                  'author\'s answer to the question of `(%s)`(6)(e) (relay `data/%s_gate_read_%s.txt`, `data/%s_author_answers.txt`).'
                  % (n, '' if n == 1 else 's', R, A, key, A))
        lines.append(h + ' ' + body + ' ' + s + ' No entry is filed by this line.')
    N = len(order)
    case(len(lines) == N == 15 and all(('of groups M, C and L of part 2' in l) for l in lines),
         'one dated line a paper (%d of 15), each naming its keys of groups M, C and L' % N)
    case(sum(1 for l in lines if ' Its Glossary: ' in l) == 0 and sum(len(glossary_of(PK[k])) for k in order) == 0,
         'no line names a Glossary apart, no key of group K at this act')
    case(set(NINE) == set(order) and all(sum(1 for l in lines if NINE[k] in l) == 1 and NINE[k] in lines[order.index(k)] for k in NINE)
         and all(re.search(r'\(([^()]*)\)\.$', NINE[k]) and any(i in re.search(r'\(([^()]*)\)\.$', NINE[k]).group(1) for i, _d in PK[k]) for k in NINE)
         and all(w in NINE[k] for k, w in (('APTS', 'row N5b'), ('APTS', 'chain of its §22'), ('APTS', 'removal test'), ('EXCL', 'three columns'),
                                           ('US', 'Conservation of Spectra stands with its two parts named'), ('SEVEN', 'as its source'),
                                           ('PATHS', 'Row S4'), ('PATHS', 'closed by a theorem at each stage'), ('RES', 'table of reach'), ('ALP', 'Section 7')))
         and all(('closed by a theorem: ' + ST) in NINE[k] for k in ('APTS', 'EXH', 'EXCL', 'SEVEN', 'US')),
         '(R456)(9): the sentence of the clause for each of the fifteen papers, each once and in its own paper`s line alone, each closing on a '
         'bracket that names a key of its own paper, the five papers of the catalogue`s passages naming the theorem of each stage, and the others the clause names saying what it names')
    case(sum(1 for l in lines if THETA in l) == len(C['theta']), 'the theta law said in the lines of %s and no other' % (', '.join(C['theta']) or 'none'))
    case(all(('(6)(e)' in l) == (IT[k] > 0) for k, l in zip(order, lines)), 'the papers entered on the answer say so in their lines, and no other')
    case(all(('went to no gate' in l) == (IT[k] == -1) for k, l in zip(order, lines)) and sum(1 for v in IT.values() if v == -1) == len(C['nogate']),
         'the paper that went to no gate ((5)(b)) says so in its line, and no other (%s)' % ', '.join(C['nogate']))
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
    print('%s -- (R456)(9): THE DATED LINES OF ERRATA, mode %s, %s (%s)' % ('b846', mode, how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b846 -- (R456)(9): THE %d DATED LINES (this act`s own) APPENDED TO ERRATA.md BY tools/b846_errata.py %s write (%s)' % (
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
        json.dump(dict(act='b846', mode=mode, rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1, ensure_ascii=False)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] in CFG and sys.argv[2] in ('dry', 'write'):
        sys.exit(run(sys.argv[1], sys.argv[2]))
    sys.exit(__doc__)
