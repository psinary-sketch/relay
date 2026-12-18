# -*- coding: utf-8 -*-
"""tools/b831_close.py -- b831, (R441)(2): THE RECORD CLOSE, THE SEAT'S PRICE FOR WHAT REMAINS, AND THE COUNT OF (9).

Carried from tools/b830_close.py by (R441)(2)(ee) ("the close"), by a scratch maker (mk_cl831.py) whose every replacement was asserted on its
count: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its act-level
names set to this act's at import; b812's keys tool read for its identifiers alone (the planted control of the identifier scan). The kernel
readers are set to this act's banks, its four groups and its six new files in Schema/Field23/Psi/ (Rectangle.lean; Lines.lean, ZeroSum.lean,
FullLine.lean; Formula.lean; Criterion.lean), the act's lines read against 8ba2ccd0, the head b830 left on the branch of the build
push-b829-psi: no tag is cut and main is not written at this act ((5)). The sentence of (6) is tools/b831_ledgers.py's outcome(), read from
[T](8) at data/b831_texts.txt :10 with the third and fourth groups' words, never typed. The route check's foot is b831's (sums over psiConfig,
a term at 0 or 1, the citation, the criterion's hypotheses); (N3)'s names of the real axis beyond 1 and the family's carrier are counted here
in the code of the six files, comments blanked by tools/b830_route_check.py's strip_comments, with a planted control.

THE PRICE ((9), (11), (13)) is read from data/b825_census.json, never typed: the census's lines of columns (B) and (C) of the family's files
this act stood in the place of, beside the Lean lines this act wrote (git diff --numstat 8ba2ccd0 at the branch's head); what remains of the
build holds no census line of (B) or (C) at this act's close, the run from source and the tag v0.63 an act of its own ((11)).
`price bank` writes data/b831_remaining_price.txt once, before the root's question, which cites it. Committed before any run.

  python -X utf8 -u tools/b831_close.py price dry|bank
  python -X utf8 -u tools/b831_close.py scans dry|bank
  python -X utf8 -u tools/b831_close.py closing dry|write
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
import b831_worklist as K   # noqa: E402
import b812_keys as KT      # noqa: E402  (its identifiers alone, for the planted control, as b830's close read it)
import b790_close as C      # noqa: E402
import b831_ledgers as LG   # noqa: E402  (the sentence of (6), by its outcome() from [T](8))
import b830_route_check as RC   # noqa: E402  (strip_comments alone, for (N3)'s count in code)

ACT = 'b831'
NL = '\n'
OPENING = '2026-12-18T04:30:00Z'   # ### the opening row, step 1 (relay e03fedc2)
CEILING_H = 6.00                   # ### (R441)(3)(a), data/b831_price.txt :33: the 6 hours, the seat's table within them (5.60 h), the root's wait apart
LAST_BY, CLOSE_BY = '2026-12-18T08:30:00Z', '2026-12-18T09:45:36Z'   # ### data/b831_price.txt :37, :39 (hour 4.00, hour 5.26)
GROUP_D_AT = '2026-12-18T07:00:50Z'  # ### group (d) committed at 4a5ce557 (step 29; data/b831_events.txt (19))
SCANS = 'b831_close_scans'
CLOSING = 'b831_closing.txt'
PRICE_BANK = 'b831_remaining_price.txt'
HOOK_BANK = 'data/b831_hook_refusals.txt'   # ### written by the hook at each refusal
GATED_AT = '6b4e434e'              # ### the gated repository's main at the act's start (tools/b831_worklist.py GATED_DIR's line); no file at this act ((14))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, TAG, PREV_TAG, NEXT_TAG = 'ec8ac850', 'v0.62', 'v0.61', 'v0.63'
ACT_BASE = '8ba2ccd0'              # ### the head b830 left on the branch of the build ((R441)(2)(ee)); the act's lines are read against it
BRANCH = 'push-b829-psi'
STD = {'propext', 'Classical.choice', 'Quot.sound'}
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b831_relay_push-b831-preroot_push_out.txt'))
C.QKEYS = {ROOT_HEADER: []}
Z = 'SIDEExplicitFormula/Schema/Field23/Psi/'

# ### (part, what, the kernel commit before it, its commit, the green dispatch that built it, its new files, the dispatches that broke on it)
GROUPS = (('(4)(a)', 'THE RECTANGLE AND ITS HORIZONTALS, NO TERM AT 0 OR AT 1, [T](1) WITH THE CONTROL [T](5)(i)', ACT_BASE, '0dcb42fb', 1, ('Rectangle.lean',), ()),
          ('(4)(b)', 'THE LINE OF THE COEFFICIENTS, THE SUM OVER THE ZEROS AND THE FULL LINE, [T](2) WITH THE CONTROL [T](5)(i)', '0dcb42fb', '470b53c4', 3,
           ('Lines.lean', 'ZeroSum.lean', 'FullLine.lean'), (2,)),
          ('(4)(c)', 'THE EXPLICIT FORMULA WITH NO POLE TERM, [T](3) WITH THE CONTROL [T](5)(ii)', '470b53c4', '2f79fcf6', 5, ('Formula.lean',), (4,)),
          ('(4)(d)', 'THE CRITERION, [T](4) WITH THE CONTROL [T](5)(iii), AND BESIDE IT THE FIELD`S SIDE', '2f79fcf6', '4a5ce557', 6, ('Criterion.lean',), ()))
TKEY = {'Rectangle.lean': '[T](1)', 'Lines.lean': '[T](2)', 'ZeroSum.lean': '[T](2)', 'FullLine.lean': '[T](2)', 'Formula.lean': '[T](3)', 'Criterion.lean': '[T](4)'}
CONTROLS = (('[T](5)(i)', 'every sum over zeros in a statement over psiConfig, no statement with a term at 0 or at 1 (the route check: sums over psiConfig YES, '
             'a term at 0 or 1 NONE ; field23_psi_sides, the field`s side, printed apart there)', 'Rectangle.lean, Lines.lean, ZeroSum.lean, FullLine.lean', 3),
            ('[T](5)(ii)', 'famZq_explicitFormula at the control cited in the head of Formula.lean (:15), not proved a second time (the route check: the citation YES)',
             'Formula.lean', 5),
            ('[T](5)(iii)', 'psi_criterion`s hypotheses printed by the route check: none ; k and its membership of the test class bound inside the equivalence alone',
             'Criterion.lean', 6))
# ### the census's files this act stood in the place of, by group ((3)(f), data/b831_route_read.txt)
DONE = (('(4)(a)', ('Schema/ZQ/EF/FamContour.lean',)),
        ('(4)(b)', ('Schema/ZQ/EF/FamLines.lean', 'Schema/ZQ/EF/FamZeroSum.lean', 'Schema/ZQ/EF/FamFullLine.lean')),
        ('(4)(c)', ('Schema/ZQ/EF/FamMain.lean', 'Schema/ZQ/EF/FamStatement.lean')),
        ('(4)(d)', ('Schema/ZQ/Criterion/Criterion.lean',)))
APART = ()
# ### (11)'s order: what remains of the build holds no census file of (B) or (C)
REMAIN = (('the run from source and the tag v0.63 in an act of its own, the branch brought to main there by the author`s word ([W6])', ()),
          ('the papers act that enters the build`s statements in the three papers that tell the comparison at the field', ()))
NOT_WANTED = ('Schema/ZQ/FamRealAxis.lean',)   # ### the real axis beyond 1: not wanted where the carrier is the zero set
AXIS = ('famContinuation_ne_zero_of_real_one_lt', 'famZqFn_ne_zero_of_real_one_lt', 'famXi_ne_zero_of_real_one_lt')
CARRIER = ('LambdaQZeros', 'famZeroConfig')
NEW_FILES = ('Rectangle.lean', 'Lines.lean', 'ZeroSum.lean', 'FullLine.lean', 'Formula.lean', 'Criterion.lean')


def n3_counts(tip):
    """(N3): the three names of the real axis beyond 1 and the family's carrier, each counted in the code of the six files at the tip (comments
    blanked); with a planted control: a name in a comment counts 0, the same in code counts 1."""
    ctl = (sum(RC.strip_comments('-- famXi_ne_zero_of_real_one_lt\n/- LambdaQZeros -/\n').count(n) for n in AXIS + CARRIER) == 0 and
           RC.strip_comments('theorem x : LambdaQZeros = famZeroConfig := rfl\n').count('LambdaQZeros') == 1)
    code = ''.join(RC.strip_comments(NL.join(show(Z + f, tip))) for f in NEW_FILES)
    return dict((n, code.count(n)) for n in AXIS + CARRIER), ctl


SENT = LG.outcome(LG.texts(), True, True)

CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay f7d03312): amendment row 1 ; data/b831_remote_heads.txt read in the post-push suite`s place, '
     'SIDE-explicit-formula among the repositories'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b831-preroot in the relay, brought forward to main before each push ; %(pp_branch)s ; push-b829-psi in the '
     'kernel, continued from 8ba2ccd0, pushed alone with scratch at each kernel commit, not to main ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s W_WORDS set to (R441)`s clauses, the W list banked with amendment row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s makers and readers in the scratch folder (the carries, the dispatch waits, the row '
     'readers, the papers` push launcher that prints no path), the runs` artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of a main ; the papers` push refused twice '
     'on an uncommitted step row, nothing pushed, then pushed after a step-rows commit of the step bank alone (events (22))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, none set'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: %(pp_commit)s'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at every boundary of the act (:102441, :103350, :104360, :105639 and after%(more_b)s), writes lost 0 at each'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay f7d03312), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT as (R397)(2)(m) above ; the progress note written at the record close'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper put to the gate ; the gated repository takes no file ((14))'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', '%(repairs)s'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the dispatch tool (controls 32 of 32), the differ (45 of 45), the route check`s '
     'control, the prints tool (7 of 7), the ledger tool (20 of 20, after its first dry run held at 19, events (21)) and the remote-heads reader each run against '
     'its controls ; this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R441)(2)(ef) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the branch of the build stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: step zero`s banks committed at 3c1734ad (05:04:54Z, step 8) and the route read at 9b2e561b (05:12:56Z, step 9), '
     'pushed and read back at b0e56d35, before component 1'),
    ('(R441)(2)(ee)', 'THE TOOLS AND THE BRANCH OF THE BUILD', 'USED: b830`s kernel route, opened for b831 by commit.py v1.40.26 with its control (e50f79a8), the price '
     'tool (c731649d), the dispatch tool (c6a0e854), the route check (27d12060), the differ and the prints by name (ea5ae880), the prints tool (51250a97), the '
     'ledger tool (fa6f3039, mended at 2464a3b7 before its next run), the remote-heads reader and this close, each under this act`s name and committed before '
     'its run ; the branch of the build continued from 8ba2ccd0, main not written, no tag'),
    ('(R441)(2)(ef)', 'THE PARTS BY (2)(af)', 'USED: the four groups each its own kernel commit and dispatch with the restore on, each read before the next was '
     'begun ; each dispatch`s row committed before its send ; the kernel`s remote read before each kernel commit and before each push, the branch pushed alone '
     'and read back six times ; each part ended with its bank committed, its step row written and the relay pushed and read back (9096baba, dd5f5e9f, 09b989d9, '
     'and component 4`s before this page)'),
    ('(R441)(2)(eg)', 'THE REPEATS, RESTATED', 'USED: restated, numbered, at step zero and after each summary, the card`s ritual NOT CLEAR, RESTATEMENT NOT FOUND, '
     'at four boundaries (events (6), (12), (16), (20)) ; b830`s defects read at step zero and entered (a) and (b) ; the root`s question put before the closing page ; '
     'a step-rows commit staged with another bank wrote a row of its own twice (events (22)) ; each tool committed before every run of it'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked before its stage, the repository and the account by role'),
    ('the hour at which the close must begin', 'the order of (3)(c)', 'NOT USED: the last group begun at 07:00:50Z, before 08:30:00Z ; the close '
     'begun before 09:45:36Z'),
    ('a dispatch late at that hour', 'read and printed', 'NOT USED: every dispatch returned and was read before the next was sent'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED: the card`s ritual NOT CLEAR on the restatement not recorded, '
     'after the summaries at :102441, :103350, :104360 and :105639, entered as events (6), (12), (16), (20) ; the act went on'),
    ('a target that cannot be stated, or a step that wants a premise', '(4)(e), the group stopped and carried, no question',
     'NOT USED: [T](1) to [T](4) stated over the definitions as they stand on the branch, no step wanted a premise'),
    ('the host`s restart flag', 'an event, on by [W5]', 'NOT USED: the flag never set at this act'),
)
LEADS = (
    ('(i)', 'THE FUNCTION INTEGRATED', 'CHECKED AND USED: psiLam′/psiLam round the rectangle, its residues the orders of psiConfig alone (psi_rectangle_identity, '
     'Rectangle.lean :104) ; logDeriv_psiLam_one_sub (:86) by psiLam_one_sub with no condition at 0 or 1 ; famXi_residue_zero, famXi_residue_one and famMem_C given no counterpart'),
    ('(ii)', 'THE HORIZONTALS AND THE RIGHT LINE', 'CHECKED AND USED: logDeriv_psiLam (Rectangle.lean :67) on Re s > 0 wherever psiFn(s) ≠ 0 ; the horizontals by '
     'it on the right half and by the reflection on the left (psi_horizontals, :185), famHfn_decay and famDigamma_growth called as they stand'),
    ('(iii)', 'THE VERTICAL SIDES', 'CHECKED AND USED: psi_verticals_eq (FullLine.lean :119) by the reflection ; psiLam_ne_zero_of_edge_le and psiLam_ne_zero_of_re_le '
     'on the sides (Rectangle.lean :157, :159)'),
    ('(iv)', 'THE LINE OF THE COEFFICIENTS', 'CHECKED AND USED: one term at a time (psi_per_n_line_integral, Lines.lean :49) and the exchange (psi_line_integral_swap, '
     ':109) by psi_lc_summable and psiFn_logDeriv_of_edge, whose import was dispatch 2`s break (events (15)) ; psiA 1 = 1 used inside b829`s series, bound by no statement'),
    ('(v)', 'THE GAMMA LINE AND THE CONSTANT`S LINE', 'CHECKED AND USED: famGamma_line_shift and famConductor_line_shift called as they stand (Formula.lean :133, '
     ':136) ; famZq_bracket not called'),
    ('(vi)', 'THE SUMS OVER THE ZEROS', 'CHECKED AND USED: famZero_sum_summable called at psiConfig with its count (ZeroSum.lean :46)'),
    ('(vii)', 'FOR [T](3)', 'CHECKED AND USED: the assembly with Hfn k 0 and Hfn k 1 absent (psi_explicitFormula, Formula.lean :60) ; famHfn_zero_eq and famHfn_one_eq '
     'given no counterpart ; FamExplicitFormula not used'),
    ('(viii)', 'FOR [T](4)', 'CHECKED AND USED, ONE STEP OTHERWISE: fam_config_criterion at psiConfig hE with the count, the zero side rewritten by [T](3) at an edge '
     '3/2 + n (psi_famZeroSide_edge, Criterion.lean :36, by rfl) ; the carrier matched by its definition directly, not by psiConfig_mem_iff ; evenness from the class'),
    ('(ix)', 'THE ORDER OF THE COMPLEX NUMBERS', 'CHECKED AND USED: opened for psi_criterion alone (Criterion.lean :39)'),
)
LEFT = (
    'To the acts of the build after this one, each under its own ruling, in the order of the seat`s price above: %(remain)s ; nothing of the explicit '
    'formula or the criterion is left, both compiled at this act on the branch.',
    'What a paper may say after this act: nothing it does not say now ; the three papers that tell the comparison at the field go on saying that the criterion '
    'is not compiled at L(s, psi) until the build`s target stands at a tag and a papers act enters it ; no paper cites a branch.',
    'To the sweep before the records: what (R440)(11) leaves to it, and the glossary entries for the field`s symbols in the three papers that tell the '
    'comparison at the field ([W7]).',
    'To the navigator`s seat: no step (4)(e) names ; the route check`s reading, kept ; %(nprint)s ; the seat`s misses (data/b831_misses.txt: '
    'fam_config_criterion with no census row) ; (N3) read in code by this close, the route check carrying its own readings ; lead (viii) taken one step otherwise.',
    'To the author`s word: each deposit ([W4]) ; the hits of b824`s scan in seven kernels` trees and the thirteen kernels with no licence file at their tags ; the '
    'path of a host in the relay`s history.',
    'To the next act that edits tools: what b830`s closing leaves to it ; the dispatch tool`s OPENING constant stale from b829 (events (23)) ; a step-rows commit '
    'staged with another bank writes a row of its own, and the push check then refuses (events (22)) ; the step-row words refused till sent as composed (events (17)) ; '
    'the card`s ritual does not find a restatement sent in the turn of the summary (events (6), (12), (16), (20)).',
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
    ns = numstat(ACT_BASE, tip, *([Z + f for g in GROUPS for f in g[5]]))
    lean = dict((os.path.basename(p), a) for a, _d, p in ns)
    act_lean = sum(lean.values())
    bc = lambda f: agg.get(f, {}).get('B', 0) + agg.get(f, {}).get('C', 0)
    done_bc = sum(bc(f) for _g, fs in DONE for f in fs)
    ratio = act_lean / float(done_bc) if done_bc else 0.0
    rem = [(w, fs, sum(bc(f) for f in fs), sum(agg.get(f, {}).get('A', 0) for f in fs)) for w, fs in REMAIN]
    whole = sum(x[2] for x in rem)
    lower, upper = sorted((whole, int(round(whole * ratio))))
    acts_lo = max(1, int(math.ceil(lower / float(act_lean)))) if act_lean else 0
    acts_hi = int(math.ceil(upper / float(act_lean))) + 1 if act_lean else 0
    missing = [f for _w, fs in REMAIN for f in fs if f not in agg] + [f for _g, fs in DONE for f in fs if f not in agg]
    L = ['%s -- (R441)(9), (11), (13): THE SEAT`S PRICE FOR WHAT REMAINS OF THE BUILD, IN ACTS AND IN LINES, AND ITS ORDER (%s ; tools/b831_close.py price)' % (ACT, C.utc()), '',
         '### every figure read at the run: the census`s lines by file and column from data/b825_census.json (268 rows, its columns A, B, C, D), the act`s',
         '### Lean lines by git diff --numstat %s %s over its six new files ; the lines to write are the census`s (B) and (C) lines of the files that' % (ACT_BASE, tip[:8]),
         '### stand at a form in each place ; (A) rows are called as they stand and (D) rows are not wanted. An estimate is the seat`s and printed so.', '',
         '## WHAT THIS ACT WROTE, BESIDE THE CENSUS`S ROWS IT STANDS IN THE PLACE OF']
    for g, fs in DONE:
        gr = [x for x in GROUPS if x[0] == g][0]
        L.append('  %s %s: Lean lines %d ; the census at %s: (B) and (C) %d lines (A %d, B %d, C %d, D %d)' % (
            g, ', '.join(gr[5]), sum(lean.get(f, 0) for f in gr[5]), ', '.join(f.split('/')[-1] for f in fs), sum(bc(f) for f in fs), sum(agg[f]['A'] for f in fs),
            sum(agg[f]['B'] for f in fs), sum(agg[f]['C'] for f in fs), sum(agg[f]['D'] for f in fs)))
    L += ['  apart: NONE at this act (b829 set FamXi.lean apart, the carrier the zero set of psiLam)',
          '  not wanted: %s, the real axis beyond 1, (B) and (C) %d lines' % (', '.join(f.split('/')[-1] for f in NOT_WANTED), sum(bc(f) for f in NOT_WANTED)),
          '  THE ACT`S LEAN LINES %d AGAINST THE CENSUS`S %d LINES OF (B) AND (C) AT THOSE FILES: THE RATIO %.2f' % (act_lean, done_bc, ratio), '',
          '## WHAT REMAINS, IN (11)`S ORDER, THE ORDER THE SEAT WOULD TAKE IT']
    for k, (w, fs, n, a) in enumerate(rem, 1):
        L.append(('  %d. %s: the census at %s, (B) and (C) %d lines to write, (A) %d lines called as they stand' % (k, w, ', '.join(f.split('/')[-1] for f in fs), n, a))
                 if fs else '  %d. %s: no census file stands in its place, no line of new Lean to write' % (k, w))
    L += ['', '## THE PRICE',
          '  LINES: the lower figure %d, the upper figure %d, the one to plan on (the census`s %d lines of (B) and (C) that remain, whole and at this act`s ratio %.2f)' % (lower, upper, whole, ratio),
          '  ACTS OF THE BUILD: %d TO %d (no census line of (B) or (C) remains to write ; the run from source and the tag v0.63 an act of its own ; this act wrote '
          '%d Lean lines), the papers act after it' % (acts_lo, acts_hi, act_lean),
          '  THE NEXT ACT OPENS WITH: %s ; then %s' % (rem[0][0], rem[1][0]),
          '',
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
    L = ['%s -- (R441)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b831_close.py scans)' % (ACT, C.utc()), '',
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
    rows = C.jl('b831_dispatch_rows.json')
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
    for l in lines_of('b831_axiom_prints.txt'):
        m = re.match(r'^    (SIDEExplicitFormula\.\S+)( \[b830\])?: axioms (?:\[([^\]]*)\]|none), .*; read at (\S+) :(\d+) ; axioms file :(\d+)$', l)
        if m:
            P[m.group(1)] = (sorted(x.strip() for x in (m.group(3) or '').split(',') if x.strip()), m.group(4), int(m.group(5)), int(m.group(6)), bool(m.group(2)))
    feet = [l for l in lines_of('b831_axiom_prints.txt') if l.startswith('## THE COUNT') or l.startswith('## THE READING') or 'the print stopped' in l]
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
    rh = C.foot('b831_remote_heads.txt')
    ev = tagged(('b831_events.txt', 'b831_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b831_defects.txt', 'b831_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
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
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b831_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    outside = [n for n, v in P.items() if not set(v[0]) <= STD]
    green = all(ok_read(rd.get(g[4])) for g in GROUPS)
    req = all(ok_read(rd.get(g[4])) for g in GROUPS[:2])
    no_next = gout('rev-parse', '-q', '--verify', 'refs/tags/%s' % NEXT_TAG) == ''
    tag_at, prev_at = gout('rev-parse', '%s^{commit}' % TAG), gout('rev-parse', '%s^{commit}' % PREV_TAG)
    main_at = gout('rev-parse', 'refs/heads/main')
    rc = C.rd('b831_route_check.txt') if os.path.isfile(os.path.join(D, 'b831_route_check.txt')) else ''
    m = re.search(r'### THE ROUTE CHECK: theorems (\d+) in (\d+) files \((\d+) not at this commit\) ; sums over psiConfig (YES|NO) ; a term at 0 or 1 (NONE|PRESENT) ; '
                  r'the citation (YES|NO|NOT AT THIS COMMIT) ; the criterion`s hypotheses (NONE|PRINTED|NOT AT THIS COMMIT)', rc)
    route = m.groups() if m else ('-1', '-1', '-1', 'NOT READ', 'NOT READ', 'NOT READ', 'NOT READ')
    rlines = [l.strip() for l in rc.split(NL) if re.match(r'^## (THE CONTROL|\((i|ii|iii)\))', l)]
    kept = route[3] == 'YES' and route[4] == 'NONE'
    n3, n3_ctl = n3_counts(tip)
    n3_ok = n3_ctl and kept and not any(n3[n] for n in AXIS + ('LambdaQZeros',))
    differ = C.rd('b831_files_differ.txt') if os.path.isfile(os.path.join(D, 'b831_files_differ.txt')) else ''
    m = re.search(r'lines added (\d+), removed (\d+)', differ)
    ladd, lrem = (int(m.group(1)), int(m.group(2))) if m else (-1, -1)
    m = re.search(r'files differing (\d+) ; new (\d+) ; of the list (\d+) ; refusing the tag (\d+) ; names absent (\d+) ; the six the same (\d+) of 6', differ)
    ndiff, nnew, nlist, refusing, absent_n, six = tuple(int(x) for x in m.groups()) if m else (-1,) * 6
    cont = 'MAY BE CONTINUED' in differ
    diff_rows = [l.strip() for l in differ.split(NL) if re.match(r'^  [AMDR] ', l)]
    beyond = [l for l in diff_rows if not (l.startswith('A ') and Z in l) and 'print_targets.txt' not in l]
    act_ns = numstat(ACT_BASE, tip)
    act_lines = sum(a for a, _d, _p in act_ns)
    lean_lines = sum(a for a, _d, p in act_ns if p.endswith('.lean'))
    req_lean = sum(a for a, _d, p in act_ns if p.endswith(('Rectangle.lean', 'Lines.lean', 'ZeroSum.lean', 'FullLine.lean')))
    pl, pf = price()
    pp_caps = [p for p in os.listdir(D) if p.startswith('b831_PLACE-papers_') and p.endswith('_push_out.txt')]
    pp_branch = ('the papers` push branch push-b830-preroot for the ledger line (%s)' % ', '.join(pp_caps)) if pp_caps else 'NO PAPERS PUSH TO THIS PAGE'
    pp_commit = ('the ledger line in one papers commit (9616d3b3), its step row committed before the push, pushed and read back (%s)' % C.foot(
        'b831_ledgers_readback.txt').replace('### ### ', '')) if os.path.isfile(os.path.join(D, 'b831_ledgers_readback.txt')) else 'NOT YET at this page'
    repairs = ('USED: group (b) mended forward once on the branch of the build, at 470b53c4 after dispatch 2 broke at 72d8db8c (events (15)), and group (c) at '
               '2f79fcf6 after dispatch 4 broke at 7892fa48 (events (18)), no statement changed ; the ledger tool mended at 2464a3b7 before its next run '
               '(events (21)) ; the kernel route opened for b831 at e50f79a8 (events (9)) ; this close tool mended forward %d time(s) after its first commit ; '
               'no pushed commit rewritten' % mends)
    root_d = ('NOT USED: the root answered at %s ; read at (13)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    remain = ' ; '.join('%d. %s' % (k, x[0]) for k, x in enumerate(pf['rem'], 1))
    d_read = [rd.get(n) for n in (1, 2, 3, 4, 5, 6)]
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R441)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b831_close.py closing)' % (ACT, now), '',
         '### The ruling (R441), delivered as one file, 50,542 bytes, sha256 587d9a963e33b82b (data/b831_ferry.txt ; its texts data/b831_texts.txt).',
         '### The opening row relay e03fedc2 at %s ; the ceiling %.2f h, the seat`s table within it (the sum 5.60 h), the root`s wait apart ; the last group begun by %s '
         '(hour 4.00) and the close by %s (hour 5.26) (data/b831_price.txt) ;' % (OPENING, CEILING_H, LAST_BY, CLOSE_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s, apart ; group (4)(d) begun at %s '
         '(hour %.2f) and read green at %s (hour %.2f) ; the close begun at %s (hour %.2f), the commit that added the close tool, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
             GROUP_D_AT, C.hours(OPENING, GROUP_D_AT), d_read[5]['at'] if d_read[5] else 'NOT READ', C.hours(OPENING, d_read[5]['at']) if d_read[5] else -1.0,
             begun, C.hours(OPENING, begun)), '',
         '## (1) b830 AT ITS WEIGHT AND THE CORRIGENDUM (data/b831_corrigendum.txt)', '  ' + C.foot('b831_corrigendum.txt'),
         '  the line (go) entered in this act`s corrigendum bank, in no ledger of the papers ; open to the author`s strike ; b830`s leftovers (its act root`s '
         'step rows and its capture) committed with the opening row at e03fedc2 (events (3)) ; b830`s two defects its own bank does not hold entered as (a) '
         'and (b) of this act`s defects bank (events (5))', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT',
         '  THE GROUPS OF (4):']
    for g in GROUPS:
        r = rd.get(g[4])
        rows = numstat(g[2], g[3])
        G.append('    %s %s: %s at %s, run %s, dispatch %d%s ; files %d, lines +%d -%d (git diff --numstat %s %s), the new files %s' % (
            g[0], g[1], 'COMPILED' if ok_read(r) else 'NOT COMPILED', g[3], r['run'] if r else 'NONE', g[4],
            (' (dispatch %s broke on it and was mended forward)' % ', '.join(str(x) for x in g[6])) if g[6] else '', len(rows), sum(x[0] for x in rows),
            sum(x[1] for x in rows), g[2], g[3], ', '.join(Z + f for f in g[5])))
    G += ['    no group STOPPED AT A STEP THAT WANTS A PREMISE, none STOPPED AT THE HOUR, none NOT BEGUN']
    G += ['  THE DISPATCHES, %d of the cap 8, none a run from source:' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[-1] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s, the restore %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'], s.get('restore'),
                 ('verdict %s, build exit %s, errors %s, sorry warnings %d, built ref %s, build %s min, run %s min, read %s' % (
                     r['verdict'], r['build_exit'], r.get('errors'), r['sorry_warnings'], 'EQUAL' if r['built_equal'] else 'NOT EQUAL', r.get('build_min'),
                     r.get('run_min'), r.get('at', '?'))) if r else 'NOT READ'))
    G += ['  THE STATEMENTS OF [T](1) TO [T](4), EVERY DECLARATION OF THE SIX NEW FILES TO ITS `:=`, AS COMPILED AT %s (read by git show):' % tip[:8]]
    for g in GROUPS:
        for f in g[5]:
            for kind, name, ln, body in decls(Z + f, tip):
                G.append('    %s %s %s, %s :%d%s:' % (TKEY[f], kind, name, f, ln, '' if ok_read(rd.get(g[4])) else ' -- NOT COMPILED'))
                G += ['      ' + l for l in body]
    G += ['  THE CONTROLS OF [T](5):']
    G += ['    %s: %s (%s) -- %s' % (k, w, f, 'COMPILED' if ok_read(rd.get(n)) else 'NOT COMPILED') for k, w, f, n in CONTROLS]
    G += ['  THE ROUTE CHECK OF (5)(i) (data/b831_route_check.txt): theorems %s in %s files (%s not at this commit) ; sums over psiConfig %s ; a term at 0 or 1 %s ; '
          'the citation of [T](5)(ii) %s ; the criterion`s hypotheses %s ; THE ROUTE %s' % (route + ('KEPT' if kept else 'LEFT',))]
    G += ['    (N3)`S NAMES IN THE CODE OF THE SIX FILES (this close, comments blanked ; its planted control %s): %s' % (
        'AS WANTED' if n3_ctl else 'NOT AS WANTED', ' ; '.join('%s %d' % (n, n3[n]) for n in AXIS + CARRIER))]
    G += ['    ' + l for l in rlines]
    G += ['  THE FILES DIFFERING FROM v0.62 OF (5)(ii) (data/b831_files_differ.txt): %s' % ' | '.join(
        l for l in differ.split(NL) if l.startswith('## THE COUNT') or l.startswith('## THE VERDICT')).replace('## ', '')]
    G += ['    ' + l for l in diff_rows]
    G += ['  THE PRINTS, ONE LINE A NAME (data/b831_axiom_prints.txt, dispatch 6, the axioms file itself), %d names, outside the three or sorryAx: %s:' % (
        len(P), ', '.join(outside) or 'NONE')]
    G += ['    ' + l.strip() for l in pfeet]
    G += ['    %s%s: [%s] ; %s :%d ; axioms file :%d' % (n, ' [b830]' if v[4] else '', ', '.join(v[0]), v[1], v[2], v[3]) for n, v in P.items()]
    G += ['  THE LINES WRITTEN: %d in the kernel (Lean %d in the six new files, the print list %d), git diff --numstat %s %s ; between v0.62 and the head +%d -%d' % (
        act_lines, lean_lines, act_lines - lean_lines, ACT_BASE, tip[:8], ladd, lrem)]
    G += ['    %s +%d -%d' % (p, a, d) for a, d, p in act_ns]
    G += ['    BESIDE THE CENSUS`S ROWS THEY STAND IN THE PLACE OF (data/%s):' % PRICE_BANK]
    G += ['    ' + l.strip() for l in pl if l.startswith('  (4)(') or l.startswith('  apart') or l.startswith('  not wanted') or l.startswith('  THE ACT`S LEAN')]
    G += ['  THE BRANCH OF THE BUILD: %s at %s, continued from 8ba2ccd0, at the remote %s ; its green dispatches 1, 3, 5 and 6 (runs %s) ; main at %s, not written ; %s at %s and %s at %s, '
          'unmoved ; %s %s ; no run from source sent' % (
              BRANCH, tip[:8], (krb or 'UNREAD')[:8], ', '.join(str(rd[n]['run']) for n in (1, 3, 5, 6) if rd.get(n)), main_at[:8], TAG, tag_at[:8], PREV_TAG,
              prev_at[:8], NEXT_TAG, 'NOT CUT' if no_next else 'STANDS AT THE CLONE (READ IT)'),
          '  THE SENTENCE OF (6), BY [T](8) FOR THE CASE THE BANKS SHOW (%s):' % (
              'the two required groups compiled, the third and the fourth with them, the route kept' if green and kept else 'READ THE GROUPS AND THE ROUTE ABOVE'),
          '    "%s"' % SENT,
          '  THE LEDGER LINE OF (7): ' + C.foot('b831_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b831_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE CORRIGENDUM LINE (go): ENTERED, as (1) above',
          '  THE SEVEN ENTRIES OF [W]: BANKED at data/b831_author_words.txt by tools/standing/append.py before any clause resting on one ; none struck',
          '  THE LEADS OF [T](6):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE SEAT`S PRICE FOR WHAT REMAINS (data/%s): %s' % (PRICE_BANK, pl[-1].replace('### ### ', ''))]
    G += ['    ' + l.strip() for l in pl if re.match(r'^  \d\. ', l) or l.startswith('  LINES') or l.startswith('  ACTS') or l.startswith('  THE NEXT ACT')]
    G += ['  THE LIST OF (3)(d): data/b831_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b831_events.txt and the rows after the root) ; defects %d (data/b831_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b831_hook_refusals.txt') if l.strip()])),
          '  the seat`s misses: data/b831_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN']
    G += ['  (N1) %s -- group (a) %s ; the rectangle stated of psiLam over psiConfig with no term at 0 and none at 1 (psi_rectangle_identity, psi_contour) ; a test' % (
              'HOLDS' if ok_read(rd.get(1)) and route[4] == 'NONE' else 'DOES NOT HOLD', 'COMPILED' if ok_read(rd.get(1)) else 'NOT COMPILED'),
          '  (N2) %s -- group (b) %s at dispatch 3, after dispatch 2 broke and was mended forward ; the full line stated with no term at 0 and none at 1 '
          '(psi_full_line_identity ; the route check: a term at 0 or 1 %s) ; a test' % (
              'HOLDS' if ok_read(rd.get(3)) and route[4] == 'NONE' else 'DOES NOT HOLD', 'COMPILED' if ok_read(rd.get(3)) else 'NOT COMPILED', route[4]),
          '  (N3) %s -- in the code of the six files: %s ; a term at 0 or 1 %s (the route check) ; the configuration: sums over psiConfig %s (the route check) ; '
          'famZeroConfig, the family`s configuration, named in code %d times, in the heads alone ; a test' % (
              'HOLDS' if n3_ok else 'DOES NOT HOLD (READ THE LINE)', ' ; '.join('%s %d' % (n, n3[n]) for n in AXIS + ('LambdaQZeros',)), route[4], route[3],
              n3['famZeroConfig']),
          '  (N4) %s -- the Lean of the two required groups %d lines (Rectangle.lean, Lines.lean, ZeroSum.lean, FullLine.lean), between 500 and 1,100 %s ; the act`s '
          'Lean in all %d lines ; registered before its data ; a test' % (
              'HOLDS' if 500 <= req_lean <= 1100 else 'DOES NOT HOLD', req_lean, 'YES' if 500 <= req_lean <= 1100 else 'NO', lean_lines),
          '  (N5) %s -- files differing %d, beyond the print list and the new files: %s ; by THE AXIOMS FILE ITSELF %d of %d names within the three, outside or '
          'sorryAx %d ; a test' % ('HOLDS' if refusing == 0 and not beyond and P and not outside else 'DOES NOT HOLD (READ THE LINE)', ndiff, '; '.join(beyond) or 'NONE',
                                   len(P) - len(outside), len(P), len(outside)),
          '  (N6) %s -- questions put to the author but the root`s %d ; commits not at their remote: %s ; the kernel`s commits not at its branch: %s ; the scans: %s ; '
          'a test' % ('HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc and 'IDENTIFIER KINDS 0' in sc else 'READ BELOW', nq,
                      ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    nprint = ('no name (5)(iii) names, %d of %d within the three' % (len(P) - len(outside), len(P))) if not outside else ('the names (5)(iii) names: %s' % ', '.join(outside))
    G += ['  ' + (x % dict(remain=remain, nprint=nprint) if '%(' in x else x) for x in LEFT]
    G += ['', '## THE ROOT ((13))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b830 CLOSED AS A RECORD CLOSE: GROUPS %d OF 4 COMPILED, THE TWO REQUIRED %s ; THE ROUTE %s ; DISPATCHES %d, TWO BROKE AND MENDED ; LINES %d ; '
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
