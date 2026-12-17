# -*- coding: utf-8 -*-
"""tools/b829_close.py -- b829, (R439)(2): THE RECORD CLOSE, THE SEAT'S PRICE FOR WHAT REMAINS, AND THE COUNT OF (9).

b825's close (tools/b825_close.py) carried under this act's name by (R439)(2)(dy) ("the close") and written again here by the Write tool for
this act's count: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its
act-level names set to this act's at import, as b825's close sets them; b812's keys tool read for its identifiers alone (the planted control of
the identifier scan), as b825's close read it. The kernel readers (the dispatches, the kernel's read-backs, a declaration read at the commit)
are b825's, set to this act's banks, its four groups and its four new files, and to the branch of the build in the place of the kernel's main:
no tag is cut and main is not written at this act ((5)(iv)). The page holds (9): the groups of (4), each with its commit, its run and its
lines; the dispatches, each with its run, verdict, sorry warnings and restore; the statements of [T](1) to [T](4), every declaration of the
four new files printed to its `:=` with name, file and line; the controls of [T](5); the route check's three readings; the files differing;
the prints, one line a name; the lines written beside the census's rows they stand in the place of; the branch of the build with its head;
the sentence of (6); the ledger line; the corrigendum lines; the entries of [W]; the leads of [T](6); the seat's price for what remains, in
acts and in lines, with its order; the clauses of (2); the list of (3)(d); the hours, the hours paused and the root's wait each apart; (10)'s
defaults as used; (11) as carried; the expectations (N1) to (N6) each on its own; the root of (13).

THE PRICE ((9), (11), (13)) is read from data/b825_census.json, never typed: the census's lines of column (B) and (C) of the family's files
this act stood in the place of, beside the Lean lines this act wrote (git diff --numstat ec8ac850 at the branch's head); the same columns of
the files that remain, in (11)'s order; the lower figure those lines at this act's measured ratio, the upper figure the lines whole, the one
to plan on; the acts from the upper figure at this act's Lean lines an act, with one act more for the criterion's run from source and tag.
`price bank` writes data/b829_remaining_price.txt once, before the root's question, which cites it. Committed before any run.

  python -X utf8 -u tools/b829_close.py price dry|bank
  python -X utf8 -u tools/b829_close.py scans dry|bank
  python -X utf8 -u tools/b829_close.py closing dry|write
"""
import json
import math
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
import b829_worklist as K   # noqa: E402
import b812_keys as KT      # noqa: E402  (its identifiers alone, for the planted control, as b825's close read it)
import b790_close as C      # noqa: E402

ACT = 'b829'
NL = '\n'
OPENING = '2026-12-17T20:46:47Z'   # ### the opening row, step 1 (relay b8a803a4)
CEILING_H = 7.46                   # ### (R439)(3)(a), data/b829_price.txt :36: the 6 hours taken to 7.46 by the seat's table, the root's wait apart
LAST_BY, CLOSE_BY = '2026-12-18T00:46:47Z', '2026-12-18T02:49:11Z'   # ### data/b829_price.txt :37, :39
GROUP_D_AT = '2026-12-17T22:38:44Z'  # ### group (d) begun at dispatch 3's read (data/b829_events.txt (25): "Group (d) begun at 22:38Z")
SCANS = 'b829_close_scans'
CLOSING = 'b829_closing.txt'
PRICE_BANK = 'b829_remaining_price.txt'
HOOK_BANK = 'data/b829_hook_refusals.txt'   # ### written by the hook at each refusal
GATED_AT = '6b4e434e'              # ### the gated repository's main at the act's start (tools/b829_worklist.py GATED_DIR's line); no file at this act ((14))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, TAG, PREV_TAG, NEXT_TAG = 'ec8ac850', 'v0.62', 'v0.61', 'v0.63'
BRANCH = 'push-b829-psi'
STD = {'propext', 'Classical.choice', 'Quot.sound'}
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b829_relay_push-b829-preroot_push_out.txt'))
C.QKEYS = {ROOT_HEADER: []}
Z = 'SIDEExplicitFormula/Schema/Field23/Psi/'

# ### (part, what, the kernel commit before it, its commit, the green dispatch that built it, its new file, the dispatches that broke on it)
GROUPS = (('(4)(a)', 'THE COMPLETED FUNCTION psiLam AND psiFn, ENTIRE, THE FUNCTIONAL EQUATION, THE SERIES FOR Re s > 1, REAL ON THE REAL LINE, [T](1) WITH THE CONTROL [T](5)(i)',
           BASE, '5cdac7b4', 1, 'Completed.lean', ()),
          ('(4)(b)', 'THE EDGE AND THE TWO HALF-PLANES WITH NO ZERO, [T](2) WITH THE CONTROL [T](5)(ii)', '5cdac7b4', '043afef3', 2, 'Edge.lean', ()),
          ('(4)(c)', 'THE CONFIGURATION OF THE ZEROS, NONE EXCLUDED, psiConfig, [T](3) WITH THE CONTROL [T](5)(iii) READ BY THE ROUTE CHECK', '043afef3', '4a775e64', 3,
           'Config.lean', ()),
          ('(4)(d)', 'THE SERIES OF THE LOGARITHMIC DERIVATIVE BEYOND THE EDGE, [T](4) WITH THE CONTROL [T](5)(iv) CITED', '4a775e64', 'dc7a3fed', 5, 'LogDeriv.lean', (4,)))
TKEY = {'Completed.lean': '[T](1)', 'Edge.lean': '[T](2)', 'Config.lean': '[T](3)', 'LogDeriv.lean': '[T](4)'}
CONTROLS = (('[T](5)(i)', 'psiLam_eq_half_sub_Lambda and psiFn_eq_half_sub_famZqFn', 'Completed.lean', 3),
            ('[T](5)(ii)', 'signedEdge_control_iff', 'Edge.lean', 3),
            ('[T](5)(iii)', 'psiConfig_mem_iff, read by the route check (the carrier the zero set: YES)', 'Config.lean', 3),
            ('[T](5)(iv)', 'cited in LogDeriv.lean`s head, cQ_eq_lc (MultLogDeriv.lean :195) and famZqFn_logDeriv_of_edge (FamLogDeriv.lean :280), proved nowhere again',
             'LogDeriv.lean', 5))
# ### the census's files this act stood in the place of, by group ((3)(a), data/b829_route_read.txt); EF/FamXi.lean's zero set printed apart
DONE = (('(4)(a)', ('Schema/ZQ/FamShape.lean', 'Schema/ZQ/FamCont.lean', 'Schema/ZQ/FamFEPair.lean')),
        ('(4)(b)', ('Schema/ZQ/FamBound.lean',)),
        ('(4)(c)', ('Schema/ZQ/FamZeros.lean',)),
        ('(4)(d)', ('Schema/ZQ/FamLogDeriv.lean',)))
APART = ('Schema/ZQ/EF/FamXi.lean',)
# ### (11)'s order, each group of what remains with the census's files that stand at a form in its place
REMAIN = (('the bound on a right line and the growth in vertical strips', ('Schema/ZQ/FamGrowth.lean',)),
          ('the count of the zeros in a window of unit height, the criterion`s one hypothesis (fam_config_criterion, Criterion/Halves.lean :65)', ('Schema/ZQ/FamCount.lean',)),
          ('the partial fraction and the good heights', ('Schema/ZQ/EF/FamLandau.lean', 'Schema/ZQ/EF/FamHeights.lean')),
          ('the rectangle with its horizontals, no residue at 0 or at 1', ('Schema/ZQ/EF/FamContour.lean',)),
          ('the lines, the sum over the zeros and the full line', ('Schema/ZQ/EF/FamLines.lean', 'Schema/ZQ/EF/FamZeroSum.lean', 'Schema/ZQ/EF/FamFullLine.lean')),
          ('the explicit formula with no pole term', ('Schema/ZQ/EF/FamMain.lean', 'Schema/ZQ/EF/FamStatement.lean')),
          ('the criterion of [T](7), with the run from source and the tag v0.63', ('Schema/ZQ/Criterion/Criterion.lean',)))
NOT_WANTED = ('Schema/ZQ/FamRealAxis.lean',)   # ### the real axis beyond 1: not wanted where the carrier is the zero set ([T](6)(vii))


def _sentence():
    """[T](8)'s sentence for the three required groups compiled and the route kept, with the fourth group's words, from data/b829_texts.txt :10."""
    L = C.rd('b829_texts.txt').split(NL)
    m = re.search(r'The three required groups compile and the route check reads the route kept: "([^"]+)"', L[9])
    four = 'and the series of its logarithmic derivative converges beyond the edge'
    if not m or ('the same with "%s" before "No statement takes a premise."' % four) not in L[9]:
        return 'NOT FOUND AT data/b829_texts.txt :10'
    return m.group(1).replace('. No statement takes a premise.', '; %s. No statement takes a premise.' % four)


SENT = _sentence()

CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay a32b0ab6): amendment row 1 ; data/b829_remote_heads.txt read in the post-push suite`s place, '
     'SIDE-explicit-formula among the repositories'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b829-preroot in the relay, brought forward to main before each push ; %(pp_branch)s ; push-b829-psi in the '
     'kernel, pushed alone with scratch at each kernel commit, not to main ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s W_WORDS set to (R439)`s clauses, the W list banked with amendment row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s makers and readers in the scratch folder (the carries, the census sums, the dispatch '
     'waits), the runs` artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of a main ; it refused the papers` push of '
     '23:31:44Z for step row 31 uncommitted, nothing pushed (events (33), defects (d))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, none set'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: %(pp_commit)s'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at every boundary of the act (:92862, :93683, :94390, :95711 and after%(more_b)s), writes lost 0 at each'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay a32b0ab6), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT as (R397)(2)(m) above ; the progress note written at the record close'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper put to the gate ; the gated repository takes no file ((14))'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', '%(repairs)s'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the dispatch tool (controls 32 of 32), the differ (39 of 39), the route check`s '
     'control, the prints tool (6 of 6), the ledger tool (20 of 20) and the remote-heads reader each run against its controls ; this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R439)(2)(dz) below, with defects (c)'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the branch of the build stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: step zero`s banks committed at ca1e92b6 (21:28:46Z, step 8) and pushed, before component 1'),
    ('(R439)(2)(dy)', 'THE TOOLS AND THE BRANCH OF THE BUILD', 'USED: b825`s kernel route with its control, the dispatch tool (f897b01e), the differ (b829_prints.py, '
     '20ed8b46), the price tool (d25810ac), the prints tool, the ledger tool and the remote-heads reader (c536e917, the ledger tool mended at fe743960 before its '
     'write) and this close, each under this act`s name and committed before its run ; the route check by one new tool (2c4dfe8c) ; the branch of the build '
     'push-b829-psi cut from ec8ac850 at step zero, main not written, no tag'),
    ('(R439)(2)(dz)', 'THE PARTS BY (2)(af)', 'USED: the four groups each its own kernel commit and dispatch with the restore on, each read before the next was '
     'begun ; each dispatch`s row committed before its send ; the kernel`s remote read before each kernel commit and before each push ; NOT KEPT at parts '
     '(a) to (c), the relay not pushed between them (defects (c)), pushed at 22:45:49Z and after part (d) at 23:22:50Z, after the ledger line`s step rows'),
    ('(R439)(2)(ea)', 'THE REPEATS, RESTATED', 'USED: restated, numbered, at step zero and after each summary ; the step-rows words refused once (defects (b)) ; a '
     'step row uncommitted at a push (defects (d)) ; the tool committed before every run of it'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked before its stage, the repository and the account by role'),
    ('the price over the ceiling', 'stop building at the hour the close must begin', 'NOT USED: the last group begun at 22:38:44Z, before 00:46:47Z ; the close '
     'begun before 02:49:11Z'),
    ('a dispatch late at that hour', 'read and printed', 'NOT USED: every dispatch returned and was read before the next was sent'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED: the card`s ritual NOT CLEAR on the restatement not recorded, at the '
     'act`s start and after each summary, entered as events (4), (16), (22), (31) ; the act went on'),
    ('a target that cannot be stated, or a step that wants a premise', '(4)(e), the group stopped and carried, no question',
     'NOT USED: [T](1) to [T](4) stated over the definitions as they stand at v0.62, no step wanted a premise'),
    ('the host`s restart flag', 'an event, on by [W5]', 'NOT USED: the flag never set at this act'),
)
LEADS = (
    ('(i)', 'ENTIRE', 'CHECKED AND USED: differentiable_Λ₀ of each pair and Complex.differentiable_one_div_Gamma (Completed.lean :67, :75)'),
    ('(ii)', 'THE FUNCTIONAL EQUATION', 'CHECKED AND USED: famPair_Lambda_one_sub at each form (psi_Lambda0_one_sub, Completed.lean :83)'),
    ('(iii)', 'THE SERIES', 'CHECKED AND USED IN ANOTHER FORM: the two forms` series subtracted term by term (psiA_term, psiA_hasSum) and psiFn read as their '
     'half-difference by famZqFn_agrees at each form (psiFn_LSeries, Completed.lean :139), no Gamma value divided by'),
    ('(iv)', 'THE TAIL AND AN EDGE', 'CHECKED AND USED: |psiA k| <= (r0(k) + r1(k))/2 (psiA_abs_le), the tail`s geometric decay from 3/2 (psi_absTail_le_pow) and '
     'the edge at 3/2 + n (psi_exists_edge_nat, Edge.lean :125)'),
    ('(v)', 'THE HALF-PLANES OF psiLam', 'CHECKED AND USED IN ANOTHER FORM: a zero of psiLam is a zero of psiFn by its definition (psiLam_ne_zero_of_edge_le, '
     'Edge.lean :205), no factor`s nonvanishing needed ; the left one by psiLam_one_sub (:212)'),
    ('(vi)', 'NOT THE ZERO FUNCTION, FINITELY MANY IN A WINDOW, THE ORDER UNDER REFLECTION', 'CHECKED AND USED: psiLam(E) ≠ 0 the witness ; famA_zero_finite`s '
     'proof by an accumulation point copied at psiLam (psi_zero_finite, Config.lean :110) ; famRho_finite_window and famPairLam_order_one_sub not called, the '
     'order under reflection proved at psiLam (psiLam_order_one_sub, :82)'),
    ('(vii)', 'WHAT THE ROUTE LEAVES BEHIND', 'CHECKED AND USED: none of the three statements of the real axis named in code, LambdaQZeros not the carrier '
     '(data/b829_route_check.txt) ; the zeros of psiFn at 0, −1, −2, … carried to the act that counts by psiFn'),
    ('(viii)', 'FOR [T](4)', 'CHECKED AND USED: famUt_step`s induction with |psiA| in the majorants (psi_Ut_step, LogDeriv.lean :59) ; the bound |lc psiA(n)| <= '
     'Λ(n)(1 + χ(n)) not stated'),
    ('(ix)', 'THE CHAIN AT A DIRICHLET CHARACTER', 'CHECKED AND USED IN PART: Zeta23.reflect and Zeta23.analyticOrderAt_conj_conj called as they stand '
     '(Config.lean :78, :96) ; chiZeroConfig`s pattern rewritten with the point E in the place of 2'),
    ('(x)', 'THE ORDER OF THE COMPLEX NUMBERS', 'NOT MET: no theorem of the act wanted it'),
)
LEFT = (
    'To the acts of the build after this one, each under its own ruling, in the order of the seat`s price above: %(remain)s.',
    'What a paper may say after this act: nothing it does not say now ; the three papers that tell the comparison at the field go on saying that the criterion '
    'is not compiled at L(s, psi) ; no paper cites a branch.',
    'To the sweep before the records: what (R438)(12) leaves to it.',
    'To the navigator`s seat: no step (4)(e) names ; the route check`s reading, kept, with its one mention in prose (Config.lean :20) ; %(nprint)s ; the seat`s '
    'misses (data/b829_misses.txt) ; two helper theorems whose hypotheses reach beyond variables and an edge, each discharged inside the act: psi_Ut_sum_le binds '
    'Summable (psiVt E), which psi_lc_summable discharges by psi_Vt_summable, and psi_conj_of_real is stated over a general F with its hypotheses.',
    'To the author`s word: each deposit ([W4]) ; the hits of b824`s scan in seven kernels` trees and the thirteen kernels with no licence file at their tags ; the '
    'path of a host in the relay`s history.',
    'To the next act that edits tools: what b828`s closing leaves to it ; the one-call tool reads "the step rows for relay X and PLACE-papers Y" as no step-rows '
    'commit and writes a row of its own (defects (d)).',
)


def census():
    j = json.load(open(os.path.join(D, 'b825_census.json'), encoding='utf-8'))
    agg = {}
    for r in j['rows']:
        a = agg.setdefault(r['file'], dict(rows=0, len=0, A=0, B=0, C=0, D=0))
        a['rows'] += 1
        a['len'] += int(r['length'])
        a[r['col']] += int(r['length'])
    return agg, j


def gout(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return (r.stdout or '').strip() if r.returncode == 0 else ''


def numstat(a, b, *paths):
    out = C.gout(EF, 'diff', '--numstat', a, b, *(('--',) + paths if paths else ()))
    return [(int(x[0]), int(x[1]), x[2]) for x in (l.split('\t') for l in out.split(NL) if l.strip()) if x[0].isdigit()]


def head():
    return gout('rev-parse', 'refs/heads/%s' % BRANCH)


def price():
    """the price for what remains, from the census json and the act's numstat; (lines, dict) with every figure."""
    agg, _j = census()
    tip = head()
    ns = numstat(BASE, tip, *([Z + g[5] for g in GROUPS]))
    lean = dict((os.path.basename(p), a) for a, _d, p in ns)
    act_lean = sum(lean.values())
    bc = lambda f: agg.get(f, {}).get('B', 0) + agg.get(f, {}).get('C', 0)
    done_bc = sum(bc(f) for _g, fs in DONE for f in fs)
    ratio = act_lean / float(done_bc) if done_bc else 0.0
    rem = [(w, fs, sum(bc(f) for f in fs), sum(agg.get(f, {}).get('A', 0) for f in fs)) for w, fs in REMAIN]
    upper = sum(x[2] for x in rem)
    lower = int(round(upper * ratio))
    acts_lo = max(1, int(math.ceil(lower / float(act_lean)))) if act_lean else 0
    acts_hi = int(math.ceil(upper / float(act_lean))) + 1 if act_lean else 0
    missing = [f for _w, fs in REMAIN for f in fs if f not in agg] + [f for _g, fs in DONE for f in fs if f not in agg]
    L = ['%s -- (R439)(9), (11), (13): THE SEAT`S PRICE FOR WHAT REMAINS OF THE BUILD, IN ACTS AND IN LINES, AND ITS ORDER (%s ; tools/b829_close.py price)' % (ACT, C.utc()), '',
         '### every figure read at the run: the census`s lines by file and column from data/b825_census.json (268 rows, its columns A, B, C, D), the act`s',
         '### Lean lines by git diff --numstat %s %s over its four new files ; the lines to write are the census`s (B) and (C) lines of the files that' % (BASE, tip[:8]),
         '### stand at a form in each place ; (A) rows are called as they stand and (D) rows are not wanted. An estimate is the seat`s and printed so.', '',
         '## WHAT THIS ACT WROTE, BESIDE THE CENSUS`S ROWS IT STANDS IN THE PLACE OF']]
    for g, fs in DONE:
        gr = [x for x in GROUPS if x[0] == g][0]
        L.append('  %s %s: Lean lines %d ; the census at %s: (B) and (C) %d lines (A %d, B %d, C %d, D %d)' % (
            g, gr[5], lean.get(gr[5], 0), ', '.join(f.split('/')[-1] for f in fs), sum(bc(f) for f in fs), sum(agg[f]['A'] for f in fs),
            sum(agg[f]['B'] for f in fs), sum(agg[f]['C'] for f in fs), sum(agg[f]['D'] for f in fs)))
    L += ['  apart: %s, the zero set of a form, (B) and (C) %d lines, not rewritten (the carrier is the zero set of psiLam)' % (
              ', '.join(f.split('/')[-1] for f in APART), sum(bc(f) for f in APART)),
          '  not wanted: %s, the real axis beyond 1, (B) and (C) %d lines' % (', '.join(f.split('/')[-1] for f in NOT_WANTED), sum(bc(f) for f in NOT_WANTED)),
          '  THE ACT`S LEAN LINES %d AGAINST THE CENSUS`S %d LINES OF (B) AND (C) AT THOSE FILES: THE RATIO %.2f' % (act_lean, done_bc, ratio), '',
          '## WHAT REMAINS, IN (11)`S ORDER, THE ORDER THE SEAT WOULD TAKE IT']
    for k, (w, fs, n, a) in enumerate(rem, 1):
        L.append('  %d. %s: the census at %s, (B) and (C) %d lines to write, (A) %d lines called as they stand' % (k, w, ', '.join(f.split('/')[-1] for f in fs), n, a))
    L += ['', '## THE PRICE',
          '  LINES: the lower figure %d (the remaining %d lines at the ratio %.2f), the upper figure %d, the one to plan on' % (lower, upper, ratio, upper),
          '  ACTS: %d TO %d (the lines at this act`s %d Lean lines an act, the upper with one act more for the criterion`s run from source and the tag v0.63)' % (
              acts_lo, acts_hi, act_lean),
          '  THE NEXT ACT OPENS WITH: %s ; then %s' % (rem[0][0], rem[1][0]), '',
          '### ### **THE PRICE: %d TO %d ACTS ; %d TO %d LINES OF NEW LEAN ; THIS ACT %d LEAN LINES AGAINST %d OF THE CENSUS (RATIO %.2f) ; FILES NOT IN THE CENSUS %d.**' % (
              acts_lo, acts_hi, lower, upper, act_lean, done_bc, ratio, len(missing))]
    return L, dict(act_lean=act_lean, done_bc=done_bc, ratio=ratio, upper=upper, lower=lower, acts_lo=acts_lo, acts_hi=acts_hi, rem=rem, missing=missing,
                   lean=lean, agg=agg)


def price_cli(mode):
    L, f = price()
    text = NL.join(L) + NL
    print(text)
    if f['missing'] or not f['act_lean']:
        sys.exit('### A FILE NOT IN THE CENSUS, OR NO LEAN LINES READ -- NOTHING WRITTEN')
    if mode == 'bank':
        with open(os.path.join(D, PRICE_BANK), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
        print('written data/%s' % PRICE_BANK)
    return 0


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R439)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b829_close.py scans)' % (ACT, C.utc()), '',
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


def dispatches():
    rows = C.jl('b829_dispatch_rows.json')
    return [r for r in rows if r.get('kind') == 'read'], [r for r in rows if r.get('kind') == 'dispatch']


def kernel_backs(tip):
    """each kernel commit of the act against the remote's branch of the build (main is not written at this act)."""
    steps = C.jl('%s_steps.json' % ACT)['rows']
    kc = [r['commit'] for r in steps if r['repo'] == 'SIDE-explicit-formula']
    r = subprocess.run(['git', '-C', EF, 'ls-remote', 'origin', 'refs/heads/%s' % BRANCH], capture_output=True, text=True)
    rb = (r.stdout.split() or [''])[0] if r.returncode == 0 else ''
    rows = []
    for c in kc:
        rc = subprocess.run(['git', '-C', EF, 'merge-base', '--is-ancestor', c, rb], capture_output=True).returncode if rb else 1
        rows.append((c, 'AT THE REMOTE BRANCH' if rb.startswith(c) or c.startswith(rb[:8] or 'x') else ('AN ANCESTOR OF THE REMOTE BRANCH' if rc == 0 else 'NOT AT THE REMOTE')))
    return rb, rows


def show(path, at):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (at, path)], capture_output=True, text=True, encoding='utf-8')
    return (r.stdout or '').replace('\r', '').split(NL)


DECL_RX = re.compile(r'^(?:noncomputable |private |protected )*(def|theorem|structure|abbrev) ([^\s:({\[]+)')


def decls(path, at):
    """every declaration of the file at the commit: (kind, name, its first line's number, its lines to the one holding `:=` or ending `where`, cut there)."""
    L = show(path, at)
    out = []
    for k, l in enumerate(L):
        m = DECL_RX.match(l)
        if not m:
            continue
        body = []
        for x in L[k:]:
            if ':=' in x:
                body.append(x.split(':=', 1)[0].rstrip())
                break
            if x.rstrip().endswith(' where'):
                body.append(x.rstrip()[:-len(' where')].rstrip())
                break
            body.append(x)
        out.append((m.group(1), m.group(2), k + 1, body))
    return out


def prints():
    P = {}
    for l in lines_of('b829_axiom_prints.txt'):
        m = re.match(r'^    (SIDEExplicitFormula\.\S+): axioms (?:\[([^\]]*)\]|none), .*; read at (\S+) :(\d+) ; axioms file :(\d+)$', l)
        if m:
            P[m.group(1)] = (sorted(x.strip() for x in (m.group(2) or '').split(',') if x.strip()), m.group(3), int(m.group(4)), int(m.group(5)))
    feet = [l for l in lines_of('b829_axiom_prints.txt') if l.startswith('## THE COUNT') or l.startswith('## THE READING') or 'the print stopped' in l]
    return P, feet


def ok_read(r):
    return bool(r) and r.get('verdict') == 'KERNEL' and r.get('sorry_warnings') == 0 and str(r.get('build_exit')) == '0' and r.get('built_equal') is True


def closing(mode):
    now = C.utc()
    tip = head()
    backs, gated = C.read_backs()
    krb, krows = kernel_backs(tip)
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b829_remote_heads.txt')
    ev = tagged(('b829_events.txt', 'b829_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b829_defects.txt', 'b829_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s not in ('AT THE REMOTE BRANCH', 'AN ANCESTOR OF THE REMOTE BRANCH')]
    reads, sends = dispatches()
    rd = dict((r['n'], r) for r in reads)
    P, pfeet = prints()
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b829_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    outside = [n for n, v in P.items() if not set(v[0]) <= STD]
    green = all(ok_read(rd.get(g[4])) for g in GROUPS)
    req = all(ok_read(rd.get(g[4])) for g in GROUPS[:3])
    no_next = gout('rev-parse', '-q', '--verify', 'refs/tags/%s' % NEXT_TAG) == ''
    tag_at, prev_at = gout('rev-parse', '%s^{commit}' % TAG), gout('rev-parse', '%s^{commit}' % PREV_TAG)
    main_at = gout('rev-parse', 'refs/heads/main')
    rc = C.rd('b829_route_check.txt') if os.path.isfile(os.path.join(D, 'b829_route_check.txt')) else ''
    m = re.search(r'### THE ROUTE CHECK: theorems (\d+) in (\d+) files ; the real axis beyond 1 named in code: (YES|NO) ; LambdaQZeros in code: (YES|NO) ; '
                  r'the carrier the zero set: (YES|NO) ; comment mentions (\d+)', rc)
    route = m.groups() if m else ('-1', '-1', 'NOT READ', 'NOT READ', 'NOT READ', '-1')
    rlines = [l.strip() for l in rc.split(NL) if re.match(r'^  (famContinuation|famZqFn|famXi)_ne_zero_of_real_one_lt|^  LambdaQZeros', l)]
    kept = route[2] == 'NO' and route[3] == 'NO' and route[4] == 'YES'
    differ = C.rd('b829_files_differ.txt') if os.path.isfile(os.path.join(D, 'b829_files_differ.txt')) else ''
    m = re.search(r'lines added (\d+), removed (\d+)', differ)
    ladd, lrem = (int(m.group(1)), int(m.group(2))) if m else (-1, -1)
    m = re.search(r'files differing (\d+) ; new (\d+) ; of the list (\d+) ; refusing the tag (\d+) ; names absent (\d+) ; the six the same (\d+) of 6', differ)
    ndiff, nnew, nlist, refusing, absent_n, six = tuple(int(x) for x in m.groups()) if m else (-1,) * 6
    cont = 'MAY BE CONTINUED' in differ
    diff_rows = [l.strip() for l in differ.split(NL) if re.match(r'^  [AMDR] ', l)]
    beyond = [l for l in diff_rows if not (l.startswith('A ') and Z in l) and 'print_targets.txt' not in l]
    act_ns = numstat(BASE, tip)
    act_lines = sum(a for a, _d, _p in act_ns)
    lean_lines = sum(a for a, _d, p in act_ns if p.endswith('.lean'))
    req_lean = sum(a for a, _d, p in act_ns if p.endswith(('Completed.lean', 'Edge.lean', 'Config.lean')))
    pl, pf = price()
    pp_caps = [p for p in os.listdir(D) if p.startswith('b829_PLACE-papers_') and p.endswith('_push_out.txt')]
    pp_branch = ('the papers` push branch push-b829-preroot for the ledger line (%s)' % ', '.join(pp_caps)) if pp_caps else 'NO PAPERS PUSH TO THIS PAGE'
    pp_commit = ('the ledger line in one papers commit (3719623c), its step row committed before the push, pushed and read back (%s)' % C.foot(
        'b829_ledgers_readback.txt').replace('### ### ', '')) if os.path.isfile(os.path.join(D, 'b829_ledgers_readback.txt')) else 'NOT YET at this page'
    repairs = ('USED: group (d) mended forward once on the branch of the build, at dc7a3fed after dispatch 4 broke at 1da64f12 (events (28)), no statement of '
               '[T](4) changed ; LogDeriv.lean mended before its commit (events (26)) ; the ledger tool`s wording mended at fe743960 before its write (events (33)) '
               '; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten' % mends)
    root_d = ('NOT USED: the root answered at %s ; read at (13)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    remain = ' ; '.join('%d. %s' % (k, x[0]) for k, x in enumerate(pf['rem'], 1))
    d_read = [rd.get(n) for n in (1, 2, 3, 4, 5)]
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R439)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b829_close.py closing)' % (ACT, now), '',
         '### The ruling (R439), delivered as one file, 49,347 bytes, sha256 1626ba9fb02af7a7 (data/b829_ferry.txt ; its texts data/b829_texts.txt).',
         '### The opening row relay b8a803a4 at %s ; the ceiling 6 h taken to %.2f by the seat`s table with the root`s wait apart ; the last group begun by %s '
         '(hour 4.00) and the close by %s (hour 6.04) (data/b829_price.txt) ;' % (OPENING, CEILING_H, LAST_BY, CLOSE_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s, apart ; group (4)(d) begun at %s '
         '(hour %.2f) and read green at %s (hour %.2f) ; the close begun at %s (hour %.2f), the commit that added the close tool, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
             GROUP_D_AT, C.hours(OPENING, GROUP_D_AT), d_read[4]['at'] if d_read[4] else 'NOT READ', C.hours(OPENING, d_read[4]['at']) if d_read[4] else -1.0,
             begun, C.hours(OPENING, begun)), '',
         '## (1) b828 AT ITS WEIGHT AND THE CORRIGENDUM (data/b829_corrigendum.txt)', '  ' + C.foot('b829_corrigendum.txt'),
         '  the lines (gl) and (gm) entered in this act`s corrigendum bank, in no ledger of the papers ; open to the author`s strike ; b828`s leftovers committed '
         'and pushed before the opening row (events (3)) ; the folder Chi/ counted at 23 files and 4671 lines at v0.62 where the ruling says 22 (events (7))', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT',
         '  THE GROUPS OF (4):']
    for g in GROUPS:
        r = rd.get(g[4])
        rows = numstat(g[2], g[3])
        G.append('    %s %s: %s at %s, run %s, dispatch %d%s ; files %d, lines +%d -%d (git diff --numstat %s %s), the new file %s' % (
            g[0], g[1], 'COMPILED' if ok_read(r) else 'NOT COMPILED', g[3], r['run'] if r else 'NONE', g[4],
            (' (dispatch %s broke on it and was mended forward)' % ', '.join(str(x) for x in g[6])) if g[6] else '', len(rows), sum(x[0] for x in rows),
            sum(x[1] for x in rows), g[2], g[3], Z + g[5]))
    G += ['    no group STOPPED AT A STEP THAT WANTS A PREMISE, none STOPPED AT THE HOUR, none NOT BEGUN']
    G += ['  THE DISPATCHES, %d of the cap 8, none a run from source:' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[-1] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s, the restore %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'], s.get('restore'),
                 ('verdict %s, build exit %s, errors %s, sorry warnings %d, built ref %s, build %s min, run %s min, read %s' % (
                     r['verdict'], r['build_exit'], r.get('errors'), r['sorry_warnings'], 'EQUAL' if r['built_equal'] else 'NOT EQUAL', r.get('build_min'),
                     r.get('run_min'), r.get('at', '?'))) if r else 'NOT READ'))
    G += ['  THE STATEMENTS OF [T](1) TO [T](4), EVERY DECLARATION OF THE FOUR NEW FILES TO ITS `:=`, AS COMPILED AT %s (read by git show):' % tip[:8]]
    for g in GROUPS:
        for kind, name, ln, body in decls(Z + g[5], tip):
            G.append('    %s %s %s, %s :%d%s:' % (TKEY[g[5]], kind, name, g[5], ln, '' if ok_read(rd.get(g[4])) else ' -- NOT COMPILED'))
            G += ['      ' + l for l in body]
    G += ['  THE CONTROLS OF [T](5):']
    G += ['    %s: %s (%s) -- %s' % (k, w, f, 'COMPILED' if ok_read(rd.get(n)) else 'NOT COMPILED') for k, w, f, n in CONTROLS]
    G += ['  THE ROUTE CHECK OF (5)(i) (data/b829_route_check.txt): theorems %s in %s files ; the real axis beyond 1 named in code: %s ; LambdaQZeros in code: %s ; '
          'the carrier the zero set: %s ; mentions in prose %s, printed apart there ; THE ROUTE %s' % (route + ('KEPT' if kept else 'LEFT',))]
    G += ['    ' + l for l in rlines]
    G += ['  THE FILES DIFFERING FROM v0.62 OF (5)(ii) (data/b829_files_differ.txt): %s' % ' | '.join(
        l for l in differ.split(NL) if l.startswith('## THE COUNT') or l.startswith('## THE VERDICT')).replace('## ', '')]
    G += ['    ' + l for l in diff_rows]
    G += ['  THE PRINTS, ONE LINE A NAME (data/b829_axiom_prints.txt, dispatch 5, the axioms file itself), %d names, outside the three or sorryAx: %s:' % (
        len(P), ', '.join(outside) or 'NONE')]
    G += ['    ' + l.strip() for l in pfeet]
    G += ['    %s: [%s] ; %s :%d ; axioms file :%d' % (n, ', '.join(v[0]), v[1], v[2], v[3]) for n, v in P.items()]
    G += ['  THE LINES WRITTEN: %d in the kernel (Lean %d in the four new files, the print list %d), git diff --numstat %s %s ; between v0.62 and the head +%d -%d' % (
        act_lines, lean_lines, act_lines - lean_lines, BASE, tip[:8], ladd, lrem)]
    G += ['    %s +%d -%d' % (p, a, d) for a, d, p in act_ns]
    G += ['    BESIDE THE CENSUS`S ROWS THEY STAND IN THE PLACE OF (data/%s):' % PRICE_BANK]
    G += ['    ' + l.strip() for l in pl if l.startswith('  (4)(') or l.startswith('  apart') or l.startswith('  not wanted') or l.startswith('  THE ACT`S LEAN')]
    G += ['  THE BRANCH OF THE BUILD: %s at %s, at the remote %s ; its green dispatches 1, 2, 3 and 5 (runs %s) ; main at %s, not written ; %s at %s and %s at %s, '
          'unmoved ; %s %s ; no run from source sent' % (
              BRANCH, tip[:8], (krb or 'UNREAD')[:8], ', '.join(str(rd[n]['run']) for n in (1, 2, 3, 5) if rd.get(n)), main_at[:8], TAG, tag_at[:8], PREV_TAG,
              prev_at[:8], NEXT_TAG, 'NOT CUT' if no_next else 'STANDS AT THE CLONE (READ IT)'),
          '  THE SENTENCE OF (6), BY [T](8) FOR THE CASE THE BANKS SHOW (%s):' % (
              'the three required groups and the fourth compiled, the route kept' if green and kept else 'READ THE GROUPS AND THE ROUTE ABOVE'),
          '    "%s"' % SENT,
          '  THE LEDGER LINE OF (7): ' + C.foot('b829_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b829_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE CORRIGENDUM LINES (gl) AND (gm): ENTERED, as (1) above',
          '  THE SIX ENTRIES OF [W]: BANKED at data/b829_author_words.txt by tools/standing/append.py before any clause resting on one ; none struck',
          '  THE LEADS OF [T](6):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE SEAT`S PRICE FOR WHAT REMAINS (data/%s): %s' % (PRICE_BANK, pl[-1].replace('### ### ', ''))]
    G += ['    ' + l.strip() for l in pl if re.match(r'^  \d\. ', l) or l.startswith('  LINES') or l.startswith('  ACTS') or l.startswith('  THE NEXT ACT')]
    G += ['  THE LIST OF (3)(d): data/b829_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    dd2 = dict(repairs=repairs, more_b='', pp_branch=pp_branch, pp_commit=pp_commit)
    G += ['  %-14s %-62s %s' % (a, b, c % dd2 if '%(' in c else c) for a, b, c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    G += ['  %-56s -> %-44s %s' % (a, b, c % dict(root=root_d) if '%(' in c else c) for a, b, c in DEFAULTS]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  SIDE-explicit-formula: the remote branch %s %s ; the act`s commits %d ; at or under it %d' % (
        BRANCH, (krb or 'UNREAD')[:8], len(krows), sum(1 for _c, s in krows if s in ('AT THE REMOTE BRANCH', 'AN ANCESTOR OF THE REMOTE BRANCH'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes no file at this act)' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b829_events.txt and the rows after the root) ; defects %d (data/b829_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b829_hook_refusals.txt') if l.strip()])),
          '  the seat`s misses: data/b829_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN']
    G += ['  (N1) %s -- group (a) %s with its control ; each statement of [T](1) binds its variables alone, the series a half-plane Re s > 1 and the control '
          's ≠ 0, s ≠ 1 as [T](5)(i) asks ; the helper psi_conj_of_real is stated over a general F with its hypotheses, discharged at psiLam ; a test' % (
              'HOLDS' if ok_read(rd.get(1)) else 'DOES NOT HOLD', 'COMPILED' if ok_read(rd.get(1)) else 'NOT COMPILED'),
          '  (N2) %s -- group (b) %s with its control signedEdge_control_iff ; a test' % (
              'HOLDS' if ok_read(rd.get(2)) else 'DOES NOT HOLD', 'COMPILED' if ok_read(rd.get(2)) else 'NOT COMPILED'),
          '  (N3) %s -- group (c) %s ; the route check: the three names of the real axis beyond 1 %s, LambdaQZeros %s, the carrier %s ; a test' % (
              'HOLDS' if ok_read(rd.get(3)) and kept else 'DOES NOT HOLD', 'COMPILED' if ok_read(rd.get(3)) else 'NOT COMPILED', route[2], route[3], route[4]),
          '  (N4) %s -- the Lean of the three required groups %d lines (Completed.lean, Edge.lean, Config.lean), between 500 and 1,500 %s ; registered before its '
          'data ; a test' % ('HOLDS' if 500 <= req_lean <= 1500 else 'DOES NOT HOLD', req_lean, 'YES' if 500 <= req_lean <= 1500 else 'NO'),
          '  (N5) %s -- files differing %d, beyond the print list and the new files: %s ; by THE AXIOMS FILE ITSELF %d of %d new names within the three, outside or '
          'sorryAx %d ; a test' % ('HOLDS' if refusing == 0 and not beyond and P and not outside else 'DOES NOT HOLD (READ THE LINE)', ndiff, '; '.join(beyond) or 'NONE',
                                   len(P) - len(outside), len(P), len(outside)),
          '  (N6) %s -- questions put to the author but the root`s %d ; commits not at their remote: %s ; the kernel`s commits not at its branch: %s ; the scans: %s ; '
          'a test' % ('HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc and 'IDENTIFIER KINDS 0' in sc else 'READ BELOW', nq,
                      ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    nprint = ('no name (5)(iii) names, %d of %d within the three' % (len(P) - len(outside), len(P))) if not outside else ('the names (5)(iii) names: %s' % ', '.join(outside))
    G += ['  ' + (x % dict(remain=remain, nprint=nprint) if '%(' in x else x) for x in LEFT]
    G += ['', '## THE ROOT ((13))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b829 CLOSED AS A RECORD CLOSE: GROUPS %d OF 4 COMPILED, THE THREE REQUIRED %s ; THE ROUTE %s ; DISPATCHES %d, ONE BROKE AND MENDED ; LINES %d ; '
          'PRINTS %d BY THE AXIOMS FILE, OUTSIDE THE THREE %d ; NO RUN FROM SOURCE, NO TAG ; THE BRANCH %s AT %s %s ; THE PRICE %d TO %d ACTS, %d TO %d LINES ; '
          'THE LEDGER LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE ROOT`S WAIT APART.**'
          % (sum(1 for g in GROUPS if ok_read(rd.get(g[4]))), 'COMPILED' if req else 'NOT ALL COMPILED', 'KEPT' if kept else 'LEFT', len(sends), act_lines, len(P),
             len(outside), BRANCH, tip[:8], 'MAY BE CONTINUED' if cont else 'NOT TO BE CONTINUED UNTIL READ', pf['acts_lo'], pf['acts_hi'], pf['lower'], pf['upper'],
             nq, run_h, CEILING_H)]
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
    if a in (['price', 'dry'], ['price', 'bank']):
        sys.exit(price_cli(a[1]))
    if a in (['scans', 'dry'], ['scans', 'bank']):
        sys.exit(scans(a[1]))
    if a in (['closing', 'dry'], ['closing', 'write']):
        sys.exit(closing(a[1]))
    sys.exit(__doc__)
