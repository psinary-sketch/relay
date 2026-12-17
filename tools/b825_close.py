# -*- coding: utf-8 -*-
"""tools/b825_close.py -- b825, (R435)(2): THE RECORD CLOSE, AND THE COUNT OF (9).

b813's close (tools/b813_close.py) carried under this act's name by (R435)(2)(dm) ("the close") and written again here by the Write tool for
this act's count: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its
act-level names set to this act's at import, and C.PP set as b824's close sets it; b812's keys tool read for its identifiers alone (the planted
control of the identifier scan), as b813's close read it. The scans() route is b813's, its words set to (R435). The kernel readers (the
dispatches, the kernel's read-backs, a declaration read at the commit) are b813's, set to this act's banks, its two groups and its three new
files; the prints' line read by the full name the carried prints tool writes. The act root read from data/act_roots.txt; the events and
defects counted over the act's banks and the rows after the root (data/b825_events_postseal.txt). The page holds (9): the two groups; the
dispatches, each with its run, verdict, sorry warnings and restore; the statements of [T](1) and [T](2), every declaration of the three new
files printed to its `:=` with name, file and line; each value of [T](1)(a) and (b) with the navigator's, from the group (a) bank; [T](2)'s
hypotheses, its route and its grade, from the group (b) bank; the census with its count, its columns, its unplaced rows, its files not reached
and the seat's price; the lines; the run from source; the files differing; the prints, one line a name, and the comparison's count; the tag;
the sentence of (6); the ledger line; the corrigendum line; the entries of [W]; the leads of [T](5); the clauses of (2); the list of (3)(d);
the hours; (10)'s defaults as used; (11) as carried; the expectations (N1) to (N6) each on its own; the root of (13). By (3)(a) the root's
wait stands apart from the ceiling. EVERY OUTCOME OF (5) IS READ FROM THE BANKS AND THE CLONE: where the tag does not stand at the clone,
NOT_CUT_CAUSE must be set by a mend committed before the page's run, or the page is held. Committed before any run.

  python -X utf8 -u tools/b825_close.py scans dry|bank
  python -X utf8 -u tools/b825_close.py closing dry|write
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
import b825_worklist as K   # noqa: E402
import b812_keys as KT      # noqa: E402  (its identifiers alone, for the planted control, as b813's close read it)
import b790_close as C      # noqa: E402

ACT = 'b825'
NL = '\n'
OPENING = '2026-12-17T03:24:39Z'   # ### the opening row, step 1 (relay 285066e8)
CEILING_H = 7.29                   # ### (R435)(3)(a), data/b825_price.txt: the 7 hours taken to 7.29 by the seat's table, ending 10:42:03Z before the root's wait
CENSUS_BY, SOURCE_BY = '2026-12-17T06:24:39Z', '2026-12-17T07:21:39Z'   # ### data/b825_price.txt: the census begun by hour 3.00, the run sent by hour 3.95
CENSUS_AT = '2026-12-17T04:59:40Z'  # ### the census tool committed, the census begun (relay e8f9db27, step 18)
GROUP_B_AT = '2026-12-17T04:48:00Z'  # ### group (b) begun (data/b825_group_b.txt :5)
SOURCE_SENT = '2026-12-17T05:44:30Z'  # ### dispatch 6 sent (relay a7eab025, step 30)
SCANS = 'b825_close_scans'
CLOSING = 'b825_closing.txt'
HOOK_BANK = 'data/b825_hook_refusals.txt'   # ### written by the hook at each refusal
GATED_AT = '2dd3b097'              # ### the gated repository's main at the act's start; it takes no file at this act ((14))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, MAIN0, TAG, TAG_AT, PREV_TAG = '9644ae03', '9644ae03', 'v0.62', 'ec8ac850', 'v0.61'
SOURCE_N = 6                       # ### the run from source of (5)(ii), dispatch 6
NOT_CUT_CAUSE = None               # ### set by a mend, in the words of (5), only where the tag does not stand at the clone
STD = {'propext', 'Classical.choice', 'Quot.sound'}
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b825_relay_push-b825-preroot_push_out.txt'))
C.QKEYS = {ROOT_HEADER: []}
Z = 'SIDEExplicitFormula/Schema/Field23/'


def _sentence():
    """[T](6)'s sentence for both groups compiled and the tag cut, its two quoted parts from data/b825_texts.txt :8, the grade of [T](2) set
    between them in the closing's words."""
    L = C.rd('b825_texts.txt').split(NL)
    m = re.search(r'Both groups compile and the tag is cut: "([^"]+)" with the grade of \[T\]\(2\) in the closing.s words; "([^"]+)"', L[7])
    return (m.group(1) + ', at the grade DERIVES, on membership of the test class alone; ' + m.group(2)) if m else 'NOT FOUND AT data/b825_texts.txt :8'


SENT = _sentence()

# ### (part, what, the kernel commit before it, its commit, the green dispatch that built it, its new files): the two built groups of (4), in its order
GROUPS = (('(4)(a)', 'THE CLASS CHARACTER`S COEFFICIENTS psiA, THEIR VALUES, BOTH SIGNS OF lc psiA, MULTIPLICATIVE AT 2 AND 3 WHERE THE CONTROL IS NOT, [T](1), [T](4)(i)',
           MAIN0, 'edbf5140', 1, ('ClassChar.lean',)),
          ('(4)(b)', 'THE FIELD`S ARITHMETIC SIDE IN THE FAMILY`S FORM, ITS COROLLARY AND THE ONE-SIGN STATEMENT, [T](2), [T](4)(ii)', 'edbf5140', 'ec8ac850', 5,
           ('Duplication.lean', 'FamSide.lean')))
FILES = (('[T](1)', 'ClassChar.lean'), ('[T](2)', 'Duplication.lean'), ('[T](2)', 'FamSide.lean'))
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay ee6adac4): amendment row 1 ; data/b825_remote_heads.txt read in the post-push suite`s place, '
     'SIDE-explicit-formula among the repositories ; the mirror`s rule takes this exception'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b825-preroot in the relay, brought forward to main before each push ; %(pp_branch)s ; push-b825-field in the '
     'kernel, pushed alone with scratch at each kernel commit, %(kmain)s ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s W_WORDS set to (R435)`s clauses, the W list banked with amendment row 1 ; no '
     'amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s makers and readers in the scratch folder (the carries, the census join, the transcript '
     'readers), the runs` artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of a main ; it refused the relay`s push of 12:46:47Z for a pushed line of the defects bank rewritten at 01c1b3f7, nothing pushed, the bank set back and defect (e) appended (events (48), defects (e))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, none set'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: %(pp_commit)s'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at :72529, :73395, :74040, :74875 and :77765 (events (42)) ; NOT KEPT at :75787 (two reads before it) and :76877 '
     '(defects (c), (d))%(more_b)s'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay ee6adac4), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT and NOT KEPT as (R397)(2)(m) above ; the progress note written at the record close'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper put to the gate ; the gated repository takes no file ((14))'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', '%(repairs)s'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the dispatch tool (controls 34 of 34), the route`s control, the census tool '
     '(5 of 5), the differ (33 of 33), the prints reader, the comparison, the ledger tool and the remote-heads reader (9 of 9) each run against its controls ; '
     'this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT and NOT KEPT as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R435)(2)(dn) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed at 1091af26 (04:13:11Z, step zero`s last row) and pushed, before component 1'),
    ('(R435)(2)(dm)', 'THE TOOLS', 'USED: b813`s kernel route with its control (152cb7a8, the route at v1.40.23 at a1a0f23c), the dispatch tool with b810`s reader of '
     'a run from source in its read (6a53728b), the differ (b825_prints.py at a1a0f23c), the price tool (cf1b741a, mended at fa4442d6), the prints reader and '
     'the comparison (8a77447a), the ledger tool (29df6a9d), the remote-heads reader (f0b0e941) and this close ; each under this act`s name and committed '
     'before its run ; the census by one new tool (e8f9db27, mended at 6bebe66c), the column of each row the seat`s ; the control refusing an edit of a file '
     'standing at a tag whole, the print list and the list of imports its allowance'),
    ('(R435)(2)(dn)', 'THE PARTS BY (2)(af)', 'USED: the two built groups each its own kernel commit and dispatches with the restore on, each read before the next was '
     'sent ; each dispatch`s row committed before its send ; the kernel`s remote read before each kernel commit, before each push and before the tag ; the census '
     'worked while dispatches were out ; the relay pushed and read back after step zero, after group (a), after the census, %(dn_more)s'),
    ('(R435)(2)(do)', 'THE REPEATS, RESTATED', 'USED: restated, numbered, at step zero and after each summary ; the chain read the next call at five of seven '
     'boundaries (defects (c), (d)) ; the step-rows words refused twice and sent in the tool`s form (events (27), (48)) ; a pushed line rewritten, '
     'appended new lines to pushed banks repeated in kind (defects (e)) ; one pipe, one redirect, one read above 200 '
     'and one PowerShell pipe refused by the hook (events (9), (12), (17), (25)) ; the tool committed before every run of it'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked before its stage, the repository and the account by role'),
    ('the hour of (3)(b)', 'the order of (3)(c)', 'NOT USED: the census begun at 04:59:40Z, before 06:24:39Z ; the run from source sent at 05:44:30Z, before 07:21:39Z'),
    ('a dispatch late at that hour', 'read and printed, no tag on it', 'NOT USED: every group dispatch returned and was read before the next was sent'),
    ('the run from source stops or is late', '(5)(v), no tag, no question', '%(src)s'),
    ('one group does not compile', '(5)(vii), no tag, carried', 'NOT USED: both built groups compiled'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event at this act after step zero ; '
     'the card`s ritual NOT CLEAR at the summary of 03:18:10Z entered by it (events (7))'),
    ('a target that cannot be stated as the definitions stand', '(4)(d), the group stopped, no question',
     'NOT USED: [T](1) and [T](2) stated over the definitions as they stand at v0.61, no file standing at v0.61 edited but the print list'),
    ('the duplication formula not reached', '[T](2) on the named premise, no question', 'NOT USED: route B, proved from Mathlib`s Gamma duplication'),
    ('the host`s restart flag', 'an event, on by [W5]', 'NOT USED: the flag never set at this act'),
)
LEFT = (
    'To the author`s ruling, from the census ([T](3), [W1]): whether the criterion at L(s, psi) is built, before the deposit or after it ; the census banked whole, '
    '%(census)s ; the seat`s price three to five acts and 2,500 to 4,500 lines, the upper figure the one to plan on ; two inputs the kernel does not hold, the real '
    'axis beyond 1 and the point s = 1 (data/b825_census.txt :362).',
    'To a papers act, on the author`s word at the root: for Which Structure Confines the Zeros?, its sentence that the field and the control share their '
    'archimedean terms and differ in the prime weights, with a row ; for A Place to Stand and the paper on the Alpöge archive, the comparison of the control with '
    'the zeta function of its own field ; each paper read whole at its current edition before a key is cut ; what a paper may say after this act as (11) words it, '
    'with the grade DERIVES for [T](2). The root`s answer: %(root_next)s',
    'To the author: what [T](1) shows beside the centre`s sentence on multiplicativity, not rewritten by this act ([W1], (11)) ; a multiplicative sequence, psiA, '
    'compiled with logarithmic-derivative coefficients of both signs.',
    'To a later Lean act: what b813`s closing leaves to each (the sentence of Family.lean :150 ; the explicit formula at a form whose least value exceeds 1) ; the '
    'optional check of [T](1), lc psiA = 0 at the non-prime-powers from 2 to 30, NOT MET (data/b825_group_a.txt).',
    'To the navigator`s seat: no definition (4)(d) names ; %(nprint)s ; a value of [T](1) that differs: NONE (data/b825_group_a.txt, 11 of 11 and 12 of 12 SAME) ; '
    'the seat`s misses (data/b825_misses.txt).',
    'To the author`s word: each deposit, a decision of its own ([W4]) ; v0.62 deposits nothing at this act ((14)) ; the hits of b824`s scan in seven other kernels` '
    'trees, none in this one (data/b824_checks.txt :206) ; the path of a host in the relay`s history.',
    'To the next act that edits tools: what b824`s closing leaves to it ; the axioms print of a dispatch with a few targets, which stops at maxErrors 100 before '
    'the act`s names at the list`s end (data/b825_group_a.txt, data/b825_group_b.txt), met again at this act.',
)
LEADS = (
    ('(i)', 'THE COUNTS OF THE SECOND FORM', 'CHECKED AND USED: bound213 from 8(2x² + xy + 3y²) = (4x + y)² + 23y² (ClassChar.lean :49), the pairs as the lead '
     'gives them, each the Finset the proof reads (data/b825_group_a.txt)'),
    ('(ii)', 'THE VALUES OF lc psiA', 'CHECKED AND USED: the recursion at 2, 3, 4, 6 and 8, each value SAME (lc_psiA_values, ClassChar.lean :198)'),
    ('(iii)', 'THE PARITY OF chi23', 'CHECKED AND USED: quadraticChar_neg_one with ZMod.chi4_nat_three_mod_four (FamSide.lean :48), after dispatch 4 broke on the '
     'name without its namespace'),
    ('(iv)', 'THE DUPLICATION FORMULA, THREE ROUTES', 'route A CHECKED AND STRUCK: Mathlib at the pin states no digamma duplication (data/b825_route_read.txt) ; '
     'route B CHECKED AND USED: digamma_add_digamma_add_half (Duplication.lean :59) from Complex.Gamma_mul_Gamma_add_half by the logarithmic derivative ; route C '
     'NOT MET ; the log terms CHECKED AND USED (log_brackets_23, :149)'),
    ('(v)', 'ONE INTEGRAL', 'CHECKED AND USED: each integrand integrable by GRHWeil.integrable_mul_of_decay_log with the digamma bound on the strip '
     '(integrable_paperFT_mul_digamma_re, FamSide.lean :110), the pattern of FamMain.famArch_split'),
    ('(vi)', 'ONE SERIES', 'CHECKED AND USED: each prime sum summable by GRHWeil.summable_mul_log_of_bounded_support ; chi23 real and k even (prime_sum_23, '
     'FamSide.lean :207)'),
    ('(vii)', 'THE ORDER OF THE COMPLEX NUMBERS', 'CHECKED AND USED: ComplexOrder opened in FamSide.lean`s head as scoped, for c23_nonneg'),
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
    L = ['%s -- (R435)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b825_close.py scans)' % (ACT, C.utc()), '',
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
    rows = C.jl('b825_dispatch_rows.json')
    return [r for r in rows if r.get('kind') == 'read' or (r.get('verdict') and r.get('kind') != 'dispatch')], [r for r in rows if r.get('kind') == 'dispatch']


def kernel_backs():
    steps = C.jl('%s_steps.json' % ACT)['rows']
    kc = [r['commit'] for r in steps if r['repo'] == 'SIDE-explicit-formula']
    rm, how = C.remote_main(EF)
    rows = []
    for c in kc:
        rc = subprocess.run(['git', '-C', EF, 'merge-base', '--is-ancestor', c, rm], capture_output=True).returncode if rm else 1
        rows.append((c, 'AT THE REMOTE MAIN' if c == rm else ('AN ANCESTOR OF THE REMOTE MAIN' if rc == 0 else 'NOT AT THE REMOTE')))
    return rm, how, rows


def gout(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return (r.stdout or '').strip() if r.returncode == 0 else ''


def numstat(a, b, *paths):
    out = C.gout(EF, 'diff', '--numstat', a, b, *(('--',) + paths if paths else ()))
    return [(int(x[0]), int(x[1]), x[2]) for x in (l.split('\t') for l in out.split(NL) if l.strip()) if x[0].isdigit()]


def show(path, at=None):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (at or TAG_AT, path)], capture_output=True, text=True, encoding='utf-8')
    return (r.stdout or '').replace('\r', '').split(NL)


DECL_RX = re.compile(r'^(?:noncomputable |private |protected )*(def|theorem|structure|abbrev) ([^\s:({\[]+)')


def decls(path):
    """every declaration of the file at the commit: (kind, name, its first line's number, its lines to the one holding `:=` or ending
    `where`, cut there)."""
    L = show(path)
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
    """the prints bank: {name: (axioms, file, line, axioms-file line)} and its count and reading lines, by the full name the carried tool writes."""
    P = {}
    for l in lines_of('b825_axiom_prints.txt'):
        m = re.match(r'^    (SIDEExplicitFormula\.\S+): axioms (?:\[([^\]]*)\]|none), .*; read at (\S+) :(\d+) ; axioms file :(\d+)$', l)
        if m:
            P[m.group(1)] = (sorted(x.strip() for x in (m.group(2) or '').split(',') if x.strip()), m.group(3), int(m.group(4)), int(m.group(5)))
    feet = [l for l in lines_of('b825_axiom_prints.txt') if l.startswith('## THE COUNT') or l.startswith('## THE READING') or 'the print stopped' in l]
    return P, feet


def comparison():
    L = lines_of('b825_print_comparison.txt')
    both = [l.strip() for l in L if l.strip().startswith('names in both ')]
    foot = [l.replace('### ### ', '').strip() for l in L if l.startswith('### ### **')]
    return (both[-1] if both else 'NOT READ'), (foot[-1] if foot else 'NOT READ')


def census():
    """the census bank's foot, its (B) THROUGH C figure and its price line."""
    t = C.rd('b825_census.txt') if os.path.isfile(os.path.join(D, 'b825_census.txt')) else ''
    m = re.search(r'THE CENSUS: ROWS (\d+) ; LINES (\d+) ; \(A\) (\d+) ; \(B\) (\d+) ; \(C\) (\d+) ; \(D\) (\d+) ; UNPLACED (\d+) ; FILES NOT REACHED (\d+) ; STRAY (\d+)', t)
    f = tuple(int(x) for x in m.groups()) if m else None
    m = re.search(r'\(B\) THROUGH C rows (\d+), lines (\d+)', t)
    bc = (int(m.group(1)), int(m.group(2))) if m else None
    m = re.search(r'\(C\) rows (\d+), lines', t)
    crows = int(m.group(1)) if m else -1
    return f, bc, crows


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    krm, khow, krows = kernel_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b825_remote_heads.txt')
    ev = tagged(('b825_events.txt', 'b825_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b825_defects.txt', 'b825_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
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
    c_both, c_foot = comparison()
    cs, bc, crows = census()
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b825_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    outside = [n for n, v in P.items() if not set(v[0]) <= STD]

    def ok_read(r):
        return bool(r) and r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 and str(r['build_exit']) == '0' and r['built_equal']
    green = all(ok_read(rd.get(g[4])) for g in GROUPS)
    d5, ds = rd.get(5), rd.get(SOURCE_N)
    src_ok = ok_read(ds) and ds.get('restore_input') == 'off' and bool(ds.get('completed_line')) and not ds.get('stop_after_completed')
    peel = gout('rev-parse', '%s^{commit}' % TAG)
    tobj = gout('rev-parse', 'refs/tags/%s' % TAG)
    prev_peel = gout('rev-parse', '%s^{commit}' % PREV_TAG)
    cut = peel.startswith(TAG_AT)
    if not cut and not NOT_CUT_CAUSE:
        sys.exit('### THE TAG %s DOES NOT STAND AT THE CLONE AT %s AND NO CAUSE IS SET -- NOTHING WRITTEN' % (TAG, TAG_AT))
    differ = C.rd('b825_files_differ.txt') if os.path.isfile(os.path.join(D, 'b825_files_differ.txt')) else ''
    m = re.search(r'lines added (\d+), removed (\d+)', differ)
    ladd, lrem = (int(m.group(1)), int(m.group(2))) if m else (-1, -1)
    m = re.search(r'files differing (\d+) ; new (\d+) ; of the list (\d+) ; refusing the tag (\d+) ; names absent (\d+) ; the six the same (\d+) of 6 ; '
                  r'Family\.lean unaltered (YES|NO)', differ)
    ndiff, nnew, nlist, refusing, absent_n, six, fam_same = (int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)),
                                                             int(m.group(6)), m.group(7)) if m else (-1, -1, -1, -1, -1, -1, 'NOT READ')
    diff_rows = [l.strip() for l in differ.split(NL) if re.match(r'^  [AMDR] ', l)]
    beyond = [l for l in diff_rows if not (l.startswith('A ') and Z in l) and 'print_targets.txt' not in l]
    act_ns = numstat(MAIN0, TAG_AT, *([Z + f for _k, f in FILES] + ['print_targets.txt']))
    act_lines = sum(a for a, _d, _p in act_ns)
    lean_lines = sum(a for a, _d, p in act_ns if p.endswith('.lean'))
    ga, gb = C.foot('b825_group_a.txt'), C.foot('b825_group_b.txt')
    vals_same = '11 OF 11 SAME' in ga and '12 OF 12 SAME' in ga
    derives = 'THE GRADE DERIVES, ON classK ALONE' in gb
    pp_caps = [p for p in os.listdir(D) if p.startswith('b825_PLACE-papers_') and p.endswith('_push_out.txt')]
    pp_branch = ('the papers` push branch for the ledger line (%s)' % ', '.join(pp_caps)) if pp_caps else 'NO PAPERS PUSH TO THIS PAGE'
    pp_commit = ('the ledger line in one papers commit, its step row committed before the push, pushed and read back (%s)' % C.foot('b825_ledgers_readback.txt').replace('### ### ', '')) \
        if os.path.isfile(os.path.join(D, 'b825_ledgers_readback.txt')) else 'NOT YET at this page: the ledger line not read back'
    kmain = ('then to main with the tag by push_gated`s main form' if cut else 'not to main, no tag cut')
    dn_more = ('after group (b), after the run from source was sent, after the tag and after the ledger line' if cut else
               'after group (b) and after the run from source was sent')
    repairs = ('USED: group (b) mended forward three times on the act`s branch, at a905a443, 1c33d4b7 and ec8ac850, after dispatches 2 to 4 broke (events (30), '
               '(34), (36)), no statement of [T](2) changed ; the price tool mended at fa4442d6 before its next run (events (15)) ; the census tool mended at 6bebe66c '
               'before its next run (events (38)) ; the ledger tool`s two wording lines mended by the Edit tool before its commit, and its header at 97bda36d before its '
               'write (events (47)) ; the prints tool at 59ee4bb3 and the comparison at a68c90ab, each before its next run (events (44), (45)) ; events (31) corrected '
               'forward by defects (d) ; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten ; NOT KEPT at 01c1b3f7, '
               'a pushed line of the defects bank reworded in place, refused at the push, set back to its pushed bytes and named by defects (e)' % mends)
    root_d = ('NOT USED: the root answered at %s ; read at (13)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    root_next = ('"%s", as (13) reads it' % rans) if rans else 'NOT READY at this page: the recommended option by (10), a papers act under its own ruling'
    src_d = ('NOT USED: the run from source returned KERNEL, completed under the hold with no stop after it' if src_ok
             else 'USED: the run from source %s ; no tag, carried by (5)(v)' % ('NOT READ' if not ds else 'read %s' % ds.get('verdict')))
    cen_s = ('rows %d, lines %d, (A) %d, (B) %d, (C) %d in %d rows, (D) %d, unplaced %d, files not reached %d, stray %d' % (
        cs[0], cs[1], cs[2], cs[3], cs[4], crows, cs[5], cs[6], cs[7], cs[8])) if cs else 'NOT READ'
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R435)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b825_close.py closing)' % (ACT, now), '',
         '### The ruling (R435), delivered as one file, 53,733 bytes, sha256 0e594bd250a2e84f (data/b825_ferry.txt ; its texts data/b825_texts.txt).',
         '### The opening row relay 285066e8 at %s ; the ceiling 7 h taken to %.2f by the seat`s table with the root`s wait apart, to 2026-12-17T10:42:03Z '
         'before that wait ; the census to begin by %s (hour 3.00) and the run from source to be sent by %s (hour 3.95) ;' % (OPENING, CEILING_H, CENSUS_BY, SOURCE_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s, apart ; group (4)(b) begun at '
         '04:48Z (hour %.2f) and read at %s (hour %.2f) ; the census begun at 04:59:40Z (hour %.2f) ; the run from source sent at %s (hour %.2f) and read at %s '
         '(hour %.2f) ; the close begun at %s (hour %.2f), the commit that added the close tool, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
             C.hours(OPENING, GROUP_B_AT), d5['at'] if d5 else 'NOT READ', C.hours(OPENING, d5['at']) if d5 else -1.0, C.hours(OPENING, CENSUS_AT),
             SOURCE_SENT, C.hours(OPENING, SOURCE_SENT), ds['at'] if ds else 'NOT READ', C.hours(OPENING, ds['at']) if ds else -1.0,
             begun, C.hours(OPENING, begun)), '',
         '## (1) b824 AT ITS WEIGHT AND THE CORRIGENDUM (data/b825_corrigendum.txt)', '  ' + C.foot('b825_corrigendum.txt'),
         '  the line (gd) entered in this act`s corrigendum bank with the seat`s read beside it, with corrigenda row (142) ; in no ledger of the papers ; open to '
         'the author`s strike ; b824`s leftovers committed at relay e2127bd3 and 761c654e (events (3)) ; b824`s checks: NO HIT in this kernel`s tree at v0.61, so '
         '(5)(viii) owes no line beside the tag', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT',
         '  THE TWO BUILT GROUPS:']
    for g in GROUPS:
        r = rd.get(g[4])
        rows = numstat(g[2], g[3])
        G.append('    %s %s: %s at %s, run %s, dispatch %d ; files %d, lines +%d -%d (git diff --numstat %s %s), the new files %s' % (
            g[0], g[1], 'COMPILED' if ok_read(r) else 'NOT COMPILED', g[3], r['run'] if r else 'NONE', g[4], len(rows), sum(x[0] for x in rows),
            sum(x[1] for x in rows), g[2], g[3], ', '.join(g[5])))
    G += ['    no group STOPPED AT THE HOUR, none NOT BEGUN']
    G += ['  THE DISPATCHES, %d of the cap 8:' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[-1] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s, the restore %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'], s.get('restore'),
                 ('verdict %s, build exit %s, sorry warnings %d, built ref %s, stops %s, restarts %s, build %s min, run %s min, read %s' % (
                     r['verdict'], r['build_exit'], r['sorry_warnings'], 'EQUAL' if r['built_equal'] else 'NOT EQUAL', r.get('stops'), r.get('restarts_n'),
                     r.get('build_min'), r.get('run_min'), r.get('at', '?')))
                 if r else 'NOT READ'))
    G += ['  THE STATEMENTS OF [T](1) AND [T](2), EVERY DECLARATION OF THE THREE NEW FILES TO ITS `:=`, AS COMPILED AT %s (read by git show):' % TAG_AT]
    for key, f in FILES:
        for kind, name, ln, body in decls(Z + f):
            G.append('    %s %s %s, %s :%d%s:' % (key, kind, name, f, ln, '' if green else ' -- NOT COMPILED'))
            G += ['      ' + l for l in body]
    G += ['  THE VALUES OF [T](1)(a) AND (b), EACH WITH THE NAVIGATOR`S (data/b825_group_a.txt): ' + ga.replace('### ### ', ''),
          '    psiA 1 = 1, 2 = −1, 3 = −1, 4 = 0, 6 = 1, 8 = 1: each SAME ; lc psiA 2 = −log 2, 3 = −log 3, 4 = −log 2, 8 = 2 log 2, 6 = 0: each SAME ; the second '
          'form`s counts 0, 2, 2, 2, 2, 2 and the control`s 2, 0, 0, 2, 4, 4 at 1, 2, 3, 4, 6, 8: each SAME',
          '  [T](2): ' + gb.replace('### ### ', ''),
          '    THE HYPOTHESES IT BINDS: hk : classK k, membership of the test class, alone, at field23_rhs_fam, field23_minus_control, prime_sum_23 and '
          'field23_rhs_archTermQ ; the archimedean step arch_sum_23 takes less, ContDiff ℝ 2 k and HasCompactSupport k ; THE ROUTE B ; THE GRADE DERIVES, no premise',
          '  THE CENSUS OF [T](3) (data/b825_census.txt and .json): %s ; (B) THROUGH C %s ; the seat`s price THREE TO FIVE ACTS, 2,500 TO 4,500 LINES ; '
          'the three sentences: (1) a zero at 0 or 1 NOT KNOWN AT THE KERNEL, NO CLASSICALLY ; (2) the strip`s edge NO, NOT BY THE SAME PROOF AS COMPILED ; '
          '(3) the recursion`s start YES, OF THE LEADING COEFFICIENT' % (cen_s, ('rows %d, lines %d, entered (B) with their callee named' % bc) if bc else 'NOT READ'),
          '  THE LINES THE ACT WROTE IN THE KERNEL: %d (Lean %d in the three new files, the print list %d), git diff --numstat %s %s over the act`s files ; '
          'between v0.61 and the commit +%d -%d (data/b825_files_differ.txt)' % (act_lines, lean_lines, act_lines - lean_lines, MAIN0, TAG_AT, ladd, lrem)]
    G += ['    %s +%d -%d' % (p, a, d) for a, d, p in act_ns]
    G += ['  THE RUN FROM SOURCE OF (5)(ii): %s' % (
        ('dispatch %d, run %d, at %s, the restore %s, verdict %s, exit %s, built ref %s, sorry warnings %d, stops %s, restarts %s, the line "%s", stops after it %s, '
         'build %s min, run %s min, the targets %s' % (SOURCE_N, ds['run'], (ds.get('built_ref') or '')[:8], ds.get('restore_input'), ds['verdict'], ds['build_exit'],
                                                        'EQUAL' if ds['built_equal'] else 'NOT EQUAL', ds['sorry_warnings'], ds.get('stops'), ds.get('restarts_n'),
                                                        ds.get('completed_line'), ds.get('stop_after_completed'), ds.get('build_min'), ds.get('run_min'), ds.get('targets')))
        if ds else 'NOT READ'),
          '  THE FILES DIFFERING FROM v0.61 OF (5)(i) (data/b825_files_differ.txt): %s' % ' | '.join(l for l in differ.split(NL) if l.startswith('## THE COUNT')).replace('## ', '')]
    G += ['    ' + l for l in diff_rows]
    G += ['  THE PRINTS, ONE LINE A NAME (data/b825_axiom_prints.txt, the run from source, the axioms file itself), %d names, outside the three or sorryAx: %s ; '
          'the axioms file:' % (len(P), ', '.join(outside) or 'NONE')]
    G += ['    ' + l.strip() for l in pfeet]
    G += ['    %s: [%s] ; %s :%d ; axioms file :%d' % (n, ', '.join(v[0]), v[1], v[2], v[3]) for n, v in P.items()]
    G += ['  THE COMPARISON WITH b813`S RUN FROM SOURCE (data/b825_print_comparison.txt): %s ; %s' % (c_both, c_foot)]
    if cut:
        G += ['  THE TAG: CUT, %s at %s, its object %s, on the run from source (dispatch %d, run %d), after the prints by name and the comparison were read ; '
              'the kernel`s remote main %s (%s) ; the clone`s own main brought forward by the standing route before the root ; %s unmoved at %s ; no tag moved' % (
                  TAG, TAG_AT, tobj[:8], SOURCE_N, ds['run'] if ds else 0, (krm or 'UNREAD')[:8], khow, PREV_TAG, prev_peel[:8])]
    else:
        G += ['  THE TAG: NOT CUT: %s ; the commit %s stays on the act`s branch push-b825-field with its green dispatch 5 (run %s), the tag carried to the '
              'next act by one line' % (NOT_CUT_CAUSE, TAG_AT, d5['run'] if d5 else 'NONE')]
    G += ['  THE SENTENCE OF (6), BY [T](6) FOR THE CASE THE BANKS SHOW (%s):' % ('both groups compiled and the tag cut' if cut else 'both groups compiled and no tag cut'),
          '    "%s"' % (SENT if cut else SENT.replace('At SIDE-explicit-formula v0.62', 'On the act`s branch at SIDE-explicit-formula %s' % TAG_AT) + ' ' + str(NOT_CUT_CAUSE)),
          '    the census named with its count: %s' % cen_s,
          '  THE LEDGER LINE OF (7): ' + C.foot('b825_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b825_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE CORRIGENDUM LINE (gd): ENTERED, as (1) above',
          '  THE SIX ENTRIES OF [W]: BANKED at data/b825_author_words.txt by tools/standing/append.py at 03:24:18Z, in the opening row, before any clause resting '
          'on one ; none struck',
          '  THE LEADS OF [T](5):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE LIST OF (3)(d): data/b825_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    more_b = ''
    dd2 = dict(repairs=repairs, more_b=more_b, pp_branch=pp_branch, pp_commit=pp_commit, kmain=kmain, dn_more=dn_more)
    G += ['  %-14s %-62s %s' % (a, b, c % dd2 if '%(' in c else c) for a, b, c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    dd = dict(root=root_d, src=src_d)
    G += ['  %-56s -> %-44s %s' % (a, b, c % dd if '%(' in c else c) for a, b, c in DEFAULTS]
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
          '  events %d (data/b825_events.txt and the rows after the root) ; defects %d (data/b825_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b825_hook_refusals.txt') if l.strip()])),
          '  the seat`s misses: data/b825_misses.txt',
          '  the stems: the scans (12:44:39Z) read data/b825_defects.txt in its reworded form, stems 0 ; set back to its pushed bytes after them, '
          'the bank holds one banned stem at :17, in defect (c)`s last sentence as pushed at f9dd588f (defects (e)), named here by its place and not printed', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN']
    half = cs[1] / 2.0 if cs else 0
    ab = (cs[2] + cs[3]) if cs else -1
    ab_c = (ab - bc[1]) if cs and bc else -1
    G += ['  (N1) %s -- each value of [T](1)(a) and (b) as the navigator gives it, the count of (9) SAME at each: %s ; a control on seen data' % (
              'HOLDS' if vals_same and ok_read(rd.get(1)) else 'DOES NOT HOLD (READ THE LINE)', ga.replace('### ### ', '')),
          '  (N2) %s -- [T](2) at the grade DERIVES, route B, the duplication formula proved from the Gamma function`s, membership of the test class its one '
          'hypothesis on k (the archimedean step on less) ; group (b) %s ; a test' % (
              'HOLDS' if derives and ok_read(d5) else 'DOES NOT HOLD (READ THE LINE)', 'COMPILED' if ok_read(d5) else 'NOT COMPILED'),
          '  (N3) %s -- (A) and (B) together %d of %d lines, more than half (%.1f) %s ; column (C) %s ; read with the rows marked B THROUGH C as (C): (A) and (B) '
          '%d of %d, %s ; registered before its data ; a test' % (
              'HOLDS' if cs and ab > half and cs[4] > 0 else 'DOES NOT HOLD', ab, cs[1] if cs else -1, half, 'YES' if ab > half else 'NO',
              ('NOT EMPTY, %d rows and %d lines' % (crows, cs[4])) if cs and cs[4] > 0 else 'EMPTY', ab_c, cs[1] if cs else -1,
              'still more than half' if ab_c > half else 'NOT more than half'),
          '  (N4) %s -- files differing %d, refusing the tag %d, beyond the print list and the new files: %s ; by THE AXIOMS FILE ITSELF %d of %d new names within '
          'the three, outside or sorryAx %d ; b813`s names: %s ; a test' % (
              'HOLDS' if refusing == 0 and not beyond and P and not outside and (c_foot.startswith('**THE TWO PRINTS AGREE ON EVERY NAME') or
                                                                                    ' ; in both with a different list 0' in c_both) else 'DOES NOT HOLD (READ THE LINE)',
              ndiff, refusing, '; '.join(beyond) or 'NONE', len(P) - len(outside), len(P), len(outside), c_both),
          '  (N5) %s -- the run from source %s ; the tag %s ; a test' % (
              'HOLDS' if src_ok and cut else 'DOES NOT HOLD', ('%s, completed under the hold, stops after it %s' % (ds['verdict'], ds.get('stop_after_completed'))) if ds else 'NOT READ',
              ('%s cut at %s after the prints were read' % (TAG, TAG_AT)) if cut else 'NOT CUT'),
          '  (N6) %s -- questions put to the author but the root`s %d ; commits not at their remote: %s ; the kernel`s commits not at its remote: %s ; the scans: %s ; '
          'a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc and 'IDENTIFIER KINDS 0' in sc else 'READ BELOW', nq,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    nprint = ('no name (5)(vi) names, %d of %d within the three' % (len(P) - len(outside), len(P))) if not outside else ('the names (5)(vi) names: %s' % ', '.join(outside))
    G += ['  ' + (x % dict(root_next=root_next, nprint=nprint, census=cen_s) if '%(' in x else x) for x in LEFT]
    if not cut:
        G += ['  To the next act of the build: the tag v0.62 at %s, by (5)(v)' % TAG_AT]
    G += ['', '## THE ROOT ((13))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b825 CLOSED AS A RECORD CLOSE: GROUPS 2 OF 2 %s ; [T](2) field23_rhs_fam %s AT THE GRADE DERIVES ; THE CENSUS %s ; DISPATCHES %d ; THE RUN FROM '
          'SOURCE %s ; LINES %d ; THE TAG %s ; PRINTS %d BY THE AXIOMS FILE, OUTSIDE THE THREE %d ; THE LEDGER LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT '
          'HOUR %.2f OF %.2f WITH THE ROOT`S WAIT APART.**'
          % ('COMPILED' if green else '(READ ABOVE)', 'COMPILED' if ok_read(d5) else 'NOT COMPILED', ('%d ROWS WHOLE' % cs[0]) if cs and cs[7] == 0 else 'NOT WHOLE',
             len(sends), ds['verdict'] if ds else 'NOT READ', act_lines, ('%s AT %s' % (TAG, TAG_AT)) if cut else 'NOT CUT', len(P), len(outside), nq, run_h, CEILING_H)]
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
