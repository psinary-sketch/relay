# -*- coding: utf-8 -*-
"""b774_face.py -- THE ACT'S FACE, COMPOSED: b773's sealed face (lines above its lock block) read unedited, the standing paragraphs between b773's blocks carried by the
act shift, the act's own blocks from tools/b774_face_blocks.txt, the field of pre-face commits read from the logs ((R338)(2)(iv)(a)), and the (W) row of the standing composer: the files the ruling's clauses order
written, read from the ruling, added to the list where it does not cover them (b731's (R341)(2)(i)). The carried paragraphs are found by b773's own blocks' first and last lines in b773's face, no line number kept.
Writes data/b774_registration_<DATE>.txt alone, and only before the lock: it refuses when the face already carries a lock block. Written by the Write tool from tools/b773_face.py (no act-numbered carry tool at b774,
(R384) carrying no carry clause) before any run (data/b774_events.txt (67)): its OLD, MAP, PAT, the LOGS comment, FIXES, the summaries reader and the refusals' two acts, and the arms declared before the lock
(DECLARED, DECLARED_LINES, NEWLY) from the probes (data/b774_probe_<part>.txt) and the pre-lock print. b773's own sets and the sets b773 kept stand in tools/b773_face.py, read by nothing here.
### (R384) as the author's word of 2026-12-01 amends it (data/b774_amendments.json row 1): the (W) row and N5's write clause regenerated from the ruling by tools/standing/amend.py over the act's amendment row, the regeneration printed into the face's (W) section before the lock.
### The face is written whole to a scratch name beside it and moved over the face only after the write returns (no zero-byte husk on an error).
### Composed after the act's last commit before the gate and before the gate's add (tools/standing/fold/checks.tpl nothing_ahead_ok reads every commit to
### the lock declared on the face by hash but the gate's step commits).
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
import b774_worklist as K   # noqa: E402
OLD, NEW = os.path.join(D, 'b773_registration_2026-11-30.txt'), os.path.join(D, 'b774_registration_%s.txt' % K.DATE)   # ### b774: b773's face by its own date, the one data/b773_registration_*.txt git tracks
OLD_BLOCKS, BLOCKS = os.path.join(T, 'b773_face_blocks.txt'), os.path.join(T, 'b774_face_blocks.txt')
FERRY = os.path.join(D, 'b774_ferry.txt')
ORDER = ('HEAD', 'ZERO', 'A', 'B_TOOLS', 'B_LAST', 'C', 'D', 'NEEDLES', 'G2', 'G2_RUN', 'W', 'Z')
KEEP = ('keiper-b725', 'c2-b725', 'detect-b729', 'zq-b730', 'scratch-b724', 'rebuild-b721', 'b732_phase2_frontdoors')
# ### b774 (the Write tool, before any run, data/b774_events.txt (67)): the shift of b773's face by one act (b773 -> b774, b772 -> b773,
# ### R383 -> R384), one pass of one alternation so that no name is shifted twice; tools/standing/ at v1.40.1 by the act's two standing
# ### commits, ab982967 (v1.40.0, (10)(d) as amended) and 108f6dbe (v1.40.1, the kernel route), which b774's own blocks say
MAP = {'b773_registration_2026-11-30': 'b774_registration_%s' % K.DATE, 'b773': 'b774', 'b772': 'b773', '(R383)': '(R384)', 'R383': 'R384'}
PAT = re.compile('|'.join(re.escape(x) for x in KEEP + ('b773_registration_2026-11-30', '(R383)', 'R383', 'b773', 'b772')))
# ### b774: the commits before the act's own as (R384)'s SCOPE READ gives them, relay 33403fde (b773's closing step row, at its remote)
# ### and PLACE-papers e4cdccab (b773's record, at its remote), the worklist's PRE_RELAY and PRE_PP (tools/b774_worklist.py :49 and :48):
# ### the pre-face commits after them
LOGS = ((ROOT, K.PRE_RELAY), (K.PP, K.PRE_PP))
W_ANCHOR = '### No Zeta23 or vendored byte;'
# ### b774 (the Write tool, before the face's first run, data/b774_events.txt (67)): the sentences of b773's face carried between its blocks
# ### read against b774 (scratch gaps774_full.txt: 120 lines in 12 gaps) and set where (R384), its amendment, the cadence or the standing
# ### route reads otherwise, each pair with its gap's line in b773's face: the pre-run at this act's kind, LEAN AND NO PAPER by [K27]
# ### (`tools/standing/cadence.py show b774`, 2026-12-02T00:13:04Z): standing-a1, standing-a2, standing-c, standing-b1, standing-b3 and the
# ### act part run (tools/standing/'s tree moved by the act's two standing commits), standing-b2a to standing-b2d not run, where the shift
# ### left b773's PAPER reading from b773's banks (:202, :260, :277); the mirror, moved to the deposit act by the author's word of 2026-12-01
# ### amending (R384), (2), the read of each remote's head standing in the post-push suite's place, where the shift left "THE PUSHES AND THE
# ### MIRROR" (:205), "Read pre-push and post-push alike." (:215) and "pre-push and post-push" (:261); allow.py read at tools/standing/'s
# ### v1.40.1 (:247); the post-push suite's line citing the amendment row, where the shift left (R382)(6)(a) in force by (R384)(8), b773's
# ### ruling's clause (:281). Read and standing as carried: (G1)'s order with COMPONENTS 0-3 AND COMPONENT 4`S BANKS (data/b774_ferry.txt
# ### :74-:78); the tools run unedited (:155), b757_ghcalls imported at tools/acts/b774.py :5269, b722_llm_line at
# ### tools/b774_address_scan.py :156 and b770_controls at tools/b774_controls.py :53 (the last named in b774's own tools block); the lock
# ### gate served by tools/standing/fold.py (:201); G-HOOK-WIRED's hook.py written by no commit of this act (:270; the act's standing
# ### commits ab982967 and 108f6dbe touch legacy.py, close.py, chain.py, citation.tpl, commit.py, record.tpl, act_close.py and VERSION);
# ### the carry read through the standing route's three banks (:275); no rules row ordered by (R384) (:274); G-RULE-LONG-PHASE-SPLIT over
# ### b773's ten committed part banks (:244). b773's six pairs stand in tools/b773_face.py.
FIXES = (
    ('IN ITS TEN PARTS (R202)(3), standing-c, standing-b1, standing-b2a TO standing-b2d AND standing-b3 READ FROM b773`S BANKS AT THIS ACT`S '
     'KIND BY [K29] (`tools/standing/cadence.py show b774`), each its own',
     'IN THE SIX PARTS THE CADENCE RUNS AT THIS ACT`S KIND (R202)(3), standing-a1, standing-a2, standing-c, standing-b1, standing-b3 AND THE '
     'ACT PART, standing-b2a TO standing-b2d NOT RUN BY [K27] (`tools/standing/cadence.py show b774`), each its own'),
    ('THE ROOT, THE TRAIL, THE PUSHES AND THE MIRROR.**',
     'THE ROOT, THE TRAIL, THE PUSHES AND THE READ OF EACH REMOTE`S HEAD, THE MIRROR MOVED TO THE DEPOSIT ACT.**'),
    ('Read pre-push and post-push alike.',
     'Read pre-push; the post-push suite moved to the deposit act by the author`s word of 2026-12-01 amending (R384), (2), the read of each '
     'remote`s head standing in its place (data/b774_remote_heads.txt).'),
    ('through tools/standing/allow.py at v1.39.21.',
     'through tools/standing/allow.py, tools/standing/ at v1.40.1 (allow.py written by no commit of this act).'),
    ('-- at this act`s kind by [K29] standing-b2a to standing-b2d, the first half`s four quarters, read at the pre-run from b773`s banks '
     '(relay 16692d43) and run in the closing`s pre-push suite,',
     '-- at this act`s kind by [K27] standing-b2a to standing-b2d, the first half`s four quarters, not run at the pre-run '
     '(`tools/standing/cadence.py show b774`; the probe of standing-b3 :18: the first half, b624 to b658, not recomputed at this act`s kind),'),
    ('the arm counted there once over every banked verdict -- pre-push and post-push;',
     'the arm counted there once over every banked verdict -- pre-push, the post-push suite moved to the deposit act;'),
    ('no arm in standing-a1 or in standing-b2a to standing-b2d, standing-c, standing-b1, standing-b2a to standing-b2d and standing-b3 read '
     'at the pre-run from b773`s banks at this act`s kind by [K29],',
     'no arm in standing-a1 or in standing-b2a to standing-b2d, standing-b2a to standing-b2d not run at the pre-run at this act`s kind by [K27],'),
    ('((R382)(6)(a), IN FORCE BY (R384)(8)).**',
     '(THE AUTHOR`S WORD OF 2026-12-01 AMENDING (R384), (2); data/b774_amendments.json ROW 1; data/b774_remote_heads.txt).**'),
)
# ### b774 (the Write tool, 2026-12-02T00:4xZ, before the face's first run; data/b774_events.txt (67)): the arms failing at the pre-run on
# ### real state, declared by name before the lock, each with its reason, set by hand from b774's probes and `tools/standing/prelock.py
# ### print b774` (00:07:30Z, scratch prelock774b.txt: NEWLY FAILING 13; data/b774_events.txt (64)), every part the cadence runs probed in
# ### the mode mid (the act part 23:40:05Z after the port of events (62), standing-a1 23:09:17Z, standing-a2 again 23:56:42Z, standing-c
# ### 21:54:44Z, standing-b1 22:50:13Z, standing-b3 23:00:04Z; events (54), (55), (61), (63), (64)). At this act's kind the pre-run runs
# ### standing-a1, standing-a2, standing-c, standing-b1, standing-b3 and the act part (`tools/standing/cadence.py show b774`, 00:13:04Z).
# ### b773's nine read again: seven stand (G-AXIOM-CLAIM, G-RULE-RECUT-QUOTE, G-NO-SORRY-MAIN, G-PP-SCOPE, G-PUSHOUT-COMMITTED,
# ### G-ACTROOT-VERIFY, G-LISTINGS-BEFORE-CLAUSES) and G-ACT-CURRENT with them (defect (d)); G-DELETE-FREE passes (the probe of
# ### standing-a2 :81). One beyond b773's: G-SISTER-PINS (the probe of standing-c :33), the ruled consequence of (6). G-CORRESPONDENCE-
# ### CURRENCY's positive control passing at standing-c (:30) is read on its own line, not declared failing: its live arm passes. Each
# ### ground read again at its line at 00:20Z-00:35Z before it was written, every file counted first: the probes of standing-a1 :14-:27,
# ### standing-a2 :58-:137 (its :32 not read; :39, :44 and :53 read in the window before), standing-b3 :10-:37, standing-c :24-:35 and
# ### the act part :12, :31, :43; data/b774_standing_figures.txt :1-:20, :58 and its json :504, :568-:572, :615-:617, :686-:703;
# ### data/b703_standing_figures.json :549-:552; tools/standing/fold/checks.tpl :1371-:1386, :1406-:1410, :1507-:1525, :1692, :1797-:1814,
# ### :1899-:1900 (its :216 not read); tools/b703_checks.py :1127-:1136; tools/b649_checks.py :452-:454; tools/rule_arms.py :389, :617;
# ### tools/act_close.py :299-:326; tools/acts/b774.py :296, :403; data/b757_cut.txt and data/b774_middle_cut.txt the two tracked banks
# ### of the pattern data/b*_cut* among b757 and b774 (git ls-files, 00:20:58Z). G-DELETES-ONE-BRANCH is not declared: as at b773
# ### (tools/b773_face.py :199), it reads the command bank that `record commands` writes before the lock. NEWLY the thirteen of the print,
# ### by name.
DECLARED = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN', 'G-PP-SCOPE', 'G-PUSHOUT-COMMITTED', 'G-ACTROOT-VERIFY',
            'G-LISTINGS-BEFORE-CLAUSES', 'G-ACT-CURRENT', 'G-SISTER-PINS')
DECLARED_LINES = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :24); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1801) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction (the probe of standing-a2 :69); the act`s axioms are printed by the kernels` runs into data/b774_axiom_prints.txt, a bank the tool does not read; tools/axiom_claim.py outside (W), no bank rewritten, carried as b773 declared it on its face (tools/b773_face.py :204).",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:617); b757 banked (R367)(8)(i)`s check as data/b757_cut.txt, a name the pattern takes, re-cut no paper and banked no search (data/b757_defects.txt (q) at :30), and b774 banks the middle cut as data/b774_middle_cut.txt, the name (L)(h) gives it in its own words (\"data/<act>_middle_cut.txt\", data/b774_clauses.txt :33), a bank of compiled statements, not of a paper`s re-cut, so the arm reads \"acts with more cut banks than searches [757, 774]\" (the probe of standing-a2 :39, :128). b774 re-cuts no paper and writes no paper sentence ((R384)(13), data/b774_ferry.txt :62) and banks no quotation search; (R384) names neither the pattern nor b757`s bank, so neither is changed, the middle cut keeps the name its clause gives it, and no pushed bank is rewritten.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1797); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :21, :23; standing-a2 :67), each a file of SIDE-explicit-formula`s SIDEExplicitFormula/C2Field/ folder (the probe of standing-a1 :23: 15 of 15), the fifteen b773 declared on its face. b774 moves three kernels` mains -- SIDE-explicit-formula to f1bb361f, SIDE-kernel to 4705c562 and SIDE-lv-conservation to 803b29d6 (the first and the third at the probe of standing-a1 :20, the second its step row 25 in data/b774_steps.json), every pair read equal (:21) -- and its files add no hit: the C2Field files stand on main as before and the count stands at 15; the counter counts the text.",
    "### `G-PP-SCOPE` wants PLACE-papers` changed files on main since the pre-act head non-empty, within the act`s list, holding both FINDINGS and OPEN_TRAILS, and no rename (tools/standing/fold/checks.tpl :1406-:1410, the arm at :1811-:1814); this act`s pre-act head is e4cdccab (data/b774_ferry.txt :3; tools/b774_worklist.py :48), and its one commit before this lock, d77d1bf3, wrote OPEN_TRAILS alone, the act`s ledger lines (the probe of standing-a1 :19 and of standing-b3 :23: 1 against the allowed 2, beyond NONE) -- FINDINGS taking its entry with the corrigendum at the record alone, after the pre-run, so the arm reads FINDINGS unchanged and fails at the probe (the probe of standing-a2 :74) and at the pre-run; it is read again at the closing`s pre-push suite, after the record, no post-push suite running at this act (the author`s word of 2026-12-01 amending (R384), (2)).",
    "### `G-PUSHOUT-COMMITTED` reads the step-zero commit`s files and ancestry and wants b773`s closing push capture, data/b773_relay_push-b773-closing_push_out.txt, as that commit`s one file (tools/standing/fold/checks.tpl :1692); the capture rides in this act`s step-zero commit baf3e34e among seventeen files (the worklist`s STEPZERO_CARRIED, tools/b774_worklist.py :607; data/b774_stepzero.txt :41-:44), as b773`s order staged its own, so the arm fails at the probe (the probe of standing-a2 :53) and at the pre-run, as b773 declared it (tools/b773_face.py :208); the step-zero commit is not rewritten, the arm named as found and not loosened.",
    "### `G-ACTROOT-VERIFY` wants the acts recomputed at commit equal to tools/act_close.py act_figures` range, every number from the chain`s first act to its last row (tools/standing/fold/checks.tpl :1371-:1386; tools/act_close.py :305-:326); b770 halted before its root and was entered by route (ii), so data/act_roots.txt holds no b770 row while the range runs to b773`s row: the acts read b659 to b769 and b771 to b773, each AGREE, the boundary`s two lines equal (the probe of standing-b3 :15-:16), against a range that asks b770, so the arm fails at the probe (:28), as b773 declared it on its face (tools/b773_face.py :209); at this act`s kind by [K27] the first half is not recomputed (:18) and standing-b3 runs at the pre-run, reading the same missing row; data/act_roots.txt is not rewritten and no row is entered for b770 at this act.",
    "### `G-LISTINGS-BEFORE-CLAUSES` wants the `--merged` listing in the capture before the act`s opening row and the step-zero bank naming it (tools/acts/b774.py :296, the arm`s line :403, which carries b773`s listing time); b774 lists no branch by --merged and deletes none ((R384)(13); the worklist`s DELETE none, data/b774_events.txt (18)), and data/b774_stepzero.txt carries its deletes row (:19) and no listing row, so the clause reads that absence and the arm fails (the probe of the act part :31), as b773`s did (tools/b773_face.py :210); the step-zero bank is not given the row after the fact, the arm named as found and not loosened.",
    "### `G-ACT-CURRENT` wants data/act_current.json naming this act, its neighbours and its ruling, the chain`s row and parts, the withheld field empty, committed alone at step zero, the files of the worklist`s ACT_CURRENT_COMMIT data/act_current.json alone (tools/standing/fold/checks.tpl :1507-:1525); b774`s opening row 672b6ec4 carries fifteen files -- data/act_current.json with the two parts of (R384), the amendment row, the preseal bank, the carried tools and their carry banks, the act file, the worklist, the hook`s control, the card and the (W) bank -- laid so that no tool of the act ran before its first commit (data/b774_events.txt (7); data/b774_defects.txt (d)), so the arm fails at the probe (the probe of the act part :43) and at the pre-run; the opening row is not rewritten ((R384)(13)), and (R384)(1)(j) takes b773`s resolution of the arm as written (data/b774_ferry.txt :10).",
    "### `G-SISTER-PINS` wants the pins figure 0, the faces page`s kernels read and none moved (tools/b703_checks.py :1133-:1135; the arm at tools/standing/fold/checks.tpl :1899); it reads 1 against b773`s 0, moved SIDE-lv-conservation (data/b774_standing_figures.txt :12; its json :699-:701): that kernel`s toolchain and Mathlib revision stand at leanprover/lean4:v4.34.0-rc1 and de5ce8a9 (the json :615-:617) against the baseline`s v4.29.1 and 5e932f97 (data/b703_standing_figures.json :549-:552), by (6)`s port of v0.14.0 onto main (SIDE-lv-conservation 1b56568c, its main 803b29d6 and the tag v0.15.0 there), each of the fifteen files read as building at v0.14.0`s toolchain (data/b774_lv_tag.txt) -- the move (R384)(6) orders, \"a tag holding all 30 is cut by this ruling`s word\". So the arm fails at the probe (the probe of standing-c :33), at the standing figures of step [1] (00:08:55Z) and at the pre-run, where standing-c runs at this act`s kind; the baseline is b703`s and is not rewritten, its move left to a ruling, the arm named as found and not loosened.",
    "### `G-CORRESPONDENCE-CURRENCY` passes live, its figure 0 against b773`s 1 (data/b774_standing_figures.txt :9), and its positive control passes (the probe of standing-c :30): the plant raises the live figure by one (tools/b703_checks.py _raise_fig) to 1, which is not above b773`s 1 (fig_ok, :1127-:1130), so the plant at this act`s figure cannot make the arm fail -- VACUOUS, a control that cannot fire on a figure below the previous act`s; it is not declared failing, no standing repair is ordered ((R384) orders none), and the part`s POSITIVE-CONTROL PASSES 1 is read at the pre-run as this line names it.",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter (the ferry`s Component 4, data/b774_ferry.txt :78; (R374)(5) [K10], standing).",
)
NEWLY = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DELETES-ONE-BRANCH', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD', 'G-LOCKGATE-EIGHT',
         'G-NOTHING-RAN-AHEAD', 'G-ROOTDRY-READY', 'G-RULE-SCORES-BEFORE-SEAL', 'G-SEAL-VERIFIES', 'G-SEALED-AFTER-COMPONENTS',
         'G-SISTER-PINS', 'G-WRITELIST-MIRROR-STATE')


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
    """the paragraphs of b773's face standing between its blocks: gap[k], the lines after block k up to the next; the lines found by each block's own last
    and first lines, each read once."""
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
         'forty-three', 'forty-four', 'forty-five', 'forty-six', 'forty-seven', 'forty-eight', 'forty-nine', 'fifty')   # ### b774: to fifty, its summaries past thirty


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


def refusals():
    """### b774, from the bank (no count kept by hand): the hook's refusals before this lock counted by kind, against b773's bank, and the kinds
    above b773's count, each one event by [U3] (data/b754_rules.txt (12)). Returns (n, kinds, sentence)."""
    own, prev = _refusal_rows('b774'), _refusal_rows('b773')
    ko, kp = _kinds(own), _kinds(prev)
    kinds = ', '.join('%s %d' % (k, ko[k]) for k in sorted(ko)) or 'NONE'
    pk = ', '.join('%s %d' % (k, kp[k]) for k in sorted(kp)) or 'none'
    if not own:
        return '0', 'NONE', ('The hook refused nothing before this lock (data/b774_hook_refusals.txt absent), so by [U3] no kind stands above '
                             'b773`s count (data/b773_hook_refusals.txt: %s).' % pk)
    rows = '; '.join('%s :%d %s' % (kind, n, t[11:]) for n, t, kind in own)
    above = ', '.join('%s %d against %d' % (k, ko[k], kp.get(k, 0)) for k in sorted(ko) if ko[k] > kp.get(k, 0))
    s = ('The hook refused %d call%s before this lock, each before it ran (data/b774_hook_refusals.txt: %s), counted by kind %s against b773`s '
         'bank`s %s; by [U3] each kind above b773`s count is one event of data/b774_events.txt and takes no letter: %s.'
         % (len(own), '' if len(own) == 1 else 's', rows, kinds, pk, above or 'none above it'))
    return str(len(own)), kinds, s


def summaries():
    """### b774 (the Write tool, before any run, data/b774_events.txt (67)), from the events bank: the act's summaries of the session, the
    rows of any actor whose head names a SUMMARY or SUMMARIES -- b774 entered each in the host's rows, (6), (9), (12), (21), (25), (28) to
    (32), (34), (36) to (40), (42), (46) to (50), (52), (54) to (58), (61) and (63) to (66) at this writing. A row's head is read across its
    lines, from its tag to the first full stop after which most letters of the next thirty characters are small (the body's opening among
    them); each row counted for each summary its head names (a head naming "<WORD> SUMMARIES" by its number word; otherwise one, and one
    more for each " AND A " in the clause naming it). No summary of b774 stands in a row's body alone, so BODY_SUMMARIES is empty. The count
    read against the chain read's boundaries after the delivery's line (:57214) by hand before the face is composed: 33 at this writing,
    :58235 to :79846 (2026-12-02T00:30:23Z), each with its row.
    Returns the phrase "<n words> summaries within it (events (a), ..., (z))"."""
    t = open(os.path.join(D, 'b774_events.txt'), encoding='utf-8').read()
    def _row(n_, src_):
        m_ = re.search(r"(?ms)^    \(%d\) .*?(?=^    \(\d+\) |^\S|\Z)" % n_, src_)
        return m_.group(0) if m_ else ''
    FOUND_AFTER_B769 = set()   # ### b774: no row left out by number; the name kept from b771's reader
    BODY_SUMMARIES = {}
    for n_, ph_ in BODY_SUMMARIES.items():
        if ph_ not in ' '.join(_row(int(n_), t).split()):
            raise SystemExit("REFUSED: the events bank's row (%s) does not carry the summary its body was read to name" % n_)
    hits = []
    for m in re.finditer(r"(?ms)^    \((\d+)\) THE [A-Z']+ \[[^\]]*\]: (.*?)(?=^    \(\d+\) |^\S|\Z)", t):
        row_ = ' '.join(x_.strip() for x_ in m.group(2).split('\n'))
        head_ = row_
        for p_ in re.finditer(r'\. ', row_):
            nx_ = [c_ for c_ in row_[p_.end():p_.end() + 30] if c_.isalpha()]
            if nx_ and sum(1 for c_ in nx_ if c_.islower()) * 2 > len(nx_):
                head_ = row_[:p_.start() + 1]
                break
        if m.group(1) in BODY_SUMMARIES:
            hits.append((m.group(1), 1))
            continue
        cl_ = [c_ for c_ in head_.split(';') if re.search(r'\bSUMMAR(?:Y|IES)\b', c_)]
        if not cl_ or 'BEFORE THE DELIVERY' in head_ or m.group(1) in FOUND_AFTER_B769:
            continue
        c_ = cl_[0]
        w_ = re.search(r'\b([A-Z][A-Z-]*) SUMMARIES\b', c_)
        hits.append((m.group(1), WORDS.index(w_.group(1).lower()) if w_ and w_.group(1).lower() in WORDS[2:] else 1 + c_.split('SUMMAR')[0].count(' AND A ')))
    ns, n_ = [h_[0] for h_ in hits], sum(h_[1] for h_ in hits)
    lst = ', '.join('(%s)' % n for n in ns[:-1]) + (' and (%s)' % ns[-1] if len(ns) > 1 else '(%s)' % ns[-1] if ns else '')
    return '%s summar%s within it (events %s)' % (WORDS[n_] if n_ < len(WORDS) else n_, 'y' if n_ == 1 else 'ies', lst)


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
    if DECLARED is None or DECLARED_LINES is None:   # ### b774: the declared arms set from b774's probes before any composition
        print('REFUSED: DECLARED and DECLARED_LINES not set from b774`s probes')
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
    t = t.replace('@@SUMMARIES@@', summaries())
    t = t.replace('@@DECLARED@@', ' '.join('`%s`' % a for a in DECLARED) + '.' if DECLARED else 'NONE.')
    t = t.replace('@@DECLARED_LINES@@\n', ''.join(l + '\n' for l in DECLARED_LINES))
    t = t.replace('@@NEWLY@@', 'PENDING (tools/standing/prelock.py print b774 not yet run)' if NEWLY is None else (' '.join('`%s`' % a for a in NEWLY) if NEWLY else 'NONE'))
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
    stale = sorted(set(re.findall(r'b774_registration_(?!%s)[\d-]+' % K.DATE, t)))
    if stale:
        print('REFUSED: a stale face date', stale)
        return 2
    ferry = open(FERRY, encoding='utf-8', newline='').read()
    rows = AM.rows_of('b774')
    row = AM.w_row(ferry, rows, t)
    if t.count(W_ANCHOR) != 1:
        print('REFUSED: the (W) anchor')
        return 2
    if row:
        t = t.replace(W_ANCHOR, row + '\n' + W_ANCHOR)
    regen = AM.regenerate('b774', ferry, t, rows)
    t = t.replace(W_ANCHOR, '\n'.join(regen) + '\n' + W_ANCHOR)
    t = t.replace('@@N5_WRITES@@', AM.n5_clause(ferry, rows, t).upper())
    left = re.findall(r'@@\w+@@', t)
    if left:
        print('REFUSED: unfilled', sorted(set(left)))
        return 2
    print('\n'.join(regen))
    print('(W) COVERS THE RULING`S CLAUSE-ORDERED FILES:', AM.writes(ferry, rows), '; THE COMPOSER`S ROW:', row or 'NONE NEEDED', '; MISSING AFTER:', AM.missing(ferry, rows, t))
    if '--dry' in sys.argv:
        print('DRY: nothing written', len(t), 'chars', t.count('\n'), 'lines')
        if '--show' in sys.argv:
            print(t)
        return 0
    tmp = NEW + '.part'
    with open(tmp, 'w', encoding='utf-8', newline='') as f:
        f.write(t)
    os.replace(tmp, NEW)
    print('WROTE', NEW, len(t), 'chars', t.count('\n'), 'lines')
    return 0


if __name__ == '__main__':
    sys.exit(main())
