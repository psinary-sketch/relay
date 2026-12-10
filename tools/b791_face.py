# -*- coding: utf-8 -*-
"""b791_face.py -- THE ACT'S FACE, COMPOSED: b785's sealed face (lines above its lock block) read unedited, the last face any act wrote
(tools/b791_worklist.py B711_FACE; b786 to b790 closed by record closes and composed none), the standing paragraphs between b785's blocks
carried by the act shift, the act's own blocks from tools/b791_face_blocks.txt, the field of pre-face commits read from the logs
((R338)(2)(iv)(a)), and the (W) row of the standing composer: the files the ruling's clauses order written, read from the ruling, added to the
list where it does not cover them (b731's (R341)(2)(i)). The carried paragraphs are found by b785's own blocks' first and last lines in b785's
face, no line number kept. Writes data/b791_registration_<DATE>.txt alone, and only before the lock: it refuses when the face already carries
a lock block. Derived from tools/b785_face.py by scratch face791.py before any run (data/b791_events.txt, the row of its commit): its OLD,
MAP, PAT, LOGS and FIXES; the refusals' two acts, b791 against b790, each kind above b790's count named by its event rows; the summaries
reader; the defects reader taking a row with no FOR THE MEASURE sentence, (R401) ordering no measure; the block file's fills (the cadence's
kind in three places, the defects line computed from the defects bank, Component 4's rest); and the arms declared before the lock (DECLARED,
DECLARED_LINES, NEWLY) from the probes (data/b791_probe_<part>.txt). Each of KIND_HEAD, KIND_PARTS, KIND_SHORT, C4_REST, DECLARED,
DECLARED_LINES and NEWLY stands None until set from its read, and the face is refused while one does. b785's own sets stand in
tools/b785_face.py, read by nothing here.
### (R401) as amended (data/b791_amendments.json row 1): the (W) row and N5's write clause regenerated from the ruling by
### tools/standing/amend.py over the act's amendment rows, the regeneration printed into the face's (W) section before the lock.
### The face is written whole to a scratch name beside it and moved over the face only after the write returns (no zero-byte husk on an error).
### Composed after the act's last commit before the gate and before the gate's add (tools/standing/fold/checks.tpl nothing_ahead_ok reads every
### commit to the lock declared on the face by hash but the gate's step commits).
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
from standing import faceform as FF   # noqa: E402,F401
from standing.faceform import PRE_FACE_TITLE   # noqa: E402
from standing import amend as AM   # noqa: E402
import b791_worklist as K   # noqa: E402
ACT, PREV = 'b791', 'b790'
OLD, NEW = os.path.join(D, 'b785_registration_2026-12-07.txt'), os.path.join(D, 'b791_registration_%s.txt' % K.DATE)   # ### b791: b785's sealed face by its own date, the last face an act wrote (b786 to b790 composed none)
OLD_BLOCKS, BLOCKS = os.path.join(T, 'b785_face_blocks.txt'), os.path.join(T, 'b791_face_blocks.txt')
FERRY = os.path.join(D, 'b791_ferry.txt')
ORDER = ('HEAD', 'ZERO', 'A', 'B_TOOLS', 'B_LAST', 'C', 'D', 'NEEDLES', 'G2', 'G2_RUN', 'W', 'Z')
KEEP = ('keiper-b725', 'c2-b725', 'detect-b729', 'zq-b730', 'scratch-b724', 'rebuild-b721', 'b732_phase2_frontdoors')
# ### b785 (the Write tool, before any run): the shift of b775's face to b785 (b775 -> b785, b774 -> b784, b776 -> b786, R385 -> R395), one
# ### pass of one alternation so that no name is shifted twice; b776 to b784 wrote no face, so the carried paragraphs' sentences that name
# ### b774's objects are read against b784's banks in the dry and set by FIXES where b784 has no such object
MAP = {'b785_registration_2026-12-07': 'b791_registration_%s' % K.DATE, 'b783': 'b785', 'b784': 'b790', 'b785': 'b791', 'b786': 'b792',
       '(R395)': '(R401)', 'R395': 'R401'}
PAT = re.compile('|'.join(re.escape(x) for x in KEEP + ('b785_registration_2026-12-07', '(R395)', 'R395', 'b783', 'b784', 'b785', 'b786')))
# ### b791 (scratch face791.py, before any run): the commits before the act's own as (R401)'s SCOPE READ gives them, relay 238d7e6d (b790's
# ### closing step row, at its remote) and PLACE-papers 46868c9c (b790's last papers commit, at its remote), the worklist's PRE_RELAY and
# ### PRE_PP: the pre-face commits after them
LOGS = ((ROOT, K.PRE_RELAY), (K.PP, K.PRE_PP))
W_ANCHOR = '### No Zeta23 or vendored byte;'
# ### b791: the sentences of b785's face carried between its blocks, read against b791 in the dry and set where (R401), its amendment row,
# ### the cadence or the standing route reads otherwise; set before the face's first write
# ### b791, before the lock (the Edit tool, 2026-12-10, after the gate's first run read NOT CLEAR): the carried sentences read against
# ### b791 whole (scratch carried791.py, 107 lines, read 00:2xZ; defect (u)), each set below where b791's banks, its amendment row, the
# ### cadence or the probes read otherwise; each found once in the composed text or the tool refuses
FIXES = (
    ('IN THE TEN PARTS THE CADENCE RUNS AT THIS ACT`S KIND, PAPER BY [K29] (R202)(3), standing-a1, standing-a2, standing-c, standing-b1, standing-b2a TO standing-b2d, standing-b3 AND THE ACT PART',
     'IN THE SIX PARTS THE CADENCE RUNS AT THIS ACT`S KIND, LEAN AND NO PAPER BY [K27] (R202)(3), standing-a1, standing-a2, standing-c, standing-b1, standing-b3 AND THE ACT PART, standing-b2a TO standing-b2d NOT RUN'),
    ('on the author`s answer of 2026-12-06T03:14:11Z to the question of data/b791_put_1.json (data/b791_amendments.json row 1)',
     'by (R396)(2)(a) as (R401)(2) carries it, entered straight after the opening row (data/b791_amendments.json row 1)'),
    ('carried from b775`s face, the last face an act wrote, b776 to b790 having composed none, b775`s own arms\n### over b775`s banks not carried but by name',
     'carried from b785`s face, the last face an act wrote, b786 to b790 having composed none, b785`s own arms\n### over b785`s banks not carried but by name'),
    ('against b775`s figures, the last banked, b776 to b790 having banked none (data/b791_events.txt (117))',
     'against b783`s figures, the last banked, b790 having banked none (data/b791_probe_standing-c.txt :14)'),
    ('b790 having run no pre-run; data/b791_events.txt (131))',
     'b790 having run no pre-run; the probe of standing-a2 :34, its longest phase 363 s over 10 parts)'),
    ('tools/standing/ at v1.40.7 (allow.py', 'tools/standing/ at v1.40.10 (allow.py'),
    ('at this act`s kind, PAPER by [K29], standing-b2a to standing-b2d, the first half`s four quarters, run at the pre-run and banked for standing-b3 (`tools/standing/cadence.py show b791`; the probe of standing-b3 :18: the first half, b624 to b658, 35 acts AGREE as the four quarters banked it),',
     'at this act`s kind, LEAN AND NO PAPER by [K27], standing-b2a to standing-b2d, the first half`s four quarters, not run at the pre-run and banked NOT RUN IN THE MODE (`tools/standing/cadence.py show b791`; the probe of standing-b3 :18: the first half, b624 to b658, not recomputed at this act`s kind),'),
    ('no arm in standing-a1 or in standing-b2a to standing-b2d, standing-b2a to standing-b2d run at the pre-run at this act`s kind by [K29],',
     'no arm in standing-a1 or in standing-b2a to standing-b2d, standing-b2a to standing-b2d not run at the pre-run at this act`s kind by [K27],'),
    ('(AMENDMENT ROW 1, ON THE AUTHOR`S ANSWER OF 2026-12-06T03:14:11Z; data/b791_amendments.json ROW 1;',
     '(AMENDMENT ROW 1, (R396)(2)(a) AS (R401)(2) CARRIES IT; data/b791_amendments.json ROW 1;'),
)   # ### b791: the one sentence of b791's own blocks read otherwise, "the act`s nine generator rows" (GENS holds eight), set in the block file
# ### b791 (scratch face791.py, before any run of this tool): the cadence's show of 20:4xZ: THE KIND LEAN AND NO PAPER by [K27], the (W)
# ### list naming a kernel's files (1 pattern) and no path under day1/, phase1.5/, phase2/ or internal/ of PLACE-papers; at the pre-run
# ### standing-a1, standing-a2, standing-c, standing-b1, standing-b3 and the act part RUN, standing-b2a to standing-b2d NOT RUN; in the
# ### previous act's mode standing-a1, standing-a2 and the act part RUN and the seven others not, that pass moved to the deposit act by
# ### amendment row 1
KIND_HEAD = ('LEAN AND NO PAPER by [K27], the (W) list naming a kernel`s files (2 patterns, the cadence`s show of 23:2xZ on this face`s block file) and no path under day1/, phase1.5/, phase2/ or '
             'internal/ of PLACE-papers, so at the pre-run standing-a1, standing-a2, standing-c, standing-b1, standing-b3 and the act part run '
             'and standing-b2a to standing-b2d, the act-root chain`s four quarters, not, and in the previous act`s mode standing-a1, standing-a2 '
             'and the act part run and the seven others not, not a sitting, that pass moved to the deposit act by amendment row 1')
KIND_PARTS = ('standing-a1, standing-a2, standing-c, standing-b1, standing-b3 and the act part, six of ten, standing-b2a to standing-b2d not '
              'run by [K27]')
KIND_SHORT = 'LEAN AND NO PAPER by [K27]'
# ### b791: Component 4's commits from the probes' first mend to this face's tool, each with its step row and its events row; set before the
# ### first run
C4_REST = ('relay e8d5891b -- this face`s block file and tool, the refusals` events (39) to (41) and defects (p), (q) (21:56:57Z); the probes '
           'of standing-c, standing-b1, standing-b3 and the act part, each moved by the harness at its limit and read at its notification '
           '(events (42)); relay a81d4645 -- the act module mended as defect (r), eight arms set to b791`s banks, three worklist constants named '
           'LEFT EMPTY by their clauses (23:13:31Z); the four chain quarters banked NOT RUN IN THE MODE; step [1], the four standing figures, '
           'CORRESPONDENCE 0 ; README 0 ; PARTNERS 0 ; PINS 0 (23:20:47Z); relay fa8be6ca -- their bank and the touch read`s rows (15), (17) and '
           '(22) read again before the lock (23:21:31Z); the act part and standing-a2 probed again, the act part failing b785`s thirteen and '
           'standing-a2 the arms named below (events (43)); and each commit after it to this face`s writing -- this constant set, the step '
           'rows -- each in the field above and on its step row (data/b791_steps.json) with its events row.')
# ### b791 (the Edit tool, 23:5xZ, from b791's probes and prelock.compare('b791', 'b785'), read only): the arms failing at the probes on
# ### real state, each with its reason, b785's declared list carried where its reason stands at b791, and G-RULE-SUITE-PART-CALLS (defect
# ### (s)); NEWLY the eleven newly failing against b785's pre-run lists, the last pre-run an act banked, b786 to b790 closing by their
# ### record closes with none
DECLARED = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN', 'G-PUSHOUT-COMMITTED', 'G-LISTINGS-BEFORE-CLAUSES', 'G-ACT-CURRENT',
            'G-PP-SCOPE', 'G-ROWGEN-STEPZERO', 'G-PRIOR-CLOSED-PUSHED', 'G-RULE-CLOSING-DRY', 'G-RESEARCH-REPRODUCES', 'G-ACTROOT-VERIFY',
            'G-RULE-SUITE-PART-CALLS')
DECLARED_LINES = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; data/b791_probe_standing-a1.txt :24); its predicate asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction; this act reads each new statement`s axioms from the prints at its tag (data/b791_axiom_prints.txt: 31 names, each within [propext, Classical.choice, Quot.sound]), a bank the tool does not read; tools/axiom_claim.py outside (W), carried as b774, b775, b783 and b785 declared it (tools/b785_face.py).",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut and wants a quotation-search bank for each; it reads \"acts with more cut banks than searches [757, 774, 783, 785]\" (the probe of standing-a2), the four b785 declared; this act writes no cut bank and no paper ((R401)(14)); neither the pattern nor a pushed bank is changed.",
    "### `G-NO-SORRY-MAIN` reads 23 kernels, pairs unequal 0, sorry in code 15 (data/b791_probe_standing-a1.txt :21, :23), each a file of SIDE-explicit-formula`s SIDEExplicitFormula/C2Field/ folder, the fifteen b773 to b785 declared on their faces. This act moved SIDE-explicit-formula`s main by fast-forward to a0202fa4, its new file Family.lean built with no sorry (data/b791_dispatch_rows.json, run 48385931807), and wrote no file of the C2Field folder, so the count stands at 15.",
    "### `G-PUSHOUT-COMMITTED` wants b790`s closing push capture, data/b790_relay_push-b790-closing_push_out.txt, as the step-zero commit`s one file; b790 wrote its closing push into its pre-root capture, data/b790_relay_push-b790-preroot_push_out.txt, and that capture rides in a29db215, the commit of b790`s two leftovers before this act`s opening row, beside b790`s address-scan bank, so the arm fails at the probe and at the pre-run, as b774, b775, b783 and b785 declared it; no pushed commit is rewritten ((R401)(14)), the arm named as found and not loosened.",
    "### `G-LISTINGS-BEFORE-CLAUSES` wants the `--merged` listing in the capture before the act`s opening row and the step-zero bank naming it; b791 lists no branch by --merged before its opening row, and data/b791_stepzero.txt carries its deletes row (:13, NONE NAMED, NONE MADE, the deletes of (2)(t) after the citation check) and no listing row, so the arm fails (the act part`s probe), as b773 to b785 did; the step-zero bank is not given a listing row after the fact.",
    "### `G-ACT-CURRENT` wants data/act_current.json committed alone at step zero; b791`s opening row 3837a53c carries seventeen files, data/act_current.json with the files laid beside it so that no tool of the act ran before its first commit, as b773 to b785`s opening rows did, so the arm fails (the act part`s probe) and at the pre-run, as b783 and b785 declared it; the opening row is not rewritten and no push is forced ((R401)(14)).",
    "### `G-PP-SCOPE` wants the papers` changed files on main since the pre-act head 46868c9c within the act`s list, FINDINGS.md among them; the changed files read OPEN_TRAILS.md alone, 1 within the allowed 5 (the probe of standing-a2), and FINDINGS.md takes the entry at the record, after the pre-run, so the arm fails at the probe and at the pre-run, as b783 and b785 declared it; it reads true at the closing`s pre-push suite, after the entry.",
    "### `G-ROWGEN-STEPZERO` wants the rowgen route`s step-zero bank, data/b791_rowgen_stepzero.txt; the route was not run at b791`s step zero, as at b776 to b790, and no clause of (R401) orders it; the act`s ledger write was made at 6d765113, so the route is not run after its step to pass the arm, and the arm fails (the act part`s probe), as at b785`s pre-run.",
    "### `G-PRIOR-CLOSED-PUSHED` wants b790`s trail record on OPEN_TRAILS in the form every head takes, \"### b790 -- lane two\", and b790`s root in the chain; b790 closed at relay 14218a99 with its root 97af5aa3 chained from 77a9bcdf (data/act_roots.txt, its last line), and OPEN_TRAILS holds no trail head of b776 to b790, the last b775`s, so the arm reads the record as it stands and fails (the probe of standing-a2), as at b783`s and b785`s pre-runs; no trail head is written for an earlier act at this act.",
    "### `G-RULE-CLOSING-DRY` reads the gate banks from b675 and wants each act`s closing dry-run step CLEAN; it reads 116, failing 13, b776 to b782, b784 and b786 to b790, each closing by its record close with no closing dry-run step (the probe of standing-a2 :34), this act`s not yet required, its gate at step [5]; the thirteen acts` pushed banks are not rewritten.",
    "### `G-RESEARCH-REPRODUCES` wants tools/research/reproduce.py`s full run banked this act, one row per instrument I-41 to I-108; (R401)(14) reads \"Nothing is computed at a zero and no registration is made\", the hold b785 read in (R395)(15), and the run reproduces sixty-eight research instruments, so it is not run at this act and no bank of it stands, the arm failing (the probe of standing-a2); the hold is read as written, no instrument run by another route and the arm not loosened (NOT SCORABLE by the order).",
    "### `G-ACTROOT-VERIFY` wants the acts recomputed at commit equal to tools/act_close.py act_figures` range; data/act_roots.txt holds no b770 row (b770 entered by route (ii)), and this act`s root is a close step after the pre-run: the acts read b659 to b769 and b771 to b790, each AGREE, the boundary`s two lines equal, b791`s read None, and the first half b624 to b658 not recomputed at this act`s kind by [K27] (data/b791_probe_standing-b3.txt :15-:18), so the arm fails at the probe, as b774 to b785 declared it for b770; data/act_roots.txt is not rewritten.",
    "### `G-RULE-SUITE-PART-CALLS` reads every suite part and combine call of the act and wants each its own message; it reads 18 calls, carrying more than one NONE, one message shared, 2026-12-09T23:15:01.224Z (the probe of standing-a2): the seat sent the probes of standing-b2b, standing-b2c and standing-b2d, each NOT RUN IN THE MODE at this act`s kind and writing its banks from the cadence alone, as three calls of one message (data/b791_defects.txt (s)); the transcript is not rewritten and the arm is not loosened, so it fails at the pre-run and at the closing`s pre-push suite, named here as found.",
    "### The four figure arms and `G-SISTER-PINS` pass at this act`s probe of standing-c (data/b791_probe_standing-c.txt, 5 of 5): CORRESPONDENCE 0, README 0, PARTNERS 0, PINS 0 at this act`s step [1] (data/b791_standing_figures.txt), against b790`s none banked.",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank for the next corrigendum, not a letter ((R374)(5) [K10], standing).",
)
NEWLY = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD', 'G-LOCKGATE-EIGHT', 'G-ROOTDRY-READY',
         'G-RULE-SCORES-BEFORE-SEAL', 'G-RULE-SUITE-PART-CALLS', 'G-SEAL-VERIFIES', 'G-SEALED-AFTER-COMPONENTS', 'G-WRITELIST-MIRROR-STATE')

def shift(s):
    return PAT.sub(lambda m: MAP.get(m.group(0), m.group(0)), s)


def blocks(path):
    out, cur = {}, None
    for l in open(path, encoding='utf-8').read().split('\n'):
        m = re.match(r'^@@@ (\S+)$', l)
        if m:
            cur = m.group(1)
            out[cur] = []
        elif cur:
            out[cur].append(l)
    return {k: '\n'.join(v).rstrip('\n') for k, v in out.items()}


def carried(o, old):
    """the paragraphs of b775's face standing between its blocks: gap[k], the lines after block k up to the next; the lines found by each
    block's own last and first lines, each read once."""
    gaps = {}
    i = 0
    for n, k in enumerate(ORDER):
        ls = old[k].split('\n')
        first = next(l for l in ls if l and '@@' not in l)
        last = ls[-1]
        a = o.index(first, i)
        b = o.index(last, a)
        if n:
            gaps[ORDER[n - 1]] = o[i:a]
        i = b + 1
    return gaps


WORDS = ('no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen',
         'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty', 'twenty-one', 'twenty-two', 'twenty-three', 'twenty-four',
         'twenty-five', 'twenty-six', 'twenty-seven', 'twenty-eight', 'twenty-nine', 'thirty', 'thirty-one', 'thirty-two', 'thirty-three',
         'thirty-four', 'thirty-five', 'thirty-six', 'thirty-seven', 'thirty-eight', 'thirty-nine', 'forty', 'forty-one', 'forty-two',
         'forty-three', 'forty-four', 'forty-five', 'forty-six', 'forty-seven', 'forty-eight', 'forty-nine', 'fifty', 'fifty-one',
         'fifty-two', 'fifty-three', 'fifty-four', 'fifty-five', 'fifty-six', 'fifty-seven', 'fifty-eight', 'fifty-nine', 'sixty')
WORDS = WORDS + tuple(t_ + ('-' + u_ if u_ else '') for t_ in ('sixty', 'seventy', 'eighty', 'ninety') for u_ in ('',) + WORDS[1:10])[1:]


def _refusal_rows(act):
    """the hook's refusals bank of an act, one row a line ("<time> | <KIND> | <tool> | ..."), as (line number, time, kind); () where absent."""
    p = os.path.join(D, '%s_hook_refusals.txt' % act)
    if not os.path.exists(p):
        return ()
    out = []
    for n, l in enumerate(open(p, encoding='utf-8').read().split('\n'), 1):
        f = [x.strip() for x in l.split(' | ')]
        if len(f) >= 2 and re.match(r'^\d{4}-\d\d-\d\dT[\d:]+Z$', f[0]) and re.match(r'^[A-Z]+$', f[1]):
            out.append((n, f[0], f[1]))
    return tuple(out)


def _kinds(rows):
    k = {}
    for _n, _t, kind in rows:
        k[kind] = k.get(kind, 0) + 1
    return k


# ### [U3]: each refusal kind above b784's count (data/b784_hook_refusals.txt: READ 1, LIMIT 1), the rows of data/b785_events.txt that enter
# ### it. b785 (the Edit tool, 2026-12-08, before any run, the two banks read by their rows' time and kind alone): REDIR 2 (16:17:25Z,
# ### 16:57:22Z; events (16), (34)), PLAINGIT 1 (16:50:59Z; events (31)), PIPE 2 (17:04:36Z, 00:57:15Z; events (36), (92)), WLIST 1
# ### (00:06:48Z; events (90)); LIMIT 1 (20:20:07Z) not above b784's 1
# ### b791 (the Edit tool, 21:57Z, before any run, the bank read by its rows' time and kind alone): PIPE 4 (events (20), (30), (39), the
# ### 18:48:16Z row entered by defect (e)), REDIR 2 (events (35), the 18:28:08Z row by defect (d)), WLIST 2 (events (41)), PLAINGIT 1
# ### (events (26)), READ 1 (defect (c))
ABOVE_EVENTS = {'PIPE': ('20', '30', '39'), 'PLAINGIT': ('26',), 'REDIR': ('35',), 'WLIST': ('41',)}

def refusals():
    """from the bank (no count kept by hand): the hook's refusals before this lock counted by kind, against b784's bank, and the kinds above
    b784's count, each entered by events rows by [U3] (data/b754_rules.txt (12)). Returns (n, kinds, sentence). Each row read by its time and
    kind alone; no other field of a row is printed."""
    own, prev = _refusal_rows(ACT), _refusal_rows(PREV)
    ko, kp = _kinds(own), _kinds(prev)
    kinds = ', '.join('%s %d' % (k, ko[k]) for k in sorted(ko)) or 'NONE'
    pk = ', '.join('%s %d' % (k, kp[k]) for k in sorted(kp)) or 'none'
    if not own:
        return '0', 'NONE', ('The hook refused nothing before this lock (data/%s_hook_refusals.txt absent), so by [U3] no kind stands above '
                             '%s`s count (data/%s_hook_refusals.txt: %s).' % (ACT, PREV, PREV, pk))
    rows = '; '.join('%s :%d %s' % (kind, n, t[11:]) for n, t, kind in own)
    above_k = [k for k in sorted(ko) if ko[k] > kp.get(k, 0)]
    ev_t = open(os.path.join(D, '%s_events.txt' % ACT), encoding='utf-8').read().replace(chr(13), '')
    bodies = dict((m.group(1), m.group(2)) for m in EVENT_ROW.finditer(ev_t))
    for k in above_k:
        es = ABOVE_EVENTS.get(k) or ()
        if not es or any(k not in bodies.get(e, '') or 'REFUS' not in bodies.get(e, '').upper() for e in es):
            sys.exit('REFUSED: the kind %s stands above %s`s count (%d against %d) with no event row of data/%s_events.txt naming it '
                     '(ABOVE_EVENTS %r) -- NOTHING WRITTEN' % (k, PREV, ko[k], kp.get(k, 0), ACT, es))
    above = ', '.join('%s %d against %d (events %s)' % (k, ko[k], kp.get(k, 0), ', '.join('(%s)' % e for e in ABOVE_EVENTS[k]))
                      for k in above_k)
    s = ('The hook refused %d call%s before this lock, each before it ran (data/%s_hook_refusals.txt: %s), counted by kind %s against %s`s '
         'bank`s %s; by [U3] each kind above %s`s count is entered by events of data/%s_events.txt and takes no letter: %s.'
         % (len(own), '' if len(own) == 1 else 's', ACT, rows, kinds, PREV, pk, PREV, ACT, above or 'none above it'))
    return str(len(own)), kinds, s


# ### an events row of one actor or of several ("THE SEAT'S AND THE HOST'S")
EVENT_ROW = re.compile(r"(?ms)^    \((\d+)\) THE [A-Z']+(?:(?:,| AND) THE [A-Z']+)* \[[^\]]*\]: (.*?)(?=^    \(\d+\) |^\S|\Z)")
BODY_COUNTS = {}
# ### b785: a row whose head names a summary another row counts: events (13), THE RESTATEMENT AFTER THE SUMMARY OF 23:06:51Z, LATE, the
# ### summary that events (9) counts; set apart, the row it restates named
SKIP_ROWS = {}

def summaries():
    """from the events bank: the act's summaries of the session, the rows of any actor or actors whose head names a SUMMARY or SUMMARIES. A
    row's head is read across its lines, from its tag to the first full stop after which most letters of the next thirty characters are
    small (the body's opening among them); each row counted for each summary its head names (a head naming "<WORD> SUMMARIES" by its number
    word; a row of BODY_COUNTS by the boundaries its body lists; otherwise one, and one more for each " AND A " in the clause naming it); a
    row of SKIP_ROWS not counted, the row it restates counting its summary. The count read against the chain read's boundaries after the
    delivery's first word (:12595) by hand before the face is composed: 21 at events (106), :12642 to :26307 (the chain read of 06:00:17Z);
    31 at events (133), :12642 to :33633 (the chain read of 16:42:34Z), (13) set apart; 32 at events (134), :12642 to :34263 (the chain
    read of 16:57Z).
    Returns (the phrase "<n words> summaries within it (events (a), ..., (z))", n, the rows with their counts)."""
    t = open(os.path.join(D, '%s_events.txt' % ACT), encoding='utf-8').read().replace(chr(13), '')
    hits = []
    for m in EVENT_ROW.finditer(t):
        row_ = ' '.join(x_.strip() for x_ in m.group(2).split('\n'))
        head_ = row_
        for p_ in re.finditer(r'\. ', row_):
            nx_ = [c_ for c_ in row_[p_.end():p_.end() + 30] if c_.isalpha()]
            if nx_ and sum(1 for c_ in nx_ if c_.islower()) * 2 > len(nx_):
                head_ = row_[:p_.start() + 1]
                break
        cl_ = [c_ for c_ in head_.split(';') if re.search(r'\bSUMMAR(?:Y|IES)\b', c_)]
        if not cl_ or 'BEFORE THE DELIVERY' in head_:
            continue
        if m.group(1) in SKIP_ROWS:
            if SKIP_ROWS[m.group(1)] not in [h_[0] for h_ in hits]:
                raise SystemExit('REFUSED: the events bank`s row (%s) set apart for row (%s), which no counted row precedes'
                                 % (m.group(1), SKIP_ROWS[m.group(1)]))
            continue
        if m.group(1) in BODY_COUNTS:
            b_ = re.findall(r':\d{5,6} \(\d\d:\d\d:\d\dZ\)', row_)
            if len(b_) != BODY_COUNTS[m.group(1)]:
                raise SystemExit('REFUSED: the events bank`s row (%s) lists %d boundaries against the %d its count reads'
                                 % (m.group(1), len(b_), BODY_COUNTS[m.group(1)]))
            hits.append((m.group(1), len(b_)))
            continue
        c_ = cl_[0]
        w_ = re.search(r'\b([A-Z][A-Z-]*) SUMMARIES\b', c_)
        hits.append((m.group(1), WORDS.index(w_.group(1).lower()) if w_ and w_.group(1).lower() in WORDS[2:] else 1 + c_.split('SUMMAR')[0].count(' AND A ')))
    ns, n_ = [h_[0] for h_ in hits], sum(h_[1] for h_ in hits)
    lst = ', '.join('(%s)' % n for n in ns[:-1]) + (' and (%s)' % ns[-1] if len(ns) > 1 else '(%s)' % ns[-1] if ns else '')
    return ('%s summar%s within it (events %s)' % (WORDS[n_] if n_ < len(WORDS) else n_, 'y' if n_ == 1 else 'ies', lst)), n_, hits


def defects():
    """the defects line of the block file's (0), in b775's form, computed from data/b785_defects.txt: each lettered row by its head, "(letter)
    <ACTOR> [CLAIM|CLOSE ; NEW|REPEAT <act> (<letter>)]:", counted by tag, by actor and by NEW or REPEAT, every REPEAT with the class its tag
    names; a row's FOR THE MEASURE sentence read where it stands for the class a carried constant read with its previous meaning (the rule of
    tools/acts/b775.py _measure_r378), and a row with none read as naming none, (R395) ordering no measure (tools/acts/b785.py _measure_b785
    reads the rows so); a lettered row the head pattern does not read refused. An apostrophe in a letter or a tag printed as a backtick."""
    t = open(os.path.join(D, '%s_defects.txt' % ACT), encoding='utf-8').read().replace(chr(13), '')
    heads = re.findall(r"(?m)^    \([a-z]'*\) THE ", t)
    out = []
    for r in re.split(r"(?m)^(?=    \([a-z]'*\) )", t):
        m = re.match(r"^    \(([a-z]'*)\) (THE [A-Z' ]+?) \[(CLAIM|CLOSE) ; (NEW|REPEAT ([^\]]+))\]: ", r)
        if not m:
            continue
        fm = re.search(r'FOR THE MEASURE: (.+?)(?: The defective step|$)', ' '.join(r.split()))
        out.append(dict(l=m.group(1), actor=m.group(2), tag=m.group(3), kind=m.group(4).split()[0], ref=(m.group(5) or '').strip(), fm=bool(fm),
                        cc=bool(fm and re.search(r'(?<!not )(?<!beside )the class of a carried constant', fm.group(1), re.I))))
    if len(out) != len(heads) or not out:
        raise SystemExit('REFUSED: lettered rows %d against rows read by their heads %d' % (len(heads), len(out)))

    def L(x):
        return '(%s)' % x.replace("'", '`')

    def lst(ds):
        return '(%s)' % ', '.join(L(d['l']) for d in ds)
    n = len(out)
    claim = [d for d in out if d['tag'] == 'CLAIM']
    new = [d for d in out if d['kind'] == 'NEW']
    rep = [d for d in out if d['kind'] == 'REPEAT']
    actors = []
    for d in out:
        if d['actor'] not in actors:
            actors.append(d['actor'])
    by = sorted(actors, key=lambda a: (-sum(1 for d in out if d['actor'] == a), actors.index(a)))
    ap = []
    for i, a in enumerate(by):
        ds = [d for d in out if d['actor'] == a]
        nm = a.lower().replace("'", '`')
        ap.append('%s %d' % (nm, len(ds)) if i == 0 else '%s %d %s' % (nm, len(ds), lst(ds)))
    if len(claim) + (n - len(claim)) != n or len(new) + len(rep) != n or sum(1 for d in out if d['actor'] in actors) != n:
        raise SystemExit('REFUSED: the defects` counts do not sum to their rows')
    actor_s = ', '.join(ap[:-1]) + ' and ' + ap[-1] if len(ap) > 1 else ap[0]
    rep_s = '; '.join('%s, %s' % (L(d['l']), d['ref'].replace("'", '`')) for d in rep)
    fms = [d for d in out if d['fm']]
    cc = [d for d in out if d['cc']]
    if not fms:
        cc_s = ('no row carries a FOR THE MEASURE sentence, (R401) ordering no measure, so none names the class a carried constant read '
                'with its previous meaning')
    else:
        cc_s = ('each FOR THE MEASURE sentence (%d of %d rows) read for the class a carried constant read with its previous meaning, by the '
                'rule of tools/acts/b775.py _measure_r378: %s' % (len(fms), n, 'none names it' if not cc else '%d (%s)' % (len(cc), ', '.join(L(d['l']) for d in cc))))
    return ('Defects %s-%s are entered (`%s_defects.txt`, %d rows), each before this lock, each tagged CLAIM or CLOSE and NEW or REPEAT: '
            'CLAIM %d %s, CLOSE %d, %s, NEW %d %s, REPEAT %d (%s); %s.'
            % (L(out[0]['l']), L(out[-1]['l']), ACT, n, len(claim), lst(claim), n - len(claim), actor_s, len(new), lst(new), len(rep), rep_s, cc_s))


def pre_face():
    hs = []
    for repo, r in LOGS:
        rng = r if '..' in r else r + '..HEAD'
        hs += subprocess.run(['git', '-C', repo, 'rev-list', '--reverse', rng], capture_output=True, text=True).stdout.split()
    return ' '.join(h[:8] for h in hs)


def main():
    if os.path.exists(NEW) and 'THE REGISTRATION LOCK' in open(NEW, encoding='utf-8').read():
        print('REFUSED: the face carries its lock block')
        return 2
    unset = [n_ for n_, v_ in (('KIND_HEAD', KIND_HEAD), ('KIND_PARTS', KIND_PARTS), ('KIND_SHORT', KIND_SHORT), ('C4_REST', C4_REST),
                               ('DECLARED', DECLARED), ('DECLARED_LINES', DECLARED_LINES), ('NEWLY', NEWLY)) if v_ is None]
    if unset:
        print('REFUSED: not set from b791`s reads:', ', '.join(unset))
        return 2
    o = open(OLD, encoding='utf-8', newline='').read().split('\n')
    o = o[:o.index(next(l for l in o if l.startswith('### THE REGISTRATION LOCK'))) - 1]
    G = carried(o, blocks(OLD_BLOCKS))
    B = blocks(BLOCKS)
    parts = []
    for k in ORDER:
        parts += [B[k]] + [shift(l) for l in G.get(k, [])]
    t = '\n'.join(parts) + '\n'
    t = t.replace('@@PREFACE@@', PRE_FACE_TITLE + ' ' + pre_face())
    t = t.replace('@@DATE@@', K.DATE)
    rn, rk, rs = refusals()
    t = t.replace('@@REFUSED_N@@', rn).replace('@@REFUSED_KINDS@@', rk).replace('@@REFUSALS_ZERO@@', rs)
    sp, sn, sh = summaries()
    t = t.replace('@@SUMMARIES@@', sp)
    ds = defects()
    t = t.replace('@@DEFECTS@@', ds)
    t = t.replace('@@KIND_HEAD@@', KIND_HEAD).replace('@@KIND_PARTS@@', KIND_PARTS).replace('@@KIND_SHORT@@', KIND_SHORT)
    t = t.replace('@@C4_REST@@', C4_REST)
    t = t.replace('@@DECLARED@@', ' '.join('`%s`' % a for a in DECLARED) + '.' if DECLARED else 'NONE.')
    t = t.replace('@@DECLARED_LINES@@\n', ''.join(l + '\n' for l in DECLARED_LINES))
    t = t.replace('@@NEWLY@@', ' '.join('`%s`' % a for a in NEWLY) if NEWLY else 'NONE')
    for a_, b_ in FIXES:
        if t.count(a_) != 1:
            print('REFUSED: a carried sentence to set found %d times: %s' % (t.count(a_), a_[:80].replace('\n', ' / ')))
            return 2
        t = t.replace(a_, b_)
        print('SET:', b_[:100].replace('\n', ' / '))
    left = [x for x in re.findall(r'@@\w+@@', t) if x != '@@N5_WRITES@@']
    if left:
        print('REFUSED: unfilled', sorted(set(left)))
        return 2
    stale = sorted(set(re.findall(r'b791_registration_(?!%s)[\d-]+' % K.DATE, t)))
    if stale:
        print('REFUSED: a stale face date', stale)
        return 2
    ferry = open(FERRY, encoding='utf-8', newline='').read()
    rows = AM.rows_of(ACT)
    row = AM.w_row(ferry, rows, t)
    if t.count(W_ANCHOR) != 1:
        print('REFUSED: the (W) anchor')
        return 2
    if row:
        t = t.replace(W_ANCHOR, row + '\n' + W_ANCHOR)
    regen = AM.regenerate(ACT, ferry, t, rows)
    t = t.replace(W_ANCHOR, '\n'.join(regen) + '\n' + W_ANCHOR)
    t = t.replace('@@N5_WRITES@@', AM.n5_clause(ferry, rows, t).upper())
    left = re.findall(r'@@\w+@@', t)
    if left:
        print('REFUSED: unfilled', sorted(set(left)))
        return 2
    print('\n'.join(regen))
    print('(W) COVERS THE RULING`S CLAUSE-ORDERED FILES:', AM.writes(ferry, rows), '; THE COMPOSER`S ROW:', row or 'NONE NEEDED', '; MISSING AFTER:', AM.missing(ferry, rows, t))
    print('SUMMARIES %d over rows %d: %s' % (sn, len(sh), ' '.join('(%s)x%d' % h for h in sh)))
    print('DEFECTS:', ds)
    print('REFUSALS:', rs)
    if '--dry' in sys.argv:
        print('DRY: nothing written', len(t), 'chars', t.count('\n'), 'lines')
        if '--show' in sys.argv:
            print(t)
        return 0
    tmp = NEW + '.part'
    with open(tmp, 'w', encoding='utf-8', newline='') as f:
        f.write(t)
    os.replace(tmp, NEW)
    print('WROTE', os.path.relpath(NEW, ROOT).replace('\\', '/'), len(t), 'chars', t.count('\n'), 'lines')
    return 0


if __name__ == '__main__':
    sys.exit(main())
