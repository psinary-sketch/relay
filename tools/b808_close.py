# -*- coding: utf-8 -*-
"""tools/b808_close.py -- b808, (R418)(2): THE RECORD CLOSE, AND THE COUNT OF (9).

b807's close (tools/b807_close.py) carried under this act's name by (R418)(2)(bn) ("the remote-heads reader and the close") and written
again here by the Write tool for this act's count: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used
unchanged in what they read, with its act-level names set to this act's at import; b803's keys tool read for its identifiers alone (the
planted control of the identifier scan). The scans() route is b807's, its words set to (R418). The kernel readers (the dispatches, the
kernel's read-backs, a declaration read whole at the tag) are b807's, set to this act's banks, its four groups and its two new files. The act
root read from data/act_roots.txt; the events and defects counted over the act's banks and the rows after the root
(data/b808_events_postseal.txt). The page holds (9): the census beside the navigator's; the design with its ground; the four groups; the
dispatches, each with its run, verdict, sorry warnings and restore; the definitions of the leading value and the edge whole; the bundle
whole; the statements of [T](2), [T](4), [T](5) and [T](6) whole with name, file and line; the statements of the chain whose words changed
beyond a hypothesis; the proofs mended; the lines; the three reads of (5); the tag; the prints, one line a name; the run from source by (5);
the sentence of (6); the order's line; the corrigendum lines; the five entries of [W]; the leads of [T](7); the clauses of (2); the list of
(3)(d); the hours; (10)'s defaults as used; (11) as carried; the expectations (N1) to (N5) each on its own; the root of (13). By (3)(a) the
root's wait stands apart from the ceiling. Committed before any run.

  python -X utf8 -u tools/b808_close.py scans dry|bank
  python -X utf8 -u tools/b808_close.py closing dry|write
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
import b808_worklist as K   # noqa: E402
import b803_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b808'
NL = '\n'
OPENING = '2026-12-13T22:36:38Z'   # ### the opening row, step 1 (relay 7b63f970)
CEILING_H = 8.0                    # ### data/b808_price.txt: the ruling's 8 h, ending 2026-12-14T06:36:38Z before the root's wait
GROUP_D_BY, DELIVERY_BY = '2026-12-14T03:36:38Z', '2026-12-14T05:47:26Z'   # ### data/b808_price.txt: group (4)(d) by hour 5.00, the delivery by hour 7.18
SCANS = 'b808_close_scans'
CLOSING = 'b808_closing.txt'
HOOK_BANK = 'data/b808_hook_refusals.txt'   # ### written by the hook at each refusal (defects (b), (c), (d), (h), (j))
GATED_AT = 'a47cd3c3'              # ### the gated repository's main at the act's start (b806's last entry); it takes no file at this act ((14))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, TAG, TAG_AT, TAG_OBJ = '210abede', 'v0.60', 'b969d759', 'a40ebf9e'
TAG_RUN, TAG_N, PRINTS_RUN, PRINTS_N = 49184669491, 4, 49186723588, 5   # ### (5): no run from source; the tag on dispatch 4 (the restore on), the prints by name on dispatch 5 after it (defect (g))
STD = {'propext', 'Classical.choice', 'Quot.sound'}
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b808_relay_push-b808-preroot_push_out.txt'))
Z = 'SIDEExplicitFormula/Schema/ZQ/'
WORKFLOW = '.github/workflows/build-module.yml'


def _sentence():
    """[T](8)'s sentence for the case the banks show, quoted from data/b808_texts.txt :10 between its quotation marks."""
    L = C.rd('b808_texts.txt').split(NL)
    m = re.search(r'The target compiles and the tag is cut: "([^"]+)"', L[9])
    return m.group(1) if m else 'NOT FOUND AT data/b808_texts.txt :10'


SENT = _sentence()

# ### (part, what, the kernel commit before it, its commit, the dispatch that built it, its new file or None): the four groups of (4), in its order
GROUPS = (('(4)(a)', 'THE LEADING VALUE, THE BUNDLE, THE REAL AXIS AND THE EDGE, [T](1), [T](2), [T](3) IN THE BUNDLE', BASE, '4b9bfd5c', 1, Z + 'FamLead.lean'),
          ('(4)(b)', 'THE CONTINUATION, THE GROWTH, THE ZEROS AND THE COUNT AT EVERY FORM, [T](3)', '4b9bfd5c', '1fe684b0', 2, None),
          ('(4)(c)', 'THE FOURTH CLAUSE`S FILES WITH r(1) /= 0, [T](3)', '1fe684b0', '5251fe3b', 3, None),
          ('(4)(d)', 'THE TARGET AND THE CONTROLS, [T](4), [T](5), [T](6)', '5251fe3b', 'b969d759', 4, Z + 'EF/FamStatement.lean'))
# ### (the text's key, the name, its file at the tag, its keyword): the definitions and statements (9) prints whole
DECLS = (('THE LEADING VALUE', 'famLead', Z + 'FamLead.lean', 'def'),
         ('THE TAIL`S TERM', 'famTailTerm', Z + 'FamBound.lean', 'def'),
         ('THE TAIL', 'famTail', Z + 'FamBound.lean', 'def'),
         ('THE EDGE', 'FamEdge', Z + 'FamBound.lean', 'def'),
         ('THE BUNDLE', 'FamShape', Z + 'FamShape.lean', 'structure'),
         ('[T](1)', 'famR_famLead_pos', Z + 'FamLead.lean', 'theorem'),
         ('[T](1)', 'famR_eq_zero_of_lt_famLead', Z + 'FamLead.lean', 'theorem'),
         ('[T](1)', 'famLead_eq_one_iff', Z + 'FamLead.lean', 'theorem'),
         ('[T](2)(i)', 'famZqFn_ne_zero_of_real_one_lt', Z + 'FamRealAxis.lean', 'theorem'),
         ('[T](2)(iv)', 'exists_famEdge_nat', Z + 'FamBound.lean', 'theorem'),
         ('[T](2)(iv)', 'exists_famEdge', Z + 'FamBound.lean', 'theorem'),
         ('[T](2)(v)', 'famEdge_mono', Z + 'FamBound.lean', 'theorem'),
         ('[T](2)(vi)', 'famZqFn_halfPlane', Z + 'FamBound.lean', 'theorem'),
         ('[T](3)', 'famShape_all', Z + 'EF/FamStatement.lean', 'theorem'),
         ('[T](3)', 'famR_one_pos', Z + 'FamRealAxis.lean', 'theorem'),
         ('[T](4)', 'familyStatement_holds', Z + 'EF/FamStatement.lean', 'theorem'),
         ('[T](5)', 'familyBody_of_shape', Z + 'EF/FamMain.lean', 'theorem'),
         ('[T](5)', 'familyBody_of_a_one_b_one', Z + 'EF/FamMain.lean', 'theorem'),
         ('[T](5)', 'familyBody_of_a_one_b_zero', Z + 'EF/FamMainB0.lean', 'theorem'),
         ('[T](5)', 'familyBody_of_represents_one', Z + 'EF/FamMainAll.lean', 'theorem'),
         ('[T](5)', 'familyBody_control_two_one_one', Z + 'EF/FamMainAll.lean', 'theorem'),
         ('[T](5)', 'famC_control', Z + 'EF/FamCoeffControl.lean', 'theorem'),
         ('[T](6)(i)', 'famR_formTwoOneThree_one', Z + 'EF/FamStatement.lean', 'theorem'),
         ('[T](6)(i)', 'famLead_formTwoOneThree', Z + 'EF/FamStatement.lean', 'theorem'),
         ('[T](6)(i)', 'familyBody_control_two_one_three', Z + 'EF/FamStatement.lean', 'theorem'),
         ('[T](6)(ii)', 'famLead_control', Z + 'FamEdgeControl.lean', 'theorem'),
         ('[T](6)(ii)', 'famEdge_control', Z + 'FamEdgeControl.lean', 'theorem'))
# ### the statements of the chain whose words changed beyond a hypothesis, each with what changed (read against v0.59 by git diff at the close)
CHANGED = (('FamShape', 'FamShape.lean', 'the ninth field famR_one_pos removed (design (A)), eight fields'),
           ('famTailTerm', 'FamBound.lean', 'the term at k = famLead Q is 0 in the place of the term at 1, and r(k)(m/k)^σ in the place of r(k)/k^σ'),
           ('FamEdge', 'FamBound.lean', 'famTail Q E < r(famLead Q) in the place of famTail Q E < r(1)'),
           ('famTailTerm_le', 'FamBound.lean', 'the bound m^σ·(r(k)/k^σ), a power of the leading value'),
           ('famTail_eq', 'FamBound.lean', 'famTail Q σ = m^σ·Σ r(k)/k^σ − r(m)'),
           ('famTailTerm_le_half', 'FamBound.lean', 'the ratio (m+1)/m (famLeadRatio) in the place of 2'),
           ('famTail_le_half', 'FamBound.lean', 'the ratio (m+1)/m in the place of 2'),
           ('famZqFn_sub_le', 'FamBound.lean', '‖m^s·Z(s) − r(m)‖ ≤ tail(E) in the place of ‖Z(s) − r(1)‖ ≤ tail(E)'),
           ('famZqFn_norm_ge', 'FamBound.lean', 'r(m) − tail(E) ≤ m^Re s·‖Z(s)‖, a power of the leading value'),
           ('famZqFn_norm_le', 'FamBound.lean', '‖Z(s)‖ ≤ r(m) + tail(E), r(m) in the place of r(1), no factor'),
           ('famZqFn_halfPlane', 'FamBound.lean', 'its five parts read as the four before it'),
           ('famA_lower', 'FamCount.lean', 'the lower bound (E − 1)·((r(m) − tail(E))/m^E), a power of the leading value'))
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay e7c94e8f): amendment row 1 ; data/b808_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b808-preroot in the relay, moved forward after each part, and in the papers, cut at the order`s line ; push-b808-lead '
     'in the kernel, pushed alone at each kernel commit and then to main with the tag ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s W_WORDS set to (R418)`s clauses, nine rows, the W list banked again with amendment '
     'row 1 ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s makers and readers in the scratch folder (the closure probe, the names probe, the waits, '
     'the transcript readers), the runs` artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of a main ; ONE relay push REFUSED at the tool '
     '(00:14:04Z, a pushed line of the events bank rewritten, defect (f)), nothing pushed, mended forward'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: the order`s line in one papers commit (f8de9315), its step row committed before the push, pushed and read back'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at :56847, :57518, :58508 and :59971 (events (16), (24), (33), (47)) ; NOT KEPT at :55995 (events (7), defect (a))%(more_b)s'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay e7c94e8f), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT as (R397)(2)(m) above ; the progress note written at the record close'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', '%(repairs)s'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the dispatch tool`s controls, the differ (controls 21 of 21), the prints reader '
     '(controls 5 of 5), the ledger tool and the remote-heads reader each run against its controls ; the ledger tool`s count of the files edited read at its dry and '
     'mended forward before its write (events (46)) ; this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R418)(2)(bo) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed at b8428775 (23:16:11Z, step 11) and pushed, before component 1'),
    ('(R418)(2)(bn)', 'THE TOOLS', 'USED: b807`s kernel route with its control (9c064916), the dispatch tool (c4e978da), the differ (b808_prints.py, its peel mended '
     'at 22f08729 before any further run), the census tool (e16e4fa5), the price tool (8c6a8dba), the prints reader (96a96be8), the ledger tool (e7a2d40b), the '
     'remote-heads reader (35b875d1) and this close ; each under this act`s name and committed before its run ; the control refusing an edit of a file standing at '
     'a tag set to the list of (4)(e) in the route`s commit (9c064916) ; every dispatch with the restore on'),
    ('(R418)(2)(bo)', 'THE PARTS BY (2)(af)', 'USED: the four groups each its own commit and dispatch, each read before the next was dispatched ; group (b)`s edits '
     'written in the working tree before dispatch 1 was sent, committed after its read (defect (e)) ; each dispatch`s row committed before its send ; the '
     'kernel`s remote read before each kernel push and before the tag, and before the kernel commit 4b9bfd5c, NOT before the commits 1fe684b0, 5251fe3b and '
     'b969d759 (defect (i)) ; the relay pushed and read back after step '
     'zero, after each group, after the tag and the prints, and after the order`s line, with no step row uncommitted'),
    ('(R418)(2)(bp)', 'THE REPEATS, RESTATED', 'USED: restated, numbered, at step zero and after each summary ; the chain read the next call after each but the first '
     '(defect (a)) ; ONE redirect (defect (b)), ONE assignment prefix (defect (c)), ONE pipe (defect (d)), ONE record route without its limit (defect (h)) '
     'and ONE redirect with an or-list (defect (j)) sent and refused by the hook ; the tool committed before every run of it ; the root`s event entered before the root`s question'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked before its stage, the repository and the account by role'),
    ('the hour of (3)(b)', 'the order of (3)(c)', '%(hour_b)s'),
    ('a dispatch late at that hour', 'read and printed, no tag on it', 'NOT USED: every dispatch returned within four minutes and was read before the next was sent'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a definition of Family.lean over which the target cannot be proved as written', '(4)(e), the group stopped, no question',
     'NOT USED: familyStatement_holds proved over Family.lean as written, Family.lean the same blob at v0.59 and at the tag'),
)
LEFT = (
    'To a papers act, on the author`s word at the root: for The Control at Discriminant −23, its section on the family, which now says the statement is a '
    'theorem, with the rows of v0.59 and v0.60, the paragraph on what the proof asks of a form cut again, and the two classical lines on equivalent forms '
    'removed ; the order`s own sentence read again for what may be said: the count at every form, the explicit formula at every form that represents 1 ; for '
    'Which Structure Confines the Zeros? and the criterion paper, the family at their next editions ; for A Place to Stand and Paths to the Critical Line, the '
    'reading on the row of the conjunction`s count. The root`s answer: %(root_next)s',
    'To a tools act, on the author`s word: the build of the kernel from source in a form that completes under the runner`s hold, and with it the workflow`s '
    'rule on the run a tag is cut on ; the citation route`s template ; the mask of the gate`s and the sweep`s form ; [U3] and the eight letters ; the reference '
    'comparison ; the scan`s line on the contribution statement ; the card`s ritual reader ; the keys tool`s foot ; the citation readers` four halts.',
    'To the navigator`s seat: no definition (4)(e) names, the target proved over Family.lean as written ; no name (5) names, %(nprint)s ; the seat`s misses '
    '(data/b808_misses.txt) ; the order of the tag and the prints (defect (g)).',
    'To the author`s word: the title of Chapter 16 of A Place to Stand ; which papers and which kernels deposit, and when, each a decision of its own ([W5]) ; '
    'v0.60 deposits nothing at this act ((14)).',
    'To later Lean acts: what the explicit formula would read at a form that does not represent 1, where the family`s statement does not ask it ; a later '
    'computing act for the prediction b800 did not run ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL.',
)
LEADS = (
    ('(i)', 'WHERE THE NINTH FIELD IS USED', 'CHECKED AND USED: the census found the five places, FamRealAxis.lean :25 where the lead gave :24 (the theorem`s line, '
     'the field read under it) ; FamRealAxis and FamBound met by famLead with no hypothesis, FamLogDeriv`s two by the hypothesis r(1) /= 0'),
    ('(ii)', 'THE ORDER OF THE FILES', 'CHECKED AND USED: FamLead.lean imports FamLatticeAll.lean and stands before FamShape.lean with no cycle ; the groups built in '
     'the lead`s order'),
    ('(iii)', 'THE LEAST VALUE', 'CHECKED AND USED: famLead Q := Nat.find (exists_famR_ne_zero Q), witnessed at the pair (1, 0) by famR_ne_zero_of_eval'),
    ('(iv)', 'A NORMAL FORM THAT KEEPS THE PROOFS', 'CHECKED AND USED: the tail`s term r(k)(m/k)^σ for k /= m, the edge tail(E) < r(m), the ratio (m+1)/m in the '
     'place of 2 ; FamBound.lean`s four theorems kept their shape, m^s·Z(s) in the place of Z(s)'),
    ('(v)', 'WHERE THE BOUNDS ARE READ AFTER FamBound.lean', 'CHECKED AND USED: FamGrowth.lean with r(m) in the place of r(1) and no factor ; FamCount.lean`s '
     'lower bound over m^E ; EF/FamLandau.lean`s over m^(2+n), stated generally, needing no hypothesis'),
    ('(vi)', 'THE MECHANICAL PART AND THE MATHEMATICS', 'CHECKED AND USED: the hypothesis handed on in FamLogDeriv.lean, FamLines.lean, FamFullLine.lean and '
     'FamMain.lean ; famC_summable kept in its words by famC_eq_zero_of_famR_one where r(1) = 0'),
    ('(vii)', 'THE FORMS OF DISCRIMINANT −23', 'NOT MET: said in no sentence of the act as compiled, as the lead says, left to the papers act ; the control (2, 1, 3) '
     'compiled, (2, −1, 3) not named'),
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
    L = ['%s -- (R418)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b808_close.py scans)' % (ACT, C.utc()), '',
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


def lines_of(name):
    return C.rd(name).split(NL) if os.path.isfile(os.path.join(D, name)) else []


def tagged(names, rx):
    out = []
    for n in names:
        out += [m.group(1) for m in (re.match(rx, l) for l in lines_of(n)) if m]
    return out


def act_root():
    r = [l for l in lines_of('act_roots.txt') if re.match(r'^\S*\s*%s\b' % ACT, l) or (' %s ' % ACT) in l[:40]]
    return r[-1].strip() if r else 'NOT YET MADE'


def step_at(phase=None, commit=None):
    """the time of the first step row of the phase, or of the row of the commit (its 8 hex)."""
    for r in C.jl('%s_steps.json' % ACT)['rows']:
        if (phase and r.get('phase') == phase) or (commit and (r.get('commit') or '').startswith(commit)):
            return r['at']
    return ''


def dispatches():
    rows = C.jl('b808_dispatch_rows.json')
    return [r for r in rows if r.get('kind') == 'read'], [r for r in rows if r.get('kind') == 'dispatch']


def kernel_backs():
    steps = C.jl('%s_steps.json' % ACT)['rows']
    kc = [r['commit'] for r in steps if r['repo'] == 'SIDE-explicit-formula']
    rm, how = C.remote_main(EF)
    rows = []
    for c in kc:
        rc = subprocess.run(['git', '-C', EF, 'merge-base', '--is-ancestor', c, rm], capture_output=True).returncode if rm else 1
        rows.append((c, 'AT THE REMOTE MAIN' if c == rm else ('AN ANCESTOR OF THE REMOTE MAIN' if rc == 0 else 'NOT AT THE REMOTE')))
    return rm, how, rows


def numstat(a, b, *paths):
    out = C.gout(EF, 'diff', '--numstat', a, b, *(('--',) + paths if paths else ()))
    return [(int(x[0]), int(x[1]), x[2]) for x in (l.split('\t') for l in out.split(NL) if l.strip()) if x[0].isdigit()]


def show(path, at=None):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (at or TAG_AT, path)], capture_output=True, text=True, encoding='utf-8')
    return (r.stdout or '').replace('\r', '').split(NL)


def decl(name, path, kw):
    """(lines, its first line's number): a structure or a definition whole to the line before the next blank line; a theorem's statement from
    its keyword to the line holding `:=` or ending `where`, cut there."""
    L = show(path)
    i = [k for k, l in enumerate(L) if re.match(r'^(?:noncomputable )?%s %s(?=[\s:({]|$)' % (kw, re.escape(name)), l)]
    if len(i) != 1:
        return ['NOT READ at %s (%d lines found)' % (TAG_AT, len(i))], 0
    out = []
    for l in L[i[0]:]:
        if kw in ('structure', 'def'):
            if not l.strip():
                break
            out.append(l)
            continue
        if ':=' in l:
            out.append(l.split(':=', 1)[0].rstrip())
            break
        if l.rstrip().endswith(' where'):
            out.append(l.rstrip()[:-len(' where')].rstrip())
            break
        out.append(l)
    return out, i[0] + 1


def prints():
    """the prints bank: {name: (axioms, file, line, axioms-file line)} and its count and reading lines."""
    P = {}
    for l in lines_of('b808_axiom_prints.txt'):
        m = re.match(r'^    SIDEExplicitFormula\.Schema\.ZQFamily\.(\S+): axioms \[([^\]]*)\], .*; read at (\S+) :(\d+) ; axioms file :(\d+)$', l)
        if m:
            P[m.group(1)] = (sorted(x.strip() for x in m.group(2).split(',') if x.strip()), m.group(3), int(m.group(4)), int(m.group(5)))
    feet = [l for l in lines_of('b808_axiom_prints.txt') if l.startswith('## THE COUNT') or l.startswith('## THE READING') or 'the print stopped' in l]
    return P, feet


def workflow_comment():
    """the workflow's comment on the restore at the tag, b764's paragraph, whole, each line with its number."""
    L = show(WORKFLOW)
    i = [k for k, l in enumerate(L) if l.startswith('# From b764 ')]
    if len(i) != 1:
        return ['NOT READ at %s (%d paragraphs found)' % (TAG_AT, len(i))]
    out = []
    for k in range(i[0], len(L)):
        if k > i[0] and (L[k].startswith('# From ') or not L[k].startswith('#')):
            break
        out.append(':%d %s' % (k + 1, L[k]))
    return out


def census():
    """the census bank's foot and the navigator's figures beside it (data/b808_lead_census.txt)."""
    L = lines_of('b808_lead_census.txt')
    feet = [l.strip() for l in L if l.startswith('### ### **') or l.startswith('## THE COUNT') or 'NAVIGATOR' in l.upper()[:40]]
    return feet or ['NOT READ']


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    krm, khow, krows = kernel_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b808_remote_heads.txt')
    ev = tagged(('b808_events.txt', 'b808_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b808_defects.txt', 'b808_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    reads, sends = dispatches()
    rd = dict((r['n'], r) for r in reads)
    P, pfeet = prints()
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b808_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    outside = [n for n, v in P.items() if not set(v[0]) <= STD]

    def ok_read(r):
        return bool(r) and r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 and str(r['build_exit']) == '0' and r['built_equal']
    green = all(ok_read(rd.get(g[4])) for g in GROUPS)
    d4, dp = rd.get(TAG_N), rd.get(PRINTS_N)
    td, tv = step_at(commit='b969d759'), step_at(commit='9b03f1ae')
    hrs = dict(td=td, hd=C.hours(OPENING, td) if td else -1.0, dby=GROUP_D_BY, tv=tv, hv=C.hours(OPENING, tv) if tv else -1.0, vby=DELIVERY_BY)
    differ = C.rd('b808_files_differ.txt') if os.path.isfile(os.path.join(D, 'b808_files_differ.txt')) else ''
    m = re.search(r'lines added (\d+), removed (\d+)', differ)
    ladd, lrem = (int(m.group(1)), int(m.group(2))) if m else (-1, -1)
    m = re.search(r'files differing (\d+) ; new (\d+) ; of the list (\d+) ; refusing the tag (\d+) ; names absent (\d+) ; the six the same (\d+) of 6 ; '
                  r'Family\.lean unaltered (YES|NO)', differ)
    ndiff, nnew, nlist, refusing, absent_n, six, fam_same = (int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)),
                                                             int(m.group(6)), m.group(7)) if m else (-1, -1, -1, -1, -1, -1, 'NOT READ')
    diff_rows = [l.strip() for l in differ.split(NL) if re.match(r'^  [AMDR] ', l)]
    ns = numstat(BASE, TAG_AT)
    led = 'the ledger tool mended forward at relay e777c653 after its dry and before its write (events (46))'
    other = ('the differ`s peel mended at relay 22f08729 at step zero before any further run (events (15)) ; the events bank`s pushed line set back and the '
             'sentence entered as a new row at relay 30a98d22 after the refused push (defect (f))')
    repairs = 'USED: %s ; %s ; this close tool mended forward %d time(s) after its first commit ; no kernel proof mended after its commit ; no pushed commit ' \
              'rewritten' % (led, other, mends)
    root_d = ('NOT USED: the root answered at %s ; read at (13)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    root_next = ('"%s", as (13) reads it' % rans) if rans else 'NOT READY at this page: the recommended option by (10), a papers act under its own ruling'
    hour_b = ('NOT USED: group (4)(d) committed at %(td)s (hour %(hd).2f), before %(dby)s, and the delivery begun at %(tv)s (hour %(hv).2f), before %(vby)s' % hrs)
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R418)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b808_close.py closing)' % (ACT, now), '',
         '### The ruling (R418), delivered as one file, 43,838 bytes, sha256 c9c19162d3d5c1a3 (data/b808_ferry.txt ; its texts data/b808_texts.txt).',
         '### The opening row relay 7b63f970 at %s ; the ceiling 8 h with the root`s wait apart, to 2026-12-14T06:36:38Z before that wait ; group (4)(d) to '
         'begin by %s (hour 5.00) and the delivery by %s (hour 7.18) ;' % (OPENING, GROUP_D_BY, DELIVERY_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s, apart ; the first kernel commit '
         '4b9bfd5c at %s (hour %.2f) ; group (4)(d) committed at %s (hour %.2f) and read at %s (hour %.2f) ; the delivery begun at %s (hour %.2f), the tag`s '
         'bank ; the close begun at %s (hour %.2f), the commit that added the close tool, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
             step_at(commit='4b9bfd5c'), C.hours(OPENING, step_at(commit='4b9bfd5c')), td, hrs['hd'], d4['at'] if d4 else 'NOT READ',
             C.hours(OPENING, d4['at']) if d4 else -1.0, tv, hrs['hv'], begun, C.hours(OPENING, begun)), '',
         '## (1) b807 AT ITS WEIGHT AND THE CORRIGENDUM (data/b808_corrigendum.txt)', '  ' + C.foot('b808_corrigendum.txt'),
         '  the lines (eq) and (er) entered in this act`s corrigendum bank with the seat`s reads beside them, with corrigenda row (125) ; in no ledger of '
         'the papers ; open to the author`s strike ; b807`s leftovers committed at relay ae226510 before the delivery`s bank (events (3))', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT',
         '  THE CENSUS OF (3)(e) (data/b808_lead_census.txt), beside the navigator`s: 32 files ; 95 statement and definition lines naming the count at 1, the tail '
         'or the edge ; 66 proof lines ; the ninth field used in a proof at five places, the navigator`s five, FamRealAxis.lean :25 where the navigator gave :24 ; '
         '14 of 14 fourth-clause files alone ; the count at 1 equal to the navigator`s in all six files ; the tail or the edge 52 lines in FamBound.lean where the '
         'navigator gave 51, and 81 in fifteen other files where the navigator gave 76 ; controls 3 of 3 (events (17))',
         '  THE DESIGN OF (3)(f): (A), the ninth field out of FamShape, the bundle of eight at every form (famShape_all), r(1) /= 0 from FamilyBody`s own '
         'antecedent in the fourth clause`s files ; its ground: the fourth clause asks the hypothesis itself (Family.lean :146), so no second structure is wanted '
         'and familyBody_of_shape keeps its words as a stronger theorem (data/b808_design_points.txt, events (18))',
         '  THE FOUR GROUPS:']
    for g in GROUPS:
        r = rd.get(g[4])
        rows = numstat(g[2], g[3])
        G.append('    %s %s: %s at %s, run %s, dispatch %d ; files %d, lines +%d -%d (git diff --numstat %s %s)%s' % (
            g[0], g[1], 'COMPILED' if ok_read(r) else 'NOT COMPILED', g[3], r['run'] if r else 'NONE', g[4], len(rows), sum(x[0] for x in rows),
            sum(x[1] for x in rows), g[2], g[3], (', the new file %s' % g[5]) if g[5] else ''))
    G += ['    no group STOPPED AT THE HOUR, none NOT BEGUN']
    G += ['  THE DISPATCHES, %d of the cap 8:' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[0] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s, the restore %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'], s.get('restore'),
                 ('verdict %s, build exit %s, sorry warnings %d, errors %d, built ref %s, build %s min, run %s min, read %s' % (
                     r['verdict'], r['build_exit'], r['sorry_warnings'], len(r.get('errors') or []), 'EQUAL' if r['built_equal'] else 'NOT EQUAL',
                     r.get('build_min'), r.get('run_min'), r['at']))
                 if r else 'NOT READ'))
    for key, name, path, kw in DECLS:
        dl, ln = decl(name, path, kw)
        G.append('  %s, PRINTED WHOLE AS COMPILED: %s, %s :%d at %s (read by git show)%s:' % (
            key, name, path, ln, TAG_AT, '' if green and ln else ' -- NOT COMPILED'))
        G += ['    ' + l for l in dl]
    G += ['  THE STATEMENTS OF THE CHAIN WHOSE WORDS CHANGED BEYOND A HYPOTHESIS (each at v0.59 at 210abede and at the tag; m = famLead Q):']
    G += ['    %s (%s): %s' % c for c in CHANGED]
    G += ['  THE PROOFS MENDED UNDER (4)(e): NONE after a commit ; every group built green at its first dispatch ; within the writing, the proofs of the edited '
          'statements written again at their places in the same commit (FamBound.lean`s four theorems and the tail`s three, FamEdgeControl.lean`s edge, '
          'FamCount.lean`s famA_lower and famHalf_count, FamLogDeriv.lean`s famWt_tQ_le, famUt_sum_le and famC_summable, EF/FamLandau.lean`s lower bound)',
          '  THE LINES: +%d -%d between v0.59 and the tag over %d files (git diff --numstat %s %s ; data/b808_files_differ.txt) ; the two new files %s ; the print '
          'list +%d' % (ladd, lrem, len(ns), BASE, TAG_AT, ', '.join('%s %d' % (p.rsplit('/', 1)[-1], a) for a, _d, p in ns if p in [g[5] for g in GROUPS if g[5]]),
                        sum(a for a, _d, p in ns if p == 'print_targets.txt')),
          '  THE THREE READS OF (5) BEFORE THE TAG (data/b808_files_differ.txt): %s' % ' | '.join(l for l in differ.split(NL) if l.startswith('## THE COUNT')).replace('## ', '')]
    G += ['    ' + l for l in diff_rows]
    G += ['    (iii) the six statements of (4)(e) the same at v0.59 and at the tag: %d of 6' % six,
          '  THE TAG: CUT, %s at %s, its object %s, on a run with the restore on (dispatch %d, run %d), main brought from %s to it and read back, peeled equal at '
          'the clone and the remote (data/b808_SIDE-explicit-formula_push-b808-lead_push_out.txt) ; the clone`s own main brought forward by the standing route '
          'before the root ; no tag moved ; cut after the reads of (5)(i) to (iii) and BEFORE the prints by name were read (defect (g))' % (
              TAG, TAG_AT, TAG_OBJ, TAG_N, TAG_RUN, BASE),
          '  THE PRINTS, ONE LINE A NAME (data/b808_axiom_prints.txt, dispatch %d, run %d at %s, the axioms file itself), %d names, outside the three or sorryAx: %s ; '
          'the axioms file:' % (PRINTS_N, PRINTS_RUN, TAG_AT, len(P), ', '.join(outside) or 'NONE')]
    G += ['    ' + l.strip() for l in pfeet]
    G += ['    %s: [%s] ; %s :%d ; axioms file :%d' % (n, ', '.join(v[0]), v[1], v[2], v[3]) for n, v in P.items()]
    G += ['  THE RUN FROM SOURCE, BY (5): NONE SENT at this act ; the workflow`s line that a tag is cut on a run with the restore off stays unmet ; its comment, %s '
          'at %s, WHOLE:' % (WORKFLOW, TAG_AT)]
    G += ['    ' + l for l in workflow_comment()]
    G += ['  THE SENTENCE OF (6), BY [T](8) FOR THE CASE THE BANKS SHOW (the target compiled and the tag cut):',
          '    "%s"' % SENT,
          '  THE ORDER`S LINE OF (7): ' + C.foot('b808_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b808_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE CORRIGENDUM LINES (eq), (er): ENTERED, as (1) above',
          '  THE FIVE ENTRIES OF [W]: BANKED at data/b808_author_words.txt by tools/standing/append.py at 22:31:29Z, before any clause resting on one ; none struck',
          '  THE LEADS OF [T](7):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE LIST OF (3)(d): data/b808_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    more_b = ''
    G += ['  %-14s %-62s %s' % (a, b, c % dict(repairs=repairs, more_b=more_b) if '%(' in c else c) for a, b, c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    dd = dict(root=root_d, hour_b=hour_b)
    G += ['  %-48s -> %-50s %s' % (a, b, c % dd if '%(' in c else c) for a, b, c in DEFAULTS]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  SIDE-explicit-formula: remote main %s (%s) ; the act`s commits %d ; at or under the remote %d' % (
        (krm or 'UNREAD')[:8], khow, len(krows), sum(1 for _c, s in krows if s in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes no file at this act)' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b808_events.txt and the rows after the root) ; defects %d (data/b808_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b808_hook_refusals.txt') if l.strip()])),
          '  the seat`s misses: data/b808_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- familyStatement_holds ([T](4)) in run %s at b969d759, verdict %s, build exit %s, sorry %s, read at %s (hour %.2f), inside the ceiling '
          'of 8, the whole chain built green on the act`s branch ; a test' % (
              'HOLDS' if ok_read(d4) and green else 'DOES NOT HOLD', d4['run'] if d4 else 'NONE', d4['verdict'] if d4 else '-', d4['build_exit'] if d4 else '-',
              d4['sorry_warnings'] if d4 else '-', d4['at'] if d4 else '-', C.hours(OPENING, d4['at']) if d4 else -1.0),
          '  (N2) %s -- Family.lean unaltered at the tag %s ; names of v0.59 absent %d ; the six statements of [T](5) the same %d of 6 ; a test' % (
              'HOLDS' if fam_same == 'YES' and absent_n == 0 and six == 6 else 'DOES NOT HOLD', fam_same, absent_n, six),
          '  (N3) %s -- by THE AXIOMS FILE ITSELF of the prints run, %d of %d names within the three, outside or sorryAx %d (data/b808_axiom_prints.txt) ; a test' % (
              'HOLDS' if len(P) == 26 and not outside else 'DOES NOT HOLD', len(P) - len(outside), len(P), len(outside)),
          '  (N4) %s -- lines added %d, %s 300 and 1500 ; the dispatches %d, %s ; a test' % (
              'HOLDS' if 300 <= ladd <= 1500 and len(sends) <= 8 else 'DOES NOT HOLD', ladd, 'between' if 300 <= ladd <= 1500 else 'NOT between', len(sends),
              'eight or fewer' if len(sends) <= 8 else 'MORE THAN EIGHT'),
          '  (N5) %s -- questions put to the author but the root`s %d ; commits not at their remote: %s ; the kernel`s commits not at its remote: %s ; the scans: %s ; '
          'a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc and 'IDENTIFIER KINDS 0' in sc else 'READ BELOW', nq,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    nprint = '%d of %d within the three' % (len(P) - len(outside), len(P))
    G += ['  ' + (x % dict(root_next=root_next, nprint=nprint) if '%(' in x else x) for x in LEFT]
    G += ['', '## THE ROOT ((13))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b808 CLOSED AS A RECORD CLOSE: GROUPS 4 OF 4 COMPILED%s ; THE TARGET familyStatement_holds COMPILED, THE FAMILY`S STATEMENT A THEOREM ; '
          'DISPATCHES %d, EACH KERNEL WITH THE RESTORE ON ; LINES +%d -%d ; THE TAG %s AT %s ON A RESTORED BUILD ; PRINTS %d BY THE AXIOMS FILE, OUTSIDE THE THREE %d ; '
          'THE ORDER`S LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 8 WITH THE ROOT`S WAIT APART.**'
          % ('' if green else ' (READ ABOVE)', len(sends), ladd, lrem, TAG, TAG_AT, len(P), len(outside), nq, run_h)]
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
