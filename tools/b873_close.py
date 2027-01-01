# -*- coding: utf-8 -*-
"""tools/b873_close.py -- b873, (R483)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b873's own: carried from tools/b872_close.py by the carry by diff (data/b873_carry_close.txt) and WRITTEN WHOLE here at component 4 from
(R483)'s own lines, in the form of b872's page ((R483)(2)(ix): "THE PAGE OF THE CLOSE TOOL AND THE FEET OF THE LEDGER-LINES TOOL ARE SET FROM
THIS RULING'S OWN LINES, WRITTEN WHOLE, in the form of b872's page, and no line of b872's own outcome is left standing in them"). b790's close
(tools/b790_close.py) is read as a module, its helpers and its scan arms used unchanged in what they read, its act-level names set to this act's
at import; b855's keys tool is read for its identifiers alone (the planted control of the identifier scan); the scans and the helpers below
stand as carried. The page holds (10) in its order, one disposition each, none silent; then (11)'s defaults as used, the read-backs, the events
and defects, the expectations (N1) to (N11) each on its own, (12) as carried, (16) and (17) in plain words, and the root of (14). By (3)(a) the
root's wait and the wait on the opening run from source stand apart from the ceiling, each printed with its length. A bank not yet written
prints NOT YET WRITTEN, so that a dry run before the act's end runs to its foot. No line of a file of Schema/ZQ/OffZero/ is read or printed,
and no numeral of the box is written ((15)). Committed before any run.

  python -X utf8 -u tools/b873_close.py scans dry|bank
  python -X utf8 -u tools/b873_close.py closing dry|write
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
import b873_worklist as K      # noqa: E402
import b855_keys as KT         # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C         # noqa: E402
import b873_ledgerlines as LL  # noqa: E402  (the feet's needles and (7)'s sentences, one source with the ledger line)
import b873_source_build as SB  # noqa: E402  (the facts of a run's artifact, read as text)

ACT = 'b873'
NL = '\n'
OPENING = '2026-12-31T22:54:28Z'   # ### the opening row, step 1 (relay 8f7805f9)
OPENING_ROW = '8f7805f9'
SCANS = 'b873_close_scans'
CLOSING = 'b873_closing.txt'
HOOK_BANK = 'data/b873_hook_refusals.txt'
GATED_AT = '40f68411'              # ### the gated repository's main at the act's start; it takes no file at this act ((15))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
V065, V064, V063 = 'v0.65', 'v0.64', 'v0.63'
TAG = LL.TAG
TIP = LL.TIP
MAIN_BEFORE = '48e0b2649045e1d60d96b4820ea9a8d731a038ae'   # ### main as b872 left it, the commit of v0.65, the branch's base
BRANCH = 'push-b873-line'
B871_RUN = 53019243575           # ### b872's run from source at 48e0b264, the reference of (5)(e)
OPEN_RUN = 53059089822           # ### the opening run from source of (3)(e), dispatch 1
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b873_relay_push-b873-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
RP = json.load(open(os.path.join(D, 'b873_price.json'), encoding='utf-8'))
CEIL_H = float(RP['ceiling_taken_h'])
# ### (3)(a): the wait on the opening run from source set apart, from step zero otherwise whole with the Lean of the four groups written
# ### (events (15)) to the run's read (events (18)); each hour of the price table on the clock moved by it (relay 400ec871)
WAIT_FROM, WAIT_TO, WAIT_S = '2027-01-01T00:45:20Z', '2027-01-01T02:12:35Z', 5235
CEIL_END = '2027-01-01T09:21:43Z'    # ### the opening row + 9 h + the wait set apart
SEND_BY = '2027-01-01T04:21:43Z'     # ### the run of (5)(c) sent by: the table's hour 4 + the wait set apart
BACK_BY = '2027-01-01T08:43:19Z'     # ### that run back by: the table's hour 8.36 + the wait set apart
CLOSE_BY = '2027-01-01T09:05:31Z'    # ### the close begun by: the table's hour 8.73 + the wait set apart

GROUPS = (   # ### (4): the group, its file, its items in the dispatch tool
    ('(4)(a)', 'THE LINE THROUGH THE FIELD`S SEQUENCE AND THE CLASS CHARACTER`S, WITH THE CONTROL AT ONE THIRD, [T](1)', 'SIDEExplicitFormula/Schema/Field23/Plane.lean', 'group_a'),
    ('(4)(b)', 'THE TWO ARITHMETIC SIDES PARTED BY THE PRIME TERM ALONE, [T](2)', 'SIDEExplicitFormula/Schema/Field23/PrimeTermAlone.lean', 'group_b'),
    ('(4)(c)', 'THE BOX TO THE RIGHT OF THE LINE, [T](3)', 'SIDEExplicitFormula/Schema/ZQ/OffZero/RightOfLine.lean', 'group_c'),
    ('(4)(d)', 'THE WEIGHTS OF THE THREE AT 12, 16, 24 AND 48, [T](4)', 'SIDEExplicitFormula/Schema/Field23/ThreeWeightsHigh.lean', 'group_d'),
)
STATEMENTS = (   # ### [T](1) to [T](4): the item, the seat's name(s); each read in data/b873_statements.txt for its file and line
    ('[T](1)(i) the field`s sequence and its values at 1, 2, 3 and 6', ('fieldA', 'fieldA_values')),
    ('[T](1)(ii) the line and its values', ('planeA', 'planeA_one', 'planeA_zero_end', 'planeA_one_end', 'planeA_values')),
    ('[T](1)(iii) the control on the line', ('control_on_plane',)),
    ('[T](1)(iv) the plane statement', ('plane_statement',)),
    ('[T](1)(v) in one statement with the control`s failure', ('plane_with_control',)),
    ('[T](1)(vi) over the whole span', ('plane_span',)),
    ('[T](2)(i) the field`s weight off the prime powers', ('c23_off_primePow',)),
    ('[T](2)(ii) the control`s weight and the product rule', ('control_weight_iff_mul',)),
    ('[T](2)(iii) neither side of (ii) holds', ('control_weight_six',)),
    ('[T](2)(iv) the joining statement', ('prime_term_alone',)),
    ('[T](3)(i) the box`s left side to the right of the line', ('half_lt_x0',)),
    ('[T](3)(ii) a zero of the control to the right of the line', ('zq_zero_right_of_line', 'zq_zero_right_of_line_located')),
    ('[T](4)(i) the second form`s counts', ('famR213_twelve', 'famR213_sixteen', 'famR213_twenty_four', 'famR213_forty_eight')),
    ('[T](4)(ii) the sequence psiA', ('psiA_twelve', 'psiA_sixteen', 'psiA_twenty_four', 'psiA_forty_eight')),
    ('[T](4)(iii) the class character`s weights', ('lc_psiA_twelve', 'lc_psiA_sixteen', 'lc_psiA_twenty_four', 'lc_psiA_forty_eight')),
    ('[T](4)(iv) the field`s weights', ('c23_twelve', 'c23_sixteen', 'c23_twenty_four', 'c23_forty_eight')),
    ('[T](4)(v) the weight of the three', ('threeWeight_high_values',)),
    ('[T](4)(vi) beside the control`s', ('threeWeight_high_beside_control',)),
)
CONTROLS5 = (
    ('[T](5)(i) the line at one third returns the compiled failure', ('plane_control_third',)),
    ('[T](5)(ii) the end at 0 returns the compiled rule', ('plane_control_zero',)),
    ('[T](5)(iii) one probe at the other end', ('lc_fieldA_two', 'lc_fieldA_three', 'lc_fieldA_six', 'plane_control_weights')),
    ('[T](5)(iv) the control`s weight at 6 cited, not proved again', ('control_weight_six',)),
    ('[T](5)(vi) the negative weight at 48 cited, not proved again', ('threeWeight_high_beside_control',)),
)
TOOLS = tuple((('tools/b873_%s.py' % n), 'b872', 'the carry by diff (data/b709_rules.txt row (1))', 'data/b873_carry_%s.txt' % n, d) for n, d in (
    ('controls', 'its controls before its first send ; each dispatch`s row committed before its send'),
    ('saves', 'its read at step zero (data/b873_saves.txt), its key by the commit`s whole hash'),
    ('prints', 'its files-differ at 244b880b, controls 47 of 47 (data/b873_files_differ.txt), after one plant mended forward (events (16))'),
    ('print_comparison', 'its control form at b872`s reference before its run ; its foot set to 2,925 at component 4'),
    ('remote_heads', 'set for v0.66 at component 4 ; run after the last push'),
    ('source_build', 'its read of the opening run (events (18)) and of the run of (5)(c)'),
    ('route_read', 'run at step zero (data/b873_route_read.txt)'),
    ('route_check', 'its dry read (R4) YES by a narrow predicate, mended forward at d7e06490 before its write (events (23))'),
    ('statements', 'its control 8 of 8, run while the run of (5)(c) goes (data/b873_statements.txt)'),
    ('table', 'its dry before its run'),
    ('close', 'written whole from (R483) at component 4 ; this page dry before written'),
    ('ledgerlines', 'written whole for this act`s feet at component 4 ; its dry before its write'),
    ('price', 'run at step zero (data/b873_price.txt)'),
    ('worklist', 'read by the standing tools'),
    ('address_scan', 'run at each commit by the one-call tool'),
    ('prepaths', 'run at step zero'),
    ('repair_controls', 'read by the standing tools'),
))
NOT_RUN = ('the keys tool, the registry tool, the re-pin reader, the builder, the Glossaries, the gate tools, the entry, the tool for ERRATA, the plan, '
           'the records tool, the READMEs tool and the levelling route ((2)(ix): "NO TOOL OF A PAPERS ACT IS RUN but the table tool")')
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2: amendment row 1 ; data/b873_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b873-preroot in the relay, moved forward before each push ; push-b873-line in the kernel, pushed at each group`s commit ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist set to (R483), the W list banked'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s drafts, waits and checks in the scratch folder, the runs` artifacts in the act`s run folder on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of the relay ; one push refused by it at 04:00:41Z (an uncommitted step row), nothing pushed, the rows committed and the relay pushed at 04:13:11Z (events (25))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', '%(papers)s'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'AS (R483)(2)(iz) below'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2, straight after the opening row (data/b873_amendments.json)'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'AS (R483)(2)(iz) below ; the progress note written at the record close'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: the gated repository takes no file at this act ((15))'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: no group wanted a mend, each green at its first dispatch ; the prints tool`s plant and the route check`s predicate mended forward (events (16), (23)) ; no pushed commit rewritten'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the files-differ tool`s 47 of 47, the route read`s 6 of 6, the statements tool`s 8 of 8, the comparison`s planted controls ; the ledger tool`s planted feet ; this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'AS (R483)(2)(iz) below'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; no numeral of the box written, the box`s file read under the mask alone ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop of the act ; the summaries met were no stop, each continued by the chain read'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R483)(2)(iy) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted, no save deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: step zero whole but for the opening run`s read, the relay pushed and read back at 7e97262d before component 1 (events (15))'),
    ('(R483)(2)(ix)', 'THE TOOLS', 'USED: as THE TOOLS above ; each under this act`s name and committed before its run ; the kernel route`s allowance set to the print list and the list of imports, the prints tool`s plant on Family.lean set back to v0.65`s 227 lines'),
    ('(R483)(2)(iy)', 'THE PARTS BY (2)(af)', 'USED: the read of (3)(e) with the opening run, each group in its order, the route check, the files differing and the send (two parts under one push, events (25)), '
     'the bank of statements, the prints with the comparison, the tag, the list read again and the table, the ledger line ; each dispatch`s row committed before its send ; the kernel`s remote read before each kernel commit and push'),
    ('(R483)(2)(iz)', 'THE REPEATS, RESTATED ; THE TWO CALLS AFTER A SUMMARY', '%(summaries)s'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', '%(pcap)s'),
    ('over the ceiling', 'the order of (3)(c)', '%(over)s'),
    ('a dispatch not returned at the hour the table prints', 'read when it returns, nothing sent after it', '%(late)s'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop of the act'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED once: the clock of hour 4 beside the wait set apart, entered at events (11)'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('the list of (3)(e) refused by the platform', 'one line, the opening run from source', 'NOT USED: the list read at step zero'),
    ('a group`s dispatch other than green', 'one commit more, the dispatch again within the cap', 'NOT USED: each group KERNEL at its first dispatch'),
    ('a step that wants a premise', 'the group stops, printed and carried, no question', 'NOT USED: no step wanted a premise'),
    ('a statement stated otherwise than [T]', 'both printed with the reason', 'USED: the seat`s names, printed beside each item below ; [T](3)(ii) stated as two theorems, the box beside it in the one and [T]`s words in the other'),
    ('an object of [T](0) at another line', 'both printed, the file governs', 'NOT USED: the route read found none at another line (data/b873_route_read.txt)'),
    ('a file differing beyond the allowance before the run', 'no run, no tag, the file named', 'NOT USED: none (data/b873_files_differ.txt)'),
    ('the word not naming the tag', 'the run read, no tag', 'NOT USED: the word names v0.66 (data/b873_author_words.txt :18)'),
    ('an edit beyond the allowance, a dependency, the toolchain, the manifest, the workflow, a larger runner, a lower hold, a setting', 'not taken, one line, carried', 'NOT USED: none needed'),
    ('a carry the route refuses', 'an event, the tool written from its source', 'NOT USED: no carry refused'),
    ('the host`s restart flag set at a commit', 'an event, the act goes on ([W6])', 'NOT USED: the flag clear at every commit'),
)
LEADS = (
    ('(i)', 'THE VALUES OF fieldA IN THE FORM OF psiA_two', 'CHECKED AND USED: fieldA_one to fieldA_six, famR_control with the control`s count and the second form`s, at 1 rQ_one and famR_formTwoOneThree_one'),
    ('(ii)', 'THE VALUES OF planeA BY UNFOLDING AND ring', 'CHECKED AND USED: planeA_one, planeA_two, planeA_three, planeA_six'),
    ('(iii)', 'THE CONTROL ON THE LINE BY UNFOLDING AND famR_control', 'CHECKED AND USED: control_on_plane, no count computed'),
    ('(iv)', 'THE PLANE STATEMENT BY 9α(α − 1) = 0', 'CHECKED AND USED: plane_statement, mul_eq_zero and linear arithmetic'),
    ('(v)', 'THE WHOLE SPAN BY b = 1 − a', 'CHECKED AND USED: plane_span'),
    ('(vi)', 'THE FIELD`S WEIGHT OFF THE PRIME POWERS BY THE LIBRARY`S von Mangoldt', 'CHECKED AND USED: c23_off_primePow, vonMangoldt_eq_zero_iff'),
    ('(vii)', 'THE CONTROL`S WEIGHT AND THE RULE BY famC_control_fun, cQ_eq_lc AND lc_eq_zero_iff_mul', 'CHECKED AND USED: control_weight_iff_mul at rQ_half_one'),
    ('(viii)', 'THE BOX BY norm_num AT THE CORNER`S DEFINITION', 'CHECKED AND USED: half_lt_x0, no numeral in the statement or the proof ; the seat`s draft of b872 found and used (data/b873_new_files.txt)'),
    ('(ix)', 'THE PAIRS AT 12, 16, 24 AND 48, WITH THE BOUND BY 8·Q', 'CHECKED AND USED: famR213_twelve to famR213_forty_eight by famR213_of at the pairs given, the bound bound213_high'),
    ('(x)', 'THE FIELD`S WEIGHT AT 16', 'CHECKED AND USED: quad23_sixteen, vonMangoldt_sixteen, c23_sixteen'),
    ('(xi)', 'THE OPENING RUN`S SAVE READ BY THE ACT`S BRANCH AT ITS OPENING DISPATCH', '%(lead_xi)s'),
)
NOT_TAKEN = (
    'A file that stands at v0.65 beyond the allowance of (4)(e): not taken up ; none edited ((12), (15)).',
    'README.md: not taken up ((12), (15)).',
    'The workflow`s file: not taken up ; not edited ((12), (15)).',
    'A sentence of a paper, an edition or an entry at the gate: not taken up ; the gated repository took no file ((12), (15)).',
    'A record or a version at Zenodo: not taken up ; no call went to Zenodo ((12), (15)).',
    'The delete of a save: not taken up ; no save deleted by the seat or a tool ((12), (15)).',
    'The hold, the cap of restarts and the size of a part: not taken up ; each stands as it was ((12), (15)).',
    'The product rule for the field`s sequence or for psiA at every coprime pair: not taken up ; classical for both, it wants the arithmetic of the field`s ideals ((12)).',
    'Any statement about modular forms or about the dimension of a space of them: not taken up ((12)).',
    'That the weight of the three is at least 0 at every index: not taken up ((12)).',
    'The seven rows of the table of dropped hypotheses that b785 left not decided (data/b785_drops_table.txt): not taken up ; each wants a design of its statement, for an act of their own ((12)).',
)
LEFT = (
    'THE PAPERS ACT that writes what b872 and this act built into Invariance Barriers in Analytic Number Theory at its passage on one field combined two ways, and into each paper that tells the comparison at the field, with the rows that cite SIDE-explicit-formula set to v0.66 where the tag is cut: under its own ruling after the navigator`s whole read of each paper ([W48], (12)).',
    'THE README OF SIDE-explicit-formula, its rows and its dated line, whose line :7 names the tag v0.63: with that papers act ((12)).',
    'THE SUCCESSOR OF SEED 18, whether it promotes: the author`s to rule ((9), (12)).',
    'A BIBLIOGRAPHY ROW for the database`s pages: by (9), a later act`s, with the pages as files of the author`s own fetch ((12)).',
    'THE FIVE PLACES b869`s gate set beside its items (data/b869_gate_read_EPS.txt :63 to :72): with the navigator, for the next papers act ((12)).',
    'THE ACT ROOTS of b864, b866, b867, b868, b869, b870 and b872, and of this act: not made at their closes and not ordered here ((12)).',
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
    L = ['%s -- (R483)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b873_close.py scans)' % (ACT, C.utc()), '',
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
    return r[-1].strip() if r else 'NOT MADE (not ordered by (R483))'


def kg(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return (r.stdout or '').replace('\r', '')


def dispatches():
    rows = C.jl('b873_dispatch_rows.json')
    return dict((r['n'], r) for r in rows if r.get('kind') == 'read'), dict((r['n'], r) for r in rows if r.get('kind') == 'dispatch')


def kernel_backs():
    steps = C.jl('%s_steps.json' % ACT)['rows']
    kc = [r['commit'] for r in steps if r['repo'] == 'SIDE-explicit-formula']
    r = subprocess.run(['git', '-C', EF, 'ls-remote', 'origin', 'refs/heads/main', 'refs/heads/%s' % BRANCH, 'refs/tags/%s^{}' % V065,
                        'refs/tags/%s^{}' % V064, 'refs/tags/%s^{}' % V063, 'refs/tags/%s^{}' % TAG], capture_output=True, text=True)
    rem = dict((l.split()[1], l.split()[0]) for l in (r.stdout or '').split(NL) if len(l.split()) == 2)
    got = dict(main=rem.get('refs/heads/main'), branch=rem.get('refs/heads/%s' % BRANCH), v065=rem.get('refs/tags/%s^{}' % V065),
               v064=rem.get('refs/tags/%s^{}' % V064), v063=rem.get('refs/tags/%s^{}' % V063), tag=rem.get('refs/tags/%s^{}' % TAG))   # ### each tag peeled
    rows = []
    for c in kc:
        at = [n for n, x in (('main', got['main']), (BRANCH, got['branch'])) if x and subprocess.run(['git', '-C', EF, 'merge-base', '--is-ancestor', c, x], capture_output=True).returncode == 0]
        rows.append((c, ('UNDER THE REMOTE ' + ' AND '.join(at)) if at else 'NOT AT THE REMOTE'))
    return got, ('read' if r.returncode == 0 else 'FAILED exit %d' % r.returncode), rows


def saves_readings():
    """each reading of data/b873_saves.txt: (its head line, [entries], its foot)"""
    t = C.rd('b873_saves.txt') if has('b873_saves.txt') else ''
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
    """every declaration of the bank's section (i), by its file head and its row '  [n] <keyword> <name> -- :a-:b' (b873 mend after the first dry:
    the citable items' form alone named 19 names, and a name of the seat's that is no citable item read NOT FOUND)"""
    S = C.rd('b873_statements.txt') if has('b873_statements.txt') else ''
    out = dict((n, (f, ln)) for n, f, ln in re.findall(LL.RX_DECL, S))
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


def named(DC, rows):
    out = []
    for what, names in rows:
        f = [(n, DC[n]) for n in names if n in DC]
        out.append('    %s: %s -- %s' % (what, 'COMPILED AS GIVEN' if len(f) == len(names) else 'NOT FOUND IN THE BANK: %s' % ', '.join(n for n in names if n not in DC),
                                         ' ; '.join('%s (%s :%s)' % (n, x[0].rsplit('/', 1)[-1], x[1]) for n, x in f)))
    return out


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    kr, khow, krows = kernel_backs()
    W_, A = C.waits()
    sc = foot(SCANS + '.txt')
    rh = foot('b873_remote_heads.txt')
    ev = tagged(('b873_events.txt',), r'^ +\((\d+)\) ')
    df = tagged(('b873_defects.txt',), r'^ +\(([a-z]+)\) ')
    rootw = [w for w in W_ if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    qasked = [a for a in A if a['headers'] and ROOT_HEADER not in a['headers']]
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0 - WAIT_S / 3600.0
    # ### the close begun at the scans of the close, its first run (the time in the scans bank's head), else now (a dry before the close)
    sch = re.search(r'\((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ); tools/b873_close.py scans\)', (lines_of(SCANS + '.txt') or [''])[0])
    begun = sch.group(1) if sch else now
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s == 'NOT AT THE REMOTE']
    reads, sends = dispatches()
    item = lambda it: [n for n in sorted(sends) if sends[n]['item'] == it]   # noqa: E731
    run_n = (item('run') or [None])[-1]
    run = reads.get(run_n)
    led = C.jl('b873_ledgerlines.json') if has('b873_ledgerlines.json') else {}
    out = led.get('outcome') or 'NOT YET SET'
    SR = saves_readings()
    DC = decls()
    cmpt = C.rd('b873_print_comparison.txt') if has('b873_print_comparison.txt') else ''
    sbt = C.rd('b873_source_build.txt') if has('b873_source_build.txt') else ''
    pr = re.findall(LL.RX_PRINTS, cmpt)
    so = re.findall(LL.RX_SOURCE, sbt)
    ro = re.findall(LL.RX_ROUTE, C.rd('b873_route_check.txt')) if has('b873_route_check.txt') else []
    kcap = C.rd(LL.KCAP) if has(LL.KCAP) else ''
    tagdone = re.findall(LL.RX_TAG, kcap)
    caps_pp = [f for f in os.listdir(D) if f.startswith('b873_PLACE-papers_') and f.endswith('_push_out.txt')]
    tag_cut = bool(kr.get('tag')) and kr['tag'].startswith(TIP)
    runf = SB.run_facts(int(run['run']), SB.ACT_DIR) if run else None
    bmin = runf['mins'] if runf else None
    ksteps = [r for r in C.jl('%s_steps.json' % ACT)['rows'] if r['repo'] == 'SIDE-explicit-formula']
    d1, d2 = reads.get(1) or {}, reads.get(2) or {}
    c1, c2 = d1.get('cache') or {}, d2.get('cache') or {}
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R483)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b873_close.py closing)' % (ACT, now), '',
         '### The ruling (R483), delivered as one file, 91,958 bytes, sha256 7302b6a3227e66b3 (data/b873_ferry.txt ; its texts data/b873_texts.txt).',
         '### The opening row relay %s at %s ; the ceiling %.0f h ((3)(a), data/b873_price.txt), ending %s with the wait on the opening run set apart and before the root`s wait ;'
         ' the run of (5)(c) sent by %s and back by %s ; the close begun by %s ;' % (OPENING_ROW, OPENING, CEIL_H, CEIL_END, SEND_BY, BACK_BY, CLOSE_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the two waits of (3)(a) set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((10)), EACH APART: run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the wait on the opening run from source, set apart, %s to %s, %d s (%.2f h) ; '
         'the root`s wait %s ; the close begun at %s (hour %.2f), the scans of the close, its first run.' % (
             run_to_q, WAIT_FROM[11:19], WAIT_TO[11:19], WAIT_S, WAIT_S / 3600.0,
             ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED AT THIS PAGE',
             begun, C.hours(OPENING, begun)),
         '### THE WAITS ON THE RUNS, each from its send to its read row (the opening run`s counted inside until step zero was otherwise whole, then set apart as above): ' + ' ; '.join(
             'dispatch %d %s to %s, %.2f h' % (n, sends[n]['at'][11:19], reads[n]['at'][11:19] if n in reads else 'NOT READ',
                                               C.hours(sends[n]['at'], reads[n]['at']) if n in reads else -1.0) for n in sorted(sends)), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b872 ((1)): TAKEN: its last push capture, the scan appends of its closing commits, with this act`s opening row (%s) ; its table reader`s yield '
         'data/b872_table.txt, never staged at its close, TAKEN with the same row (events (6)) ; its hook`s refusals: none after its page ; its act root NOT THERE (not made at its close)' % OPENING_ROW,
         '  THE CORRIGENDUM ((1)): ' + foot('b873_corrigendum.txt')[:300],
         '    the lines (on) to (op) entered in this act`s corrigendum bank (data/b873_corrigendum.txt), in no ledger of the papers, open to the author`s strike',
         '  THE TOOLS OF (2)(ix), each with the act it comes from, how it was carried, its bank and its dry run:']
    G += ['    %s, from %s, by %s (%s) ; %s' % t for t in TOOLS]
    G += ['  THE READ OF (3)(e) (data/b873_saves.txt, its first reading): %s' % (SR[0][2] if SR else 'NOT YET WRITTEN'),
          '    THE OPENING RUN FROM SOURCE: dispatch 1, run %d at main 48e0b264, the restore off and the save on: %s, run %s min, build %s min ; the key held before: %s ; the save step %s ; files before %s' % (
              OPEN_RUN, d1.get('verdict', 'NOT READ'), d1.get('run_min'), d1.get('build_min'), c1.get('present_before'), c1.get('save'), c1.get('files_before')),
          '  THE LIST OF NEW FILES OF (3)(g) (data/b873_new_files.txt): ' + foot('b873_new_files.txt'),
          '  THE ROUTE READ OF (3)(h) (data/b873_route_read.txt): ' + foot('b873_route_read.txt') + ' ; no object of [T](0) at another line or reading otherwise',
          '  EACH GROUP OF (4):']
    for g, what, path, it in GROUPS:
        ns = item(it)
        if not ns:
            G.append('    %s %s: NOT BEGUN ; %s not written in the kernel' % (g, what, path))
            continue
        cms = sorted(set((sends[n].get('sha') or '')[:8] for n in ns))
        nl = len(kg('show', '%s:%s' % (TIP, path)).split(NL)) - 1
        G.append('    %s %s: BUILT, %s, %d lines at %s ; commits %s ; dispatches %s, the last %s' % (
            g, what, path, nl, TIP, ', '.join(cms), ', '.join(str(n) for n in ns), reads[ns[-1]]['verdict'] if ns[-1] in reads else 'NOT READ'))
    G += ['  EACH STATEMENT OF [T](1) TO [T](4), BY THE SEAT`S NAMES:']
    G += named(DC, STATEMENTS)
    G += ['  EACH CONTROL OF [T](5):']
    G += named(DC, CONTROLS5)
    G += ['    [T](5)(v) the file of (c) holds no numeral of the box: (R5) %s, data/b873_route_check.txt ; [T](5)(vii) the files differing: as (5)(b) below' % (ro[0][7] if ro else 'NOT READ'),
          '  THE DISPATCHES, %d of the cap 14 (groups %d of 12):' % (len(sends), sum(1 for n in sends if sends[n]['item'].startswith('group_')))]
    for n in sorted(sends):
        s, r = sends[n], reads.get(n)
        G.append('    dispatch %d, %s, licence %s, sent %s at %s, built %s, the restore %s, the save %s: %s' % (
            n, s['item'], ('data/b873_ferry.txt :%s' % (s.get('licence') or {}).get('line')) if isinstance(s.get('licence'), dict) else s.get('licence'), s['at'], s.get('at_ref'),
            (s.get('sha') or '')[:8], s.get('restore'), s.get('save'),
            ('run %s, %s, run %s min, build %s min' % (r['run'], r['verdict'], r.get('run_min'), r.get('build_min'))) if r else 'run %s NOT READ AT THIS PAGE' % s.get('run')))
        if r:
            ck = r.get('cache') or {}
            G.append('      the cache`s record: hit %s ; matched %s ; files before %s ; restored %s ; from source %s ; save %s ; save input %s' % (
                ck.get('hit'), (ck.get('matched') or '-')[-40:][:8], ck.get('files_before'), ck.get('restored'), ck.get('from_source'), ck.get('save'), ck.get('save_input')))
    G += ['  THE ROUTE CHECK OF (5)(a) (data/b873_route_check.txt): ' + foot('b873_route_check.txt'),
          '  THE FILES DIFFERING OF (5)(b) (data/b873_files_differ.txt): ' + ' | '.join(l[3:].strip() for l in lines_of('b873_files_differ.txt') if l.startswith(('## THE COUNT', '## THE VERDICT')))]
    G += ['  THE RUN OF (5)(c) (data/b873_source_build.txt): ' + (('; '.join(so[0])) if so else 'NOT YET WRITTEN')]
    G += ['    ' + l for l in lines_of('b873_source_build.txt') if l.startswith(('## THE VERDICT', '## THE LINE', '## THE RESTARTS', '## THE PARTS'))]
    if runf:
        G.append('    the parts: %s ; chunks %d ; stops %d ; restarts %d ; LOW %s MB ; %s' % (
            ' | '.join(runf['parts']) or 'one part', runf['chunks'], len(runf['stops']), len(runf['restarts']), runf['low'], (runf['completed'] or ['no COMPLETED line'])[-1]))
    G += ['  THE PRINTS BY NAME AND THE COMPARISON OF (5)(e) (data/b873_print_comparison.txt, beside b872`s run %d): %s' % (B871_RUN, foot('b873_print_comparison.txt'))]
    G += ['  THE TAG ((5)(f)): %s' % (
        ('CUT: %s at %s, peeled at the remote %s ; main at the remote %s, brought forward from 48e0b264 ; v0.65 at %s, v0.64 at %s, v0.63 at %s, unmoved ; push capture: %s' % (
            TAG, TIP, (kr.get('tag') or '')[:8], (kr.get('main') or 'UNREAD')[:8], (kr.get('v065') or 'UNREAD')[:8], (kr.get('v064') or 'UNREAD')[:8], (kr.get('v063') or 'UNREAD')[:8],
            'DONE, main and 1 tag pushed and read back' if tagdone else 'NO DONE LINE')) if tag_cut else
        'NOT CUT: %s ; main at the remote %s' % (('the run ' + so[0][2]) if so and not so[0][2].startswith('AS') else
                                                ('the comparison ' + pr[0][4]) if pr and not pr[0][4].startswith('AS') else 'not reached at this page', (kr.get('main') or 'UNREAD')[:8]))]
    G += ['  THE BANK OF STATEMENTS OF (6)(a) (data/b873_statements.txt): ' + foot('b873_statements.txt'),
          '    with the tag, data/b873_statements_tagged.txt: ' + foot('b873_statements_tagged.txt'),
          '  THE READ OF (6)(b) (data/b873_saves.txt, its last reading): %s' % (SR[-1][2] if len(SR) >= 2 else 'NOT YET WRITTEN')]
    main_save = [e for e in (SR[-1][1] if len(SR) >= 2 else []) if e['ref'] == 'refs/heads/main' and e['key'].endswith(MAIN_BEFORE)]
    bsaves = [e for e in (SR[-1][1] if len(SR) >= 2 else []) if e['ref'] == 'refs/heads/%s' % BRANCH]
    G += ['    the saves under the act`s branch: %s' % (' ; '.join('%s %d bytes, last read %s' % (e['key'][-40:][:8], e['size'], e['last']) for e in bsaves) or 'NONE IN THE LIST'),
          '  FOR THE ACT AFTER, ONE LINE ((6)(b)): %s' % (
              ('the save the opening run made under main stands at 48e0b264, %d bytes, last read %s, the list %s beside the platform`s limit of 10 GB ; main`s head%s holds new files '
               'above that save and no edit of a file under it, so that a build restored from it builds the new files and nothing else ; the next act that writes Lean may '
               'therefore open on that save where its list shows it standing.' % (
                   main_save[0]['size'], main_save[0]['last'], (re.search(r'ENTRIES \d+, [\d.]+ MB', SR[-1][2]) or re.search('', '')).group(0), ', at the tag,' if tag_cut else ''))
              if main_save else ('THE SAVE UNDER MAIN AT 48e0b264 NOT IN THE LAST LIST: left by the platform`s own hand, no fault of the act ; the next act that writes Lean opens with a run from source at main that saves'
                                 if len(SR) >= 2 else 'NOT YET READ')),
          '  THE TABLE OF (17) (data/b873_deposited_beside_inside.txt): %s' % (
              ('DRAWN: ' + foot('b873_table.txt')) if has('b873_deposited_beside_inside.txt') else ('NOT DRAWN: no tag cut, b872`s table stands' if not tag_cut else 'NOT YET DRAWN')),
          '    ' + ((foot('b873_deposited_beside_inside.txt')) if has('b873_deposited_beside_inside.txt') else '-'),
          '  THE SENTENCE OF (7)(%s): "%s"' % (out, LL.SENT['a'] if out == 'a' else (LL.SENT['b_head'] + ' ' + LL.SENT['b_tail']) if out == 'b' else 'NOT YET SET'),
          '    group (4)(c): BUILT: "%s" ; group (4)(d): BUILT: "%s"' % (LL.SENT['c_built'], LL.SENT['d_built']),
          '  THE LEDGER LINE OF (9): ' + foot('b873_ledgerlines.txt'),
          '    the papers` push: %s' % (', '.join(caps_pp) or 'NOT YET PUSHED'),
          '    no line of ERRATA, FINDINGS, REGISTRY or BIBLIOGRAPHY written ; the line of the successor of Seed 18 (EMERGING_RESEARCH_PROGRAMMES.md :121) not rewritten and given no line beneath it',
          '  THE CORRIGENDUM LINES (on) TO (op): ENTERED, as (1) above',
          '  THE ENTRIES OF [W] ([W1], [W3], [W5], [W6], [W44], [W48], [W54], [W56], [W58], [W59]): BANKED at data/b873_author_words.txt by tools/standing/append.py at 22:52:07Z, before any '
          'clause resting on one, with the opening word verbatim and its time (:16 to :18) ; the word NAMES THE TAG v0.66: YES ; none struck',
          '  THE LEADS OF [T](6):']
    lead_xi = ('CHECKED AND USED: dispatch 2 matched the opening run`s save at %s by prefix, files before %s ; each dispatch after it the act`s own latest save' % (
        (c2.get('matched') or '-')[-40:][:8], c2.get('files_before')) if c2.get('restored') and (c2.get('matched') or '').endswith(MAIN_BEFORE) else 'NOT MET')
    G += ['    %s %s: %s' % (a, b, c % dict(lead_xi=lead_xi) if '%(' in c else c) for a, b, c in LEADS]
    G += ['  THE LIST OF (3)(d): data/b873_writes_after_lock.txt, banked at step zero ; at a record close it runs from the opening row',
          '  THE SEAT`S PRICE FOR A GROUP NOT BUILT: none ; each of the four groups built',
          '  THE TOOLS NAMED NOT RUN: ' + NOT_RUN,
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    summaries = ('the summaries met, each with the two calls that followed it (data/b873_events.txt (3), (9), (10), (12), (17), (27), (28)): :31757 NOT HELD, the find of the delivery '
                 'and scratch calls before the chain read (defects (a)) ; :32489 the two calls HELD, an edit of a tool before the read whole (defects (b)) ; :33316 HELD ; :34068 HELD ; '
                 ':34952 HELD ; :36654 HELD ; :37275 HELD')
    papers = ('USED: the ledger line in one papers commit under the record close`s phase, its step row committed before the push, pushed and read back (%s)' % ', '.join(caps_pp)
              if caps_pp else 'NOT USED to this page: no papers commit')
    dd = dict(papers=papers, summaries=summaries)
    G += ['  %-14s %-62s %s' % (a, b, c % dd if '%(' in c else c) for a, b, c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED']
    root_d = ('NOT USED: the root answered at %s ; read at (14)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    late = ('USED: %s not read at this page' % ', '.join('dispatch %d' % n for n in sorted(set(sends) - set(reads)))) if set(sends) - set(reads) else \
        'NOT USED: every dispatch read when it returned'
    over = 'USED: the page past the ceiling' if run_h > CEIL_H else 'NOT REACHED: the page at hour %.2f of %.0f' % (run_h, CEIL_H)
    pcap = 'USED: the papers` push capture read masked before its stage' if caps_pp else 'NOT USED: no papers capture to this page'
    G += ['  %-62s -> %-48s %s' % (a, b, c % dict(root=root_d, late=late, over=over, pcap=pcap) if '%(' in c else c) for a, b, c in DEFAULTS]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  SIDE-explicit-formula: remote main %s, %s %s, %s %s, %s %s, %s %s, %s %s (%s) ; the act`s commits %d (%s) ; under a remote head %d ; main local %s' % (
        (kr.get('main') or 'UNREAD')[:8], BRANCH, (kr.get('branch') or 'UNREAD')[:8], TAG, (kr.get('tag') or 'ABSENT')[:8], V065, (kr.get('v065') or 'UNREAD')[:8],
        V064, (kr.get('v064') or 'UNREAD')[:8], V063, (kr.get('v063') or 'UNREAD')[:8], khow, len(krows), ', '.join(r['commit'][:8] for r in ksteps),
        sum(1 for _c, s in krows if s != 'NOT AT THE REMOTE'), kg('rev-parse', 'main').strip()[:8]))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes no file at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b873_events.txt) ; defects %d (data/b873_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b873_hook_refusals.txt') if l.strip()])), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN ((N2) and (N5) controls on seen data, (N3) a control in its mathematics, the rest tests)']
    sr0 = SR[0][2] if SR else ''
    n7 = sum(len(kg('show', '%s:%s' % (TIP, p)).split(NL)) - 1 for _g, _w, p, it in GROUPS[:2])
    hits_bank = [l for l in lines_of(SCANS + '.txt') if l.startswith('### ### ')]
    G += ['  (N1) %s -- the list at step zero: %s ; the opening run %s, completed %s, the key held before %s, the save step %s ; dispatch 2 restored %s by prefix %s, files before %s' % (
              'HOLDS' if ('NOT THERE' in sr0 and d1.get('verdict') == 'KERNEL' and c1.get('save') == 'success' and c1.get('present_before') == 'none'
                          and c2.get('restored') and c2.get('files_before') not in (None, 'none', '0')) else 'DOES NOT HOLD',
              'NOT THERE' if 'NOT THERE' in sr0 else 'FOUND' if 'FOUND' in sr0 else '-', d1.get('verdict'), c1.get('completed'), c1.get('present_before'), c1.get('save'),
              (c2.get('matched') or '-')[-40:][:8], c2.get('by_prefix'), c2.get('files_before')),
          '  (N2) %s -- group (a) %s at its first dispatch ; the plane statement binds its real number and nothing else, (R2) %s' % (
              'HOLDS' if ro and ro[0][4] == 'NO' and (reads.get(2) or {}).get('verdict') == 'KERNEL' else 'DOES NOT HOLD', (reads.get(2) or {}).get('verdict'), ro[0][4] if ro else '-'),
          '  (N3) %s -- group (b) %s at its first dispatch ; no hypothesis about a function bound, the joining statement binding a member of the test class alone, (R1) %s' % (
              'HOLDS' if ro and ro[0][3] == 'NO' and (reads.get(3) or {}).get('verdict') == 'KERNEL' else 'DOES NOT HOLD', (reads.get(3) or {}).get('verdict'), ro[0][3] if ro else '-'),
          '  (N4) %s -- group (c) %s ; its two statements compiled ; a numeral of the box in its file, (R5) %s' % (
              'HOLDS' if ro and ro[0][7] == 'NO' and (reads.get(4) or {}).get('verdict') == 'KERNEL' else 'DOES NOT HOLD', (reads.get(4) or {}).get('verdict'), ro[0][7] if ro else '-'),
          '  (N5) %s -- group (d) %s, each value compiled as [T](4) gives it, at its first dispatch' % (
              'HOLDS' if (reads.get(5) or {}).get('verdict') == 'KERNEL' else 'DOES NOT HOLD', (reads.get(5) or {}).get('verdict')),
          '  (N6) %s -- %s' % ('HOLDS' if ro and ro[0][8] == 'YES' else 'DOES NOT HOLD', foot('b873_route_check.txt')),
          '  (N7) %s -- the two groups of the target take %d lines (Plane.lean and PrimeTermAlone.lean at %s) against 70 to 220' % ('HOLDS' if 70 <= n7 <= 220 else 'DOES NOT HOLD', n7, TIP),
          '  (N8) %s -- %s' % ('HOLDS' if 'NO FILE DIFFERS' in ''.join(lines_of('b873_files_differ.txt')) else 'DOES NOT HOLD',
                               ' | '.join(l[3:].strip() for l in lines_of('b873_files_differ.txt') if l.startswith('## THE COUNT'))[:200]),
          '  (N9) %s -- run %s %s, restarts %s, the build %s min against 100 to 160 ; %s' % (
              ('HOLDS' if so and so[0][2].startswith('AS') and pr and pr[0][4].startswith('AS') and bmin is not None and 100 <= bmin <= 160 else 'DOES NOT HOLD') if run else 'NOT TESTED',
              (run or {}).get('run'), (run or {}).get('verdict'), len(runf['restarts']) if runf else '-', '%.1f' % bmin if bmin is not None else '-', foot('b873_print_comparison.txt')[:200]),
          '  (N10) %s -- the tag %s at the remote %s ; main at the remote %s' % ('HOLDS' if tag_cut and (kr.get('main') or '').startswith(TIP) else 'DOES NOT HOLD', TAG,
                                                                              (kr.get('tag') or 'ABSENT')[:8], (kr.get('main') or 'UNREAD')[:8]),
          '  (N11) %s -- the page at hour %.2f of %.0f ; questions but the root`s %d ; commits not at their remote: %s ; kernel commits not under a remote head: %s ; the scans: %s' % (
              'HOLDS' if run_h <= CEIL_H and nq == 0 and not bad_rows and hits_bank and ' HOST FORMS 0 ' in hits_bank[-1] and 'FERRY HITS 0 ' in hits_bank[-1] else 'DOES NOT HOLD',
              run_h, CEIL_H, nq, ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc[:160]),
          '  THE TWO CALLS AFTER A SUMMARY: no expectation registered ((R483) ferry) ; each boundary read at (2)(iz) above',
          '', '## WHAT (12) DOES NOT TAKE UP, EACH NAMED BY ONE LINE']
    G += ['  ' + x for x in NOT_TAKEN]
    G += ['', '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE RECORDS AND THE TABLE ((16), (17))',
          '  The records, the folders, the pages, the openings and the four lines stand as b860 to b864 set them ; this act changes none.',
          '  %s' % (('SIDE-explicit-formula stands three tags past the tag deposited, v0.63, at %s ; data/b860_deposited.txt is not rewritten, so that the bank and the kernel`s remote '
                     'are not read against each other as a fault. A record at Zenodo for a new tag is the author`s to order ([W5]).' % TAG) if tag_cut else
                    'No tag was cut: SIDE-explicit-formula stands at v0.65 as its newest tag, two past the tag deposited, v0.63 ; b872`s table stands.'),
          '  WHAT THE AUTHOR THEN HAS: the control placed on the line between the two sequences of its field that have Euler products, half its count at one third of the '
          'way at every index, with the product rule at the pair 2, 3 holding at the two ends of that line and at no other point of it (plane_statement, plane_with_control, '
          'plane_span) ; the two arithmetic sides in one statement with what parts their weights (prime_term_alone) ; the control`s zero to the right of the line in one '
          'statement (zq_zero_right_of_line) and the weights of the three at 12, 16, 24 and 48 beside the control`s (threeWeight_high_beside_control) ; %s ; the bank from '
          'which a papers act can cite each statement (data/b873_statements.txt%s) ; the records at Zenodo standing at the deposited tag, a record for a new tag being the '
          'author`s to order ; and %s.' % (
              ('the tag %s on a run from source at %s' % (TAG, TIP)) if tag_cut else 'no tag, the cause above',
              ', data/b873_statements_tagged.txt' if has('b873_statements_tagged.txt') else '',
              ('the table`s count, ' + foot('b873_deposited_beside_inside.txt')[:160]) if has('b873_deposited_beside_inside.txt') else 'no table drawn'),
          '', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b873 CLOSED AS A RECORD CLOSE: THE OUTCOME (7)(%s) ; GROUPS BUILT %d OF 4 ; DISPATCHES %d OF 14 ; THE TAG %s %s ; MAIN AT %s ; '
          'THE COMPARISON %s ; THE LEDGER LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.0f WITH THE TWO WAITS APART.**' % (
              out, sum(1 for _g, _w, _p, it in GROUPS if item(it)), len(sends), TAG, ('CUT AT %s' % TIP) if tag_cut else 'NOT CUT', (kr.get('main') or 'UNREAD')[:8],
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
