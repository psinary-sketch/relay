# -*- coding: utf-8 -*-
"""tools/b874_close.py -- b874, (R484)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

SET AT b874 component 6 (defects (c)): the carried copy held b873's page whole under b874's name. Written whole here from (R484)'s own lines
((2)(jd): "THE PAGE OF THE CLOSE TOOL AND THE FEET OF THE LEDGER-LINES TOOL ARE SET FROM THIS RULING'S OWN LINES, WRITTEN WHOLE, in the form of
b873's page, and no line of b873's own outcome is left standing in them"). b790's close (tools/b790_close.py) is read as a module, its helpers
and its scan arms used unchanged in what they read, its act-level names set to this act's at import; b855's keys tool is read for its
identifiers alone (the planted control of the identifier scan); the scans and the helpers below stand as b873 carried them. The page holds (10)
in its order, one disposition each, none silent; then (11)'s defaults as used, the read-backs, the events and defects, the expectations (N1)
to (N12) each on its own, (12) as this ruling gives it, (16) and (17) in plain words, and the root of (14). No opening run from source was
sent ((3)(e): the save under main FOUND), so no wait but the root's stands apart from the ceiling ((3)(a)). A bank not yet written prints NOT
YET WRITTEN, so that a dry run before the act's end runs to its foot. No line of a file of Schema/ZQ/OffZero/ is read or printed, and no
numeral of the box is written ((15)). Committed before any run.

  python -X utf8 -u tools/b874_close.py scans dry|bank
  python -X utf8 -u tools/b874_close.py closing dry|write
"""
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
import b874_worklist as K      # noqa: E402
import b855_keys as KT         # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C         # noqa: E402
import b874_ledgerlines as LL  # noqa: E402  (the feet's needles and (7)'s sentences, one source with the ledger line)
import b874_source_build as SB  # noqa: E402  (the facts of a run's artifact, read as text)

ACT = 'b874'
NL = '\n'
OPENING = '2027-01-01T23:09:28Z'   # ### the opening row, step 1 (relay 1327b1a1)
OPENING_ROW = '1327b1a1'
SCANS = 'b874_close_scans'
CLOSING = 'b874_closing.txt'
HOOK_BANK = 'data/b874_hook_refusals.txt'
GATED_AT = '40f68411'              # ### the gated repository's main at the act's start; it takes no file at this act ((15))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
V067, V066, V065, V064, V063 = 'v0.67', 'v0.66', 'v0.65', 'v0.64', 'v0.63'
TAG = LL.TAG
TIP = LL.TIP
MAIN_BEFORE = 'e3c0ed392506b5e1ae1212a1f6770fcfefc7e51e'   # ### main as b873 left it, the commit of v0.67, the branch's base
SAVE_AT = '48e0b2649045e1d60d96b4820ea9a8d731a038ae'       # ### the save under main the read of (3)(e) found, made by b871's opening run
BRANCH = 'push-b874-line'
REF_RUN = 53186145517              # ### b873's run from source at e3c0ed39, the reference of (5)(e)
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b874_relay_push-b874-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
RP = json.load(open(os.path.join(D, 'b874_price.json'), encoding='utf-8'))
CEIL_H = float(RP['ceiling_taken_h'])
CEIL_END = '2027-01-02T09:09:28Z'    # ### the opening row + 10 h, before the root`s wait
SEND_BY = RP['send_by_at_clock']     # ### the run of (5)(c) sent by (hour 5.00)
BACK_BY = RP['return_by_at_clock']   # ### that run back by (hour 9.40)
CLOSE_BY = RP['begin_close_at_clock']   # ### the close begun by (hour 9.76)
LS = 'SIDEExplicitFormula/Schema/ZQ/LastStep/'

GROUPS = (   # ### (4): the group, its words, its file, its item in the dispatch tool
    ('(4)(a)', 'THE SEVEN CONDITIONS, THE WINDOW BOUND AND THE LAST STEP STATED, [T](1)', LS + 'Conditions.lean', 'group_a'),
    ('(4)(b)', 'THE POLE SHAPE OF AN ENTIRE FUNCTION, [T](2)', LS + 'PoleShape.lean', 'group_b'),
    ('(4)(c)', 'THE FOUR CONDITIONS ON THE SIDE OF THE POLES AT THE CONTROL, [T](3)', LS + 'PoleSide.lean', 'group_c'),
    ('(4)(d)', 'THE SMOOTHED SUM, ITS MEASURABILITY AND ITS GROWTH, [T](4)', LS + 'Ramp.lean', 'group_d'),
    ('(4)(e)', 'THE TRANSFORM`S IDENTITY, [T](5)', LS + 'Transform.lean', 'group_e'),
    ('(4)(f)', 'THE SEVEN ASSEMBLED AND THE STATEMENT ON THE BOUND, [T](6)', LS + 'Assembled.lean', 'group_f'),
)
TARGET = ('group_a', 'group_b', 'group_c')   # ### the build's target, (4): the three groups (a) to (c)
STATEMENTS = (   # ### [T](1) to [T](6): the item, its group`s item, the seat's name(s), a note where the seat's name is not [T]'s
    ('[T](1)(i) the seven conditions', 'group_a', ('LastStepConditions',), ''),
    ('[T](1)(ii) the window bound', 'group_a', ('WindowBound',), ''),
    ('[T](1)(iii) the last step, a proposition', 'group_a', ('ArchiveLastStep',), ''),
    ('[T](2) the pole shape of an entire function not zero at 1', 'group_b', ('entire_pole_shape',), ''),
    ('[T](3)(i) the set and its membership', 'group_c', ('zqPosZeros', 'mem_zqPosZeros_iff'), ''),
    ('[T](3)(ii) the transform', 'group_c', ('PhiQ', 'PhiQ_eq'), ''),
    ('[T](3)(iii) the fourth condition', 'group_c', ('zqPosZeros_pos',), ''),
    ('[T](3)(iv) the fifth', 'group_c', ('PhiQ_diff',), ''),
    ('[T](3)(v) the sixth', 'group_c', ('zqPosZeros_iso',), ''),
    ('[T](3)(vi) the seventh, and a real point between 0 and 1', 'group_c', ('PhiQ_pole', 'zqPosZeros_real_lt_one'), ' ; the second`s binder form changed in the mend, the same proposition (events (16))'),
    ('[T](3)(vii) the four in one statement', 'group_c', ('zq_poleSide',), ''),
    ('[T](4)(i) κ real', 'group_d', ('kappa_real', 'kappaQ'), ''),
    ('[T](4)(ii) the smoothed sum', 'group_d', ('rampQ', 'GRampQ', 'gRampQ'), ' ; [T]`s GQ and gQ under the seat`s names GRampQ and gRampQ, the definitions as given'),
    ('[T](4)(iii) the condition of measurability', 'group_d', ('gRampQ_measurable',), ''),
    ('[T](4)(iv) the second condition', 'group_d', ('gRampQ_growth',), ''),
    ('[T](5) the transform`s identity, the third condition', 'group_e', (), ''),
    ('[T](6)(i) the seven at the control', 'group_f', (), ''),
    ('[T](6)(ii) the bound`s failure, the archive`s step granted', 'group_f', (), ''),
)
CONTROLS7 = (
    ('[T](7)(i) the conditions met by something', 'group_a', ('lastStepConditions_zero',), ''),
    ('[T](7)(ii) the bound a bound from above', 'group_a', ('windowBound_mono',), ''),
    ('[T](7)(iii) the set holds the zero to the right of the line', 'group_c', ('zqPosZeros_right_of_line',), ''),
    ('[T](7)(iv) the smoothed sum reads the coefficients', 'group_d', ('rampQ_lt_two',), ''),
)
TOOLS = (   # ### (2)(jd): the tool, the act it comes from, how it came, its dry run and its runs
    ('tools/b874_controls.py', 'b873', 'the fold`s carry, set to (R484)`s eight items, the cap 18 (events (14))', 'its controls before its first send ; each dispatch`s row committed before its send'),
    ('tools/b874_saves.py', 'b873', 'the fold`s carry, set back from the carry`s shift (events (8))', 'dry, then its read at step zero (data/b874_saves.txt) ; read again after (5)'),
    ('tools/b874_prints.py', 'b873', 'the fold`s carry', 'NOT RUN: the files differing of (5)(b) read by git diff at the kernel (events (18))'),
    ('tools/b874_print_comparison.py', 'b873', 'the fold`s carry, its reference set to b873`s run 53186145517 at e3c0ed39 and 3,005 at c59104f1 (defects (c))', 'its control form, 9 of 9, before its run'),
    ('tools/b874_remote_heads.py', 'b873', 'the fold`s carry', 'its controls ; run after the last push'),
    ('tools/b874_source_build.py', 'b873', 'the fold`s carry, its reference set at c59104f1 (defects (c))', 'its read of the run of (5)(c)'),
    ('tools/b874_route_read.py', 'b873', 'the fold`s carry, written again for (R484) at 62f1772d (events (11))', 'dry, then run at step zero (data/b874_route_read.txt)'),
    ('tools/b874_route_check.py', 'b873', 'the fold`s carry, its five readings written again for (R484)(5)(a) at b2f84575, tightened at f6258af0 (events (17))', 'dry, then written at 0f648568'),
    ('tools/b874_statements.py', 'b873', 'the fold`s carry, set to (6)(a)`s items at 82fd9331 and mended at 144b5506 (defects (c))', 'its controls 12 of 12, dry, then written while the run of (5)(c) went'),
    ('tools/b874_archive_statements.py', 'THIS ACT`S OWN', 'written with its planted control, committed at 479706d6 (events (10))', 'its control, then its read of (3)(i)'),
    ('tools/b874_seven_table.py', 'THIS ACT`S OWN', 'written with its planted controls, committed at 48a6fe7f (defects (b))', 'its controls 14 of 14, dry, then written while the run of (5)(c) went'),
    ('tools/b874_table.py', 'b873', 'the fold`s carry', 'its dry before its run'),
    ('tools/b874_close.py', 'b873', 'the fold`s carry, WRITTEN WHOLE from (R484) at component 6 (defects (c))', 'this page dry before written'),
    ('tools/b874_ledgerlines.py', 'b873', 'the fold`s carry, WRITTEN WHOLE for this act`s feet at component 6 (defects (c))', 'its dry before its write'),
    ('tools/b874_price.py', 'b873', 'the fold`s carry', 'dry, then run at step zero (data/b874_price.txt)'),
    ('tools/b874_worklist.py', 'b873', 'the fold`s carry, set at step zero (events (4))', 'read by the standing tools'),
    ('tools/b874_address_scan.py', 'b873', 'the fold`s carry, its notes set back (events (3), (5))', 'run at each commit by the one-call tool'),
    ('tools/b874_prepaths.py', 'b873', 'the fold`s carry', 'run at step zero'),
    ('tools/b874_repair_controls.py', 'b873', 'the fold`s carry, set back to b875, v1.40.35 and v0.68 (events (13))', 'run once at the kernel route'),
)
NOT_RUN = ('the keys tool, the registry tool, the re-pin reader, the builder, the Glossaries, the gate tools, the entry, the tool for ERRATA, the plan, '
           'the records tool, the READMEs tool and the levelling route ((2)(jd): "NO TOOL OF A PAPERS ACT IS RUN but the table tool")')
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED: data/b874_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b874-preroot in the relay, moved forward before each push ; push-b874-line in the kernel, pushed by the gate with --scratch at each group`s commit (events (15)) ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist set to (R484), the W list banked ; banked again when W_WORDS took the six new files (cda874cd)'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s drafts, waits and checks in the scratch folder, the runs` artifacts in the act`s run folder on the data volume, the mirror`s clone in a scratch folder outside every repository'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of the relay'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', '%(papers)s'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'AS (R484)(2)(jf) below'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2, straight after the opening row (data/b874_amendments.json)'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'AS (R484)(2)(jf) below ; the progress note written at the record close'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: the gated repository takes no file at this act ((15))'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: group (d) broke at dispatch 4 and was mended by the forward commit 0f648568, read green at dispatch 5 ; carried tools set by forward commits before their runs (defects (c)) ; no pushed commit rewritten'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the route check`s controls, the statements tool`s 12 of 12, the table tool`s 14 of 14, the comparison`s 9 of 9 ; the ledger tool`s planted feet ; this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'AS (R484)(2)(jf) below'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; no numeral of the box written ; the route check counts the box`s numerals and prints none'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', '%(stops)s'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R484)(2)(je) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted, no save deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: step zero whole before the first group, no opening run from source to wait on'),
    ('(R484)(2)(jd)', 'THE TOOLS', 'USED: as THE TOOLS above ; each under this act`s name and committed before its run ; the kernel route`s allowance set to the print list ; settings of five carried tools reached after step zero (defects (c))'),
    ('(R484)(2)(je)', 'THE PARTS BY (2)(af)', 'USED: the read of (3)(e), the read of (3)(i), each group in its order, the route check, the files differing and the send, the bank of statements and the table of the seven fields, '
     'the prints with the comparison, the tag, the list read again and the table, the ledger line ; each dispatch`s row committed before its send ; the kernel`s remote read before each kernel commit and push'),
    ('(R484)(2)(jf)', 'THE REPEATS, RESTATED ; THE TWO CALLS AFTER A SUMMARY', '%(summaries)s'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', '%(pcap)s'),
    ('over the ceiling', 'the order of (3)(c)', '%(over)s'),
    ('a dispatch not returned at the hour the table prints', 'read when it returns, nothing sent after it', '%(late)s'),
    ('a stop of any kind', '(2)(ae), no question', '%(stop)s'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: none met to this page'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('the list of (3)(e) refused, or the save under main NOT THERE', 'one line, the opening run from source', 'NOT USED: the list read at step zero, the save under main FOUND'),
    ('the mirror not reached for the read of (3)(i)', 'the fields as [T](1), NOT READ AT THE PIN, nothing asked', 'NOT USED: the mirror reached, 11 names of 11 found at the pin (events (10))'),
    ('a field that differs at the pin', 'the pinned text governs, both printed', 'USED: laplace, the window bound and the last step read DIFFERS in the spelling of names or in form, both texts printed whole (data/b874_seven_conditions.txt)'),
    ('a group`s dispatch other than green', 'one commit more, the dispatch again within the cap', 'USED once: group (d) BREAKS at dispatch 4, mended at 0f648568, KERNEL at dispatch 5'),
    ('a step that wants a premise', 'the group stops, printed and carried, no question', 'NOT USED: no step wanted a premise'),
    ('a statement stated otherwise than [T]', 'both printed with the reason', 'USED: the names GRampQ and gRampQ for [T]`s GQ and gQ, and the binder form of zqPosZeros_real_lt_one (events (16)), each printed beside its item'),
    ('an object of [T](0) at another line', 'both printed, the file governs', 'NOT USED: the route read found none at another line (data/b874_route_read.txt)'),
    ('a file differing beyond the allowance before the run', 'no run, no tag, the file named', 'NOT USED: none (events (18))'),
    ('the word not naming the tag', 'the run read, no tag', 'NOT USED: the word names v0.68 (events (1))'),
    ('an edit beyond the allowance, a dependency, the toolchain, the manifest, the workflow, a larger runner, a lower hold, a setting', 'not taken, one line, carried', 'NOT USED: none needed'),
    ('a carry the route refuses', 'an event, the tool written from its source', 'NOT USED: no carry refused'),
    ('the host`s restart flag set at a commit', 'an event, the act goes on ([W6])', 'NOT USED: the flag clear at every commit'),
)
LEADS = (
    ('(i)', 'THE POLE SHAPE', 'CHECKED AND USED: the order of the zero by the library`s analyticOrderAt_eq_natCast, E = (s − ρ)^n·g near ρ, the order finite by the identity theorem (PoleShape.lean :110 to :118) ; zq_zeros not called'),
    ('(ii)', 'THE POINT 1', 'CHECKED AND USED: polePhi as the divided slope of the numerator at 1 divided by −s, Complex.differentiableOn_dslope (PoleShape.lean :35, :69)'),
    ('(iii)', 'ISOLATED ZEROS', 'CHECKED AND USED: eventually_eq_zero_or_eventually_ne_zero with the identity theorem (PoleShape.lean :49) ; aE_zero_finite not called'),
    ('(iv)', 'κ REAL', 'CHECKED AND USED in its second form: the derivative along the real axis of a function real there, HasDerivAt.real_of_complex (Ramp.lean :48 to :51)'),
    ('(v)', 'MEASURABILITY', 'CHECKED AND STRUCK: neither continuity nor the floor`s measurability was used ; the seat found the ramp the pointwise limit of finite sums, each measurable, by measurable_of_tendsto_metrizable (Ramp.lean :106 to :111)'),
    ('(vi)', 'GROWTH', 'CHECKED AND USED: a term bounded by u_Q(n)·y², the sum by (Σ u_Q)·y², uQ_summable (Ramp.lean :122, :149, :150)'),
    ('(vii)', 'THE TERM`S TRANSFORM', 'NOT MET: group (4)(e) not begun'),
    ('(viii)', 'THE EXCHANGE', 'NOT MET: group (4)(e) not begun'),
    ('(ix)', 'E′/E AND Z_Q′/Z_Q', 'NOT MET: group (4)(e) not begun'),
    ('(x)', 'THE SAVE UNDER MAIN', '%(lead_x)s'),
)
NOT_TAKEN = (
    'A file that stands at v0.67 beyond the allowance of (4)(g): not taken up ; none edited, the print list alone ((12), (15)).',
    'README.md: not taken up ((12), (15)).',
    'The workflow`s file: not taken up ; not edited ((12), (15)).',
    'A sentence of a paper, an edition or an entry at the gate: not taken up ; the gated repository took no file ((12), (15)).',
    'A record or a version at Zenodo: not taken up ; no call went to Zenodo ((12), (15)).',
    'The delete of a save: not taken up ; no save deleted by the seat or a tool ((12), (15)).',
    'The hold, the cap of restarts and the size of a part: not taken up ; each stands as it was ((12), (15)).',
    'An import of the archive or of a file of it: not taken up ; no file of the mirror entered a repository ((12), (15)).',
    'A proof of the archive`s last step: not taken up ; ArchiveLastStep stands as a proposition, neither proved nor assumed, and no statement of this commit takes it as a premise ((12)).',
    'A statement of any group about ζ or an L-function: not taken up ((12)).',
)
LEFT = (
    'THE GROUPS (4)(e) AND (4)(f), NOT BUILT AT THIS ACT: for a Lean act under its own ruling where the author chooses one, opened on the files this act banks ; the navigator expects the transform`s identity to be that act`s whole matter ((12)).',
    'THE SAME SEVEN CONDITIONS AT THE FIELD`S ZETA FUNCTION: a lead until read at the pin (the archive`s poleData at poleData.lean :248, data/b874_archive_statements.txt :46, read as a statement) ; no act of this kernel ordered ((12)).',
    'THE ARCHIVE`S BOUND AT ζ OR AT A CHARACTER: the archive`s, and no matter of this kernel ((12)).',
    'THE EXPONENTS ABOVE 1/2: left with the navigator`s reason ([W62]), the author`s to order ((12)).',
    'THE PAPERS ACT that writes what b871, b872, b873 and this act built into the papers that tell them, the paper this act serves at its Section 4 among them, with the rows that cite SIDE-explicit-formula set to the newest tag: under its own ruling after the navigator`s whole read of each paper ([W48], (12)).',
    'THE README OF SIDE-explicit-formula, its rows and its dated line, whose line :7 names the tag v0.63: with that papers act ((12)).',
    'THE SUCCESSOR OF SEED 18, whether it promotes: the author`s to rule ((9), (12)).',
    'THE FIVE PLACES b869`s gate set beside its items (data/b869_gate_read_EPS.txt :63 to :72): with the navigator, for the next papers act ((12)).',
    'THE ROWS OF THE TABLE OF DROPPED HYPOTHESES THAT STAY NOT DECIDED AFTER b873, AND ITS TWO GROUPS NOT BEGUN: with the navigator, as (R483)(12) and b873`s closing leave them (data/b873_closing.txt :203, :204) ((12)).',
    'THE ACT ROOTS of b864, b866, b867, b868, b869, b870, b871, b872 and b873, and of this act: not made at their closes and not ordered here ((12)).',
    'WHAT (R480)(12) AND THE RULINGS IT NAMES LEAVE: stands as written there (data/b870_ferry.txt) ((12)).',
)


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R484)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b874_close.py scans)' % (ACT, C.utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s' % ACT,
         '### own pass; the identifier scan by the gate`s kinds, the host`s folders by hostmask`s count, the profile`s folder by its long and short names,',
         '### and a profile path in its drive or shell form (b790`s arms, read from tools/b790_close.py unchanged). By place, line and kind alone. The',
         '### hook`s own bank (%s) is among the banks: the hook wrote it at each refusal.' % HOOK_BANK, '', '## THE CONTROLS FIRST']
    L += ['  %-150s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED') for w, v in ctl]
    L += ['', '## THE BANKS: bank | bytes | lines | struck | stems | excepted | identifier kinds | host forms | profile name | profile paths']
    L += ['  %-56s %9d %6d | %d | %d | %d | %s | %d | %d | %d' % (r['bank'], r['bytes'], r['lines'], r['struck'], r['stems'], r['excepted'],
                                                                  ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in rows]
    L += ['', '## THE FERRY HITS, BY PLACE (bank :line col, the label; each read by hand)']
    L += ['  %s :%d col %d  %s' % h for h in hits] or ['  NONE']
    L += ['', '## THE BANKS WITH AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME OR A PROFILE PATH: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in nk) or 'NONE')]
    v = '### ### **THE SCANS: BANKS %d ; FERRY HITS %d ; IDENTIFIER KINDS %d BANKS ; HOST FORMS %d ; PROFILE NAME %d ; PROFILE PATHS %d IN %d BANKS ; CONTROLS %d OF %d AS WANTED ; %d s ; %s.**' % (
        len(rows), len(hits), sum(1 for r in rows if r['kinds']), sum(r['host'] for r in rows), sum(r['profile'] for r in rows),
        sum(r['ppath'] for r in rows), sum(1 for r in rows if r['ppath']), sum(1 for _w, x in ctl if x), len(ctl), int(time.time() - t0),
        ('WRITTEN' if mode == 'bank' else 'DRY, NOTHING WRITTEN') if ok else 'A CONTROL NOT AS WANTED, NOTHING WRITTEN')
    L += ['', v]
    text = NL.join(L) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text):
        sys.exit('### THE SCANS BANK WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME OR A PROFILE PATH -- NOTHING PRINTED OR WRITTEN')
    print(text)
    if mode != 'bank' or not ok:
        return 0 if ok else 1
    with open(os.path.join(D, SCANS + '.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    with open(os.path.join(D, SCANS + '.json'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=C.utc(), controls=[dict(what=w, ok=x) for w, x in ctl], rows=rows,
                                hits=[dict(bank=a, line=b, col=c, label=d) for a, b, c, d in hits], verdict=v), indent=1, ensure_ascii=False) + NL)
    print('written data/%s.txt and .json' % SCANS)
    return 0


def has(name):
    return os.path.isfile(os.path.join(D, name))


def lines_of(name):
    return C.rd(name).replace('\r', '').split(NL) if has(name) else []


def foot(name):
    return C.foot(name).replace('### ### ', '') if has(name) else 'NOT YET WRITTEN'


def tagged(names, rx):
    out = []
    for n in names:
        out += [m.group(1) for m in (re.match(rx, l) for l in lines_of(n)) if m]
    return out


def act_root():
    r = [l for l in lines_of('act_roots.txt') if (' %s ' % ACT) in l[:40] or l.startswith(ACT)]
    return r[-1].strip() if r else 'NOT MADE (not ordered by (R484))'


def kg(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return (r.stdout or '').replace('\r', '')


def dispatches():
    rows = C.jl('b874_dispatch_rows.json')
    return dict((r['n'], r) for r in rows if r.get('kind') == 'read'), dict((r['n'], r) for r in rows if r.get('kind') == 'dispatch')


def kernel_backs():
    steps = C.jl('%s_steps.json' % ACT)['rows']
    kc = [r['commit'] for r in steps if r['repo'] == 'SIDE-explicit-formula']
    tags = (V067, V066, V065, V064, V063, TAG)
    r = subprocess.run(['git', '-C', EF, 'ls-remote', 'origin', 'refs/heads/main', 'refs/heads/%s' % BRANCH] + ['refs/tags/%s^{}' % t for t in tags],
                       capture_output=True, text=True)
    rem = dict((l.split()[1], l.split()[0]) for l in (r.stdout or '').split(NL) if len(l.split()) == 2)
    got = dict(main=rem.get('refs/heads/main'), branch=rem.get('refs/heads/%s' % BRANCH))
    for t in tags:
        got[t] = rem.get('refs/tags/%s^{}' % t)   # ### each tag peeled
    got['tag'] = got[TAG]
    rows = []
    for c in kc:
        at = [n for n, x in (('main', got['main']), (BRANCH, got['branch'])) if x and subprocess.run(['git', '-C', EF, 'merge-base', '--is-ancestor', c, x], capture_output=True).returncode == 0]
        rows.append((c, ('UNDER THE REMOTE ' + ' AND '.join(at)) if at else 'NOT AT THE REMOTE'))
    return got, ('read' if r.returncode == 0 else 'FAILED exit %d' % r.returncode), rows


def saves_readings():
    """each reading of data/b874_saves.txt: (its head line, [entries], its foot)"""
    t = C.rd('b874_saves.txt') if has('b874_saves.txt') else ''
    out = []
    for part in t.split('## THE READING OF ')[1:]:
        P = part.split(NL)
        ents = []
        for l in P:
            m = re.match(r'^    (\S+) \| (kernel-build-\S+) \| (\d+) \| (\S+) \| (\S+)', l)
            if m:
                ents.append(dict(ref=m.group(1), key=m.group(2), size=int(m.group(3)), made=m.group(4), last=m.group(5)))
        ft = [l for l in P if l.startswith('### ### ')]
        out.append(('THE READING OF ' + P[0], ents, ft[-1].replace('### ### ', '') if ft else 'NO FOOT'))
    return out


def decls():
    """every declaration of the bank's section (i), by its file head and its row '  [n] <keyword> <name> -- :a-:b'"""
    S = C.rd('b874_statements.txt') if has('b874_statements.txt') else ''
    out = {}
    cur = None
    for l in S.split('## (i) EVERY DECLARATION', 1)[-1].split(NL) if '## (i) EVERY DECLARATION' in S else []:
        m = re.match(r'^### (SIDEExplicitFormula/\S+\.lean) -- ', l)
        if m:
            cur = m.group(1)
            continue
        m = re.match(r'^  \[\d+\] (?:theorem|def|lemma|abbrev|noncomputable def|structure|instance) (\S+) -- :(\d+)-:\d+$', l)
        if m and cur:
            out.setdefault(m.group(1), (cur, m.group(2)))
    return out


def named(DC, rows, begun):
    out = []
    for what, it, names, note in rows:
        if it not in begun:
            out.append('    %s: NOT COMPILED: group %s NOT BEGUN at this act ((3)(c), no miss)' % (what, it[-1]))
            continue
        f = [(n, DC[n]) for n in names if n in DC]
        out.append('    %s: %s -- %s%s' % (what, 'COMPILED AS GIVEN' if len(f) == len(names) and names else 'NOT FOUND IN THE BANK: %s' % ', '.join(n for n in names if n not in DC),
                                           ' ; '.join('%s (%s :%s)' % (n, x[0].rsplit('/', 1)[-1], x[1]) for n, x in f), note))
    return out


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    kr, khow, krows = kernel_backs()
    W_, A = C.waits()
    sc = foot(SCANS + '.txt')
    rh = foot('b874_remote_heads.txt')
    ev = tagged(('b874_events.txt',), r'^ +\((\d+)\) ')
    df = tagged(('b874_defects.txt',), r'^ +\(([a-z]+)\) ')
    rootw = [w for w in W_ if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    qasked = [a for a in A if a['headers'] and ROOT_HEADER not in a['headers']]
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    sch = re.search(r'\((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ); tools/b874_close.py scans\)', (lines_of(SCANS + '.txt') or [''])[0])
    begun = sch.group(1) if sch else now
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s == 'NOT AT THE REMOTE']
    reads, sends = dispatches()
    item = lambda it: [n for n in sorted(sends) if sends[n]['item'] == it or it in sends[n]['item'].split('+')]   # noqa: E731
    begun_g = set(it for _g, _w, _p, it in GROUPS if item(it))
    run_n = (item('run') or [None])[-1]
    run = reads.get(run_n)
    led = C.jl('b874_ledgerlines.json') if has('b874_ledgerlines.json') else {}
    out = led.get('outcome') or 'NOT YET SET'
    SR = saves_readings()
    DC = decls()
    cmpt = C.rd('b874_print_comparison.txt') if has('b874_print_comparison.txt') else ''
    sbt = C.rd('b874_source_build.txt') if has('b874_source_build.txt') else ''
    pr = re.findall(LL.RX_PRINTS, cmpt)
    so = re.findall(LL.RX_SOURCE, sbt)
    ro = re.findall(LL.RX_ROUTE, C.rd('b874_route_check.txt')) if has('b874_route_check.txt') else []
    s7 = re.findall(LL.RX_SEVEN, C.rd('b874_seven_conditions.txt')) if has('b874_seven_conditions.txt') else []
    ar = re.findall(LL.RX_ARCH, C.rd('b874_archive_statements.txt')) if has('b874_archive_statements.txt') else []
    kcap = C.rd(LL.KCAP) if has(LL.KCAP) else ''
    tagdone = re.findall(LL.RX_TAG, kcap)
    caps_pp = [f for f in os.listdir(D) if f.startswith('b874_PLACE-papers_') and f.endswith('_push_out.txt')]
    tag_cut = bool(kr.get('tag')) and kr['tag'].startswith(TIP)
    runf = SB.run_facts(int(run['run']), SB.ACT_DIR) if run else None
    bmin = runf['mins'] if runf else None
    ksteps = [r for r in C.jl('%s_steps.json' % ACT)['rows'] if r['repo'] == 'SIDE-explicit-formula']
    d1 = reads.get(1) or {}
    c1 = d1.get('cache') or {}
    sr0 = SR[0][2] if SR else ''
    nlines = lambda p: len(kg('show', '%s:%s' % (TIP, p)).split(NL)) - 1   # noqa: E731
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R484)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b874_close.py closing)' % (ACT, now), '',
         '### The ruling (R484), delivered as one file, 105,612 bytes, sha256 f469cdde8ff0f1fe (data/b874_ferry.txt ; its texts data/b874_texts.txt).',
         '### The opening row relay %s at %s ; the ceiling %.0f h ((3)(a), data/b874_price.txt), ending %s before the root`s wait ;'
         ' the run of (5)(c) sent by %s and back by %s ; the close begun by %s ;' % (OPENING_ROW, OPENING, CEIL_H, CEIL_END, SEND_BY, BACK_BY, CLOSE_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((10)), EACH APART: run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the wait on an opening run from source: NONE, no such run sent ((3)(e)) ; '
         'the root`s wait %s ; the close begun at %s (hour %.2f), the scans of the close, its first run.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED AT THIS PAGE',
             begun, C.hours(OPENING, begun)),
         '### THE WAITS ON THE RUNS, each from its send to its read row, each counted inside the ceiling: ' + ' ; '.join(
             'dispatch %d %s to %s, %.2f h' % (n, sends[n]['at'][11:19], reads[n]['at'][11:19] if n in reads else 'NOT READ',
                                               C.hours(sends[n]['at'], reads[n]['at']) if n in reads else -1.0) for n in sorted(sends)), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b873 ((1)): TAKEN: its last push capture, the scan appends of its closing commits and its hook`s refusals, each with this act`s opening row (%s) ; '
         'its act root NOT THERE (not made at its close, not ordered)' % OPENING_ROW,
         '  THE CORRIGENDUM ((1)): ' + foot('b874_corrigendum.txt')[:300],
         '    the lines (ov) to (oz) entered in this act`s corrigendum bank (data/b874_corrigendum.txt) with row (191) of data/b675_corrigenda.txt, in no ledger of the papers, open to the author`s strike',
         '  THE TOOLS OF (2)(jd), each with the act it comes from, how it came and its dry run:']
    G += ['    %s, from %s, by %s ; %s' % t for t in TOOLS]
    G += ['  THE READ OF (3)(e) (data/b874_saves.txt, its first reading): %s' % (SR[0][2] if SR else 'NOT YET WRITTEN'),
          '    THE OPENING RUN FROM SOURCE: NOT SENT, the save under main FOUND at 48e0b264 ; dispatch 1 restored it: matched %s, by prefix %s, files before %s' % (
              (c1.get('matched') or '-')[-40:][:8], c1.get('by_prefix'), c1.get('files_before')),
          '  THE READ OF (3)(i) (data/b874_archive_statements.txt): %s' % foot('b874_archive_statements.txt'),
          '    each of the four statements of [T] and the seven names beside them FOUND at the pin 3c2640f ; the mirror`s head the pin ; the licence NOT FOUND over the tree (the bank`s :82)',
          '  THE LIST OF NEW FILES OF (3)(g) (data/b874_new_files.txt): six files, (4)(a) to (4)(f) in Schema/ZQ/LastStep/, four written',
          '  THE ROUTE READ OF (3)(h) (data/b874_route_read.txt): ' + foot('b874_route_read.txt') + ' ; no object of [T](0) at another line or reading otherwise',
          '  EACH GROUP OF (4):']
    for g, what, path, it in GROUPS:
        ns = item(it)
        if not ns:
            G.append('    %s %s: NOT BEGUN ((3)(c), no miss) ; %s not written in the kernel' % (g, what, path))
            continue
        cms = sorted(set((sends[n].get('sha') or '')[:8] for n in ns))
        G.append('    %s %s: BUILT, %s, %d lines at %s ; commits %s ; dispatches %s, the last %s' % (
            g, what, path, nlines(path), TIP, ', '.join(cms), ', '.join(str(n) for n in ns), reads[ns[-1]]['verdict'] if ns[-1] in reads else 'NOT READ'))
    G += ['  EACH STATEMENT OF [T](1) TO [T](6), BY THE SEAT`S NAMES:']
    G += named(DC, STATEMENTS, begun_g)
    G += ['  EACH CONTROL OF [T](7):']
    G += named(DC, CONTROLS7, begun_g)
    G += ['    [T](7)(v) the files differing: as (5)(b) below',
          '  THE DISPATCHES, %d of the cap 18 (groups %d of 16):' % (len(sends), sum(1 for n in sends if sends[n]['item'].startswith('group_')))]
    for n in sorted(sends):
        s, r = sends[n], reads.get(n)
        G.append('    dispatch %d, %s, licence %s, sent %s at %s, built %s, the restore %s, the save %s: %s' % (
            n, s['item'], ('data/b874_ferry.txt :%s' % (s.get('licence') or {}).get('line')) if isinstance(s.get('licence'), dict) else s.get('licence'), s['at'], s.get('at_ref'),
            (s.get('sha') or '')[:8], s.get('restore'), s.get('save'),
            ('run %s, %s, run %s min, build %s min' % (r['run'], r['verdict'], r.get('run_min'), r.get('build_min'))) if r else 'run %s NOT READ AT THIS PAGE' % s.get('run')))
        if r:
            ck = r.get('cache') or {}
            G.append('      the cache`s record: hit %s ; matched %s ; files before %s ; restored %s ; from source %s ; save %s ; saved %s ; save input %s' % (
                ck.get('hit'), (ck.get('matched') or '-')[-40:][:8], ck.get('files_before'), ck.get('restored'), ck.get('from_source'), ck.get('save'), ck.get('saved'), ck.get('save_input')))
    G += ['  THE ROUTE CHECK OF (5)(a) (data/b874_route_check.txt): ' + foot('b874_route_check.txt'),
          '  THE FILES DIFFERING OF (5)(b) (data/b874_events.txt (18)): A Conditions.lean, PoleShape.lean, PoleSide.lean, Ramp.lean in Schema/ZQ/LastStep/ ; M print_targets.txt ; nothing else, by git diff --name-status --no-renames e3c0ed39 %s' % TIP]
    G += ['  THE RUN OF (5)(c) (data/b874_source_build.txt): ' + (('; '.join(so[0])) if so else 'NOT YET WRITTEN')]
    G += ['    ' + l for l in lines_of('b874_source_build.txt') if l.startswith(('## THE VERDICT', '## THE LINE', '## THE STOPS', '## THE RESTARTS', '## THE PARTS'))]
    if runf:
        G.append('    the parts: %s ; chunks %d ; stops %d ; restarts %d ; LOW %s MB ; %s' % (
            ' | '.join(runf['parts']) or 'one part', runf['chunks'], len(runf['stops']), len(runf['restarts']), runf['low'], (runf['completed'] or ['no COMPLETED line'])[-1]))
    G += ['  THE PRINTS BY NAME AND THE COMPARISON OF (5)(e) (data/b874_print_comparison.txt, beside b873`s run %d): %s' % (REF_RUN, foot('b874_print_comparison.txt'))]
    G += ['    ' + l for l in lines_of('b874_print_comparison.txt') if l.startswith(('  names in both', '  ONLY IN', '  THE LIST DIFFERS'))][:60]
    G += ['  THE TAG ((5)(f)): %s' % (
        ('CUT: %s at %s, peeled at the remote %s ; main at the remote %s, brought forward from e3c0ed39 ; v0.67 at %s, v0.66 at %s, v0.65 at %s, v0.64 at %s, v0.63 at %s, unmoved ; push capture: %s' % (
            TAG, TIP, (kr.get('tag') or '')[:8], (kr.get('main') or 'UNREAD')[:8], (kr.get(V067) or 'UNREAD')[:8], (kr.get(V066) or 'UNREAD')[:8], (kr.get(V065) or 'UNREAD')[:8],
            (kr.get(V064) or 'UNREAD')[:8], (kr.get(V063) or 'UNREAD')[:8], 'DONE, main and 1 tag pushed and read back' if tagdone else 'NO DONE LINE')) if tag_cut else
        'NOT CUT: %s ; main at the remote %s' % (('the run ' + so[0][2]) if so and not so[0][2].startswith('AS') else
                                                ('the comparison ' + pr[0][4]) if pr and not pr[0][4].startswith('AS') else 'not reached at this page', (kr.get('main') or 'UNREAD')[:8]))]
    G += ['  THE BANK OF STATEMENTS OF (6)(a) (data/b874_statements.txt): ' + foot('b874_statements.txt'),
          '    with the tag, data/b874_statements_tagged.txt: ' + foot('b874_statements_tagged.txt'),
          '  THE TABLE OF (6)(c) (data/b874_seven_conditions.txt): ' + foot('b874_seven_conditions.txt'),
          '    the seven compiled at the control, by number: 1 (meas), 2 (growth), 4 (pos), 5 (diff), 6 (iso), 7 (pole) ; not compiled at this act: 3 (laplace)',
          '  THE READ OF (6)(b) (data/b874_saves.txt, its last reading): %s' % (SR[-1][2] if len(SR) >= 2 else 'NOT YET WRITTEN')]
    main_save = [e for e in (SR[-1][1] if len(SR) >= 2 else []) if e['ref'] == 'refs/heads/main' and e['key'].endswith(SAVE_AT)]
    bsaves = [e for e in (SR[-1][1] if len(SR) >= 2 else []) if e['ref'] == 'refs/heads/%s' % BRANCH]
    G += ['    the saves under the act`s branch: %s' % (' ; '.join('%s %d bytes, last read %s' % (e['key'][-40:][:8], e['size'], e['last']) for e in bsaves) or 'NONE IN THE LIST'),
          '  FOR THE ACT AFTER, ONE LINE ((6)(b)): %s' % (
              ('the save under main stands at 48e0b264, %d bytes, last read %s, the list %s beside the platform`s limit of 10 GB ; main`s head%s stands three tags above '
               'that save, and a build restored from it rebuilds what changed above it, as this act`s first dispatch did (restored by prefix, its files before 4448) ; the '
               'next act that writes Lean may therefore open on that save where its list shows it standing.' % (
                   main_save[0]['size'], main_save[0]['last'], (re.search(r'ENTRIES \d+, [\d.]+ MB', SR[-1][2]) or re.search('', '')).group(0), ', at the tag,' if tag_cut else ''))
              if main_save else ('THE SAVE UNDER MAIN AT 48e0b264 NOT IN THE LAST LIST: left by the platform`s own hand, no fault of the act ; the next act that writes Lean opens with a run from source at main that saves'
                                 if len(SR) >= 2 else 'NOT YET READ')),
          '  THE TABLE OF (17) (data/b874_deposited_beside_inside.txt): %s' % (
              ('DRAWN: ' + foot('b874_table.txt')) if has('b874_deposited_beside_inside.txt') else ('NOT DRAWN: no tag cut, b873`s table stands' if not tag_cut else 'NOT YET DRAWN')),
          '    ' + ((foot('b874_deposited_beside_inside.txt')) if has('b874_deposited_beside_inside.txt') else '-'),
          '  THE SENTENCE OF (7)(%s): "%s"' % (out, LL.SENT['a'] if out == 'a' else (LL.SENT['b_head'] + ' ' + LL.SENT['b_tail']) if out == 'b' else 'NOT YET SET'),
          '    group (4)(d), the smoothed sum: %s ; group (4)(e), the transform`s identity: %s ; group (4)(f), the seven assembled: %s' % (
              ('BUILT. "%s"' % LL.SENT['d']) if 'group_d' in begun_g else 'NOT BEGUN', ('BUILT' if 'group_e' in begun_g else 'NOT BEGUN'), ('BUILT' if 'group_f' in begun_g else 'NOT BEGUN')),
          '    the read of (3)(i): "%s"' % LL.READ3I,
          '  THE LEDGER LINE OF (9): ' + foot('b874_ledgerlines.txt'),
          '    the papers` push: %s' % (', '.join(caps_pp) or 'NOT YET PUSHED'),
          '    no line of BIBLIOGRAPHY, ERRATA, FINDINGS or REGISTRY written ((9)) ; the line of the successor of Seed 18 (EMERGING_RESEARCH_PROGRAMMES.md :121) not rewritten and given no line beneath it',
          '  THE CORRIGENDUM LINES (ov) TO (oz): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: BANKED at data/b874_author_words.txt before any clause resting on one, with the opening word verbatim and its time ; the word NAMES THE TAG v0.68: YES (events (1)) ; none struck',
          '  THE LEADS OF [T](8):']
    lead_x = ('CHECKED AND USED: dispatch 1 matched the save at %s by prefix %s, files before %s' % (
        (c1.get('matched') or '-')[-40:][:8], c1.get('by_prefix'), c1.get('files_before')) if c1.get('restored') and (c1.get('matched') or '').endswith(SAVE_AT) else 'NOT MET')
    G += ['    %s %s: %s' % (a, b, c % dict(lead_x=lead_x) if '%(' in c else c) for a, b, c in LEADS]
    G += ['  THE LIST OF (3)(d): data/b874_writes_after_lock.txt, banked at step zero ; at a record close it runs from the opening row',
          '  THE SEAT`S PRICE FOR A GROUP NOT BUILT: group (4)(e), the transform`s identity, NOT BEGUN: its Lean drafted from [T](5) and the leads (vii) to (ix), one dispatch of some 5 minutes '
          'with the restore on and a read, more than one where the exchange of sum and integral wants mends ; group (4)(f) after it, one dispatch',
          '  THE TOOLS NAMED NOT RUN: ' + NOT_RUN,
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    sm = [re.search(r'\((\d+)\) THE SUMMARY at :(\d+) \((\S+)\): THE SEAT`?\'?S \[(CLOSE|CLAIM)', l) for l in lines_of('b874_events.txt')]
    sm = [m for m in sm if m]
    dm = [re.search(r'^ +\(([a-z]+)\) .*THE CHAIN READ NOT THE NEXT CALL AFTER A SUMMARY\. The boundary at :(\d+) \((\S+)\)', l) for l in lines_of('b874_defects.txt')]
    dm = [m for m in dm if m]
    summaries = 'the summaries met where a bank enters one: ' + (' ; '.join(
        [':%s (%s) %s (events (%s))' % (m.group(2), m.group(3), 'HELD' if m.group(4) == 'CLOSE' else 'NOT HELD, the chain read not the next call', m.group(1)) for m in sm] +
        [':%s (%s) NOT HELD, the chain read not the next call (defects (%s))' % (m.group(2), m.group(3), m.group(1)) for m in dm]) or 'none entered') + \
        ' ; the act`s other boundaries entered in no bank, each read by the chain read (data/b874_closing.txt names none of them HELD)'
    papers = ('USED: the ledger line in one papers commit (1611e28f, its phase component 6, as b873`s 202112ba), its step row committed before the push, pushed and read back (%s)' % ', '.join(caps_pp)
              if caps_pp else 'NOT USED to this page: no papers commit')
    stops = [l for l in lines_of('b874_events.txt') if 'STOP' in l[:120] and re.match(r'^ +\(\d+\) ', l)]
    stop_w = ('USED: %s' % ' ; '.join(re.match(r'^ +\((\d+)\)', l).group(1) for l in stops)) if stops else 'NOT USED: no stop of the act met to this page'
    dd = dict(papers=papers, summaries=summaries, stops=stop_w)
    G += ['  %-14s %-62s %s' % (a, b, c % dd if '%(' in c else c) for a, b, c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED']
    root_d = ('NOT USED: the root answered at %s ; read at (14)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    late = ('USED: %s not read at this page' % ', '.join('dispatch %d' % n for n in sorted(set(sends) - set(reads)))) if set(sends) - set(reads) else \
        'NOT USED: every dispatch read when it returned'
    over = 'USED: the page past the ceiling' if run_h > CEIL_H else 'NOT REACHED: the page at hour %.2f of %.0f' % (run_h, CEIL_H)
    pcap = 'USED: the papers` push capture read masked before its stage' if caps_pp else 'NOT USED: no papers capture to this page'
    G += ['  %-62s -> %-48s %s' % (a, b, c % dict(root=root_d, late=late, over=over, pcap=pcap, stop=stop_w) if '%(' in c else c) for a, b, c in DEFAULTS]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  SIDE-explicit-formula: remote main %s, %s %s, %s %s, %s (%s) ; the act`s commits %d (%s) ; under a remote head %d ; main local %s' % (
        (kr.get('main') or 'UNREAD')[:8], BRANCH, (kr.get('branch') or 'UNREAD')[:8], TAG, (kr.get('tag') or 'ABSENT')[:8],
        ', '.join('%s %s' % (t, (kr.get(t) or 'UNREAD')[:8]) for t in (V067, V066, V065, V064, V063)), khow, len(krows),
        ', '.join(r['commit'][:8] for r in ksteps), sum(1 for _c, s in krows if s != 'NOT AT THE REMOTE'), kg('rev-parse', 'main').strip()[:8]))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes no file at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b874_events.txt) ; defects %d (data/b874_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b874_hook_refusals.txt') if l.strip()])), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN (each a test in its Lean ; the third to the sixth controls in their mathematics)']
    hits_bank = [l for l in lines_of(SCANS + '.txt') if l.startswith('### ### ')]
    R = ro[0] if ro else ('-',) * 9
    S7 = s7[0] if s7 else ('-',) * 5
    AR = ar[0] if ar else ('-',) * 5
    d3 = reads.get(3) or {}
    d5 = reads.get(5) or {}
    ps = kg('show', '%s:%sPoleShape.lean' % (TIP, LS))
    ps_imports = [l for l in ps.split(NL) if l.startswith('import ')]
    ps_code = re.sub(r'/-.*?-/', '', ps, flags=re.S)
    ps_control = sorted(set(re.findall(r'\b(aE|zqFn|cQ|uQ|negAE|PhiQ|zqPosZeros|lam)\b', ps_code)))
    zeros_calls = [l.strip() for l in lines_of('b874_route_check.txt') if 'ABOUT THE ZEROS' in l]
    n10 = sum(nlines(p) for _g, _w, p, it in GROUPS if it in TARGET)
    G += ['  (N1) %s -- the list at step zero: %s ; no opening run from source sent ; dispatch 1 restored %s by prefix %s, files before %s' % (
              'HOLDS' if ('AT 48e0b264: FOUND' in sr0 and not item('opening_source') and c1.get('restored') and (c1.get('matched') or '').endswith(SAVE_AT)
                          and str(c1.get('files_before')) not in ('None', 'none', '0')) else 'DOES NOT HOLD',
              sr0[:120] or '-', (c1.get('matched') or '-')[-40:][:8], c1.get('by_prefix'), c1.get('files_before')),
          '  (N2) %s -- the four statements found at 3c2640f: names %s, found %s ; the table: SAME %s, DIFFERS %s of %s rows (laplace, the window bound and the last step read DIFFERS '
          'in the spelling of names or in form, data/b874_seven_conditions.txt)' % (
              'HOLDS' if AR[0] == AR[1] and S7[2] == '0' else 'DOES NOT HOLD', AR[0], AR[1], S7[1], S7[2], S7[0]),
          '  (N3) %s -- group (a) %s at its first dispatch ; its statements and its two controls COMPILED AS GIVEN (above)' % (
              'HOLDS' if d1.get('verdict') == 'KERNEL' and all(n in DC for n in ('LastStepConditions', 'WindowBound', 'ArchiveLastStep', 'lastStepConditions_zero', 'windowBound_mono')) else 'DOES NOT HOLD', d1.get('verdict')),
          '  (N4) %s -- group (b) %s at its first dispatch ; PoleShape.lean`s imports %s ; names of the control in its code: %s' % (
              'HOLDS' if (reads.get(2) or {}).get('verdict') == 'KERNEL' and ps_imports and all(l.startswith('import Mathlib') for l in ps_imports) and not ps_control else 'DOES NOT HOLD',
              (reads.get(2) or {}).get('verdict'), ', '.join(l[7:] for l in ps_imports), ', '.join(ps_control) or 'none'),
          '  (N5) %s -- group (c) %s at its first dispatch ; the calls about the control`s zeros, each of [T](0) or allowed by (5)(a): %s' % (
              'HOLDS' if d3.get('verdict') == 'KERNEL' and zeros_calls and all('allowed' in z for z in zeros_calls) else 'DOES NOT HOLD', d3.get('verdict'), ' | '.join(zeros_calls) or 'none read'),
          '  (N6) %s -- group (d) BREAKS at dispatch 4, KERNEL at dispatch 5 after the mend ; kappa_real among its statements: %s' % (
              'HOLDS' if d5.get('verdict') == 'KERNEL' and 'kappa_real' in DC else 'DOES NOT HOLD', 'kappa_real' in DC),
          '  (N7) %s -- group (e) %s by the hour of (3)(c) ; its file`s length NOT TESTED, the group not begun' % (
              'HOLDS' if 'group_e' not in begun_g else 'NOT TESTED', 'NOT BEGUN' if 'group_e' not in begun_g else 'BEGUN'),
          '  (N8) %s -- %s' % ('HOLDS' if R[8] == 'YES' and all(x == 'NO' for x in R[3:8]) else 'DOES NOT HOLD', foot('b874_route_check.txt')),
          '  (N9) NOT TESTED -- group (4)(f) not begun',
          '  (N10) %s -- the three groups of the target take %d lines (Conditions.lean, PoleShape.lean and PoleSide.lean at %s) against 240 to 520' % ('HOLDS' if 240 <= n10 <= 520 else 'DOES NOT HOLD', n10, TIP),
          '  (N11) %s -- run %s %s, restarts %s, the build %s min ; %s ; the tag %s at the remote %s, main at the remote %s' % (
              ('HOLDS' if so and so[0][2].startswith('AS') and pr and pr[0][4].startswith('AS') and tag_cut and (kr.get('main') or '').startswith(TIP) else 'DOES NOT HOLD') if run else 'NOT TESTED',
              (run or {}).get('run'), (run or {}).get('verdict'), len(runf['restarts']) if runf else '-', '%.1f' % bmin if bmin is not None else '-', foot('b874_print_comparison.txt')[:200],
              TAG, (kr.get('tag') or 'ABSENT')[:8], (kr.get('main') or 'UNREAD')[:8]),
          '  (N12) %s -- the page at hour %.2f of %.0f ; questions but the root`s %d ; commits not at their remote: %s ; kernel commits not under a remote head: %s ; the scans: %s' % (
              'HOLDS' if run_h <= CEIL_H and nq == 0 and not bad_rows and hits_bank and ' HOST FORMS 0 ' in hits_bank[-1] and 'FERRY HITS 0 ' in hits_bank[-1] else 'DOES NOT HOLD',
              run_h, CEIL_H, nq, ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc[:160]),
          '  THE TWO CALLS AFTER A SUMMARY: no expectation registered ((R484) ferry) ; each boundary read at (2)(jf) above',
          '', '## WHAT (12) DOES NOT TAKE UP, EACH NAMED BY ONE LINE']
    G += ['  ' + x for x in NOT_TAKEN]
    G += ['', '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE RECORDS AND THE TABLE ((16), (17))',
          '  The records, the folders, the pages, the openings and the four lines stand as b860 to b864 set them ; this act changes none.',
          '  %s' % (('SIDE-explicit-formula stands five tags past the tag deposited, v0.63, at %s ; data/b860_deposited.txt is not rewritten, so that the bank and the kernel`s remote '
                     'are not read against each other as a fault. A record at Zenodo for a new tag is the author`s to order ([W5]).' % TAG) if tag_cut else
                    'No tag was cut: SIDE-explicit-formula stands at v0.67 as its newest tag, four past the tag deposited, v0.63 ; b873`s table stands.'),
          '  WHAT THE AUTHOR THEN HAS: the seven conditions of the archive`s last step, its window bound and the step itself stated in the kernel`s words, each field set beside the '
          'archive`s at the pinned commit (data/b874_seven_conditions.txt, %s) ; the pole shape of an entire function not zero at 1 compiled by a proof of the kernel`s own '
          '(entire_pole_shape) ; the fourth to the seventh condition compiled at the control in one statement (zq_poleSide), and the first and the second (gRampQ_measurable, '
          'gRampQ_growth) ; the third, the transform`s identity, and the seven assembled with the bound`s failure NOT BEGUN ; %s ; the bank from which a papers act can cite each '
          'statement (data/b874_statements.txt%s) ; the records at Zenodo standing at the deposited tag, a record for a new tag being the author`s to order ; and %s.' % (
              'SAME %s, DIFFERS %s' % (S7[1], S7[2]), ('the tag %s on a run from source at %s' % (TAG, TIP)) if tag_cut else 'no tag, the cause above',
              ', data/b874_statements_tagged.txt' if has('b874_statements_tagged.txt') else '',
              ('the table`s count, ' + foot('b874_deposited_beside_inside.txt')[:160]) if has('b874_deposited_beside_inside.txt') else 'no table of what is deposited drawn'),
          '', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b874 CLOSED AS A RECORD CLOSE: THE OUTCOME (7)(%s) ; GROUPS BUILT %d OF 6 ; DISPATCHES %d OF 18 ; THE TAG %s %s ; MAIN AT %s ; '
          'THE COMPARISON %s ; THE LEDGER LINES 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.0f WITH THE ROOT`S WAIT APART.**' % (
              out, len(begun_g), len(sends), TAG, ('CUT AT %s' % TIP) if tag_cut else 'NOT CUT', (kr.get('main') or 'UNREAD')[:8],
              'AS WANTED' if pr and pr[0][4].startswith('AS WANTED') else 'NOT AS WANTED' if cmpt else 'NOT RUN', nq, run_h, CEIL_H)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN')
    print(text)
    if mode != 'write':
        print('DRY, NOTHING WRITTEN')
        return 0
    with open(os.path.join(D, CLOSING), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('written data/%s' % CLOSING)
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a in (['scans', 'dry'], ['scans', 'bank']):
        sys.exit(scans(a[1]))
    if a in (['closing', 'dry'], ['closing', 'write']):
        sys.exit(closing(a[1]))
    sys.exit(__doc__)
