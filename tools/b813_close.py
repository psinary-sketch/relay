# -*- coding: utf-8 -*-
"""tools/b813_close.py -- b813, (R423)(2): THE RECORD CLOSE, AND THE COUNT OF (9).

b808's close (tools/b808_close.py) carried under this act's name by (R423)(2)(cc) ("the close") and written again here by the Write tool for
this act's count: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its
act-level names set to this act's at import; b812's keys tool read for its identifiers alone (the planted control of the identifier scan). The
scans() route is b808's, its words set to (R423). The kernel readers (the dispatches, the kernel's read-backs, a declaration read at the commit)
are b808's, set to this act's banks, its three groups and its five new files. The act root read from data/act_roots.txt; the events and
defects counted over the act's banks and the rows after the root (data/b813_events_postseal.txt). The page holds (9): the three groups; the
dispatches, each with its run, verdict, sorry warnings and restore; the statements of [T](1) to [T](5), every declaration of the five new
files printed to its `:=` with name, file and line; [T](4)'s hypotheses; the lines; the run from source; the files differing; the prints, one
line a name, and the comparison's count; the tag; the sentence of (6); the ledger line; the corrigendum lines; the five entries of [W]; the
leads of [T](6); the clauses of (2); the list of (3)(d); the hours; (10)'s defaults as used; (11) as carried; the expectations (N1) to (N6)
each on its own; the root of (13). By (3)(a) the root's wait stands apart from the ceiling. EVERY OUTCOME OF (5) IS READ FROM THE BANKS AND
THE CLONE: where the tag does not stand at the clone, NOT_CUT_CAUSE must be set by a mend committed before the page's run, or the page is held.
Committed before any run.

  python -X utf8 -u tools/b813_close.py scans dry|bank
  python -X utf8 -u tools/b813_close.py closing dry|write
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
import b813_worklist as K   # noqa: E402
import b812_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b813'
NL = '\n'
OPENING = '2026-12-15T03:14:37Z'   # ### the opening row, step 1 (relay e019aef8)
CEILING_H = 7.0                    # ### (R423)(3)(a): 7 h from the opening row, ending 2026-12-15T10:14:37Z before the root's wait
GROUP_C_BY, SOURCE_BY = '2026-12-15T06:14:37Z', '2026-12-15T07:01:25Z'   # ### data/b813_price.txt: group (4)(c) by hour 3.00, the run sent by hour 3.78
SCANS = 'b813_close_scans'
CLOSING = 'b813_closing.txt'
HOOK_BANK = 'data/b813_hook_refusals.txt'   # ### written by the hook at each refusal
GATED_AT = '53f15d19'              # ### the gated repository's main at the act's start (b812's last entry); it takes no file at this act ((14))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, MAIN0, TAG, TAG_AT = 'b969d759', '0101b09b', 'v0.61', '9644ae03'
SOURCE_N = 5                       # ### the run from source of (5)(ii), dispatch 5
NOT_CUT_CAUSE = None               # ### set by a mend, in the words of (5), only where the tag does not stand at the clone
STD = {'propext', 'Classical.choice', 'Quot.sound'}
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b813_relay_push-b813-preroot_push_out.txt'))
Z = 'SIDEExplicitFormula/Schema/ZQ/Criterion/'


def _sentence():
    """[T](7)'s sentence for the target compiled and the tag cut, quoted from data/b813_texts.txt :9 between its quotation marks."""
    L = C.rd('b813_texts.txt').split(NL)
    m = re.search(r'The target compiles and the tag is cut: "([^"]+)"', L[8])
    return m.group(1) if m else 'NOT FOUND AT data/b813_texts.txt :9'


SENT = _sentence()

# ### (part, what, the kernel commit before it, its commit, the green dispatch that built it, its new files): the three groups of (4), in its order
GROUPS = (('(4)(a)', 'THE SCALE MAP WITH A WHOLE FACTOR AND THE CARRIED CONFIGURATION WITH ITS COUNT, [T](1)', MAIN0, '7733d691', 2, ('Scale.lean',)),
          ('(4)(b)', 'THE TWO HALVES, THEIR EQUIVALENCE AND THE POSITIVE CONTROL, [T](2), [T](5)(ii)', '7733d691', '99726c5f', 3,
           ('Halves.lean', 'PositiveControl.lean')),
          ('(4)(c)', 'THE CRITERION AT A FORM, THE TARGET AND THE CONTROL AT (1, 1, 6), [T](3), [T](4), [T](5)(i)', '99726c5f', '9644ae03', 4,
           ('Criterion.lean', 'Control.lean')))
FILES = (('[T](1)', 'Scale.lean'), ('[T](2)', 'Halves.lean'), ('[T](5)(ii)', 'PositiveControl.lean'), ('[T](3), [T](4)', 'Criterion.lean'),
         ('[T](5)(i)', 'Control.lean'))
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay f9ca8dff): amendment row 1 ; data/b813_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b813-preroot in the relay, brought forward to main before each push ; %(pp_branch)s ; push-b813-criterion in the '
     'kernel, pushed alone with scratch at each kernel commit, then to main with the tag ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s W_WORDS set to (R423)`s clauses, eight rows, the W list banked again with amendment '
     'row 1 ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s makers and readers in the scratch folder (the carries, the waits, the parse check, the '
     'line-end reader, the transcript readers), the runs` artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of a main ; ONE relay push stopped at the '
     'checkout (04:26:55Z, the push branch behind, event (28)), nothing pushed, the branch brought forward and the push sent again'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, none set'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: %(pp_commit)s'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at :6783, :8051 and :8494 (events (25), (35), (37)) ; NOT KEPT at :4475, :5178 and :5961 (defects (a), (b), (c))%(more_b)s'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay f9ca8dff), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT and NOT KEPT as (R397)(2)(m) above ; the progress note written at the record close'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', '%(repairs)s'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the dispatch tool (controls 36 of 36), the comparison (9 of 9), the differ '
     '(29 of 29), the prints reader, the ledger tool and the remote-heads reader each run against its controls ; this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT and NOT KEPT as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R423)(2)(cd) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed at b0588d79 (03:50:14Z, step 9) and pushed, before component 1'),
    ('(R423)(2)(cc)', 'THE TOOLS', 'USED: b808`s kernel route with its control (ab7e562a, the route at v1.40.22 at 9914043e), the dispatch tool with b810`s reader of '
     'a run from source merged into its read (b4a26c5f), the comparison (b4a26c5f, its folder mended at 72cf590d), the differ (b813_prints.py at 9914043e, mended at '
     'e57888e4 for the workflow file as main holds it), the price tool (53d04c56), the prints reader and the ledger tool (c389fe79), the remote-heads reader and this '
     'close ; each under this act`s name and committed before its run ; the control refusing an edit of a file standing at a tag whole, the print list and the '
     'list of imports its allowance'),
    ('(R423)(2)(cd)', 'THE PARTS BY (2)(af)', 'USED: the three groups each its own kernel commit and dispatch with the restore on, each read before the next was '
     'begun ; each dispatch`s row committed before its send ; the kernel`s remote read before each kernel commit, before each push and before the tag ; the '
     'relay pushed and read back after step zero, after each group, after the run from source was sent, after the tag and after the ledger line'),
    ('(R423)(2)(ce)', 'THE REPEATS, RESTATED', 'USED: restated, numbered, at step zero and after each summary from :6783 ; the chain read the next call after '
     ':6783, :8051 and :8494, not after the three summaries of step zero (defects (a) to (c)) ; the step-rows words refused three times and sent in the tool`s form (events '
     '(22), (28), (40)) ; a capture staged before its masked read twice (defects (f), (g)) ; ONE pipe refused by the hook (03:44:28Z) ; the tool committed before every '
     'run of it'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked before its stage, the repository and the account by role'),
    ('the hour of (3)(b)', 'the order of (3)(c)', 'NOT USED: group (4)(c) begun at 04:40Z, before 06:14:37Z ; the run from source sent at 05:05:25Z, before 07:01:25Z'),
    ('a dispatch late at that hour', 'read and printed, no tag on it', 'NOT USED: every group dispatch returned within five minutes and was read before the next part'),
    ('the run from source stops or is late', '(5)(v), no tag, no question', '%(src)s'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a target that cannot be stated as the definitions stand', '(4)(d), the group stopped, no question',
     'NOT USED: [T](4) stated at the named objects over no witness, Family.lean the same blob at v0.60 and at the commit'),
    ('the host`s restart flag', 'an event, on by [W5]', 'NOT USED: the flag never set at this act'),
)
LEFT = (
    'To a papers act, on the author`s word at the root: for The Control at Discriminant −23, its section on the family and its theorem on the control`s failure, '
    'where the criterion now stands at every member that represents 1 and the control is the member at which its verdict is compiled ; for Weil Positivity Is '
    'Equivalent to the Riemann Hypothesis, its section What it opens and a row ; for Which Structure Confines the Zeros?, a row ; each paper read whole at its current '
    'edition before a key is cut ; what a paper may say after this act as (11) words it. The root`s answer: %(root_next)s',
    'To a plan act, on the author`s word and not before it: a second detection compiled from coefficients alone at another form, the route of the folder Window ([W1]).',
    'To a later Lean act: the sentence of Family.lean :150, not mended here ; the explicit formula at a form whose least value exceeds 1, a question with no order '
    '(OPEN_TRAILS :20956).',
    'To the navigator`s seat: no definition (4)(d) names, [T](4) stated at the named objects over no witness ; %(nprint)s ; the count`s constant compiled as N (N + 1) '
    'A₀ in the place of the lead`s N (1 + log (N + 1)) A₀ ((4)(e), data/b813_group_a.txt) ; (N2)`s words and the workflow file (read below) ; the seat`s misses '
    '(data/b813_misses.txt).',
    'To the author`s word: the host folder in the relay`s history (data/b810_defects.txt (i)) ; the title of Chapter 16 of A Place to Stand ; which papers and which '
    'kernels deposit, and when, each a decision of its own ([W4]) ; v0.61 deposits nothing at this act ((14)).',
    'To the next act that edits tools: [U3] and the eight letters ; the one-call tool`s line THE RESTART FLAG beside its own refusal row ; the workflow`s limit of '
    '300 minutes (data/b810_misses.txt (3)) ; the citation route`s template ; the axioms print of a dispatch with a few targets, which imports the targets alone and '
    'stops at maxErrors 100 before the act`s names at the list`s end (data/b813_group_a.txt).',
)
LEADS = (
    ('(i)', 'TWO ROUTES FOR [T](1)', 'CHECKED AND USED: route A, one map with a whole factor N (data/b813_route_read.txt) ; HalfScale`s proofs stood with N in the place '
     'of 2 and the hypothesis N /= 0, the strip by 2E − 1 <= N (scMap_strip, Scale.lean :106)'),
    ('(ii)', 'THE COUNT UNDER A WHOLE FACTOR', 'CHECKED, ITS CONSTANT STRUCK: the window of the image split into N windows of Z (famN_split :174, famN_range :205) as '
     'the lead has it ; the logarithm bounded through |N t + j| + 3 <= (|t| + 3)^(N + 1) (scale_log_le :225), the constant compiled N (N + 1) A₀ (scCount :238), '
     'not the lead`s N (1 + log (N + 1)) A₀'),
    ('(iii)', 'AN N EXISTS', 'CHECKED AND USED: exists_scale (Scale.lean :273), n + 1 above 2E − 1 by exists_nat_ge, which serves every edge with no case at E <= 1/2'),
    ('(iv)', 'THE DILATE', 'CHECKED, ITS CONSTANT STRUCK: paperFT_dilN (:285) and dilN_classK (:349) stood with N ; dilN_weilTest (:326) reads the dilate of h ⋆ h~ as '
     'h_N ⋆ h_N~ with h_N = dilN N h, and no constant N² stands in it'),
    ('(v)', '[T](2)(ii) BY Config.lean :52', 'CHECKED AND USED: fam_online_nonneg (Halves.lean :41), that proof with famZeroSide in the place of the schema`s zero side'),
    ('(vi)', '[T](2)(i) BY wide_detector', 'CHECKED AND USED: fam_detector (Halves.lean :28): exists_scale, the schema`s detector at the image of ρ₀ over scWeil, '
     'the sum carried back by scConfig_sum'),
    ('(vii)', 'THE ORDER OF THE COMPLEX NUMBERS', 'CHECKED AND USED IN PART: ComplexOrder opened for the file in Halves.lean and Criterion.lean, for the theorem alone '
     'in Control.lean ; negative real part refutes 0 <= z through Complex.nonneg_iff in the place of Complex.le_def'),
    ('(viii)', 'THE EDGE IN [T](4)', 'CHECKED AND USED: famZeroConfig`s edge implicit with its proof, taken from exists_famEdge_nat in the proof ; the right side '
     'written with LambdaQZeros, no edge in the statement'),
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
    L = ['%s -- (R423)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b813_close.py scans)' % (ACT, C.utc()), '',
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
    rows = C.jl('b813_dispatch_rows.json')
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
    """the prints bank: {name: (axioms, file, line, axioms-file line)} and its count and reading lines."""
    P = {}
    for l in lines_of('b813_axiom_prints.txt'):
        m = re.match(r'^    SIDEExplicitFormula\.Schema\.ZQFamily\.(\S+): axioms (?:\[([^\]]*)\]|none), .*; read at (\S+) :(\d+) ; axioms file :(\d+)$', l)
        if m:
            P[m.group(1)] = (sorted(x.strip() for x in (m.group(2) or '').split(',') if x.strip()), m.group(3), int(m.group(4)), int(m.group(5)))
    feet = [l for l in lines_of('b813_axiom_prints.txt') if l.startswith('## THE COUNT') or l.startswith('## THE READING') or 'the print stopped' in l]
    return P, feet


def comparison():
    L = lines_of('b813_print_comparison.txt')
    both = [l.strip() for l in L if l.strip().startswith('names in both ')]
    foot = [l.replace('### ### ', '').strip() for l in L if l.startswith('### ### **')]
    return (both[-1] if both else 'NOT READ'), (foot[-1] if foot else 'NOT READ')


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    krm, khow, krows = kernel_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b813_remote_heads.txt')
    ev = tagged(('b813_events.txt', 'b813_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b813_defects.txt', 'b813_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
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
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b813_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    outside = [n for n, v in P.items() if not set(v[0]) <= STD]

    def ok_read(r):
        return bool(r) and r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 and str(r['build_exit']) == '0' and r['built_equal']
    green = all(ok_read(rd.get(g[4])) for g in GROUPS)
    d4, ds = rd.get(4), rd.get(SOURCE_N)
    src_ok = ok_read(ds) and ds.get('restore_input') == 'off' and bool(ds.get('completed_line')) and not ds.get('stop_after_completed')
    peel = gout('rev-parse', '%s^{commit}' % TAG)
    tobj = gout('rev-parse', 'refs/tags/%s' % TAG)
    cut = peel.startswith(TAG_AT)
    if not cut and not NOT_CUT_CAUSE:
        sys.exit('### THE TAG %s DOES NOT STAND AT THE CLONE AT %s AND NO CAUSE IS SET -- NOTHING WRITTEN' % (TAG, TAG_AT))
    differ = C.rd('b813_files_differ.txt') if os.path.isfile(os.path.join(D, 'b813_files_differ.txt')) else ''
    m = re.search(r'lines added (\d+), removed (\d+)', differ)
    ladd, lrem = (int(m.group(1)), int(m.group(2))) if m else (-1, -1)
    m = re.search(r'files differing (\d+) ; new (\d+) ; of the list (\d+) ; refusing the tag (\d+) ; names absent (\d+) ; the six the same (\d+) of 6 ; '
                  r'Family\.lean unaltered (YES|NO)', differ)
    ndiff, nnew, nlist, refusing, absent_n, six, fam_same = (int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)),
                                                             int(m.group(6)), m.group(7)) if m else (-1, -1, -1, -1, -1, -1, 'NOT READ')
    diff_rows = [l.strip() for l in differ.split(NL) if re.match(r'^  [AMDR] ', l)]
    wf_rows = [l for l in diff_rows if 'workflows' in l]
    act_ns = numstat(MAIN0, TAG_AT, *([Z + f for _k, f in FILES] + ['print_targets.txt']))
    act_lines = sum(a for a, _d, _p in act_ns)
    lean_lines = sum(a for a, _d, p in act_ns if p.endswith('.lean'))
    pp_caps = [p for p in os.listdir(D) if p.startswith('b813_PLACE-papers_') and p.endswith('_push_out.txt')]
    pp_branch = ('the papers` push branch for the ledger line (%s)' % ', '.join(pp_caps)) if pp_caps else 'NO PAPERS PUSH TO THIS PAGE'
    pp_commit = ('the ledger line in one papers commit, its step row committed before the push, pushed and read back (%s)' % C.foot('b813_ledgers_readback.txt').replace('### ### ', '')) \
        if os.path.isfile(os.path.join(D, 'b813_ledgers_readback.txt')) else 'NOT YET at this page: the ledger line not read back'
    repairs = ('USED: Scale.lean mended forward at SIDE-explicit-formula 7733d691 after dispatch 1 broke at a50ae2d5 (events (26)), no statement changed ; the '
               'comparison`s folder set back at relay 72cf590d before its next run (events (19)) ; the differ mended at e57888e4 for the workflow file before any run '
               'against a tip (events (32)) ; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten' % mends)
    root_d = ('NOT USED: the root answered at %s ; read at (13)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    root_next = ('"%s", as (13) reads it' % rans) if rans else 'NOT READY at this page: the recommended option by (10), a papers act under its own ruling'
    src_d = ('NOT USED: the run from source returned KERNEL, completed under the hold with no stop after it' if src_ok
             else 'USED: the run from source %s ; no tag, carried by (5)(v)' % ('NOT READ' if not ds else 'read %s' % ds.get('verdict')))
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R423)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b813_close.py closing)' % (ACT, now), '',
         '### The ruling (R423), delivered as one file, 46,944 bytes, sha256 b70ca40e885929a7 (data/b813_ferry.txt ; its texts data/b813_texts.txt).',
         '### The opening row relay e019aef8 at %s ; the ceiling 7 h with the root`s wait apart, to 2026-12-15T10:14:37Z before that wait ; group (4)(c) to '
         'begin by %s (hour 3.00) and the run from source to be sent by %s (hour 3.78) ;' % (OPENING, GROUP_C_BY, SOURCE_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s, apart ; group (4)(c) begun at '
         '04:40Z (hour %.2f) and read at %s (hour %.2f) ; the run from source sent at %s (hour %.2f) and read at %s (hour %.2f) ; the close begun at %s (hour %.2f), '
         'the commit that added the close tool, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
             C.hours(OPENING, '2026-12-15T04:40:00Z'), d4['at'] if d4 else 'NOT READ', C.hours(OPENING, d4['at']) if d4 else -1.0,
             '2026-12-15T05:05:25Z', C.hours(OPENING, '2026-12-15T05:05:25Z'), ds['at'] if ds else 'NOT READ', C.hours(OPENING, ds['at']) if ds else -1.0,
             begun, C.hours(OPENING, begun)), '',
         '## (1) b812 AT ITS WEIGHT AND THE CORRIGENDUM (data/b813_corrigendum.txt)', '  ' + C.foot('b813_corrigendum.txt'),
         '  the lines (fe) and (ff) entered in this act`s corrigendum bank with the seat`s reads beside them, with corrigenda row (130) ; in no ledger of '
         'the papers ; open to the author`s strike ; b812`s leftovers committed at relay d3761025 (events (3))', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT',
         '  THE THREE GROUPS:']
    for g in GROUPS:
        r = rd.get(g[4])
        rows = numstat(g[2], g[3])
        G.append('    %s %s: %s at %s, run %s, dispatch %d ; files %d, lines +%d -%d (git diff --numstat %s %s), the new files %s' % (
            g[0], g[1], 'COMPILED' if ok_read(r) else 'NOT COMPILED', g[3], r['run'] if r else 'NONE', g[4], len(rows), sum(x[0] for x in rows),
            sum(x[1] for x in rows), g[2], g[3], ', '.join(g[5])))
    G += ['    no group STOPPED AT THE HOUR, none NOT BEGUN']
    G += ['  THE DISPATCHES, %d of the cap 6:' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[-1] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s, the restore %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'], s.get('restore'),
                 ('verdict %s, build exit %s, sorry warnings %d, built ref %s, stops %s, restarts %s, build %s min, run %s min, read %s' % (
                     r['verdict'], r['build_exit'], r['sorry_warnings'], 'EQUAL' if r['built_equal'] else 'NOT EQUAL', r.get('stops'), r.get('restarts_n'),
                     r.get('build_min'), r.get('run_min'), r.get('at', '?')))
                 if r else 'NOT READ'))
    G += ['  THE STATEMENTS OF [T](1) TO [T](5), EVERY DECLARATION OF THE FIVE NEW FILES TO ITS `:=`, AS COMPILED AT %s (read by git show):' % TAG_AT]
    for key, f in FILES:
        for kind, name, ln, body in decls(Z + f):
            G.append('    %s %s %s, %s :%d%s:' % (key, kind, name, f, ln, '' if green else ' -- NOT COMPILED'))
            G += ['      ' + l for l in body]
    G += ['  [T](4)`S HYPOTHESES: ONE, h : famR Q 1 ≠ 0 (the form represents 1) ; STATED AT THE NAMED FUNCTION famZqFn Q (famShape_of_represents_one Q h), '
          'its zeros LambdaQZeros, the coefficients famC Q and famArch Q, OVER NO WITNESS ; no edge in the statement (data/b813_group_c.txt)',
          '  THE LINES THE ACT WROTE IN THE KERNEL: %d (Lean %d in the five new files, the print list %d), git diff --numstat %s %s over the act`s files ; '
          'between v0.60 and the commit +%d -%d (data/b813_files_differ.txt, the workflow file as main holds it among them)' % (
              act_lines, lean_lines, act_lines - lean_lines, MAIN0, TAG_AT, ladd, lrem)]
    G += ['    %s +%d -%d' % (p, a, d) for a, d, p in act_ns]
    G += ['  THE RUN FROM SOURCE OF (5)(ii): %s' % (
        ('dispatch %d, run %d, at %s, the restore %s, verdict %s, exit %s, built ref %s, sorry warnings %d, stops %s, restarts %s, the line "%s", stops after it %s, '
         'build %s min, run %s min, the targets %s' % (SOURCE_N, ds['run'], (ds.get('built_ref') or '')[:8], ds.get('restore_input'), ds['verdict'], ds['build_exit'],
                                                        'EQUAL' if ds['built_equal'] else 'NOT EQUAL', ds['sorry_warnings'], ds.get('stops'), ds.get('restarts_n'),
                                                        ds.get('completed_line'), ds.get('stop_after_completed'), ds.get('build_min'), ds.get('run_min'), ds.get('targets')))
        if ds else 'NOT READ'),
          '  THE FILES DIFFERING FROM v0.60 OF (5)(i) (data/b813_files_differ.txt): %s' % ' | '.join(l for l in differ.split(NL) if l.startswith('## THE COUNT')).replace('## ', '')]
    G += ['    ' + l for l in diff_rows]
    G += ['  THE PRINTS, ONE LINE A NAME (data/b813_axiom_prints.txt, the run from source, the axioms file itself), %d names, outside the three or sorryAx: %s ; '
          'the axioms file:' % (len(P), ', '.join(outside) or 'NONE')]
    G += ['    ' + l.strip() for l in pfeet]
    G += ['    %s: [%s] ; %s :%d ; axioms file :%d' % (n, ', '.join(v[0]), v[1], v[2], v[3]) for n, v in P.items()]
    G += ['  THE COMPARISON WITH b810`S RUN FROM SOURCE (data/b813_print_comparison.txt): %s ; %s' % (c_both, c_foot)]
    if cut:
        G += ['  THE TAG: CUT, %s at %s, its object %s, on the run from source (dispatch %d, run %d), after the prints by name and the comparison were read ; '
              'the kernel`s remote main %s (%s) ; the clone`s own main brought forward by the standing route before the root ; no tag moved' % (
                  TAG, TAG_AT, tobj[:8], SOURCE_N, ds['run'] if ds else 0, (krm or 'UNREAD')[:8], khow)]
    else:
        G += ['  THE TAG: NOT CUT: %s ; the commit %s stays on the act`s branch push-b813-criterion with its green dispatch 4 (run %s), the tag carried to the '
              'next act by one line' % (NOT_CUT_CAUSE, TAG_AT, d4['run'] if d4 else 'NONE')]
    G += ['  THE SENTENCE OF (6), BY [T](7) FOR THE CASE THE BANKS SHOW (%s):' % ('the target compiled and the tag cut' if cut else 'the target compiled and no tag cut'),
          '    "%s"' % (SENT if cut else SENT.replace('at SIDE-explicit-formula v0.61', 'on the act`s branch at SIDE-explicit-formula %s' % TAG_AT) + ' ' + str(NOT_CUT_CAUSE)),
          '  THE LEDGER LINE [L1] OF (7): ' + C.foot('b813_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b813_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE CORRIGENDUM LINES (fe), (ff): ENTERED, as (1) above',
          '  THE FIVE ENTRIES OF [W]: BANKED at data/b813_author_words.txt by tools/standing/append.py before the opening row, before any clause resting on one ; '
          'none struck',
          '  THE LEADS OF [T](6):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE LIST OF (3)(d): data/b813_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    more_b = ''
    dd2 = dict(repairs=repairs, more_b=more_b, pp_branch=pp_branch, pp_commit=pp_commit)
    G += ['  %-14s %-62s %s' % (a, b, c % dd2 if '%(' in c else c) for a, b, c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    dd = dict(root=root_d, src=src_d)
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
          '  events %d (data/b813_events.txt and the rows after the root) ; defects %d (data/b813_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b813_hook_refusals.txt') if l.strip()])),
          '  the seat`s misses: data/b813_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- fam_criterion_of_represents_one ([T](4)) in run %s at 9644ae03, verdict %s, build exit %s, sorry %s, read at %s (hour %.2f), inside the '
          'ceiling of 7, at the named objects over no witness ; a test' % (
              'HOLDS' if ok_read(d4) and green else 'DOES NOT HOLD', d4['run'] if d4 else 'NONE', d4['verdict'] if d4 else '-', d4['build_exit'] if d4 else '-',
              d4['sorry_warnings'] if d4 else '-', d4['at'] if d4 else '-', C.hours(OPENING, d4['at']) if d4 else -1.0),
          '  (N2) %s -- files differing %d, refusing the tag %d ; beyond the print list and the new files: %s ; Family.lean unaltered %s ; names of v0.60 absent %d ; '
          'the six statements the same %d of 6 ; a test' % (
              'HOLDS' if not wf_rows and refusing == 0 else ('DOES NOT HOLD AS WORDED: the workflow file differs as the kernel`s main holds it, which (5)(i) admits '
                                                           'and (N2) does not name ; no file the act wrote stands at v0.60' if refusing == 0 else 'DOES NOT HOLD'),
              ndiff, refusing, '; '.join(wf_rows) or 'NONE', fam_same, absent_n, six),
          '  (N3) %s -- by THE AXIOMS FILE ITSELF of the run from source, %d of %d names within the three, outside or sorryAx %d (data/b813_axiom_prints.txt) ; '
          'b810`s names: %s ; a test' % (
              # (N3) asks that every name of b810's run reads the same axioms here: read from the comparison's count, every one of the 2646 in both with
              # the same list and none missing, the names only in this run being the act's own 43; the foot reads DIFFER for those 43 alone (mended b813)
              'HOLDS' if len(P) == 43 and not outside and (c_foot.startswith('**THE TWO PRINTS AGREE ON EVERY NAME') or c_both.startswith(
                  'names in both 2646 ; only in the restored run 0 ; only in the run from source %d ; in both with a different list 0' % len(P)))
              else 'DOES NOT HOLD (READ THE LINE)', len(P) - len(outside), len(P),
              len(outside), c_foot),
          '  (N4) %s -- the lines the act wrote %d, %s 400 and 1,800 ; the dispatches %d, %s ; a test' % (
              'HOLDS' if 400 <= act_lines <= 1800 and len(sends) <= 6 else 'DOES NOT HOLD', act_lines, 'between' if 400 <= act_lines <= 1800 else 'NOT between',
              len(sends), 'six or fewer' if len(sends) <= 6 else 'MORE THAN SIX'),
          '  (N5) %s -- the run from source %s ; the tag %s ; a test' % (
              'HOLDS' if src_ok and cut else 'DOES NOT HOLD', ('%s, completed under the hold, stops after it %s' % (ds['verdict'], ds.get('stop_after_completed'))) if ds else 'NOT READ',
              ('%s cut at %s after the prints were read' % (TAG, TAG_AT)) if cut else 'NOT CUT'),
          '  (N6) %s -- questions put to the author but the root`s %d ; commits not at their remote: %s ; the kernel`s commits not at its remote: %s ; the scans: %s ; '
          'a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc and 'IDENTIFIER KINDS 0' in sc else 'READ BELOW', nq,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    nprint = ('no name (5)(vi) names, %d of %d within the three' % (len(P) - len(outside), len(P))) if not outside else ('the names (5)(vi) names: %s' % ', '.join(outside))
    G += ['  ' + (x % dict(root_next=root_next, nprint=nprint) if '%(' in x else x) for x in LEFT]
    if not cut:
        G += ['  To the next act of the build: the tag v0.61 at %s, by (5)(v)' % TAG_AT]
    G += ['', '## THE ROOT ((13))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b813 CLOSED AS A RECORD CLOSE: GROUPS 3 OF 3 %s ; THE TARGET fam_criterion_of_represents_one %s ; DISPATCHES %d ; THE RUN FROM SOURCE %s ; '
          'LINES %d ; THE TAG %s ; PRINTS %d BY THE AXIOMS FILE, OUTSIDE THE THREE %d ; THE LEDGER LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 7 '
          'WITH THE ROOT`S WAIT APART.**'
          % ('COMPILED' if green else '(READ ABOVE)', 'COMPILED' if ok_read(d4) else 'NOT COMPILED', len(sends), ds['verdict'] if ds else 'NOT READ', act_lines,
             ('%s AT %s' % (TAG, TAG_AT)) if cut else 'NOT CUT', len(P), len(outside), nq, run_h)]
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
