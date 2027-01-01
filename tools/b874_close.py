# -*- coding: utf-8 -*-
"""tools/b874_close.py -- b874, (R484)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b874's own: carried from tools/b873_close.py by the fold and WRITTEN WHOLE here at component 4 from (R484)'s own lines, in the form of
b873's page ((R484)(2)(ja): "THE PAGE OF THE CLOSE TOOL AND THE FEET OF THE LEDGER-LINES TOOL ARE SET FROM THIS RULING'S OWN LINES, WRITTEN
WHOLE, in the form of b873's page, and no line of b873's own outcome is left standing in them"). b790's close (tools/b790_close.py) is read
as a module, its helpers and its scan arms used unchanged in what they read, its act-level names set to this act's at import; b855's keys
tool is read for its identifiers alone (the planted control of the identifier scan); the scans and the helpers below stand as carried. The
page holds (10) in its order, one disposition each, none silent; then (11)'s defaults as used, the read-backs, the events and defects, the
expectations (N1) to (N12) each on its own, (12) as this ruling gives it, (16) and (17) in plain words, and the root of (14). No opening run
from source was sent ((3)(e): the save under main FOUND), so no wait but the root's stands apart from the ceiling ((3)(a)). A bank not yet
written prints NOT YET WRITTEN, so that a dry run before the act's end runs to its foot. No line of a file of Schema/ZQ/OffZero/ is read or
printed, no numeral of the box and none of the toy point is written ((15)). Committed before any run.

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
import b874_ledgerlines as LL  # noqa: E402  (the feet's needles and (7)'s sentences, one source with the ledger lines)
import b874_source_build as SB  # noqa: E402  (the facts of a run's artifact, read as text)

ACT = 'b874'
NL = '\n'
OPENING = '2027-01-01T16:02:45Z'   # ### the opening row, step 1 (relay 65dbd033)
OPENING_ROW = '65dbd033'
SCANS = 'b874_close_scans'
CLOSING = 'b874_closing.txt'
HOOK_BANK = 'data/b874_hook_refusals.txt'
GATED_AT = '40f68411'              # ### the gated repository's main at the act's start; it takes no file at this act ((15))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
V066, V065, V064, V063 = 'v0.66', 'v0.65', 'v0.64', 'v0.63'
TAG = LL.TAG
TIP = LL.TIP
MAIN_BEFORE = '244b880bca4c0b0111c63b4d91dfca9a84d6dae3'   # ### main as b873 left it, the commit of v0.66, the branch's base
SAVE_AT = '48e0b2649045e1d60d96b4820ea9a8d731a038ae'       # ### the save under main the opening of (3)(e) read, made by b873's opening run
BRANCH = 'push-b874-line'
REF_RUN = 53085742108              # ### b873's run from source at 244b880b, the reference of (5)(e)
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
CEIL_END = '2027-01-02T01:02:45Z'    # ### the opening row + 9 h, before the root`s wait
SEND_BY = RP['send_by_at_clock']     # ### the run of (5)(c) sent by (hour 4.00)
BACK_BY = RP['return_by_at_clock']   # ### that run back by (hour 8.46)
CLOSE_BY = RP['begin_close_at_clock']   # ### the close begun by (hour 8.80)

GROUPS = (   # ### (4): the group, its words, its file, its item in the dispatch tool
    ('(4)(a)', 'THE COUNT OVER CARRIER AND MULTIPLICITY, AND THE ROW one_le_mult, [T](1)', 'SIDEExplicitFormula/Schema/Drops/CfgCount.lean', 'group_a'),
    ('(4)(b)', 'THE ROW (K1) WHERE THE EXPLICIT FORMULA IS GIVEN AT EVERY TEST, [T](2)', 'SIDEExplicitFormula/Schema/Drops/EvenTests.lean', 'group_b'),
    ('(4)(c)', 'THE ROW (K1) WHERE THE EXPLICIT FORMULA BINDS EVEN TESTS, A WITNESS, [T](3)', 'SIDEExplicitFormula/Schema/Drops/EvenWitness.lean', 'group_c'),
    ('(4)(d)', 'THE ROW finite_window, A WITNESS, [T](4)', 'SIDEExplicitFormula/Schema/Drops/NoWindow.lean', 'group_d'),
)
STATEMENTS = (   # ### [T](1) to [T](4): the item, its group`s item, the seat's name(s); each read in data/b874_statements.txt for its file and line
    ('[T](1)(i) the count over a carrier and a multiplicity', 'group_a', ('cfgCount',)),
    ('[T](1)(ii) it is the count', 'group_a', ('hcount_iff_cfgCount',)),
    ('[T](1)(iii) the structure with one_le_mult removed', 'group_a', ('WeilConfigNoOneLe',)),
    ('[T](1)(iv) every configuration of the schema gives one', 'group_a', ('toNoOneLe',)),
    ('[T](1)(v) the row one_le_mult, a witness', 'group_a', ('drop_one_le_mult_witness',)),
    ('[T](2)(i) the class with evenness removed', 'group_b', ('classK_noK1', 'classK_sub_noK1')),
    ('[T](2)(ii) the configuration with the formula at every test', 'group_b', ('WeilConfigAllTests', 'WeilConfigAllTests.toWeilConfig')),
    ('[T](2)(iii) the row (K1), holds without it over that structure', 'group_b', ('drop_K1_holds_allTests',)),
    ('[T](3)(i) a test h ⋆ h̃ that is not even', 'group_c', ()),
    ('[T](3)(ii) the witness of (K1)', 'group_c', ()),
    ('[T](4)(i) the structure with finite_window removed', 'group_d', ()),
    ('[T](4)(ii) the witness of finite_window', 'group_d', ()),
)
CONTROLS5 = (
    ('[T](5)(i) the structure is the schema`s less one field', 'group_a', ('toNoOneLe', 'toNoOneLe_carrier', 'toNoOneLe_mult', 'toNoOneLe_rhs')),
    ('[T](5)(ii) the witness lacks the one field', 'group_a', ('noOneLeWitness_not_one_le_mult', 'drop_one_le_mult_witness')),
    ('[T](5)(iii) the compiled criterion recovered', 'group_b', ('allTests_classK_iff_online',)),
    ('[T](5)(iv) positivity on classK at the witness of (K1)', 'group_c', ()),
    ('[T](5)(v) the witness of finite_window lacks the one field', 'group_d', ()),
)
TOOLS = (   # ### (2)(ja): the tool, the act it comes from, how it came, its dry run and its runs
    ('tools/b874_controls.py', 'b873', 'the fold`s carry (events (10)), set to this act`s six items at d78244ea', 'its controls before its first send ; each dispatch`s row committed before its send'),
    ('tools/b874_saves.py', 'b873', 'the fold`s carry, its label mended at f74e060b (defects (a))', 'dry, then its read at step zero (data/b874_saves.txt) ; read again after (5)'),
    ('tools/b874_prints.py', 'b873', 'the fold`s carry, set to v0.66 and b873`s four files at component 4', 'its files-differ at e3c0ed39, controls 52 of 52 (data/b874_files_differ.txt)'),
    ('tools/b874_print_comparison.py', 'b873', 'the fold`s carry, its reference set to b873`s run 53085742108 at ffbda001 (defects (d))', 'its control form, 9 of 9, before its run'),
    ('tools/b874_remote_heads.py', 'b873', 'the fold`s carry, set for v0.67 at ffbda001 (defects (d))', 'its controls 9 of 9 ; run after the last push'),
    ('tools/b874_source_build.py', 'b873', 'the fold`s carry, its reference set at ffbda001 (defects (d))', 'its read of the run of (5)(c)'),
    ('tools/b874_route_read.py', 'b873', 'the fold`s carry, set at step zero', 'dry, then run at step zero (data/b874_route_read.txt, controls 8 of 8)'),
    ('tools/b874_route_check.py', 'b873', 'the fold`s carry, its five readings written for this act at 295fe9d8', 'dry, then written at e3c0ed39 (events (31))'),
    ('tools/b874_statements.py', 'b873', 'the fold`s carry, set to this act`s five items', 'its controls 9 of 9, dry, then written while the run of (5)(c) went (events (37))'),
    ('tools/b874_field_use.py', 'THIS ACT`S OWN', 'written with its planted controls, committed at f3c1bcd3 ; mended forward (events (30), (34), (35), (36))', 'its controls, dry, then written at e3c0ed39, controls 10 of 10 (events (37))'),
    ('tools/b874_drops_table.py', 'THIS ACT`S OWN', 'written with its planted controls, committed at f3c1bcd3', 'its controls 8 of 8, dry, then written at e3c0ed39 (events (37))'),
    ('tools/b874_table.py', 'b873', 'the fold`s carry', 'its dry before its run'),
    ('tools/b874_close.py', 'b873', 'the fold`s carry, WRITTEN WHOLE from (R484) at component 4', 'this page dry before written'),
    ('tools/b874_ledgerlines.py', 'b873', 'the fold`s carry, WRITTEN WHOLE for this act`s feet and [L2] at component 4', 'its dry before its write'),
    ('tools/b874_price.py', 'b873', 'the fold`s carry', 'dry, then run at step zero (data/b874_price.txt)'),
    ('tools/b874_worklist.py', 'b873', 'the fold`s carry, set at step zero (events (4))', 'read by the standing tools'),
    ('tools/b874_address_scan.py', 'b873', 'the fold`s carry', 'run at each commit by the one-call tool'),
    ('tools/b874_prepaths.py', 'b873', 'the fold`s carry', 'run at step zero'),
    ('tools/b874_repair_controls.py', 'b873', 'the fold`s carry, set again at 3c017471 (events (21))', 'run once, BEFORE THE FAULT READ, AFTER CLEAN'),
)
NOT_RUN = ('the keys tool, the registry tool, the re-pin reader, the builder, the Glossaries, the gate tools, the entry, the tool for ERRATA, the plan, '
           'the records tool, the READMEs tool and the levelling route ((2)(ja): "NO TOOL OF A PAPERS ACT IS RUN but the table tool")')
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2: amendment row 1 ; data/b874_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b874-preroot in the relay, moved forward before each push ; push-b874-line in the kernel, pushed by the gate with --scratch at each group`s commit (events (24)) ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist set to (R484), the W list banked'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s drafts, waits and checks in the scratch folder, the runs` artifacts in the act`s run folder on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of the relay ; one push stopped at its checkout, nothing pushed, the branch brought forward and the push sent again (events (28))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', '%(papers)s'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'AS (R484)(2)(jc) below'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2, straight after the opening row (data/b874_amendments.json)'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'AS (R484)(2)(jc) below ; the progress note written at the record close'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: the gated repository takes no file at this act ((15))'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: no group wanted a mend, each green at its first dispatch ; the field-use tool and three carried tools mended by forward commits before their runs (events (30), (34), (35), (36) ; defects (d)) ; no pushed commit rewritten'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; the host`s stop of events (32) continued on the author`s word, no question composed'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the files-differ tool`s 52 of 52, the route check`s controls, the statements tool`s 9 of 9, the field-use tool`s 10 of 10, the table tool`s 8 of 8, the comparison`s 9 of 9 ; the ledger tool`s planted feet ; this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'AS (R484)(2)(jc) below'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; no numeral of the box or of the toy point written ; the lines of Schema/ZQ/ in the field-use bank printed masked'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'USED once: the host`s stop for low memory after b85917a3 landed, continued by the author`s word, the commit read back and its row written by the record route (events (32))'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R484)(2)(jb) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted, no save deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: step zero whole before component 1, no opening run from source to wait on (events (13) to (23))'),
    ('(R484)(2)(ja)', 'THE TOOLS', 'USED: as THE TOOLS above ; each under this act`s name and committed before its run ; the kernel route`s allowance set to the print list and the list of imports'),
    ('(R484)(2)(jb)', 'THE PARTS BY (2)(af)', 'USED: the read of (3)(e), each group in its order, the route check, the files differing and the send, the bank of statements with the read of the fields and the table of the rows, '
     'the prints with the comparison, the tag, the list read again and the table, the ledger lines ; each dispatch`s row committed before its send ; the kernel`s remote read before each kernel commit and push'),
    ('(R484)(2)(jc)', 'THE REPEATS, RESTATED ; THE TWO CALLS AFTER A SUMMARY', '%(summaries)s'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', '%(pcap)s'),
    ('over the ceiling', 'the order of (3)(c)', '%(over)s'),
    ('a dispatch not returned at the hour the table prints', 'read when it returns, nothing sent after it', '%(late)s'),
    ('a stop of any kind', '(2)(ae), no question', 'USED once: the host`s stop for low memory (events (32)), continued by the author`s word'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: none met to this page'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('the list of (3)(e) refused, or the save under main NOT THERE', 'one line, the opening run from source', 'NOT USED: the list read at step zero, the save under main FOUND'),
    ('the four pages not handed as files', 'the row stands as [L2] gives it, nothing asked', 'USED: no file handed ([W61]) ; [L2] entered as given, nothing asked'),
    ('a group`s dispatch other than green', 'one commit more, the dispatch again within the cap', 'NOT USED: each group KERNEL at its first dispatch'),
    ('a step that wants a premise', 'the group stops, printed and carried, no question', 'NOT USED: no step wanted a premise'),
    ('a statement stated otherwise than [T]', 'both printed with the reason', 'NOT USED: each statement of [T](1) and [T](2) compiled in its mathematics as given, under the seat`s names printed beside each item'),
    ('an object of [T](0) at another line', 'both printed, the file governs', 'NOT USED: the route read found none at another line (data/b874_route_read.txt)'),
    ('a file differing beyond the allowance before the run', 'no run, no tag, the file named', 'NOT USED: none (data/b874_files_differ.txt)'),
    ('the word not naming the tag', 'the run read, no tag', 'NOT USED: the word names v0.67 (data/b874_author_words.txt :18)'),
    ('an edit beyond the allowance, a dependency, the toolchain, the manifest, the workflow, a larger runner, a lower hold, a setting', 'not taken, one line, carried', 'NOT USED: none needed'),
    ('a carry the route refuses', 'an event, the tool written from its source', 'NOT USED: no carry refused'),
    ('the host`s restart flag set at a commit', 'an event, the act goes on ([W6])', 'NOT USED: the flag clear at every commit'),
)
LEADS = (
    ('(i)', 'THE COUNT BY THE DEFINITIONS', 'CHECKED AND USED: hcount_iff_cfgCount by Iff.rfl, (R4) YES (data/b874_route_check.txt)'),
    ('(ii)', 'THE WITNESS OF one_le_mult ON A PAIR SET OF TWO REAL NUMBERS', 'CHECKED AND USED: pairCarrier with reflect_real, pairCarrier_finite and cfgCount_zero'),
    ('(iii)', 'THE FORWARD HALF WITHOUT EVENNESS', 'CHECKED AND USED: drop_K1_holds_allTests from right to left, the formula at the test without its evenness, by paperFT_weilTest'),
    ('(iv)', 'A TEST h ⋆ h̃ THAT IS NOT EVEN', 'NOT MET: group (4)(c) not begun'),
    ('(v)', 'THE WITNESS OF (K1)', 'NOT MET: group (4)(c) not begun'),
    ('(vi)', 'THE FORMULA AT THE WHOLE STRIP', 'NOT MET: group (4)(d) not begun'),
    ('(vii)', 'THE COUNT AT THE WHOLE STRIP', 'NOT MET: group (4)(d) not begun'),
    ('(viii)', 'THE SAVE UNDER MAIN READ BY THE ACT`S BRANCH AT ITS OPENING DISPATCH BY THE KEY`S PREFIX', '%(lead_viii)s'),
)
NOT_TAKEN = (
    'A file that stands at v0.66 beyond the allowance of (4)(e): not taken up ; none edited ((12), (15)).',
    'README.md: not taken up ((12), (15)).',
    'The workflow`s file: not taken up ; not edited ((12), (15)).',
    'A sentence of a paper, an edition or an entry at the gate: not taken up ; the gated repository took no file ((12), (15)).',
    'A record or a version at Zenodo: not taken up ; no call went to Zenodo ((12), (15)).',
    'The delete of a save: not taken up ; no save deleted by the seat or a tool ((12), (15)).',
    'The hold, the cap of restarts and the size of a part: not taken up ; each stands as it was ((12), (15)).',
    'A statement of any row about ζ, an L-function or the control: not taken up ; each statement is about a structure ((12)).',
    'THE FOUR ROWS THAT STAY NOT DECIDED, strip, reflect_mem, mult_reflect and count: each read by (6)(c) (data/b874_field_use.txt) and stated by no theorem of this act ((12)).',
)
LEFT = (
    'THE STATEMENT OF EACH OF THOSE FOUR ROWS: with the navigator, designed from data/b874_field_use.txt, for a Lean act under its own ruling where the author chooses one ((12)).',
    'THE GROUPS (4)(c) AND (4)(d), NOT BEGUN at this act ((3)(c), no miss): the witness of (K1) where the formula binds even tests and the witness of finite_window, their rows as b785 had them, for the act that takes them up.',
    'THE PAPERS ACT that writes what b871, b873 and this act built into the papers that tell them, Invariance Barriers in Analytic Number Theory at its passage on one field combined two ways and the criterion paper at its account of the criterion over configurations among them, with the rows that cite SIDE-explicit-formula set to the newest tag: under its own ruling after the navigator`s whole read of each paper ([W48], (12)).',
    'THE README OF SIDE-explicit-formula, its rows and its dated line, whose line :7 names the tag v0.63: with that papers act ((12)).',
    'THE SUCCESSOR OF SEED 18, whether it promotes: the author`s to rule ((9), (12)).',
    'THE FIVE PLACES b869`s gate set beside its items (data/b869_gate_read_EPS.txt :63 to :72): with the navigator, for the next papers act ((12)).',
    'THE ACT ROOTS of b864, b866, b867, b868, b869, b870, b871 and b873, and of this act: not made at their closes and not ordered here ((12)).',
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
    r = subprocess.run(['git', '-C', EF, 'ls-remote', 'origin', 'refs/heads/main', 'refs/heads/%s' % BRANCH, 'refs/tags/%s^{}' % V066, 'refs/tags/%s^{}' % V065,
                        'refs/tags/%s^{}' % V064, 'refs/tags/%s^{}' % V063, 'refs/tags/%s^{}' % TAG], capture_output=True, text=True)
    rem = dict((l.split()[1], l.split()[0]) for l in (r.stdout or '').split(NL) if len(l.split()) == 2)
    got = dict(main=rem.get('refs/heads/main'), branch=rem.get('refs/heads/%s' % BRANCH), v066=rem.get('refs/tags/%s^{}' % V066), v065=rem.get('refs/tags/%s^{}' % V065),
               v064=rem.get('refs/tags/%s^{}' % V064), v063=rem.get('refs/tags/%s^{}' % V063), tag=rem.get('refs/tags/%s^{}' % TAG))   # ### each tag peeled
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
    """every declaration of the bank's section (i), by its file head and its row '  [n] <keyword> <name> -- :a-:b', and the citable items' form"""
    S = C.rd('b874_statements.txt') if has('b874_statements.txt') else ''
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


def named(DC, rows, begun):
    out = []
    for what, it, names in rows:
        if it not in begun:
            out.append('    %s: NOT COMPILED: group %s NOT BEGUN at this act ((3)(c), no miss)' % (what, it[-1]))
            continue
        f = [(n, DC[n]) for n in names if n in DC]
        out.append('    %s: %s -- %s' % (what, 'COMPILED AS GIVEN' if len(f) == len(names) else 'NOT FOUND IN THE BANK: %s' % ', '.join(n for n in names if n not in DC),
                                         ' ; '.join('%s (%s :%s)' % (n, x[0].rsplit('/', 1)[-1], x[1]) for n, x in f)))
    return out


def field_reads():
    """per field of data/b874_field_use.txt: the declarations h2_sign_cfg_imp_online calls that read it in the strict reading, by kind and name"""
    out, cur, kind, decl = {}, None, None, None
    L = lines_of('b874_field_use.txt')
    for i, l in enumerate(L):
        m = re.match(r'^## (\w+)(?: \(A CONTROL ON THE READ\))? -- reads ', l)
        if m:
            cur = m.group(1)
            out[cur] = []
            continue
        m = re.match(r'^  (\S+) :(\d+) -- (PROJECTION|PATTERN) -- in (\S+)$', l)
        if m and cur:
            kind, decl = m.group(3), (m.group(4), m.group(1).rsplit('/', 1)[-1], m.group(2))
            continue
        if cur and decl and l.startswith('      h2_sign_cfg_imp_online: YES'):
            strict_no = i + 1 < len(L) and L[i + 1].strip() == 'THE STRICT READING: NO'
            if not strict_no:
                out[cur].append((kind,) + decl)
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
    # ### the close begun at the scans of the close, its first run (the time in the scans bank's head), else now (a dry before the close)
    sch = re.search(r'\((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ); tools/b874_close.py scans\)', (lines_of(SCANS + '.txt') or [''])[0])
    begun = sch.group(1) if sch else now
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s == 'NOT AT THE REMOTE']
    reads, sends = dispatches()
    item = lambda it: [n for n in sorted(sends) if sends[n]['item'] == it]   # noqa: E731
    begun_g = set(it for _g, _w, _p, it in GROUPS if item(it))
    run_n = (item('run') or [None])[-1]
    run = reads.get(run_n)
    led = C.jl('b874_ledgerlines.json') if has('b874_ledgerlines.json') else {}
    out = led.get('outcome') or 'NOT YET SET'
    SR = saves_readings()
    DC = decls()
    FR = field_reads()
    cmpt = C.rd('b874_print_comparison.txt') if has('b874_print_comparison.txt') else ''
    sbt = C.rd('b874_source_build.txt') if has('b874_source_build.txt') else ''
    pr = re.findall(LL.RX_PRINTS, cmpt)
    so = re.findall(LL.RX_SOURCE, sbt)
    ro = re.findall(LL.RX_ROUTE, C.rd('b874_route_check.txt')) if has('b874_route_check.txt') else []
    dt = re.findall(LL.RX_DROPS, C.rd('b874_drops_table.txt')) if has('b874_drops_table.txt') else []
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
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R484)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b874_close.py closing)' % (ACT, now), '',
         '### The ruling (R484), delivered as one file, 100,217 bytes, sha256 bbc9e7583ec73b4e (data/b874_ferry.txt ; its texts data/b874_texts.txt).',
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
         '  THE LEFTOVERS OF b873 ((1)): TAKEN: its last push capture, the scan appends of its closing commits and its table reader`s yield data/b873_table.txt, never staged at its close, '
         'each with this act`s opening row (%s ; events (7), (8)) ; its hook`s refusals: none after its page ; its act root NOT THERE (not made at its close)' % OPENING_ROW,
         '  THE CORRIGENDUM ((1)): ' + foot('b874_corrigendum.txt')[:300],
         '    the lines (oq) to (ou) entered in this act`s corrigendum bank (data/b874_corrigendum.txt), in no ledger of the papers, open to the author`s strike',
         '  THE TOOLS OF (2)(ja), each with the act it comes from, how it came and its dry run:']
    G += ['    %s, from %s, by %s ; %s' % t for t in TOOLS]
    G += ['  THE READ OF (3)(e) (data/b874_saves.txt, its first reading): %s' % (SR[0][2] if SR else 'NOT YET WRITTEN'),
          '    THE OPENING RUN FROM SOURCE: NOT SENT, the save under main FOUND at 48e0b264 ; dispatch 1 restored it by the key`s prefix: matched %s, by prefix %s, files before %s' % (
              (c1.get('matched') or '-')[-40:][:8], c1.get('by_prefix'), c1.get('files_before')),
          '  THE LIST OF NEW FILES OF (3)(g) (data/b874_new_files.txt): ' + foot('b874_new_files.txt'),
          '  THE ROUTE READ OF (3)(h) (data/b874_route_read.txt): ' + foot('b874_route_read.txt') + ' ; no object of [T](0) at another line or reading otherwise',
          '  EACH GROUP OF (4):']
    for g, what, path, it in GROUPS:
        ns = item(it)
        if not ns:
            G.append('    %s %s: NOT BEGUN ((3)(c), no miss ; events (27)) ; %s not written in the kernel' % (g, what, path))
            continue
        cms = sorted(set((sends[n].get('sha') or '')[:8] for n in ns))
        nl = len(kg('show', '%s:%s' % (TIP, path)).split(NL)) - 1
        G.append('    %s %s: BUILT, %s, %d lines at %s ; commits %s ; dispatches %s, the last %s' % (
            g, what, path, nl, TIP, ', '.join(cms), ', '.join(str(n) for n in ns), reads[ns[-1]]['verdict'] if ns[-1] in reads else 'NOT READ'))
    G += ['  EACH STATEMENT OF [T](1) TO [T](4), BY THE SEAT`S NAMES:']
    G += named(DC, STATEMENTS, begun_g)
    G += ['  EACH CONTROL OF [T](5):']
    G += named(DC, CONTROLS5, begun_g)
    G += ['    [T](5)(vi) the files differing: as (5)(b) below',
          '  THE DISPATCHES, %d of the cap 14 (groups %d of 12):' % (len(sends), sum(1 for n in sends if sends[n]['item'].startswith('group_')))]
    for n in sorted(sends):
        s, r = sends[n], reads.get(n)
        G.append('    dispatch %d, %s, licence %s, sent %s at %s, built %s, the restore %s, the save %s: %s' % (
            n, s['item'], ('data/b874_ferry.txt :%s' % (s.get('licence') or {}).get('line')) if isinstance(s.get('licence'), dict) else s.get('licence'), s['at'], s.get('at_ref'),
            (s.get('sha') or '')[:8], s.get('restore'), s.get('save'),
            ('run %s, %s, run %s min, build %s min' % (r['run'], r['verdict'], r.get('run_min'), r.get('build_min'))) if r else 'run %s NOT READ AT THIS PAGE' % s.get('run')))
        if r:
            ck = r.get('cache') or {}
            G.append('      the cache`s record: hit %s ; matched %s ; files before %s ; restored %s ; from source %s ; save %s ; save input %s' % (
                ck.get('hit'), (ck.get('matched') or '-')[-40:][:8], ck.get('files_before'), ck.get('restored'), ck.get('from_source'), ck.get('save'), ck.get('save_input')))
    G += ['  THE ROUTE CHECK OF (5)(a) (data/b874_route_check.txt): ' + foot('b874_route_check.txt'),
          '  THE FILES DIFFERING OF (5)(b) (data/b874_files_differ.txt): ' + ' | '.join(l[3:].strip() for l in lines_of('b874_files_differ.txt') if l.startswith(('## THE COUNT', '## THE VERDICT')))]
    G += ['  THE RUN OF (5)(c) (data/b874_source_build.txt): ' + (('; '.join(so[0])) if so else 'NOT YET WRITTEN')]
    G += ['    ' + l for l in lines_of('b874_source_build.txt') if l.startswith(('## THE VERDICT', '## THE LINE', '## THE RESTARTS', '## THE PARTS'))]
    if runf:
        G.append('    the parts: %s ; chunks %d ; stops %d ; restarts %d ; LOW %s MB ; %s' % (
            ' | '.join(runf['parts']) or 'one part', runf['chunks'], len(runf['stops']), len(runf['restarts']), runf['low'], (runf['completed'] or ['no COMPLETED line'])[-1]))
    G += ['  THE PRINTS BY NAME AND THE COMPARISON OF (5)(e) (data/b874_print_comparison.txt, beside b873`s run %d): %s' % (REF_RUN, foot('b874_print_comparison.txt'))]
    G += ['  THE TAG ((5)(f)): %s' % (
        ('CUT: %s at %s, peeled at the remote %s ; main at the remote %s, brought forward from 244b880b ; v0.66 at %s, v0.65 at %s, v0.64 at %s, v0.63 at %s, unmoved ; push capture: %s' % (
            TAG, TIP, (kr.get('tag') or '')[:8], (kr.get('main') or 'UNREAD')[:8], (kr.get('v066') or 'UNREAD')[:8], (kr.get('v065') or 'UNREAD')[:8], (kr.get('v064') or 'UNREAD')[:8],
            (kr.get('v063') or 'UNREAD')[:8], 'DONE, main and 1 tag pushed and read back' if tagdone else 'NO DONE LINE')) if tag_cut else
        'NOT CUT: %s ; main at the remote %s' % (('the run ' + so[0][2]) if so and not so[0][2].startswith('AS') else
                                                ('the comparison ' + pr[0][4]) if pr and not pr[0][4].startswith('AS') else 'not reached at this page', (kr.get('main') or 'UNREAD')[:8]))]
    G += ['  THE BANK OF STATEMENTS OF (6)(a) (data/b874_statements.txt): ' + foot('b874_statements.txt'),
          '    with the tag, data/b874_statements_tagged.txt: ' + foot('b874_statements_tagged.txt'),
          '  THE READ OF THE FIELDS OF (6)(c) (data/b874_field_use.txt): ' + foot('b874_field_use.txt')]
    for fld in ('strip', 'reflect_mem', 'mult_reflect', 'count', 'one_le_mult', 'finite_window'):
        rows = FR.get(fld, [])
        G.append('    %s%s: read, in the strict reading, by %d declaration(s) h2_sign_cfg_imp_online calls: %s' % (
            fld, ' (a control)' if fld in ('one_le_mult', 'finite_window') else '', len(rows),
            ' ; '.join('%s in %s (%s :%s)' % (k.lower(), n, f, ln) for k, n, f, ln in rows) or 'none'))
    G += ['  THE TABLE OF THE ROWS OF (6)(d) (data/b874_drops_table.txt): ' + foot('b874_drops_table.txt'),
          '  THE READ OF (6)(b) (data/b874_saves.txt, its last reading): %s' % (SR[-1][2] if len(SR) >= 2 else 'NOT YET WRITTEN')]
    main_save = [e for e in (SR[-1][1] if len(SR) >= 2 else []) if e['ref'] == 'refs/heads/main' and e['key'].endswith(SAVE_AT)]
    bsaves = [e for e in (SR[-1][1] if len(SR) >= 2 else []) if e['ref'] == 'refs/heads/%s' % BRANCH]
    G += ['    the saves under the act`s branch: %s' % (' ; '.join('%s %d bytes, last read %s' % (e['key'][-40:][:8], e['size'], e['last']) for e in bsaves) or 'NONE IN THE LIST'),
          '  FOR THE ACT AFTER, ONE LINE ((6)(b)): %s' % (
              ('the save under main stands at 48e0b264, %d bytes, last read %s, the list %s beside the platform`s limit of 10 GB ; main`s head%s holds new files '
               'above that save and no edit of a file under it, so that a build restored from it builds the new files and nothing else ; the next act that writes Lean may '
               'therefore open on that save where its list shows it standing.' % (
                   main_save[0]['size'], main_save[0]['last'], (re.search(r'ENTRIES \d+, [\d.]+ MB', SR[-1][2]) or re.search('', '')).group(0), ', at the tag,' if tag_cut else ''))
              if main_save else ('THE SAVE UNDER MAIN AT 48e0b264 NOT IN THE LAST LIST: left by the platform`s own hand, no fault of the act ; the next act that writes Lean opens with a run from source at main that saves'
                                 if len(SR) >= 2 else 'NOT YET READ')),
          '  THE TABLE OF (17) (data/b874_deposited_beside_inside.txt): %s' % (
              ('DRAWN: ' + foot('b874_table.txt')) if has('b874_deposited_beside_inside.txt') else ('NOT DRAWN: no tag cut, b873`s table stands' if not tag_cut else 'NOT YET DRAWN')),
          '    ' + ((foot('b874_deposited_beside_inside.txt')) if has('b874_deposited_beside_inside.txt') else '-'),
          '  THE SENTENCE OF (7)(%s): "%s"' % (out, LL.SENT['a'] if out == 'a' else (LL.SENT['b_head'] + ' ' + LL.SENT['b_tail']) if out == 'b' else 'NOT YET SET'),
          '    group (4)(c), the witness of (K1): NOT BEGUN ; group (4)(d), the witness of finite_window: NOT BEGUN',
          '  THE LEDGER LINES OF (9): ' + foot('b874_ledgerlines.txt'),
          '    the papers` push: %s' % (', '.join(caps_pp) or 'NOT YET PUSHED'),
          '    the row [L2] of the BIBLIOGRAPHY as the ruling gives it, with no file: the author handed none and none was asked ([W61]) ; no line of ERRATA, FINDINGS or REGISTRY written ; '
          'the line of the successor of Seed 18 (EMERGING_RESEARCH_PROGRAMMES.md :121) not rewritten and given no line beneath it',
          '  THE CORRIGENDUM LINES (oq) TO (ou): ENTERED, as (1) above',
          '  THE ENTRIES OF [W] ([W1], [W3], [W5], [W6], [W44], [W48], [W54], [W56], [W60], [W61]): BANKED at data/b874_author_words.txt by tools/standing/append.py at 16:01:10Z, before any '
          'clause resting on one, with the opening word verbatim and its time (:16 to :18) ; the word NAMES THE TAG v0.67: YES ; none struck',
          '  THE LEADS OF [T](6):']
    lead_viii = ('CHECKED AND USED: dispatch 1 matched the save at %s by prefix, files before %s ; dispatch 2 the entry dispatch 1 left under the act`s branch' % (
        (c1.get('matched') or '-')[-40:][:8], c1.get('files_before')) if c1.get('restored') and (c1.get('matched') or '').endswith(SAVE_AT) else 'NOT MET')
    G += ['    %s %s: %s' % (a, b, c % dict(lead_viii=lead_viii) if '%(' in c else c) for a, b, c in LEADS]
    G += ['  THE LIST OF (3)(d): data/b874_writes_after_lock.txt, banked at step zero ; at a record close it runs from the opening row',
          '  THE SEAT`S PRICE FOR A GROUP NOT BUILT: groups (4)(c) and (4)(d), NOT BEGUN: each wants its Lean drafted, one dispatch of about 5 minutes with the restore on, and a read ; '
          'at the read of group (a) the hour of (5)(c) stood some 1.6 h off with group (b) and the route check before it (events (27))',
          '  THE TOOLS NAMED NOT RUN: ' + NOT_RUN,
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    sm = [re.search(r'\((\d+)\) THE SUMMARY at :(\d+) \((\S+)\): THE SEAT`?\'?S \[(CLOSE|CLAIM)', l) for l in lines_of('b874_events.txt')]
    sm = [m for m in sm if m]
    summaries = 'the summaries met, each with the two calls that followed it: ' + ' ; '.join(
        ':%s (%s) %s (events (%s))' % (m.group(2), m.group(3), 'HELD' if m.group(4) == 'CLOSE' else 'NOT HELD, the chain read not the next call (defects (%s))' % {'42952': 'e'}.get(m.group(2), 'b'), m.group(1)) for m in sm)
    papers = ('USED: the ledger lines in one papers commit under the record close`s phase, its step row committed before the push, pushed and read back (%s)' % ', '.join(caps_pp)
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
    G.append('  SIDE-explicit-formula: remote main %s, %s %s, %s %s, %s %s, %s %s, %s %s, %s %s (%s) ; the act`s commits %d (%s) ; under a remote head %d ; main local %s' % (
        (kr.get('main') or 'UNREAD')[:8], BRANCH, (kr.get('branch') or 'UNREAD')[:8], TAG, (kr.get('tag') or 'ABSENT')[:8], V066, (kr.get('v066') or 'UNREAD')[:8],
        V065, (kr.get('v065') or 'UNREAD')[:8], V064, (kr.get('v064') or 'UNREAD')[:8], V063, (kr.get('v063') or 'UNREAD')[:8], khow, len(krows),
        ', '.join(r['commit'][:8] for r in ksteps), sum(1 for _c, s in krows if s != 'NOT AT THE REMOTE'), kg('rev-parse', 'main').strip()[:8]))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes no file at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b874_events.txt) ; defects %d (data/b874_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b874_hook_refusals.txt') if l.strip()])), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN ((N2) and (N3) controls in their mathematics, each a test in its Lean ; the rest tests)']
    n7 = sum(len(kg('show', '%s:%s' % (TIP, p)).split(NL)) - 1 for _g, _w, p, it in GROUPS[:2])
    hits_bank = [l for l in lines_of(SCANS + '.txt') if l.startswith('### ### ')]
    d2 = reads.get(2) or {}
    R = ro[0] if ro else ('-',) * 9
    fr_rm = [x for x in FR.get('reflect_mem', []) if x[0] == 'PROJECTION']
    fr_mr = [x for x in FR.get('mult_reflect', []) if x[0] == 'PROJECTION']
    G += ['  (N1) %s -- the list at step zero: %s ; no opening run from source sent ; dispatch 1 restored %s by prefix %s, files before %s' % (
              'HOLDS' if ('AT 48e0b264: FOUND' in sr0 and not item('source_open') and c1.get('restored') and (c1.get('matched') or '').endswith(SAVE_AT)
                          and str(c1.get('files_before')) not in ('None', 'none', '0')) else 'DOES NOT HOLD',
              sr0[:120] or '-', (c1.get('matched') or '-')[-40:][:8], c1.get('by_prefix'), c1.get('files_before')),
          '  (N2) %s -- group (a) %s at its first dispatch ; the count`s equivalence by the definitions alone, (R4) %s ; the witness binding nothing, (R2) %s' % (
              'HOLDS' if R[6] == 'YES' and R[4] == 'YES' and d1.get('verdict') == 'KERNEL' else 'DOES NOT HOLD', d1.get('verdict'), R[6], R[4]),
          '  (N3) %s -- group (b) %s at its first dispatch ; its statement binding a configuration of the new structure alone, (R1) %s ; h2_sign_cfg_imp_online called by name, (R3) %s' % (
              'HOLDS' if R[3] == 'NO' and R[5] == 'YES' and d2.get('verdict') == 'KERNEL' else 'DOES NOT HOLD', d2.get('verdict'), R[3], R[5]),
          '  (N4) NOT TESTED -- group (4)(c) not begun',
          '  (N5) NOT TESTED -- group (4)(d) not begun',
          '  (N6) %s -- %s' % ('HOLDS' if R[8] == 'YES' else 'DOES NOT HOLD', foot('b874_route_check.txt')),
          '  (N7) %s -- the two groups of the target take %d lines (CfgCount.lean and EvenTests.lean at %s) against 150 to 330' % ('HOLDS' if 150 <= n7 <= 330 else 'DOES NOT HOLD', n7, TIP),
          '  (N8) %s -- %s' % ('HOLDS' if 'NO FILE DIFFERS' in ''.join(lines_of('b874_files_differ.txt')) else 'DOES NOT HOLD',
                               ' | '.join(l[3:].strip() for l in lines_of('b874_files_differ.txt') if l.startswith('## THE COUNT'))[:200]),
          '  (N9) %s -- run %s %s, restarts %s, the build %s min against 125 to 180 ; %s' % (
              ('HOLDS' if so and so[0][2].startswith('AS') and pr and pr[0][4].startswith('AS') and bmin is not None and 125 <= bmin <= 180 else 'DOES NOT HOLD') if run else 'NOT TESTED',
              (run or {}).get('run'), (run or {}).get('verdict'), len(runf['restarts']) if runf else '-', '%.1f' % bmin if bmin is not None else '-', foot('b874_print_comparison.txt')[:200]),
          '  (N10) %s -- the tag %s at the remote %s ; main at the remote %s' % ('HOLDS' if tag_cut and (kr.get('main') or '').startswith(TIP) else 'DOES NOT HOLD', TAG,
                                                                              (kr.get('tag') or 'ABSENT')[:8], (kr.get('main') or 'UNREAD')[:8]),
          '  (N11) %s -- the page at hour %.2f of %.0f ; questions but the root`s %d ; commits not at their remote: %s ; kernel commits not under a remote head: %s ; the scans: %s' % (
              'HOLDS' if run_h <= CEIL_H and nq == 0 and not bad_rows and hits_bank and ' HOST FORMS 0 ' in hits_bank[-1] and 'FERRY HITS 0 ' in hits_bank[-1] else 'DOES NOT HOLD',
              run_h, CEIL_H, nq, ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc[:160]),
          '  (N12) %s -- in the strict reading of data/b874_field_use.txt, reflect_mem read by a projection in %d declaration(s) h2_sign_cfg_imp_online calls (%s) ; mult_reflect by a projection in %d (%s), '
          'the schema`s own pattern at Config.lean :31 read for both' % (
              'HOLDS' if fr_rm and not fr_mr else 'DOES NOT HOLD', len(fr_rm), ', '.join(x[1] for x in fr_rm) or 'none', len(fr_mr), ', '.join(x[1] for x in fr_mr) or 'none'),
          '  THE TWO CALLS AFTER A SUMMARY: no expectation registered ((R484) ferry) ; each boundary read at (2)(jc) above',
          '', '## WHAT (12) DOES NOT TAKE UP, EACH NAMED BY ONE LINE']
    G += ['  ' + x for x in NOT_TAKEN]
    G += ['', '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    tbl = ('rows %s: WITNESS COMPILED %s, HOLDS WITHOUT IT, COMPILED %s, NOT DECIDED %s' % (dt[0][1], dt[0][2], dt[0][3], dt[0][4])) if dt else 'the table NOT YET WRITTEN'
    G += ['', '## THE RECORDS AND THE TABLE ((16), (17))',
          '  The records, the folders, the pages, the openings and the four lines stand as b860 to b864 set them ; this act changes none.',
          '  %s' % (('SIDE-explicit-formula stands four tags past the tag deposited, v0.63, at %s ; data/b860_deposited.txt is not rewritten, so that the bank and the kernel`s remote '
                     'are not read against each other as a fault. A record at Zenodo for a new tag is the author`s to order ([W5]).' % TAG) if tag_cut else
                    'No tag was cut: SIDE-explicit-formula stands at v0.66 as its newest tag, three past the tag deposited, v0.63 ; b873`s table stands.'),
          '  WHAT THE AUTHOR THEN HAS: the table of the twelve hypotheses of the criterion over configurations with the word each row now carries (%s, data/b874_drops_table.txt) ; '
          'the bound on the multiplicity shown sharp by a witness (drop_one_le_mult_witness) ; evenness of the test shown to be the scope of the explicit formula, the criterion holding '
          'without it over the structure whose formula is given at every test (drop_K1_holds_allTests), its witness where the formula binds even tests NOT BEGUN ; the witness of '
          'finite_window NOT BEGUN ; for each of the four rows that stay not decided, where the converse uses its field (data/b874_field_use.txt) ; %s ; the bank from which a papers '
          'act can cite each statement (data/b874_statements.txt%s) ; the row of the BIBLIOGRAPHY for the database`s pages ; the records at Zenodo standing at the deposited tag, a record '
          'for a new tag being the author`s to order ; and %s.' % (
              tbl, ('the tag %s on a run from source at %s' % (TAG, TIP)) if tag_cut else 'no tag, the cause above',
              ', data/b874_statements_tagged.txt' if has('b874_statements_tagged.txt') else '',
              ('the table`s count, ' + foot('b874_deposited_beside_inside.txt')[:160]) if has('b874_deposited_beside_inside.txt') else 'no table of what is deposited drawn'),
          '', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b874 CLOSED AS A RECORD CLOSE: THE OUTCOME (7)(%s) ; GROUPS BUILT %d OF 4 ; DISPATCHES %d OF 14 ; THE TAG %s %s ; MAIN AT %s ; '
          'THE COMPARISON %s ; THE LEDGER LINES 2 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.0f WITH THE ROOT`S WAIT APART.**' % (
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
