# -*- coding: utf-8 -*-
"""tools/b802_close.py -- b802, (R412)(2): THE RECORD CLOSE, AND THE COUNT OF (9).

b801's close (tools/b801_close.py), the newest that ran, carried under this act's name by (R412)(2)(av): its imports, its route `scans` and
its helpers (lines_of, tagged, act_root, step_at, dispatches, kernel_backs, file_lines) taken with each replacement counted (scratch
mk_close802.py prints the count against b801's); its head, its tables, its prints reader and its page written again for this act's count of
(9), the prints reader reading the second reading of data/b802_axiom_prints.txt (the closure of the prints run) beside the first (the axioms
file, which printed none of the act's names: events (29), (31), defect (k)). b790's close (tools/b790_close.py) read as a module, its helpers
and its scan arms used unchanged in what they read, with its act-level names set to this act's at import; b790's keys tool read for its
identifiers alone. The page holds (9): the four groups, each with its commit, its run and its lines; the dispatches, each with its run, its
verdict and its sorry warnings; the six statements of [T](1) to [T](6), each with its names, file and line; [T](5) printed whole as compiled,
read from the kernel at the tag, with its function, configuration and coefficients; in one line each the abscissa of the lines and the gamma
line's strip, the strip of the constant's line, the zero sum's class of configurations and the heights of the limit; the definitions of
Family.lean the targets are stated over; the lines beside the plan's 620 and the control's 934, the dispatches beside the plan's three to five;
the tag; the files differing from v0.55; the prints, one line a name, by both readings; the sentence of (6); the order's line; the corrigendum
line; the four entries of [W]; the leads of [T](7); the clauses of (2) with their use; the list of (3)(d); the hours run to the root's
question, paused, and the root's wait apart. (10)'s defaults as used; (11) as carried; the expectations (N1) to (N5) each on its own; the root
of (13). Committed before any run.

  python -X utf8 -u tools/b802_close.py scans dry|bank
  python -X utf8 -u tools/b802_close.py closing dry|write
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
import b802_worklist as K   # noqa: E402
import b790_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b802'
NL = '\n'
OPENING = '2026-12-12T17:24:44Z'   # ### the opening row, step 1 (relay bc6557f0)
CEILING_H = 8.0                    # ### data/b802_price.txt: the ruling's 8 h, ending 2026-12-13T01:24:44Z before the root's wait
GROUP_D_BY, DELIVERY_BY = '2026-12-12T22:24:44Z', '2026-12-13T00:44:32Z'   # ### data/b802_price.txt: group (4)(d) by hour 5.00, the delivery by hour 7.33
SCANS = 'b802_close_scans'
CLOSING = 'b802_closing.txt'
HOOK_BANK = 'data/b802_hook_refusals.txt'
GATED_AT = '6cb5f3f1'
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, TAG, TAG_AT, TAG_OBJ = '58d5eef0', 'v0.56', '2979048e', '3a38ee64'
PRINTS_RUN = 49015753030
STD = {'propext', 'Classical.choice', 'Quot.sound'}
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
C.push_captures = lambda: re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', C.rd('b802_relay_push-b802-preroot_push_out.txt'))


def _sentence():
    """[T](8)'s sentence for the case the banks show, quoted from data/b802_texts.txt :10 between its quotation marks."""
    L = C.rd('b802_texts.txt').split(NL)
    m = re.search(r'The target compiles and the tag is cut: "([^"]+)"', L[9])
    return m.group(1) if m else 'NOT FOUND AT data/b802_texts.txt :10'


SENT = _sentence()
EFD = 'SIDEExplicitFormula/Schema/ZQ/EF/'

# ### (part, what, files, kernel commit, the dispatch that built it green, the dispatches that broke before it): the four groups of (4), in its order
GROUPS = (('(4)(a)', 'THE LINES, WITH THE CONTROL ON THE BUILD OF [T](6)', (EFD + 'FamLines.lean', EFD + 'FamCoeffControl.lean'), 'b05acdb9', 1, ()),
          ('(4)(b)', 'THE ZERO SUM', (EFD + 'FamZeroSum.lean',), 'a27a5f02', 2, ()),
          ('(4)(c)', 'THE FULL LINE', (EFD + 'FamFullLine.lean',), '78b29ace', 4, (3,)),
          ('(4)(d)', 'THE EXPLICIT FORMULA, THE BODY AND THE TARGET', (EFD + 'FamMain.lean',), '36f4ff4e', 6, (5,)))


def group_lines(FL, i):
    return sum(FL.get(f, 0) for f in GROUPS[i][2])


def differ_refusing():
    """the files that refuse the tag, as data/b802_files_differ.txt counts them; -1 where its count line is not read."""
    m = re.search(r'refusing the tag (\d+)', C.rd('b802_files_differ.txt')) if os.path.isfile(os.path.join(D, 'b802_files_differ.txt')) else None
    return int(m.group(1)) if m else -1


# ### the six statements of [T](1) to [T](6): (the text's key, what it says, the names that carry it, each a theorem but famFline, a def)
STATEMENTS = (('[T](1)', "THE LINES: (i) the line of the coefficients, 1/(2 pi) times the integral of H(c + it)(-Z'/Z)(c + it) = the sum of famCc(m) m^(-1/2) "
               "k(log m), for every edge E of Q and c >= E ; (ii) the gamma line, for 1 < c <= 3/2 + n ; (iii) the constant's line, for 1/2 <= c <= 3/2 + n ; "
               "(iv) the bracket, psi(1/2 + ir) + psi(1/2 - ir) - 2 log q = famBracket Q r ; with the four named steps of (i)",
               ('famZq_prime_side_line', 'famGamma_line_shift', 'famConductor_line_shift', 'famZq_bracket', 'famNeg_logDeriv_eq', 'famZq_integrand_eq_tsum',
                'famZq_per_n_line_integral', 'famZq_line_integral_swap')),
              ('[T](2)', "THE ZERO SUM: (i) for every configuration of FamConfig with famN Y t (t + 1) <= A0 log(|t| + 3), A0 >= 1, the sums of m(rho)/(1 + |gamma|^2) "
               "and of m(rho) h(gamma) converge absolutely ; (ii) along j + 6n + 7 <= R_j <= j + 6n + 8 the sums of m(rho) H(rho) over |Im rho| < R_j tend to "
               "the sum over the configuration famZeroConfig Q at the edge 3/2 + n",
               ('famZero_sum_inv_sq', 'famZero_sum_summable', 'famZq_zero_sum_limit')),
              ('[T](3)', "THE FULL LINE at c = 3/2 + n: (i) Z'/Z bounded on Re s = c >= E ; |Lambda'/Lambda(c + it)| <= A + B log(2 + |t|) ; continuity ; the "
               "integrand famFline integrable ; (ii) the fold, the right vertical less the left = i times the integral of famFline from -R to R ; the truncated "
               "integrals' limit along R_j >= j ; (iii) 1/(2 pi) times the integral of famFline = the sum of m(rho) H(rho) over the configuration, less H(0) "
               "and H(1)",
               ('famNorm_logDeriv_zqFn_line_le', 'famNorm_logDeriv_famXi_line_le', 'famContinuous_logDeriv_famXi_line', 'famFline', 'integrable_famFline',
                'famZq_verticals_eq', 'tendsto_interval_famFline', 'famZq_full_line_identity')),
              ('[T](4)', "THE EXPLICIT FORMULA: FamExplicitFormula Q (famZeroConfig Q ha hb hE) (famC Q) at every edge 3/2 + n, with the four named steps "
               "of lead (xiii): the integrand's split, the archimedean part's split and the values of H at 0 and 1",
               ('famFline_split', 'famArch_split', 'famHfn_zero_eq', 'famHfn_one_eq', 'famZq_explicitFormula')),
              ('[T](5)', "THE ACT'S ONE TARGET: (Q : BinForm) -> Q.a = 1 -> Q.b = 1 -> FamilyBody Q", ('familyBody_of_a_one_b_one',)),
              ('[T](6)', "A CONTROL: famC control m = cQ m at every m, and famC control = cQ", ('famC_control', 'famC_control_fun')))
ONE_LINE = (
    ('THE ABSCISSA OF THE LINES AND THE GAMMA LINE\'S STRIP', 'the line of the coefficients at every abscissa c >= E, E an edge of the form of the kind '
     '3/2 + n (famZq_prime_side_line, by famC_summable and famZqFn_logDeriv_of_edge) ; the gamma line moved from Re s = c to Re s = 1/2 across the strip '
     '1/2 <= Re s <= c for 1 < c <= 3/2 + n (famGamma_line_shift), where the control\'s stops at 3/2'),
    ('THE STRIP OF THE CONSTANT\'S LINE', '1/2 <= c <= 3/2 + n (famConductor_line_shift), where Chi\'s conductor_line_shift holds for 1/2 <= c <= 2'),
    ('THE ZERO SUM\'S CLASS OF CONFIGURATIONS', 'FamConfig of Family.lean, every configuration of it with the local count famN Y t (t + 1) <= A0 log(|t| + 3) '
     'for some A0 >= 1 (famZero_sum_inv_sq, famZero_sum_summable), the strip read as |Im gamma| <= E - 1/2 ; no n named'),
    ('THE HEIGHTS OF THE LIMIT', 'j + 6n + 7 <= R_j <= j + 6n + 8, the bounds of b801\'s good heights (famZq_zero_sum_limit) ; the truncated integrals along '
     'any R_j >= j (tendsto_interval_famFline) ; at the control n = 0 and the heights j + 7 to j + 8'))
FAMILY_DEFS = ('BinForm (with ha : Q.a = 1 and hb : Q.b = 1)', 'FamEdge (the edge 3/2 + n)', 'FamConfig (the zero sum\'s class ; famZeroConfig, its carrier and mult)',
               'famN (the local count)', 'famBracket (famZq_bracket)', 'famArch and famZeroSide (through FamExplicitFormula ; famArch_split)',
               'FamExplicitFormula (famZq_explicitFormula)', 'FamilyBody (the target)', 'control (the control of [T](6))')
LEADS = (('(i)', 'what names no form, used as it stands', 'CHECKED AND USED: ZQ.EF.digamma_differentiableAt (FamLines.lean :198), ZQ.EF.continuous_digamma_comp '
          '(FamMain.lean :66), ZQ.EF.line_ne_one and line_ne_zero (FamFullLine.lean :74, :96), corner_re_im (:206), Hfn_mirror (FamMain.lean :44), '
          'continuous_Hfn_line and continuous_Hfn_reflect (FamFullLine.lean :120, :122), vertical_line_shift (FamLines.lean :266), '
          'GRHWeil.integrable_mul_of_decay_log (FamFullLine.lean :120), Zeta23.digamma_conj (FamLines.lean :377) ; none written again'),
         ('(ii)', 'where the four files read the abscissa 3/2', 'CHECKED AND USED: each 3/2 <= c read E <= c with famC_summable and famZqFn_logDeriv_of_edge '
          '(FamLines.lean :164) ; c <= 3/2 read c <= 3/2 + n (:186) ; c = 3/2 read c = 3/2 + n through FamFullLine.lean ; Main.lean\'s two read at the edge'),
         ('(iii)', 'the coefficient in the line\'s proof', 'CHECKED AND USED: famCc Q m in the one term\'s integral (FamLines.lean, 26 uses), cast from famC Q '
          'as cC from cQ'),
         ('(iv)', 'the gamma line on the wider strip', 'CHECKED AND USED: famHfn_decay and famDigamma_growth in the place of norm_paperFT_le_uniform and the '
          'narrow digamma bound, the majorant under 6 (1 + |t|)^(-3/2) by log_two_add_div_le (FamLines.lean :186 to :318)'),
         ('(v)', 'the constant\'s line', 'CHECKED AND USED: famConductor_line_shift (FamLines.lean :320) by the widened decay of H, for 1/2 <= c <= 3/2 + n'),
         ('(vi)', 'the other calls of the two narrow bounds', 'CHECKED AND USED: the widened bounds at Re s = E and 1 - E (FamFullLine.lean, FamMain.lean) ; '
          'the narrow norm_Hfn_le kept at FamMain.lean :57, where it reaches'),
         ('(vii)', 'the zero sum over the family\'s class', 'CHECKED AND USED: famZero_sum_inv_sq, a new theorem beside Wide.zero_sum_inv_sq_wide, with '
          'famLocalCount, famWindow and finite_window ; the convergence at every edge with exp((E - 1/2) Lambda) (FamZeroSum.lean :36 and :92)'),
         ('(viii)', 'the limit along the heights', 'CHECKED AND USED: the monotone step and the exhaustion from j + 6n + 7 <= R_j <= j + 6n + 8 ; '
          'famCount_holds in the place of zq_count_holds (FamZeroSum.lean :161)'),
         ('(ix)', 'the full-line identity', 'CHECKED AND USED: famZq_good_heights, famXi_ne_zero_on_horizontals, famZq_rectangle_identity, '
          'famZq_horizontal_vanish and the zero sum\'s limit, each called alone (FamFullLine.lean :176), exists_famContour not called ; the fold by '
          'logDeriv_famXi_one_sub'),
         ('(x)', 'the explicit formula', 'CHECKED AND USED: the split by logDeriv_famXi on Re s = E with famZqFn_ne_zero_of_edge_le, the three parts to the '
          'gamma line, the line of the coefficients and the constant\'s line (FamMain.lean :35 to :118) ; the bracket\'s logarithm equal on unfolding'),
         ('(xi)', 'the body', 'CHECKED AND USED: famZqFn_continuation, famZeros_holds, famCount_holds, famZqFn_logDeriv_of_edge at sigma1 = E and '
          'famZq_explicitFormula at one n from exists_famEdge_nat (FamMain.lean :231) ; the guard\'s hypothesis not used, so famR_one_pos not called'),
         ('(xii)', 'the control', 'CHECKED AND USED: famC_control by Nat.strong_induction_on from famR_control and rQ_one (FamCoeffControl.lean :21)'),
         ('(xiii)', 'long proofs cut into named steps', 'CHECKED AND USED: the line of the coefficients cut into four named steps (FamLines.lean :36 to :110), the '
          'explicit formula into four (famFline_split, famArch_split, famHfn_zero_eq, famHfn_one_eq) ; no dispatch broke at its heartbeats'))
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 729f2340): amendment row 1 ; data/b802_remote_heads.txt read in the post-push suite\'s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b802-preroot in the relay, moved forward, and in the papers, cut once at 9ea1a4b6 ; push-b802-tier1e in the kernel, '
     'pushed alone at each kernel commit and then to main with the tag ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step 2: the worklist\'s W_WORDS set to (R412)\'s clauses with amendment row 1 ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat\'s makers and readers in the scratch folder (the carries of the prints, ledger, '
     'remote-heads and close tools, the readers of the names, the closure and the transcript), the runs\' artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of a main, CLEAR in each capture that '
     'pushed ; the relay\'s push refused at 18:31:44Z and 18:33:05Z for an uncommitted step row, nothing pushed (defect (g)) ; the kernel branch\'s first push '
     'refused at the tool before any ref was read (defect (f))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER\'S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST\'S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS\' COMMITS', 'USED: papers 9ea1a4b6, its step row committed before the push, pushed and read back'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at boundaries :29718, :30501 and :33035 ; BROKEN at :28896 (defect (a)) and at :31694, '
     'where no chain read and no restatement followed (defect (n))'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 729f2340), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: FamFullLine.lean mended forward at 78b29ace, FamMain.lean at 36f4ff4e ; the act module\'s row at '
     '9a9ef02a ; the prints tool at 77a92dc0 ; no pushed commit rewritten'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL\'S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT for the prints tool (differ and prints, each dry before written), the '
     'ledger tool (dry 15 of 15 before its write) and this page, dry before written ; BROKEN for the list of (3)(d), written at its first run (defect (c))'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO\'S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card\'s ritual NOT CLEAR at step zero entered as an event (events (4)) ; no letter '
     'withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED and BROKEN as (R412)(2)(aw) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the act\'s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed at 6b57501e (18:02:16Z, step 11), before component 1'),
    ('(R412)(2)(av)', 'THE TOOLS', 'USED: b801\'s kernel route with its control, dispatch tool, prints tool, ledger tool, price tool, remote-heads reader and close, '
     'each under this act\'s name and committed before its run ; the address scan\'s letter N5'),
    ('(R412)(2)(aw)', 'THE PARTS BY (2)(af)', 'USED for components 1 to 3, the relay pushed and read back at 682f25ae, 2063197c and 7ad5b45a ; BROKEN for component 4 '
     'and the tag: the read of dispatch 6 banked at b024d6c1 under component 5\'s phase and the relay not pushed again until the pre-root banks (defect (o)) ; '
     'each dispatch\'s row committed before its send ; the kernel\'s remote read before each kernel commit, push and the tag'),
    ('(R412)(2)(ax)', 'THE REPEATS, RESTATED', 'USED: restated, numbered, at step zero and after the summaries of :29718, :30501 and :33035 ; NOT after :31694 '
     '(defect (n))'),
)
DEFAULTS = (
    ('the root\'s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers\' captures', 'staged after a masked read', 'USED: the papers\' push capture read before its stage, the repository and the account by role'),
    ('the hour of (3)(b)', 'the order of (3)(c)', 'NOT USED: group (4)(d) committed at %(td)s (hour %(hd).2f), begun at 18:58Z, before %(dby)s ; the delivery '
     'begun at %(tv)s (hour %(hv).2f), before %(vby)s'),
    ('a dispatch late at that hour', 'read and printed, no tag on it', 'NOT USED: each of the seven returned and was read before the next was sent'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED at events (26), (29) and (31): the joined item not sent before (5) '
     'licensed it ; the prints of (5) not obtained in b799\'s form with the cap spent, the act going on by (5) with the closure of the same run banked beside '
     'them under its own name ; no question'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close\'s words, an event, no question', 'USED at events (4): the card\'s ritual NOT CLEAR at step zero '
     'entered as an event and carried, no question'),
    ('a definition of Family.lean carrying no target', '(4)(e), no question', 'NOT USED: every target stated over Family.lean as it stands'),
)
LEFT = (
    'To a papers act, on the author\'s word at the root: the sentence of [T](8), for The Control at Discriminant −23 by its section on the family, written '
    'from this act\'s banks ; with it the fixes of the deposit read the author approved on 12 December 2026 and the sentences beside the scores that b800\'s '
    'closing carries. The root\'s answer: %(root_next)s',
    'To the build\'s next act, on the author\'s word: T2 of the plan, the forms x² + cy² ; no group of this act stands uncompiled.',
    'To the navigator\'s seat: no definition (4)(e) names ; no name (5) names by an axiom beyond the three or sorryAx ; the prints of (5) in b799\'s form not '
    'obtained for the act\'s 27 names, the axioms file stopping at Lean\'s maxErrors before them, the closure of the same run banked beside them (defect (k)), '
    'for the navigator to say whether the prints of v0.56 are taken again ; the plan\'s price for T2 beside Tier 1\'s five acts as measured (this act: 1125 '
    'lines in five new files beside the plan\'s 620 and the control\'s 934 ; 7 dispatches beside the plan\'s three to five, two broken and mended and one the '
    'prints\' ; the build from the first kernel commit at 18:17:33Z to group (4)(d)\'s read at 19:18:34Z) ; the keys of P1b for the next edition of Paths ; '
    'the wording on Independence the author has read ; the stage count\'s wording after the author\'s read.',
    'To each paper\'s next edition: its waiting items, and for the eleven papers of (R406)\'s [L2] the place of the contribution statement.',
    'To the author\'s word: which papers and which kernels deposit, and when, each a decision of its own ([W4]) ; v0.56 deposits nothing at this act ((14)).',
    'To later Lean acts: the three acts of the plan after this one ; a later computing act for the prediction b800 did not run, by a route through the '
    'member\'s zeros ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters ; the scan\'s line on the contribution statement ; the card\'s ritual reader ; the keys '
    'tool\'s foot ; the citation readers\' four halts (data/b799_defects.txt (f)) ; and, beside (11)\'s list, the dispatch tool\'s targets for a prints run, '
    'which took the groups\' module form at this act (defect (k)).',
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
    L = ['%s -- (R412)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b802_close.py scans)' % (ACT, C.utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s' % ACT,
         '### own pass; the identifier scan by the gate`s kinds, the host`s folders by hostmask`s count, the profile`s folder by its long and short names,',
         '### and a profile path in its drive or shell form (b790`s arms, read from tools/b790_close.py unchanged). By place, line and kind alone. The',
         '### hook`s own bank (%s) is among the banks, counted as any other.' % HOOK_BANK, '', '## THE CONTROLS FIRST']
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
    rows = C.jl('b802_dispatch_rows.json')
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


def file_lines():
    out = {}
    for l in lines_of('b802_files_differ.txt'):
        m = re.match(r'^  A (\S+) -- NEW, THE ACT`S LIST ; (\d+) lines$', l)
        if m:
            out[m.group(1)] = int(m.group(2))
    return out


def prints():
    """the prints bank by its two readings: ({short name: (axioms as a sorted list, file, line)} from the second reading's rows, the closure of the
    prints run ; [short names] the first reading, the axioms file, prints ABSENT ; [short names] it prints with axioms)."""
    P, absent, first = {}, [], []
    for l in lines_of('b802_axiom_prints.txt'):
        m = re.match(r'^    SIDEExplicitFormula\.Schema\.ZQFamily\.(\S+): axioms \[([^\]]*)\], .*; read at (\S+) :(\d+) ; closure record \d+$', l)
        if m:
            P[m.group(1)] = (sorted(x.strip() for x in m.group(2).split(',') if x.strip()), m.group(3), int(m.group(4)))
            continue
        m = re.match(r'^    SIDEExplicitFormula\.Schema\.ZQFamily\.(\S+): ABSENT$', l)
        if m:
            absent.append(m.group(1))
            continue
        m = re.match(r'^    SIDEExplicitFormula\.Schema\.ZQFamily\.(\S+): axioms .*; axioms file :\d+$', l)
        if m:
            first.append(m.group(1))
    return P, absent, first


def target_whole():
    """[T](5) as compiled: the target's lines of FamMain.lean at the tag's commit, from its `theorem` to the line before the next blank line."""
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%sFamMain.lean' % (TAG_AT, EFD)], capture_output=True, text=True, encoding='utf-8')
    L = (r.stdout or '').split(NL)
    i = [k for k, l in enumerate(L) if l.startswith('theorem familyBody_of_a_one_b_one')]
    if not i:
        return ['NOT READ at %s' % TAG_AT], 0
    out = []
    for l in L[i[0]:]:
        if not l.strip():
            break
        out.append(l)
    return out, i[0] + 1


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    krm, khow, krows = kernel_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b802_remote_heads.txt')
    ev = tagged(('b802_events.txt', 'b802_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b802_defects.txt', 'b802_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    reads, sends = dispatches()
    rd = dict((r['n'], r) for r in reads)
    P, absent, first = prints()
    FL = file_lines()
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct %h', '--', 'tools/b802_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    outside = [n for n, (ax, _f, _l) in P.items() if not set(ax) <= STD]

    def ok_read(r):
        return bool(r) and r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 and str(r['build_exit']) == '0' and r['built_equal']
    green = all(ok_read(rd.get(g[4])) for g in GROUPS)
    tlines = sum(FL.values())
    rdd = rd.get(6)
    t4 = rdd['at'] if rdd else 'NOT READ'
    tb, td, tv = step_at(commit='b05acdb9'), step_at(commit='4fccfc65'), step_at(phase='component 5')
    hrs = dict(td=td, hd=C.hours(OPENING, td) if td else -1.0, dby=GROUP_D_BY, tv=tv, hv=C.hours(OPENING, tv) if tv else -1.0, vby=DELIVERY_BY)
    differ = C.rd('b802_files_differ.txt') if os.path.isfile(os.path.join(D, 'b802_files_differ.txt')) else ''
    fam_equal = 'Family.lean at %s equal to v0.55: YES' % TAG_AT in differ
    refusing = differ_refusing()
    tw, tline = target_whole()
    root_d = ('NOT USED: the root answered at %s ; read at (13)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    root_next = ('"%s", as (13) reads it' % rans) if rans else 'NOT READY at this page: the recommended option by (10), a papers act under its own ruling'
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R412)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b802_close.py closing)' % (ACT, now), '',
         '### The ruling (R412), delivered as one file, 49,011 bytes, sha256 0f1972559039298e (data/b802_ferry.txt ; its texts data/b802_texts.txt).',
         '### The opening row relay bc6557f0 at %s ; the ceiling 8 h with the root\'s wait apart, to 2026-12-13T01:24:44Z before that wait ; group (4)(d) to '
         'begin by %s ;' % (OPENING, GROUP_D_BY),
         '### the delivery to begin by %s ; this page at %s, hour %.2f of the clock, %.2f with the root\'s wait set apart.' % (DELIVERY_BY, now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root\'s question %.2f ; paused 0.00 (no pause asked) ; the root\'s wait %s, apart ; the build from the first kernel '
         'commit %s (hour %.2f) to group (4)(d)\'s read %s (hour %.2f) ; group (4)(d) committed at %s (hour %.2f) ; the delivery begun at %s (hour %.2f) ; the close '
         'begun at %s (hour %.2f), the commit that added the close tool, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
             tb, C.hours(OPENING, tb) if tb else -1.0, t4, C.hours(OPENING, t4) if rdd else -1.0, td, hrs['hd'], tv, hrs['hv'], begun, C.hours(OPENING, begun)), '',
         '## (1) b801 AT ITS WEIGHT AND THE CORRIGENDUM (data/b802_corrigendum.txt)', '  ' + C.foot('b802_corrigendum.txt'),
         '  the line (eg) entered in this act\'s corrigendum bank with the seat\'s read beside it, with corrigenda row (119) ; in no ledger of the papers ; '
         'open to the author\'s strike', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT', '  THE FOUR GROUPS:']
    for i, (part, what, files, kc, n, broke) in enumerate(GROUPS):
        r = rd.get(n)
        G.append('    %s %s: %s at %s, run %s%s ; %s ; lines %d' % (
            part, what, 'COMPILED' if ok_read(r) else 'NOT COMPILED', kc, r['run'] if r else 'NONE',
            (', at its second dispatch, dispatch %s broken before it' % ', '.join(str(b) for b in broke)) if broke else ', at its opening dispatch',
            ', '.join(f.split('/')[-1] for f in files), group_lines(FL, i)))
    G += ['  THE DISPATCHES, %d of the cap 7 (the plan three to five):' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[0] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'],
                 ('verdict %s, build exit %s, sorry warnings %d, errors %d, built ref %s, read %s' % (
                     r['verdict'], r['build_exit'], r['sorry_warnings'], len(r.get('errors') or []), 'EQUAL' if r['built_equal'] else 'NOT EQUAL', r['at']))
                 if r else 'NOT READ'))
    G += ['  THE SIX STATEMENTS OF [T](1) TO [T](6) (names, files and lines from data/b802_axiom_prints.txt, read at %s):' % TAG_AT]
    for key, what, nms in STATEMENTS:
        have = [(n, P[n]) for n in nms if n in P]
        G.append('    %s %s -- %s' % (key, 'COMPILED' if len(have) == len(nms) and green else 'NOT COMPILED', what))
        G += ['      %s: %s :%d' % (n, f, l) for n, (_ax, f, l) in have]
        G += ['      %s: NOT IN THE PRINTS BANK' % n for n in nms if n not in P]
    G += ['  [T](5) PRINTED WHOLE AS COMPILED (%sFamMain.lean :%d at %s, read by git show):' % (EFD, tline, TAG_AT)]
    G += ['    ' + l for l in tw]
    G += ['    its function famZqFn Q ha hb ; its configuration famZeroConfig Q ha hb hE at the edge 3/2 + n that exists_famEdge_nat gives ; its coefficients '
          'famC Q ; the five parts famZqFn_continuation, famZeros_holds, famCount_holds, famZqFn_logDeriv_of_edge at sigma1 = 3/2 + n, famZq_explicitFormula, '
          'all at that one n']
    G += ['  IN ONE LINE EACH, AS COMPILED:']
    G += ['    %s: %s' % x for x in ONE_LINE]
    G += ['  THE DEFINITIONS OF Family.lean THE TARGETS ARE STATED OVER, AS THEY STAND AT v0.55 (Family.lean equal at %s to v0.55: %s, data/b802_files_differ.txt): %s' % (
              TAG_AT, 'YES' if fam_equal else 'NOT READ', ' ; '.join(FAMILY_DEFS)),
          '  THE LINES: %d in five new files (%s), beside the plan\'s 620 and the control\'s 934 ; THE DISPATCHES: %d, beside the plan\'s three to five' % (
              tlines, ', '.join('%s %d' % (GROUPS[i][0], group_lines(FL, i)) for i in range(len(GROUPS))), len(sends)),
          '  THE TAG: CUT, %s at %s, its object %s, main brought from %s to it and read back, peeled equal at the clone and the remote '
          '(data/b802_SIDE-explicit-formula_push-b802-tier1e_push_out.txt, data/b802_axiom_prints.txt) ; the clone\'s own main fast-forwarded to it by the standing '
          'route before the root ; no tag moved ; cut after the second reading of the prints run and before the prints bank was written (events (29), (31))'
          % (TAG, TAG_AT, TAG_OBJ, BASE)]
    G += ['  THE FILES DIFFERING FROM v0.55: ' + ' | '.join(l.strip() for l in differ.split(NL) if l.startswith('## THE COUNT') or l.startswith('## THE VERDICT'))]
    G += ['  THE PRINTS, ONE LINE A NAME (data/b802_axiom_prints.txt, run %d at %s), %d names: THE AXIOMS FILE printed %d, absent %d (stopped at Lean\'s maxErrors '
          'before the act\'s names) ; THE CLOSURE OF THE SAME RUN read %d, outside the standard three or sorryAx by name: %s' % (
              PRINTS_RUN, TAG_AT, len(set(P) | set(absent) | set(first)), len(first), len(absent), len(P), ', '.join(outside) or 'NONE')]
    G += ['    %s: the axioms file %s ; the closure [%s]' % (n, 'PRINTED' if n in first else 'ABSENT', ', '.join(ax)) for n, (ax, _f, _l) in P.items()]
    G += ['  THE SENTENCE OF (6), BY [T](8) FOR THE CASE THE BANKS SHOW (the target compiled and the tag cut):',
          '    "%s"' % SENT,
          '  THE ORDER\'S LINE OF (7): ' + C.foot('b802_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b802_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE CORRIGENDUM LINE (eg): ENTERED, as (1) above',
          '  THE FOUR ENTRIES OF [W]: BANKED at data/b802_author_words.txt by tools/standing/append.py at 17:19:53Z, before any clause resting on one ; none struck',
          '  THE LEADS OF [T](7):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE LIST OF (3)(d): data/b802_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    hrs['root'] = root_d
    G += ['  %-48s -> %-44s %s' % (a, b, c % hrs if '%(' in c else c) for a, b, c in DEFAULTS]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote\'s main, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  SIDE-explicit-formula: remote main %s (%s) ; the act\'s commits %d ; at or under the remote %d' % (
        (krm or 'UNREAD')[:8], khow, len(krows), sum(1 for _c, s in krows if s in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN'))))
    G.append('  the gated repository: remote main %s ; the act\'s commits after %s: %d (it takes no file at this act)' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b802_events.txt and the rows after the root) ; defects %d (data/b802_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df)), '',
          '## THE NAVIGATOR\'S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- the theorem of [T](5), familyBody_of_a_one_b_one, in run %s at %s, build exit %s, sorry %s, read at %s (hour %.2f), inside the ceiling ; a test' % (
              'HOLDS' if 'familyBody_of_a_one_b_one' in P and ok_read(rdd) else 'DOES NOT HOLD',
              rdd['run'] if rdd else 'NONE', GROUPS[3][3], rdd['build_exit'] if rdd else '-', rdd['sorry_warnings'] if rdd else '-',
              t4, C.hours(OPENING, t4) if rdd else -1.0),
          '  (N2) %s -- no definition of Family.lean changed: Family.lean equal at %s to v0.55 %s ; files standing at v0.55 refusing the tag %d '
          '(data/b802_files_differ.txt) ; a test' % ('HOLDS' if fam_equal and refusing == 0 else 'DOES NOT HOLD', TAG_AT, 'YES' if fam_equal else 'NOT READ', refusing),
          '  (N3) %s -- by THE AXIOMS FILE of the prints run %d of the act\'s %d names printed, so by that reading no new theorem is printed and the expectation '
          'is VACUOUS there ; by THE CLOSURE OF THE SAME RUN %d of %d within the three, outside or sorryAx %d, the closure equal to the axioms file on every name '
          'the file printed (data/b802_axiom_prints.txt) ; a test' % (
              'HOLDS BY THE SECOND READING, VACUOUS BY THE FIRST' if P and not outside and not first else ('HOLDS' if P and not outside else 'DOES NOT HOLD'),
              len(first), len(set(P) | set(absent) | set(first)), len(P) - len(outside), len(P), len(outside)),
          '  (N4) %s -- the lines %d, %s 800 and 1700 ; the dispatches %d, %s ; a test' % (
              'HOLDS' if 800 <= tlines <= 1700 and len(sends) <= 7 else 'DOES NOT HOLD', tlines, 'between' if 800 <= tlines <= 1700 else 'NOT between',
              len(sends), 'seven or fewer (at the cap)' if len(sends) == 7 else ('seven or fewer' if len(sends) < 7 else 'MORE THAN SEVEN')),
          '  (N5) %s -- questions put to the author but the root\'s %d ; commits not at their remote: %s ; the kernel\'s commits not at its remote: %s ; the scans: %s ; '
          'the profile paths any scan counts stand in the hook\'s own bank %s alone, written by the hook, unstaged ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc else 'READ BELOW', nq,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc, HOOK_BANK), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + (x % dict(root_next=root_next) if '%(' in x else x) for x in LEFT]
    G += ['', '## THE ROOT ((13))', '  the root\'s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b802 CLOSED AS A RECORD CLOSE: GROUPS 4 OF 4 COMPILED%s ; THE TARGET familyBody_of_a_one_b_one COMPILED ; THE CONTROL COMPILED ; '
          'DISPATCHES %d, TWO BROKEN AND MENDED ; LINES %d ; THE TAG %s AT %s ; PRINTS %d BY THE CLOSURE, OUTSIDE THE THREE %d, THE AXIOMS FILE %d ; '
          'THE ORDER\'S LINE 1 ; QUESTIONS BUT THE ROOT\'S %d ; THE PAGE AT HOUR %.2f OF 8 WITH THE ROOT\'S WAIT APART.**'
          % ('' if green else ' (READ ABOVE)', len(sends), tlines, TAG, TAG_AT, len(P), len(outside), len(first), nq, run_h)]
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
