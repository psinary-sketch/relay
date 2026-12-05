# -*- coding: utf-8 -*-
"""tools/b779_gate.py -- b779, (R389)(7) AND b775's PART 2 (S)(3): THE GATE, LINES (a) TO (e), FOR THE EIGHT EDITIONS WRITTEN UNDER (R389)(5),
IN (7)'s ORDER (Paths to the Critical Line; The Residue of the Riemann Hypothesis; The Instructions in the Specification of ξ(s), Stage by
Stage; Spectral Inertness of the Product Formula; Which Structure Confines the Zeros?; Exhaustive Enumeration as a Mathematical Method; The
Silence of Foundations; The Third Identity Element of Arithmetic), EACH AGAINST THE PAPERS THEN INSIDE OTHER THAN ITS OWN EARLIER EDITION.
tools/b778_gate.py carried under this act's name by the Write tool, its readers unchanged, and committed before any run.

  python -X utf8 -I -u tools/b779_gate.py controls                  the planted controls, each naming what it plants
  python -X utf8 -I -u tools/b779_gate.py check <KEY> [--bank]       KEY one of PATHS RES INSTR SPEC WHICH EXH SIL THIRD; the lines printed;
                                                                     --bank writes data/b779_gate_<KEY>.txt and data/b779_sweep_<KEY>.txt
                                                                     (mode x), refused where an earlier paper of (7)'s order has no gate bank

(a) to (c): b775's gate tool's own readers (tools/b775_gate.py line_a, line_b, line_c and report), through b776's two readings (line (c)'s
    matcher with a numbered table as a part beside an abstract, line (b)'s reach by kernel, tag and full name), each yield printed.
(c) BESIDE IT, by (7)(a) and (8): the paper's section of the kept tool's print in data/b779_refcompare.txt, quoted whole with the bank's size
    and digest, and the wrapper's lines for the paper (its carriers read among the lines, the run beside, the entries beside, and the lines
    no map holds read by part 3 :22); the kept print's DIFFERS, its lines not in the map, its reading both ways and its body works with no
    reference line counted in the verdict, with the :22 reading's NO ROW FOUND.
(d) THE FRAME, by (7)(a): the paper's paragraph as part 3's block [FP] names it (FP-10 and FP-13 standing as part 3 of (R387) gives them,
    data/b777_texts.txt :47 and :51; FP-4 to FP-9 at data/b779_texts.txt :41-:46), banked here; each section it names in parentheses set
    beside the edition's headings, for the seat's read of whether the text bears the pointer out (a pointer struck is printed by the seat).
(e) MUTUAL LIGHT: b775's sweep (tools/b775_sweep.py report) of the edition against each paper then inside the gated repository's clone (the
    worklist's GATED_DIR, clean and at its remote's main) other than its own earlier edition, set apart by its file name (Paths and the
    Residue) or absent (the six companions, none inside); banked; it decides nothing. By (7)(a), its section against A Place to Stand, v6.1,
    is quoted in the gate bank for the read of each line setting a sentence of the paper beside one of the monograph's.
BESIDE THE GATE, by (7)(e): the order W-ORD-STANDING-IN-ONE-PLACE (OPEN_TRAILS :19781), its condition quoted from the ledger at HEAD, and the
    paper's own list by the order's bank's matcher (tools/b773_standing.py), listed for the seat's read.
(7)(f): every heading and every bold lead-in carrying a count word, listed for the seat's read of whether the count names its subject.
(7)(g): every sentence of the body naming all the authors of a reference line (the authors read as tools/b779_refcompare.py's (6) reads them,
    an author's name followed by a noun it names by eponym set aside), with the line's own words on what was read; those carrying a verb of
    saying or showing, and those carrying a negation where the line does not say the source was read whole, counted apart; listed for the
    seat's read, a sentence that says a source lacks something where the line does not say it was read whole being an item.
(f) THE AUTHOR'S WORD: for Paths and the Residue, the word of 3 December 16:48 for a clean gate ((7)(b)), any other item put to the author;
    for each companion one question, enter or not ((7)(c)). The tool enters nothing and decides nothing.
No identifier stands in a bank: the needles of b775's gate (live) and this act's keys tool's identifiers are read before it is written.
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
import b775_gate as G             # noqa: E402
import b775_sweep as SW           # noqa: E402
import b775_safe_leanmap as LM    # noqa: E402
import b775_safe_papermap as PM   # noqa: E402
import b773_standing as STD       # noqa: E402
import b779_worklist as K         # noqa: E402
import b779_keys as KT            # noqa: E402
import refcompare as RC           # noqa: E402
import b779_refcompare as RW      # noqa: E402
import orders as O                # noqa: E402

NL = '\n'
ROOT = 'D:/'
ORDER = ('PATHS', 'RES', 'INSTR', 'SPEC', 'WHICH', 'EXH', 'SIL', 'THIRD')     # ### (R389)(7)'s order
COMPANIONS = ('INSTR', 'SPEC', 'WHICH', 'EXH', 'SIL', 'THIRD')               # ### (7)(c): not inside, each put to the author
IDX = {'PATHS': 0, 'RES': 1, 'THIRD': 2, 'INSTR': 3, 'SPEC': 4, 'WHICH': 5, 'EXH': 6, 'SIL': 7}   # ### data/b779_editions.json papers (part 2's order)
FP = {'PATHS': 'FP-10', 'RES': 'FP-13', 'THIRD': 'FP-4', 'INSTR': 'FP-5', 'SPEC': 'FP-6', 'WHICH': 'FP-7', 'EXH': 'FP-8', 'SIL': 'FP-9'}
TITLES = {'PATHS': 'Paths to the Critical Line', 'RES': 'The Residue of the Riemann Hypothesis', 'THIRD': 'The Third Identity Element of Arithmetic',
          'INSTR': 'The Instructions in the Specification of ξ(s), Stage by Stage', 'SPEC': 'Spectral Inertness of the Product Formula',
          'WHICH': 'Which Structure Confines the Zeros?', 'EXH': 'Exhaustive Enumeration as a Mathematical Method',
          'SIL': 'The Silence of Foundations'}                               # ### (R389)'s head, ferry :5
EDITIONS = {'PATHS': 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_4.md', 'RES': 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_4.md',
            'THIRD': 'day1/Third_Identity_Element_v4_0.md', 'INSTR': 'day1/Seven_Mechanism_Classes_v5_0.md', 'SPEC': 'day1/Spectral_Inertness_v3_1.md',
            'WHICH': 'day1/Which_Structure_Confines_v3_1_0.md', 'EXH': 'day1/Exhaustive_Enumeration_v3_1.md', 'SIL': 'day1/Silence_of_Foundations_v3_1.md'}
# ### (7)(a): each edition is put to the gate against the papers inside other than its own earlier edition; Paths v1.3 and the Residue v2.3
# ### entered at b778 under their files' names (the gated clone at 4804cde1); the six companions are not inside ((7)(c))
EARLIER = {'PATHS': 'PATHS_TO_THE_CRITICAL_LINE_v1_3.md', 'RES': 'THE_RESIDUE_OF_RH_v2_3.md'}
PART3_R387, FP_R387 = 'data/b777_texts.txt', {'FP-10': 47, 'FP-13': 51}     # ### part 3 of (R387): FP-10 and FP-13 stand as it gives them
PART3_OWN, FP_OWN_HEAD, FP_OWN_LINES = 'data/b779_texts.txt', 40, (41, 42, 43, 44, 45, 46)   # ### part 3 of (R389), its block [FP]
COUNT_WORDS = ('one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen',
               'fifteen', 'twenty', 'hundred')
COUNT_RX = re.compile(r'(?i)(?<![\w-])(%s)(?![\w-])|(?<![\w.,/-])(?!(?:1[5-9]|20)\d\d(?!\d))(\d+)(?![\w,/-]|\.\d)' % '|'.join(COUNT_WORDS))   # ### a year read as no count
SECNO_RX = re.compile(r'^(?:\d+(?:\.\d+)*\.?|[A-Z]\.|[A-Z]\d+(?:\.\d+)*\.?|Annex [A-Z]\.?|Appendix [A-Z]\.?)\s+')
LEADIN_RX = re.compile(r'^\s*(?:[-*]\s+)?\*\*([^*]+?)\*\*')
FP_RX = re.compile(r'^\s*(FP-\d+), (.+?): "(.*)"\s*$')
REFBANK = 'data/b779_refcompare.txt'
REF_CODE = {'PATHS': 'PATHS_TO_THE_CRITICAL_LINE', 'RES': 'THE_RESIDUE_OF_RH', 'THIRD': 'Third_Identity_Element', 'INSTR': 'Seven_Mechanism_Classes',
            'SPEC': 'Spectral_Inertness', 'WHICH': 'Which_Structure_Confines', 'EXH': 'Exhaustive_Enumeration', 'SIL': 'Silence_of_Foundations'}
REF_HEAD = re.compile(r'^## (\S+) (v[\d.]+|\?) \((\S+), .*\): ROWS (\d+) ; AGREES (\d+) ; DIFFERS (\d+) ; NOT IN THE MAP (\d+)$')
REF_WORKS = re.compile(r'^  THE WORKS THE BODY NAMES \((\d+); with no reference line (\d+)\)')
REF_BESIDE = re.compile(r'^      BESIDE: .* WITH THE CARRIER READ BOTH WAYS: DIFFERS$')
W_HEADS = ('## (5) THE CARRIERS NO MAP ENTRY HOLDS', '## (6) THE RUN BESIDE', '## BESIDE, OUTSIDE EVERY VERDICT', '## (7) BY PART 3 :22')
APTS_FILE = 'A_Place_to_Stand_v6_1.md'                              # ### (7)(a): A Place to Stand, v6.1, inside the gated repository
REACH_NONE = 'NOT IN THE REACH BANK'
B775_KEY = {'WHICH': 'P4', 'EXH': 'P5', 'SPEC': 'P6', 'INSTR': 'P7', 'SIL': 'P8', 'THIRD': 'P9', 'PATHS': 'P10', 'RES': 'P13'}   # ### data/b775_ferry.txt :8
ORDER_NAME, ORDER_LINE = 'W-ORD-STANDING-IN-ONE-PLACE', 19781
COND_RX = re.compile(r'its condition: (.*)$')
GATE_HEAD = 'b775 -- (S)(3) THE GATE, LINES (a) TO (c), FOR TEXT '
SWEEP_HEAD = 'b775 -- (S)(5) THE SWEEP FOR MUTUAL LIGHT, FOR THE ENTERING TEXT '
D_MARK = '## (d) THE FRAME: owed, one paragraph banked with the entry and not printed in the paper'
E_MARK = '## (e) MUTUAL LIGHT: <<E>>'
F_MARK = '## (f) THE AUTHOR`S WORD: owed, after (a) to (e) are printed'
V_MARK = ' ; (d) TO (f) OWED.**'
PART_RX_B775 = G.PART_RX
PART_RX_B776 = re.compile(PART_RX_B775.pattern + r'|\btables?\s+\d+', re.I)
NOPASS = 'READ AT AN ABSTRACT: DOES NOT PASS'
PASSING = ('A LINE SAYS WHERE IT WAS READ', 'CITED THROUGH A PAPER READ', 'READ AT AN ABSTRACT AND A PART NAMED BESIDE IT: FOR THE READ')
# ### (7)(g): verbs of saying or showing, negations, and the nouns an author's name names by eponym (set aside)
SAY_RX = re.compile(r"(?i)\b(says?|said|shows?|showed|shown|proves?|proved|proven|states?|stated|gives?|gave|given|writes?|wrote|written|finds?|"
                    r"found|computes?|computed|notes?|noted|observes?|observed|establish(?:es|ed)?|derives?|derived|obtains?|obtained|treats?|"
                    r"treated|lacks?|contains?|credits?|credited|attributes?|attributed|introduc(?:es|ed)|conjectured|announced|claims?|claimed|"
                    r"identif(?:y|ies|ied)|records?|recorded|confirms?|confirmed|verif(?:y|ies|ied)|checks?|checked|reads?|cites?|cited|"
                    r"calls?|called|names?|named|defines?|defined|constructs?|constructed|exhibits?|exhibited|isolates?|isolated|asks?|asked)\b")
NEG_RX = re.compile(r"(?i)\b(lacks?|lacking|does not|do not|did not|has no|have no|had no|never|nowhere|without|none|fails? to|absent|not|no)\b")
EPONYM_NOUNS = ('product', 'products', 'hypothesis', 'zeta', 'ξ', 'function', 'functions', 'series', 'character', 'characters', 'class', 'classes',
                'form', 'forms', 'formula', 'formulas', 'formulae', 'positivity', 'coefficient', 'coefficients', 'criterion', 'integral', 'integrals',
                'transform', 'operator', 'operators', 'matrix', 'sieve', 'kernel', 'space', 'spaces', 'measure', 'sum', 'sums', 'symbol', 'code',
                'codes', 'group', 'groups', 'field', 'fields', 'domain', 'equation', 'equations', 'inequality', 'bound', 'bounds', 'distribution',
                'side', 'factor', 'factors', 'term', 'terms', 'quadratic', 'explicit', 'l-function', 'l-functions', 'line', 'plane', 'region',
                'zeros', 'zero', 'counterexample')


def line_c_both(text, bib=None):
    """line (c) under b775's matcher and under b776's; G.PART_RX left at b776's"""
    G.PART_RX = PART_RX_B775
    try:
        c1 = G.line_c(text, bib)
    finally:
        G.PART_RX = PART_RX_B776
    return c1, G.line_c(text, bib)


def lineage(c1, c2):
    moved = [(a['line'], a['kind'], b['kind']) for a, b in zip(c1['entries'], c2['entries']) if a['kind'] != b['kind']]
    return ('### line (c)`s matcher, two versions, each yield printed: b775`s PART_RX (tools/b775_gate.py :59), %s %d ; b776`s, a numbered '
            'table added as a part named beside an abstract, %s %d ; entries %d and %d ; entries whose kind moves %d%s' % (
                NOPASS, c1['kinds'].get(NOPASS, 0), NOPASS, c2['kinds'].get(NOPASS, 0), len(c1['entries']), len(c2['entries']), len(moved),
                ''.join(' ; :%d from %s to %s' % m for m in moved)))


def passing(kind):
    return kind in PASSING or (kind.startswith('READ AT CONTENT') and kind.endswith('BY THE BIBLIOGRAPHY'))


def die(m):
    sys.exit('### ' + m + ' -- NOTHING PRINTED AND NOTHING BANKED')


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def rel(p):
    return os.path.join(RELAY, *p.split('/'))


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.returncode, r.stdout


def frame_paragraphs():
    """FP-10 and FP-13 from part 3 of (R387), FP-4 to FP-9 from part 3 of (R389): {id: (bank, line, title, paragraph)}"""
    out = {}
    a = io.open(rel(PART3_R387), encoding='utf-8').read().split(NL)
    for fid, n in FP_R387.items():
        m = FP_RX.match(a[n - 1])
        if m and m.group(1) == fid:
            out[fid] = (PART3_R387, n, m.group(2), m.group(3))
    b = io.open(rel(PART3_OWN), encoding='utf-8').read().split(NL)
    for n in FP_OWN_LINES:
        m = FP_RX.match(b[n - 1])
        if m:
            out[m.group(1)] = (PART3_OWN, n, m.group(2), m.group(3))
    return out


def fp_head_ok():
    h = io.open(rel(PART3_OWN), encoding='utf-8').read().split(NL)[FP_OWN_HEAD - 1]
    return h.startswith('---- [FP]') and 'FP-10 (Paths to the Critical Line) and FP-13 (The Residue of the Riemann Hypothesis) stand as part 3 of (R387) gives them' in h


def headings(text):
    out = []
    for i, l in enumerate(text.split(NL), 1):
        m = re.match(r'^(#{1,6})\s+(.*)$', l)
        if m:
            out.append((i, len(m.group(1)), SECNO_RX.sub('', m.group(2).strip(), count=1).strip()))
    return out


def norm_h(s):
    return re.sub(r'[\W_]+', ' ', s.lower()).strip()


def pointers(para, text):
    """(7)(a) line (d): each section the frame paragraph names in parentheses (a group opening with a capital or with "the section"), beside
    the edition's headings: ([(pointer, [(line, heading)], how)], [groups set aside])"""
    H = headings(text)
    out, aside = [], []
    for grp in re.findall(r'\(([^()]*)\)', para):
        parts = [x.strip() for x in grp.split(';') if x.strip()]
        if not parts or not all(re.match(r'^(?:[A-Z]|the sections? )', p) for p in parts):
            aside.append(grp)
            continue
        for p in parts:
            np_ = norm_h(p)
            eq = [(i, h) for i, _lv, h in H if norm_h(h) == np_]
            if eq:
                out.append((p, eq, 'A HEADING OF THESE WORDS'))
                continue
            inn = [(i, h) for i, _lv, h in H if len(norm_h(h)) > 3 and (np_ in norm_h(h) or norm_h(h) in np_)]
            if inn:
                out.append((p, inn, 'A HEADING HOLDING THESE WORDS, OR HELD IN THEM'))
                continue
            cw = [w for w in np_.split() if len(w) > 3 and w not in ('section', 'sections', 'after', 'with', 'from', 'that', 'this')]
            near = [(i, h) for i, _lv, h in H if cw and sum(w in norm_h(h).split() for w in cw) >= max(1, (len(cw) + 1) // 2)]
            out.append((p, near, 'NO HEADING OF THESE WORDS ; HEADINGS SHARING HALF ITS WORDS, FOR THE READ' if near else
                        'NO HEADING OF THESE WORDS AND NONE SHARING HALF OF THEM'))
    return out, aside


def standing_list(text):
    """the order's bank's matcher, b773's own: a line listed by the LITERAL reading, tagged WORD where the word reading also holds"""
    out = []
    for i, l in enumerate(text.split(NL), 1):
        a, b = STD.terms(l, STD.A_LIT, STD.B_LIT)
        if a and b:
            aw, bw = STD.terms(l, STD.A_WORD, STD.B_WORD)
            out.append((i, a, b, bool(aw and bw), l))
    return out


def ref_section(key, text=None, path=None):
    """the paper's section of the kept print in (8)'s bank, whole, with its counts; and the wrapper's lines for the paper"""
    raw = open(rel(REFBANK), 'rb').read() if text is None else text.encode('utf-8')
    L = raw.decode('utf-8').split(NL)
    heads = [i for i, l in enumerate(L) if REF_HEAD.match(l)]
    mine = [i for i in heads if REF_HEAD.match(L[i]).group(1) == REF_CODE[key]]
    if len(mine) != 1:
        die('(8)`S BANK HOLDS %d SECTIONS FOR %s' % (len(mine), REF_CODE[key]))
    i0 = mine[0]
    i1 = next((i for i in range(i0 + 1, len(L)) if L[i].startswith('## ')), len(L))
    sec = [l for l in L[i0:i1] if l.strip()]
    m = REF_HEAD.match(L[i0])
    if path is not None and m.group(3) != path:
        die('(8)`S SECTION FOR %s NAMES %s, NOT %s' % (REF_CODE[key], m.group(3), path))
    wk = [REF_WORKS.match(l) for l in sec if REF_WORKS.match(l)]
    if len(wk) != 1:
        die('(8)`S SECTION FOR %s HOLDS %d LINES OF BODY WORKS' % (REF_CODE[key], len(wk)))
    st = REF_CODE[key]
    wl = []
    for hd in W_HEADS:
        hi = [i for i, l in enumerate(L) if l.startswith(hd)]
        if len(hi) != 1:
            die('(8)`S BANK HOLDS THE WRAPPER`S SECTION %r %d TIMES' % (hd[:40], len(hi)))
        j1 = next((i for i in range(hi[0] + 1, len(L)) if L[i].startswith('## ') or not L[i].strip()), len(L))
        body = L[hi[0] + 1:j1]
        if hd.startswith('## (7)'):
            got, on = [], False
            for l in body:
                if re.match(r'^  \S', l):
                    on = l.startswith('  %s (' % st)
                if on:
                    got.append(l)
        else:
            got = [l for l in body if l.startswith('  %s ' % st) or l.startswith('  %s:' % st) or l.startswith('  %s |' % st)]
        wl.append((L[hi[0]], got))
    none22 = sum(1 for _h, g in wl for l in g if 'NO ROW FOUND' in l)
    return dict(lines=sec, rows=int(m.group(4)), agrees=int(m.group(5)), differs=int(m.group(6)), notmap=int(m.group(7)),
                works=int(wk[0].group(1)), works_none=int(wk[0].group(2)), beside=sum(1 for l in sec if REF_BESIDE.match(l)),
                wrapper=wl, none22=none22, bytes=len(raw), sha=sha(raw)[:16])


def apts_section(srep, inside):
    """(7)(a): the sweep's section against A Place to Stand, v6.1, whole, or None where the monograph is not inside"""
    t = [p[1] for p in inside if p[0] == APTS_FILE]
    if not t:
        return None
    L = srep.split(NL)
    hd = '## AGAINST *%s*' % t[0]
    at = [i for i, l in enumerate(L) if l == hd]
    if len(at) != 1:
        die('THE SWEEP`S SECTION AGAINST A PLACE TO STAND FOUND %d TIMES' % len(at))
    i1 = next((i for i in range(at[0] + 1, len(L)) if L[i].startswith('## ') or L[i].startswith('### ### ')), len(L))
    return L[at[0]:i1]


def splice(rep, key, title, frame, sweep_lines, order_lines, tail):
    L = rep.rstrip(NL).split(NL)
    if not L[0].startswith(GATE_HEAD):
        die('THE GATE REPORT`S HEAD NOT FOUND')
    L[0] = 'b779 -- (S)(3) THE GATE, LINES (a) TO (e), FOR %s (%s, %s) at %s, by tools/b779_gate.py through tools/b775_gate.py`s readers' % (
        key, title, L[0][len(GATE_HEAD):].split(' (', 1)[1].split(') at ')[0] if ' (' in L[0] else '', utc())
    for mk in (D_MARK, E_MARK, F_MARK):
        if L.count(mk) != 1:
            die('THE MARKER %r FOUND %d TIMES' % (mk[:30], L.count(mk)))
    i = L.index(D_MARK)
    fl = ('## (f) THE AUTHOR`S WORD: one question, enter or not ((R389)(7)(c)); this companion is not inside and does not enter on the word of '
          '16:48; this tool enters nothing and decides nothing' if key in COMPANIONS else
          '## (f) THE AUTHOR`S WORD: the word of 2026-12-03 16:48 for a clean gate ((R389)(7)(b)), any other item put to the author ((7)(c)); '
          'this tool enters nothing and decides nothing')
    L[i:i + 3] = frame + sweep_lines + order_lines + [fl]
    if not L[-1].endswith(V_MARK) or L[-1].count(V_MARK) != 1:
        die('THE GATE REPORT`S VERDICT NOT IN ITS FORM')
    L[-1] = L[-1][:-len(V_MARK)] + tail
    L[-1] = L[-1].replace('THE GATE FOR TEXT %s:' % key, 'THE GATE FOR %s (%s):' % (title, key), 1)
    return NL.join(L) + NL


def count_lines(text):
    """(7)(f): every heading and every bold lead-in of the text, and those carrying a count word (a cardinal word or a numeral), a heading's
    own section number set aside: [(line, 'HEADING' or 'LEAD-IN', the words read, [count words])]"""
    out = []
    for i, l in enumerate(text.split(NL), 1):
        m = re.match(r'^(#{1,6})\s+(.*)$', l)
        if m:
            kind, words = 'HEADING', SECNO_RX.sub('', m.group(2).strip(), count=1)
        else:
            m2 = LEADIN_RX.match(l)
            if not m2:
                continue
            kind, words = 'LEAD-IN', m2.group(1).strip()
        cw = [a or b for a, b in COUNT_RX.findall(words)]
        out.append((i, kind, words, cw))
    return out


def names_source(s, auth):
    """every author of the line named in the sentence, at least one occurrence of each not followed by a noun it names by eponym"""
    if not auth:
        return False
    for a in auth:
        ok = False
        for m in re.finditer(r'(?<![\w])%s(?![\w])' % re.escape(a), s):
            nxt = re.match(r"(?:['’]s)?[\s\-–]+([\w\-]+)", s[m.end():])
            if not (nxt and nxt.group(1).lower() in EPONYM_NOUNS):
                ok = True
                break
        if not ok:
            return False
    return True


def said_lines(text):
    """(7)(g): [(line, sentence, the reference line, its kind, a verb of saying, a negation)] over the body"""
    _i0, R = RC.references(text)
    for r in R:
        r['authors'] = RW.authors_over(r['line'])
    body, _bend = RC.body_of(text)
    out = []
    for i, l in body:
        if l.startswith('#'):
            continue
        for s in re.split(r'(?<=[.;!?])\s+', l):
            for r in R:
                if names_source(s, r['authors']):
                    out.append((i, s.strip(), r, RC.kind_of(r['stmt'])[0], bool(SAY_RX.search(s)), bool(NEG_RX.search(s))))
    return out, len(R)


def ids_hit(s):
    hit = G.needles_in(s, G.live_ids())
    low = s.lower()
    return hit + [('id%d' % n) for n, x in enumerate(KT.ids()) if x and x.lower() in low]


def clone_state():
    gd = K.GATED_DIR
    _r, st = git(gd, 'status', '--porcelain', '--untracked-files=all')
    _r, h = git(gd, 'rev-parse', 'HEAD')
    _r, om = git(gd, 'rev-parse', 'origin/main')
    return gd, st.decode().strip(), h.decode().strip(), om.decode().strip()


def reach_index(reach):
    idx = {}
    for x in reach.get('names', []):
        idx.setdefault((x['kernel'], x['tag'], x['full']), set()).add('%s %s' % (x['outcome'], ', '.join(x.get('profile') or [])))
    return idx


def reach_by_name(b, idx):
    """b776's reading of line (b)'s reach column, set in place on line_b's rows; returns the two yields"""
    y1, y2 = {}, {}
    for r in b['rows']:
        for p in r['placed']:
            w1 = REACH_NONE if p['reach'] == REACH_NONE else p['reach'].split()[0]
            y1[w1] = y1.get(w1, 0) + 1
            vs = idx.get((p['kernel'], p['ref'], p['full']))
            if vs and len(vs) == 1:
                p['reach'] = next(iter(vs))
            elif vs:
                p['reach'] = 'IN THE REACH BANK, ITS READINGS DIFFER (%d)' % len(vs)
            w2 = REACH_NONE if p['reach'] == REACH_NONE else ('DIFFER' if p['reach'].startswith('IN THE REACH BANK, ITS READINGS DIFFER') else p['reach'].split()[0])
            y2[w2] = y2.get(w2, 0) + 1
    return y1, y2


def reach_lineage(key, y1, y2):
    f = lambda y: ', '.join('%s %d' % (k, v) for k, v in sorted(y.items())) or 'none'   # noqa: E731
    return ('### line (b)`s reach column, two readings, each yield printed: b775`s, by its text`s key and the row`s line in its edition '
            '(tools/b775_gate.py :180, :194), %s ; b776`s, by the declaration`s kernel, tag and full name in b775`s reach bank (relay '
            'data/b775_reach.json, any text`s entry), %s ; b775`s text of this paper %s' % (f(y1), f(y2), B775_KEY[key]))


def check(key, bank):
    if key not in ORDER:
        die('THE KEY %s IS NOT ONE OF %s' % (key, ', '.join(ORDER)))
    earlier = [k for k in ORDER[:ORDER.index(key)] if not os.path.exists(rel('data/b779_gate_%s.txt' % k))]
    if bank and earlier:
        die('(R389)(7)`S ORDER: %s PUT TO THE GATE BEFORE %s' % (', '.join(earlier), key))
    eds = json.load(io.open(rel('data/b779_editions.json'), encoding='utf-8'))['papers']
    pb = eds[IDX[key]]
    path = pb['edition']
    if path != EDITIONS[key]:
        die('THE EDITIONS BANK NAMES %s FOR %s, NOT %s' % (path, key, EDITIONS[key]))
    rc, blob = git(K.PP, 'show', 'HEAD:%s' % path)
    if rc != 0:
        die('%s NOT AT THE PAPERS` HEAD' % path)
    work = open(os.path.join(K.PP, *path.split('/')), 'rb').read()
    if work != blob or not sha(blob).startswith(pb['comp_sha'][:16]):
        die('%s: THE WORKING FILE, THE BLOB AT HEAD AND THE EDITIONS BANK DO NOT AGREE' % path)
    text = blob.decode('utf-8')
    fps = frame_paragraphs()
    if FP[key] not in fps or not fp_head_ok():
        die('PART 3 HOLDS NO %s, OR ITS [FP] HEAD DOES NOT STAND FP-10 AND FP-13 AS (R387) GIVES THEM' % FP[key])
    fbank, n, ftitle, para = fps[FP[key]]
    if ftitle != TITLES[key]:
        die('%s :%d NAMES %r, NOT %r' % (fbank, n, ftitle, TITLES[key]))
    ptr, aside = pointers(para, text)
    frame = ['## (d) THE FRAME: %s, relay %s :%d%s, banked here with the entry and printed in no paper' % (
        FP[key], fbank, n, (', standing by part 3 of (R389)`s block [FP] (relay %s :%d)' % (PART3_OWN, FP_OWN_HEAD)) if fbank == PART3_R387 else ''),
        '  ' + para,
        '  THE SECTIONS IT NAMES, EACH BESIDE THE EDITION`S HEADINGS, for the seat`s read of whether the text bears each out (a pointer struck is '
        'printed by the seat, the paragraph standing without it): POINTERS %d ; GROUPS IN PARENTHESES SET ASIDE %d%s' % (
            len(ptr), len(aside), (' (' + ' | '.join(aside) + ')') if aside else '')]
    frame += ['    (%s) | %s | %s' % (p, how, ' ; '.join(':%d %s' % x for x in hs) or '-') for p, hs, how in ptr]
    rs = ref_section(key, path=path)
    gd, st, h, om = clone_state()
    if st or h != om:
        die('THE GATED CLONE NOT CLEAN AT ITS REMOTE`S MAIN (status %s ; HEAD %s ; origin/main %s)' % (bool(st), h[:8], om[:8]))
    inside = PM.papers_in(gd)
    et = PM.title_of(text) or key
    same = [p for p in inside if PM.fold(p[1]) == PM.fold(et) or p[0] == EARLIER.get(key)]
    want = [EARLIER[key]] if key in EARLIER else []
    if [p[0] for p in same] != want:
        die('THE PAPERS SET APART ARE %s, NOT %s' % ([p[0] for p in same], want or 'NONE (A COMPANION NOT INSIDE)'))
    inside = [p for p in inside if p not in same]
    srep = SW.report(key, et, text, inside, LM.Kernels(ROOT), SW.read_claims(), same)
    SL = srep.rstrip(NL).split(NL)
    if not SL[0].startswith(SWEEP_HEAD):
        die('THE SWEEP REPORT`S HEAD NOT FOUND')
    SL[0] = 'b779 -- (S)(5) THE SWEEP FOR MUTUAL LIGHT, FOR %s (%s) AGAINST THE %d PAPER(S) INSIDE THE GATED REPOSITORY`S CLONE AT %s OTHER THAN ITS ' \
            'OWN EARLIER EDITION (%s), at %s, by tools/b779_gate.py through tools/b775_sweep.py`s report (the claims of (S)(5)(iv): relay ' \
            'data/b775_claims.txt). It prints; it decides nothing.' % (key, et, len(inside), h[:8], (EARLIER[key] + ', set apart') if key in EARLIER else
                                                                        'none inside: a companion not inside', utc())
    srep = NL.join(SL) + NL
    sverdict = SL[-1].strip('#* ').rstrip('.')
    ap = apts_section(srep, inside)
    sweep_lines = ['## (e) MUTUAL LIGHT: banked for the read, relay data/b779_sweep_%s.txt; the papers inside at the clone`s %s, %s: %s ; its verdict: %s' % (
        key, h[:8], ('its own earlier edition (%s) set apart' % EARLIER[key]) if key in EARLIER else 'no earlier edition inside',
        ' ; '.join('*%s*' % p[1] for p in inside) or 'NONE', sverdict)]
    if ap is None:
        sweep_lines.append('  (7)(a): A Place to Stand, v6.1 (%s), NOT INSIDE THE CLONE: no line of the sweep against it' % APTS_FILE)
    else:
        sweep_lines.append('  (7)(a): THE SWEEP`S SECTION AGAINST A PLACE TO STAND, v6.1 (%s), whole, %d lines, for the read of each line that sets a '
                           'sentence of this paper beside one of the monograph`s: where the two differ and this paper`s sentence is the one a compiled '
                           'statement or a read source carries, the line does not hold the paper back and is listed by the closing for v7.0'
                           % (APTS_FILE, len(ap)))
        sweep_lines += ['  | ' + l for l in ap]
    OT = O.trail('HEAD')
    ol = OT[ORDER_LINE - 1]
    m = COND_RX.search(ol)
    ro = dict(O.read(OT)).get(ORDER_NAME)
    if not (ol.startswith('`%s`' % ORDER_NAME) and m and ro and ro['entry'] == ORDER_LINE):
        die('THE ORDER %s NOT READ AT OPEN_TRAILS :%d' % (ORDER_NAME, ORDER_LINE))
    sl = standing_list(text)
    order_lines = ['## BESIDE THE GATE ((R389)(7)(e)): THE ORDER %s (OPEN_TRAILS :%d, %s), its condition as the ledger writes it: "%s"' % (
        ORDER_NAME, ORDER_LINE, ro['status'], m.group(1)),
        '  the paper`s own list by the order`s bank`s matcher (tools/b773_standing.py, LITERAL; WORD beside), listed for the seat`s read, a line '
        'stating a standing apart from the criterion paper`s being an item under (7)(c): LINES %d, WORD %d' % (len(sl), sum(1 for x in sl if x[3]))]
    order_lines += ['    :%d | %s | %s | %s | %s' % (i, ' + '.join(a), ' + '.join(b), 'WORD' if w else 'LITERAL ONLY', l.strip()[:320]) for i, a, b, w, l in sl]
    cl = count_lines(text)
    cc = [x for x in cl if x[3]]
    order_lines += ['## (7)(f) THE HEADINGS AND BOLD LEAD-INS, EACH READ FOR A COUNT THAT NAMES NOTHING: HEADINGS %d, BOLD LEAD-INS %d ; '
                    'WITH A COUNT WORD %d, listed for the seat`s read; one whose count names nothing is an item under (7)(c)' % (
                        sum(1 for x in cl if x[1] == 'HEADING'), sum(1 for x in cl if x[1] == 'LEAD-IN'), len(cc))]
    order_lines += ['    :%d | %s | %s | %s' % (i, kd, ', '.join(cw), w[:200]) for i, kd, w, cw in cc]
    sd, nref = said_lines(text)
    sv = [x for x in sd if x[4]]
    sn = [x for x in sd if x[5] and x[3] != 'READ WHOLE']
    order_lines += ['## (7)(g) EACH SENTENCE OF THE BODY NAMING THE AUTHORS OF A REFERENCE LINE, BESIDE WHAT THE LINE SAYS WAS READ, for the seat`s read '
                    '(a sentence that says a source lacks something, where the line does not say it was read whole, is an item): REFERENCE LINES %d ; '
                    'SENTENCES NAMING A SOURCE %d ; WITH A VERB OF SAYING OR SHOWING %d ; WITH A NEGATION, THE LINE NOT SAYING READ WHOLE %d ; '
                    'the authors read as tools/b779_refcompare.py`s (6), a name followed by a noun it names by eponym set aside' % (nref, len(sd), len(sv), len(sn))]
    for i, s, r, kd, vb, ng in sd:
        order_lines.append('    :%d [%s%s] %s || THE LINE :%d %s | %s | %s' % (
            i, 'SAYS' if vb else 'NAMES', ' ; NEGATION, NOT READ WHOLE' if (ng and kd != 'READ WHOLE') else (' ; NEGATION' if ng else ''), s[:400],
            r['ln'], RC.opening(r['line'], 7), kd, (r['stmt'] or '-')[:300]))
    c1, c2 = line_c_both(text, G.pp_bibliography())
    notpass = [e for e in c2['entries'] if not passing(e['kind'])]
    cbes = ['## (c) BESIDE IT ((R389)(7)(a), (8)): THE PAPER`S SECTION OF THE KEPT PRINT IN (8)`S BANK, relay %s (%d bytes, sha256 %s), whole' % (
        REFBANK, rs['bytes'], rs['sha'])]
    cbes += ['  | ' + l for l in rs['lines']]
    cbes.append('  THE WRAPPER`S LINES FOR THIS PAPER (tools/b779_refcompare.py), each under its section`s head:')
    for hd, got in rs['wrapper']:
        cbes.append('  | ' + hd[:150])
        cbes += ['  |   ' + l.strip() for l in got] or ['  |   (none for this paper)']
    cbes.append('  line (c)`s entries of a kind that says neither where it was read nor the paper read, for the read: %d%s' % (
        len(notpass), ''.join(' ; :%d %s' % (e['line'], e['kind']) for e in notpass)))
    tail = (' ; (c) BESIDE IT, (8)`S BANK: ROWS %d, AGREES %d, DIFFERS %d, NOT IN THE MAP %d (BY :22, NO ROW FOUND %d), READ BOTH WAYS BESIDE %d, '
            'BODY WORKS %d WITH NO REFERENCE LINE %d ; LINE (c)`S ENTRIES OF ANOTHER KIND %d ; (d) THE FRAME %s BANKED HERE, POINTERS %d FOR THE '
            'SEAT`S READ ; (e) THE SWEEP AGAINST %d PAPER(S) INSIDE BANKED, %s, %s ; THE ORDER %s: LINES LISTED %d FOR THE SEAT`S READ ; (7)(f) '
            'HEADINGS AND BOLD LEAD-INS WITH A COUNT WORD %d FOR THE SEAT`S READ ; (7)(g) SENTENCES NAMING A SOURCE %d, SAYING %d, WITH A NEGATION '
            'NOT READ WHOLE %d, FOR THE SEAT`S READ ; (f) %s.**' % (
                rs['rows'], rs['agrees'], rs['differs'], rs['notmap'], rs['none22'], rs['beside'], rs['works'], rs['works_none'], len(notpass), FP[key],
                len(ptr), len(inside), ('ITS OWN EARLIER EDITION SET APART' if key in EARLIER else 'NO EARLIER EDITION INSIDE'),
                ('ITS SECTION AGAINST A PLACE TO STAND QUOTED, %d LINES' % len(ap)) if ap else 'A PLACE TO STAND NOT INSIDE',
                ORDER_NAME, len(sl), len(cc), len(sd), len(sv), len(sn),
                'ONE QUESTION TO THE AUTHOR, ENTER OR NOT' if key in COMPANIONS else 'THE WORD OF 16:48 FOR A CLEAN GATE, ANY OTHER ITEM PUT TO THE AUTHOR'))
    reach = G.jload(G.REACH)
    lb = G.line_b(key, text, G.Kern(ROOT), reach)
    y1, y2 = reach_by_name(lb, reach_index(reach))
    rep = G.report(key, path, G.line_a(text), lb, c2, sweep='<<E>>')
    out = splice(rep, key, TITLES[key], frame, sweep_lines, order_lines, tail)
    L = out.split(NL)
    di = L.index(frame[0])
    out = NL.join(L[:di] + cbes + L[di:])
    hdr = ('### the edition: %s, %d bytes, sha256 %s, at the papers` HEAD %s, equal to its working file and to the editions bank`s composition'
           % (path, len(blob), sha(blob)[:16], git(K.PP, 'rev-parse', '--short=8', 'HEAD')[1].decode().strip()))
    out = out.split(NL, 1)[0] + NL + hdr + NL + lineage(c1, c2) + NL + reach_lineage(key, y1, y2) + NL + out.split(NL, 1)[1]
    for s in (out, srep):
        if ids_hit(s):
            die('A REPORT CARRIES AN IDENTIFIER (%d kind(s))' % len(ids_hit(s)))
    print(out, end='')
    print('### the sweep, its verdict: %s' % sverdict)
    if bank:
        for nm, s in (('data/b779_gate_%s.txt' % key, out), ('data/b779_sweep_%s.txt' % key, srep)):
            with open(rel(nm), 'x', encoding='utf-8', newline='\n') as f:
                f.write(s)
            print('written %s (%d bytes, sha256 %s)' % (nm, len(s.encode('utf-8')), sha(s)[:16]))
    return 0


# ================================================================================ THE PLANTED CONTROLS
def controls():
    cases = []

    def case(w, f):
        try:
            v = bool(f())
        except SystemExit as e:
            v, w = False, w + ' [exit %s]' % str(e)[:80]
        except Exception as e:      # noqa: BLE001 -- a control that raises reads NOT AS WANTED with its reason
            v, w = False, w + ' [raised %s]' % type(e).__name__
        cases.append((w, v))
    fps = frame_paragraphs()
    case('the eight frame paragraphs read, FP-10 and FP-13 at part 3 of (R387) :47 and :51, FP-4 to FP-9 at part 3 of (R389) :41-:46, each titled '
         'as (R389)`s head names its paper ; the [FP] head stands FP-10 and FP-13 as (R387) gives them',
         lambda: sorted(fps) == sorted(FP.values()) and all(fps[FP[k]][2] == TITLES[k] for k in ORDER) and fp_head_ok())
    case('the order`s matcher lists b773`s positive control and leaves its plain sentence',
         lambda: [x[0] for x in standing_list('The Riemann Hypothesis is equivalent to h2_sign\nThe Riemann Hypothesis.\nWeil positivity holds on classK.')] == [1, 3])
    case('the order`s matcher tags WORD where the word reading holds, LITERAL ONLY where a term stands inside a word',
         lambda: [x[3] for x in standing_list('The RH is proved.\nOVERHEAD theorem')] == [True, False])
    head = '| Label | Claim | Declaration | Kernel and tag | File and line | Grade | Status |\n|---|---|---|---|---|---|---|\n'
    good = '| C1 | the class | `B321.classK` | SIDE-explicit-formula v0.47 | `SIDEExplicitFormula/H2Sign.lean` :24 | definition | definition |\n'
    contrib = '*Computational workflow assisted by various LLM instances. Mathematical content, strategies of argument, and editorial decisions are the author\'s.*\n'
    paper = ('# A Paper\n\nThe head line.\n\n## 1. The Result\n\nBody text.\n\n## Correspondence\n\n' + head + good +
             '\n## For readers of the deposited edition\n\nnone.\n\n## Glossary\n\nterm.\n\n## References\n\n- B. Third. A work. 1990. Read at content.\n\n' + contrib)
    a, c = G.line_a(paper), G.line_c(paper)
    b = G.line_b('PX', paper, G.Kern(ROOT), dict(facts=dict(G.jload(G.REACH)['facts']), names=[]))
    rep = G.report('PX', 'x.md', a, b, c, sweep='<<E>>')
    sp = splice(rep, 'PX', 'A Paper', ['## (d) THE FRAME: planted'], ['## (e) MUTUAL LIGHT: planted'], ['## BESIDE THE GATE: planted'], ' ; PLANTED TAIL.**')
    case('the gate report`s head and its lines (d) to (f) spliced, each marker once, the verdict`s tail replaced',
         lambda: sp.split(NL)[0].startswith('b779 -- (S)(3) THE GATE, LINES (a) TO (e), FOR PX (A Paper') and '## (d) THE FRAME: planted' in sp
         and '## (e) MUTUAL LIGHT: planted' in sp and 'owed' not in sp.split('## (d)')[1] and sp.rstrip().endswith('; PLANTED TAIL.**')
         and 'THE GATE FOR A Paper (PX):' in sp)
    case('PLANTED: a report missing its (e) marker refused', lambda: _refused(lambda: splice(rep.replace(E_MARK, '## (e) x'), 'PX', 'A', [], [], [], ' .**')))
    sc = splice(rep.replace('FOR TEXT PX', 'FOR TEXT SPEC').replace('THE GATE FOR TEXT PX:', 'THE GATE FOR TEXT SPEC:'), 'SPEC', 'S', [], [], [], ' ; T.**')
    case('(7)(c): a companion`s line (f) is one question, enter or not, and names no clean-gate entry', lambda: 'one question, enter or not' in sc and 'for a clean gate ((R389)(7)(b))' not in sc)
    srep = SW.report('PX', 'A Paper', paper, [], LM.Kernels(ROOT), SW.read_claims(), [])
    case('the sweep with no paper inside: (i) to (iii) vacuous, its head in b775`s form',
         lambda: srep.startswith(SWEEP_HEAD) and 'PAPERS INSIDE 0, SO (i) TO (iii) ARE VACUOUS' in srep)
    case('PLANTED: a report carrying a planted identifier of the live needles refused',
         lambda: G.needles_in('by Planted Author Name', dict(name='Planted Author Name')) == ['name'])
    case('the order of (7): Paths, the Residue, the Instructions, Spectral Inertness, Which Structure, Exhaustive Enumeration, the Silence, the Third',
         lambda: ORDER == ('PATHS', 'RES', 'INSTR', 'SPEC', 'WHICH', 'EXH', 'SIL', 'THIRD') and set(COMPANIONS) == set(ORDER) - {'PATHS', 'RES'})
    pc = count_lines('# The Paper\n\n## 4. The two channels\n\n**The three facts.** text\n\n## 5. Notation\n\n**Over a field.** x\n\n## 2.1 One addition\n'
                     '- **Step 3.** y\n## Annex B. Four tables\n**In 1896** Hadamard.')
    case('(7)(f) PLANTED: headings and bold lead-ins read, a section`s own number set aside, each count word listed',
         lambda: [(x[0], x[1], x[3]) for x in pc if x[3]] == [(3, 'HEADING', ['two']), (5, 'LEAD-IN', ['three']), (11, 'HEADING', ['One']),
                                                              (12, 'LEAD-IN', ['3']), (13, 'HEADING', ['Four'])] and len(pc) == 9)
    gd, st, h, om = clone_state()
    ins = [p[0] for p in PM.papers_in(gd)]
    case('(7)(a): Paths v1.3 and the Residue v2.3 inside the gated clone under their files` names ; no companion inside by its title',
         lambda: all(EARLIER[k] in ins for k in EARLIER) and not [p for p in PM.papers_in(gd) for k in COMPANIONS if PM.fold(p[1]) == PM.fold(TITLES[k])])
    case('the order`s line at OPEN_TRAILS :19781 read, its condition found, at its entry',
         lambda: COND_RX.search(O.trail('HEAD')[ORDER_LINE - 1]) and dict(O.read(O.trail('HEAD')))[ORDER_NAME]['entry'] == ORDER_LINE)
    case('the gated clone clean and at its remote`s main', lambda: st == '' and h == om and len(h) == 40)
    eds = json.load(io.open(rel('data/b779_editions.json'), encoding='utf-8'))['papers']
    case('the editions bank`s papers for the eight keys', lambda: [eds[IDX[k]]['edition'] for k in ORDER] == [EDITIONS[k] for k in ORDER])
    case('A Place to Stand, v6.1, inside the gated clone, its section found in a planted sweep with another paper`s beside it',
         lambda: APTS_FILE in ins and apts_section(
             'x\n\n## AGAINST *Other*\n  o\n## AGAINST *The Book*\n### (i) one\n  b\n\n## (iv) THE CORRECTED CLAIMS\n  c',
             [('O.md', 'Other', ''), (APTS_FILE, 'The Book', '')]) == ['## AGAINST *The Book*', '### (i) one', '  b', ''])
    case('(7)(a) PLANTED: the monograph not inside reads None and no section', lambda: apts_section('## AGAINST *X*', [('O.md', 'X', '')]) is None)
    secs = [ref_section(k, path=EDITIONS[k]) for k in ORDER]
    case('(8)`s bank: one section for each paper, naming its edition, its rows each AGREES, DIFFERS or not in the map, its body works read, the '
         'wrapper`s four sections read ; the :22 reading`s NO ROW FOUND 4 over the eight (Which Structure 2, Exhaustive Enumeration 2)',
         lambda: all(s['rows'] == s['agrees'] + s['differs'] + s['notmap'] and s['rows'] > 0 and s['works'] >= s['works_none'] and len(s['wrapper']) == 4
                     for s in secs) and [s['none22'] for s in secs] == [0, 0, 0, 0, 2, 2, 0, 0])
    pt_bank = ('x\n## (5) THE CARRIERS NO MAP ENTRY HOLDS, x\n  Spectral_Inertness | Lee | :189\n  Other | Q | NONE\n\n## (6) THE RUN BESIDE, x\n'
               '  ### ### **REFCOMPARE: x\n  Spectral_Inertness :9 a | GOVERNING DIFFERS | BESIDE AGREES\n  Spectral_Inertness: BODY WORKS 1\n\n'
               '## BESIDE, OUTSIDE EVERY VERDICT: x\n\n## (7) BY PART 3 :22: x\n  Other (o.md): lines 1\n    :1 q | NO ROW FOUND\n'
               '  Spectral_Inertness (s.md): lines no laid map holds 1\n    :2 r | READ WHOLE | NO ROW FOUND -- AN ITEM\n\n'
               '## Spectral_Inertness v3.1 (p/a.md, its References from :1, the body to :2): ROWS 3 ; AGREES 1 ; DIFFERS 1 ; NOT IN THE MAP 1\n'
               '  :1 a | AGREES\n      BESIDE: THE LINE NAMES A CARRIER (:2 b), THE MAP NAMES NONE ; WITH THE CARRIER READ BOTH WAYS: DIFFERS\n'
               '  THE WORKS THE BODY NAMES (3; with no reference line 2) ; yield:\n## Which_Structure_Confines ? (p/b.md, x): ROWS 1 ; AGREES 1 ; DIFFERS 0 ; NOT IN THE MAP 0\n')
    case('(8)`s bank PLANTED: a section with a DIFFERS, a reading both ways and two body works with no line read with each count ; the wrapper`s '
         'lines for the paper alone taken, its :22 NO ROW FOUND counted 1',
         lambda: (lambda s: (s['rows'], s['differs'], s['notmap'], s['beside'], s['works'], s['works_none'], len(s['lines']), s['none22'],
                             [len(g) for _h, g in s['wrapper']]) == (3, 1, 1, 1, 3, 2, 4, 1, [1, 2, 0, 2]))(ref_section('SPEC', pt_bank, 'p/a.md')))
    case('(8)`s bank PLANTED: a section naming another edition refused ; a paper with no section refused',
         lambda: _refused(lambda: ref_section('SPEC', pt_bank, 'p/z.md')) and _refused(lambda: ref_section('SIL', pt_bank)))
    pt = paper.replace('- B. Third. A work. 1990. Read at content.\n',
                       '- A. Watkins. A planted title. 2004. Read at its abstract, Table 4 and references.\n'
                       '- C. Other. A planted title. 2000. Read at its abstract.\n- D. Fourth. A planted title. 1999. Read at its abstract and its tables.\n')
    t1, t2 = line_c_both(pt)
    case('(c) PLANTED: an abstract with a numbered table beside it -- b775`s matcher not passing, b776`s for the read; an abstract alone, '
         'and an abstract with tables unnumbered, not passing under both',
         lambda: [e['kind'] for e in t1['entries']] == [NOPASS] * 3 and [e['kind'] for e in t2['entries']] == [
             'READ AT AN ABSTRACT AND A PART NAMED BESIDE IT: FOR THE READ', NOPASS, NOPASS]
         and [passing(e['kind']) for e in t2['entries']] == [True, False, False])
    pr = dict(names=[dict(key='P9', line=99, kernel='K', tag='v1', full='A.b', written='b', outcome='FOUND', profile=['propext']),
                     dict(key='P8', line=7, kernel='K', tag='v1', full='A.c', written='c', outcome='FOUND', profile=None),
                     dict(key='P7', line=8, kernel='K', tag='v1', full='A.c', written='c', outcome='UNREACHED', profile=None)])
    pb = dict(rows=[dict(line=1, placed=[dict(kernel='K', ref='v1', full='A.b', name='b', reach=REACH_NONE),
                                         dict(kernel='K', ref='v2', full='A.b', name='b', reach=REACH_NONE),
                                         dict(kernel='K', ref='v1', full='A.c', name='c', reach=REACH_NONE)])])
    py = reach_by_name(pb, reach_index(pr))
    case('(b) PLANTED: the reach by kernel, tag and full name, both yields counted',
         lambda: [p['reach'] for p in pb['rows'][0]['placed']] == ['FOUND propext', REACH_NONE, 'IN THE REACH BANK, ITS READINGS DIFFER (2)']
         and py == ({REACH_NONE: 3}, {'FOUND': 1, REACH_NONE: 1, 'DIFFER': 1}))
    pp_text = '# P\n\n## 1. The Method\n\nx\n\n## 2. The Arc of the Proof\n\ny\n\n## 3. Scope and Limitations\n\nz\n'
    pq, pa = pointers('It states (The Method), follows it (The Translations; The Arc) and its reach (Scope and Limitations), for ξ(s) at {2, 3} (2, 3).', pp_text)
    case('(d) PLANTED: pointers read beside the headings -- a heading of the words, a heading holding them, none ; ξ`s (s) and a pair set aside',
         lambda: [(p, how.split(' ;')[0].split(',')[0]) for p, _hs, how in pq] == [
             ('The Method', 'A HEADING OF THESE WORDS'), ('The Translations', 'NO HEADING OF THESE WORDS AND NONE SHARING HALF OF THEM'),
             ('The Arc', 'A HEADING HOLDING THESE WORDS'), ('Scope and Limitations', 'A HEADING OF THESE WORDS')] and pa == ['s', '2, 3'])
    gt = ('# P\n\n## 1. One\n\nSpira shows that the zeros lie off the line. The Riemann Hypothesis is old. Lee does not treat the case. '
          'The Euler product converges.\n\n## References\n\n- R. Spira, Some zeros, Math. Comp. 63 (1994). Read whole.\n'
          '- Y. Lee, *On the zeros*, arXiv:1204.6297 (2012). Read at text: §2.\n- L. Euler, *Variae*, 1744. Read in another printing.\n'
          '- B. Riemann, *Ueber*, 1859. Read in a translation.\n')
    gs, gn = said_lines(gt)
    case('(g) PLANTED: a sentence naming a source by its authors read, a verb of saying marked, a negation where the line is not read whole marked ; '
         'Riemann before "Hypothesis" and Euler before "product" set aside as eponyms',
         lambda: gn == 4 and [(x[0], x[2]['authors'], x[4], x[5] and x[3] != 'READ WHOLE') for x in gs] == [(5, ['Spira'], True, False), (5, ['Lee'], True, True)])
    ok = 0
    for i, (w, v) in enumerate(cases, 1):
        ok += v
        print('  (%d) %-120s %s' % (i, w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('### ### **THE GATE TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def _refused(f):
    try:
        f()
    except SystemExit:
        return True
    return False


def main(argv):
    if argv[:1] == ['controls']:
        return controls()
    if argv[:1] == ['check'] and len(argv) >= 2:
        return check(argv[1], '--bank' in argv)
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
