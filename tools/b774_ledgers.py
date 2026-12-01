# -*- coding: utf-8 -*-
"""tools/b774_ledgers.py -- b774, (R384), N4: THE LEDGER LINES OF THE LEAN ACT OF THE MIDDLE CUT, at OPEN_TRAILS' end in the form
tools/standing/orders.py reads, each named line read first; no paper sentence ((13), the amending word's (4)).

Written by the Write tool and committed before its run (N2); its reads and file handling from tools/b773_errata.py and tools/b773_orders.py
(committed at b773), imported and not copied: a row read at its file and line with its anchor (exact, normalised, or across the line's hard
wrap; else NOT AS NAMED; a file or a line absent NOT FOUND), OPEN_TRAILS' working bytes equal to its bytes at HEAD, the identifiers and the
card's screens over what is appended.

  ledgers dry|write   THE READ: each line an order, a fact item or a sentence names, in the papers' repository at HEAD, at a kernel's tag
                      in its clone (no fetch), or in a relay bank; kinds as tools/b773_orders.py reads them (s a phrase of the line as the
                      seat read it through the masks, 19:03Z-19:04Z; g a phrase anywhere in the file; x a phrase absent from it; p the line
                      a paragraph; f a file present; r a ref at its commit). Any row not agreeing holds the write.
                      THE LINES, from the banks and not typed: (1)(a)'s order in entry (k)'s words with the three lines the seat read;
                      (1)(b)'s two fact items of entry (t), (ii) naming :421 and (iv) beside that order; (1)(k)'s status line beneath
                      W-ORD-MIDDLE-CUT-PAPER-ROWS with (L)(i)'s places and trigger; (L)(h)'s sentences for rows 1 to 5 under that order,
                      their counts from data/b774_middle_cut.txt's feet; (L)(m)'s six rows of W-ORD-ABSENT-DECLARATIONS; Part 6's line
                      under W-ORD-ROUTE-DE-EQUIV; (L)(n)'s line under W-ORD-CEILING-WITNESS-COMPILED-MEMBERS, FINDINGS.md :4225 not edited
                      (N4; data/b774_misses.txt (14)); (5)(e)'s line under W-ORD-T3-GENERAL-STATEMENT, the premise quoted; (8) and (P):
                      W-ORD-PRINT-TARGETS served and standing, each kernel's names beneath one line for that kernel, each name's line
                      as data/b774_axiom_prints.txt holds it, the two cited at their banks; (L)(m)'s dated lines on W-ORD-STATEMENT-FILE
                      and W-ORD-STORMER-CLASH, neither carrying a status word.
                      THE ROSTER: tools/standing/orders.py's read before and after: one order entered OPEN (W-ORD-ANNEX-D-SINGLE-ZERO),
                      three closed (Part 6, (L)(n), (5)(e)), no other status moved.
                      THE WRITE: OPEN_TRAILS.md, a dated head and the lines at its end, a blank line before each; data/b774_ledgers.txt
                      and .json, the read, the controls and each line by its number and sha256. Controls before the write, printed,
                      six of them planted to fire.

No PLACE-papers line is printed but the lines this tool appends and a row NOT AS NAMED through the screens; the identifiers and the account
are counted, never printed; no git write; nothing fetched.
"""
import json
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b774_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402
import b773_orders as O3    # noqa: E402

ACT, NL, PP = 'b774', '\n', K.PP
OT, FIND = 'OPEN_TRAILS.md', 'FINDINGS.md'
MC, AX = 'data/b774_middle_cut.txt', 'data/b774_axiom_prints.txt'
ENTRIES, ROOTBANK = 'data/b773_entries.txt', 'data/b773_act_root.txt'   # the digest read from b773's root bank, never typed (defect (p))
LBANK, LJSON = os.path.join(D, 'b774_ledgers.txt'), os.path.join(D, 'b774_ledgers.json')
AP, SPIN = 'day1/A_Place_to_Stand.md', 'day1/Spectral_Inertness.md'
PATHS, TUS = 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND.md'
SRZ, AZS = 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS.md', 'phase1.5/simplicity/ALL_ZEROS_SIMPLE.md'
RCC = 'phase1.5/rcurve/R_CURVE_CRITERION.md'
EF, KN, LV = 'SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation'
# ### the tags of (L)(j) and (6), cut at Component 3 by tools/push_gated.sh (each capture under data/b774_<kernel>_<branch>_push_out.txt)
TAGS = ((EF, 'v0.47', 'f1bb361f'), (KN, 'v1.9', '4705c562'), (LV, 'v0.15.0', '803b29d6'))
PROFILE = '[propext, Classical.choice, Quot.sound]'

# ### THE ROWS: (key, where, path, line, anchor, kind); where pp, k (path a (kernel, ref, file) triple) or relay
ROWS = [
    ('a1', 'pp', PATHS, 464, '## ANNEX D', 's'),
    ('a1', 'pp', PATHS, 498, 'The family-requirement TYPED', 's'),
    ('a1', 'pp', PATHS, 498, '', 'p'),
    ('a1', 'pp', PATHS, 500, '*Cross-refs:', 's'),
    ('t4', 'pp', PATHS, 488, '**no family**', 's'),
    ('t4', 'pp', PATHS, 492, 'one object, with no family', 's'),
    ('t2', 'pp', SRZ, 280, 'no mechanism whatsoever produces double zeros', 's'),
    ('t2', 'pp', AZS, 421, 'No mechanism produces double zeros (I+D+S)', 's'),
    ('mc', 'pp', OT, 19743, '(j) THE NEXT LEAN ACT is the middle cut', 's'),
    ('mc', 'pp', OT, 19743, 'W-ORD-MIDDLE-CUT-PAPER-ROWS', 's'),
    ('m6', 'pp', OT, 14448, '**`W-ORD-ABSENT-DECLARATIONS`**', 's'),
    ('m6', 'pp', OT, 14448, 'SIMPLICITY_OF_RIEMANN_ZEROS :436 `SIDEDerivative.exactly_c1_derives`', 's'),
    ('m6', 'pp', OT, 14448, 'R_CURVE_CRITERION :354 `SIDEDerivative.no_onLine_double_iff_transversal`', 's'),
    ('m6', 'pp', OT, 14448, 'ADDITIVE_MULTIPLICATIVE_CONSPIRACY :412 `no_conspiracy_twins` (SIDE-effects)', 's'),
    ('m6', 'pp', SRZ, 440, 'exactly_c1_derives', 's'),
    ('m6', 'pp', SRZ, 441, 'onLine_doubleZero_iff_imDeriv_zero', 's'),
    ('m6', 'pp', SRZ, 442, 'no_onLine_double_iff_transversal', 's'),
    ('m6', 'pp', SRZ, 490, 'line 436 was:', 's'),
    ('m6', 'pp', RCC, 352, 'exactly_c1_derives', 's'),
    ('m6', 'pp', RCC, 353, 'onLine_doubleZero_iff_imDeriv_zero', 's'),
    ('m6', 'pp', RCC, 354, 'no_onLine_double_iff_transversal', 's'),
    ('m6', 'k', (KN, 'v1.9', 'Kernel/DerivativeEngine.lean'), 61, 'exactly_c1_derives', 's'),
    ('m6', 'k', (KN, 'v1.9', 'Kernel/DerivativeEngine.lean'), 68, 'onLine_doubleZero_iff_imDeriv_zero', 's'),
    ('m6', 'k', (KN, 'v1.9', 'Kernel/DerivativeEngine.lean'), 81, 'no_onLine_double_iff_transversal', 's'),
    ('r1', 'k', (KN, 'v1.9', 'Kernel/ProductFormula_Cpow.lean'), 19, 'adelic_norm_cpow_eq_one', 's'),
    ('p6', 'pp', OT, 19153, '`W-ORD-ROUTE-DE-EQUIV`, ITS TRIGGER WRITTEN at b765', 's'),
    ('p6', 'k', (EF, 'v0.47', 'SIDEExplicitFormula/Crossing.lean'), 403, 'routeE', 's'),
    ('p6', 'k', (EF, 'v0.47', 'SIDEExplicitFormula/Crossing.lean'), 425, 'routeD_of_simple', 's'),
    ('p6', 'k', (EF, 'v0.47', 'SIDEExplicitFormula/Crossing.lean'), 463, 'riemannXi_routeE', 's'),
    ('p6', 'k', (EF, 'v0.47', 'SIDEExplicitFormula/Crossing.lean'), 469, 'riemannXi_routeD_of_simple', 's'),
    ('p6', 'k', (KN, 'v1.9', 'Kernel/SimplicityRouteD.lean'), None, 'routeD_of_simple', 'g'),
    ('p6', 'k', (KN, 'v1.9', 'Kernel/SimplicityRouteE.lean'), None, 'routeE', 'g'),
    ('cw', 'pp', OT, 19749, '`W-ORD-CEILING-WITNESS-COMPILED-MEMBERS` ENTERED at b773', 's'),
    ('cw', 'pp', OT, 19749, 'FINDINGS.md :4225, its row reading UNTOUCHED', 's'),
    ('cw', 'pp', FIND, 4225, 'W-6-EXT-A', 's'),
    ('cw', 'pp', FIND, 4225, 'UNTOUCHED', 's'),
    ('cw', 'k', (EF, 'v0.47', 'SIDEExplicitFormula/Schema/ZQ/CeilingWitness.lean'), 31, 'AllOnLine', 's'),
    ('cw', 'k', (EF, 'v0.47', 'SIDEExplicitFormula/Schema/ZQ/CeilingWitness.lean'), 41, 'allOnLine_separates', 's'),
    ('cw', 'k', (EF, 'v0.47', 'SIDEExplicitFormula/Schema/ZQ/CeilingWitness.lean'), 46, 'ceiling_of_related', 's'),
    ('t3', 'pp', OT, 19785, '`W-ORD-T3-GENERAL-STATEMENT` ENTERED at b773', 's'),
    ('t3', 'k', (LV, 'v0.15.0', 'SIDELvConservation/T3_StepNineBridge.lean'), 186, 'def WitnessesCoincide', 's'),
    ('t3', 'k', (LV, 'v0.15.0', 'SIDELvConservation/T3_StepNineBridge.lean'), 192, 'T3_perClass_to_combinations_of_witnessesCoincide', 's'),
    ('t3', 'k', (LV, 'v0.15.0', 'SIDELvConservation/T3_StepNineBridge.lean'), 120, 'T3doubleprime_general_commutation_fails', 's'),
    ('pt', 'pp', OT, 14446, '**`W-ORD-PRINT-TARGETS`**', 's'),
    ('pt', 'pp', OT, 18893, '`W-ORD-PRINT-TARGETS` CARRIED under `(R372)`(8)', 's'),
    ('pt', 'relay', 'data/b688_axioms_SIDE-li-map_after.txt', 9, 'lam_add', 's'),
    ('pt', 'relay', 'data/b695_axioms_SIDE-interfaces_after.txt', 5, 'parametric_mechanism_theorem', 's'),
    ('pt', 'relay', 'data/b694_axioms_SIDE-lv-conservation_after.txt', None, None, 'f'),
    ('pk', 'relay', AX, 18, "THE COMMIT'S DIFF OVER THE SOURCE MODULES", 's'),
    ('pk', 'relay', AX, 18, '4705c562, the workflow write of (P)(b)): EMPTY', 's'),
    ('pl', 'relay', AX, 71, 'THE OLD NAMES READ EQUAL ((P)(a)): the eight names the workflow printed before', 's'),
    ('sf', 'pp', OT, 18889, '`W-ORD-STATEMENT-FILE` ENTERED at b762', 's'),
    ('sf', 'pp', OT, 18987, 'its object from here the same file for the three rows in SIDE-kernel', 's'),
    ('sf', 'pp', OT, 18987, 'its nineteen rows of SIDE-explicit-formula closed by', 's'),
    ('sf', 'pp', OT, 18987, 'SIDE-explicit-formula v0.42 = 4964e957', 's'),
    ('sf', 'k', (KN, 'v1.9', 'Bridge/OnePageStatement.lean'), 25, 'seven_classes', 's'),
    ('sf', 'k', (KN, 'v1.9', 'Bridge/OnePageStatement.lean'), 29, 'produces_offline_def', 's'),
    ('sf', 'k', (KN, 'v1.9', 'Bridge/OnePageStatement.lean'), 41, 'none_produce', 's'),
    ('st', 'pp', OT, 11257, '### `W-ORD-STORMER-CLASH`', 's'),
    ('st', 'pp', OT, 11261, '`Kernel/StormerTest.lean`:6', 's'),
    ('st', 'pp', OT, 18434, '`W-ORD-STORMER-CLASH` CARRIED', 's'),
    ('st', 'pp', OT, 18434, 'the next act that tags SIDE-kernel', 's'),
    ('st', 'k', (KN, 'v1.9', 'Kernel/StormerTest.lean'), None, 'divideOutWF', 'g'),
    ('st', 'k', (KN, 'v1.9', 'Kernel/StormerTest.lean'), None, 'def divideOut ', 'x'),
    ('st', 'k', (KN, 'v1.9', 'Kernel/Stormer.lean'), 15, 'smooth23', 's'),
    ('st', 'k', (KN, 'v1.9', 'Kernel/StormerTest.lean'), 18, 'smooth23', 's'),
    ('st', 'k', (KN, 'v1.9', 'Kernel/Stormer.lean'), 19, 'consecSmooth', 's'),
    ('st', 'k', (KN, 'v1.9', 'Kernel/StormerTest.lean'), 23, 'consecSmooth', 's'),
    ('st', 'k', (KN, 'v1.9', 'Kernel/Stormer.lean'), None, 'namespace Stormer', 'g'),
    ('st', 'k', (KN, 'v1.9', 'Kernel/StormerTest.lean'), None, 'namespace Stormer', 'g'),
] + [('tag', 'k', (k_, t_, None), None, c_, 'r') for k_, t_, c_ in TAGS] + [('tag', 'k', (k_, 'main', None), None, c_, 'r') for k_, _t, c_ in TAGS]
# ### beside, not gating: (L)(i)'s places, each line read for its presence (kind l: within the file and not blank)
BESIDE = [('mc', AP, n) for n in (770, 786, 1209, 1553, 1400, 1600, 1604)] + [('mc', SPIN, 57), ('mc', SPIN, 113),
          ('mc', 'day1/Silence_of_Foundations.md', 70), ('mc', 'day1/Seven_Mechanism_Classes.md', 155), ('mc', TUS, 61), ('mc', SRZ, 71),
          ('mc', SRZ, 304), ('mc', SRZ, 146), ('mc', 'phase2/method/SIGN_ARRANGEMENT_RECONCILIATION.md', 50),
          ('mc', 'phase2/method/THE_FINDINGS_AS_THEY_STAND_v0_7.md', 539)]
NEW_ORDERS = ('W-ORD-ANNEX-D-SINGLE-ZERO',)
CLOSING = ('W-ORD-CEILING-WITNESS-COMPILED-MEMBERS', 'W-ORD-ROUTE-DE-EQUIV', 'W-ORD-T3-GENERAL-STATEMENT')
STANDING = ('W-ORD-MIDDLE-CUT-PAPER-ROWS', 'W-ORD-ABSENT-DECLARATIONS', 'W-ORD-PRINT-TARGETS', 'W-ORD-STATEMENT-FILE', 'W-ORD-STORMER-CLASH')
PLINE = re.compile(r'^ +(\S+): axioms (\[[^\]]*\]|none), (SIDE-[\w-]+) at ([0-9a-f]{8}), run (\d+); read at (\S+) :(\d+)')
FIVE = re.compile(r'(?m)^### The five: (\d+) statements and definitions \(row 4 (\d+), row 2 (\d+), row 3 (\d+), row 5 (\d+), the witness '
                  r'(\d+)\), (\d+) COMPILED AS DRAFTED, (\d+) COMPILED WITH A CHANGE, (\d+) NOT COMPILED\.$')
PREMISE = ('def WitnessesCoincide (𝒞 : Set Coupling) : Prop := ∀ C₁ ∈ 𝒞, ∀ C₂ ∈ 𝒞, ∀ Φ₁ Φ₂ : ℝ → ℂ, C₁ Φ₁ → C₂ Φ₂ → Φ₁ = Φ₂')


def relay_bytes(rel):
    with open(os.path.join(RELAY, *rel.split('/')), 'rb') as f:
        return f.read()


def committed(rel):
    """the relay bank's working bytes equal to its bytes at the relay's HEAD (a bank this tool reads is committed before it runs)."""
    return E.git(RELAY, 'show', 'HEAD:' + rel, raw=True) == relay_bytes(rel)


def ancestor(kernel, a, b):
    return subprocess.run(['git', '-C', 'D:/' + kernel, 'merge-base', '--is-ancestor', a, b], capture_output=True).returncode == 0


def ids():
    import b774_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def entry_part(eb, letter, a, b):
    """the entry's words from marker a to just before marker b, each marker standing once in the entry."""
    hits = [l for l in eb.decode('utf-8').split(NL) if l.startswith('(%s) ' % letter)]
    if len(hits) != 1:
        return None
    t = hits[0]
    if t.count(a) != 1 or t.count(b) != 1 or t.find(b) < t.find(a):
        return None
    return t[t.find(a):t.find(b)].strip()


def plines(ax):
    """{kernel key: [(name, kernel, commit, run, the bank's line stripped)]}: each name's line in (P)'s form under its kernel's heading."""
    out, sec = {'SK': [], 'LV': [], 'EF': []}, None
    for l in ax.split(NL):
        if l.startswith('## SIDE-kernel, (P)(b)'):
            sec = 'SK'
        elif l.startswith('## CITED AT THEIR BANKS') or l.startswith('## NAMES THE KERNELS'):
            sec = None
        elif l.startswith('## SERVED BY A RUN ALREADY READ'):
            sec = 'EF'
        elif l.startswith('## SIDE-lv-conservation, (P)(a)'):
            sec = 'LV'
        m = PLINE.match(l)
        if m and sec:
            out[sec].append((m.group(1), m.group(3), m.group(4), m.group(5), l.strip()))
    return out


def read_row(src, item, where, path, ln, anchor, kind):
    if kind == 'l':
        L = src('pp', path)
        if L is None:
            return 'NOT FOUND', 'the file absent at HEAD', None
        if not (1 <= ln <= len(L)):
            return 'NOT FOUND', 'the line beyond the file (%d lines)' % len(L), None
        return ('AGREES', 'present', None) if L[ln - 1].strip() else ('NOT AS NAMED', 'blank', None)
    return O3.read_one(src, item, where, path, ln, anchor, kind)


def compose(day, base_n, eb, mc, P):
    """(head, [(key, order or None, the status word wanted or None, text)]) from the banks."""
    dl = 'dated %s at b774 under `(R384)`' % day
    t2 = entry_part(eb, 't', '(ii) phase1.5/simplicity', ' (iii) phase1.5/proofs')
    t4 = entry_part(eb, 't', '(iv) The same file', ' (v) day1/ONE_PAGE')
    if t2 is None or t4 is None or t2.count('ALL_ZEROS_SIMPLE.md :278') != 1:
        E.die('ENTRY (t)`S ITEMS (ii) AND (iv) NOT READ AT THEIR MARKERS')
    t2 = t2.replace('ALL_ZEROS_SIMPLE.md :278', 'ALL_ZEROS_SIMPLE.md :421')
    # ### (1)(a): entry (k)'s words for the order, its three lines as the seat read them, each replaced once (the corrigendum's (a))
    k1 = entry_part(eb, 'k', 'W-ORD-ANNEX-D-SINGLE-ZERO: the held', ' W-ORD-ANNEX-D-UNIFORMITY:')
    sub = (('PATHS_TO_THE_CRITICAL_LINE.md :456)', 'PATHS_TO_THE_CRITICAL_LINE.md :464)'), ('paragraph at :490 ', 'paragraph at :498 '),
           ('line at :492;', 'line at :500;'))
    if k1 is None or any(k1.count(a) != 1 for a, _b in sub):
        E.die('ENTRY (k)`S ORDER NOT READ AT ITS MARKERS, OR A LINE OF IT NOT ONCE')
    k1 = k1[len('W-ORD-ANNEX-D-SINGLE-ZERO: '):]
    for a, b in sub:
        k1 = k1.replace(a, b)
    five = FIVE.search(mc)
    if not five:
        E.die('data/b774_middle_cut.txt DOES NOT CARRY ITS FOOT OF THE FIVE')
    n4, n2, n3, n5, nw = (int(five.group(i)) for i in (2, 3, 4, 5, 6))
    r1 = len(re.findall(r'(?m)^ROW 1 \(\(L\)\(b\)\) ; ProductFormula\.adelic_norm_cpow_eq_one ;.*; COMPILED AS DRAFTED\.$', mc))
    sk = dict((n, l) for n, _k, _c, _r, l in P['SK'])
    r1p = re.search(r': axioms (\[[^\]]*\]|none),', sk.get('ProductFormula.adelic_norm_cpow_eq_one', ''))
    head = ('''**Dated head, %s, b774, `(R384)`: the ledger lines of the Lean act of the middle cut** (relay data/b774_middle_cut.txt, '''
            '''data/b774_axiom_prints.txt and data/b774_ledgers.txt), appended at the end of the file (its last line :%d), so that no line '''
            '''before them moves (N4): the order of (1)(a) with the fact items of (1)(b); the status line of (1)(k) and the sentences of (L)(h) '''
            '''for rows 1 to 5; the six rows of (L)(m); the lines of Part 6, of (L)(n) and of (5)(e); the order of the prints with one line '''
            '''for each name printed under (8) and (P), each kernel's names beneath one line for that kernel; and the dated lines of (L)(m) on '''
            '''the statement file and on the clash of two modules. No paper sentence is written ((13), held by the amending word's (4)).''' % (
                day, base_n))
    L = [('a1', 'W-ORD-ANNEX-D-SINGLE-ZERO', 'ENTERED',
          '''`W-ORD-ANNEX-D-SINGLE-ZERO` ENTERED at b774 under `(R384)`(1)(a), in the words of entry (k) of relay data/b773_entries.txt, its '''
          '''three lines as the seat read them at the papers' HEAD: ''' + k1),
         ('t4', None, None, 'A FACT ITEM FOR THE NEXT EDITION OF %s, entered at b774 under `(R384)`(1)(b), entry (t), beside the order of '
          '(1)(a): %s' % (PATHS, t4)),
         ('t2', None, None, 'A FACT ITEM FOR THE NEXT EDITION OF %s, entered at b774 under `(R384)`(1)(b), entry (t), its archival source '
          'named at :421 as the corrigendum reads it (relay data/b774_corrigendum.txt, item (b)): %s' % (SRZ, t2)),
         ('mc', 'W-ORD-MIDDLE-CUT-PAPER-ROWS', None,
          '''`W-ORD-MIDDLE-CUT-PAPER-ROWS` (its entry :19743, in entry (j)), %s(1)(k) and (L)(i), its status: the paper rows wait under '''
          '''this order with these places and the trigger "the act after the tag that holds the row": row 1, day1/A_Place_to_Stand.md '''
          ''':770, :786, :1209, :1553, day1/Spectral_Inertness.md :57, :113, day1/Silence_of_Foundations.md :70, '''
          '''day1/Seven_Mechanism_Classes.md :155 and phase1.5/proofs/THE_UNCONDITIONAL_SURROUND.md :61; row 2, '''
          '''phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS.md :71, :304 and day1/A_Place_to_Stand.md :1400, :1600-:1604; row 3, '''
          '''phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS.md, the place of the sentence the author struck at :146, and the control '''
          '''paper's next edition; row 4, the control paper's next edition and W-ORD-ROUTE-DE-EQUIV; row 5, '''
          '''phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS.md, new text, and phase2/method/SIGN_ARRANGEMENT_RECONCILIATION.md :50 and '''
          '''THE_FINDINGS_AS_THEY_STAND v0.7 :539, each as a dated annotation beneath. The offered wording for each place is the '''
          '''navigator's, and the author rules it row by row before the paper act.''' % dl),
         ('m6', 'W-ORD-ABSENT-DECLARATIONS', None,
          '''`W-ORD-ABSENT-DECLARATIONS` (its entry :14448), %s(L)(m): Kernel/DerivativeEngine.lean stands on SIDE-kernel's main under '''
          '''the tag v1.9 (4705c562), declaring SIDEDerivative.exactly_c1_derives (:61), SIDEDerivative.onLine_doubleZero_iff_imDeriv_zero '''
          '''(:68) and SIDEDerivative.no_onLine_double_iff_transversal (:81), so that its six rows on SIDE-kernel '''
          '''(phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS.md :436 to :438 as the order names them, standing at :440 to :442 at the '''
          '''papers' HEAD, and phase1.5/rcurve/R_CURVE_CRITERION.md :352 to :354) have a '''
          '''declaration at that tag; no paper is edited at this act, and the six rows join W-ORD-MIDDLE-CUT-PAPER-ROWS, each taken at its '''
          '''document's next re-cut act; its seventh row (ADDITIVE_MULTIPLICATIVE_CONSPIRACY :412, no_conspiracy_twins, SIDE-effects) '''
          '''stands under this order.''' % dl)]
    for key, row, kern, tag, cnt, prof in (('r1', 1, KN, 'v1.9', '%d statement' % r1, r1p.group(1) if r1p else None),
                                           ('r4', 4, EF, 'v0.47', '%d statements and definitions' % n4, PROFILE),
                                           ('r2', 2, EF, 'v0.47', '%d statements and definitions' % n2, PROFILE),
                                           ('r3', 3, EF, 'v0.47', '%d statements and definitions' % n3, PROFILE),
                                           ('r5', 5, EF, 'v0.47', '%d statements and definitions' % n5, PROFILE)):
        L.append((key, 'W-ORD-MIDDLE-CUT-PAPER-ROWS', None,
                  '`W-ORD-MIDDLE-CUT-PAPER-ROWS`, %s(L)(h). Row %d: compiled at %s %s, %s, axioms %s; the paper rows of '
                  'W-ORD-MIDDLE-CUT-PAPER-ROWS for this row are released to the paper act.' % (dl, row, kern, tag, cnt, prof)))
    L += [('p6', 'W-ORD-ROUTE-DE-EQUIV', 'DISCHARGED',
           '''`W-ORD-ROUTE-DE-EQUIV` (its trigger at :19153), %s(L)(h), Part 6: DISCHARGED at b774: Route E compiled as '''
           '''LineSymmetric.routeE with its instance riemannXi_routeE, and Route D compiled as the implication '''
           '''LineSymmetric.routeD_of_simple with its instance, at SIDE-explicit-formula v0.47; Route D is not an equivalence with '''
           '''simplicity, since a zero of odd order above one also changes sign; the two placeholders of SIDE-kernel point to these '''
           '''statements.''' % dl),
          ('cw', 'W-ORD-CEILING-WITNESS-COMPILED-MEMBERS', 'DISCHARGED',
           '''`W-ORD-CEILING-WITNESS-COMPILED-MEMBERS` (its entry :19749), %s(L)(n): DISCHARGED at b774: AllOnLine separates pcConfig '''
           '''from zqZeroConfig, and ceiling_of_related holds over a relation given as a hypothesis, at SIDE-explicit-formula v0.47, axioms '''
           '''%s; the datum of SIDE-kernel's model of two points now has a compiled counterpart for its off-line member; the row of '''
           '''FINDINGS.md :4225, which (L)(n)'s sentence gives as reading BUILT AT v0.47, is not edited at this act, N4 holding every line above that '''
           '''file's end in place, and reads as it stood (relay data/b774_misses.txt (14)). No paper says the E-Difficulty witness is '''
           '''compiled.''' % (dl, PROFILE)),
          ('t3', 'W-ORD-T3-GENERAL-STATEMENT', 'CLOSED',
           '''`W-ORD-T3-GENERAL-STATEMENT` (its entry :19785), %s(5)(e): CLOSED AS A NAMED PREMISE at b774, the premise "%s" '''
           '''(SIDELvConservation/T3_StepNineBridge.lean :186), with the statement T3_perClass_to_combinations_of_witnessesCoincide '''
           '''(:192), for a nonempty family whose witnesses coincide, at SIDE-lv-conservation v0.15.0 (803b29d6), axioms %s; the general '''
           '''statement is not proved for every family, its universal form refuted in the same file '''
           '''(T3doubleprime_general_commutation_fails, :120), and no family of the kernel is shown to satisfy the premise.''' % (
               dl, PREMISE, PROFILE)),
          ('pt', 'W-ORD-PRINT-TARGETS', None,
           '''`W-ORD-PRINT-TARGETS` (its entry :14446; carried at :18893), %s(8) and (P): served for SIDE-kernel and '''
           '''SIDE-lv-conservation, each kernel's print list taking the order's whole list for that kernel at its next runner build '''
           '''(SIDE-kernel run %s at main %s, the tag v1.9; SIDE-lv-conservation run %s at main %s, the tag v0.15.0), each name's print on '''
           '''one line below; standing for SIDE-cosmo and SIDE-effects; for SIDE-explicit-formula its six names stand on print_targets.txt '''
           '''at main already.''' % (dl, P['SK'][0][3], P['SK'][0][2], P['LV'][0][3], P['LV'][0][2])),
          ('pk', None, None, 'SIDE-kernel, (P)(b) and (8), dispatch 6 (run %s) at main %s, the prints those of the tag v1.9 cut there, '
           'the commit\'s diff over the source modules EMPTY: %d names, each printed, one line each.' % (
               P['SK'][0][3], P['SK'][0][2], len(P['SK'])))]
    L += [('pk%02d' % i, None, None, l) for i, (_n, _k, _c, _r, l) in enumerate(P['SK'], 1)]
    L += [('pl', None, None, 'SIDE-lv-conservation, (P)(a) and (8), dispatch 9 (run %s) at main %s, the prints those of the tag v0.15.0 '
           'cut there, print_targets.txt at the kernel\'s root, the eight names the workflow printed before read equal line for line to '
           'relay data/b694_axioms_SIDE-lv-conservation_after.txt: %d names, each printed, one line each, each file under '
           'SIDELvConservation/.' % (P['LV'][0][3], P['LV'][0][2], len(P['LV'])))]
    L += [('pl%02d' % i, None, None, l) for i, (_n, _k, _c, _r, l) in enumerate(P['LV'], 1)]
    L += [('pe', None, None, 'SIDE-explicit-formula, (8): the two statements A Place to Stand now cites, served by run %s at %s, the tag '
           'v0.47: %d names, one line each.' % (P['EF'][0][3], P['EF'][0][2], len(P['EF'])))]
    L += [('pe%02d' % i, None, None, l) for i, (_n, _k, _c, _r, l) in enumerate(P['EF'], 1)]
    L += [('pc1', None, None, 'lam_add: axioms [propext, Quot.sound], SIDE-li-map at 9e02bc0, the tag v0.1.1, that kernel\'s main at its '
           'remote, read again at this act; cited at relay data/b688_axioms_SIDE-li-map_after.txt :9, read again, no dispatch; read at '
           'LiLinearMap.lean :55.'),
          ('pc2', None, None, 'parametric_mechanism_theorem: axioms [propext, Classical.choice, Quot.sound], SIDE-interfaces at the tag '
           'v0.2.1 = c8bd217, that kernel\'s main d7a6c64 differing from it in README.md alone, read again at this act; cited at relay '
           'data/b695_axioms_SIDE-interfaces_after.txt :5, read again, no dispatch; read at Interfaces/ConnectionRequiresStructure.lean :41.'),
          ('sf', 'W-ORD-STATEMENT-FILE', None,
           '''`W-ORD-STATEMENT-FILE` (its entry :18889; carried at :18987), %s(L)(m): its three rows in SIDE-kernel built at that '''
           '''kernel's next runner build as Bridge/OnePageStatement.lean, each a declaration closed by the name that proves it '''
           '''(OnePage.seven_classes :25, OnePage.produces_offline_def :29, OnePage.none_produce :41), at SIDE-kernel v1.9 (4705c562), run '''
           '''46700088466, printed at run %s, axioms %s each; with its nineteen rows of SIDE-explicit-formula at v0.42 its object stands '''
           '''built in both kernels, and its status waits for the author's word (relay data/b774_misses.txt (15)).''' % (
               dl, P['SK'][0][3], PROFILE)),
          ('st', 'W-ORD-STORMER-CLASH', None,
           '''`W-ORD-STORMER-CLASH` (its entry :11257, its row :11261; carried at :18434, its trigger the next act that tags SIDE-kernel), '''
           '''%s(L)(m), its trigger met at the tag v1.9 (4705c562): divideOut of Kernel/StormerTest.lean :6 renamed divideOutWF with its '''
           '''uses in that file at SIDE-kernel 60d9364d, ahead of the tag; the two modules still do not import together, Stormer.smooth23 '''
           '''(Kernel/Stormer.lean :15, Kernel/StormerTest.lean :18) and Stormer.consecSmooth (:19, :23) declared in both inside '''
           '''namespace Stormer; by (L)(m) the order is entered as discharged only where the two modules then import together, so it '''
           '''stands with these two names as its remaining clash, and no other declaration is renamed at this act.''' % dl)]
    return head, L


def ledgers(mode):
    from standing import orders as O
    eb = relay_bytes(ENTRIES)
    mc, ax = relay_bytes(MC).decode('utf-8'), relay_bytes(AX).decode('utf-8')
    day = E.today()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    origin = E.git(PP, 'rev-parse', 'origin/main').strip()
    base_o = E.at_head(OT)
    src = E.source()
    rows = []
    for item, where, path, ln, anchor, kind in ROWS:
        v, how, line = read_row(src, item, where, path, ln, anchor, kind)
        p = ('%s@%s:%s' % path if path[2] else '%s@%s' % path[:2]) if where == 'k' else ('relay ' + path if where == 'relay' else path)
        rows.append(dict(item=item, where=where, path=p, line=ln, anchor=anchor, kind=kind, verdict=v, how=how, line_text=line))
    beside = []
    for item, path, ln in BESIDE:
        v, how, _l = read_row(src, item, 'pp', path, ln, None, 'l')
        beside.append(dict(item=item, path=path, line=ln, verdict=v, how=how))
    P = plines(ax)
    head, LN = compose(day, len(base_o.split(NL)) - 1, eb, mc, P)
    app = [head] + [x[3] for x in LN]
    new_o = base_o + NL + (NL + NL).join(app) + NL
    text = NL.join(app)
    # ### the roster
    ob = dict(O.read(base_o.split(NL)))
    oa = dict(O.read(new_o.split(NL)))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    want_moved = sorted(set(NEW_ORDERS) | set(CLOSING))
    before_ok = all((ob.get(n) or {}).get('status') == 'OPEN' for n in CLOSING + STANDING) and not any(n in ob for n in NEW_ORDERS)
    status_ok = all((oa.get(n) or {}).get('status') == 'OPEN' for n in NEW_ORDERS + STANDING) and \
        all((oa.get(n) or {}).get('status') == 'CLOSED' for n in CLOSING)
    own = [(x[0], x[1], x[2], O._status(O.mask(x[3]), x[1]) if x[1] else None) for x in LN]
    own_ok = all((w is None and st is None) or (w is not None and st is not None and st[1] == w) for _k, _n, w, st in own)
    # ### the planted controls
    p_row = read_row(src, 'P', 'pp', PATHS, 456, '## ANNEX D', 's')[0]
    p_azs = read_row(src, 'P', 'pp', AZS, 278, 'No mechanism produces double zeros (I+D+S)', 's')[0]
    p_tag = read_row(src, 'P', 'k', (EF, 'v0.47', None), None, '4705c562', 'r')[0]
    p_srz = read_row(src, 'P', 'pp', SRZ, 436, 'exactly_c1_derives', 's')[0]
    rb = relay_bytes(ROOTBANK).decode('utf-8').split(NL)
    rh = [(k + 1, m.group(1)) for k, l in enumerate(rb) for m in [re.match(r'^\s*data/b773_entries\.txt ([0-9a-f]{64})\s*$', l)] if m]
    root_ln, root_sha = rh[0] if len(rh) == 1 else (None, None)
    p_o = dict(O.read((base_o + NL + (NL + NL).join([head] + [x[3] for x in LN if x[0] != 'p6']) + NL).split(NL)))
    p_st = dict(O.read((base_o + NL + '`W-ORD-STORMER-CLASH` DISCHARGED at the planted control, in memory alone.' + NL).split(NL)))
    I = ids()
    idn = E.idcount(text, I)
    scr, wr = E.screened(text)
    ticks = [k + 1 for k, l in enumerate(app) if l.count('`') % 2]
    once = all(base_o.count(x) == 0 and new_o.count(x) == 1 for x in app)
    five = FIVE.search(mc)
    fig = tuple(int(x) for x in five.groups()) if five else None
    anc = [(EF, 'cc2f3ba8', 'v0.47'), (KN, '91c599e2', 'v1.9'), (KN, '60d9364d', 'v1.9'), (LV, 'e41bc85f', 'v0.15.0')]
    anc_ok = [(k_, a_, b_, ancestor(k_, a_, b_)) for k_, a_, b_ in anc]
    bank_ok = [(rel, committed(rel)) for rel in (MC, AX, ENTRIES, ROOTBANK)]
    pk = dict((k_, (len(v_), sorted(set((x[1], x[2], x[3]) for x in v_)))) for k_, v_ in P.items())
    ctl = [('the banks read at their bytes committed at the relay`s HEAD: %s' % ', '.join('%s %s' % (r_, 'EQUAL' if o_ else 'DIFFERS')
                                                                                         for r_, o_ in bank_ok), all(o_ for _r, o_ in bank_ok)),
           ('the entries at the digest b773`s root bank reads for them (%s :%s, sha256 %s)' % (ROOTBANK, root_ln, (root_sha or 'NONE')[:16]),
            root_sha is not None and E.sha(eb) == root_sha and b'\r' not in eb),
           ('the papers` path the worklist`s and b773_errata`s alike', E.PP == K.PP),
           ('the papers` HEAD %s and origin/main %s at the act`s base %s, the worklist`s PP_CHAIN empty: this the act`s first write there '
            '(N4)' % (pp_head[:8], origin[:8], K.PRE_PP[:8]), pp_head == K.PRE_PP and origin == K.PRE_PP and not K.PP_CHAIN),
           ('the foot of the five in data/b774_middle_cut.txt: %s (99 = 3 + 47 + 14 + 30 + 5; 98 as drafted, 1 with a change, 0 not)' % (fig,),
            fig is not None and fig[0] == sum(fig[1:6]) and fig[6] + fig[7] + fig[8] == fig[0] and fig[8] == 0),
           ('the (P) lines of data/b774_axiom_prints.txt by kernel: %s' % pk,
            pk['SK'][0] == 17 and pk['LV'][0] == 46 and pk['EF'][0] == 2 and pk['SK'][1] == [(KN, '4705c562', '46701732874')]
            and pk['LV'][1] == [(LV, '803b29d6', '46710880513')] and pk['EF'][1] == [(EF, 'f1bb361f', '46696087455')]),
           ('each commit an ancestor of its tag: %s' % ', '.join('%s %s in %s %s' % (k_, a_, b_, 'YES' if o_ else 'NO') for k_, a_, b_, o_ in anc_ok),
            all(o_ for *_x, o_ in anc_ok)),
           ('PLANTED: Paths` :456 read for Annex D`s heading reads NOT AS NAMED (%s)' % p_row, p_row == 'NOT AS NAMED'),
           ('PLANTED: the archival file`s :278 read for (t)(ii)`s source reads NOT AS NAMED (%s)' % p_azs, p_azs == 'NOT AS NAMED'),
           ('PLANTED: the tag v0.47 read at SIDE-kernel`s 4705c562 reads NOT AS NAMED (%s)' % p_tag, p_tag == 'NOT AS NAMED'),
           ('PLANTED: Simplicity of Riemann Zeros` :436, where the order names its first row, read for that row`s name at HEAD reads NOT AS '
            'NAMED (%s)' % p_srz, p_srz == 'NOT AS NAMED'),
           ('PLANTED: the lines without Part 6`s leave W-ORD-ROUTE-DE-EQUIV OPEN (%s)' % (p_o.get('W-ORD-ROUTE-DE-EQUIV') or {}).get('status'),
            (p_o.get('W-ORD-ROUTE-DE-EQUIV') or {}).get('status') == 'OPEN'),
           ('PLANTED: a line giving W-ORD-STORMER-CLASH a closing word closes it (%s), so the act`s line, with none, leaves it as it stood'
            % (p_st.get('W-ORD-STORMER-CLASH') or {}).get('status'), (p_st.get('W-ORD-STORMER-CLASH') or {}).get('status') == 'CLOSED'),
           ('each line`s own status by tools/standing/orders.py as composed: %s' % '; '.join(
               '%s %s %s' % (k, w or '-', (st or ('-',))[-1]) for k, _n, w, st in own if _n), own_ok),
           ('each appended line entered one time, absent at HEAD', once),
           ('no field left in the appended text (%s)' % (sorted(set(E.FIELD.findall(text))) or 'none'), not E.FIELD.findall(text)),
           ('each appended line`s backticks paired (lines odd: %s)' % (ticks or 'none'), not ticks),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (no line moves)', new_o.startswith(base_o)),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %d (%s) ; wanted: '
            'entered OPEN %s, closed %s, standing OPEN %s, each OPEN before' % (
                len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
                len(moved), ', '.join(moved), ', '.join(NEW_ORDERS), ', '.join(CLOSING), len(STANDING)),
            moved == want_moved and set(oa) == set(ob) | set(NEW_ORDERS) and status_ok and before_ok),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ')]
    bad = [r for r in rows if r['verdict'] != 'AGREES']
    ok = all(o for _w, o in ctl) and not bad
    nlines = len(LN)
    Pn = sum(len(v_) for v_ in P.values()) + 2
    W = ['%s -- (R384), N4: THE LEDGER LINES OF THE LEAN ACT OF THE MIDDLE CUT, READ %s by tools/b774_ledgers.py ledgers %s; the papers` '
         'repository at HEAD %s' % (ACT, E.utc(), mode, pp_head[:8]), '',
         '### kinds: s a phrase of the line as the seat read it through the masks (19:03Z-19:04Z, (L)(m)`s six at 19:16Z-19:17Z); g a phrase anywhere in the file; x a phrase '
         'absent from the file; p the line a paragraph; f a file present; r a ref at its commit; l (beside) the line present and not blank',
         '', '## THE CONTROLS']
    W += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    W += ['', '## THE ROWS: item | file | line | kind | the anchor | verdict, how']
    for r in rows:
        W.append('  [%s] | %s | %s | %s | "%s" | %s, %s' % (r['item'], r['path'], ':%d' % r['line'] if r['line'] else '-', r['kind'],
                                                         r['anchor'] if r['anchor'] is not None else '-', r['verdict'], r['how']))
        if r['line_text'] is not None:
            n, _w = E.screened(r['line_text'])
            W.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if n else r['line_text'][:300]))
    W += ['', '## BESIDE, NOT GATING: (L)(i)`s places, each line read for its presence (item | file | line | verdict)']
    W += ['  [%s] | %s | :%d | %s, %s' % (b['item'], b['path'], b['line'], b['verdict'], b['how']) for b in beside]
    W += ['', '## THE READINGS',
          '  (P)`s "one line of OPEN_TRAILS for each kernel" read with its printed form "<name>: axioms ..." as one line for each kernel '
          'followed by one line for each name it printed, each as data/b774_axiom_prints.txt holds it (relay data/b774_misses.txt (16)).',
          '  (L)(n)`s sentence written with its clause on FINDINGS.md :4225 stated as the act leaves that row, N4 moving no line above that '
          'file`s end (relay data/b774_misses.txt (14)); W-ORD-STATEMENT-FILE`s object built in both kernels with no word of (R384) giving '
          'its status, its line carrying none (relay data/b774_misses.txt (15)).',
          '  W-ORD-KEIPER-FACE and W-ORD-DETECTION-DUAL take no line here: (4)(c) and data/b774_misses.txt (9) leave each at its price; the '
          'trail record names them.']
    nag = sum(1 for r in rows if r['verdict'] == 'AGREES')
    W += ['', '### ### **THE NAMED LINES: READ %d ; AGREE %d ; NOT AS NAMED %d ; NOT FOUND %d ; BESIDE %d, PRESENT %d ; LINES %d AND THE HEAD, '
          'THE (P) LINES %d ; THE ORDERS %d, OPEN %d, TO %d, OPEN %d, MOVED %s ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              len(rows), nag, sum(1 for r in rows if r['verdict'] == 'NOT AS NAMED'), sum(1 for r in rows if r['verdict'] == 'NOT FOUND'),
              len(beside), sum(1 for b in beside if b['verdict'] == 'AGREES'), nlines, Pn, len(ob),
              sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
              ', '.join(moved) or 'none', sum(1 for _w, o in ctl if o), len(ctl),
              ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(W))
    print('')
    print('## THE APPENDED TEXT (OPEN_TRAILS)')
    for x in app:
        print('    ' + x)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED OR A ROW NOT AGREEING')
    for p in (LBANK, LJSON):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    sect = NL.join(W) + NL
    if E.idcount(sect, I) or E.screened(sect)[0]:
        E.die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK')
    E.put(os.path.join(PP, OT), new_o)
    with open(os.path.join(PP, OT), 'rb') as f:
        if f.read().decode('utf-8') != new_o:
            E.die('OPEN_TRAILS.md: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)')
    NLs = new_o.split(NL)
    nb = len(base_o.split(NL)) - 1
    led = []
    for key, t in [('head', head)] + [(x[0], x[3]) for x in LN]:
        at = NLs.index(t, nb) + 1
        led.append(dict(key=key, line=at, sha256=E.sha(t), order=next((x[1] for x in LN if x[0] == key), None)))
    W += ['', '## THE LEDGER: key | OPEN_TRAILS line | order | sha256']
    W += ['  [%s] | :%d | %s | %s' % (r['key'], r['line'], r['order'] or '-', r['sha256'][:16]) for r in led]
    W += ['', '### ### **THE LEDGER: OPEN_TRAILS %d TO %d LINES ; LINES ENTERED %d AND THE HEAD, THE (P) LINES %d ; THE ORDERS %d, OPEN %d, TO %d, '
          'OPEN %d ; sha256 %s.**' % (nb, len(NLs) - 1, nlines, Pn, len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa),
                                    sum(1 for o in oa.values() if o['status'] == 'OPEN'), E.sha(new_o)[:16])]
    E.put(LBANK, NL.join(W) + NL)
    E.put(LJSON, json.dumps(dict(act=ACT, at=E.utc(), pp_head=pp_head, rows=rows, beside=beside, controls=[[w, o] for w, o in ctl],
                                 ledger=led, orders_before=[len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN')],
                                 orders_after=[len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN')], moved=moved,
                                 plines=dict((k_, len(v_)) for k_, v_ in P.items()), trail_sha256=E.sha(new_o)), ensure_ascii=False,
                            indent=1) + NL)
    print('')
    print(NL.join(W[-(len(led) + 4):]))
    print('written OPEN_TRAILS.md in the papers` repository; data/b774_ledgers.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
