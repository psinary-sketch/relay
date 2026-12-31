# -*- coding: utf-8 -*-
"""tools/b871_close.py -- b871, (R481)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b871's own: carried from tools/b870_close.py by the route of the act before (data/b871_carry_close.txt) and WRITTEN WHOLE here at component 5, in the
form of b832's page, for this act's count ((R481)(2)(iu): "THE PAGE OF THE CLOSE TOOL AND THE FEET OF THE LEDGER-LINES TOOL ARE SET FROM THIS RULING'S
OWN LINES, WRITTEN WHOLE, in the form of b832's page, and no line of a tools act's page is left standing in them"). b790's close (tools/b790_close.py)
is read as a module, its helpers and its scan arms used unchanged in what they read, its act-level names set to this act's at import; b855's keys
tool is read for its identifiers alone (the planted control of the identifier scan). The page holds (10) in its order, one disposition each, none
silent; then (11)'s defaults as used, the read-backs, the events and defects, the expectations (N1) to (N11) each on its own, (12) as carried, (16)
and (17) in plain words, and the root of (14). By (3)(a) the root's wait stands apart from the ceiling. A bank not yet written prints NOT YET
WRITTEN, so that a dry run before the act's end runs to its foot. No line of a file of Schema/ZQ/OffZero/ is read or printed ((15)). Committed
before any run.

  python -X utf8 -u tools/b871_close.py scans dry|bank
  python -X utf8 -u tools/b871_close.py closing dry|write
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
import b871_worklist as K      # noqa: E402
import b855_keys as KT         # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C         # noqa: E402
import b871_ledgerlines as LL  # noqa: E402  (the feet's needles and (7)'s sentences, one source with the ledger line)
import b871_source_build as SB  # noqa: E402  (the facts of a run's artifact, read as text)

ACT = 'b871'
NL = '\n'
OPENING = '2026-12-31T14:58:46Z'   # ### the opening row, step 1 (relay 393f1037)
SCANS = 'b871_close_scans'
CLOSING = 'b871_closing.txt'
HOOK_BANK = 'data/b871_hook_refusals.txt'
GATED_AT = '40f68411'              # ### the gated repository's main at the act's start; it takes no file at this act ((15))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
V064, V064_AT = 'v0.64', '80f6d356f878350097dd0aafa89676bba60707df'
V063 = 'v0.63'
TAG = LL.TAG
TIP = LL.TIP
MAIN_BEFORE = '8228e2070ed1adf8bdfb8482df407ed1323188a9'   # ### main as b870 left it, the branch's base
BRANCH = 'push-b871-three'
B870_RUN = 52918710538
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b871_relay_push-b871-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
RP = json.load(open(os.path.join(D, 'b871_price.json'), encoding='utf-8'))
CEIL_H, CLOSE_BY = float(RP['ceiling_taken_h']), RP['begin_close_at']
CEIL_END = '2026-12-31T23:58:46Z'
SEND_BY, BACK_BY = '2026-12-31T18:58:46Z', '2026-12-31T23:15:34Z'

GROUPS = (   # ### (4): the group, its file, its items in the dispatch tool
    ('(4)(a)', 'THE READING AND THE SUM OF TWO, [T](1)', 'SIDEExplicitFormula/Schema/ZQ/FamPair.lean', 'group_a'),
    ('(4)(b)', 'THE THREE UNDER ONE CRITERION, BESIDE THE CONTROL, [T](2)', 'SIDEExplicitFormula/Schema/Field23/ThreeChars.lean', 'group_b'),
    ('(4)(c)', 'THE WEIGHTS AT SMALL INDICES, [T](3)', 'SIDEExplicitFormula/Schema/Field23/ThreeWeights.lean', 'group_c'),
    ('(4)(d)', 'THE BOX TO THE RIGHT OF THE LINE, [T](4)', 'SIDEExplicitFormula/Schema/ZQ/OffZero/RightOfLine.lean', 'group_d'),
    ('(4)(e)', 'THE WEIGHTS AT 12, 16, 24 AND 48, [T](5)', 'SIDEExplicitFormula/Schema/Field23/ThreeWeightsHigh.lean', 'group_e'),
)
STATEMENTS = (   # ### [T](1) to [T](5): the item, the seat's name(s); each read in data/b871_statements.txt for its file and line
    ('[T](1)(i) the reading', ('ofWeil', 'ofWeil_zeroSide', 'ofWeil_count', 'ofWeil_ef')),
    ('[T](1)(ii) the sum', ('famJoin', 'famJoin_carrier', 'famJoin_mult')),
    ('[T](1)(iii) the count of the sum', ('famJoin_N', 'famJoin_count')),
    ('[T](1)(iv) the zero side additive', ('famJoin_zeroSide',)),
    ('[T](1)(v) the product lemma', ('famJoin_productLemma',)),
    ('[T](2)(i) the configuration of the three', ('threeConfig', 'threeConfig_carrier', 'threeConfig_edge_free', 'threeConfig_count')),
    ('[T](2)(ii) the multiplicity', ('threeConfig_mult_two',)),
    ('[T](2)(iii) the explicit formula of the three', ('three_explicitFormula',)),
    ('[T](2)(iv) the criterion', ('three_criterion',)),
    ('[T](2)(v) beside the control', ('three_beside_control',)),
    ('[T](3)(i) the weight', ('threeWeight', 'threeWeight_primeTerm', 'three_side_joined')),
    ('[T](3)(ii) the field`s weights', ('c23_two', 'c23_three', 'c23_four', 'c23_six', 'c23_eight')),
    ('[T](3)(iii) the weight of the three', ('threeWeight_values',)),
    ('[T](3)(iv) beside the control`s', ('threeWeight_beside_control', 'threeWeight_cancels_two')),
)
CONTROLS6 = (
    ('[T](6)(i) the family`s sum returns the schema`s', ('famJoin_ofWeil',)),
    ('[T](6)(ii) the reading returns the schema`s criterion', ('ofWeil_criterion', 'ofWeil_field23')),
    ('[T](6)(iii) the doubling', ('famJoin_self_carrier', 'famJoin_self_mult', 'famJoin_self_iff')),
    ('[T](6)(iv) the control`s verdict cited, not proved again', ('three_beside_control',)),
    ('[T](6)(v) one probe and two verdicts at 6', ('threeWeight_six_probe',)),
)
TOOLS = (   # ### (2)(iu): each tool, the act it comes from, how it was carried, its bank of the carry, its dry run
    ('tools/b871_controls.py', 'b870', 'tools/standing/fold.py carry', 'data/b871_carry_controls.txt', 'its controls 46 of 46 (data/b871_controls_control.txt) before its first send'),
    ('tools/b871_prints.py', 'b870', 'tools/standing/fold.py carry', 'data/b871_carry_prints.txt', 'its files-differ at 48e0b264, controls 47 of 47 (data/b871_files_differ.txt)'),
    ('tools/b871_print_comparison.py', 'b870', 'tools/standing/fold.py carry', 'data/b871_carry_print_comparison.txt', 'dry at the restored print of dispatch 4, 9 of 9 (events (23))'),
    ('tools/b871_remote_heads.py', 'b870', 'tools/standing/fold.py carry', 'data/b871_carry_remote_heads.txt', 'set for v0.65 at component 5 ; run after the last push'),
    ('tools/b871_source_build.py', 'b870', 'tools/standing/fold.py carry', 'data/b871_carry_source_build.txt', 'set for (5)(d) at component 5 before its run'),
    ('tools/b871_saves.py', 'b870', 'tools/standing/fold.py carry', 'data/b871_carry_saves.txt', 'its first read, mended forward (defects (b)), its mended read'),
    ('tools/b871_close.py', 'b870', 'tools/standing/fold.py carry, then written whole in b832`s form', 'data/b871_carry_close.txt', 'this page dry before written'),
    ('tools/b871_ledgerlines.py', 'b870', 'tools/standing/fold.py carry, then written whole for this act`s feet', 'data/b871_carry_ledgerlines.txt', 'its dry before its write'),
    ('tools/b871_price.py', 'b870', 'tools/standing/fold.py carry, priced from the step rows of b831, b832 and b870', 'data/b871_carry_price.txt', 'run at step zero (data/b871_price.txt)'),
    ('tools/b871_worklist.py', 'b870', 'tools/standing/fold.py carry', 'data/b871_carry_worklist.txt', 'read by the standing tools'),
    ('tools/b871_address_scan.py', 'b870', 'tools/standing/fold.py carry', 'data/b871_carry_address_scan.txt', 'run at each commit by the one-call tool'),
    ('tools/b871_prepaths.py', 'b870', 'tools/standing/fold.py carry', 'data/b871_carry_prepaths.txt', 'run at step zero'),
    ('tools/b871_route_check.py', 'b831', 'tools/standing/carry.py by its path', 'data/b871_carry_route_check.txt', 'its dry read (R4) YES at count constants, mended forward before its write (d502898e)'),
    ('tools/b871_statements.py', 'b832', 'tools/standing/carry.py by its path', 'data/b871_carry_statements.txt', 'its control 8 of 8, run before its commit (defects (d))'),
    ('tools/b871_table.py', 'b869', 'tools/standing/carry.py by its path', 'data/b871_carry_table.txt', 'its dry before its run'),
)
NOT_RUN = ('the keys tool, the registry tool, the re-pin reader, the builder, the Glossaries, the gate tools, the entry, the tool for ERRATA, the plan, '
           'the records tool, the READMEs tool and the levelling route ((2)(iu): "NO TOOL OF A PAPERS ACT IS RUN but the table tool")')
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2: amendment row 1 ; data/b871_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b871-preroot in the relay, moved forward before each push ; push-b871-three in the kernel, pushed at each group`s commit ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist set to (R481), the W list banked'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s drafts, waits and checks in the scratch folder, the runs` artifacts in the act`s run folder on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of the relay ; one push refused by it at 19:16:45Z (an uncommitted step row), nothing pushed, the row committed and pushed at 19:17:27Z'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', '%(papers)s'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'AS (R481)(2)(iw) below'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2, straight after the opening row (data/b871_amendments.json)'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'AS (R481)(2)(iw) below ; the progress note written at the record close'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: the gated repository takes no file at this act ((15))'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: group (c) mended by one forward commit (d69667e5) ; the saves tool`s predicate and the route check mended forward ; no pushed commit rewritten'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the dispatch tool`s controls 46 of 46, the files-differ tool`s 47 of 47, the comparison`s 9 of 9 at seen data ; the ledger tool`s planted feet ; this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'AS (R481)(2)(iw) below'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; no numeral of the box written ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop of the act ; the summaries met were no stop, each continued by the chain read'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R481)(2)(iv) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted, no save deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed and the relay pushed and read back before component 1'),
    ('(R481)(2)(iu)', 'THE TOOLS', 'USED: as THE TOOLS above ; each under this act`s name and committed before its run but the one of defects (d) ; the kernel route`s allowance set to the print list, the list of imports and Family.lean at five lines'),
    ('(R481)(2)(iv)', 'THE PARTS BY (2)(af)', 'USED: the read of (3)(e), each group in its order, the route check, the comment mend with the files differing and the send, the bank of statements, the prints with the comparison, the tag, the list read again and the table, the ledger line ; each dispatch`s row committed before its send ; the kernel`s remote read before each kernel commit and push'),
    ('(R481)(2)(iw)', 'THE REPEATS, RESTATED ; THE TWO CALLS AFTER A SUMMARY', '%(summaries)s'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', '%(pcap)s'),
    ('over the ceiling', 'the order of (3)(c)', '%(over)s'),
    ('a dispatch not returned at the hour the table prints', 'read when it returns, nothing sent after it', '%(late)s'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop of the act'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('the list of (3)(e) refused by the platform', 'one line, the opening run from source', 'NOT USED: the list read at step zero'),
    ('a group`s dispatch other than green', 'one commit more, the dispatch again within the cap', 'USED once: group (c), dispatch 3 BREAKS, mended at d69667e5, dispatch 4 KERNEL'),
    ('a step that wants a premise', 'the group stops, printed and carried, no question', 'NOT USED: no step wanted a premise'),
    ('a statement stated otherwise than [T]', 'both printed with the reason', 'USED: the seat`s names, printed beside each item below ; the mathematics as [T] gives it'),
    ('an object of [T](0) at another line', 'both printed, the file governs', 'NOT USED: the route read found none at another line (data/b871_route_read.txt)'),
    ('a file differing beyond the allowance before the run', 'no run, no tag, the file named', 'NOT USED: none (data/b871_files_differ.txt)'),
    ('the word not naming the tag', 'the run read, no tag', 'NOT USED: the word names v0.65 (data/b871_author_words.txt :20)'),
    ('an edit beyond the allowance, a dependency, the toolchain, the manifest, the workflow, a larger runner, a lower hold, a setting', 'not taken, one line, carried', 'NOT USED: none needed'),
    ('a carry the route refuses', 'an event, the tool written from its source', 'NOT USED: no carry refused'),
    ('the host`s restart flag set at a commit', 'an event, the act goes on ([W6])', 'NOT USED: the flag clear at every commit'),
)
LEADS = (
    ('(i)', 'THE READING BY A STRUCTURE IN THE FORM OF ofWide', 'CHECKED AND USED: ofWeil at FamPair.lean, its strip by linear arithmetic, its zero side by definition, its count by unfolding'),
    ('(ii)', 'THE SUM BY A PORT OF Product.lean :44 TO :127', 'CHECKED AND USED: famJoin with famOn and its reflection, the larger edge, the window counts and summability by famZero_sum_summable'),
    ('(iii)', 'THE PRODUCT LEMMA BY THREE USES OF fam_config_criterion', 'CHECKED AND USED: famJoin_productLemma'),
    ('(iv)', 'THE CRITERION IN THE MANNER OF psi_criterion', 'CHECKED AND USED: three_criterion, an edge and a count had inside the proof'),
    ('(v)', 'THE MULTIPLICITY, THE READING`S PART PLUS psiConfig`S TWICE', 'CHECKED AND USED: threeConfig_mult_two'),
    ('(vi)', 'THE PRIME TERMS JOINED BY primeTermQ_combo', 'CHECKED AND USED: threeWeight_primeTerm, three_side_joined'),
    ('(vii)', 'THE FIELD`S WEIGHTS BY SQUARES MODULO 23', 'CHECKED AND USED after one mend: quadraticChar_sq_one at 5, 7, 2 and 10, its argument`s type given (d69667e5)'),
    ('(viii)', 'THE BOX BY norm_num AT THE CORNER`S DEFINITION', 'NOT MET: group (d) not begun by the hour ; drafted in the scratch folder alone'),
    ('(ix)', 'THE PAIRS AT 12, 16, 24 AND 48', 'NOT MET: group (e) not begun by the hour'),
    ('(x)', 'AN EDIT OF Family.lean REACHES EACH MODULE THAT IMPORTS IT', 'NOT MET: the comment mend had no dispatch of its own ; the run from source built it with the restore off'),
    ('(xi)', 'EACH RESTORED DISPATCH RESTORES THE ACT`S OWN LATEST SAVE', '%(lead_xi)s'),
)
NOT_TAKEN = (
    'A file that stands at v0.64 beyond the allowance of (4)(f): not taken up ; none edited ((12), (15)).',
    'README.md: not taken up ((12), (15)).',
    'The workflow`s file: not taken up ; not edited ((12), (15)).',
    'A sentence of a paper, an edition or an entry at the gate: not taken up ; the gated repository took no file ((12), (15)).',
    'A record or a version at Zenodo: not taken up ; no call went to Zenodo ((12), (15)).',
    'The delete of a save: not taken up ; no save deleted by the seat or a tool ((12), (15)).',
    'The hold, the cap of restarts and the size of a part: not taken up ; each stands as it was ((12), (15)).',
    'That the weight of the three is at least 0 at every index, or at every index to 48: not taken up ((12)).',
    'Any statement that identifies the three with the zeta function of the Hilbert class field: not taken up ((12)).',
)
LEFT = (
    'THE PAPERS ACT that writes what this act built into Invariance Barriers in Analytic Number Theory at its passage on one field combined two ways, and into each paper that tells the comparison at the field: under its own ruling after the navigator`s whole read of each paper ([W48], (12)).',
    'THE README OF SIDE-explicit-formula, its rows and its dated line, whose line :7 names the tag v0.63: with that papers act ((12)).',
    'THE SUCCESSOR OF SEED 18, whether it promotes: the author`s to rule ((9), (12)).',
    'THE GROUPS (4)(d) AND (4)(e), not begun by the hour: for an act that takes them up ; the box`s file drafted in the scratch folder alone, no numeral of the box in it.',
    'THE SAVE UNDER MAIN AT THE TAGGED COMMIT: by the next act that writes Lean, an opening run from source at main with the save on ((6)(b), (12)).',
    'THE FIVE PLACES b869`s gate set beside its items (data/b869_gate_read_EPS.txt :63 to :72): with the navigator, for the next papers act ((12)).',
    'THE ACT ROOTS of b864, b866, b867, b868, b869 and b870: not made at their closes and not ordered here ((12)).',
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
    L = ['%s -- (R481)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b871_close.py scans)' % (ACT, C.utc()), '',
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
    return r[-1].strip() if r else 'NOT MADE (not ordered by (R481))'


def kg(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return (r.stdout or '').replace('\r', '')


def dispatches():
    rows = C.jl('b871_dispatch_rows.json')
    return dict((r['n'], r) for r in rows if r.get('kind') == 'read'), dict((r['n'], r) for r in rows if r.get('kind') == 'dispatch')


def kernel_backs():
    steps = C.jl('%s_steps.json' % ACT)['rows']
    kc = [r['commit'] for r in steps if r['repo'] == 'SIDE-explicit-formula']
    r = subprocess.run(['git', '-C', EF, 'ls-remote', 'origin', 'refs/heads/main', 'refs/heads/%s' % BRANCH, 'refs/tags/%s^{}' % V064,
                        'refs/tags/%s^{}' % V063, 'refs/tags/%s^{}' % TAG], capture_output=True, text=True)
    rem = dict((l.split()[1], l.split()[0]) for l in (r.stdout or '').split(NL) if len(l.split()) == 2)
    got = dict(main=rem.get('refs/heads/main'), branch=rem.get('refs/heads/%s' % BRANCH), v064=rem.get('refs/tags/%s^{}' % V064),
               v063=rem.get('refs/tags/%s^{}' % V063), tag=rem.get('refs/tags/%s^{}' % TAG))   # ### each tag peeled: its commit, not its object
    rows = []
    for c in kc:
        at = [n for n, x in (('main', got['main']), (BRANCH, got['branch'])) if x and subprocess.run(['git', '-C', EF, 'merge-base', '--is-ancestor', c, x], capture_output=True).returncode == 0]
        rows.append((c, ('UNDER THE REMOTE ' + ' AND '.join(at)) if at else 'NOT AT THE REMOTE'))
    return got, ('read' if r.returncode == 0 else 'FAILED exit %d' % r.returncode), rows


def saves_readings():
    """each reading of data/b871_saves.txt: (its head line, [entries], its foot)"""
    t = C.rd('b871_saves.txt') if has('b871_saves.txt') else ''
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
    """every declaration of the bank's section (i), by its file head and its row '  [n] <keyword> <name> -- :a-:b' (b871 mend after the first dry:
    the citable items' form alone named 19 names, and a name of the seat's that is no citable item read NOT FOUND)"""
    S = C.rd('b871_statements.txt') if has('b871_statements.txt') else ''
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


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    kr, khow, krows = kernel_backs()
    W_, A = C.waits()
    sc = foot(SCANS + '.txt')
    rh = foot('b871_remote_heads.txt')
    ev = tagged(('b871_events.txt',), r'^ +\((\d+)\) ')
    df = tagged(('b871_defects.txt',), r'^ +\(([a-z]+)\) ')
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
    sch = re.search(r'\((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ); tools/b871_close.py scans\)', (lines_of(SCANS + '.txt') or [''])[0])
    begun = sch.group(1) if sch else now
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s == 'NOT AT THE REMOTE']
    reads, sends = dispatches()
    item = lambda it: [n for n in sorted(sends) if sends[n]['item'] == it]   # noqa: E731
    run_n = (item('run') or [None])[-1]
    run = reads.get(run_n)
    led = C.jl('b871_ledgerlines.json') if has('b871_ledgerlines.json') else {}
    out = led.get('outcome') or 'NOT YET SET'
    SR = saves_readings()
    DC = decls()
    cmpt = C.rd('b871_print_comparison.txt') if has('b871_print_comparison.txt') else ''
    sbt = C.rd('b871_source_build.txt') if has('b871_source_build.txt') else ''
    pr = re.findall(LL.RX_PRINTS, cmpt)
    so = re.findall(LL.RX_SOURCE, sbt)
    ro = re.findall(LL.RX_ROUTE, C.rd('b871_route_check.txt')) if has('b871_route_check.txt') else []
    kcap = C.rd(LL.KCAP) if has(LL.KCAP) else ''
    tagdone = re.findall(LL.RX_TAG, kcap)
    caps_pp = [f for f in os.listdir(D) if f.startswith('b871_PLACE-papers_') and f.endswith('_push_out.txt')]
    tag_cut = bool(kr.get('tag')) and kr['tag'].startswith(TIP)
    runf = SB.run_facts(int(run['run']), SB.ACT_DIR) if run else None
    bmin = runf['mins'] if runf else None
    ksteps = [r for r in C.jl('%s_steps.json' % ACT)['rows'] if r['repo'] == 'SIDE-explicit-formula']
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R481)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b871_close.py closing)' % (ACT, now), '',
         '### The ruling (R481), delivered as one file, 103,595 bytes, sha256 1bccd0925be71eb1 (data/b871_ferry.txt ; its texts data/b871_texts.txt).',
         '### The opening row relay 393f1037 at %s ; the ceiling %.0f h ((3)(a), data/b871_price.txt), ending %s before the root`s wait ; the close begun by %s ;' % (
             OPENING, CEIL_H, CEIL_END, CLOSE_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((10)), EACH APART: run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s ; the close begun at %s (hour %.2f), '
         'the scans of the close, its first run.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED AT THIS PAGE',
             begun, C.hours(OPENING, begun)),
         '### THE WAITS ON THE RUNS, each from its send to its read row (no opening run from source was sent, so none is set apart by (3)(a)): ' + ' ; '.join(
             'dispatch %d %s to %s, %.2f h' % (n, sends[n]['at'][11:19], reads[n]['at'][11:19] if n in reads else 'NOT READ',
                                               C.hours(sends[n]['at'], reads[n]['at']) if n in reads else -1.0) for n in sorted(sends)), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b870 ((1)): TAKEN: its last push capture, the scan appends of its closing commits and its hook`s refusals, with this act`s opening row (393f1037) ; '
         'its act root NOT THERE (not made at its close)',
         '  THE CORRIGENDUM ((1)): ' + foot('b871_corrigendum.txt')[:300],
         '    the lines (oj) to (om) entered in this act`s corrigendum bank (data/b871_corrigendum.txt) and in row (188) of data/b675_corrigenda.txt, in no ledger of the papers, open to the author`s strike',
         '  THE TOOLS OF (2)(iu), each with the act it comes from, how it was carried, its bank and its dry run:']
    G += ['    %s, from %s, by %s (%s) ; %s' % t for t in TOOLS]
    G += ['  THE READ OF (3)(e) (data/b871_saves.txt): %s' % (SR[-2][2] if len(SR) >= 3 else SR[-1][2] if SR else 'NOT YET WRITTEN'),
          '    its first reading %s, the predicate mended forward (defects (b)) ; the mended reading governs: the save under main FOUND, so no opening run from source was sent and the branch was cut from main`s head 8228e207' % (SR[0][2][:90] if SR else '-'),
          '  THE LIST OF NEW FILES OF (3)(g) (data/b871_new_files.txt): ' + foot('b871_new_files.txt'),
          '  THE ROUTE READ OF (3)(h) (data/b871_route_read.txt): ' + foot('b871_route_read.txt') + ' ; no object of [T](0) at another line or reading otherwise',
          '  EACH GROUP OF (4):']
    for g, what, path, it in GROUPS:
        ns = item(it)
        if not ns:
            G.append('    %s %s: NOT BEGUN, the hour of (3)(c) having come (events (20)) ; %s not written in the kernel' % (g, what, path))
            continue
        cms = sorted(set((sends[n].get('sha') or '')[:8] for n in ns))
        nl = len(kg('show', '%s:%s' % (TIP, path)).split(NL)) - 1
        G.append('    %s %s: BUILT, %s, %d lines at %s ; commits %s ; dispatches %s, the last %s' % (
            g, what, path, nl, TIP, ', '.join(cms), ', '.join(str(n) for n in ns), reads[ns[-1]]['verdict'] if ns[-1] in reads else 'NOT READ'))
    G += ['  EACH STATEMENT OF [T](1) TO [T](5), BY THE SEAT`S NAMES ([T](4) and [T](5) NOT COMPILED, their groups not begun):']
    for what, names in STATEMENTS:
        f = [(n, DC[n]) for n in names if n in DC]
        G.append('    %s: %s -- %s' % (what, 'COMPILED AS GIVEN' if len(f) == len(names) else 'NOT FOUND IN THE BANK: %s' % ', '.join(n for n in names if n not in DC),
                                       ' ; '.join('%s (%s :%s)' % (n, x[0].rsplit('/', 1)[-1], x[1]) for n, x in f)))
    G += ['    [T](4) the box: NOT COMPILED, group (d) not begun ; [T](5) the weights at 12, 16, 24 and 48: NOT COMPILED, group (e) not begun',
          '  EACH CONTROL OF [T](6):']
    for what, names in CONTROLS6:
        f = [(n, DC[n]) for n in names if n in DC]
        G.append('    %s: %s -- %s' % (what, 'COMPILED AS GIVEN' if len(f) == len(names) else 'NOT FOUND IN THE BANK: %s' % ', '.join(n for n in names if n not in DC),
                                       ' ; '.join('%s (%s :%s)' % (n, x[0].rsplit('/', 1)[-1], x[1]) for n, x in f)))
    G += ['    [T](6)(vi) the file of (d) holds no numeral of the box: NOT AT THIS COMMIT, the file not written ; [T](6)(vii) the files differing: as (5)(b) below',
          '  THE DISPATCHES, %d of the cap 14 (groups %d of 12):' % (len(sends), sum(1 for n in sends if sends[n]['item'].startswith('group_')))]
    for n in sorted(sends):
        s, r = sends[n], reads.get(n)
        G.append('    dispatch %d, %s, licence %s, sent %s at %s, built %s, the restore %s, the save %s: %s' % (
            n, s['item'], ('data/b871_ferry.txt :%s' % (s.get('licence') or {}).get('line')) if isinstance(s.get('licence'), dict) else s.get('licence'), s['at'], s.get('at_ref'),
            (s.get('sha') or '')[:8], s.get('restore'), s.get('save'),
            ('run %s, %s, run %s min, build %s min' % (r['run'], r['verdict'], r.get('run_min'), r.get('build_min'))) if r else 'run %s NOT READ AT THIS PAGE' % s.get('run')))
        if r:
            ck = r.get('cache') or {}
            G.append('      the cache`s record: hit %s ; matched %s ; files before %s ; restored %s ; from source %s ; save %s ; save input %s' % (
                ck.get('hit'), (ck.get('matched') or '-')[-40:][:8], ck.get('files_before'), ck.get('restored'), ck.get('from_source'), ck.get('save'), ck.get('save_input')))
    G += ['  THE ROUTE CHECK OF (5)(a) (data/b871_route_check.txt): ' + foot('b871_route_check.txt'),
          '  THE COMMENT MEND OF (4)(h): MADE at 48e0b264, the five lines :17, :19, :20, :150 and :151 each read EQUAL to [T](7)`s copy before the edit, 227 lines kept, '
          'the openers and closers as they were ; no dispatch of its own',
          '  THE FILES DIFFERING OF (5)(b) (data/b871_files_differ.txt): ' + ' | '.join(l[3:].strip() for l in lines_of('b871_files_differ.txt') if l.startswith(('## THE COUNT', '## THE VERDICT')))]
    G += ['  THE RUN OF (5)(c) (data/b871_source_build.txt): ' + (('; '.join(so[0])) if so else 'NOT YET WRITTEN')]
    G += ['    ' + l for l in lines_of('b871_source_build.txt') if l.startswith(('## THE VERDICT', '## THE LINE', '## THE RESTARTS', '## THE PARTS'))]
    if runf:
        G.append('    the parts: %s ; chunks %d ; stops %d ; restarts %d ; LOW %s MB ; %s' % (
            ' | '.join(runf['parts']) or 'one part', runf['chunks'], len(runf['stops']), len(runf['restarts']), runf['low'], (runf['completed'] or ['no COMPLETED line'])[-1]))
    G += ['  THE PRINTS BY NAME AND THE COMPARISON OF (5)(e) (data/b871_print_comparison.txt, beside b870`s run %d): %s' % (B870_RUN, foot('b871_print_comparison.txt'))]
    G += ['  THE TAG ((5)(f)): %s' % (
        ('CUT: %s at %s, peeled at the remote %s ; main at the remote %s, brought forward from 8228e207 ; v0.64 at %s, v0.63 at %s, unmoved ; push capture: %s' % (
            TAG, TIP, (kr.get('tag') or '')[:8], (kr.get('main') or 'UNREAD')[:8], (kr.get('v064') or 'UNREAD')[:8], (kr.get('v063') or 'UNREAD')[:8],
            'DONE, main and 1 tag pushed and read back' if tagdone else 'NO DONE LINE')) if tag_cut else
        'NOT CUT: %s ; main at the remote %s' % (('the run ' + so[0][2]) if so and not so[0][2].startswith('AS') else
                                                ('the comparison ' + pr[0][4]) if pr and not pr[0][4].startswith('AS') else 'not reached at this page', (kr.get('main') or 'UNREAD')[:8]))]
    G += ['  THE BANK OF STATEMENTS OF (6)(a) (data/b871_statements.txt): ' + foot('b871_statements.txt'),
          '    with the tag, data/b871_statements_tagged.txt: ' + foot('b871_statements_tagged.txt'),
          '  THE READ OF (6)(b) (data/b871_saves.txt, its last reading): %s' % (SR[-1][2] if len(SR) >= 3 else 'NOT YET WRITTEN')]
    main_save = [e for e in (SR[-1][1] if SR else []) if e['ref'] == 'refs/heads/main' and e['key'].endswith(MAIN_BEFORE)]
    bsaves = [e for e in (SR[-1][1] if SR else []) if e['ref'] == 'refs/heads/%s' % BRANCH]
    G += ['    the saves under the act`s branch: %s' % (' ; '.join('%s %d bytes, last read %s' % (e['key'][-40:][:8], e['size'], e['last']) for e in bsaves) or 'NONE IN THE LIST'),
          '  FOR THE ACT AFTER, ONE LINE ((6)(b)): %s' % (
              ('the save under main stands at 8228e207, the commit before this act`s, %d bytes, last read %s, the list %s beside the platform`s limit of 10 GB ; main`s head%s holds an '
               'edit of Schema/ZQ/Family.lean above that save, so that a build restored from it builds again each module that imports that file, in one part ; the navigator`s '
               'recommendation for the next act that writes Lean is an opening run from source at main with the save on.' % (
                   main_save[0]['size'], main_save[0]['last'], (re.search(r'ENTRIES \d+, [\d.]+ MB', SR[-1][2]) or re.search('', '')).group(0), ', at the tag,' if tag_cut else ''))
              if main_save and len(SR) >= 3 else 'NO SAVE UNDER MAIN READ IN THE LAST LIST'),
          '  THE TABLE OF (17) (data/b871_deposited_beside_inside.txt): %s' % (
              ('DRAWN: ' + foot('b871_table.txt')) if has('b871_deposited_beside_inside.txt') else ('NOT DRAWN: no tag cut, b869`s table stands' if not tag_cut else 'NOT YET DRAWN')),
          '    ' + ((foot('b871_deposited_beside_inside.txt')) if has('b871_deposited_beside_inside.txt') else '-'),
          '  THE SENTENCE OF (7)(%s): "%s"' % (out, LL.SENT['a'] if out == 'a' else (LL.SENT['b_head'] + ' ' + LL.SENT['b_tail']) if out == 'b' else 'NOT YET SET'),
          '    group (4)(c): BUILT: "%s" ; group (4)(d): NOT BEGUN ; group (4)(e): NOT BEGUN ; the comment mend: MADE at %s' % (LL.SENT['c_built'], TIP),
          '  THE LEDGER LINE OF (9): ' + foot('b871_ledgerlines.txt'),
          '    the papers` push: %s' % (', '.join(caps_pp) or 'NOT YET PUSHED'),
          '    no line of ERRATA, FINDINGS, REGISTRY or BIBLIOGRAPHY written ; the line of the successor of Seed 18 (EMERGING_RESEARCH_PROGRAMMES.md :121) not rewritten and given no line beneath it',
          '    THE SEED`S CONDITION, IN ONE LINE ((9)): it names "the family theorem compiled at the three class characters with the control`s statement beside it" ; this act compiled '
          'the criterion of the three and the control`s verdict in one statement, three_beside_control%s ; whether that meets the condition is the author`s to rule' % (
              (' (%s :%s)' % (DC['three_beside_control'][0].rsplit('/', 1)[-1], DC['three_beside_control'][1])) if 'three_beside_control' in DC else ''),
          '  THE CORRIGENDUM LINES (oj) TO (om): ENTERED, as (1) above',
          '  THE ENTRIES OF [W] ([W1], [W3], [W5], [W6], [W44], [W48], [W52] to [W57]): BANKED at data/b871_author_words.txt by tools/standing/append.py at 14:57:06Z, before any '
          'clause resting on one, with the opening word verbatim and its time ; the word NAMES THE TAG v0.65: YES ; none struck',
          '  THE LEADS OF [T](8):']
    lead_xi = ('CHECKED AND USED: dispatch 2 matched the save of dispatch 1`s commit, dispatch 4 that of 3f50f927 (the act`s own latest save each, by prefix)'
               if reads.get(2) and reads.get(4) else 'NOT MET')
    G += ['    %s %s: %s' % (a, b, c % dict(lead_xi=lead_xi) if '%(' in c else c) for a, b, c in LEADS]
    G += ['  THE LIST OF (3)(d): data/b871_writes_after_lock.txt, banked at step zero ; at a record close it runs from the opening row',
          '  THE SEAT`S PRICE FOR A GROUP NOT BUILT: 0.40 h each of (4)(d) and (4)(e), from b871`s groups (a) and (b) at 0.30 to 0.45 h each from commit to read',
          '  THE TOOLS NAMED NOT RUN: ' + NOT_RUN,
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    summaries = ('the summaries met, each with the two calls that followed it (data/b871_events.txt (10), (17), (18), (24), (25)): :26909 HELD ; :27892 HELD ; '
                 ':28957 HELD, a row written before the chain read ; :30121 HELD, edits before the chain read (events (24)) ; :30665 HELD')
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
    G.append('  SIDE-explicit-formula: remote main %s, %s %s, %s %s, %s %s, %s %s (%s) ; the act`s commits %d (%s) ; under a remote head %d ; main local %s' % (
        (kr.get('main') or 'UNREAD')[:8], BRANCH, (kr.get('branch') or 'UNREAD')[:8], TAG, (kr.get('tag') or 'ABSENT')[:8], V064, (kr.get('v064') or 'UNREAD')[:8],
        V063, (kr.get('v063') or 'UNREAD')[:8], khow, len(krows), ', '.join(r['commit'][:8] for r in ksteps),
        sum(1 for _c, s in krows if s != 'NOT AT THE REMOTE'), kg('rev-parse', 'main').strip()[:8]))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes no file at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b871_events.txt) ; defects %d (data/b871_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b871_hook_refusals.txt') if l.strip()])), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN ((N4) a control on seen data, the rest tests)']
    d1 = reads.get(1) or {}
    n6 = sum(len(kg('show', '%s:%s' % (TIP, p)).split(NL)) - 1 for _g, _w, p, it in GROUPS[:2])
    hits_bank = [l for l in lines_of(SCANS + '.txt') if l.startswith('### ### ')]
    G += ['  (N1) %s -- the mended list: the save under main FOUND ; dispatch 1 restored %s by prefix %s, files before %s' % (
              'HOLDS' if (d1.get('cache') or {}).get('restored') and (d1.get('cache') or {}).get('files_before') not in (None, 'none', '0') else 'DOES NOT HOLD',
              ((d1.get('cache') or {}).get('matched') or '-')[-40:][:8], (d1.get('cache') or {}).get('by_prefix'), (d1.get('cache') or {}).get('files_before')),
          '  (N2) %s -- group (a) KERNEL ; famJoin_productLemma binds its two configurations and a count for each, (R2) %s' % ('HOLDS' if ro and ro[0][4] == 'NO' else 'DOES NOT HOLD', ro[0][4] if ro else '-'),
          '  (N3) %s -- group (b) KERNEL ; the criterion and the statement beside the control bind no hypothesis and no edge, (R1) %s' % ('HOLDS' if ro and ro[0][3] == 'NO' else 'DOES NOT HOLD', ro[0][3] if ro else '-'),
          '  (N4) HOLDS -- group (c) compiled each value as [T](3) gives it, after one mend that touched no value (d69667e5)',
          '  (N5) %s -- %s' % ('HOLDS' if ro and ro[0][8] == 'YES' else 'DOES NOT HOLD', foot('b871_route_check.txt')),
          '  (N6) %s -- the two groups of the target take %d lines (FamPair.lean and ThreeChars.lean at %s) against 350 to 800' % ('HOLDS' if 350 <= n6 <= 800 else 'DOES NOT HOLD', n6, TIP),
          '  (N7) %s -- %s' % ('HOLDS' if 'NO FILE DIFFERS' in ''.join(lines_of('b871_files_differ.txt')) else 'DOES NOT HOLD',
                               ' | '.join(l[3:].strip() for l in lines_of('b871_files_differ.txt') if l.startswith('## THE COUNT'))[:200]),
          '  (N8) %s -- run %s %s, restarts %s, the build %s min against 100 to 160 ; %s' % (
              ('HOLDS' if so and so[0][2].startswith('AS') and pr and pr[0][4].startswith('AS') and bmin is not None and 100 <= bmin <= 160 else 'DOES NOT HOLD') if run else 'NOT TESTED',
              (run or {}).get('run'), (run or {}).get('verdict'), len(runf['restarts']) if runf else '-', '%.1f' % bmin if bmin is not None else '-', foot('b871_print_comparison.txt')[:200]),
          '  (N9) %s -- the tag %s at the remote %s ; main at the remote %s' % ('HOLDS' if tag_cut and (kr.get('main') or '').startswith(TIP) else 'DOES NOT HOLD', TAG,
                                                                             (kr.get('tag') or 'ABSENT')[:8], (kr.get('main') or 'UNREAD')[:8]),
          '  (N10) DOES NOT HOLD -- the chain read and the restatement`s Write were the next two calls at :26909, :27892 and :30665 ; at :28957 a row was written first (events (18)), and at :30121 '
          'edits and reads came first (events (24))',
          '  (N11) %s -- the page at hour %.2f of %.0f ; questions but the root`s %d ; commits not at their remote: %s ; kernel commits not under a remote head: %s ; the scans: %s' % (
              'HOLDS' if run_h <= CEIL_H and nq == 0 and not bad_rows and hits_bank and ' HOST FORMS 0 ' in hits_bank[-1] and 'FERRY HITS 0 ' in hits_bank[-1] else 'DOES NOT HOLD',
              run_h, CEIL_H, nq, ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc[:160]),
          '', '## WHAT (12) DOES NOT TAKE UP, EACH NAMED BY ONE LINE']
    G += ['  ' + x for x in NOT_TAKEN]
    G += ['', '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE RECORDS AND THE TABLE ((16), (17))',
          '  The records, the folders, the pages, the openings and the four lines stand as b860 to b864 set them ; this act changes none.',
          '  %s' % (('SIDE-explicit-formula stands two tags past the tag deposited, v0.63, at %s ; data/b860_deposited.txt is not rewritten, so that the bank and the kernel`s remote '
                     'are not read against each other as a fault. A record at Zenodo for a new tag is the author`s to order ([W5]).' % TAG) if tag_cut else
                    'No tag was cut: SIDE-explicit-formula stands at v0.64 as its newest tag, one past the tag deposited, v0.63 ; b869`s table stands.'),
          '  WHAT THE AUTHOR THEN HAS: the three class characters of the field of discriminant −23 under one criterion, compiled, with the control`s verdict in the same statement '
          '(three_beside_control) ; the criterion an equivalence with RH, the Generalized Hypothesis at the quadratic character modulo 23 and the Hypothesis for psiLam, which proves '
          'neither of its sides, and beside it the same inequality at the control`s weights, false ; %s ; the bank from which a papers act can cite each statement '
          '(data/b871_statements.txt%s) ; the records at Zenodo standing at the deposited tag, a record for a new tag being the author`s to order ; and %s.' % (
              ('the tag %s on a run from source at %s' % (TAG, TIP)) if tag_cut else 'no tag, the cause above',
              ', data/b871_statements_tagged.txt' if has('b871_statements_tagged.txt') else '',
              ('the table`s count, ' + foot('b871_deposited_beside_inside.txt')[:160]) if has('b871_deposited_beside_inside.txt') else 'no table drawn'),
          '', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b871 CLOSED AS A RECORD CLOSE: THE OUTCOME (7)(%s) ; GROUPS BUILT 3 OF 5, (d) AND (e) NOT BEGUN ; DISPATCHES %d OF 14 ; THE TAG %s %s ; MAIN AT %s ; '
          'THE COMPARISON %s ; THE LEDGER LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.0f WITH THE ROOT`S WAIT APART.**' % (
              out, len(sends), TAG, ('CUT AT %s' % TIP) if tag_cut else 'NOT CUT', (kr.get('main') or 'UNREAD')[:8],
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
