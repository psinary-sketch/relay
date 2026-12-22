# -*- coding: utf-8 -*-
"""tools/b845_errata.py -- b845, (R455)(9): THE DATED LINES OF ERRATA.md FOR THIS ACT'S TWENTY EDITIONS.

b845's own: carried from tools/b844_errata.py by the standing carry (data/b845_carry_errata.txt; b844 -> b845, b843 -> b844, R454 -> R455,
R453 -> R454) and set at step zero by scratch seterr845.py ((R455)(2)(fu)) to this act's name, counts and page: one mode, own; ERRATA ends at
b844's dated line for Which Structure Confines (read at step zero, :2320). Its form is b844's, which (R455)(9) names -- one dated line a paper,
the deposited edition read from the paper's own section and from REGISTRY, the keys of groups H and K counted beside the version keys, the
sentence of (9) for the paper (NINE, the seat's from (4)(c) and its keys), the Glossary entries each paper took named from its keys of group
K, the gate's items and the route of entry said, no entry filed, each control able to fail and a control not as wanted holding the whole write.

  own  (R455)(9): a dated line for each edition this act writes, from b845's modules and banks (tools/b845_keys.py, tools/b845_gate.py,
       data/b845_keys.txt, data/b845_gate_read_<KEY>.txt, data/b845_author_answers.txt), the keys of group H (141) and of group K (17) beside
       the version keys (21), 179 in twenty papers; the sentence (9) names for each of the twenty (NINE); no line of the one global step at
       this act (theta none). The gate tool's keys are read from the gate tool once it stands (b842's defect (h)). Banks data/b845_errata.txt
       and .json.

The papers' commit of the editions is read from the papers' history (the commit that added each edition), never typed.

  python -X utf8 -I -u tools/b845_errata.py own dry|write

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
import b845_worklist as K   # noqa: E402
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
# ### b845, (R455)(9): the sentence of the clause for each of the twenty papers, each the seat's from (4)(c) and its keys in part 2
# ### (data/b845_keys.txt, read by scratch seterr845.py at step zero), each closing on a bracket that names a key of its own paper (a control
# ### below): The Exclusion Argument's row E15 and its place inside; The Level Curves' title before and after; the row Paths gained; the row The
# ### Residue lost; row N18 and the two pointers of A Place to Stand; the figure of The Silence of Foundations with its source; where the former
# ### title of The Instructions stands; Section 7 of the Alpoge paper; the others in their own words. Read against (9)'s words before the write.
NINE = {
    'APTS': ("Row N18 names the three compiled statements at the derivative level of Kernel/DerivativeEngine.lean at SIDE-kernel v1.12, the "
             "catalogue of the seven classes with the grade of each, the statement at C₁ and the joint step as an equivalence, and the list of what "
             "the kernels do not hold says it as §25.7 does (PS-H15, PS-H16); two pointers to §15.5 name the theorem of parsing invariance (PS-H19, "
             "PS-H20); the reference line and a paragraph's head give the new title of The Level Curves (PS-H17, PS-H18); counts, labels and "
             "companions say what its tables say, and words a reader outside the laboratory cannot know and the history in the body give the "
             "mathematics and the result, the rows keeping their grades (PS-H1 to PS-H14, PS-H21)."),
    'BAL': ("Counts and labels say what its tables say (BP-H1 to BP-H3); words a reader outside the laboratory cannot know give the mathematics "
            "(BP-H4, BP-H5); the body's account of the order of the work and of an older statement gives the result, one paragraph leaving the "
            "body and row F1 keeping its grade (BP-H6 to BP-H10); two cells of the back matter name their sources in plain words (BP-H11, BP-H12)."),
    'EXH': ("Two places that named a count or a label say what its tables say, and one cell of the back matter names its source in plain words "
            "(EE-H1 to EE-H3)."),
    'ARITY': ("The located statement is named as the shared Glossary defines it and a requirement stands in the place of a word a reader outside "
              "the laboratory cannot know, and two cells of the back matter name their sources in plain words (IA-H1 to IA-H4)."),
    'INV': ("The shared entry Control stands once in its Glossary with the paper's own sentence after it, the entry under the name with an "
            "article leaving (IB-K1, IB-K2); a count and a label say what its tables say (IB-H1, IB-H2); a word a reader cannot know gives way "
            "and a sentence on the order of the work says the result (IB-H3, IB-H4); one entry of its own Glossary, for a name its text does not "
            "use, leaves (IB-H5)."),
    'PATHS': ("It gains row R7b of its Correspondence, which holds the theorem of positivity on the range n ≤ T²: "
              "SIDELvConservation.TheoremA.theoremA at SIDE-lv-conservation v0.18.0, TheoremA.lean :1133, graded INTERFACES on five named "
              "premises as The Residue grades the same declaration in its row F6 (PA-H13); the Status cell of row R7 says what that row's "
              "statement is, and a cell of the body's table points to the new row (PA-H5, PA-H6); a cell of the table of standings gives the "
              "title of The Level Curves with At Most (PA-H14); counts, labels, words and the history in the body say what its tables say and "
              "give the result (PA-H1 to PA-H4, PA-H7 to PA-H12)."),
    'SIMP': ("The located statement is named as the shared Glossary defines it and a word a reader cannot know gives way (SZ-H1, SZ-H2); a "
             "sentence on the order of the work leaves (SZ-H3); two cells of the back matter name their sources in plain words (SZ-H4, SZ-H5)."),
    'SIL': ("The figure for frequency, 0.08, is given with its source: the earlier study of this laboratory, Conservation Profiles of Structural "
            "Interfaces, named by its title and its place in the papers' repository's archive, with its computation, 1 minus the coefficient of "
            "variation of the amino acids' frequencies averaged over amino acids and pairs of species (SF-H1, SF-H4 to SF-H7); the line and the "
            "cell on the control say a functional equation of the same kind as ζ's (SF-H2, SF-H8); a sentence on the order of the work gives "
            "the result (SF-H3)."),
    'SI': ("Two places say what its tables say, a word a reader cannot know gives way, and a sentence on the order of the work says the "
           "result, rows P3, P4 and P4b keeping their grades (SI-H1 to SI-H4)."),
    'ALP': ("Section 7 says what its comparison gives: at what level the comparison is made and what its two numerical results are statements "
            "about, the four sentences on what was not examined or supplied leaving (AL-H4 to AL-H8); counts and labels say what its tables "
            "say, the fourth development named beside the three (AL-H1 to AL-H3, AL-H11); words a reader cannot know and the history in the "
            "body give the mathematics and the result (AL-H9, AL-H10, AL-H12)."),
    'EPS': ("No sentence of its body or its tables changes; its Glossary takes the entry Relay (CT-K1)."),
    'EXCL': ("Row E15 cites Crossing.lean :190, the line at which the statement that ξ is real on the line is declared, in the place of :189, "
             "the line of the comment above it (EX-H1); this edition stands inside in the place of v1.11, the edition v1.12 having been written "
             "at b844 and not entered; the two premises on which the kernel compiles the located statement to hold are named as its §6 and "
             "row E17 name them (EX-H2); a word a reader cannot know gives way, two sentences on the order of the work leave and a cell of the "
             "back matter names its source in plain words (EX-H3 to EX-H6)."),
    'SEVEN': ("The pointer in the opening paragraph says Theorem, Parsing Invariance, as the paragraph it points to (IN-H1); the former title "
              "leaves the head and stands in the opening sentence of the section for readers of the deposited edition (IN-H3, IN-H6); it says "
              "a theorem at the interfaces and for the places of ℚ, and two sentences on the order of the work say the result (IN-H2, IN-H4, "
              "IN-H5)."),
    'LEVEL': ("Its title was %s, and is %s (LC-H4); two places say what its tables say and a sentence on the order of the work leaves "
              "(LC-H1 to LC-H3)." % ('The Level Curves of the Real Part of ξ: the Geometric Path to the Line, One Zero on Each Arc, and Where the Hadamard Sum Stops', 'The Level Curves of the Real Part of ξ: the Geometric Path to the Line, At Most One Zero on Each Arc, and Where the Hadamard Sum Stops')),
    'PAIR': ("Two places that named a count or a companion say what its tables say (PT-H1, PT-H2)."),
    'RES': ("Row T9 of its Correspondence leaves, a row no sentence of the paper cited (RS-H13); the entries under the names with an article "
            "leave its Glossary, the shared entries standing (RS-K1, RS-K2); the label of section 8 follows a word (RS-H1); counts and labels "
            "say what its tables say (RS-H2 to RS-H5); sentences on the order of the work and on an older statement give the result, the "
            "statement read as a conjunction and row F1 keeping its grade (RS-H6 to RS-H11); a cell of the back matter names its source in "
            "plain words (RS-H12)."),
    'US': ("The entries under the names with an article leave its Glossary, the shared entries standing (US-K1, US-K2); both labels of "
           "section 8 follow a word (US-H1); counts and a cell say what its tables say (US-H2, US-H3); words a reader cannot know and the "
           "history in the body give the result, rows H5 and H6 keeping their grades (US-H4 to US-H7)."),
    'THIRD': ("Counts and labels say what its tables say (TI-H1 to TI-H3); words a reader cannot know give the mathematics, a row of the "
              "statements with no Lean statement leaves, and the closing sentence, which named a paper a reader cannot open, leaves (TI-H4 "
              "to TI-H7, TI-H9); a Status cell loses a clause on an earlier edition (TI-H8)."),
    'OPP': ("A bracket that gave a companion's former title leaves the paragraph on how the inequality was located, no other word of it "
            "changing and each sentence on where the Hypothesis stands kept letter for letter (CP-H1); a cell names an entry of the errata "
            "by its date (CP-H2)."),
    'WSC': ("The check of the closed form is said as made at each of the eighteen fields (WS-H1, WS-H2); the line on the control says a "
            "functional equation of the same kind as ζ's (WS-H3); the clause on the comparison says what it gives, as Section 7 of the Alpoge "
            "paper says it (WS-H4)."),
}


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
        act='b845', ruling='R455', date='2026-12-21', prose='H', entered='',
        keys_sha='e439b04d29601fc3', n_keys=179, groups=dict(H=141, K=17, V=21),
        order=None, items=None, nogate=(), theta=(), ed=None,
        last_rx=r'^\*\*Dated line \(2026-12-21, b844, `\(R454\)`\(9\)\) — WHICH STRUCTURE CONFINES THE ZEROS\? v3\.1\.22: ITS DEPOSITED EDITION IS v2\.3\.\*\*',
        bank='b845_errata'),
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
        print('%s -- (R455)(9): THE DATED LINES OF ERRATA, mode %s: NOT RUNNABLE: %s (%s)' % (A, mode, type(e).__name__, str(e)[:160]))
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
                # ### b845, (2)(fu): part 2 heads The Exclusion Argument by its source v1.12 (GT.EXCL_SRC), not by v1.11 inside (GT.EARLIER)
                cur = [k for k in order if m.group(1).endswith('/' + GT.EARLIER[k]) or (k == 'EXCL' and m.group(1).endswith('/' + GT.EXCL_SRC))]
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
        # ### b845: a paper that went to no gate ((R455)(5)(b), the builder refusing its row) reads -1; an amendment bank of (6)(b), where
        # ### one stands beside the gate read, gives the items after it (data/b845_gate_read_<KEY>_amend.txt), the read banked standing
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
        rc_, out_ = git('log', '--diff-filter=A', '--abbrev=8', '--format=%h', '--', GT.EDITIONS[k])   # ### b845: 8 places, ERRATA's form (:1459 on)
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
    case('(%s, b845, `(R455)`(9))' % C['date'] not in ers,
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
        X = [i for i, _d in keys if group(i) == C['prose']]
        XK = [i for i, _d in keys if group(i) == 'K']
        nV = sum(1 for i, _d in keys if group(i) == 'V')
        s = ('The edition takes %d key%s of group %s and %d of group K of part 2 beside its version key%s.' % (
            len(X), '' if len(X) == 1 else 's', C['prose'], len(XK), '' if nV == 1 else 's'))
        if key in C['theta']:
            s += ' ' + THETA
        if key in NINE:
            s += ' ' + NINE[key]
        gl = glossary_of(keys)
        if gl:
            s += ' Its Glossary: %s.' % '; '.join(gl)
        n = IT[key]
        if n == -1:
            s += (' It went to no gate: the builder\'s check refused its row E15, the row\'s declaration standing at no line the row states '
                  '(`(%s)`(5)(b), relay `data/%s_builder_check.txt`); it did not enter the gated repository, its predecessor standing there, '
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
    case(len(lines) == N and all(('key of group %s' % C['prose']) in l or ('keys of group %s' % C['prose']) in l for l in lines),
         'one dated line a paper (%d), each naming its keys of group %s' % (N, C['prose']))
    case(sum(1 for l in lines if ' Its Glossary: ' in l) == sum(1 for k in order if glossary_of(PK[k])) == 12
         and sum(len(glossary_of(PK[k])) for k in order) == C['groups']['K'] and sum(1 for l in lines if 'Relay, entered (' in l) == 11,
         'twelve lines name the Glossary entries their paper took, from the %d keys of group K, eleven of them the entry Relay' % C['groups']['K'])
    case(set(NINE) == set(order) and all(sum(1 for l in lines if NINE[k] in l) == 1 and NINE[k] in lines[order.index(k)] for k in NINE)
         and all(re.search(r'\(([^()]*)\)\.$', NINE[k]) and any(i in re.search(r'\(([^()]*)\)\.$', NINE[k]).group(1) for i, _d in PK[k]) for k in NINE)
         and all(w in NINE[k] for k, w in (('EXCL', 'Crossing.lean :190'), ('EXCL', 'in the place of v1.11'), ('LEVEL', 'At Most One Zero on Each Arc'),
                                           ('PATHS', 'row R7b'), ('RES', 'Row T9'), ('APTS', 'Row N18'), ('APTS', '§15.5'), ('SIL', 'its source'),
                                           ('SEVEN', 'former title'), ('ALP', 'Section 7'))),
         '(R455)(9): the sentence of the clause for each of the twenty papers, each once and in its own paper`s line alone, each closing on a '
         'bracket that names a key of its own paper, the eight the clause names saying what it names')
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
    print('%s -- (R455)(9): THE DATED LINES OF ERRATA, mode %s, %s (%s)' % ('b845', mode, how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b845 -- (R455)(9): THE %d DATED LINES (this act`s own) APPENDED TO ERRATA.md BY tools/b845_errata.py %s write (%s)' % (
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
        json.dump(dict(act='b845', mode=mode, rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1, ensure_ascii=False)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] in CFG and sys.argv[2] in ('dry', 'write'):
        sys.exit(run(sys.argv[1], sys.argv[2]))
    sys.exit(__doc__)
