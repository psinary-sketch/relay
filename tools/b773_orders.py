# -*- coding: utf-8 -*-
"""tools/b773_orders.py -- b773, (R383)(5) [G3]: THE ORDERS, one line each, as entries (k), (l), (y), (aa), (ac), (ad), (ae), (af), (an) and
(av) word them, and the dated lines that entries (q), (r), (s), (v) and (x) place under an order; each at OPEN_TRAILS' end in the form
tools/standing/orders.py reads, each named line read first (N4).

Written by the Write tool and committed before its run (N2); its reads and file handling from tools/b773_errata.py (relay 6dfc99ed),
imported and not copied.

  g3 dry|write   THE READ: each line an item names, at its file and line in the papers' repository at HEAD, at a kernel's ref in its clone
                 (no fetch), or in a relay bank; kinds: s a phrase of the line as the seat read it through the masks (13:31Z-13:39Z), g a
                 phrase anywhere in the file, x a phrase absent from the file, p the line a paragraph (no table row, heading, blank or
                 cross-reference line), f a file present at a ref, a a file absent at a ref, r a ref at its commit.
                 THE SENTENCE FOR EACH OUTCOME ((R383)(5)): an item whose named line differs is left out, NOT AS NAMED printed with the
                 line as it stands; a place not found is printed NOT FOUND and the item passes to the act after. The set left out is held
                 against the set the seat read by hand before this tool was written (a control): any other omission holds the write.
                 THE LINES: the entries' own words for each item with the act and `(R383)` named, each naming its order's place by its
                 line; the head line names no order. Two orders the entries take at [G8] by a read (W-ORD-LI-WEIL-BRIDGE, entry (y)[2];
                 W-ORD-B518-FLOAT, entry (ac)) take their one line there, after the read, and none here.
                 THE ROSTER: tools/standing/orders.py's read before and after; the orders entered, closed and retired as the entries
                 order them and no other status moved; no name an item left out stands in the appended text (its first mention would
                 enter it).
                 THE WRITE: OPEN_TRAILS.md, the head and the lines at its end, a blank line before each; the [G3] section appended to
                 data/b773_fact_items_read.txt and its json; data/b773_orders_g3.txt and .json, each line by its number and sha256.

No PLACE-papers line is printed but the lines this tool appends and a row NOT AS NAMED through the screens; the identifiers and the
account are counted, never printed; no git write; nothing fetched.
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
import b773_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402

ACT, NL, PP = 'b773', '\n', K.PP
ENTRIES, ENTRIES_SHA = os.path.join(D, 'b773_entries.txt'), '015c8a97603db7b1'
OT = 'OPEN_TRAILS.md'
FBANK, FJSON = os.path.join(D, 'b773_fact_items_read.txt'), os.path.join(D, 'b773_fact_items_read.json')
OBANK, OJSON = os.path.join(D, 'b773_orders_g3.txt'), os.path.join(D, 'b773_orders_g3.json')
PP_BEFORE = '9ae37a35'   # ### [G2]'s commit in the papers (step 13), the last of the worklist's PP_CHAIN
AP, RCC = 'day1/A_Place_to_Stand.md', 'phase1.5/rcurve/R_CURVE_CRITERION.md'
PATHS, TUS = 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND.md'
WSC = 'day1/Which_Structure_Confines_v2_5_0.md'
HELD = 'phase1.5/proofs/HELD_WMINEDERIV_crystallization.md'
ARCH2 = 'archive/2026-08-24-ledger-split/OPEN_TRAILS-archive-2-historical-landings-and-programs.md'
EF, KN, LV = 'SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation'

# ### THE ROWS: (item, where, path, line, anchor, kind); where pp, k (path a (kernel, ref, file) triple) or relay
ROWS = [
    # (k) W-ORD-ANNEX-D-SINGLE-ZERO: Annex D at :456, between the paragraph at :490 and the cross-references line at :492
    ('k1', 'pp', PATHS, 456, '## ANNEX D', 's'),
    ('k1', 'pp', PATHS, 490, '', 'p'),
    ('k1', 'pp', PATHS, 492, 'Cross-refs', 's'),
    # (k) W-ORD-ANNEX-D-UNIFORMITY: the held document
    ('k2', 'pp', HELD, None, 'HELD', 'g'),
    # (l) W-ORD-CEILING-WITNESS-COMPILED-MEMBERS
    ('l', 'pp', ARCH2, 1001, 'W-6-EXT-A', 's'),
    ('l', 'pp', ARCH2, 1001, 'by author ruling', 's'),
    ('l', 'pp', 'FINDINGS.md', 4225, 'W-6-EXT-A', 's'),
    ('l', 'pp', 'FINDINGS.md', 4225, 'UNTOUCHED', 's'),
    ('l', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Schema/Wide/PositiveControl.lean'), 124, 'theorem pc_online', 's'),
    ('l', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Schema/Wide/PositiveControl.lean'), 51, 'def pcConfig : WideConfig', 's'),
    ('l', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Schema/ZQ/OffZero/SP4.lean'), 32, 'theorem zq_offline_zero', 's'),
    ('l', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Schema/ZQ/Zeros.lean'), 319, 'def zqZeroConfig : WideConfig', 's'),
    ('l', 'k', (KN, 'v1.8', 'Kernel/Cascade/SieveCeilingWitness.lean'), 87, 'def allOnLine', 's'),
    ('l', 'k', (KN, 'v1.8', 'Kernel/Cascade/SieveCeilingWitness.lean'), 95, 'Config.ideal, Config.dh', 's'),
    # (y)[1] W-ORD-DETECTION-DUAL
    ('y1', 'pp', OT, 16592, '`W-ORD-DETECTION-DUAL` ENTERED', 's'),
    ('y1', 'pp', OT, 19151, "the control's failure compiled at a stated width", 's'),
    ('y1', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Window/ArithNeg.lean'), 31, 'theorem controlFailureExists', 's'),
    # (y)[3] W-ORD-MOVES-BY-LOCUS
    ('y3', 'pp', OT, 15804, 'W-ORD-MOVES-BY-LOCUS', 's'),
    ('y3', 'pp', OT, 15804, 'data/b710_reading5.txt section (ii) :113-:155', 's'),
    ('y3', 'pp', OT, 18875, 'the next act that tries a move at Weil positivity on classK adds its row to the table', 's'),
    ('y3', 'relay', 'data/b710_reading5.txt', 113, '## (ii) THE MOVES-BY-LOCUS TABLE', 's'),
    ('y3', 'relay', 'data/b710_reading5.txt', 125, '(3) subspace-restriction', 's'),
    ('y3', 'k', (EF, 'push-b770-proof', 'SIDEExplicitFormula/SupportPositivity.lean'), 23, 'def positiveUpto', 's'),
    ('y3', 'k', (EF, 'push-b770-proof', 'SIDEExplicitFormula/SupportPositivity.lean'), 24, 'L < |u| → k u = 0', 's'),
    ('y3', 'k', (EF, 'push-b770-proof', 'SIDEExplicitFormula/SupportPositivity.lean'), 28, 'theorem positive_iff_forall_upto', 's'),
    ('y3', 'k', (EF, 'push-b770-proof', 'SIDEExplicitFormula/SupportPositivity.lean'), 70, 'theorem control_not_positiveUpto_of_le', 's'),
    ('y3', 'k', (EF, 'push-b770-proof', 'SIDEExplicitFormula/SupportPositivity.lean'), None, None, 'f'),
    ('y3', 'k', (EF, 'main', 'SIDEExplicitFormula/SupportPositivity.lean'), None, None, 'a'),
    ('y3', 'k', (EF, 'push-b770-proof', None), None, 'cc2f3ba8', 'r'),
    # (y)[4] the three orders of the record's upkeep
    ('y4a', 'pp', OT, 18865, "to the act of the record's upkeep, re-scoped there as b724's reading recommended", 's'),
    ('y4a', 'pp', OT, 16564, '`W-ORD-LATE-BANKS` RE-SCOPED 2026-10-29, b724,', 's'),
    ('y4a', 'relay', 'data/b764_orders_reading.txt', 8, 'PRICED 0.20-0.60 h (data/b764_price.txt :42)', 's'),
    ('y4a', 'relay', 'data/b764_price.txt', 42, '0.20-0.60 h', 's'),
    ('y4b', 'pp', OT, 18867, "to the act of the record's upkeep, re-scoped there as b724's reading recommended", 's'),
    ('y4b', 'pp', OT, 16562, '`W-ORD-MATCHER-SHAPE` RE-SCOPED 2026-10-29, b724,', 's'),
    ('y4b', 'relay', 'data/b764_orders_reading.txt', 33, 'PRICED 0.20-0.60 h (data/b764_price.txt :43)', 's'),
    ('y4b', 'relay', 'data/b764_orders_reading.txt', 38, 'THE DRAFT ROW', 's'),
    ('y4b', 'relay', 'data/b764_price.txt', 43, '0.20-0.60 h', 's'),
    ('y4c', 'pp', OT, 18869, "go to the act of the record's upkeep", 's'),
    ('y4c', 'pp', OT, 15010, 'W-ORD-CORRESPONDENCE-BEHIND-SCOPE', 's'),
    ('y4c', 'relay', 'data/b764_orders_reading.txt', 43, 'PRICED 1.50-4.50 h (data/b764_price.txt :45)', 's'),
    ('y4c', 'relay', 'data/b764_orders_reading.txt', 47, 'Both routes of part (2) end in a', 's'),
    ('y4c', 'relay', 'data/b764_price.txt', 45, '1.50-4.50 h', 's'),
    # (aa) W-ORD-LI-INDEX
    ('aa', 'pp', OT, 18627, '`W-ORD-LI-INDEX` entered under `(R369)`(10)', 's'),
    ('aa', 'relay', 'data/b770_li_index.txt', None, '5938', 'g'),
    ('aa', 'relay', 'data/b770_li_index.txt', None, '10034', 'g'),
    ('aa', 'relay', 'data/b770_li_index.txt', None, '5101', 'g'),
    # (ac) three carried with a new condition
    ('ac1', 'pp', OT, 14388, '`W-ORD-BESSEL-BOUND-TIGHTEN`', 's'),
    ('ac1', 'pp', OT, 14394, '**Trigger:**', 's'),
    ('ac1', 'pp', OT, 18855, '`W-ORD-BESSEL-BOUND-TIGHTEN` CARRIED under `(R372)`(7), its trigger met', 's'),
    ('ac2', 'pp', OT, 15408, 'W-ORD-EXPLICIT-FORMULA-C1', 's'),
    ('ac2', 'pp', OT, 15408, 'b701_widening_plan.txt', 's'),
    ('ac2', 'pp', OT, 18857, '`W-ORD-EXPLICIT-FORMULA-C1` CARRIED under `(R372)`(7), its trigger met', 's'),
    ('ac2', 'relay', 'data/b701_widening_plan.txt', None, None, 'f'),
    ('ac3', 'pp', OT, 14130, 'THE EMPTY MAP AS A FINDING', 's'),
    ('ac3', 'pp', OT, 14134, 'E2 needs a lower bound on the separation', 's'),
    ('ac3', 'pp', OT, 18853, '`W-ORD-E2-SEPARATION` CARRIED under `(R372)`(7), its trigger met', 's'),
    ('ac3', 'pp', OT, 19147, 'still owed under W-ORD-DETECTION-REGION', 's'),
    # (ad)
    ('ad1', 'pp', OT, 13453, 'W-ORD-PREMISE-IS-XI-ZERO', 's'),
    ('ad1', 'k', (KN, 'v1.8', 'Kernel/XiDef.lean'), 34, 'def is_xi_zero', 's'),
    ('ad2', 'pp', OT, 18985, '`W-ORD-PREMISE-POSITIONS` ENTERED at b763', 's'),
    ('ad2', 'pp', OT, 19143, '`W-ORD-PREMISE-POSITIONS` READ at b765', 's'),
    ('ad3', 'pp', OT, 3565, '`W-ORD-FLOOR-HELD-AXES` — OPENED 2026-09-06 (b345)', 's'),
    ('ad3', 'pp', OT, 3577, '`W-ORD-FLOOR-HELD-AXES` — UPDATED 2026-09-07 (b350): THE PRICE HALF PAID', 's'),
    ('ad3', 'pp', OT, 16545, '**`W-ORD-VOID-WIDTH` RETIRED 2026-10-29, b724,**', 's'),
    ('ad4', 'pp', OT, 15502, 'W-ORD-QUASI-RH-FIELD-WATCH', 's'),
    # (ae)
    ('ae1', 'pp', OT, 16589, '`W-ORD-MECHANISM-TABLE` ENTERED 2026-10-30, b725', 's'),
    ('ae1', 'pp', OT, 18861, '`W-ORD-MECHANISM-TABLE` CARRIED under `(R372)`(7), its trigger met', 's'),
    ('ae2', 'pp', OT, 17716, '`W-ORD-ZQ-FAMILY` ENTERED at b743', 's'),
    ('ae2', 'pp', OT, 18975, '`W-ORD-ZQ-FAMILY` CARRIED under `(R373)`(9)', 's'),
    # (an)
    ('an1', 'pp', AP, 842, '# Chapter 15', 's'),
    ('an2', 'k', (LV, 'v0.14.0', 'SIDELvConservation/T3_StepNineBridge.lean'), 121, 'theorem T3prime_shared_witness', 's'),
    ('an4', 'k', (KN, 'v1.8', 'MetaKernel.lean'), 397, 'conditional in this kernel', 's'),
    ('an4', 'k', (KN, 'v1.8', 'MetaKernel.lean'), 415, '.rh', 's'),
    ('an4', 'k', (KN, 'v1.8', 'MetaKernel.lean'), 415, '=> .exact', 's'),
    # (av) W-ORD-RCURVE-RERUN
    ('av', 'pp', AP, 40, '25,000 sample points', 's'),
    ('av', 'pp', AP, 315, '25,000 sample points spanning the first 10,000 zeros', 's'),
    ('av', 'pp', AP, 319, 'checked to 25,000 sample points', 's'),
    ('av', 'pp', AP, 692, '25,000 sample points along level curves of Re(ξ) = 0 spanning the first 10,000 nontrivial zeros', 's'),
    ('av', 'pp', AP, 1410, '25,000 sample points along R-curves spanning the first 10,000 zeros', 's'),
    ('av', 'pp', AP, 1450, '25,000 sample points along R-curves, spanning the first 10,000 zeros', 's'),
    ('av', 'pp', AP, 1456, 'Zero exceptions in 25,000 trials', 's'),
    ('av', 'pp', AP, 1792, '25,000 points, zero exceptions', 's'),
    ('av', 'pp', AP, 1846, 'the 25,000-point record', 's'),
    ('av', 'pp', RCC, 274, 'The first 30 nontrivial zeros', 's'),
    ('av', 'pp', RCC, 278, 'For each of the first 30 zeros', 's'),
    ('av', 'pp', RCC, 280, 'Newton iteration', 's'),
    ('av', 'pp', RCC, 281, 'giving approximately 25 sample points per R-curve', 's'),
    ('av', 'pp', RCC, 282, '50-digit precision using mpmath', 's'),
    ('av', 'pp', RCC, 283, 'constant sign', 's'),
    ('av', 'pp', RCC, 285, 'Total sample points: approximately 25,000 across 30 R-curves', 's'),
    ('av', 'pp', 'phase1.5/rcurve/P22_REPORT.md', None, 'points', 'x'),
    ('av', 'pp', 'phase1.5/rcurve/P22_REPORT.md', None, 'sample', 'x'),
    # (q) three dated lines
    ('q1', 'pp', OT, 18701, '`W-ORD-WSC-TITCHMARSH` entered under `(R370)`(10)', 's'),
    ('q1', 'pp', WSC, 65, 'explicit zeros computed by Titchmarsh (1986)', 's'),
    ('q2', 'pp', OT, 16589, '`W-ORD-MECHANISM-TABLE` ENTERED', 's'),
    ('q3', 'pp', OT, 18709, '`W-ORD-RECUT-QUOTE-C4` entered under `(R370)`(8)', 's'),
    ('q3', 'relay', 'data/b759_text.txt', 390, '@@ C4 | day1/A_Place_to_Stand_v5_17.md :609', 's'),
    ('q3', 'relay', 'data/b759_text.txt', 392, 'NEW: Epstein zeta functions of class number above 1 possess the functional equation', 's'),
    ('q3', 'pp', AP, None, 'of class number above 1 possess the functional equation', 'x'),
    # (r) the dated line under W-ORD-NOVEMBER-RIDERS
    ('r', 'pp', OT, 19345, 'THE ORDER `W-ORD-NOVEMBER-RIDERS` ENTERED at b767', 's'),
    ('r', 'pp', OT, 19521, '`W-ORD-NOVEMBER-RIDERS`, ITS ERRORS ENTERED at b769', 's'),
    ('r', 'pp', RCC, 130, 'Theorem (Gamma Growth)', 's'),
    ('r', 'pp', AP, 1442, 'maintains β > 0 along R-curves', 's'),
    ('r', 'pp', AP, 1446, 'No off-line zero. No fold.', 's'),
    ('r', 'pp', AP, 1366, "the quantity V'_k(1/2) is well-defined and nonzero", 's'),
    ('r', 'pp', 'ERRATA.md', None, '## E-2026-11-25-1 --', 'g'),
    # (s) the dated line under W-ORD-KEIPER-FACE
    ('s', 'pp', OT, 11704, '`W-ORD-KEIPER-FACE`', 's'),
    ('s', 'pp', OT, 18851, '`W-ORD-KEIPER-FACE` CARRIED under `(R372)`(7)', 's'),
    ('s', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Keiper.lean'), 107, 'def GammaRZetaValues', 's'),
    ('s', 'k', (EF, 'v0.46', 'SIDEExplicitFormula/Keiper.lean'), 126, 'structure KeiperObligations', 's'),
    # (v) the two scope notes: each section by its heading
    ('v', 'pp', TUS, 114, '## 5. The completability diagnostic', 's'),
    ('v', 'pp', PATHS, 175, '## VI. Why the perspective was long in coming', 's'),
    ('v', 'pp', PATHS, 179, 'cannot complete', 's'),
    ('v', 'pp', PATHS, 187, '## VII. Routing around the research-reach closures', 's'),
    ('v', 'pp', PATHS, 371, '## ANNEX B', 's'),
    ('v', 'pp', PATHS, 396, '**B3**', 's'),
    # (x) the dated line under W-ORD-NOVEMBER-RIDERS
    ('x', 'pp', PATHS, 51, 'the family-workaround was a', 's'),
    ('x', 'pp', PATHS, 460, 'one geometric category', 's'),
    ('x', 'pp', 'day1/Silence_of_Foundations.md', 15, 'across nine systems', 's'),
]
# ### beside, not gating: where the objects entry (k) names for W-ORD-ANNEX-D-SINGLE-ZERO stand at HEAD (read by hand, 13:33:13Z)
BESIDE = [('k1', 'pp', PATHS, 464, '## ANNEX D', 's'), ('k1', 'pp', PATHS, 498, 'The family-requirement TYPED', 's'),
          ('k1', 'pp', PATHS, 500, '*Cross-refs:', 's'), ('v', 'pp', TUS, 116, 'screened from any method that works the aggregate', 's'),
          ('v', 'pp', TUS, 120, 'closure cannot be reached by a landscape detour', 's'), ('q3', 'pp', AP, 610, 'Their zeros wander off the critical line', 's')]
# ### the items the seat's reads by hand (13:31Z-13:39Z) found differing: entry (k)'s three lines for W-ORD-ANNEX-D-SINGLE-ZERO
LEFT_OUT_READ = ('k1',)
# ### items with nothing to read: (af) names no line (its bank is written at [G6]); W-ORD-ROOT-BUILD and W-ORD-RANDOM-DIRICHLET-RUN of (an)
NO_PLACE = ('af', 'an3', 'an5')


def lines(day):
    """(key, entry, order, the status word wanted or None, text): the entries' own words for each item, the act and `(R383)` named."""
    dl = 'dated %s at b773 under `(R383)`(5)' % day
    return [
        ('k1', '(k)', 'W-ORD-ANNEX-D-SINGLE-ZERO', 'ENTERED', '''`W-ORD-ANNEX-D-SINGLE-ZERO` ENTERED at b773 under `(R383)`(5), entry (k), on the held document phase1.5/proofs/HELD_WMINEDERIV_crystallization.md: the held document's account of a single zero (a double zero on the line is excluded exactly where the zero is a simple crossing, with the compiled statements named at the tag they then hold) enters Annex D (phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md :456) between the paragraph at :490 and the cross-references line at :492; its condition is that paper's next re-cut act.'''),
        ('k2', '(k)', 'W-ORD-ANNEX-D-UNIFORMITY', 'ENTERED', '''`W-ORD-ANNEX-D-UNIFORMITY` ENTERED at b773 under `(R383)`(5), entry (k), on the held document phase1.5/proofs/HELD_WMINEDERIV_crystallization.md: the sentence on uniformity is written afresh from the typing of 2026-11-26, that the zeros of the derivative of zeta on the line are the multiple zeros of zeta on the line, so the statement over all zeros is one statement about one function; its condition is Spira's paper entered by the author's own fetch under (R75), and until then no paper says it.'''),
        ('l', '(l)', 'W-ORD-CEILING-WITNESS-COMPILED-MEMBERS', 'ENTERED', '''`W-ORD-CEILING-WITNESS-COMPILED-MEMBERS` ENTERED at b773 under `(R383)`(5), entry (l), by the author's word of 2026-11-27: the record's entry W-6-EXT-A (archive/2026-08-24-ledger-split/OPEN_TRAILS-archive-2-historical-landings-and-programs.md :1001; FINDINGS.md :4225, its row reading UNTOUCHED) names its own return, by author ruling, and returns as this order: five declarations in SIDE-explicit-formula that join pc_online and zq_offline_zero, both compiled over WideConfig, taken into the Lean act of the middle cut as its clause (L)(n). SIDE-kernel's model of two points (Kernel/Cascade/SieveCeilingWitness.lean :87-:95) stands as written and gains a pointer when the declarations hold a tag. The archive file is not edited; the FINDINGS row changes at the act that builds.'''),
        ('y1', '(y)[1]', 'W-ORD-DETECTION-DUAL', None, '''`W-ORD-DETECTION-DUAL` (its entry :16592; its condition rewritten at :19151), %s, entry (y)[1]: condition met at v0.46; the statement located as a bound for the detector's index. The condition, the control's failure compiled at a stated width, is met at SIDE-explicit-formula v0.46 by controlFailureExists (SIDEExplicitFormula/Window/ArithNeg.lean :31); that statement is priced in the plan of the Lean act of the middle cut as its item (L)(p), and this act builds no Lean.''' % dl),
        ('y3', '(y)[3]', 'W-ORD-MOVES-BY-LOCUS', None, '''`W-ORD-MOVES-BY-LOCUS` (its entry :15804, the table at relay data/b710_reading5.txt :113-:155; its condition at :18875), %s, entry (y)[3], b770's row under the table's move of restriction to a subspace, row (3) at relay data/b710_reading5.txt :125: positivity by support, compiled on the branch push-b770-proof at cc2f3ba8, not yet on main (positiveUpto, positive_iff_forall_upto and control_not_positiveUpto_of_le, SIDEExplicitFormula/SupportPositivity.lean :23, :28, :70): positivity asked at the test functions of classK that vanish outside [-L, L]; positivity on classK is that positivity at every L; the control's arithmetic side is not positive up to any L at or above log 1024. The row's reading of the wall is left to the act that next reads the table.''' % dl),
        ('y4a', '(y)[4]', 'W-ORD-LATE-BANKS', 'CARRIED', '''`W-ORD-LATE-BANKS` CARRIED at b773 under `(R383)`(5), entry (y)[4], its trigger of :18865 met at this act, the act of the record's upkeep, which takes the order as b724's reading re-scoped it (:16564): its step, the author's word on whether the post-seal phase vocabulary covers late banks read by pattern, is not carried by this act's tools, this act's root carrying one question (`(R383)`(10)); the reading stands in relay data/b764_orders_reading.txt :8-:31, its price 0.20 to 0.60 h (relay data/b764_price.txt :42); the order stands.'''),
        ('y4b', '(y)[4]', 'W-ORD-MATCHER-SHAPE', 'CARRIED', '''`W-ORD-MATCHER-SHAPE` CARRIED at b773 under `(R383)`(5), entry (y)[4], its trigger of :18867 met at this act, the act of the record's upkeep, which takes the order as b724's reading re-scoped it (:16562): its step, the clause row's landing in the successor of standing clauses v9, is not carried by this act's tools, which write no standing clauses; the draft row stands in relay data/b764_orders_reading.txt :38-:41, its price 0.20 to 0.60 h (relay data/b764_price.txt :43); the order stands.'''),
        ('y4c', '(y)[4]', 'W-ORD-CORRESPONDENCE-BEHIND-SCOPE', 'CARRIED', '''`W-ORD-CORRESPONDENCE-BEHIND-SCOPE` CARRIED at b773 under `(R383)`(5), entry (y)[4], its trigger of :18869 met at this act, the act of the record's upkeep, which takes its two parts (:15010), both the generator's: its step is not carried by this act's tools, both routes of its part (2) ending in a write to a page (relay data/b764_orders_reading.txt :43-:54), which this act's N5 bars, no paper sentence being written; its price 1.50 to 4.50 h (relay data/b764_price.txt :45); the order stands.'''),
        ('aa', '(aa)', 'W-ORD-LI-INDEX', 'CLOSED', '''`W-ORD-LI-INDEX` CLOSED at b773 under `(R383)`(5), entry (aa), by the author's choice of 2026-11-28 (its entry :18627): three quantities, cited each by its own name: 5938, the least index at which the control's Li coefficient is negative, from the arithmetic side, its sign certified; 10034, the least index at which the sum over 360 certified zeros with its bound is certified below 0; 5101, a detection depth set by a threshold on size (relay data/b770_li_index.txt).'''),
        ('ac1', '(ac)', 'W-ORD-BESSEL-BOUND-TIGHTEN', 'CARRIED', '''`W-ORD-BESSEL-BOUND-TIGHTEN` CARRIED at b773 under `(R383)`(5), entry (ac), with a new condition, the navigator's wording kept by the author's choice of 2026-11-27 (its body at :14388 to :14394, its condition read as met at :18855): the act whose ruling orders a certified list of zeros above the heights the banks hold, priced there ahead of that list.'''),
        ('ac2', '(ac)', 'W-ORD-EXPLICIT-FORMULA-C1', 'CARRIED', '''`W-ORD-EXPLICIT-FORMULA-C1` CARRIED at b773 under `(R383)`(5), entry (ac), with a new condition, the navigator's wording kept by the author's choice of 2026-11-27 (its entry :15408, its condition read as met at :18857): the Lean act whose ruling takes up the wider test class of relay data/b701_widening_plan.txt.'''),
        ('ac3', '(ac)', 'W-ORD-E2-SEPARATION', 'CARRIED', '''`W-ORD-E2-SEPARATION` CARRIED at b773 under `(R383)`(5), entry (ac), with a new condition, the navigator's wording kept by the author's choice of 2026-11-27 (its entry :14130 and :14134, its condition read as met at :18853): the act that builds the statements still owed under W-ORD-DETECTION-REGION (:19147), or the act at which a lower bound on the separation of zeros near a height enters the record, the earlier of the pair.'''),
        ('ad1', '(ad)', 'W-ORD-PREMISE-IS-XI-ZERO', 'RETIRED', '''`W-ORD-PREMISE-IS-XI-ZERO` RETIRED at b773 under `(R383)`(5), entry (ad), by the author's word of 2026-11-27 (its entry :13453): is_xi_zero (SIDE-kernel Kernel/XiDef.lean :34) is a definition and the theorem's subject, and the edge to the Hypothesis runs through ConservationHypothesis.'''),
        ('ad2', '(ad)', 'W-ORD-PREMISE-POSITIONS', 'DISCHARGED', '''`W-ORD-PREMISE-POSITIONS` is entered DISCHARGED at b773 under `(R383)`(5), entry (ad) (its entry :18985; its reading at b765, :19143).'''),
        ('ad3', '(ad)', 'W-ORD-FLOOR-HELD-AXES', 'RETIRED', '''**`W-ORD-FLOOR-HELD-AXES` RETIRED %s, b773,** on the author's choice of 2026-11-28, entered under `(R383)`(5), entry (ad), in the form of the line of W-ORD-VOID-WIDTH (:16545); opened at :3565 (b345), its price half paid at :3577 (b350): its pricing half is paid, and the record's own words say what a move of either axis would confound; kept, it is a note beside the figures of b344 and b350.''' % day),
        ('ad4', '(ad)', 'W-ORD-QUASI-RH-FIELD-WATCH', None, '''`W-ORD-QUASI-RH-FIELD-WATCH` (its entry :15502), %s, entry (ad): the three manuscripts are located (dated 2026-09-30 to 2026-10-05; 199, 49 and 9 pages) and are not in the record; its condition stands as written until the author's own fetch.''' % dl),
        ('ae1', '(ac), (ae)', 'W-ORD-MECHANISM-TABLE', 'CARRIED', '''`W-ORD-MECHANISM-TABLE` CARRIED at b773 under `(R383)`(5), entries (ac) and (ae), placed by the author's choice of 2026-11-28 (its entry :16589, its condition read as met at :18861): the table stands in Which Structure Confines at that paper's next re-cut; the rows the record holds at an instance, each by its bank or its compiled statement, b763's row among them, a row that rests on the literature entered as owed until its source comes by the author's own fetch, are banked at [G6] of this act in relay data/b773_mechanism_rows.txt, with one fact item for the paper.'''),
        ('ae2', '(ae)', 'W-ORD-ZQ-FAMILY', None, '''`W-ORD-ZQ-FAMILY` (its entry :17716; its trigger at :18975), %s, entry (ae), by the author's choice of 2026-11-28: a Lean act is to be named for it by the author, its plan to be priced ahead of the build.''' % dl),
        ('af', '(af)', 'W-ORD-STANDING-IN-ONE-PLACE', 'ENTERED', '''`W-ORD-STANDING-IN-ONE-PLACE` ENTERED at b773 under `(R383)`(5), entry (af), by the author's choice of 2026-11-28, the order that carries the ruling on the standing of the Hypothesis in one place: its object, each sentence of a current edition, outside One Page, that states where the Hypothesis or Weil positivity stands; its bank, relay data/b773_standing_sentences.txt, written at [G6] of this act, listing by paper and line, and not classing, each line of a current edition (the file its REGISTRY row names) that holds one of "Riemann Hypothesis", "RH", "h2_sign" or "Weil positivity" together with one of "proved", "proof", "theorem", "open", "conditional", "equivalent", "premise", "holds" or "true"; its condition: each paper's lines are classed and re-cut at that paper's next edition, and an edition is not entered while its own list holds a line that states a standing apart from One Page's.'''),
        ('an1', '(an)', 'W-ORD-SEPARATING-FUNCTIONS', 'ENTERED', '''`W-ORD-SEPARATING-FUNCTIONS` ENTERED at b773 under `(R383)`(5), entry (an): a separating function for each pair of mechanism classes; condition, the monograph's next re-cut of its Chapter 15 (day1/A_Place_to_Stand.md :842).'''),
        ('an2', '(an)', 'W-ORD-T3-GENERAL-STATEMENT', 'ENTERED', '''`W-ORD-T3-GENERAL-STATEMENT` ENTERED at b773 under `(R383)`(5), entry (an): the general statement above T3prime_shared_witness in SIDE-lv-conservation (T3_StepNineBridge.lean, at v0.14.0, the theorem at :121) rests on one unproved step; it is proved, or marked as a named premise, at that kernel's next build.'''),
        ('an3', '(an)', 'W-ORD-ROOT-BUILD', 'ENTERED', '''`W-ORD-ROOT-BUILD` ENTERED at b773 under `(R383)`(5), entry (an): a read of whether SIDE-kernel's root file builds with two files declaring one name; condition, that kernel's next runner build.'''),
        ('an4', '(an)', 'W-ORD-PANEL-TARGET-ROW', 'ENTERED', '''`W-ORD-PANEL-TARGET-ROW` ENTERED at b773 under `(R383)`(5), entry (an): the retroactive panel of MetaKernel.lean (SIDE-kernel v1.8, :415 and its note at :397) enters the Hypothesis as exact beside a note that calls it conditional; the row is re-entered or removed at that kernel's next edit.'''),
        ('an5', '(an)', 'W-ORD-RANDOM-DIRICHLET-RUN', 'ENTERED', '''`W-ORD-RANDOM-DIRICHLET-RUN` ENTERED at b773 under `(R383)`(5), entry (an): the seeded script for the row on random Dirichlet series is run and banked as a reproduction; condition, the act of the record's upkeep or the one after it.'''),
        ('av', '(av)', 'W-ORD-RCURVE-RERUN', 'ENTERED', '''`W-ORD-RCURVE-RERUN` ENTERED at b773 under `(R383)`(5), entry (av), proposed by the navigator and the author's by that delivery: A Place to Stand cites the monotonicity of R-curves on nine lines of its pushed file (:40, :315, :319, :692, :1410, :1450, :1456, :1792, :1846) as 25,000 sample points, and on four of them as spanning 10,000 zeros; the record gives the run as zeros 1 to 30 (phase1.5/rcurve/R_CURVE_CRITERION.md :274), with about 25 values of sigma on each curve (:281) and about 25,000 points in all (:285), and 30 curves of 25 values give about 750; phase1.5/rcurve/P22_REPORT.md prints no count of points, and no bank of an act holds a rerun. The order: an act reruns the protocol of :278 to :283 as printed (mpmath at 50 digits; Newton iteration on Re xi = 0; sigma from 0.51 to 0.99 in steps of 0.02; the signs of beta, of Re(xi'/xi) and of V') and banks the counts of zeros, of curves and of points, with each exception at its point; served at this act in [G9] (relay data/b773_rcurve_rerun.txt), and where [G9] is dropped its condition is the act after this one. The rerun reproduces a computation whose result the record already states; it is entered as a control and not as a test.'''),
        ('q1', '(q)', 'W-ORD-WSC-TITCHMARSH', None, '''`W-ORD-WSC-TITCHMARSH` (its entry :18701), %s, entry (q), the order standing with its trigger as written: the source is in hand, read at content at the navigator's seat on 2026-11-27; the row for Which Structure Confines :65 is drafted in data/b773_spira_reading.txt. The source: R. Spira, Some zeros of the Titchmarsh counterexample, Mathematics of Computation 63 (1994), number 208, pages 747 to 748, by the author's fetch of 2026-11-27.''' % dl),
        ('q2', '(q)', 'W-ORD-MECHANISM-TABLE', None, '''`W-ORD-MECHANISM-TABLE` (its entry :16589), %s, entry (q): the reading of Spira (1994) (relay data/b773_spira_reading.txt) is the instance for its row on the function of Davenport and Heilbronn, and the remark of p. 748 (zeta times four linear factors: a functional equation, no zero to the right of 1, zeros off the line) is a candidate row.''' % dl),
        ('q3', '(q)', 'W-ORD-RECUT-QUOTE-C4', None, '''`W-ORD-RECUT-QUOTE-C4` (its entry :18709), %s, entry (q): the sentence as changed is read from the NEW text of key C4 of `(R369)`(9) (relay data/b759_text.txt :390-:392), the monograph's current file not carrying it.''' % dl),
        ('r', '(r)', 'W-ORD-NOVEMBER-RIDERS', None, '''`W-ORD-NOVEMBER-RIDERS` (its entry :19345; its errors at :19521), %s, entry (r): three further places beside the seven of 2026-11-23, listed with this entry's letter, no entry filed for them: the theorem named Gamma Growth at phase1.5/rcurve/R_CURVE_CRITERION.md :130, whose logarithm of the derivative has no finite value at the extrema of the line function; day1/A_Place_to_Stand.md :1442 and :1446, the sign of beta along the curves given as a fact, where by E-2026-11-25-1 it follows from the Hypothesis; and day1/A_Place_to_Stand.md :1366, the derivative of V_k at a simple zero, a value that belongs to the imaginary part.''' % dl),
        ('s', '(s)', 'W-ORD-KEIPER-FACE', None, '''`W-ORD-KEIPER-FACE` (its entry :11704; its condition at :18851), %s, entry (s), with the author's word of 2026-11-27, "Finish the fourth obligation: yes": the Lean act of the middle cut builds GammaRZetaValues (SIDE-explicit-formula v0.46, SIDEExplicitFormula/Keiper.lean :107, the fourth of the obligations of :126) at each index its read allows.''' % dl),
        ('v', '(v)', 'W-ORD-NOVEMBER-RIDERS', None, '''`W-ORD-NOVEMBER-RIDERS` (its entry :19345), %s, entry (v), two scope notes waiting with the order's other scope sentences on the author's word, no paper edited and no entry filed: [1] phase1.5/proofs/THE_UNCONDITIONAL_SURROUND.md section 5 (:114) and phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md section VI (:175) say that a route through aggregate inequalities "cannot complete"; the rule of the same paper's section VII (:187), that a bound of that kind is reached from a method that reads structure, belongs beside the sentence. [2] phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md Annex B (:371), B3 (:396) stands; a clause is offered saying that in Landau's conversion the distance from the edge to the centre is the distance between the exponents 1 and 1/2.''' % dl),
        ('x', '(x)', 'W-ORD-NOVEMBER-RIDERS', None, '''`W-ORD-NOVEMBER-RIDERS` (its entry :19345), %s, entry (x): its scope sentences take phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md :51, "the family-workaround was a Q-side artifact", a finding about the pairing route; two riders wait behind a check and are entered nowhere: rider 8, the function-field suppliers at phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md :460, behind a source by the author's fetch; and rider 9, the run across nine systems at day1/Silence_of_Foundations.md :15, joined to the tasks of entry (u) as [j], to be located in a bank or priced.''' % dl),
    ]


HEAD = ('''**Dated head, %s, b773, `(R383)`(5) [G3]: the orders' lines and the dated lines placed under orders** (relay data/b773_entries.txt), '''
        '''appended at the end of the file (its last line :%d), so that no line before them moves: one line for each order of entries (k), '''
        '''(l), (y), (aa), (ac), (ad), (ae), (af), (an) and (av), in the entry's own words with the act and `(R383)` named, each naming its '''
        '''order's place by its line; and the dated lines that entries (q), (r), (s), (v) and (x) place under an order. An order the entries '''
        '''take at [G8] by a read takes its one line there, after the read; an item whose named lines differ is left out, printed in relay '''
        '''data/b773_fact_items_read.txt.''')
# ### THE ROSTER the entries order at [G3] (the items left out removed): entered OPEN, and closed or retired
NEW_ORDERS = ('W-ORD-ANNEX-D-SINGLE-ZERO', 'W-ORD-ANNEX-D-UNIFORMITY', 'W-ORD-CEILING-WITNESS-COMPILED-MEMBERS', 'W-ORD-STANDING-IN-ONE-PLACE',
              'W-ORD-SEPARATING-FUNCTIONS', 'W-ORD-T3-GENERAL-STATEMENT', 'W-ORD-ROOT-BUILD', 'W-ORD-PANEL-TARGET-ROW',
              'W-ORD-RANDOM-DIRICHLET-RUN', 'W-ORD-RCURVE-RERUN')
CLOSING = ('W-ORD-LI-INDEX', 'W-ORD-PREMISE-IS-XI-ZERO', 'W-ORD-FLOOR-HELD-AXES', 'W-ORD-PREMISE-POSITIONS')
AT_G8 = ('W-ORD-LI-WEIL-BRIDGE', 'W-ORD-B518-FLOAT')


def relay_lines(path):
    p = os.path.join(RELAY, *path.split('/'))
    return open(p, encoding='utf-8').read().replace('\r', '').split(NL) if os.path.isfile(p) else None


def kref(kernel, ref):
    r = subprocess.run(['git', '-C', 'D:/' + kernel, 'rev-parse', '--short=8', ref + '^{commit}'], capture_output=True)
    return r.stdout.decode().strip() if r.returncode == 0 else None


def kfile(kernel, ref, path):
    return subprocess.run(['git', '-C', 'D:/' + kernel, 'cat-file', '-e', '%s:%s' % (ref, path)], capture_output=True).returncode == 0


def read_one(src, item, where, path, ln, anchor, kind):
    """(verdict, how, the line's text where NOT AS NAMED)."""
    if kind == 'r':
        at = kref(path[0], path[1])
        return ('AGREES', 'at %s' % at, None) if at == anchor else (('NOT FOUND', 'the ref absent', None) if at is None else
                                                                     ('NOT AS NAMED', 'at %s' % at, None))
    if kind in ('f', 'a'):
        there = kfile(*path) if where == 'k' else os.path.isfile(os.path.join(RELAY, *path.split('/')))
        if where == 'k' and kref(path[0], path[1]) is None:
            return 'NOT FOUND', 'the ref absent', None
        ok = there if kind == 'f' else not there
        return ('AGREES' if ok else 'NOT AS NAMED'), ('present' if there else 'absent'), None
    L = relay_lines(path) if where == 'relay' else src(where, path)
    if L is None:
        return 'NOT FOUND', 'the file absent at its revision', None
    if kind == 'g':
        hits = [i + 1 for i, l in enumerate(L) if anchor in l]
        return ('AGREES', 'at %d lines (%s)' % (len(hits), ', '.join(':%d' % h for h in hits[:4])), None) if hits else \
            ('NOT AS NAMED', 'in no line', None)
    if kind == 'x':
        hits = [i + 1 for i, l in enumerate(L) if anchor in l]
        return ('AGREES', 'absent from its %d lines' % len(L), None) if not hits else \
            ('NOT AS NAMED', 'present at %s' % ', '.join(':%d' % h for h in hits[:4]), None)
    if not (1 <= ln <= len(L)):
        return 'NOT FOUND', 'the line beyond the file (%d lines)' % len(L), None
    t = L[ln - 1]
    if kind == 'p':
        s = t.strip()
        para = bool(s) and not s.startswith(('|', '#', '*Cross-refs', '---'))
        return ('AGREES', 'a paragraph', None) if para else ('NOT AS NAMED', 'not a paragraph (a table row, a heading, a '
                                                                             'cross-reference line or blank)', t)
    if where == 'relay':
        return ('AGREES', 'exactly', None) if anchor in t else ('NOT AS NAMED', 'the anchor not in the line', t)
    return E.read_row(src, where, path, ln, anchor, 's')


def g3(mode):
    from standing import orders as O
    with open(ENTRIES, 'rb') as f:
        eb = f.read()
    day = E.today()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    origin = E.git(PP, 'rev-parse', 'origin/main').strip()
    chain = list(K.PP_CHAIN)
    base_o = E.at_head(OT)
    src = E.source()
    rows = []
    for item, where, path, ln, anchor, kind in ROWS:
        v, how, line = read_one(src, item, where, path, ln, anchor, kind)
        p = ('%s@%s:%s' % path if path[2] else '%s@%s' % path[:2]) if where == 'k' else ('relay ' + path if where == 'relay' else path)
        rows.append(dict(item=item, where=where, path=p, line=ln, anchor=anchor, kind=kind, verdict=v, how=how, line_text=line))
    beside = []
    for item, where, path, ln, anchor, kind in BESIDE:
        v, how, _l = read_one(src, item, where, path, ln, anchor, kind)
        beside.append(dict(item=item, path=path, line=ln, anchor=anchor, verdict=v))
    LN = lines(day)
    left = sorted(set(r['item'] for r in rows if r['verdict'] != 'AGREES'))
    notfound = sorted(set(r['item'] for r in rows if r['verdict'] == 'NOT FOUND'))
    keep = [x for x in LN if x[0] not in left]
    head = HEAD % (day, len(base_o.split(NL)) - 1)
    app = [head] + [x[4] for x in keep]
    new_o = base_o + NL + (NL + NL).join(app) + NL
    text = NL.join(app)
    # ### the roster
    ob = dict(O.read(base_o.split(NL)))
    oa = dict(O.read(new_o.split(NL)))
    out_names = [x[2] for x in LN if x[0] in left and x[3] == 'ENTERED']
    want_new = [n for n in NEW_ORDERS if n not in out_names]
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    want_moved = sorted(set(want_new) | set(CLOSING))
    status_ok = all((oa.get(n) or {}).get('status') == 'OPEN' for n in want_new) and \
        all((oa.get(n) or {}).get('status') == 'CLOSED' for n in CLOSING)
    # ### each kept line's own status as orders.py reads it
    own = [(x[0], x[2], x[3], O._status(O.mask(x[4]), x[2])) for x in keep]
    own_ok = all((st is None and w is None) or (st is not None and w is not None and st[1] == w) or (w == 'ENTERED' and x2 not in ob)
                 for _k, x2, w, st in own)
    # ### the planted controls
    p_row = read_one(src, 'P', 'pp', PATHS, 175, '## VI. Why the perspective came at once', 's')[0]
    p_par = read_one(src, 'P', 'pp', PATHS, 488, '', 'p')[0]
    p_lines = [x for x in keep if x[0] != 'aa']
    p_o = dict(O.read((base_o + NL + (NL + NL).join([head] + [x[4] for x in p_lines]) + NL).split(NL)))
    p_left = [x for x in LN if x[0] == 'k1']
    p_k = dict(O.read((base_o + NL + p_left[0][4] + NL).split(NL))) if p_left else {}
    I = E.ids()
    idn = E.idcount(text, I)
    scr, wr = E.screened(text)
    ticks = [k + 1 for k, l in enumerate(app) if l.count('`') % 2]
    once = all(base_o.count(x) == 0 and new_o.count(x) == 1 for x in app)
    bad_names = [n for n in out_names if n in text]
    ctl = [('the entries at their step-zero bytes (sha256 %s), %d entries' % (ENTRIES_SHA, eb.count(b'\n(')),
            E.sha(eb)[:16] == ENTRIES_SHA and b'\r' not in eb),
           ('the papers` HEAD %s, [G2]`s commit %s the last of the worklist`s PP_CHAIN (%s), origin/main %s (N3: [G2] committed before [G3])' % (
               pp_head[:8], PP_BEFORE, chain[-1][1] if chain else 'none', origin[:8]),
            pp_head.startswith(PP_BEFORE) and bool(chain) and chain[-1][1] == PP_BEFORE),
           ('THE ITEMS LEFT OUT (a named line differing or not found): %s, the set the seat`s reads by hand found (%s)' % (
               left or 'none', ', '.join(LEFT_OUT_READ)), tuple(left) == LEFT_OUT_READ),
           ('PLANTED: Paths` section VI read under a heading it does not carry reads NOT AS NAMED (%s)' % p_row, p_row == 'NOT AS NAMED'),
           ('PLANTED: Paths` :488, a table row, read as a paragraph reads NOT AS NAMED (%s)' % p_par, p_par == 'NOT AS NAMED'),
           ('PLANTED: the lines without (aa)`s leave W-ORD-LI-INDEX OPEN (%s)' % (p_o.get('W-ORD-LI-INDEX') or {}).get('status'),
            (p_o.get('W-ORD-LI-INDEX') or {}).get('status') == 'OPEN'),
           ('PLANTED: the line of an item left out, appended alone, would enter its order by first mention (%s)' % (
               ', '.join(n for n in out_names if n in p_k) or 'none'), bool(out_names) and all(n in p_k for n in out_names)),
           ('no order of an item left out named in the appended text (%s)' % (bad_names or 'none'), not bad_names),
           ('the two orders taken at [G8] named in no appended line (%s)' % ([n for n in AT_G8 if n in text] or 'none'),
            not [n for n in AT_G8 if n in text]),
           ('each kept line`s own status by tools/standing/orders.py as composed: %s' % '; '.join(
               '%s %s %s' % (k, w or '-', (st or ('-',))[-1]) for k, _n, w, st in own), own_ok),
           ('each appended line entered one time, absent at HEAD', once),
           ('no field left in the appended text (%s)' % (sorted(set(E.FIELD.findall(text))) or 'none'), not E.FIELD.findall(text)),
           ('each appended line`s backticks paired (lines odd: %s)' % (ticks or 'none'), not ticks),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (no line moves)', new_o.startswith(base_o)),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %d (%s) ; wanted: entered '
            'OPEN %d, closed or retired %d' % (len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa),
                                               sum(1 for o in oa.values() if o['status'] == 'OPEN'), len(moved), ', '.join(moved),
                                               len(want_new), len(CLOSING)),
            moved == want_moved and set(oa) == set(ob) | set(want_new) and status_ok),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ')]
    ok = all(o for _w, o in ctl)
    P = ['', '## [G3] THE ORDERS, READ %s by tools/b773_orders.py g3; the papers` repository at HEAD %s; the lines from '
         'data/b773_entries.txt, each entry`s own words for its item' % (E.utc(), pp_head[:8]),
         '### kinds: s a phrase of the line as the seat read it through the masks (13:31Z-13:39Z); g a phrase anywhere in the file; x a phrase '
         'absent from the file; p the line a paragraph; f a file present, a a file absent, r a ref at its commit', '', '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ROWS: item | file | line | kind | the anchor | verdict, how']
    for r in rows:
        P.append('  [%s] | %s | %s | %s | "%s" | %s, %s' % (r['item'], r['path'], ':%d' % r['line'] if r['line'] else '-', r['kind'],
                                                         r['anchor'] if r['anchor'] is not None else '-', r['verdict'], r['how']))
        if r['line_text'] is not None:
            n, _w = E.screened(r['line_text'])
            P.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if n else r['line_text'][:300]))
    P += ['', '## BESIDE, NOT GATING: where the places named stand at HEAD (item | file | line | the anchor | verdict)']
    P += ['  [%s] | %s | :%d | "%s" | %s' % (b['item'], b['path'], b['line'], b['anchor'], b['verdict']) for b in beside]
    P += ['', '## THE ITEMS LEFT OUT, NOT AS NAMED ((R383)(5)): %s' % ('; '.join(
        '[%s] %s, entry %s: its named lines %s' % (x[0], x[2], x[1], ', '.join((':%d' % r['line']) if r['line'] else r['path']
                                                                             for r in rows if r['item'] == x[0] and r['verdict'] != 'AGREES'))
        for x in LN if x[0] in left) or 'none'),
          '   (entry (k) names Annex D at :456, the paragraph at :490 and the cross-references line at :492; at HEAD :456 stands in Annex C, '
          'whose last paragraph is :460, :490 is a row of Annex D`s table and :492 its paragraph on the single object; Annex D`s heading stands at :464, the paragraph '
          'before its cross-references at :498 and the cross-references line at :500. No line is substituted: the order is not entered, '
          'and the place is put to the author with the closing.)' if 'k1' in left else '',
          '## THE ITEMS NOT FOUND, PASSING TO THE ACT AFTER: %s' % (notfound or 'none'),
          '## THE ITEMS WITH NOTHING TO READ: %s (entry (af) names its bank, written at [G6]; W-ORD-ROOT-BUILD and '
          'W-ORD-RANDOM-DIRICHLET-RUN of entry (an) name no line)' % ', '.join(NO_PLACE),
          '## THE ORDERS TAKEN AT [G8]: %s, each taking its one line there after its read; none here' % ', '.join(AT_G8),
          '## THE (y)[3] READING: b770`s positiveUpto asks positivity at the test functions of classK that vanish outside [-L, L] '
          '(SupportPositivity.lean :6-:10, :23-:24), a restriction of the class by support; read as a move at the place of row (3), '
          'subspace-restriction, of relay data/b710_reading5.txt :125, and its row added; no reading of the wall entered',
          '## THE (v) READING: each section found under its heading; the quoted words "cannot complete" stand at Paths :179, in section VI; '
          'the Surround`s section 5 says it in its own words at :116 and :120']
    nag = sum(1 for r in rows if r['verdict'] == 'AGREES')
    P += ['', '### ### **[G3] THE NAMED LINES: READ %d ; AGREE %d ; NOT AS NAMED %d ; NOT FOUND %d ; LINES ENTERED %d, LEFT OUT %d, NOT FOUND %d ; '
          'THE ORDERS %d, OPEN %d, TO %d, OPEN %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              len(rows), nag, sum(1 for r in rows if r['verdict'] == 'NOT AS NAMED'), sum(1 for r in rows if r['verdict'] == 'NOT FOUND'),
              len(keep), len(left) - len(notfound), len(notfound), len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa),
              sum(1 for o in oa.values() if o['status'] == 'OPEN'), sum(1 for _w, o in ctl if o), len(ctl),
              ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    P = [p for p in P if p is not None]
    print(NL.join(P))
    print('')
    print('## THE APPENDED TEXT (OPEN_TRAILS)')
    for x in app:
        print('    ' + x)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED')
    for p in (OBANK, OJSON):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    fb = open(FBANK, encoding='utf-8').read()
    fj = json.load(open(FJSON, encoding='utf-8'))
    if '## [G3] ' in fb or 'G3' in fj.get('groups', {}):
        E.die('THE READ BANK HOLDS A [G3] SECTION ALREADY')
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
    for key, t in [('head', head)] + [(x[0], x[4]) for x in keep]:
        at = NLs.index(t, nb) + 1
        led.append(dict(key=key, line=at, sha256=E.sha(t), order=next((x[2] for x in keep if x[0] == key), None)))
    E.put(FBANK, fb.rstrip(NL) + NL + sect)
    fj.setdefault('groups', {})['G3'] = dict(at=E.utc(), pp_head=pp_head, rows=rows, beside=beside, left_out=left, not_found=notfound,
                                             controls=[[w, o] for w, o in ctl])
    E.put(FJSON, json.dumps(fj, ensure_ascii=False, indent=1) + NL)
    LP = ['%s -- (R383)(5) [G3]: THE ORDERS` LINES AND THE DATED LINES UNDER ORDERS, EACH BY ITS LINE AND sha256 (%s; the papers` HEAD %s '
          'before the write)' % (ACT, E.utc(), pp_head[:8]), '', '## key | OPEN_TRAILS line | order | sha256']
    LP += ['  [%s] | :%d | %s | %s' % (r['key'], r['line'], r['order'] or '-', r['sha256'][:16]) for r in led]
    LP += ['', '### ### **[G3]: OPEN_TRAILS %d TO %d LINES ; LINES ENTERED %d AND THE HEAD, LEFT OUT %d (%s), NOT FOUND %d ; THE ORDERS %d, OPEN %d, '
           'TO %d, OPEN %d ; sha256 %s.**' % (nb, len(NLs) - 1, len(keep), len(left) - len(notfound), ', '.join(left) or 'none', len(notfound),
                                             len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa),
                                             sum(1 for o in oa.values() if o['status'] == 'OPEN'), E.sha(new_o)[:16])]
    E.put(OBANK, NL.join(LP) + NL)
    E.put(OJSON, json.dumps(dict(act=ACT, group='G3', at=E.utc(), pp_head=pp_head, rows=led, left_out=left, not_found=notfound,
                                 orders_before=[len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN')],
                                 orders_after=[len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN')], moved=moved,
                                 trail_sha256=E.sha(new_o)), ensure_ascii=False, indent=1) + NL)
    print(NL.join(LP))
    print('written OPEN_TRAILS.md in the papers` repository; the [G3] section of data/b773_fact_items_read.txt and .json; '
          'data/b773_orders_g3.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'g3' and argv[1] in ('dry', 'write'):
        return g3(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
