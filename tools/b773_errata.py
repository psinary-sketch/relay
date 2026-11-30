# -*- coding: utf-8 -*-
"""tools/b773_errata.py -- b773, (R383)(5) [G1]: THE ERRATA ENTERED, EACH AFTER ITS NAMED LINES ARE READ; THEIR FACT ITEMS AT OPEN_TRAILS' END.

Written by the Write tool and committed before its run (N2); its form carried from tools/b769_errata.py (the texts read from their bank
between their marker lines; the lines each text names read at the papers` repository's HEAD before it is filed; outputs/ read for a
deposited copy holding a quoted phrase; ERRATA's entries at the file's end, a blank line before each; the fact items at OPEN_TRAILS' end under
one dated head; each file's bytes at HEAD a prefix of its new bytes; the controls before the write; the ledger banked by line and sha256).

  g1 dry|write    (R383)(5) [G1]: [E6] with [F6]; [E7]; [R2], [R3], [R5] and [R6]; [E8] to [E11] with [F7]; and the rider [D1].
                  THE READ (N4): each line a text names -- in its "Records affected" sentence, its "What the lines say." paragraph, and the
                  kernel statements, registry rows and relay banks it cites -- read at its file and line (the papers at HEAD, the deposited copy
                  under outputs/, a kernel's clone at the tag the text names, the relay at its working tree), with an anchor: a phrase the text
                  quotes (kind q), or a phrase of the line as the seat read it before this tool was written (kind s). A row AGREES where the line
                  holds its anchor exactly, or normalised (case, emphasis marks, quotes and whitespace), or across the line's hard wrap (the line
                  read with its neighbours); else NOT AS NAMED, the line printed through the screens; a file or line not found NOT FOUND. The
                  rider [D1]'s lines are read for the reading they carry (kind r: the size of the derivative growing like the square root of
                  the height), and the lines carrying it listed. BIBLIOGRAPHY's absence of a row ([R3]) read by a search with a positive control.
                  A text whose rows do not all agree holds the write: nothing is written, and the seat reads the rows printed.
                  THE DEPOSIT (in the form of tools/b769_errata.py): every tracked file under outputs/ searched for each phrase [E6] quotes and for
                  the word monoid; [E6]'s two alternatives resolved by it -- the branch "where it finds none" where no file under a DEPOSITED
                  folder holds one, the other branch the seat's to compose and so held.
                  THE WRITE: the ten entries numbered E-<date>-1 on in the order [E6], [E7], [R2], [R3], [R5], [R6], [E8], [E9], [E10], [E11],
                  and [D1] after them, appended at ERRATA's end; at OPEN_TRAILS' end, under one dated head, [F6], one line for each of [E7], [R2],
                  [R3], [R5] and [R6] in the form of [F6] (the papers its Records name, the lines named, the entry by number, the entry's own words
                  of "The correction."; (R383)(5): "naming the entry by its number and each paper its Scope names", each Scope naming its papers
                  as "each paper" or "the paper" of its Records), and [F7]. Both files in one write. Banks: data/b773_fact_items_read.txt and
                  .json (the read, [G1]'s section; later groups append theirs) and data/b773_ledgers_g1.txt and .json (each text by its lines and
                  sha256). Controls before the write, printed, five of them planted to fire.

No PLACE-papers line is printed but the texts this tool composes and a row NOT AS NAMED through the screens; the account and the author's
identifiers are counted, never printed; no git write; nothing fetched.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b773_worklist as K   # noqa: E402

ACT, NL, PP = 'b773', '\n', K.PP
TEXTS, TEXTS_SHA = os.path.join(D, 'b773_texts.txt'), 'e072a64dbfb44a79'   # ### data/b773_stepzero.txt :6
KEYS = ('E6', 'F6', 'E7', 'S1', 'R2', 'R3', 'R5', 'R6', 'D1', 'E8', 'E9', 'E10', 'E11', 'F7', 'M1', 'N1', 'X1', 'X2', 'X3', 'X4', 'X5', 'X6',
        'X7', 'V1')
ERRATA, OT, REG, BIB = 'ERRATA.md', 'OPEN_TRAILS.md', 'REGISTRY.md', 'BIBLIOGRAPHY.md'
FBANK, FJSON = os.path.join(D, 'b773_fact_items_read.txt'), os.path.join(D, 'b773_fact_items_read.json')
LBANK, LJSON = os.path.join(D, 'b773_ledgers_g1.txt'), os.path.join(D, 'b773_ledgers_g1.json')
ORDER = ('E6', 'E7', 'R2', 'R3', 'R5', 'R6', 'E8', 'E9', 'E10', 'E11')
G1_TEXTS = ('E6', 'F6', 'E7', 'R2', 'R3', 'R5', 'R6', 'D1', 'E8', 'E9', 'E10', 'E11', 'F7')

AP, DAP = 'day1/A_Place_to_Stand.md', 'outputs/DEPOSITED-v1.1.2/A_Place_to_Stand.md'
ES = 'phase2/method/THE_EULER_SPECIFICATION.md'
W25, W24, W23 = 'day1/Which_Structure_Confines_v2_5_0.md', 'day1/Which_Structure_Confines_v2_4_0.md', 'day1/Which_Structure_Confines.md'
TIE = 'day1/Third_Identity_Element.md'
TIS, CON = 'phase1.5/deep-structure/TRIVIUM_IDENTITY_SUBSPACE.md', 'phase1.5/deep-structure/CONSTANCE.md'
ARC = 'archive/2026-08-23-trim-backfill/TRIVIUM_The_Third_Identity_Element.md'
PATHS, TUS = 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND.md'
F07, IA, INS = 'phase2/method/THE_FINDINGS_AS_THEY_STAND_v0_7.md', 'phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE.md', 'phase1.5/method/INSTRUMENTS.md'
SRZ, CA = 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS.md', 'phase2/formation/COMPLEX_ANALYSIS.md'
CAS = 'phase1.5/simplicity/CONVERGENT_ARGUMENTS_SIMPLICITY.md'
LOOM = 'archive/2026-08-24-ledger-split/VERIFICATION_LOOM-archive-1-dated-log-through-nineteenth-seam.md'
DIT, CFS = 'phase1.5/simplicity/DERIVATIVE_IMAGINARY_THEOREM.md', 'phase1.5/simplicity/CASE_FOR_SIMPLICITY.md'
FOU, IB = 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md', 'phase1.5/method/INVARIANCE_BARRIERS.md'
EDT, CONV = 'phase2/method/E_DIFFICULTY_THEOREM.md', 'internal/CONVERGENCE.md'
EF46, EF01 = ('SIDE-explicit-formula', 'v0.46'), ('SIDE-explicit-formula', 'v0.1')
FROB, KER = ('SIDE-frobenius', 'v0.1.0'), ('SIDE-kernel', 'v1.8')

# ### the sha256 openings the texts give for the files they read ([R2], [R3], [R5], [R6]), each read at HEAD
DIGESTS = {PATHS: '7f2e182e', TUS: 'fef7032c', IA: '69b41303', SRZ: 'a7e530c3', CA: 'a236aabe', CAS: '9660c062'}

# ### THE ROWS: (text, where, path, line or (first, last), anchor, kind). where: pp (the papers at HEAD), k (a kernel's clone at a tag: path is
# ### (kernel, tag, file)), relay (a relay file's presence). kind: q a phrase the text quotes; s a phrase of the line as the seat read it
# ### (12:49Z-12:57Z, scratch readers through the masks), before this tool was written.
ROWS = [
    ('E6', 'pp', ES, 31, 'arithmetic monoid generating the coefficients', 's'),
    ('E6', 'pp', ES, 289, 'the spec is not STATEABLE of the object', 's'),
    ('E6', 'pp', ES, (404, 406), 'has no generating monoid at all', 'q'),
    ('E6', 'pp', ES, (404, 406), 'a single ideal class is **not closed under multiplication**', 's'),
    ('E6', 'pp', ES, 442, 'are `VACUOUS` at `S1b`', 's'),
    ('E6', 'pp', ES, 444, 'S1b ≡ S4', 's'),
    ('E6', 'pp', ES, 477, 'grade: `S1b` (monoid)', 's'),
    ('E6', 'pp', W25, 234, 'a shard of an object that has a monoid', 'q'),
    ('E6', 'pp', W25, 234, 'HAS NO GENERATING MONOID AT ALL', 's'),
    ('E6', 'pp', W24, 218, 'HAS NO GENERATING MONOID AT ALL', 's'),
    ('E6', 'pp', W23, 196, 'HAS NO GENERATING MONOID AT ALL', 's'),
    ('E6', 'pp', TIE, 267, 'NO generating monoid at all', 's'),
    ('E6', 'pp', REG, 85, '| d1-3 | Which Structure Confines |', 's'),
    ('E6', 'pp', REG, 1257, 'Which Structure Confines stands at v2.5.0', 's'),
    ('E6', 'pp', REG, 88, '| d1-6 | Third Identity Element |', 's'),
    ('E6', 'k', EF46 + ('SIDEExplicitFormula/Schema/ZQ/Mechanism/NoEuler.lean',), 99, 'theorem zq_coeff_not_multiplicative', 's'),
    ('E7', 'pp', AP, 317, 'at all zeros and extrema on the critical line', 'q'),
    ('E7', 'pp', AP, 319, 'convex', 'q'),
    ('E7', 'pp', TIS, 494, 'Proposition 8.19 (Interleaving)', 's'),
    ('E7', 'pp', TIS, 496, 'Between consecutive extrema', 's'),
    ('E7', 'pp', TIS, 498, 'Proposition 8.20 (Family Separation on the Critical Line)', 's'),
    ('E7', 'pp', TIS, 516, 'Theorem 8.26 (Local Repulsion)', 's'),
    ('E7', 'pp', TIS, 518, 'At a local maximum of ξ_ℝ between consecutive zeros', 's'),
    ('E7', 'pp', TIS, 528, 'Proposition 8.28 (σ-Convexity)', 's'),
    ('E7', 'pp', TIS, 528, 'C(t*ₖ) > 0 at every extremum', 's'),
    ('E7', 'pp', TIS, 530, 'By Cauchy–Riemann', 's'),
    ('E7', 'pp', TIS, 532, 'Remark 8.28a', 's'),
    ('E7', 'pp', TIS, 583, 'positive at all 109 sample heights', 's'),
    ('E7', 'pp', TIS, 645, 'Global σ-convexity', 's'),
    ('E7', 'pp', TIS, 657, '| Local Repulsion, σ-Convexity | PROVED |', 's'),
    ('E7', 'pp', TIS, 725, '∂²|ξ|²/∂σ² > 0 at all zeros and extrema', 's'),
    ('E7', 'pp', TIS, 843, 'Proved at all zeros and extrema', 's'),
    ('E7', 'pp', CON, 2847, '| σ-Convexity | ∂²|ξ|²/∂σ² > 0 |', 's'),
    ('E7', 'pp', DAP, 310, 'at all zeros and extrema on the critical line', 's'),
    ('E7', 'pp', DAP, 312, 'are proved structural properties', 'q'),
    ('E7', 'pp', ARC, 1001, 'Theorem 8.26 (Local Repulsion)', 's'),
    ('E7', 'pp', ARC, 1036, 'Proposition 8.28 (σ-Convexity)', 's'),
    ('E7', 'pp', REG, 83, '| d1-1 | A Place to Stand (monograph) |', 's'),
    ('E7', 'pp', REG, 199, '| 1.5e-5 | The Trivium Identity Subspace', 's'),
    ('E7', 'pp', REG, 195, '`phase1.5/deep-structure/CONSTANCE.md`', 's'),
    ('R2', 'pp', PATHS, 181, 'The methods that *do* close', 'q'),
    ('R2', 'pp', PATHS, 181, 'mechanism exclusion (Routes 1, 3) and the Spinor/Information path', 's'),
    ('R2', 'pp', TUS, 118, '*do* reach closure', 'q'),
    ('R2', 'pp', F07, 128, '| RH-60 |', 's'),
    ('R2', 'pp', F07, 65, '| RH-02 |', 's'),
    ('R2', 'pp', F07, 65, 'ch_iff_rh', 's'),
    ('R2', 'pp', REG, 503, '| 1.5a-5 | Paths to the Critical Line', 's'),
    ('R2', 'pp', REG, 509, '| 1.5a-6 | The Unconditional Surround', 's'),
    ('R2', 'k', EF01 + ('SIDEExplicitFormula/H2Bridge.lean',), 71, 'theorem ch_iff_rh', 's'),
    ('R3', 'pp', IA, 97, 'By Rodgers–Tao, ζ is pinned to the second kind: zero margin excludes any everywhere-mechanism', 'q'),
    ('R3', 'pp', IA, 98, 'must be knife-edge', 'q'),
    ('R3', 'pp', INS, 276, 'THE KNIFE-EDGE CRITERION', 's'),
    ('R3', 'pp', REG, 146, '| 1.5a-7 | Index Arity at the Critical Line', 's'),
    ('R5', 'pp', SRZ, 222, 'Super-Repulsion', 's'),
    ('R5', 'pp', SRZ, 226, 's^2 e^{-\\pi s^2 / 4}', 's'),
    ('R5', 'pp', SRZ, 232, 'GUE prediction', 'q'),
    ('R5', 'pp', SRZ, 234, '0.00% | 0.78%', 's'),
    ('R5', 'pp', SRZ, 235, '0.30% | 2.31%', 's'),
    ('R5', 'pp', SRZ, 236, '3.70% | 8.72%', 's'),
    ('R5', 'pp', SRZ, 238, '999 samples', 's'),
    ('R5', 'pp', SRZ, 240, 'against the GUE prediction', 'q'),
    ('R5', 'pp', SRZ, 240, '12.32', 's'),
    ('R5', 'pp', SRZ, 240, 'CONVERGENT_ARGUMENTS_SIMPLICITY.md', 's'),
    ('R5', 'pp', SRZ, 248, 'super-repulsion', 's'),
    ('R5', 'pp', SRZ, 371, 'exceeds GUE by a factor of 6', 'q'),
    ('R5', 'pp', CA, 117, 'RMT super-repulsion', 'q'),
    ('R5', 'pp', CAS, 7, 'GUE-consistent level repulsion', 's'),
    ('R5', 'pp', CAS, 158, 'level repulsion consistent with GUE statistics', 's'),
    ('R5', 'pp', LOOM, 1816, 'FINDING W-BENCH-1', 's'),
    ('R5', 'pp', LOOM, 1816, 'β_CDF ≈ 3.8', 's'),
    ('R5', 'pp', LOOM, 1816, 'P(s<0.3)=0.014 vs GUE 0.029', 's'),
    ('R5', 'pp', REG, 157, '| 1.5b-6 | Simplicity of Riemann Zeros', 's'),
    ('R5', 'pp', REG, 245, '| p2-7 | Complex Analysis Is Formation', 's'),
    ('R6', 'pp', SRZ, 144, 'rules this out', 'q'),
    ('R6', 'pp', SRZ, 144, 'No conspiracy is possible', 'q'),
    ('R6', 'pp', SRZ, 146, 'all zeros are simple', 's'),
    ('R6', 'k', EF46 + ('SIDEExplicitFormula/SaltCheckSimplicity.lean',), 107, 'theorem allSimple_not_forced', 's'),
    ('R6', 'k', EF46 + ('SIDEExplicitFormula/Doubling.lean',), 73, 'theorem positivity_not_imp_simplicity', 's'),
    ('D1', 'pp', REG, 156, '| 1.5b-5 | The Derivative-Imaginary Theorem', 's'),
    ('D1', 'pp', REG, 153, '| 1.5b-2 | The Case for Simplicity', 's'),
    ('D1', 'pp', ERRATA, 1191, '## E-2026-11-25-3 --', 's'),
    ('E8', 'pp', AP, 198, 'They are the only primes that generate the modular group', 's'),
    ('E8', 'pp', AP, 198, 'whose reciprocals sum to more than 1/2 while remaining less than 1', 's'),
    ('E8', 'pp', AP, 198, '1/p + 1/q > 1/2 with q the next prime', 's'),
    ('E8', 'pp', DAP, 191, 'They are the only primes that generate the modular group', 's'),
    ('E8', 'k', FROB + ('SIDEFrobenius/Indicial.lean',), 95, 'theorem S_squared', 's'),
    ('E8', 'k', FROB + ('SIDEFrobenius/Indicial.lean',), 98, 'theorem ST_cubed', 's'),
    ('E8', 'k', FROB + ('SIDEFrobenius/Indicial.lean',), 65, 'theorem g_two_three', 's'),
    ('E8', 'k', FROB + ('SIDEFrobenius/Indicial.lean',), 68, 'theorem g_two_three_minimal', 's'),
    ('E8', 'relay', 'data/b645_table_monograph.json', 0, '', 's'),
    ('E9', 'pp', AP, 1316, 'proved for function fields (Weil-Deligne)', 'q'),
    ('E9', 'pp', DAP, 1309, 'proved for function fields (Weil-Deligne)', 's'),
    ('E9', 'pp', AP, 1334, 'simplicity is proved for generic curves', 's'),
    ('E9', 'pp', AP, 1512, 'Katz–Sarnak monodromy (generic over a family, not universal)', 's'),
    ('E9', 'pp', PATHS, 480, 'Katz–Sarnak', 's'),
    ('E9', 'pp', PATHS, 480, 'repeated eigenvalues occur', 's'),
    ('E10', 'pp', AP, 1860, '7/7 retroactive tests', 'q'),
    ('E10', 'pp', AP, 1860, 'machine verification is pending', 's'),
    ('E10', 'pp', AP, 1860, 'A ten-step convergence argument is developed in subsequent work', 's'),
    ('E10', 'pp', DAP, 1833, '7/7 retroactive tests', 's'),
    ('E10', 'pp', FOU, 306, 'across solved problems', 'q'),
    ('E10', 'pp', IB, (388, 398), 'five further problems', 'q'),
    ('E10', 'pp', IB, 394, '| Continuum Hypothesis | TYPE III |', 's'),
    ('E10', 'pp', IB, 395, '| Halting Problem | TYPE III |', 's'),
    ('E10', 'pp', IB, 398, '7 of 7 correct', 's'),
    ('E10', 'pp', IB, 398, '**calibration**', 's'),
    ('E10', 'pp', EDT, 55, '## III. Proof of (i) → (ii)', 's'),
    ('E10', 'pp', EDT, 85, '**Step 10.**', 's'),
    ('E10', 'pp', EDT, 145, '## VI. Case Studies', 's'),
    ('E10', 'pp', EDT, 147, '**The Continuum Hypothesis.**', 's'),
    ('E10', 'pp', EDT, 151, '**The Halting Problem.**', 's'),
    ('E10', 'k', KER + ('MetaKernel.lean',), 397, 'six solved; rh is included as the programme', 's'),
    ('E10', 'k', KER + ('MetaKernel.lean',), 399, '| poincare | flt | cfsg | four_color | sphere_packing | catalan | rh', 's'),
    ('E10', 'k', KER + ('MetaKernel.lean',), 408, 'def retroactive_match', 's'),
    ('E10', 'k', KER + ('MetaKernel.lean',), 414, '.catalan        => .approximate', 's'),
    ('E10', 'k', KER + ('Kernel/Cascade/SieveCeiling.lean',), 298, 'theorem e_difficulty', 's'),
    ('E11', 'pp', AP, 40, 'including the independence of the Continuum Hypothesis, which it correctly predicted', 's'),
    ('E11', 'pp', DAP, 25, 'including the independence of the Continuum Hypothesis', 's'),
    ('E11', 'pp', AP, 676, 'predicted', 'q'),
    ('E11', 'pp', AP, 676, 'all scored at maximum', 'q'),
    ('E11', 'pp', AP, 676, 'found no mechanism producing a definite truth value', 's'),
    ('E11', 'pp', DAP, 669, 'all scored at maximum', 's'),
    ('E11', 'pp', AP, 1792, 'the CH independence prediction', 'q'),
    ('E11', 'pp', DAP, 1769, 'CH independence prediction', 's'),
    ('E11', 'pp', AP, 1856, 'TYPE III problems (underdetermined specification) are independent of ZFC', 's'),
    ('E11', 'pp', DAP, 1829, 'are independent of ZFC', 's'),
    ('E11', 'pp', CONV, (4464, 4470), 'Applied 6 criteria → Found only 1 formulation', 's'),
    ('E11', 'pp', CONV, 4467, 'Predicted: Should be independent (TYPE III)', 's'),
    ('E11', 'pp', CONV, 21405, 'validates detector retroactively', 's'),
    ('E11', 'pp', CONV, 22016, '**Prediction 1 (Retroactive):** Continuum Hypothesis independent', 's'),
    ('E11', 'pp', CONV, 50158, 'Independence Detector score 15/18', 's'),
    ('E11', 'pp', CONV, 22130, '16/18 criteria met', 's'),
    ('E11', 'pp', IB, 327, 'the Continuum Hypothesis is such a case', 's'),
    ('E11', 'pp', IB, 449, '**Underdetermined systems.**', 's'),
]
ABSENT = [('R3', BIB, r'(?i)rodgers|7868560', r'Bombieri')]   # ### (text, file, the search that must find no line, its positive control)
# ### [D1]: the lines it names, each read for the reading of E-2026-11-25-3; the matcher printed with its yield
D1_LINES = [(DIT, [14, 26, 99, 105] + list(range(119, 134)) + [188, 196, 216, 220, 271, 296, 299, 321]), (CFS, [65, 161, 166, 482, 581])]
READING = re.compile(r'√γ|\bgrow|GROW')
# ### the fact items composed in [F6]'s form: the papers of each entry's Records, with the lines named there
FACTS = dict(E7=[(AP, [317, 319]), (TIS, [494, 496, 498, 516, 518, 528, 532, 645, 657, 725, 843]), (CON, [2847])],
             R2=[(PATHS, [181]), (TUS, [118])],
             R3=[(IA, [97, 98])],
             R5=[(SRZ, [222, 226, (232, 236), 240, 248, 371]), (CA, [117])],
             R6=[(SRZ, [144])])
E6_NEEDLES = ('has no generating monoid at all', 'a shard of an object that has a monoid', 'monoid')
DEP = 'outputs/DEPOSITED'
ALT = re.compile(r"<where the seat['’]s read of outputs/ finds a deposited copy[^<>]*>", re.I)
NONE_LABEL = 'where it finds none'
FIELD = re.compile(r'<[A-Za-z][^<>\n]*>')
B607 = re.compile(r'^\*Appended (\d{4}-\d{2}-\d{2}) by b607 to ([^,(]+?) \(:(\d+)\)')


def die(w):
    sys.exit('### %s -- NOTHING WRITTEN' % w)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def today():
    return time.strftime('%Y-%m-%d', time.gmtime())


def git(repo, *a, raw=False):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout if raw else r.stdout.decode('utf-8', 'replace')


def show(repo, rev, path):
    r = subprocess.run(['git', '-C', repo, 'show', '%s:%s' % (rev, path)], capture_output=True)
    return r.stdout.decode('utf-8', 'replace').replace('\r', '').split(NL) if r.returncode == 0 else None


def and_list(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]


def norm(s):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('*', '').replace('`', '')
    return re.sub(r'\s+', ' ', s).strip().lower()


def put(path, text):
    with open(path + '.tmp', 'wb') as f:
        f.write(text.encode('utf-8'))
    os.replace(path + '.tmp', path)


def texts():
    with open(TEXTS, 'rb') as f:
        b = f.read()
    if sha(b)[:16] != TEXTS_SHA or b'\r' in b:
        die('THE TEXTS BANK IS NOT ITS STEP-ZERO BYTES (sha256 %s)' % sha(b)[:16])
    L = b.decode('utf-8').split(NL)
    out = {}
    for i, l in enumerate(L):
        m = re.match(r'^---- \[([A-Z]+\d*)\] ', l)
        if m:
            k = m.group(1)
            if k in out:
                die('THE TEXT [%s] MARKED TWICE' % k)
            j = L.index('---- end [%s]' % k, i)
            body = L[i + 1:j]
            while body and not body[0].strip():
                body.pop(0)
            while body and not body[-1].strip():
                body.pop()
            out[k] = (i + 1, j + 1, NL.join(body))
    if tuple(k for k in KEYS if k in out) != KEYS or len(out) != len(KEYS):
        die('THE TEXTS BANK HOLDS %d MARKED TEXTS, NOT THE RULING`S 24' % len(out))
    return out


# ================================================================================ THE READ
def fmt_line(x):
    return ':%d to :%d' % x if isinstance(x, tuple) else ':%d' % x


def read_row(src, where, path, ln, anchor, kind):
    """(verdict, how, the line's text where NOT AS NAMED)."""
    if where == 'relay':
        return ('AGREES', 'the relay file present', None) if os.path.isfile(os.path.join(RELAY, path)) else ('NOT FOUND', 'the relay file absent', None)
    L = src(where, path)
    if L is None:
        return 'NOT FOUND', 'the file absent at its revision', None
    a, b = ln if isinstance(ln, tuple) else (ln, ln)
    if not (1 <= a <= b <= len(L)):
        return 'NOT FOUND', 'the line beyond the file (%d lines)' % len(L), None
    t = ' '.join(L[a - 1:b])
    if anchor in t:
        return 'AGREES', 'exactly', None
    if norm(anchor) in norm(t):
        return 'AGREES', 'normalised (case, emphasis, quotes, whitespace)', None
    w = ' '.join(L[max(0, a - 2):min(len(L), b + 1)])
    if norm(anchor) in norm(w):
        return 'AGREES', 'across the line`s hard wrap (read with its neighbours)', None
    return 'NOT AS NAMED', 'the anchor not in the line', t


def source():
    cache = {}

    def src(where, path):
        key = (where, path)
        if key not in cache:
            if where == 'pp':
                cache[key] = show(PP, 'HEAD', path)
            else:
                kern, tag, f = path
                cache[key] = show('D:/' + kern, tag, f)
        return cache[key]
    return src


def outputs():
    files = sorted(x for x in git(PP, 'ls-files', 'outputs').split(NL) if x)
    return files, dict((rel, show(PP, 'HEAD', rel) or []) for rel in files)


def deposit_read(files, FL):
    hits = {}
    for nd in E6_NEEDLES:
        for rel in files:
            h = [i + 1 for i, l in enumerate(FL[rel]) if norm(nd) in norm(l)]
            if h:
                hits.setdefault(nd, {})[rel] = h
    dep = dict((nd, dict((r, h) for r, h in v.items() if r.startswith(DEP))) for nd, v in hits.items())
    found = any(dep.get(nd) for nd in E6_NEEDLES[:2])
    return hits, dep, found


def d1_read(src):
    out = []
    for path, lns in D1_LINES:
        L = src('pp', path)
        for n in lns:
            t = L[n - 1] if L and 1 <= n <= len(L) else None
            out.append((path, n, None if t is None else bool(READING.search(t)), None if t is None else not t.strip()))
    return out


def b607_read(base_e):
    L = base_e.split(NL)
    rows = [(i + 1, m.group(1), m.group(2), int(m.group(3))) for i, l in enumerate(L) for m in [B607.match(l)] if m]
    first = rows[0][0] if rows else None
    log = git(PP, 'log', '--format=%h', '-S', 'by b607 to', '--', ERRATA).split()
    c = log[-1] if log else None
    end = None
    if c:
        Lc = show(PP, c, ERRATA) or []
        end = len(Lc) - (1 if Lc and Lc[-1] == '' else 0)
    return rows, c, end, first


# ================================================================================ THE COMPOSITION
def resolve_head(line, found):
    m = ALT.search(line)
    if not m:
        return None, 'the heading`s alternative not found'
    branches = m.group(0)[1:-1].split(' | ')
    pick = [b.split(': ', 1)[1] for b in branches if b.split(': ', 1)[0].strip().lower() == NONE_LABEL]
    if found:
        return None, 'a deposited copy holds a phrase of [E6]: its heading`s found branch is the seat`s to compose'
    if len(pick) != 1:
        return None, 'the branch "%s" not one' % NONE_LABEL
    return line.replace(m.group(0), pick[0], 1), None


def resolve_filed(body, found):
    m = ALT.search(body)
    if not m:
        return None, 'the Filed paragraph`s alternative not found'
    parts = m.group(0)[1:-1].split('; ' + NONE_LABEL + ': ')
    if found or len(parts) != 2:
        return None, 'the Filed paragraph`s alternative not resolved'
    return body.replace(m.group(0), parts[1], 1), None


def correction(entry):
    c = [l for l in entry.split(NL) if l.startswith('**The correction.** ')]
    return c[0][len('**The correction.** '):] if len(c) == 1 else None


def place_list(lns):
    return and_list([fmt_line(x) for x in lns])


def fact_line(e, num, entry):
    recs = FACTS[e]
    corr = correction(entry)
    if corr is None:
        return None
    papers = [p for p, _l in recs]
    at = and_list(['%s %s' % (p, place_list(lns)) for p, lns in recs])
    return ('A FACT ITEM FOR THE NEXT EDITION%s OF %s, entered at b773 under `(R383)`(5): the lines at %s take the correction of ERRATA E-%s, '
            'in its own words: %s' % ('S' if len(papers) > 1 else '', and_list(papers), at, num, corr))


def compose(X, date, base_e, base_o, found):
    TP = dict((k, X[k][2]) for k in X)
    nums, E, why = {}, {}, {}
    for n, e in enumerate(ORDER, 1):
        nums[e] = '%s-%d' % (date, n)
        t = TP[e]
        if e == 'E6':
            L = t.split(NL)
            h, w1 = resolve_head(L[0], found)
            body, w2 = resolve_filed(NL.join(L[1:]), found)
            if h is None or body is None:
                why[e] = w1 or w2
                continue
            t = h + NL + body
        E[e] = t.replace('<DATE>', date).replace('<date>', date).replace('<n>', str(n))
    if why:
        return dict(why=why)
    F6 = TP['F6'].replace('<DATE>', date).replace('<n>', '1')
    facts = dict((e, fact_line(e, nums[e], E[e])) for e in FACTS)
    n_ot = len(base_o.split(NL)) - 1
    head = ('**Dated head, %s, b773, `(R383)`(5) [G1]: the fact items of the errata filed at this act** (relay data/b773_texts.txt), appended '
            'at the end of the file (its last line :%d), so that no line before them moves: [F6], the fact item of E-%s ([E6]); one line each '
            'in the form of [F6] for E-%s to E-%s ([E7], [R2], [R3], [R5] and [R6]), each naming its entry by number and the papers of its '
            'Records, with the entry\'s correction in its own words; and [F7], the fact item of E-%s to E-%s ([E8] to [E11]). The rider [D1] '
            'to E-2026-11-25-3 stands at ERRATA\'s end after E-%s.' % (
                date, n_ot, nums['E6'], nums['E7'], nums['R6'], nums['E8'], nums['E11'], nums['E11']))
    paras = [head, F6] + [facts[e] for e in ('E7', 'R2', 'R3', 'R5', 'R6')] + [TP['F7']]
    ents = [E[e] for e in ORDER] + [TP['D1']]
    er = (NL + NL).join(ents)
    ot = (NL + NL).join(paras)
    return dict(TP=TP, nums=nums, E=E, F6=F6, facts=facts, head=head, paras=paras, ents=ents, er=er, ot=ot, why={},
                new_e=base_e + NL + er + NL, new_o=base_o + NL + ot + NL, n_ot=n_ot, n_er=len(base_e.split(NL)) - 1)


def pattern(tpl):
    pat = re.escape(tpl)
    for ph in sorted(set(FIELD.findall(tpl)), key=len, reverse=True):
        pat = pat.replace(re.escape(ph), '(.+?)')
    return pat


def at_head(path):
    b = git(PP, 'show', 'HEAD:' + path, raw=True)
    with open(os.path.join(PP, *path.split('/')), 'rb') as f:
        w = f.read()
    if not b or b != w:
        die('%s: ITS WORKING FILE IS NOT ITS BYTES AT HEAD (%d, %d bytes)' % (path, len(b), len(w)))
    if b'\r' in b or not b.endswith(b'\n'):
        die('%s: CARRIAGE RETURNS OR NO FINAL LINE END' % path)
    return b.decode('utf-8')


def ids():
    import b773_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def idcount(text, I):
    low = text.lower()
    return sum(low.count(x.lower()) for x in I) + low.count('github.com/')


def screened(text):
    import card as C
    sc = C.screens()
    fl = C.screen_lines(text.split(NL), sc)
    return sum(len(v) for v in fl.values()), sc['word_read']


# ================================================================================ THE ROUTE
def g1(mode):
    from standing import orders as O
    X = texts()
    date = today()
    pp_head = git(PP, 'rev-parse', 'HEAD').strip()
    pre = json.load(open(os.path.join(D, 'act_current.json'), encoding='utf-8'))['pre_pp']
    origin = git(PP, 'rev-parse', 'origin/main').strip()
    base_e, base_o = at_head(ERRATA), at_head(OT)
    src = source()
    rows = []
    for t, where, path, ln, anchor, kind in ROWS:
        v, how, line = read_row(src, where, path, ln, anchor, kind)
        rows.append(dict(text=t, where=where, path='%s@%s:%s' % path if where == 'k' else path, line=ln, anchor=anchor, kind=kind,
                         verdict=v, how=how, line_text=line))
    absent = []
    for t, path, rx, ctl in ABSENT:
        L = src('pp', path) or []
        absent.append(dict(text=t, path=path, search=rx, hits=[i + 1 for i, l in enumerate(L) if re.search(rx, l)],
                           control=ctl, control_hits=len([l for l in L if re.search(ctl, l)])))
    digests = dict((p, (sha(git(PP, 'show', 'HEAD:' + p, raw=True))[:8], d)) for p, d in DIGESTS.items())
    files, FL = outputs()
    hits, dep, found = deposit_read(files, FL)
    d1 = d1_read(src)
    b607, b607_commit, b607_end, b607_first = b607_read(base_e)
    C = compose(X, date, base_e, base_o, found)
    # ### the planted controls
    p_row = read_row(src, 'pp', SRZ, 371, 'exceeds GUE by a factor of 7', 'q')
    p_nf = read_row(src, 'pp', 'phase1.5/simplicity/NO_SUCH_PAPER.md', 1, 'x', 's')
    FLp = dict(FL)
    plant = DEP + '-PLANTED/Which_Structure_Confines.md'
    FLp[plant] = src('pp', W25) or []
    _h, _d, p_found = deposit_read(files + [plant], FLp)
    Cp = compose(X, date, base_e, base_o, p_found)
    p_d1 = bool(READING.search(((src('pp', DIT) or [''] * 30)[25]).replace('√γ', 'the height').replace('grow', 'stay').replace('GROW', 'STAY')))
    ctl = [('the texts bank at its step-zero bytes (sha256 %s), 24 texts each marked once' % TEXTS_SHA, True),
           ('the papers` HEAD %s the act`s start %s and origin/main %s (N3: no commit of the act in the papers before [G1])' % (
               pp_head[:8], pre[:8], origin[:8]), pp_head == pre == origin),
           ('the sha256 openings the texts give, each its file at HEAD: %s' % ' '.join('%s %s' % (p.split('/')[-1], a == d) for p, (a, d) in digests.items()),
            all(a == d for a, d in digests.values())),
           ('PLANTED: [R5]`s :371 with its quoted figure changed reads NOT AS NAMED (%s)' % p_row[0], p_row[0] == 'NOT AS NAMED'),
           ('PLANTED: a paper absent from HEAD reads NOT FOUND (%s)' % p_nf[0], p_nf[0] == 'NOT FOUND'),
           ('PLANTED: Which Structure Confines v2.5.0 under %s reads a deposited copy holding [E6]`s phrase, and [E6] held (%s ; %s)' % (
               plant, 'FOUND' if p_found else 'NONE', 'HELD' if Cp.get('why') else 'COMPOSED'), p_found and bool(Cp.get('why'))),
           ('PLANTED: [D1]`s :26 with its reading`s words taken out reads not carrying (%s)' % ('CARRYING' if p_d1 else 'NOT CARRYING'), not p_d1),
           ('the absent row`s search controlled: %s' % ' ; '.join('%s %s finds %d lines, its control %s finds %d' % (
               a['text'], a['path'], len(a['hits']), a['control'], a['control_hits']) for a in absent), all(a['control_hits'] > 0 for a in absent)),
           ('the files under outputs/ read: %d, %d under a DEPOSITED folder' % (len(files), len([f for f in files if f.startswith(DEP)])),
            len(files) > 0 and any(f.startswith(DEP) for f in files))]
    bad = [r for r in rows if r['verdict'] != 'AGREES'] + [a for a in absent if a['hits']]
    if C.get('why'):
        ctl.append(('[E6] composed: %s' % C['why'], False))
    else:
        E, TP = C['E'], C['TP']
        app = C['er'] + NL + C['ot']
        eq = dict((e, bool(re.fullmatch(pattern(TP[e]), E[e], re.S))) for e in ORDER)
        tpl6 = TP['E10']
        planted_word = E['E10'].replace('**Status.** FILED.', '**Status.** FILE.')
        eqp = bool(re.fullmatch(pattern(tpl6), planted_word, re.S))
        left = sorted(set(FIELD.findall(app)))
        ticks = [k + 1 for k, l in enumerate(app.split(NL)) if l.count('`') % 2]
        held_dates = re.findall(r'^## E-%s-\d+' % re.escape(date), base_e, re.M)
        # ### the whole text, not its first 120 characters: the dry run of 13:08:02Z read the fact item of [E7] as standing at HEAD, an
        # ### earlier fact item opening with the same two papers (scratch dbg773.py, 13:08:20Z: the opening twice in the new files, once at HEAD)
        once = dict((k, (C['new_e'] + C['new_o']).count(v) == 1 and v not in base_e + base_o)
                    for k, v in list(E.items()) + [('F6', C['F6']), ('D1', TP['D1']), ('F7', TP['F7'])] + [('fact ' + e, C['facts'][e]) for e in FACTS])
        ob, oa = dict(O.read(base_o.split(NL))), dict(O.read(C['new_o'].split(NL)))
        moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
        I = ids()
        idn = idcount(app, I)
        scr, wr = screened(app)
        ctl += [('each entry the template of its text with the fields filled: %s' % ' '.join('%s %s' % (e, eq[e]) for e in ORDER), all(eq.values())),
                ('PLANTED: [E10] with one literal word changed reads unequal to its template (%s)' % ('EQUAL' if eqp else 'UNEQUAL'), not eqp),
                ('no field left in the appended text (%s)' % (left or 'none'), not left),
                ('each appended line`s backticks paired (lines odd: %s)' % (ticks or 'none'), not ticks),
                ('no entry of %s at HEAD (%d)' % (date, len(held_dates)), not held_dates),
                ('each text and composed line entered one time, absent at HEAD: %d of %d' % (sum(once.values()), len(once)), all(once.values())),
                ('ERRATA`s and OPEN_TRAILS` bytes at HEAD each a prefix of the new bytes (no line moves)',
                 C['new_e'].startswith(base_e) and C['new_o'].startswith(base_o)),
                ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %s' % (
                    len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
                    moved or 'none'), not moved and set(ob) == set(oa)),
                ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
                 idn == 0 and len(I) >= 4),
                ('the card`s screens over the appended text (the folder, a drive path near its name, the [Q] word, a profile path): %d ; the '
                 '[Q] word %s' % (scr, wr), scr == 0 and wr == 'READ')]
    ok = all(o for _w, o in ctl) and not bad
    # ### the bank
    P = ['%s -- (R383)(5): THE NAMED LINES READ BEFORE EACH TEXT IS FILED (N4); NOT AS NAMED AND NOT FOUND PRINTED; ONE SECTION FOR EACH GROUP' % ACT,
         '',
         '## [G1] THE ERRATA, READ %s by tools/b773_errata.py g1; the papers` repository at HEAD %s; the texts from data/b773_texts.txt (sha256 %s)'
         % (utc(), pp_head[:8], TEXTS_SHA),
         '### a row AGREES where its line holds its anchor exactly, normalised (case, emphasis, quotes, whitespace) or across the line`s hard wrap;',
         '### kind q: a phrase the text quotes ; kind s: a phrase of the line as the seat read it through the masks (12:49Z-12:57Z) before this tool',
         '### was written ; a kernel read at its clone and tag, no fetch, no build ; NOT AS NAMED prints the line through the card`s screens.',
         '', '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ROWS: text | file | line | kind | the anchor | verdict, how']
    for r in rows:
        P.append('  [%s] | %s | %s | %s | "%s" | %s, %s' % (r['text'], r['path'], fmt_line(r['line']) if r['line'] else '-', r['kind'], r['anchor'],
                                                         r['verdict'], r['how']))
        if r['line_text'] is not None:
            n, _w = screened(r['line_text'])
            P.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if n else r['line_text'][:400]))
    for a in absent:
        P.append('  [%s] | %s | the search %s | %s | lines found %s ; its control %s finds %d' % (
            a['text'], a['path'], a['search'], 'AGREES, no row stands' if not a['hits'] else 'NOT AS NAMED', a['hits'] or 'none', a['control'],
            a['control_hits']))
    P += ['', '## [D1]: THE LINES IT NAMES, EACH READ FOR THE READING OF E-2026-11-25-3 (the matcher %s; a blank line marked)' % READING.pattern]
    for path in [p for p, _l in D1_LINES]:
        car = [n for p, n, c, _b in d1 if p == path and c]
        no = [('%d%s' % (n, ' blank' if b else '')) for p, n, c, b in d1 if p == path and c is False]
        nf = [n for p, n, c, _b in d1 if p == path and c is None]
        P.append('  %s : CARRYING %d: %s ; NOT CARRYING %d: %s ; NOT FOUND %s' % (
            path, len(car), ', '.join(':%d' % n for n in car), len(no), ', '.join(':' + x for x in no) or 'none', nf or 'none'))
    P += ['', '## THE DEPOSIT FOR [E6]: each tracked file under outputs/ searched for each phrase (normalised); a file under %s deposited' % DEP]
    for nd in E6_NEEDLES:
        P.append('  "%s": %s' % (nd, ' ; '.join('%s %s' % (r, h[:12]) for r, h in sorted(hits.get(nd, {}).items())) or 'no file'))
    P.append('  A DEPOSITED COPY HOLDING A PHRASE [E6] QUOTES: %s -> the heading`s branch "%s"' % ('FOUND' if found else 'NONE', NONE_LABEL if not found else 'found'))
    P += ['', '## [D1]`S PLACE: b607`s appended lines in ERRATA at HEAD (line ; date ; the entry ridden ; its line), and the file at b607`s commit']
    P += ['  :%d ; %s ; %s ; :%d' % r for r in b607] or ['  none']
    P.append('  b607`s lines were appended by %s, where ERRATA ended at :%s: %s. [D1] is appended at the file`s end after the entries of this '
             'group, naming E-2026-11-25-3 (:1191); its text names the entry and not its line, and opens plainly where b607`s lines open in '
             'italics: entered as written.' % (b607_commit, b607_end, 'AT THE FILE`S END THEN' if b607_end and b607 and b607[-1][0] == b607_end else 'NOT AT ITS END'))
    if not C.get('why'):
        P += ['', '## THE TEXTS: entered %d (%s) and composed %d (the fact items of %s), left out 0, not found 0' % (
            len(G1_TEXTS), ', '.join('[%s]' % k for k in G1_TEXTS), len(FACTS), ', '.join('[%s]' % e for e in FACTS))]
    nrows = len(rows) + len(absent)
    nag = sum(1 for r in rows if r['verdict'] == 'AGREES') + sum(1 for a in absent if not a['hits'])
    P += ['', '### ### **[G1] THE NAMED LINES: READ %d ; AGREE %d ; NOT AS NAMED %d ; NOT FOUND %d ; [D1] CARRYING %d OF %d READ ; A DEPOSITED COPY '
          'HOLDING [E6]`S PHRASES: %s ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              nrows, nag, sum(1 for r in rows if r['verdict'] == 'NOT AS NAMED') + sum(1 for a in absent if a['hits']),
              sum(1 for r in rows if r['verdict'] == 'NOT FOUND'), sum(1 for x in d1 if x[2]), len(d1), 'FOUND' if found else 'NONE',
              sum(1 for _w, o in ctl if o), len(ctl), ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    if not C.get('why'):
        print('')
        print('## THE COMPOSED LINES (the dry run prints them; the entries` headings beside)')
        for e in ORDER:
            print('  E-%s [%s] %s' % (C['nums'][e], e, C['E'][e].split(NL)[0][:220]))
        print('  OPEN_TRAILS from :%d:' % (C['n_ot'] + 2))
        for p in C['paras']:
            print('    ' + p)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED OR A ROW NOT AGREEING')
    for p in (FBANK, FJSON, LBANK, LJSON):
        if os.path.exists(p):
            die('%s STANDS ALREADY' % os.path.basename(p))
    bank = NL.join(P) + NL
    I = ids()
    if idcount(bank, I) or screened(bank)[0]:
        die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK')
    put(os.path.join(PP, ERRATA), C['new_e'])
    put(os.path.join(PP, OT), C['new_o'])
    with open(os.path.join(PP, ERRATA), 'rb') as f:
        we = f.read().decode('utf-8')
    with open(os.path.join(PP, OT), 'rb') as f:
        wo = f.read().decode('utf-8')
    if we != C['new_e'] or wo != C['new_o']:
        die('THE WRITTEN FILES ARE NOT THE COMPOSED BYTES (THE PAPERS` FILES WRITTEN; READ THEM)')
    # ### the ledger: each text by its lines in the new file and its sha256
    NE, NO = C['new_e'].split(NL), C['new_o'].split(NL)

    def lines_of(lines, text, start):
        first = text.split(NL)[0]
        i = lines.index(first, start)
        return i + 1, i + len(text.split(NL))
    led = []
    k0 = C['n_er']
    for e, t in [(e, C['E'][e]) for e in ORDER] + [('D1', C['TP']['D1'])]:
        a, b = lines_of(NE, t, k0)
        led.append(dict(key=e, file=ERRATA, number=('E-' + C['nums'][e]) if e in C['nums'] else 'rider to E-2026-11-25-3', first=a, last=b, sha256=sha(t)))
        k0 = b
    k0 = C['n_ot']
    for key, t in zip(['head', 'F6', 'fact E7', 'fact R2', 'fact R3', 'fact R5', 'fact R6', 'F7'], C['paras']):
        a, b = lines_of(NO, t, k0)
        led.append(dict(key=key, file=OT, number='-', first=a, last=b, sha256=sha(t)))
        k0 = b
    LP = ['%s -- (R383)(5) [G1]: THE ERRATA ENTERED AND THEIR FACT ITEMS, EACH BY ITS LINES AND sha256 (%s; the papers` HEAD %s before the write)' % (
        ACT, utc(), pp_head[:8]), '', '## key | file | number | lines | sha256']
    LP += ['  [%s] | %s | %s | :%d to :%d | %s' % (r['key'], r['file'], r['number'], r['first'], r['last'], r['sha256'][:16]) for r in led]
    LP += ['', '### ### **[G1]: ERRATA %d TO %d LINES (ENTRIES %d, THE RIDER 1) ; OPEN_TRAILS %d TO %d LINES (THE HEAD 1, FACT ITEMS %d) ; TEXTS ENTERED '
           '%d, COMPOSED %d, LEFT OUT 0, NOT FOUND 0 ; ERRATA sha256 %s ; OPEN_TRAILS sha256 %s.**' % (
               C['n_er'], len(NE) - 1, len(ORDER), C['n_ot'], len(NO) - 1, len(C['paras']) - 1, len(G1_TEXTS), len(FACTS),
               sha(C['new_e'])[:16], sha(C['new_o'])[:16])]
    put(FBANK, bank)
    put(FJSON, json.dumps(dict(act=ACT, groups=dict(G1=dict(at=utc(), pp_head=pp_head, rows=rows, absent=absent, d1=d1, deposit=dict(
        (nd, v) for nd, v in hits.items()), deposited_found=found, b607=b607, b607_commit=b607_commit, b607_end=b607_end,
        controls=[[w, o] for w, o in ctl]))), ensure_ascii=False, indent=1) + NL)
    put(LBANK, NL.join(LP) + NL)
    put(LJSON, json.dumps(dict(act=ACT, group='G1', at=utc(), pp_head=pp_head, rows=led, errata_sha256=sha(C['new_e']),
                               trail_sha256=sha(C['new_o'])), ensure_ascii=False, indent=1) + NL)
    print(NL.join(LP))
    print('written ERRATA.md and OPEN_TRAILS.md in the papers` repository, data/b773_fact_items_read.txt and .json, data/b773_ledgers_g1.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'g1' and argv[1] in ('dry', 'write'):
        return g1(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
