# -*- coding: utf-8 -*-
"""tools/b777_orders.py -- b777, (R387)(9), Component 4: THE ORDERS OF PART 3'S BLOCK [O], THE FACT ITEMS AND ONE REGISTRY LINE.

  dry [--lines]  compose every line in memory from the papers' HEAD, read each place [O] names, run the controls, print (with --lines the
                 added text); nothing written
  write          the same, then append to the papers' working files OPEN_TRAILS.md and REGISTRY.md (each its HEAD text with lines
                 appended, its old bytes a prefix of its new), read each back, and bank data/b777_ledgers_c4.txt and .json (mode x). The
                 bank is not data/b777_orders.txt, the name tools/standing/orders.py --bank writes.

WHAT IS COMPOSED ((R387)(9), part 3 of (R387) = data/b777_texts.txt):
  [O] (:53-:62)  each of the eight orders read at its line of OPEN_TRAILS (tools/standing/orders.py's roster: OPEN at its entry) and at the
                 place [O] names, by one reader each (the PLACE functions below). Where the place reads as said: one line of OPEN_TRAILS in
                 [O]'s words, its status word CLOSED standing in the clause after the order's name, so that orders.py reads the order
                 CLOSED from a line after its entry. Where it does not: no line; the order stands and the bank prints what the place reads,
                 for the closing. W-ORD-NOVEMBER-RIDERS: one line in [O]'s words with no status word, the order standing for note 2 as [O]
                 says. The four orders [O] carries: one line each in the bank for the closing (part 3 :62, "each with its reason in one line
                 of the closing"), and no line of OPEN_TRAILS.
  [F] (:64-:71)  [F1] to [F7], each one line of OPEN_TRAILS at the edition it names, its words as part 3 gives them; each edition the copy
                 of record by REGISTRY's row updates (the latest block naming the row's ID).
  THE AUTHOR'S WORDS ON QUESTIONS 1 TO 3 (data/b777_author_words_preseal.txt :6, :10, :14; each question's option in data/b777_put_<n>.json):
                 the seven items carried, one line of OPEN_TRAILS each, the item as the question put it and the seat's read gives it
                 (data/b777_gate_read_<KEY>.txt), each line of an edition it cites read at its anchor. The Residue's (e)-1 names Paths' next
                 edition as well, as question 3's option says ("whose next edition takes the same line").
  [G] (:82)      REGISTRY: one block at the end in the form b775's lines tool wrote for (T)(9)'s dated note (tools/b775_lines.py reg_block;
                 REGISTRY :1603-:1617), its note [G]'s words between the quotation marks; no row rewritten; the file the row names not edited.

THE HAND READING, before this tool (scratch placeread777.py and anchors777.py, read only, masked): the seven served orders' places each read
as [O] says; the title One Page in none of the eighteen editions of b775 and at 6 lines of day1/A_Place_to_Stand.md (the positive control);
the first run-identifier pattern read one line of the Epstein paper's section 4 (:170, the zero's numerical value 16.2902157204, no
identifier), so the pattern takes a hexadecimal word with a letter and a digit (version 2), both versions' yields printed; three of the
eighteen (P10, P11, P13) at b775's own literature marks (the papers' 4e39723), the fifteen others at the digest b775 wrote.

No git write; nothing fetched; no paper's file edited; no line of a ledger above its end changed. Committed before its run.
"""
import json
import os
import re
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b777_worklist as K          # noqa: E402
import b777_keys as KT             # noqa: E402
import b777_ledgers as LG          # noqa: E402
import orders as O                 # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b777', '2026-12-03'
PART3, PART3_SHA = 'data/b777_texts.txt', 'f4b60423cd1bab91'
WORDS_W, WORDS_P = 'data/b777_author_words.txt', 'data/b777_author_words_preseal.txt'
B775 = 'data/b775_editions.json'
BANK_TXT, BANK_JSON = os.path.join(D, 'b777_ledgers_c4.txt'), os.path.join(D, 'b777_ledgers_c4.json')
OT, REG = 'OPEN_TRAILS.md', 'REGISTRY.md'
LEDGERS = (OT, REG)

PA = 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_2.md'
RS = 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_2.md'
SU = 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_2.md'
OP = 'day1/ONE_PAGE_PROOF_v3_1.md'
BK = 'day1/A_Place_to_Stand_v6_1.md'
IA = 'phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_1.md'
IB = 'phase1.5/method/INVARIANCE_BARRIERS_v2_1.md'
COMP = ('day1/Spectral_Inertness_v3_0.md', 'day1/Seven_Mechanism_Classes_v4_0.md', 'day1/Which_Structure_Confines_v3_0_0.md',
        'day1/Third_Identity_Element_v3_0.md')
EPS = 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_1.md'
WSC = 'day1/Which_Structure_Confines_v3_0_0.md'
RCV = 'phase1.5/rcurve/R_CURVE_CRITERION_v1_0_0.md'
SIM = 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_0.md'
BAL = 'phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_0.md'
GRH = 'phase1.5/spectral/GRH_CASCADE.md'
BOOK0 = 'day1/A_Place_to_Stand.md'
# ### THE COPY OF RECORD, the latest row update naming each ID (scratch anchors777.py, read only); read again by the controls
RECORD = {'1.5a-5': PA, '1.5a-8': RS, '1.5a-6': SU, 'd1-1': BK, 'd1-8': OP, '1.5a-7': IA, '1.5h-8': IB, 'd1-4': COMP[0], 'd1-5': COMP[1],
          'd1-3': COMP[2], 'd1-6': COMP[3]}

# ### [O]: (name, its entry by the hand, part 3's line)
O_ROWS = (('W-ORD-ONEPAGE-POINTERS', 18895, 54), ('W-ORD-ONEPAGE-REFERENCES', 18891, 55), ('W-ORD-EPSTEIN-SECTIONS-3-4', 18633, 56),
          ('W-ORD-WSC-TITCHMARSH', 18701, 57), ('W-ORD-RCURVE-RERUN', 19793, 58), ('W-ORD-ANNEX-D-UNIFORMITY', 19747, 59),
          ('W-ORD-KEYSTONE-HEADS', 15454, 60), ('W-ORD-NOVEMBER-RIDERS', 19345, 61))
RIDERS, RIDERS_NOTES = 'W-ORD-NOVEMBER-RIDERS', 19805
SERVED = tuple(r[0] for r in O_ROWS if r[0] != RIDERS)
CARRIED = (('W-ORD-EPSTEIN-CLASSICAL', 18885), ('W-ORD-SIGN-SECTORS', 18883), ('W-ORD-SEPARATING-FUNCTIONS', 19783),
           ('W-ORD-MECHANISM-TABLE', 16589))
CARRIED_LN, F_LNS, G_LN = 62, tuple(range(65, 72)), 82
F5_ERRATA = (1233, 1389)
W_LINES = {3: '  14:21, by paste: GRH Cascade is superseded by Balance and Positivity §6.',
           4: '  14:35, by paste: the three closing lines of [O] on uniformity and the riders.'}

TITLE = re.compile(r'(?i)\bone[\s-]+page\b')
ACT_RX = re.compile(r'\bb\d{3,4}\b')
RUL_RX = re.compile(r'\(R\d{1,3}\)|\bR\d{2,3}\b')
RUN_V1 = re.compile(r'(?i)\brun[ _-]?id|\brun [0-9a-f]{6,}|\b[0-9a-f]{8,40}\b|data/|relay|\.json|\.txt')
RUN_V2 = re.compile(r'(?i)\brun[ _-]?id\b|\b(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b|\bdata/|\brelay\b|\.json\b|\.txt\b')
GRADE_RX = re.compile(r'\b(DERIVES|INTERFACES|ENCODES|SHELL)\b')
VER_LINE = re.compile(r'^\**v\d+(?:\.\d+)+, \d{4}-\d\d-\d\d\**$')   # ### the monograph v6.0 sets its version line in bold (:11)


def and_list(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]


# ================================================================================ THE FACT ITEMS
# ### [F]: the edition each names, and the files the control reads at HEAD
F_FOR = {1: ('THE NEXT EDITION OF %s' % PA, [PA]),
         2: ('%s AT THE NEXT EDITION OF %s' % (RS, BK), [RS, BK]),
         3: ('THE ACT AFTER b777, THE ACT FOR THE SIX DAY 1 COMPANIONS (%s the four it names, each at its edition of record)' % (
             ', '.join(COMP) + ','), list(COMP)),
         4: ('THE NEXT EDITIONS OF %s AND %s' % (IA, IB), [IA, IB]),
         5: ('THE THREE EDITIONS OF b777 (%s, the edition of part 2\'s key RD-P11, %s and %s), ERRATA\'S TWO ENTRIES ON THE PAPER (ERRATA.md '
             ':1233 and :1389) STANDING AS ENTERED' % (PA, RS, SU), [PA, RS, SU]),
         6: ('THE NEXT EDITION OF %s (v7.0)' % BK, [BK]),
         7: ('THE NEXT EDITION OF %s' % SU, [SU])}

# ### THE SEVEN ITEMS OF THE AUTHOR'S WORDS: (key, question, words-bank line, item, read-bank line, target, files, title, words, anchors)
# ### an anchor: (path, line, phrase) the phrase in that line; ('row', path, label, token, line) a table row of that label holding the
# ### token at that line; ('any', path, phrase) the phrase somewhere in the file
W_PB = ("row D1 (:276) claims that the real part of ξ′ vanishes on the line; its declaration `spectral_cannon` (SIDE-kernel v1.9) states this "
        "for completedRiemannZeta₀, the completed function Λ₀, and A Place to Stand's row L2 (v6.1 :1950) says Λ₀, with ξ at its row L2b "
        "(v6.1 :1951)")
W_PC = ("the body names works with no line among its references: Euler 1737 (:41), Grothendieck's derivation of 1958 (:127), Hadamard 1896 "
        "(:128 and :227), Connes, Consani and Moscovici (:173) and Tate's thesis (:219); and two attributions, Jacobi and Riemann (:37), a "
        "tradition, and Vinogradov beside Bombieri (:49), Bombieri 1965 standing at :371 by its carrier. Part 3's [F1] carries the works to "
        "the same edition as the tool of (7) prints them")
W_PE = ("Mechanism class is defined in three ways: by this paper (:363) as one of the structures of ξ from which a zero off the line would have "
        "to arise; by Weil Positivity Is Equivalent to the Riemann Hypothesis (v3.1 :83) as one of the seven ways in which the specification "
        "of ξ constrains where a zero can sit; and by A Place to Stand (v6.1 :2122) as an equivalence class of derivation chains from the "
        "specification to a zero-location constraint. At the next edition the three definitions are set side by side")
W_SE = ("its glossary's Mechanism class (:253), one of the seven kinds of structure in the specification of ξ, each with its condition on σ, "
        "which is the compiled type and its conditions (`MechanismClass`, `produces_offline`, as the seat's read gives them), is set beside the "
        "definitions of Weil Positivity Is Equivalent to the Riemann Hypothesis (v3.1 :83) and of Paths to the Critical Line (v1.2 :363), "
        "whose fact item of question 1 sets its own three side by side")
W_RA = ("the heading of section 8 (:140), The three facts, side by side, is re-cut: the seat reads its count as the number of the "
        "conjunction's members and not the finding, by the standard of 22 October and 18 November 2026 and the author's test of 30 November "
        "2026")
W_RC = ("a reference line or a named carrier for each work and attribution the body names with none: Hadamard's memoir of 1896 (:57 and "
        ":243), which the paper's Titchmarsh line (:314), read at text, credits and could carry; Keiper 1992, p. 769 (:132); and the inequality "
        "of Castelnuovo and Severi (:114)")
W_RE = ("two standings set beside Paths' for the same declarations: for `certifiedInput_not_zeroRealizing`, this paper's T4 (:225, T8 the "
        "same) holds on the premise, which is compiled in the criterion's kernel (Z1), where Paths' N4 (v1.2 :262) holds on a premise carried "
        "from the literature; for `residue_irreducible`, this paper's R1 (:234) assumes its middle conclusion through F1, where Paths' T4 "
        "(v1.2 :275) holds on the premises named. In each the Residue's is the finer, and Paths' next edition takes the same line")
GATE = (
    ('PATHS', 1, 6, '(b)-1', 17, 'THE NEXT EDITION OF %s' % PA, [PA], 'Paths to the Critical Line', W_PB,
     [(PA, 276, 'spectral_cannon'), ('row', PA, 'D1', 'spectral_cannon', 276), (BK, 1950, 'L2'), ('row', BK, 'L2b', '', 1951)]),
    ('PATHS', 1, 6, '(c)-1', 35, 'THE NEXT EDITION OF %s' % PA, [PA], 'Paths to the Critical Line', W_PC,
     [(PA, 41, 'Euler, 1737'), (PA, 127, 'Grothendieck'), (PA, 128, 'Hadamard'), (PA, 227, 'Hadamard'), (PA, 173, 'Consani'),
      (PA, 219, "Tate's thesis"), (PA, 37, 'Jacobi and Riemann'), (PA, 49, 'Bombieri'), ('any', PA, 'Vinogradov'), (PA, 371, 'Bombieri')]),
    ('PATHS', 1, 6, '(e)-1', 52, 'THE NEXT EDITION OF %s' % PA, [PA], 'Paths to the Critical Line', W_PE,
     [(PA, 363, 'Mechanism class'), (OP, 83, 'Mechanism class'), (BK, 2122, 'Mechanism class')]),
    ('SURR', 2, 10, '(e)-1', 49, 'THE NEXT EDITION OF %s' % SU, [SU], 'The Unconditional Surround of ξ', W_SE,
     [(SU, 253, 'Mechanism class'), ('bank', 'SURR', 45, '`MechanismClass`, `produces_offline`'), (OP, 83, 'Mechanism class'),
      (PA, 363, 'Mechanism class')]),
    ('RES', 3, 14, '(a)-1', 16, 'THE NEXT EDITION OF %s' % RS, [RS], 'The Residue of the Riemann Hypothesis', W_RA,
     [(RS, 140, '## 8. The three facts, side by side')]),
    ('RES', 3, 14, '(c)-1', 52, 'THE NEXT EDITION OF %s' % RS, [RS], 'The Residue of the Riemann Hypothesis', W_RC,
     [(RS, 57, 'Hadamard'), (RS, 243, 'Hadamard'), (RS, 314, 'Titchmarsh'), (RS, 132, 'Keiper'), (RS, 114, 'Castelnuovo')]),
    ('RES', 3, 14, '(e)-1', 87, 'THE NEXT EDITIONS OF %s AND %s' % (RS, PA), [RS, PA], 'The Residue of the Riemann Hypothesis', W_RE,
     [('row', RS, 'T4', 'certifiedInput_not_zeroRealizing', 225), ('row', RS, 'R1', 'residue_irreducible', 234),
      ('row', PA, 'N4', 'certifiedInput_not_zeroRealizing', 262), ('row', PA, 'T4', 'residue_irreducible', 275)]))
ANSWERS = {1: '"Paths" = "Enter, items carried (Recommended)"', 2: '"Surround" = "Enter, item carried (Recommended)"',
           3: '"Residue" = "Enter, items carried (Recommended)"'}


def f_line(k, ln, words):
    return ('A FACT ITEM FOR %s, entered at b777 under `(R387)`(9), part 3\'s [F%d] as written (relay `data/b777_texts.txt` :%d): FACT ITEM, '
            '%s' % (F_FOR[k][0], k, ln, words))


def g_line(g):
    key, q, wln, item, rln, target, _files, title, words, _a = g
    return ('A FACT ITEM FOR %s, entered at b777 under `(R387)`(6)(c), the author\'s word on question %d (relay `%s` :%d), its item %s as the '
            'question put it (relay `data/b777_put_%d.json`) and the seat\'s read gives it (relay `data/b777_gate_read_%s.txt` :%d): FACT '
            'ITEM, %s: %s.' % (target, q, WORDS_P, wln, item, q, key, rln, title, words))


# ================================================================================ THE PLACES
def last_commit(path):
    rc, out = LG.git('log', '-1', '--format=%h %s', '--', path)
    return out.decode('utf-8', 'replace').strip() if rc == 0 else ''


def eighteen():
    rows = json.loads(LG.rel(B775))['rows']
    out = []
    for k, r in rows.items():
        t = LG.at_head(r['new_path'])
        lc = last_commit(r['new_path'])
        out.append(dict(key=k, path=r['new_path'], text=t, written=t is not None and LG.sha(t) == r['edition']['sha256'], last=lc.split(' ')[0],
                        by_b775=lc.split(' ', 1)[1].startswith('b775 ') if ' ' in lc else False))
    return out


def as_left(E18):
    other = [e for e in E18 if not e['written']]
    return ('each at HEAD as b775 left it (its last commit b775\'s; %d at the digest b775 wrote, %s at b775\'s own later marks of the papers\' '
            '%s)' % (len(E18) - len(other), and_list([e['key'] for e in other]) if other else 'none',
                     and_list(sorted(set(e['last'] for e in other))) if other else '-'))


def title_hits(text):
    return [i for i, l in enumerate(text.split(NL), 1) if TITLE.search(l)]


def place_pointers(E18, book0):
    hits = {e['key']: title_hits(e['text'] or '') for e in E18}
    ctl = title_hits(book0 or '')
    ok = all(e['text'] is not None and e['by_b775'] for e in E18) and not any(hits.values())
    found = '; '.join('%s at %s' % (k, ', '.join(':%d' % i for i in v)) for k, v in hits.items() if v)
    place = ('the eighteen editions of b775 (relay `data/b775_editions.json`, P1 to P18), %s, searched for the title One Page with or without '
             'the word proof: found in %s (the same search over `%s`, the monograph\'s file with no version in its name, finds it at %d lines, '
             ':2200 and :2204 among them)' % (as_left(E18), 'none of them' if not found else found, BOOK0, len(ctl)))
    det = ['%s %s: the title at %d lines ; last commit %s %s ; at b775`s written digest %s' % (
        e['key'], e['path'], len(hits[e['key']]), e['last'], 'b775`s' if e['by_b775'] else 'NOT b775`s', e['written']) for e in E18]
    return dict(ok=ok, place=place, detail=det, positive=2200 in ctl and 2204 in ctl, ctl_lines=len(ctl))


def bib_reads(B, keys, sections=('8', '9')):
    sec, out = '', {k: [] for k in keys}
    for i, l in enumerate(B, 1):
        if l.startswith('## '):
            sec = l
        for k in keys:
            if '8' in sections and sec.startswith('## §8') and 'b776' in sec and l.startswith('| `%s` |' % k):
                out[k].append((i, 'section 8, `(R386)`(5)'))
            if '9' in sections and sec.startswith('## §9') and 'b777' in sec and '`%s`' % k in l and '`(R387)`(5)' in l:
                out[k].append((i, 'section 9, `(R387)`(5)'))
    return out


def place_refs(bib):
    B = bib.split(NL)
    keys = ('Li1997', 'BombieriLagarias1999', '1204.6297')
    r = bib_reads(B, keys)
    ok = all(r[k] for k in keys)
    place = 'BIBLIOGRAPHY.md at HEAD: %s' % '; '.join('`%s` at %s' % (k, ', '.join(':%d (%s)' % x for x in r[k]) or 'NO READ') for k in keys)
    planted = bib_reads(B, ('Li1997',), sections=('8',))['Li1997']
    return dict(ok=ok, place=place, detail=['%s: %s' % (k, r[k]) for k in keys], positive=not planted)


def sec_bounds(L, a, b):
    s = next((i for i, l in enumerate(L, 1) if l.startswith('## %s.' % a)), None)
    e = next((i for i, l in enumerate(L, 1) if l.startswith('## %s.' % b)), None)
    return s, e


def epstein_hits(lines, first):
    out = {}
    for n, rx in (('act number', ACT_RX), ('ruling number', RUL_RX), ('run identifier', RUN_V2), ('run identifier, version 1', RUN_V1),
                  ('grade word, beside', GRADE_RX)):
        out[n] = [first + j for j, l in enumerate(lines) if rx.search(l)]
    return out


def place_sections34(text):
    L = (text or '').split(NL)
    s3, s5 = sec_bounds(L, 3, 5)
    h = epstein_hits(L[s3 - 1:s5 - 1], s3) if s3 and s5 else {}
    ok = bool(s3 and s5 and s3 < s5) and not h['act number'] and not h['ruling number'] and not h['run identifier']
    place = ('§§3 and 4 of `%s` (:%s to :%s), read for an act number, a run identifier and a ruling number: %s' % (
        EPS, s3, (s5 or 1) - 1, 'none of the three' if ok else '; '.join('%s at %s' % (n, ', '.join(':%d' % i for i in v)) for n, v in h.items()
                                                                          if v and 'beside' not in n and 'version 1' not in n)))
    planted = epstein_hits(['run 3f9a2c1d of relay data/b755_x.txt, at b755 under (R365)'], 1)
    det = ['%s: %d lines %s' % (n, len(v), ', '.join(':%d' % i for i in v[:8])) for n, v in h.items()]
    det.append('the residue of version 1, read by hand: :170, the zero`s numerical value 16.2902157204, no identifier')
    return dict(ok=ok, place=place, detail=det, positive=all(planted[n] for n in ('act number', 'ruling number', 'run identifier')),
                v1=h.get('run identifier, version 1', []))


def wsc_read(text):
    L = (text or '').split(NL)
    body = [i for i, l in enumerate(L, 1) if 'Spira (1994, p. 747)' in l and not l.startswith('- ')]
    ref = [i for i, l in enumerate(L, 1) if re.match(r'^(?:- )?R\. Spira\. Some zeros of the Titchmarsh counterexample', l) and '747' in l]
    return body, ref


def place_wsc(text):
    body, ref = wsc_read(text)
    ok = bool(body and ref)
    place = '`%s` %s, Spira (1994, p. 747), and its reference line %s' % (WSC, ', '.join(':%d' % i for i in body) or 'NO LINE',
                                                                       ', '.join(':%d' % i for i in ref) or 'NONE')
    pb, pr = wsc_read((text or '').replace('Spira (1994, p. 747)', 'Titchmarsh (1986)'))
    return dict(ok=ok, place=place, detail=['body %s ; reference %s' % (body, ref)], positive=not pb)


def rcurve_read(text):
    L = (text or '').split(NL)
    s9 = next((i for i, l in enumerate(L, 1) if l.startswith('## 9.')), None)
    nx = next((i for i, l in enumerate(L, 1) if s9 and i > s9 and l.startswith('## ')), None)
    hits = [i for i in range(s9 + 1, nx) if '750 points' in L[i - 1] and '30 arcs' in L[i - 1]] if s9 and nx else []
    return s9, nx, hits


def place_rcurve(text):
    s9, nx, hits = rcurve_read(text)
    ok = bool(hits)
    place = '§9 of `%s` (:%s, %s), at %s: 25 points on each of 30 arcs, 750 points' % (
        RCV, s9, (text or '').split(NL)[s9 - 1][3:] if s9 else '-', ', '.join(':%d' % i for i in hits) or 'NO LINE')
    _a, _b, ph = rcurve_read((text or '').replace('750 points', '25,000 points'))
    return dict(ok=ok, place=place, detail=['section 9 at :%s, next heading :%s, lines %s' % (s9, nx, hits)], positive=not ph)


def sim_read(text):
    L = (text or '').split(NL)
    s2, s3 = sec_bounds(L, 2, 3)
    sec = L[s2 - 1:s3 - 1] if s2 and s3 else []
    st = [s2 + j for j, l in enumerate(sec) if "Spira's statement on the line" in l]
    yr = [s2 + j for j, l in enumerate(sec) if 'Spira (1969)' in l]
    sp = [i for i, l in enumerate(L, 1) if l.startswith('- R. Spira') and '1969' in l and 'cited through Garunk' in l]
    ga = [i for i, l in enumerate(L, 1) if l.startswith('- R. Garunk') and '2019' in l]
    return s2, st, yr, sp, ga


def place_uniformity(text, wwords):
    s2, st, yr, sp, ga = sim_read(text)
    ok = bool(s2 and st and yr and sp and ga and wwords)
    place = ("§2 of `%s` (:%s) states Spira's statement on the line (%s) with Spira (1969) (%s); its references cite Spira 1969 through "
             "Garunkštis (%s) and give Garunkštis 2019 (%s); the author's paste of 14:35 at relay `%s` :4" % (
                 SIM, s2, ', '.join(':%d' % i for i in st), ', '.join(':%d' % i for i in yr), ', '.join(':%d' % i for i in sp),
                 ', '.join(':%d' % i for i in ga), WORDS_W))
    p = sim_read((text or '').replace('cited through Garunk', 'read at Garunk'))
    return dict(ok=ok, place=place, detail=['section 2 :%s ; statement %s ; 1969 %s ; Spira line %s ; Garunkštis %s' % (s2, st, yr, sp, ga)],
                positive=not p[3])


def head_read(text):
    """(the opening paragraph's line, the version line, the heading it stands under or None): the first line of prose after the version
    line, an epigraph (a line opening with >) and a rule (---) passed over, standing ahead of the second section; None where there is none"""
    L = (text or '').split(NL)
    vl = next((i for i, l in enumerate(L[:20], 1) if VER_LINE.match(l.strip())), None)
    if not (L and L[0].lstrip(chr(0xFEFF)).startswith('# ') and vl):
        return None, None, None
    hs = [i for i in range(vl + 1, len(L) + 1) if L[i - 1].startswith('## ')]
    op = next((i for i in range(vl + 1, len(L) + 1) if L[i - 1].strip() and L[i - 1].strip() != '---' and not L[i - 1].startswith(('#', '>'))),
              None)
    if op is None or (len(hs) >= 2 and op > hs[1]):
        return None, vl, None
    return op, vl, max((h for h in hs if h < op), default=None)


def place_heads(E18):
    rd = {e['key']: head_read(e['text']) for e in E18}
    ok = all(e['by_b775'] for e in E18) and all(rd[k][0] for k in rd)
    under = [(e['key'], (e['text'] or '').split(NL)[rd[e['key']][2] - 1][3:]) for e in E18 if rd[e['key']][2]]
    place = ('the eighteen editions of b775 (relay `data/b775_editions.json`, P1 to P18), %s, each with its head, its version line and an '
             'opening paragraph ahead of its second section%s' % (as_left(E18), (' (%s under its first section, %s)' % (
                 and_list([k for k, _h in under]), and_list([h for _k, h in under]))) if under else ''))
    det = []
    for e in E18:
        op, vl, hd = rd[e['key']]
        first = (e['text'] or '').split(NL)[op - 1] if op else ''
        det.append('%s %s: version line :%s ; opening paragraph :%s%s "%s"' % (e['key'], e['path'], vl, op, (' under the heading :%d' % hd) if hd
                                                                             else '', HM.mask(first[:110]).replace('`', "'")))
    planted = [head_read('# T\n\nSIDE Door research laboratory\n\nv1.0, 2026-12-02\n\n## 1. Where the Lean stands\n\n## 2. The statement\n\nbody\n')[0],
               head_read('# T\n\nSIDE Door research laboratory\n\nAn opening paragraph with no version line.\n\n## 1. A\n')[0]]
    return dict(ok=ok, place=place, detail=det, positive=planted == [None, None])


def place_riders(pa, su, v07, v1s, wwords):
    n1 = [p for p, t in ((PA, pa), (SU, su)) if 'cannot complete' in (t or '')]
    L7 = (v07 or '').split(NL)
    anb = next((i for i, l in enumerate(L7, 1) if re.match(r'^## ANNEX B\b', l)), None)
    noanx = [len(LG.ANX.findall(t or '# annex')) for t in v1s]
    ok = not n1 and anb is not None and noanx == [0, 0, 0] and bool(wwords)
    place = ("note 1's sentence, that a route through aggregate inequalities cannot complete, stands in %s; note 2's place, Annex B of `%s` "
             "(v0.7, its heading at :%s), is held by no edition from v1.0, and the map it is carried to is not yet written" % (
                 'neither `%s` nor `%s`' % (PA, SU) if not n1 else ' and '.join('`%s`' % p for p in n1), LG.ANNEX_FILE, anb))
    return dict(ok=ok, place=place, detail=['note 1 in %s ; Annex B at :%s ; annex headings in v1.0 to v1.2 %s' % (n1 or 'neither', anb, noanx)],
                positive=bool(LG.ANX.findall(v07 or '')))


# ================================================================================ THE LINES
def close_line(name, entry, ln, words, place, pp8):
    return ('THE ORDER `%s` (its entry :%d) CLOSED at b777 under `(R387)`(9), in the words of part 3\'s block [O] (relay `data/b777_texts.txt` '
            ':%d): %s The place read at the papers\' %s: %s.' % (name, entry, ln, words, pp8, place))


def riders_line(entry, ln, words, place, pp8):
    return ('THE ORDER `%s` (its entry :%d; its two scope notes at :%d) at b777 under `(R387)`(9), in the words of part 3\'s block [O] (relay '
            '`data/b777_texts.txt` :%d), on the author\'s paste of 2026-12-03 14:35 (relay `%s` :4): %s The places read at the papers\' %s: %s.'
            % (RIDERS, entry, RIDERS_NOTES, ln, WORDS_W, words, pp8, place))


def carried_line(name, entry, reason):
    return '%s (its entry :%d) CARRIED by `(R387)`(9), part 3\'s block [O] (relay `data/b777_texts.txt` :%d): %s.' % (name, entry, CARRIED_LN, reason)


def g_block(row_ln, file_cell, note):
    tag = '<!-- b777 (R387)(9) ROW UPDATE, %s, [G] -->' % DATE
    return NL.join([tag, '', '## Row update — %s (1.5d-4; b777, under the author\'s ruling `(R387)`(9): part 3\'s [G], a dated note; fold into '
                    'its table at next hand edit)' % DATE, '',
                    'Appended; **no row above is edited.** The file the row names is not edited and takes no edition. Bank: relay '
                    '`data/b777_ledgers_c4.json`.', '',
                    '**1.5d-4, a dated note** (`REGISTRY.md:%d`, its File cell %s), by `(R387)`(9), part 3\'s [G] as written: %s' % (
                        row_ln, file_cell, note), '', tag, '', '*Appended by b777. No row above is edited. Nothing deposits.*'])


def anchor_ok(a, texts, rb):
    if a[0] == 'bank':
        _b, key, ln, ph = a
        return 1 <= ln <= len(rb[key]) and ph in rb[key][ln - 1], 'the seat`s read bank %s :%d %s' % (key, ln, ph.replace('`', "'"))
    if a[0] == 'row':
        _r, p, lab, tok, ln = a
        L = texts[p].split(NL)
        rows = [i for i, l in enumerate(L, 1) if l.startswith('|') and LG.cells(l)[:1] == [lab] and tok in l]
        return rows == [ln], '%s row %s at %s' % (p.split('/')[-1], lab, rows)
    if a[0] == 'any':
        _r, p, ph = a
        return ph in texts[p], '%s holds %s' % (p.split('/')[-1], ph)
    p, ln, ph = a
    L = texts[p].split(NL)
    return 1 <= ln <= len(L) and ph in L[ln - 1], '%s :%d %s' % (p.split('/')[-1], ln, ph)


def screened(text):
    import card as C
    sc = C.screens()
    fl = C.screen_lines(text.split(NL), sc)
    return sum(len(v) for v in fl.values()), sc['word_read']


# ================================================================================ THE ROUTE
def run(mode):
    ctl = []

    def case(ok, words):
        ctl.append((bool(ok), words))

    p3b = open(os.path.join(RELAY, PART3), 'rb').read()
    case(LG.sha(p3b).startswith(PART3_SHA) and b'\r' not in p3b, 'part 3 at its delivered bytes (sha256 opening %s)' % PART3_SHA)
    P3 = p3b.decode('utf-8').split(NL)
    WW = LG.rel(WORDS_W).split(NL)
    WP = LG.rel(WORDS_P).split(NL)
    case(all(WW[k - 1] == v for k, v in W_LINES.items()), 'the author`s words of [W] at relay %s :3 (14:21) and :4 (14:35), as part 3 :85-:86' % WORDS_W)
    case(all(WP[ln - 1] == ANSWERS[q] for q, ln in ((1, 6), (2, 10), (3, 14))), 'the author`s words on questions 1 to 3 at relay %s :6, :10, '
         ':14, each the option`s label' % WORDS_P)
    labels = {q: json.loads(LG.rel('data/b777_put_%d.json' % q))['questions'][0]['options'][0]['label'] for q in (1, 2, 3)}
    case(all(ANSWERS[q].endswith('= "%s"' % labels[q]) for q in labels), 'each answer the first option of its question bank: %s' % (
        ' ; '.join(labels[q] for q in sorted(labels))))

    # ### part 3's blocks
    OW = {}
    for name, entry, ln in O_ROWS:
        pre = '  %s: ' % name
        OW[name] = P3[ln - 1][len(pre):] if P3[ln - 1].startswith(pre) else None
    case(all(OW.values()) and P3[52].startswith('---- [O] THE ORDERS.'), 'the eight orders of [O] at part 3 :54-:61, each line opening with its name')
    cl = P3[CARRIED_LN - 1]
    CR = dict(re.findall(r'(W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*) \(([^()]*)\)', cl))
    case(cl.startswith('  CARRIED, each with its reason in one line of the closing: ') and list(CR) == [c[0] for c in CARRIED],
         'the four carried at part 3 :62, each with its reason: %s' % ', '.join(CR))
    FW = {}
    for k, ln in zip(range(1, 8), F_LNS):
        m = re.match(r'^  \[F%d\] (.+)$' % k, P3[ln - 1])
        FW[k] = m.group(1) if m else None
    case(all(FW.values()) and P3[63].startswith('---- [F] FACT ITEMS'), 'the seven fact items at part 3 :65-:71, [F1] to [F7] in order')
    m = re.match(r'^---- \[G\] ONE REGISTRY LINE, .*?: "(.*)"$', P3[G_LN - 1])
    GW = m.group(1) if m else None
    case(GW and GW.startswith('2026-12-03, by the author\'s paste of 14:21: row 1.5d-4, GRH Cascade'), 'the REGISTRY line [G] at part 3 :82, '
         'its words between the quotation marks')

    # ### the ledgers at HEAD, and the working files
    pp8 = LG.git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()
    head = {f: LG.at_head(f) for f in LEDGERS}
    for f in LEDGERS:
        if head[f] is None or not head[f].endswith(NL) or '\r' in head[f]:
            LG.die('%s NOT READ AT HEAD, OR NOT ENDING WITH A NEWLINE, OR WITH A CARRIAGE RETURN' % f)
        case(open(os.path.join(K.PP, f), 'rb').read() == head[f].encode('utf-8'), '%s: its working file its blob at the papers` HEAD %s' % (f, pp8))
    OL = head[OT].split(NL)
    r0 = dict(O.read(OL))
    for name, entry, _ln in O_ROWS:
        x = r0.get(name)
        case(x and x['status'] == 'OPEN' and x['entry'] == entry, 'the order %s OPEN at its entry :%s (the hand :%d)' % (name, x and x['entry'], entry))
    for name, entry in CARRIED:
        x = r0.get(name)
        case(x and x['status'] == 'OPEN' and x['entry'] == entry, 'the carried order %s OPEN at its entry :%s (the hand :%d)' % (
            name, x and x['entry'], entry))
    case(all(RIDERS in OL[i - 1] for i in (19345, RIDERS_NOTES)) and '[1]' in OL[RIDERS_NOTES - 1] and '[2]' in OL[RIDERS_NOTES - 1]
         and 'Landau' in OL[RIDERS_NOTES - 1], 'the riders` two scope notes [1] and [2] at OPEN_TRAILS :%d, note 2 the clause on Landau`s '
         'conversion' % RIDERS_NOTES)

    # ### THE PLACES
    E18 = eighteen()
    texts = {p: LG.at_head(p) for p in set([PA, RS, SU, OP, BK, IA, IB, EPS, WSC, RCV, SIM, BAL, GRH, BOOK0, LG.ANNEX_FILE] + list(COMP))}
    for p, t in texts.items():
        if t is None:
            LG.die('%s NOT AT HEAD' % p)
    v1s = [LG.at_head('phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_%d.md' % k) for k in (0, 1, 2)]
    PL = {'W-ORD-ONEPAGE-POINTERS': place_pointers(E18, texts[BOOK0]),
          'W-ORD-ONEPAGE-REFERENCES': place_refs(LG.at_head('BIBLIOGRAPHY.md')),
          'W-ORD-EPSTEIN-SECTIONS-3-4': place_sections34(texts[EPS]),
          'W-ORD-WSC-TITCHMARSH': place_wsc(texts[WSC]),
          'W-ORD-RCURVE-RERUN': place_rcurve(texts[RCV]),
          'W-ORD-ANNEX-D-UNIFORMITY': place_uniformity(texts[SIM], WW[3] == W_LINES[4]),
          'W-ORD-KEYSTONE-HEADS': place_heads(E18),
          RIDERS: place_riders(texts[PA], texts[SU], texts[LG.ANNEX_FILE], v1s, WW[3] == W_LINES[4])}
    case(len(E18) == 18 and all(e['text'] is not None for e in E18), 'the eighteen editions of b775 at HEAD: %d' % sum(1 for e in E18 if e['text']))
    for n in PL:
        case(PL[n]['positive'], 'PLANTED OR POSITIVE: the reader of %s fires where its subject is planted or known (%s)' % (n, {
            'W-ORD-ONEPAGE-POINTERS': 'the title in %s at %d lines, :2200 and :2204 among them' % (BOOK0, PL[n].get('ctl_lines', 0)),
            'W-ORD-ONEPAGE-REFERENCES': 'Li1997 read under (R386)(5) alone: none',
            'W-ORD-EPSTEIN-SECTIONS-3-4': 'a planted line with an act, a run and a ruling: all three read',
            'W-ORD-WSC-TITCHMARSH': 'the citation replaced by Titchmarsh (1986): no line',
            'W-ORD-RCURVE-RERUN': '750 replaced by 25,000: no line',
            'W-ORD-ANNEX-D-UNIFORMITY': 'the carrier taken out: no Spira line',
            'W-ORD-KEYSTONE-HEADS': 'a head with no opening paragraph: none read',
            RIDERS: 'the v0.7 file`s annex headings read'}[n]))
    want = {n: True for n in PL}
    got = {n: PL[n]['ok'] for n in PL}
    case(got == want, 'THE PLACES READ EQUAL TO THE HAND READING (scratch placeread777.py, anchors777.py): %s' % ' ; '.join(
        '%s %s' % (n, 'AS SAID' if got[n] else 'OTHERWISE') for n in PL))
    case(PL['W-ORD-EPSTEIN-SECTIONS-3-4']['v1'] == [170], 'THE MATCHER`S LINEAGE: the run-identifier pattern of version 1 reads %s (wanted :170, '
         'the decimal read by hand), version 2 none' % PL['W-ORD-EPSTEIN-SECTIONS-3-4']['v1'])

    # ### OPEN_TRAILS: the lines
    n_ot = len(OL) - 1
    ot_head = ('**Dated head, %s, b777, `(R387)`(9), with part 3\'s blocks [O] and [F] and the author\'s words on questions 1 to 3: its lines for '
               'OPEN_TRAILS**, appended at the end of the file (its last line :%d), so that no line before them moves: the orders of [O], each '
               'read at its condition and at the place [O] names, closed in [O]\'s words where the place reads as said; the riders\' line in '
               '[O]\'s words; [F1] to [F7], each one line at the edition it names; and the seven fact items the author\'s words on questions 1 '
               'to 3 carry for the three papers\' next editions (relay `data/b777_ledgers_c4.txt`). The four orders [O] carries are named '
               'in that bank and in the closing.' % (DATE, n_ot))
    o_lines, standing = [], []
    for name, entry, ln in O_ROWS:
        if name == RIDERS:
            o_lines.append((name, riders_line(entry, ln, OW[name], PL[name]['place'], pp8)))
        elif PL[name]['ok']:
            o_lines.append((name, close_line(name, entry, ln, OW[name], PL[name]['place'], pp8)))
        else:
            standing.append((name, PL[name]['place']))
    f_lines = [('[F%d]' % k, f_line(k, ln, FW[k])) for k, ln in zip(range(1, 8), F_LNS)]
    g_lines = [('%s %s' % (g[0], g[3]), g_line(g)) for g in GATE]
    added = [('head', ot_head)] + o_lines + f_lines + g_lines
    ot_new = head[OT] + NL + (NL + NL).join(l for _k, l in added) + NL
    NLs = ot_new.split(NL)
    at = {k: n_ot + 2 + 2 * j for j, (k, _l) in enumerate(added)}
    case(all(NLs[at[k] - 1] == l for k, l in added), 'each added line at its place in the composed file, after a blank line (:%d to :%d)' % (
        n_ot + 2, n_ot + 2 * len(added)))
    r1 = dict(O.read(NLs))
    s0 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r0.items()}
    s1 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r1.items()}
    closed = [n for n, _l in o_lines if n != RIDERS]
    case(all(s1[n] == ('CLOSED', at[n], s0[n][2]) for n in closed), 'THE ORDERS CLOSED by the added lines, each read CLOSED from its line by '
         'tools/standing/orders.py: %s' % ' ; '.join('%s %s at :%s' % (n, s1[n][0], s1[n][1]) for n in closed))
    case(s1[RIDERS] == s0[RIDERS] and s0[RIDERS][0] == 'OPEN', 'the riders` line gives no status: %s OPEN, its deciding line :%s unchanged' % (
        RIDERS, s1[RIDERS][1]))
    others = [n for n in s0 if n not in closed]
    case(len(s1) == len(s0) and all(s1[n] == s0[n] for n in others), 'THE ROSTER: %d orders, %d OPEN at HEAD ; %d, %d OPEN composed ; every '
         'other order`s status and deciding line unchanged (the four carried among them)' % (
             len(s0), sum(1 for v in s0.values() if v[0] == 'OPEN'), len(s1), sum(1 for v in s1.values() if v[0] == 'OPEN')))
    if closed:
        pl = ot_new.replace(dict(o_lines)[closed[0]], dict(o_lines)[closed[0]].replace(') CLOSED at b777 ', ') at b777 '))
        case(dict(O.read(pl.split(NL)))[closed[0]]['status'] == 'OPEN', 'PLANTED: the line of %s with its closing word taken out leaves it OPEN'
             % closed[0])
    new_names = set(O.NAME.findall(ot_new[len(head[OT]):])) - set(O.NAME.findall(head[OT]))
    case(not new_names, 'no order name new to OPEN_TRAILS in the added lines%s' % ((' ; NEW ' + ' '.join(sorted(new_names))) if new_names else ''))

    # ### the fact items: editions, anchors, [F5]'s fact
    reg = head[REG]
    last = {}
    for l in reg.split(NL):
        c = LG.cells(l)
        if len(c) == 7 and c[0].startswith('`REGISTRY.md:'):
            mm = LG.PATH_RX.search(c[4])
            if mm:
                last[c[1]] = mm.group(1)
    case(all(last.get(i) == p for i, p in RECORD.items()), 'EACH EDITION A FACT ITEM NAMES IS ITS ROW`S COPY OF RECORD (the latest row update): '
         '%s' % ' ; '.join('%s %s' % (i, 'AS NAMED' if last.get(i) == p else 'READS ' + str(last.get(i))) for i, p in RECORD.items()))
    files = sorted(set(p for k in F_FOR for p in F_FOR[k][1]) | set(p for g in GATE for p in g[6]))
    case(all(LG.at_head(p) is not None for p in files), 'every edition a fact item names stands at HEAD: %d files' % len(files))
    rb = {g[0]: LG.rel('data/b777_gate_read_%s.txt' % g[0]).split(NL) for g in GATE}
    an = [(g[0] + ' ' + g[3],) + anchor_ok(a, texts, rb) for g in GATE for a in g[9]]
    case(all(x[1] for x in an), 'EACH LINE OF AN EDITION THE SEVEN ITEMS CITE READ AT ITS ANCHOR: %d of %d%s' % (
        sum(1 for x in an if x[1]), len(an), (' ; NOT ' + '; '.join('%s %s' % (x[0], x[2]) for x in an if not x[1])) if not all(x[1] for x in an) else ''))
    case(all(('ITEM %s' % g[3]) in rb[g[0]][g[4] - 1] for g in GATE), 'each item at its line of the seat`s read bank: %s' % ', '.join(
        '%s %s :%d' % (g[0], g[3], g[4]) for g in GATE))
    tri = [len(re.findall(r'(?i)trivium identity', texts[p])) for p in (PA, RS, SU)]
    p11 = len(re.findall(r'(?i)trivium identity', v1s[1] or ''))
    keys = LG.rel('data/b777_keys.txt')
    case(tri == [0, 0, 0] and p11 > 0 and re.search(r'(?m)^KEY RD-P11 \| ', keys), '[F5] READ: the Trivium Identity Subspace in the three editions '
         '%s, in Paths v1.1 %d, and RD-P11 a key of part 2' % (tri, p11))
    er = LG.at_head('ERRATA.md') or ''
    ert = [i for i, l in enumerate(er.split(NL), 1) if l.startswith('## E-') and re.search(r'(?i)trivium identity', l)]
    case(ert == list(F5_ERRATA), '[F5]: ERRATA`s entries naming the Trivium Identity Subspace in their headings at %s (the line names %s)' % (
        ', '.join(':%d' % i for i in ert), ', '.join(':%d' % i for i in F5_ERRATA)))

    # ### REGISTRY: [G]
    RL = reg.split(NL)
    any_id = [i for i, l in enumerate(RL, 1) if LG.cells(l)[:1] == ['1.5d-4']]
    row = [i for i in any_id if LG.cells(RL[i - 1])[:2] == ['1.5d-4', 'GRH Cascade']]
    rc = LG.cells(RL[row[0] - 1]) if len(row) == 1 else []
    case(len(row) == 1 and rc[1:4] == ['GRH Cascade', '`%s`' % GRH, 'v0.3.6'], 'the row 1.5d-4 at REGISTRY :%s, its Title, File and Version '
         'cells as [G] names them (GRH Cascade, %s, v0.3.6); the lines opening with the ID %s, the other a row of another table' % (
             row[0] if row else 'NONE', GRH, ', '.join(':%d' % i for i in any_id)))
    bl = texts[BAL].split(NL)
    case(any(l.startswith('## 6. ') for l in bl) and last.get('1.5c-16') == BAL, '%s at HEAD with its §6 (%s), the copy of record of 1.5c-16' % (
        BAL, next((l[3:] for l in bl if l.startswith('## 6. ')), 'NONE')))
    case(open(os.path.join(K.PP, *GRH.split('/')), 'rb').read() == texts[GRH].encode('utf-8'), '%s: its working file its blob at HEAD, '
         'and this tool writes nothing to it' % GRH)
    block = g_block(row[0] if row else 0, rc[2] if rc else '', GW or '')
    reg_new = reg + NL + block + NL
    case(LG.update_rows(reg_new) == LG.update_rows(reg), 'the row-update reader on the composed REGISTRY names the same editions (the block '
         'holds no table)')
    case(not any(l.startswith('|') for l in block.split(NL)), 'no table row in the REGISTRY block')

    # ### both ledgers: prefix, identifiers, backticks, possessives, row IDs, host forms, screens
    new = {OT: ot_new, REG: reg_new}
    I = KT.ids()
    for f in LEDGERS:
        add = new[f][len(head[f]):]
        case(new[f].encode('utf-8').startswith(head[f].encode('utf-8')), '%s: its HEAD bytes a prefix of the composed bytes (%d -> %d)' % (
            f, len(head[f].encode('utf-8')), len(new[f].encode('utf-8'))))
        a0, a1 = KT.idvec(head[f], I), KT.idvec(new[f], I)
        case(a0 == a1, '%s: identifiers not risen' % f)
        odd = [i for i, l in enumerate(add.split(NL), 1) if l.count('`') % 2]
        case(not odd, '%s: every added line carries its backticks in pairs%s' % (f, (' ; ODD AT ADDED LINES ' + str(odd)) if odd else ''))
        pz = LG.POSSESSIVE.findall(add)
        case(not pz, '%s: no backtick possessive in the added lines%s' % (f, (' ; ' + str(pz[:6])) if pz else ''))
        rf = RI.refusals(head[f], new[f])
        case(not rf, '%s: no ledger row whose ID the file already holds (tools/standing/rowid.py)%s' % (f, (' ; ' + str(rf)) if rf else ''))
        case(HM.count(add) == 0, '%s: host forms in the added lines %d' % (f, HM.count(add)))
        sn, wr = screened(add)
        case(sn == 0 and wr == 'READ', '%s: the card`s screens over the added lines %d ; the [Q] word %s' % (f, sn, wr))
        form = [l for l in add.split(NL) if l.startswith('<!-- ') or l.startswith('*Appended by ')]
        twice = [l for l in add.split(NL) if len(l) > 40 and l not in form and (new[f].count(l) != 1 or head[f].count(l) != 0)]
        case(not twice, '%s: each added line entered one time and absent at HEAD, the block`s form lines apart (its tag, opening and closing the '
             'block, and its last line, in the form b775`s and b777`s earlier blocks carry: %d)%s' % (f, len(form), (' ; NOT ' + str(len(twice)))
                                                                                                     if twice else ''))
    named = set(re.findall(r'`((?:day1|phase1\.5|phase2)/[^`\s]+\.md)`', ot_new[len(head[OT]):] + block))
    case(all(LG.at_head(p) is not None for p in named), 'every paper file the added lines name in backticks stands at HEAD: %d' % len(named))
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))

    # ### the record
    good = sum(1 for ok, _w in ctl if ok)
    c_lines = [carried_line(n, e, CR.get(n, '')) for n, e in CARRIED]
    W = ['b777 -- (R387)(9): THE ORDERS OF PART 3`S BLOCK [O], THE FACT ITEMS AND ONE REGISTRY LINE, by tools/b777_orders.py %s (%s); the '
         'papers` HEAD %s' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### No line of a paper printed but the masked openings of the eighteen. Each ledger appended at its end, its HEAD bytes a prefix of its',
         '### new bytes. Each disposition is part 3`s, the place read by the seat`s reader and set beside the hand reading; each fact item',
         '### entered as written, the gate items as each question put them. THE MATCHER`S LINEAGE: the run-identifier pattern, versions 1 and 2.',
         '', '## THE ORDERS OF [O], EACH AT ITS PLACE']
    for name, entry, ln in O_ROWS:
        disp = ('STANDS FOR NOTE 2, ITS LINE WRITTEN' if name == RIDERS else 'CLOSED IN [O]`S WORDS' if PL[name]['ok'] else
                'STANDS, THE PLACE READING OTHERWISE')
        W.append('  %s (entry :%d; part 3 :%d) -- %s' % (name, entry, ln, disp))
        W.append('    THE PLACE: %s' % PL[name]['place'].replace('`', "'"))
        W += ['      %s' % d for d in PL[name]['detail']]
    W += ['', '## THE ORDERS STANDING WHERE THE PLACE READS OTHERWISE, FOR THE CLOSING (%d)' % len(standing)]
    W += ['  %s -- the place reads: %s' % (n, p.replace('`', "'")) for n, p in standing] or ['  none']
    W += ['', '## THE FOUR ORDERS [O] CARRIES, ONE LINE EACH FOR THE CLOSING (part 3 :62); no OPEN_TRAILS line']
    W += ['  ' + l.replace('`', "'") for l in c_lines]
    W += ['', '## THE FACT ITEMS: [F1] TO [F7] (7) AND THE AUTHOR`S WORDS ON QUESTIONS 1 TO 3 (7), EACH ONE LINE OF OPEN_TRAILS']
    W += ['  %s at :%d' % (k, at[k]) for k, _l in f_lines + g_lines]
    W += ['  [F5] read beside: ERRATA`s entries naming the Trivium Identity Subspace %s' % ', '.join(':%d' % i for i in ert)]
    W += ['', '## THE ANCHORS OF THE SEVEN ITEMS (%d)' % len(an)] + ['  %s %s -- %s' % (x[0], 'AS NAMED' if x[1] else 'NOT AS NAMED', x[2])
                                                                    for x in an]
    W += ['', '## THE REGISTRY LINE [G]: one block at the end, the dated note of 1.5d-4 (REGISTRY :%s); no row rewritten; %s not edited' % (
        row[0] if row else '-', GRH)]
    W += ['', '## THE LINES ADDED: OPEN_TRAILS %d (the head 1, orders %d, fact items %d) ; REGISTRY 1 BLOCK' % (
        len(added), len(o_lines), len(f_lines) + len(g_lines))]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    op0, op1 = sum(1 for v in s0.values() if v[0] == 'OPEN'), sum(1 for v in s1.values() if v[0] == 'OPEN')
    verdict = ('### ### **[O], [F] AND [G]: ORDERS CLOSED %d, STANDING %d (W-ORD-NOVEMBER-RIDERS FOR NOTE 2, ITS LINE WRITTEN%s), CARRIED %d ; '
               'FACT ITEMS %d ([F] %d, THE AUTHOR`S WORDS %d) ; REGISTRY 1 DATED NOTE ; THE ROSTER %d, OPEN %d TO %d ; CONTROLS %d OF %d AS '
               'WANTED ; %s.**' % (len(closed), 1 + len(standing), (', THE PLACE OTHERWISE %d' % len(standing)) if standing else '', len(CARRIED),
                                    len(f_lines) + len(g_lines), len(f_lines), len(g_lines), len(s1), op0, op1, good, len(ctl),
                                    'WRITTEN' if mode == 'write' else 'DRY'))
    W += ['', verdict]
    text = NL.join(W)
    print(text)
    if mode == 'dry' and '--lines' in sys.argv:
        print('\n## THE ADDED TEXT, LEDGER BY LEDGER')
        for f in LEDGERS:
            print('==== %s' % f)
            print(new[f][len(head[f]):])
        print('==== THE FOUR CARRIED LINES (the bank, for the closing)')
        print(NL.join(c_lines))
    if good != len(ctl):
        LG.die('A CONTROL NOT AS WANTED')
    if mode != 'write':
        return 0
    if HM.count(text) or sum(text.lower().count(x.lower()) for x in I):
        LG.die('A HOST FORM OR AN IDENTIFIER IN THE BANK')
    for p in (BANK_TXT, BANK_JSON):
        if os.path.exists(p):
            LG.die('%s STANDS' % os.path.basename(p))
    for f in LEDGERS:
        if open(os.path.join(K.PP, f), 'rb').read() != head[f].encode('utf-8'):
            LG.die('THE WORKING FILE %s IS NOT ITS HEAD BLOB' % f)
    for f in LEDGERS:
        with open(os.path.join(K.PP, f), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(new[f])
    back = {f: open(os.path.join(K.PP, f), 'rb').read() == new[f].encode('utf-8') for f in LEDGERS}
    print('READ BACK: ' + ' ; '.join('%s %s' % (f, 'EQUAL' if back[f] else 'DIFFERS') for f in LEDGERS))
    if not all(back.values()):
        sys.exit('### A LEDGER READ BACK DIFFERS')
    J = dict(act=ACT, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp_head=LG.git('rev-parse', 'HEAD')[1].decode().strip(),
             ledgers={f: dict(old_bytes=len(head[f].encode('utf-8')), new_bytes=len(new[f].encode('utf-8')), sha=LG.sha(new[f])) for f in LEDGERS},
             orders=[dict(name=n, entry=e, part3_line=ln, disposition=('STANDS FOR NOTE 2' if n == RIDERS else 'CLOSED' if PL[n]['ok'] else 'STANDS'),
                          place=PL[n]['place'], line=at.get(n), detail=PL[n]['detail']) for n, e, ln in O_ROWS],
             standing=[dict(name=n, place=p) for n, p in standing],
             carried=[dict(name=n, entry=e, reason=CR.get(n, ''), line=carried_line(n, e, CR.get(n, ''))) for n, e in CARRIED],
             fact_items=[dict(key=k, line=at[k], text=l, sha256=LG.sha(l)) for k, l in f_lines + g_lines],
             head_line=at['head'], anchors=[dict(item=x[0], ok=x[1], what=x[2]) for x in an],
             registry=dict(row=row[0] if row else None, note=GW, block_sha256=LG.sha(block)),
             roster=dict(orders=len(s1), open_before=op0, open_after=op1, closed=closed),
             controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written OPEN_TRAILS.md REGISTRY.md in the papers` working copy ; data/b777_ledgers_c4.txt ; data/b777_ledgers_c4.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
