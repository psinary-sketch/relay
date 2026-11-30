# -*- coding: utf-8 -*-
"""tools/b773_facts.py -- b773, (R383)(5) [G4]: THE FACT ITEMS, the texts [X1] to [X7] and those of entries (r), (s), (t), (ae), (aq) and
(ar), each one line at OPEN_TRAILS' end, each named line read first (N4).

Written by the Write tool and committed before its run (N2); its reads from tools/b773_errata.py (relay 6dfc99ed) and
tools/b773_orders.py (relay d94b3dcd), imported and not copied.

  g4 dry|write   THE READ: each line an item names, at its file and line in the papers' repository at HEAD, at a kernel's ref in its clone
                 (no fetch), or in the roster (kind o: an order the item names, read in tools/standing/orders.py's roster at HEAD); the
                 kinds of tools/b773_orders.py besides (s a phrase of the line, g a phrase in the file, x a phrase absent from it).
                 THE SENTENCE FOR EACH OUTCOME ((R383)(5)): an item whose named line differs is left out, NOT AS NAMED printed with the
                 line as it stands; a place not found is printed NOT FOUND and the item passes to the act after. The set left out and the
                 set not found are held against the sets the seat read by hand before this tool was written (13:55Z-14:02Z), a control.
                 THE STANDARD READ: a line agrees where it carries the account's content, in its own words or in a table's cells, each such
                 line printed beside with its words; a line that carries other content differs.
                 THE LINES: each text [X1] to [X7] whole, beneath the name of the paper its heading line gives; each entry's item in the
                 entry's own words, taken by its markers from data/b773_entries.txt (each marker standing once in its entry, a control),
                 beneath the name of the paper by its file; the head line names no order.
                 THE ROSTER: no order's status moves.
                 THE WRITE: OPEN_TRAILS.md, the head and the lines at its end, a blank line before each; the [G4] section appended to
                 data/b773_fact_items_read.txt and its json; data/b773_facts_g4.txt and .json, each line by its number and sha256.

No PLACE-papers line is printed but the lines this tool appends and the rows NOT AS NAMED and beside, through the screens; the identifiers
and the account are counted, never printed; no git write; nothing fetched.
"""
import json
import os
import sys

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b773_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402
import b773_orders as O3    # noqa: E402

ACT, NL, PP = 'b773', '\n', K.PP
ENTRIES, ENTRIES_SHA = os.path.join(D, 'b773_entries.txt'), '015c8a97603db7b1'
OT = 'OPEN_TRAILS.md'
FBANK, FJSON = os.path.join(D, 'b773_fact_items_read.txt'), os.path.join(D, 'b773_fact_items_read.json')
GBANK, GJSON = os.path.join(D, 'b773_facts_g4.txt'), os.path.join(D, 'b773_facts_g4.json')
PP_BEFORE = 'f0f0f470'   # ### [G3]'s commit in the papers (step 17), the last of the worklist's PP_CHAIN
EF, KN, LV = 'SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation'
SIMP, AZS = 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS.md', 'phase1.5/simplicity/ALL_ZEROS_SIMPLE.md'
CASE, IB = 'phase1.5/simplicity/CASE_FOR_SIMPLICITY.md', 'phase1.5/method/INVARIANCE_BARRIERS.md'
COH, RES = 'phase1.5/spectral/THE_COHERENCE_INVARIANT.md', 'phase1.5/proofs/THE_RESIDUE_OF_RH.md'
BAL, FACES = 'phase1.5/spectral/BALANCE_AND_POSITIVITY.md', 'FACES_LEDGER.md'
WSC, RCC = 'day1/Which_Structure_Confines_v2_5_0.md', 'phase1.5/rcurve/R_CURVE_CRITERION.md'
CONV, FIND = 'internal/CONVERGENCE.md', 'phase2/method/THE_FINDINGS_AS_THEY_STAND_v0_7.md'
ONEP, SPIN = 'day1/ONE_PAGE_PROOF_v2_0.md', 'day1/Spectral_Inertness.md'
PATHS, TUS = 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND.md'
CONS, UNIV = 'phase1.5/spectral/CONSERVATION.md', 'phase2/formation/UNIVERSALITY.md'
FOUND = 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md'
LEFT = 'W-ORD-ANNEX-D-SINGLE-ZERO'   # ### the order [G3] left out NOT AS NAMED (data/b773_orders_g3.txt): named in no appended line

# ### THE ROWS: (item, where, path, line, anchor, kind)
ROWS = [
    ('X1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Doubling.lean'), 73, 'theorem positivity_not_imp_simplicity', 's'),
    ('X1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Doubling.lean'), 47, 'theorem doubling_holds', 's'),
    ('X1', 'k', (LV, 'main', 'SIDELvConservation/ZeroActingPairing.lean'), 391, 'structure SimplicityFamilySpec', 's'),
    ('X1', 'k', (LV, 'main', 'SIDELvConservation/ZeroActingPairing.lean'), 401, 'theorem simplicityFamily_generic_not_universal', 's'),
    ('X1', 'k', (LV, 'main', 'SIDELvConservation/ZeroActingPairing.lean'), 433, 'theorem escape_kind_discriminates', 's'),
    ('X1', 'pp', SIMP, None, 'positivity_not_imp_simplicity', 'x'),
    ('X1', 'pp', SIMP, None, 'doubling_holds', 'x'),
    ('X1', 'pp', SIMP, None, 'SimplicityFamilySpec', 'x'),
    ('X1', 'pp', SIMP, None, 'simplicityFamily_generic_not_universal', 'x'),
    ('X1', 'pp', SIMP, None, 'escape_kind_discriminates', 'x'),
    ('X2', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Simplicity.lean'), 34, 'theorem simplicity_iff', 's'),
    ('X2', 'k', (KN, 'v1.8', 'Kernel/Voice1Ext.lean'), 56, 'theorem simplicity_iff', 's'),
    ('X2', 'pp', SIMP, 26, 'simplicity_iff', 's'),
    ('X2', 'pp', SIMP, 38, '`simplicity_iff`', 's'),
    ('X2', 'pp', SIMP, 82, '`simplicity_iff`', 's'),
    ('X2', 'pp', SIMP, 442, '`simplicity_iff`', 's'),
    ('X3', 'pp', IB, 410, 'the off-line fact for the Epstein witness enters as a stipulated datum', 's'),
    ('X3', 'pp', IB, 425, 'its known off-line zeros', 's'),
    ('X3', 'pp', IB, 425, 'not yet in Mathlib', 's'),
    ('X3', 'pp', IB, 509, 'the off-line fact is a stipulated datum', 's'),
    ('X3', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Schema/ZQ/OffZero/SP4.lean'), 32, 'theorem zq_offline_zero', 's'),
    ('X3', 'o', 'W-ORD-CEILING-WITNESS-COMPILED-MEMBERS', None, 'OPEN', 'o'),
    ('X4', 'pp', COH, 29, '| L-function | ledger |', 's'),
    ('X4', 'pp', COH, 33, 'Epstein `Z_Q`', 's'),
    ('X4', 'pp', COH, 33, '`r_Q ≥ 0`', 's'),
    ('X4', 'pp', COH, 43, 'A **positive** ledger', 's'),
    ('X4', 'pp', COH, 45, 'positive ledger', 's'),
    ('X4', 'pp', RES, 91, 'ledger-positivity', 's'),
    ('X4', 'pp', RES, 91, 'Epstein `Z_Q`', 's'),
    ('X4', 'pp', BAL, 83, 'positive-ledger', 's'),
    ('X4', 'pp', FACES, 26, 'the positive ledger', 's'),
    ('X4', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Schema/ZQ/Mechanism/CoeffSign.lean'), 291, 'theorem cQ_not_nonneg', 's'),
    ('X5', 'pp', WSC, 13, 'a zero off the line (`zq_offline_zero`)', 's'),
    ('X5', 'pp', WSC, 13, 'the failure of Weil positivity on classK', 's'),
    ('X5', 'pp', WSC, 104, 'From that zero: Weil positivity on classK fails', 's'),
    ('X5', 'pp', WSC, 100, 'on the main branch of SIDE-explicit-formula at v0.41', 's'),
    ('X5', 'pp', WSC, 92, 'At the two onset windows', 's'),
    ('X5', 'pp', WSC, 92, 'the Weil form was read twice', 's'),
    ('X5', 'pp', WSC, 297, 'out to a = 400: DOES NOT SEE IT', 's'),
    ('X5', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Window/ArithNeg.lean'), 31, 'theorem controlFailureExists', 's'),
    ('X6', 'pp', RCC, 281, 'approximately 25 sample points per R-curve', 's'),
    ('X6', 'pp', RCC, 285, 'approximately 25,000 across 30 R-curves', 's'),
    ('X6', 'pp', RCC, 291, '| 25,000 | 0 |', 's'),
    ('X6', 'pp', RCC, 292, '| 25,000 | 0 |', 's'),
    ('X6', 'pp', RCC, 293, '| 25,000 | 0 |', 's'),
    ('X6', 'pp', RCC, 295, 'Zero exceptions across 25,000 sample points', 's'),
    ('X6', 'pp', OT, 19515, 'A FACT ITEM FOR THE NEXT EDITIONS OF phase1.5/rcurve/R_CURVE_CRITERION.md', 's'),
    ('X6', 'o', 'W-ORD-RCURVE-RERUN', None, 'OPEN', 'o'),
    ('X7', 'pp', CASE, 546, '879 L-functions tested, p < 10^{−1000}', 's'),
    ('X7', 'pp', CONV, 11672, '| **Real L-functions** | 100 |', 's'),
    ('X7', 'pp', CONV, 11691, 'r = +0.3385, p = 0.0007', 's'),
    ('X7', 'pp', CONV, 11692, 'Goldilocks (n=56):', 's'),
    ('X7', 'pp', CONV, 11692, 'r = +0.4183, p = 0.0012', 's'),
    ('X7', 'pp', CONV, 11673, '| **Synthetic control** | 879 |', 's'),
    ('X7', 'pp', CONV, 11697, '(n=879):', 's'),
    ('X7', 'pp', CONV, 11697, 'r = -0.2127, p < 10', 's'),
    ('r', 'pp', RCC, 191, r'an off-line zero at $\rho^* = 1/2 + \varepsilon + i\gamma^*$', 's'),
    ('r', 'pp', RCC, 191, r'at $s = 1/2 + \delta + it$', 's'),
    ('r', 'pp', RCC, 193, r'P(\delta, \varepsilon, \Delta t)', 's'),
    ('r', 'pp', RCC, 195, r'$\delta^2 + \Delta t^2 < \varepsilon^2$', 's'),
    ('r', 'pp', RCC, 195, 'centered at the off-line zero', 's'),
    ('r', 'pp', 'phase1.5/rcurve/P22_CLOSURE.md', 59, 'centered at the off-line zero', 's'),
    ('r', 'pp', 'REGISTRY.md', 217, '| 1.5g-3 | P22 SIDE Closure | `phase1.5/rcurve/P22_CLOSURE.md`', 's'),
    ('r', 'pp', 'REGISTRY.md', 217, 'SCOPE-DROPPED (archival)', 's'),
    ('s1', 'pp', FIND, 82, '| RH-11 |', 's'),
    ('s1', 'pp', FIND, 82, 'none discharged', 's'),
    ('s1', 'pp', FIND, 82, 'SIDE-explicit-formula v0.19', 's'),
    ('s1', 'pp', FIND, 135, '| RH-67 |', 's'),
    ('s1', 'pp', FIND, None, 'liCoeff_two_pos', 'x'),
    ('s1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/KeiperFinite.lean'), 28, 'theorem keiperTaylor_holds', 's'),
    ('s1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/KeiperFinite.lean'), 33, 'theorem liCoeff_succ_eq_keiperSum', 's'),
    ('s1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/KeiperIdentities.lean'), 358, 'theorem stieltjesLog_holds', 's'),
    ('s1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/KeiperIdentities.lean'), 197, 'theorem binomialTransform_holds : BinomialTransform', 's'),
    ('s1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/KeiperIdentities.lean'), 295, 'theorem logDerivSplit_holds : LogDerivSplit', 's'),
    ('s1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/KeiperGammaBound.lean'), 428, 'theorem stieltjes_one_lt', 's'),
    ('s1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/KeiperGammaBound.lean'), 438, 'theorem liCoeff_two_pos : 0 < LiWeil.LiCoeff 2 :=', 's'),
    ('s1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Keiper.lean'), 126, 'structure KeiperObligations', 's'),
    ('s1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Keiper.lean'), 130, 'gammaZeta : GammaRZetaValues', 's'),
    ('s1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/KeiperGammaOne.lean'), 149, 'theorem gammaRZetaOne_holds : GammaRZetaOne', 's'),
    ('s2', 'pp', ONEP, 45, '`KeiperSign.liCoeff_one_pos`', 's'),
    ('s2', 'pp', ONEP, None, 'liCoeff_two_pos', 'x'),
    ('s2', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/KeiperGammaBound.lean'), 438, 'theorem liCoeff_two_pos : 0 < LiWeil.LiCoeff 2 :=', 's'),
    ('t1', 'pp', SPIN, 44, '*(iv)* The product formula', 's'),
    ('t2', 'pp', SIMP, 280, 'no mechanism whatsoever produces double zeros', 's'),
    ('t2', 'pp', AZS, 278, 'no mechanism whatsoever produces double zeros', 's'),
    ('t3', 'pp', PATHS, 414, '**Survey verdict:**', 's'),
    ('t3', 'pp', PATHS, 414, 'author-ruled 2026-07-25', 's'),
    ('t3', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Schema/Family.lean'), 213, 'theorem family_theorem', 's'),
    ('t4', 'pp', PATHS, 488, '**no family**', 's'),
    ('t4', 'pp', PATHS, 492, 'one object, with no family', 's'),
    ('t4', 'o', LEFT, None, 'OPEN', 'o'),
    ('t5', 'pp', ONEP, 26, 'An effective form of the criterion', 's'),
    ('t5', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Window/ArithNeg.lean'), 31, 'theorem controlFailureExists', 's'),
    ('ae', 'pp', OT, 16589, '`W-ORD-MECHANISM-TABLE` ENTERED 2026-10-30, b725', 's'),
    ('ae', 'o', 'W-ORD-MECHANISM-TABLE', None, 'OPEN', 'o'),
    ('ae', 'pp', WSC, None, 'Which Structure Confines', 'g'),
    ('aq', 'pp', FIND, 35, '2. **Prime side** — the route would fail on the Epstein configuration', 's'),
    ('aq', 'pp', FIND, 128, '| RH-60 |', 's'),
    ('aq', 'pp', FIND, 128, 'each class’s exclusion compiles as a statement about a real σ alone', 's'),
    ('ar1', 'pp', CONS, 568, 'the entire Langlands program and the Selberg class', 's'),
    ('ar2', 'pp', IB, 188, '**Proposition 3.5 (Epstein witness).**', 's'),
    ('ar2', 'pp', IB, 196, 'Let I be the product-formula interface', 's'),
    ('ar2', 'pp', IB, 196, 'For Z(s), I is *absent*', 's'),
    ('ar3', 'pp', UNIV, 1, '# The Formation Total as a Universal Constant', 's'),
    ('ar3', 'pp', UNIV, 173, '### Q3. The formation total extends to all Selberg class L-functions', 's'),
    ('ar3', 'pp', UNIV, 175, '**Theorem.** For every Hecke character χ of a number field K', 's'),
    ('ar4', 'pp', FOUND, 242, 'currently 40.77% (Conrey 1989', 's'),
    ('ar5', 'pp', TUS, 79, '| Output (ξ entire) |', 's'),
    ('ar5', 'pp', TUS, 187, '§3 n₃ = 2 (entire-function scales)', 's'),
    ('ar5', 'pp', TUS, 187, 'Count compiled', 's'),
    ('head', 'pp', 'ERRATA.md', None, "## E-2026-11-30-2 -- The monograph's paragraph on convexity in σ", 'g'),
]
# ### beside, not gating: where a line carries the account's content in its own words, and the places named by no line
BESIDE = [('X3', 'pp', IB, 425, 'this reduces to Davenport-Heilbronn', 's'), ('X4', 'pp', COH, 33, '**`r_Q ≥ 0`**', 's'),
          ('X7', 'pp', CONV, 11771, '**Goldilocks zone (50 < N < 180):**', 's'), ('t2', 'pp', AZS, 278, 'No mechanism for double zeros is known', 's'),
          ('t2', 'pp', AZS, 421, 'No mechanism produces double zeros (I+D+S)', 's'), ('ar3', 'pp', UNIV, 82, 'For every number field K', 's'),
          ('ar5', 'pp', TUS, 71, 'The channel count is forced: 2 + 3 + 2 + 0 = 7 (unconditional)', 's'),
          ('reg', 'pp', 'REGISTRY.md', None, '`phase2/formation/UNIVERSALITY.md`', 'g'), ('reg', 'pp', 'REGISTRY.md', None, 'ONE_PAGE_PROOF_v2_0.md', 'g'),
          ('reg', 'pp', 'REGISTRY.md', None, 'THE_FINDINGS_AS_THEY_STAND_v0_7.md', 'g'), ('reg', 'pp', 'REGISTRY.md', None, '`phase1.5/method/INVARIANCE_BARRIERS.md`', 'g')]
# ### the items the seat's reads by hand (13:55Z-14:02Z) found left out: (t)(ii), its archival source :278 carrying another claim ("is known");
# ### and (t)(iv), the neighbour it names standing in no roster (the order [G3] left out)
LEFT_OUT_READ = ('t2', 't4')
NOT_FOUND_READ = ('t4',)

# ### THE ITEMS: (key, label, paper(s), source): a text's key, or (entry letter, the start marker, the end marker, the end kept)
XPAPERS = {'X1': [SIMP], 'X2': [SIMP], 'X3': [IB], 'X4': [COH, RES, BAL, FACES], 'X5': [WSC], 'X6': [RCC], 'X7': [CASE]}
ITEMS = [
    ('r', 'entry (r)', [RCC], ('r', 'in these words: "', '" Three further places', False)),
    ('s1', 'entry (s)', [FIND], ('s', 'its row RH-11 (:82)', 'x^2 + 6y^2.', True)),
    ('s2', 'entry (s)', [ONEP], ('s', 'liCoeff_two_pos is an input', 'beside liCoeff_one_pos.', True)),
    ('t1', 'entry (t)', [SPIN], ('t', '(i) day1/Spectral_Inertness.md :44', ' (ii) phase1.5/simplicity', False)),
    ('t2', 'entry (t)', [SIMP], ('t', '(ii) phase1.5/simplicity', ' (iii) phase1.5/proofs', False)),
    ('t3', 'entry (t)', [PATHS], ('t', '(iii) phase1.5/proofs', ' (iv) The same file', False)),
    ('t4', 'entry (t)', [PATHS], ('t', '(iv) The same file', ' (v) day1/ONE_PAGE', False)),
    ('t5', 'entry (t)', [ONEP], ('t', '(v) day1/ONE_PAGE', 'cluster\'s source record.', True)),
    ('ae', 'entry (ae)', [WSC], ('ae', 'W-ORD-MECHANISM-TABLE: the table stands', 'by the author\'s own fetch', True)),
    ('aq', 'entry (aq)', [FIND], ('aq', 'its second test is worded', 'which the control lacks).', True)),
    ('ar1', 'entry (ar)', [CONS], ('ar', 'Conservation of Spectra :568', ' Invariance Barriers in Analytic', False)),
    ('ar2', 'entry (ar)', [IB], ('ar', 'Invariance Barriers in Analytic Number Theory, Proposition 3.5', ' The Formation Total', False)),
    ('ar3', 'entry (ar)', [UNIV], ('ar', 'The Formation Total as a Universal Constant:', ' Foundations of the SIDE', False)),
    ('ar4', 'entry (ar)', [FOUND], ('ar', 'Foundations of the SIDE Programme: the figure of (ak)(1).', 'the figure of (ak)(1).', True)),
    ('ar5', 'entry (ar)', [TUS], ('ar', 'The Unconditional Surround: its standing', 'set beside the monograph\'s.', True)),
]
HEAD = ('''**Dated head, %s, b773, `(R383)`(5) [G4]: the fact items** (relay data/b773_texts.txt and data/b773_entries.txt), appended at the '''
        '''end of the file (its last line :%d), so that no line before them moves: the texts [X1] to [X7], each whole beneath the name of '''
        '''the paper its heading gives; and the fact items of entries (r), (s), (t), (ae), (aq) and (ar), each in the entry's own words '''
        '''beneath the name of its paper by its file, one for each paper. No paper is edited, and the wording is put to the author at each '''
        '''edition. An entry cited by its letter stands in relay data/b773_entries.txt; the text [E7] is ERRATA E-2026-11-30-2. An item '''
        '''whose named lines differ is left out, and one whose place is not found passes to the act after, each printed in relay '''
        '''data/b773_fact_items_read.txt.''')


def entry_text(eb, letter):
    lines = eb.decode('utf-8').split(NL)
    hits = [l for l in lines if l.startswith('(%s) ' % letter)]
    return hits[0] if len(hits) == 1 else None


def take(eb, spec):
    """the entry's words between the markers, and whether each marker stands once in the entry."""
    letter, a, b, keep = spec
    t = entry_text(eb, letter)
    if t is None:
        return None, False
    once = t.count(a) == 1 and t.count(b) >= 1
    i = t.find(a)
    j = t.find(b, i + (0 if keep else len(a)))
    if i < 0 or j < 0:
        return None, False
    if keep:
        start = i
        if a.endswith('"'):
            start = i + len(a)
        return t[start:j + len(b)].strip(), once and t.count(b, i) >= 1
    start = i + len(a) if a.endswith('"') else i
    return t[start:j].strip(), once


def prefix(papers, label):
    ps = papers[0] if len(papers) == 1 else ', '.join(papers[:-1]) + ' and ' + papers[-1]
    return 'A FACT ITEM FOR THE NEXT EDITION%s OF %s, entered at b773 under `(R383)`(5), %s: ' % ('' if len(papers) == 1 else 'S', ps, label)


def read(src, roster, item, where, path, ln, anchor, kind):
    if kind == 'o':
        o = roster.get(path)
        return ('AGREES', 'in the roster, %s' % o['status'], None) if o and o['status'] == anchor else \
            (('NOT FOUND', 'in no roster at HEAD (an order not entered)', None) if not o else ('NOT AS NAMED', 'status %s' % o['status'], None))
    return O3.read_one(src, item, where, path, ln, anchor, kind)


def g4(mode):
    from standing import orders as O
    with open(ENTRIES, 'rb') as f:
        eb = f.read()
    TX = E.texts()
    day = E.today()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    chain = list(K.PP_CHAIN)
    base_o = E.at_head(OT)
    src = E.source()
    ob = dict(O.read(base_o.split(NL)))
    rows = []
    for item, where, path, ln, anchor, kind in ROWS:
        v, how, line = read(src, ob, item, where, path, ln, anchor, kind)
        p = ('%s@%s:%s' % path) if where == 'k' else (('roster ' + path) if where == 'o' else path)
        rows.append(dict(item=item, where=where, path=p, line=ln, anchor=anchor, kind=kind, verdict=v, how=how, line_text=line))
    beside = []
    for item, where, path, ln, anchor, kind in BESIDE:
        v, how, _l = read(src, ob, item, where, path, ln, anchor, kind)
        beside.append(dict(item=item, path=path, line=ln, anchor=anchor, verdict=v, how=how))
    # ### the lines
    LN, takes = [], []
    for k in ('X1', 'X2', 'X3', 'X4', 'X5', 'X6', 'X7'):
        body = TX[k][2]
        takes.append((k, 'the text [%s], :%d to :%d of the texts bank, one line' % (k, TX[k][0], TX[k][1]), NL not in body and bool(body)))
        LN.append((k, 'text [%s]' % k, XPAPERS[k], prefix(XPAPERS[k], 'the text [%s]' % k) + body))
    for key, label, papers, spec in ITEMS:
        words, once = take(eb, spec)
        takes.append((key, '%s, from "%s" to "%s"' % (label, spec[1][:40], spec[2][:40]), bool(words) and once))
        LN.append((key, label, papers, prefix(papers, label) + (words or '')))
    left = sorted(set(r['item'] for r in rows if r['verdict'] != 'AGREES' and r['item'] != 'head'))
    notfound = sorted(set(r['item'] for r in rows if r['verdict'] == 'NOT FOUND' and r['item'] != 'head'))
    head_ok = all(r['verdict'] == 'AGREES' for r in rows if r['item'] == 'head')
    keep = [x for x in LN if x[0] not in left]
    head = HEAD % (day, len(base_o.split(NL)) - 1)
    app = [head] + [x[3] for x in keep]
    new_o = base_o + NL + (NL + NL).join(app) + NL
    text = NL.join(app)
    oa = dict(O.read(new_o.split(NL)))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    # ### the planted controls
    p_row = O3.read_one(src, 'P', 'pp', RCC, 195, 'centered on the critical line', 's')[0]
    p_o1 = read(src, ob, 'P', 'o', 'W-ORD-RCURVE-RERUN', None, 'OPEN', 'o')[0]
    p_o2 = read(src, ob, 'P', 'o', 'W-ORD-NO-SUCH-ORDER-PLANTED', None, 'OPEN', 'o')[0]
    p_left = [x for x in LN if x[0] == 't4']
    p_k = dict(O.read((base_o + NL + p_left[0][3] + NL).split(NL))) if p_left else {}
    I = E.ids()
    idn = E.idcount(text, I)
    scr, wr = E.screened(text)
    ticks = [k + 1 for k, l in enumerate(app) if l.count('`') % 2]
    once = all(base_o.count(x) == 0 and new_o.count(x) == 1 for x in app)
    ctl = [('the entries at their step-zero bytes (sha256 %s) and the texts bank read by tools/b773_errata.py`s own check' % ENTRIES_SHA,
            E.sha(eb)[:16] == ENTRIES_SHA and b'\r' not in eb and len(TX) == 24),
           ('the papers` HEAD %s, [G3]`s commit %s the last of the worklist`s PP_CHAIN (%s) (N3: [G3] committed before [G4])' % (
               pp_head[:8], PP_BEFORE, chain[-1][1] if chain else 'none'), pp_head.startswith(PP_BEFORE) and bool(chain) and chain[-1][1] == PP_BEFORE),
           ('each item`s words taken once: %s' % '; '.join('%s %s' % (k, 'ONCE' if ok else 'NOT ONCE') for k, _w, ok in takes),
            all(ok for _k, _w, ok in takes)),
           ('the head`s identification read: [E7] is ERRATA E-2026-11-30-2 (%s)' % ('AGREES' if head_ok else 'NOT AS NAMED'), head_ok),
           ('THE ITEMS LEFT OUT (a named line differing or not found): %s, the set the seat`s reads by hand found (%s)' % (
               left or 'none', ', '.join(LEFT_OUT_READ)), tuple(left) == LEFT_OUT_READ),
           ('THE ITEMS NOT FOUND, PASSING TO THE ACT AFTER: %s, the set read by hand (%s)' % (notfound or 'none', ', '.join(NOT_FOUND_READ)),
            tuple(notfound) == NOT_FOUND_READ),
           ('PLANTED: the R-Curve Criterion`s :195 read for a centre it does not name reads NOT AS NAMED (%s)' % p_row, p_row == 'NOT AS NAMED'),
           ('PLANTED: the roster read for an order [G3] entered reads AGREES (%s), for an order no line names NOT FOUND (%s)' % (p_o1, p_o2),
            p_o1 == 'AGREES' and p_o2 == 'NOT FOUND'),
           ('PLANTED: the line of (t)(iv), appended alone, would enter the order [G3] left out by first mention (%s)' % (
               'ENTERED' if LEFT in p_k else 'NOT ENTERED'), LEFT in p_k),
           ('the order [G3] left out named in no appended line (%d)' % text.count(LEFT), text.count(LEFT) == 0),
           ('each appended line entered one time, absent at HEAD', once),
           ('no field left in the appended text (%s)' % (sorted(set(E.FIELD.findall(text))) or 'none'), not E.FIELD.findall(text)),
           ('each appended line`s backticks paired (lines odd: %s)' % (ticks or 'none'), not ticks),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (no line moves)', new_o.startswith(base_o)),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %d (%s)' % (
               len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
               len(moved), ', '.join(moved) or 'none'), not moved and set(oa) == set(ob)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ')]
    ok = all(o for _w, o in ctl)
    P = ['', '## [G4] THE FACT ITEMS, READ %s by tools/b773_facts.py g4; the papers` repository at HEAD %s; the texts [X1] to [X7] from '
         'data/b773_texts.txt and the entries` items from data/b773_entries.txt, each in its own words' % (E.utc(), pp_head[:8]),
         '### kinds: s a phrase of the line; g a phrase anywhere in the file; x a phrase absent from the file; o an order in the roster at '
         'HEAD with the status named. THE STANDARD READ: a line agrees where it carries the account`s content, in its own words or in a '
         'table`s cells, each such line printed beside; a line that carries other content differs', '', '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ROWS: item | file | line | kind | the anchor | verdict, how']
    for r in rows:
        P.append('  [%s] | %s | %s | %s | "%s" | %s, %s' % (r['item'], r['path'], ':%d' % r['line'] if r['line'] else '-', r['kind'],
                                                         r['anchor'], r['verdict'], r['how']))
        if r['line_text'] is not None:
            n, _w = E.screened(r['line_text'])
            P.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if n else r['line_text'][:300]))
    P += ['', '## BESIDE, NOT GATING: the lines that carry an account`s content in their own words, and the papers` REGISTRY rows (item | '
          'file | line | the anchor | verdict)']
    P += ['  [%s] | %s | %s | "%s" | %s' % (b['item'], b['path'], ':%d' % b['line'] if b['line'] else '-', b['anchor'], b['verdict'])
          for b in beside]
    P += ['', '## THE ITEMS LEFT OUT, NOT AS NAMED ((R383)(5)): %s' % ('; '.join(
        '[%s] %s: its named lines %s' % (x[0], x[1], ', '.join('%s %s' % (r['path'], ':%d' % r['line'] if r['line'] else '')
                                                               for r in rows if r['item'] == x[0] and r['verdict'] == 'NOT AS NAMED'))
        for x in LN if x[0] in left and x[0] not in notfound) or 'none'),
          '   (entry (t)(ii) names phase1.5/simplicity/ALL_ZEROS_SIMPLE.md :278 as the archival source of the sentence "no mechanism '
          'whatsoever produces double zeros"; :278 is a table row that reads "No mechanism for double zeros is known", the weaker claim '
          'the item itself offers in the struck sentence`s place; the same file`s :421 reads "No mechanism produces double zeros (I+D+S)". '
          'No line is substituted: the item is left out, and the place is put to the author with the closing.)' if 't2' in left else None,
          '## THE ITEMS NOT FOUND, PASSING TO THE ACT AFTER: %s' % ('; '.join(
              '[%s] %s: %s' % (x[0], x[1], ', '.join('%s %s' % (r['path'], r['how']) for r in rows if r['item'] == x[0] and r['verdict'] == 'NOT FOUND'))
              for x in LN if x[0] in notfound) or 'none'),
          '   (entry (t)(iv) reads that its item "sits beside W-ORD-ANNEX-D-SINGLE-ZERO of entry (k)", an order [G3] left out NOT AS NAMED and '
          'no roster holds; its lines :488 and :492 agree, and the item written whole would enter that order by its first mention. It passes '
          'to the act after with that order.)' if 't4' in notfound else None,
          '## THE READINGS IN THEIR OWN WORDS: [X3] Invariance Barriers :425 gives the control`s off-line zeros as known and reducing to the '
          'result of Davenport and Heilbronn, not yet in Mathlib, where :410 and :509 say "a stipulated datum"; [X4] The Coherence Invariant '
          ':33 is the control`s row of the table whose column :29 heads "ledger", its cell `r_Q ≥ 0`, and The Residue of RH :91 says '
          '"ledger-positivity", The Coherence Invariant :43 "A **positive** ledger", Balance and Positivity :83 "positive-ledger"; [X7] the '
          'table of :11664 to :11700 names the 56 "Goldilocks", the zone that :11771 defines as 50 < N < 180; entry (s)`s "three are '
          'compiled" read as binomialTransform_holds, logDerivSplit_holds and stieltjesLog_holds, and "at its lowest index" as '
          'gammaRZetaOne_holds (KeiperGammaOne.lean :149); entry (ar) names no line: its places found by search, Invariance Barriers '
          ':188 and :196, the Formation Total :173 and :175, Foundations :242, the Surround :79 and :187']
    P = [p for p in P if p is not None]
    nag =sum(1 for r in rows if r['verdict'] == 'AGREES')
    P += ['', '### ### **[G4] THE NAMED LINES: READ %d ; AGREE %d ; NOT AS NAMED %d ; NOT FOUND %d ; ITEMS %d, ENTERED %d, LEFT OUT %d, NOT '
          'FOUND %d ; THE ORDERS %d, OPEN %d, MOVED %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              len(rows), nag, sum(1 for r in rows if r['verdict'] == 'NOT AS NAMED'), sum(1 for r in rows if r['verdict'] == 'NOT FOUND'),
              len(LN), len(keep), len(left) - len(notfound), len(notfound), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
              len(moved), sum(1 for _w, o in ctl if o), len(ctl), ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE APPENDED TEXT (OPEN_TRAILS)')
    for x in app:
        print('    ' + x)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED')
    for p in (GBANK, GJSON):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    fb = open(FBANK, encoding='utf-8').read()
    fj = json.load(open(FJSON, encoding='utf-8'))
    if '## [G4] ' in fb or 'G4' in fj.get('groups', {}):
        E.die('THE READ BANK HOLDS A [G4] SECTION ALREADY')
    sect = NL.join(P) + NL
    if E.idcount(sect, I) or E.screened(sect)[0]:
        E.die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK`S SECTION')
    E.put(os.path.join(PP, OT), new_o)
    with open(os.path.join(PP, OT), 'rb') as f:
        if f.read().decode('utf-8') != new_o:
            E.die('OPEN_TRAILS.md: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)')
    NLs = new_o.split(NL)
    nb = len(base_o.split(NL)) - 1
    led = []
    for key, t in [('head', head)] + [(x[0], x[3]) for x in keep]:
        at = NLs.index(t, nb) + 1
        led.append(dict(key=key, line=at, sha256=E.sha(t), papers=next((x[2] for x in keep if x[0] == key), None)))
    E.put(FBANK, fb.rstrip(NL) + NL + sect)
    fj.setdefault('groups', {})['G4'] = dict(at=E.utc(), pp_head=pp_head, rows=rows, beside=beside, left_out=left, not_found=notfound,
                                             controls=[[w, o] for w, o in ctl])
    E.put(FJSON, json.dumps(fj, ensure_ascii=False, indent=1) + NL)
    LP = ['%s -- (R383)(5) [G4]: THE FACT ITEMS, EACH BY ITS LINE AND sha256 (%s; the papers` HEAD %s before the write)' % (
        ACT, E.utc(), pp_head[:8]), '', '## key | OPEN_TRAILS line | paper(s) | sha256']
    LP += ['  [%s] | :%d | %s | %s' % (r['key'], r['line'], ', '.join(r['papers']) if r['papers'] else '-', r['sha256'][:16]) for r in led]
    LP += ['', '### ### **[G4]: OPEN_TRAILS %d TO %d LINES ; ITEMS %d, ENTERED %d AND THE HEAD, LEFT OUT %d (%s), NOT FOUND %d (%s) ; THE '
           'ORDERS %d, OPEN %d, MOVED %d ; sha256 %s.**' % (nb, len(NLs) - 1, len(LN), len(keep), len(left) - len(notfound),
                                                          ', '.join(x for x in left if x not in notfound) or 'none', len(notfound),
                                                          ', '.join(notfound) or 'none', len(oa),
                                                          sum(1 for o in oa.values() if o['status'] == 'OPEN'), len(moved),
                                                          E.sha(new_o)[:16])]
    E.put(GBANK, NL.join(LP) + NL)
    E.put(GJSON, json.dumps(dict(act=ACT, group='G4', at=E.utc(), pp_head=pp_head, rows=led, left_out=left, not_found=notfound,
                                 orders=[len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN')], moved=moved,
                                 trail_sha256=E.sha(new_o)), ensure_ascii=False, indent=1) + NL)
    print(NL.join(LP))
    print('written OPEN_TRAILS.md in the papers` repository; the [G4] section of data/b773_fact_items_read.txt and .json; '
          'data/b773_facts_g4.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'g4' and argv[1] in ('dry', 'write'):
        return g4(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
