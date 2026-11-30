# -*- coding: utf-8 -*-
"""b772_face.py -- THE ACT'S FACE, COMPOSED: b771's sealed face (lines above its lock block) read unedited, the standing paragraphs between b771's blocks carried by the
act shift, the act's own blocks from tools/b772_face_blocks.txt, the field of pre-face commits read from the logs ((R338)(2)(iv)(a)), and the (W) row of the standing composer: the files the ruling's clauses order
written, read from the ruling, added to the list where it does not cover them (b731's (R341)(2)(i)). The carried paragraphs are found by b771's own blocks' first and last lines in b771's face, no line number kept.
Writes data/b772_registration_<DATE>.txt alone, and only before the lock: it refuses when the face already carries a lock block. Carried from tools/b771_face.py by tools/b772_carry.py (data/b772_carry_face.txt),
its OLD, MAP, PAT, the LOGS comment, FIXES and the summaries reader set by hand before any run (data/b772_events.txt (59)), and the arms declared before the lock (DECLARED, DECLARED_LINES, NEWLY) set by hand from the probes
(data/b772_probe_<part>.txt) and the pre-lock comparison before the face is written.
### (R382): the (W) row and N5's write clause regenerated from the ruling by tools/standing/amend.py over the act's amendment rows (data/b772_amendments.json absent: no amendment row at this act, the author's two answers ruling the replay's reading alone), the regeneration printed into the face's (W) section before the lock.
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
import b772_worklist as K   # noqa: E402
OLD, NEW = os.path.join(D, 'b771_registration_2026-11-28.txt'), os.path.join(D, 'b772_registration_%s.txt' % K.DATE)   # ### b772: b771's face by its own date, the one data/b771_registration_*.txt git tracks (git ls-files, 2026-11-29T15:09:33Z; the carry had shifted b770's -11-26)
OLD_BLOCKS, BLOCKS = os.path.join(T, 'b771_face_blocks.txt'), os.path.join(T, 'b772_face_blocks.txt')
FERRY = os.path.join(D, 'b772_ferry.txt')
ORDER = ('HEAD', 'ZERO', 'A', 'B_TOOLS', 'B_LAST', 'C', 'D', 'NEEDLES', 'G2', 'G2_RUN', 'W', 'Z')
KEEP = ('keiper-b725', 'c2-b725', 'detect-b729', 'zq-b730', 'scratch-b724', 'rebuild-b721', 'b732_phase2_frontdoors')
# ### b772 (the Edit tool, before any run, data/b772_events.txt (59)): the shift of b771's face by one act (b771 -> b772, b770 -> b771,
# ### R381 -> R382), one pass of one alternation so that no name is shifted twice; tools/standing/ moved by (R382)(4) and (5) alone,
# ### v1.38.35 to v1.39.21 (twenty-two commits, tools/b772_worklist.py C1_STANDING), which b772's own blocks say; a name two acts back,
# ### b769's among them, stands unshifted (the carry had left b771's pair b770 -> b771 carried to b769 -> b771, and b771's face's date as
# ### b770's -11-26)
MAP = {'b771_registration_2026-11-28': 'b772_registration_%s' % K.DATE, 'b771': 'b772', 'b770': 'b771', '(R381)': '(R382)', 'R381': 'R382'}
PAT = re.compile('|'.join(re.escape(x) for x in KEEP + ('b771_registration_2026-11-28', '(R381)', 'R381', 'b771', 'b770')))
# ### b772: the commits before the act's own as (R382)'s SCOPE READ gives them, relay 1359e18d (b771's closing step row, at its remote)
# ### and PLACE-papers 7124aef2 (b771's record, at its remote), the worklist's PRE_RELAY and PRE_PP (tools/b772_worklist.py :45 and :44):
# ### the pre-face commits after them (the carry had left b771's 82f6484d and 9f0ebf1f in this comment)
LOGS = ((ROOT, K.PRE_RELAY), (K.PP, K.PRE_PP))
W_ANCHOR = '### No Zeta23 or vendored byte;'
# ### b772 (the Edit tool, before the face's first run, data/b772_events.txt (59)): the sentences of b771's face carried between its blocks
# ### read against b772 (scratch gaps772.py over the face tool committed at relay 994b847e, 2026-11-29T15:11:59Z: 107 lines in 12 gaps) and
# ### set where (R382) or the standing toolset at v1.39.21 reads otherwise, each pair with its gap's line in b771's face: G-DELETES-ONE-BRANCH's
# ### allowance (:243) to v1.39.21 (tools/standing/VERSION at HEAD); G-HOOK-WIRED's reading (:266) to tools/standing/hook.py written by no
# ### commit of this act (git log 1359e18d..HEAD over it, 15:09:33Z, empty) and its blob b771's at its close, where the shift left "neither key
# ### of (R382)(4)" and "b771`s halt". Read and standing as carried: (G1)'s order (:193) with COMPONENTS 0-3 AND COMPONENT 4`S BANKS, b772's
# ### components 0 to 4 with Component 4 the close (data/b772_ferry.txt :74); the tools run unedited (:146-:152), b757_ghcalls imported at
# ### tools/acts/b772.py :4704 and no other act-numbered tool but the act's own (git grep, 15:12:25Z); the kind by [K29] (:198, :256, :273),
# ### b772's NO PAPER AND NO LEAN (`tools/standing/cadence.py show b772`, 15:09:33Z); the act shift's arm G-R382-ENTERED (:213, :235;
# ### tools/acts/b772.py :1330, :1409); the carry by diff through data/b772_carry_acts.txt (:270-:271, tracked); no rules row ordered by
# ### (R382). b771's nine pairs kept as FIXES_B771, read by nothing.
FIXES = (
    ('tools/standing/allow.py at v1.38.35', 'tools/standing/allow.py at v1.39.21'),
    ('tools/standing/hook.py written by neither key of (R382)(4), its blob at HEAD the blob at b771`s halt, and b715`s control bank;',
     'tools/standing/hook.py written by no commit of this act, its blob at HEAD the blob at b771`s close, and b715`s control bank;'),
)
FIXES_B771 = (
    ('COMPONENTS 0-4 AND COMPONENT 5`S BANKS (the listings before any clause; each',
     'COMPONENTS 0-3 AND COMPONENT 4`S BANKS (the listings before any clause; each'),
    ('`tools/b723_*.py`, `tools/b724_*.py`, `tools/b725_*.py`, `tools/b757_ghcalls.py`, `tools/b758_presend.py` and `tools/b761_registry.py` run unedited',
     '`tools/b723_*.py`, `tools/b724_*.py`, `tools/b725_*.py` and `tools/b757_ghcalls.py` run unedited'),
    ('`fold.py checks --prerun` IN ITS TEN PARTS (R202)(3), standing-b2a TO standing-b2d NOT RUN AT THIS ACT`S KIND BY [K27], EACH WRITING ',
     '`fold.py checks --prerun` IN ITS TEN PARTS (R202)(3), standing-b2a TO standing-b2d NOT RUN AT THIS ACT`S KIND BY [K29], EACH WRITING '),
    ('-- at this act`s kind by [K27] standing-b2a to standing-b2d, the first half`s four quarters, not run,',
     '-- at this act`s kind by [K29] standing-b2a to standing-b2d, the first half`s four quarters, not run,'),
    ('no arm in standing-a1, standing-b2a to standing-b2d not run at this act`s kind by [K27], each writing its banks with no arm,',
     'no arm in standing-a1, standing-b2a to standing-b2d not run at this act`s kind by [K29], each writing its banks with no arm,'),
    ('tools/standing/allow.py at v1.38.33', 'tools/standing/allow.py at v1.38.35'),
    ('tools/standing/hook.py written since the act`s base by [K32]`s and [K33]`s commits alone, the working tree its blob at [K33]`s, the '
     'hook`s own control after both 35 of 35, and b715`s control bank;',
     'tools/standing/hook.py written by neither key of (R382)(4), its blob at HEAD the blob at b771`s halt, and b715`s control bank;'),
    ('read (R382)(13)`s (W) row and the rules banks', 'read (R382)`s (W) row and the rules banks'),
    ('(outside (R382)(13)`s (W) list)', '(outside (R382)`s (W) list)'),
)
FIXES_B770 = (
    ('`fold.py checks --prerun` IN ITS TEN PARTS (R202)(3), standing-b2a TO standing-b2d NOT RUN AT THIS ACT`S KIND BY [K29], EACH WRITING ',
     '`fold.py checks --prerun` IN ITS TEN PARTS (R202)(3), standing-b2a TO standing-b2d NOT RUN AT THIS ACT`S KIND BY [K27], EACH WRITING '),
    ('`tools/b725_*.py`, `tools/b756_constellation.py`, `tools/b757_ghcalls.py`, `tools/b761_registry.py`, `tools/b766_registry_cells.py` and '
     '`tools/b766_lean_join.py` run unedited',
     '`tools/b725_*.py`, `tools/b757_ghcalls.py`, `tools/b758_presend.py` and `tools/b761_registry.py` run unedited'),
    ('tools/standing/allow.py at v1.38.30', 'tools/standing/allow.py at v1.38.33'),
    ('-- at this act`s kind by [K29] standing-b2a to standing-b2d, the first half`s four quarters, not run,',
     '-- at this act`s kind by [K27] standing-b2a to standing-b2d, the first half`s four quarters, not run,'),
    ('no arm in standing-a1, standing-b2a to standing-b2d not run at this act`s kind by [K29], each writing its banks with no arm,',
     'no arm in standing-a1, standing-b2a to standing-b2d not run at this act`s kind by [K27], each writing its banks with no arm,'),
    ('tools/standing/hook.py equal at HEAD and the working tree, and b715`s control bank;',
     'tools/standing/hook.py written since the act`s base by [K32]`s and [K33]`s commits alone, the working tree its blob at [K33]`s, the '
     'hook`s own control after both 35 of 35, and b715`s control bank;'),
)
# ### b771's, as b771 set them (the carry shifting their names), read by nothing
FIXES_B769 = (
    ('`fold.py checks --prerun` IN ITS TEN PARTS (R202)(3), standing-b2a TO standing-b2d NOT RUN AT THIS ACT`S KIND BY [K27], EACH WRITING ',
     '`fold.py checks --prerun` IN ITS TEN PARTS (R202)(3), standing-b2a TO standing-b2d NOT RUN AT THIS ACT`S KIND BY [K29], EACH WRITING '),
    ('`tools/b725_*.py`, `tools/b757_ghcalls.py` and `tools/b758_presend.py` run unedited',
     '`tools/b725_*.py`, `tools/b756_constellation.py`, `tools/b757_ghcalls.py`, `tools/b761_registry.py`, `tools/b766_registry_cells.py` and '
     '`tools/b766_lean_join.py` run unedited'),
    ('tools/standing/allow.py at v1.38.28', 'tools/standing/allow.py at v1.38.30'),
    ('-- at this act`s kind by [K27] standing-b2a to standing-b2d, the first half`s four quarters, not run,',
     '-- at this act`s kind by [K29] standing-b2a to standing-b2d, the first half`s four quarters, not run,'),
    ('no arm in standing-a1, standing-b2a to standing-b2d not run at this act`s kind by [K27], each writing its banks with no arm,',
     'no arm in standing-a1, standing-b2a to standing-b2d not run at this act`s kind by [K29], each writing its banks with no arm,'),
)
# ### b771's, as b771 set them (the carry shifting their names)
FIXES_B768 = (
    ('`fold.py checks --prerun` IN ITS TEN PARTS (R202)(3), each its own',
     '`fold.py checks --prerun` IN ITS TEN PARTS (R202)(3), standing-b2a TO standing-b2d NOT RUN AT THIS ACT`S KIND BY [K27], EACH WRITING '
     'ITS BANKS WITH NO ARM, each its own'),
    ('`tools/b725_*.py` and `tools/b771_*.py` run unedited', '`tools/b725_*.py`, `tools/b757_ghcalls.py` and `tools/b758_presend.py` run unedited'),
    ('tools/standing/allow.py at v1.38.25', 'tools/standing/allow.py at v1.38.28'),
    ('recomputes the chain at commit in five parts by act with the', 'recomputes the chain at commit by act with the'),
    ('-- standing-b2a to standing-b2d the first half`s four quarters,',
     '-- at this act`s kind by [K27] standing-b2a to standing-b2d, the first half`s four quarters, not run,'),
    ('### each banked, and standing-b3 the second half through b772, the arm counted there once over every banked verdict',
     '### and standing-b3 its own half, b659 to b772, with the boundary`s two lines of relay data/act_roots.txt read as before, the arm '
     'counted there once over every banked verdict'),
    ('no arm in standing-a1 or in standing-b2a to standing-b2d,',
     'no arm in standing-a1, standing-b2a to standing-b2d not run at this act`s kind by [K27], each writing its banks with no arm,'),
)
# ### b771's three, as b771 set them (the carry shifting their names)
FIXES_B767 = (
    ('(outside (R382)(12)`s (W) list)', '(outside (R382)(13)`s (W) list)'),
    ('read (R382)(12)`s (W) row and the rules banks', 'read (R382)(13)`s (W) row and the rules banks'),
    ('tools/standing/allow.py at v1.38.24', 'tools/standing/allow.py at v1.38.25'),
)
# ### b771's three, as b771 set them (the carry shifting their names), and b765's as b771 kept them
FIXES_B766 = (
    ('(outside (R382)(13)`s (W) list)', '(outside (R382)(12)`s (W) list)'),
    ('read (R382)(13)`s (W) row and the rules banks', 'read (R382)(12)`s (W) row and the rules banks'),
    ('tools/standing/allow.py at v1.38.21', 'tools/standing/allow.py at v1.38.24'),
)
FIXES_B765 = (
    ('(outside (R381)(14)`s (W) list)', '(outside (R381)(13)`s (W) list)'),
    ('read (R381)(14)`s (W) row and the rules banks', 'read (R381)(13)`s (W) row and the rules banks'),
    ('tools/standing/allow.py at v1.38.18', 'tools/standing/allow.py at v1.38.21'),
)
# ### b772 (the Edit tool, 2026-11-28T12:2xZ, before the face's first run; data/b772_events.txt (45)): the arms failing at the pre-run on real
# ### state, declared by name before the lock, each with its reason, set by hand from b772's probes and `tools/standing/prelock.py print b772`;
# ### main() refuses while DECLARED or DECLARED_LINES is None. After every part probed at the [K29] cadence (standing-a1 at e9731946,
# ### standing-a2 at 47818b5d, standing-c, standing-b1 and standing-b3 at deae3df4, the act part again at a2231e29), the four held parts
# ### called at a2231e29 and the print again at 12:13:55Z: arms read 116, failing 35, failing at b771's pre-run 22, banks absent NONE, NEWLY
# ### FAILING 13. b771's three stand, each ground read again at its line at 12:14Z-12:17Z before it was written, every file counted first:
# ### b772's probes of standing-a1 :19, :20, :22 (15 of 15 in SIDEExplicitFormula/C2Field/) and :23 and of standing-a2 :38, :66, :68, :73
# ### and :127; tools/b649_checks.py :452-:454; tools/rule_arms.py :389 and :617; tools/no_sorry_main.py :4-:11; data/b757_defects.txt (q)
# ### at :30; tools/standing/fold/checks.tpl :1784 and :1788; no data/b772_*cut* tracked or untracked (git ls-files and git status,
# ### 12:14:55Z, data/b757_cut.txt the control). G-PP-SCOPE declared beside them: it fails at the pre-run by this act's own order, its two
# ### files written at the record alone (checks.tpl :1393-:1397; tools/acts/b772.py :1422). G-DELETES-ONE-BRANCH is not declared: at the
# ### act part's probe it reads the command bank that `record commands` writes before the lock, as at b771 (data/b771_events.txt (139)).
# ### NEWLY the thirteen of the print: b771's twelve by name (NEWLY_B770) and G-PP-SCOPE. The [K10] line cites this ferry's Component 4 at
# ### :52, where the carry left b771's Component 5 at :122.
# ### b772 (the Edit tool, before any run, data/b772_events.txt (59)): DECLARED, DECLARED_LINES and NEWLY left None until b772's probes and
# ### `tools/standing/prelock.py print b772` set them, so main() refuses before; b771's set, below as the carry left it, kept as
# ### DECLARED_B771, DECLARED_LINES_B771 and NEWLY_B771 and read by nothing.
# ### b772 (the Edit tool, 2026-11-29T22:51Z, data/b772_events.txt (74)): set from b772's probes, every part at the [K29] cadence
# ### (standing-a1, standing-c, standing-b1 and standing-b3 at db8f9498; the act part and standing-a2 again at 422a6788, after four carried
# ### overrides were set to b772's banks; the four held parts called at 422a6788, NOT RUN in the mode mid) and `tools/standing/prelock.py
# ### print b772` at 22:44:48Z: arms read 116, failing 39, failing at b771's pre-run 24, banks absent NONE, NEWLY FAILING 15. b771's four
# ### (tools/b771_face.py :146) stand, each ground read again at its line at 22:47Z-22:50Z before it was written, every file counted first,
# ### no data/b772_*cut* tracked or untracked (git ls-files and git status, 22:50:21Z, data/b757_cut.txt the control); four beside them,
# ### found by b772's probes (data/b772_events.txt (69), (71)), each failing on real state that this act's close does not change ((R382)(8),
# ### (11)). G-DELETES-ONE-BRANCH is not declared: as at b771 (the comment above), it reads the command bank that `record commands` writes
# ### before the lock. NEWLY the fifteen of the print, by name.
DECLARED = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN', 'G-PP-SCOPE', 'G-PUSHOUT-COMMITTED', 'G-RULE-LONG-PHASE-SPLIT',
            'G-ACTROOT-VERIFY', 'G-LISTINGS-BEFORE-CLAUSES')
DECLARED_LINES = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :24); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1801) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction (the probe of standing-a2 :69); tools/axiom_claim.py outside (W), no bank rewritten, carried as b771 declared it on its face (tools/b771_face.py :146).",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:617); b757 banked (R367)(8)(i)`s check as data/b757_cut.txt, a name the pattern takes, re-cut no paper and banked no search (data/b757_defects.txt (q) at :30), so the arm reads \"acts with more cut banks than searches [757]\" (the probe of standing-a2 :39, :128), as at b771`s pre-run. b772 re-cuts no paper and writes no paper sentence (data/b772_ferry.txt :5) and banks no quotation search; no data/b772_*cut* stands tracked or untracked, and the arm`s own reading names [757] alone (:39), so b772 adds to neither count, and the searches read failing NONE (:39). (R382) names neither the pattern nor b757`s bank, so neither is changed and no pushed bank is rewritten.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1797); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :21, :23; standing-a2 :67), each a file of SIDE-explicit-formula`s SIDEExplicitFormula/C2Field/ folder (the probe of standing-a1 :23: 15 of 15), the fifteen b771 declared on its face. b772 builds nothing, sends no dispatch, moves no kernel main and cuts no tag ((R382)(11)): SIDE-explicit-formula`s main stands at ffefddc6 (the probe of standing-a1 :20), so the C2Field files stand on main as before and the count stands at 15; the counter counts the text.",
    "### `G-PP-SCOPE` wants PLACE-papers` changed files on main since the pre-act head non-empty, within the act`s list, holding both FINDINGS and OPEN_TRAILS, and no rename (tools/standing/fold/checks.tpl :1406-:1410, the arm at :1811-:1814); this act`s pre-act head is 7124aef2 (data/b772_ferry.txt :3; the probe of standing-b3 :14), and b772 writes its entry to FINDINGS and its trail, [T1] a line of it, to OPEN_TRAILS at the record alone, after the pre-run (the arm`s own words, none before the record, tools/acts/b772.py :1458), so the arm reads changed 0 and fails at the probe (the probe of standing-a2 :44, :74) and at the pre-run; it is read again at the post-push suite.",
    "### `G-PUSHOUT-COMMITTED` reads the step-zero commit`s files and ancestry and wants b771`s closing push capture, data/b771_relay_push-b771-closing_push_out.txt, as that commit`s one file (tools/standing/fold/checks.tpl :1692); the capture rides in this act`s step-zero commit b58f5dbd among 24 files (the worklist`s STEPZERO_CARRIED; data/b772_events.txt (18), (53)), as the carried order staged it, so the arm fails at the probe (the probe of standing-a2 :53) and at the pre-run; the step-zero commit is not rewritten, the arm named as found and not loosened (data/b772_events.txt (53), (69)).",
    "### `G-RULE-LONG-PHASE-SPLIT` (b675 rules row 2; tools/rule_arms.py :533-:537) wants an act whose previous act`s pre-run ran a phase above 450 s to run more suite parts than that pre-run did; b771`s pre-run`s longest phase is standing-b3`s, the banks and the state, 726 s (data/b771_arms_prerun_standing-b3.txt :6-:7), and this act runs b771`s ten parts, its close on the tools as carried ((R382)(8)), so the arm reads its parts 10, this act`s 10, and fails (the probe of standing-a2 :34, :124), where b771`s probe read b770`s 410 s beneath the bar (data/b772_events.txt (69)); [S3]`s cache, which shortens that phase, is not in force at this act (tools/standing/legacy.py CARRIED from b773, data/b772_events.txt (51)), and no part is added at this act.",
    "### `G-ACTROOT-VERIFY` wants the acts recomputed at commit equal to tools/act_close.py act_figures` range, every number from the chain`s first act to its last row (tools/standing/fold/checks.tpl :1371-:1386; tools/act_close.py :299-:302); b770 halted before its root and was entered by route (ii), so data/act_roots.txt holds no b770 row while its range now runs to b771`s row: the acts read b659 to b769 and b771, each AGREE, the boundary`s two lines equal (the probe of standing-b3 :15-:16), against a range that asks b770, so the arm fails at the probe as b771`s own pre-push suite failed it on the same missing row (data/b772_events.txt (47), (49), (71)); data/act_roots.txt is not rewritten and no row is entered for b770 at this act.",
    "### `G-LISTINGS-BEFORE-CLAUSES` wants the `--merged` listing in the capture before the act`s opening row and the step-zero bank naming it (tools/acts/b772.py :265, :268); the listing ran at transcript :1034 (01:56:36Z) before the opening row (01:56:56Z), and data/b772_stepzero.txt names it nowhere (defect (i')), so the clause kept in b772`s figures reads that absence and the arm fails (the probe of the act part :31); the step-zero bank is not given the row after the fact, the arm named as found and not loosened (data/b772_events.txt (71)).",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter (the ferry`s Component 4, data/b772_ferry.txt :74; (R374)(5) [K10], standing).",
)
NEWLY = ('G-ACTROOT-VERIFY', 'G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DELETES-ONE-BRANCH', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD',
         'G-LISTINGS-BEFORE-CLAUSES', 'G-LOCKGATE-EIGHT', 'G-NOTHING-RAN-AHEAD', 'G-PUSHOUT-COMMITTED', 'G-ROOTDRY-READY',
         'G-RULE-LONG-PHASE-SPLIT', 'G-RULE-SCORES-BEFORE-SEAL', 'G-SEAL-VERIFIES', 'G-WRITELIST-MIRROR-STATE')
DECLARED_B771 = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN', 'G-PP-SCOPE')
DECLARED_LINES_B771 = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :23); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1788) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction (the probe of standing-a2 :68); tools/axiom_claim.py outside (W), no bank rewritten, carried as b771 and b769 declared it on their faces.",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:617); b757 banked (R367)(8)(i)`s check as data/b757_cut.txt, a name the pattern takes, re-cut no paper and banked no search (data/b757_defects.txt (q)), so the arm reads \"acts with more cut banks than searches [757]\" (the probe of standing-a2 :38, :127), as at b771`s and b769`s pre-runs. b772 re-cuts no paper and writes no paper sentence (data/b772_ferry.txt :5) and banks no quotation search; no data/b772_*cut* stands tracked or untracked, and the arm`s own reading names [757] alone (:38), so b772 adds to neither count, and the searches read failing NONE (:38). (R382) names neither the pattern nor b757`s bank, so neither is changed and no pushed bank is rewritten.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1784); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :20, :22; standing-a2 :66), each a file of SIDE-explicit-formula`s SIDEExplicitFormula/C2Field/ folder (the probe of standing-a1 :22 by kernel and folder: 15 of 15), the fifteen b771 and b769 declared on their faces. b772 builds nothing, sends no dispatch, moves no kernel main and cuts no tag ((R382)(8)): SIDE-explicit-formula`s main stands at ffefddc6 (the probe of standing-a1 :19), b771`s statements on push-b771-proof at cc2f3ba8 and not on main, so the C2Field files stand on main as before and the count stands at 15; the clone`s pair read equal (the probe of standing-a1 :20); the counter counts the text.",
    "### `G-PP-SCOPE` wants PLACE-papers` changed files on main since the pre-act head non-empty, within the act`s list, holding both FINDINGS and OPEN_TRAILS, and no rename (tools/standing/fold/checks.tpl :1393-:1397); this act`s pre-act head is 9f0ebf1f, b771`s seven commits sent to the papers` main at (5) (data/b772_events.txt (26)), and b772 writes its entry to FINDINGS and its trail, [H1] a line of it, to OPEN_TRAILS at the record alone, after the pre-run (the arm`s own words, none before the record, tools/acts/b772.py :1422), so the arm reads changed 0 and fails at the probe (the probe of standing-a2 :73) and at the pre-run; it is read again at the post-push suite.",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter (the ferry`s Component 4, data/b772_ferry.txt :52; (R374)(5) [K10], standing).",
)
NEWLY_B771 = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DELETES-ONE-BRANCH', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD', 'G-LOCKGATE-EIGHT',
         'G-NOTHING-RAN-AHEAD', 'G-PP-SCOPE', 'G-ROOTDRY-READY', 'G-RULE-SCORES-BEFORE-SEAL', 'G-SEAL-VERIFIES', 'G-SEALED-AFTER-COMPONENTS',
         'G-WRITELIST-MIRROR-STATE')
# ### b771's set as the carry left it (its names shifted to b772's by the carry), kept beside as DECLARED_B770, DECLARED_LINES_B770 and
# ### NEWLY_B770 and read by nothing; its comment as carried:
# ### b772 (the Edit tool, before any run, data/b772_events.txt (116)): the arms failing at the pre-run on real state, declared by name before
# ### the lock, each with its reason, set by hand from b772's probes and `tools/standing/prelock.py print b772`; main() refuses while
# ### DECLARED or DECLARED_LINES is None (the carry had left b771's under these names, kept below as DECLARED_B769, DECLARED_LINES_B769 and
# ### NEWLY_B769, read by nothing). b772 (the Edit tool, 2026-11-27T12:1xZ, after every part probed at 5b8d43c8, the four held parts called
# ### at 395a4e07 and the print again at 12:07:43Z: arms read 116, failing 34, failing at b771's pre-run 22, banks absent NONE, NEWLY
# ### FAILING 12; data/b772_events.txt (137)): b771's three stand, each ground read again at its line at 12:08Z before it was written,
# ### every file counted first (12:08:48Z): the probes of standing-a1 :19-:23 and standing-a2 :32-:40, :64-:69 and :124-:137, its :31 not
# ### read; tools/b649_checks.py :450-:455; tools/rule_arms.py :386-:391 and :614-:619; tools/no_sorry_main.py :1-:12; data/b757_defects.txt
# ### (q) at :30; tools/standing/fold/checks.tpl :1784-:1788. G-DELETES-ONE-BRANCH is not declared: at the act part's probe it reads the
# ### command bank that `record commands` writes, absent until that route runs before the lock, as at b771 (data/b771_events.txt (107),
# ### (109)). NEWLY the twelve of the print, equal by name to b771's twelve (NEWLY_B769). The [K10] line cites b772's Component 5 at the
# ### ferry's :122 (clause (9), :39, names it), where the carry left b771's line number.
DECLARED_B770 = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN')
DECLARED_LINES_B770 = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :23); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1788) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction (the probe of standing-a2 :68); tools/axiom_claim.py outside (W), no bank rewritten, carried as b771 and b768 declared it on their faces.",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:617); b757 banked (R367)(8)(i)`s check as data/b757_cut.txt, a name the pattern takes, re-cut no paper and banked no search (data/b757_defects.txt (q)), so the arm reads \"acts with more cut banks than searches [757]\" (the probe of standing-a2 :38, :127), as at b771`s and b768`s pre-runs. b772 re-cuts no paper ((R382)(12)) and banks no quotation search; the sitting`s inputs bank of the keystone`s re-cut, data/b772_recut_inputs.txt with its .json, carries a name the pattern b%d_*cut.txt does not take, and the arm`s own reading names [757] alone (:38), so b772 adds to neither count, and the searches read failing NONE (:38). (R382) names neither the pattern nor b757`s bank, so neither is changed and no pushed bank is rewritten.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1784); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :20, :22; standing-a2 :66), each a file of SIDE-explicit-formula`s SIDEExplicitFormula/C2Field/ folder (the probe of standing-a1 :22 by kernel and folder: 15 of 15), the fifteen b771 and b768 declared on their faces. b772 writes its Lean on push-b772-proof at cc2f3ba8 and moves no kernel main ([C11] by (R382)(4): main not moved and no tag cut; data/b772_events.txt (90), (91)): SIDE-explicit-formula`s main stands at ffefddc6 (the probe of standing-a1 :19), the act`s six files on the branch and not on main, so the C2Field files stand on main as before and the count stands at 15; the kernel`s clone was switched from the act`s branch to main by the one-call tool before standing-a1 ran again (data/b772_events.txt (134), defect (w)), its pair read equal (the probe of standing-a1 :20); the counter counts the text.",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter (the ferry`s Component 5, data/b772_ferry.txt :122; (R374)(5) [K10], standing).",
)
NEWLY_B770 = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DELETES-ONE-BRANCH', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD', 'G-LOCKGATE-EIGHT',
         'G-NOTHING-RAN-AHEAD', 'G-ROOTDRY-READY', 'G-RULE-SCORES-BEFORE-SEAL', 'G-SEAL-VERIFIES', 'G-SEALED-AFTER-COMPONENTS',
         'G-WRITELIST-MIRROR-STATE')
# ### b771's, as b771 wrote them (the carry shifting their names): b771 (the Edit tool, 2026-11-26T05:09Z, after every part probed at 0cbd368c, the four held parts called and `tools/standing/prelock.py
# ### print b772` at 05:06:23Z: arms read 116, failing 34, banks absent NONE, NEWLY FAILING 12; data/b772_events.txt (106), (107)): b771's
# ### three stand, each ground read again at its line at 05:08Z before it was written, every file counted first (the probes of standing-a1
# ### :20, :22, :23 and standing-a2 :38, :66, :68, :127; tools/b649_checks.py :452-:454; tools/standing/fold/checks.tpl :1784 and :1788;
# ### tools/rule_arms.py :389, :617; tools/no_sorry_main.py :4-:11; data/b757_defects.txt (q) at :30; no data/b772_*cut* tracked or
# ### untracked by `git ls-files`, 05:08:24Z; the sorry hits by kernel and folder in the probe of standing-a1 :22, 15 of 15 in
# ### SIDEExplicitFormula/C2Field/). G-DELETES-ONE-BRANCH is not declared: (R382)(3)'s sentence is worded for tools/standing/allow.py :50
# ### and its reader reads the five step-zero deletes inside the ruling (data/b772_events.txt (15)); at the act part's probe it reads the
# ### command bank `record commands` writes, absent until that route runs before the lock (data/b772_events.txt (100); the probe of the act
# ### part :29), as at b771's second probe (data/b771_events.txt (151)). NEWLY the twelve of the pre-lock print: b771's eleven
# ### (data/b771_prelock.txt :3-:13) and G-DELETES-ONE-BRANCH, which b771's pre-run lists do not hold failing, as the comparison reads
# ### them (tools/standing/prelock.py :72-:88). The [K10] line cites b772's Component 5 at the ferry's :179 (clause (9), :40, names it),
# ### where the carry left b771's line number, :100. G-NO-SORRY-MAIN's clone cites row (97), the clone at main with no switch sent, and
# ### the probe of standing-a1 :20, its pair read equal, where the carry left b771's rows.
DECLARED_B769 = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN')
DECLARED_LINES_B769 = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :23); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1788) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction (the probe of standing-a2 :68); tools/axiom_claim.py outside (W), no bank rewritten, carried as b771 declared it on its face.",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:617); b757 banked (R367)(8)(i)`s check as data/b757_cut.txt, a name the pattern takes, re-cut no paper and banked no search (data/b757_defects.txt (q)), so the arm reads \"acts with more cut banks than searches [757]\" (the probe of standing-a2 :38, :127), as at b771`s pre-run. b772 re-cuts no paper and banks neither a cut bank the pattern takes nor a quotation search (no data/b772_*cut* tracked or untracked, read 2026-11-26T05:08:24Z), so it adds to neither count, and the searches read failing NONE (:38). (R382) names neither the pattern nor b757`s bank, so neither is changed and no pushed bank is rewritten.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1784); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :20, :22; standing-a2 :66), each a file of SIDE-explicit-formula`s SIDEExplicitFormula/C2Field/ folder (the probe of standing-a1 :22 by kernel and folder: 15 of 15), the fifteen b771 declared on its face. b772 touches no kernel and moves no kernel ref ((R382)(9), (12), N5): SIDE-explicit-formula`s main stands at ffefddc6 as b771 left it (the probe of standing-a1 :19), so the C2Field files stand on main as before and the count stands at b771`s 15; the kernel`s clone stood at main with no switch sent (data/b772_events.txt (97)), its pair read equal when standing-a1 ran (the probe of standing-a1 :20); the counter counts the text.",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter (the ferry`s Component 5, data/b772_ferry.txt :179; (R374)(5) [K10], standing).",
)
NEWLY_B769 = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DELETES-ONE-BRANCH', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD', 'G-LOCKGATE-EIGHT',
         'G-NOTHING-RAN-AHEAD', 'G-ROOTDRY-READY', 'G-RULE-SCORES-BEFORE-SEAL', 'G-SEAL-VERIFIES', 'G-SEALED-AFTER-COMPONENTS',
         'G-WRITELIST-MIRROR-STATE')
# ### b771's, as b771 wrote them (the carry shifting their names): b771 (the Edit tool, 2026-11-25T08:0xZ, after the six probes run, act,
# ### standing-a1, a2, c, b1 and b3, and `tools/standing/prelock.py
# ### print b771` at 08:00:56Z: arms read 116, failing 34, NEWLY FAILING 11, the four held parts' banks absent by [K27]): three of b767's
# ### four stand, each ground read again at its line before it was written (the probes of standing-a1 :20, :22, :23 and standing-a2 :38,
# ### :66, :68, :127; tools/b649_checks.py :452-:454; tools/standing/fold/checks.tpl :1784 and :1788, five below b771's cites since [K27]'s
# ### edit; tools/rule_arms.py :389, :617; tools/no_sorry_main.py :4-:11; data/b757_defects.txt (q) at :30; no data/b772_*cut* by name,
# ### 08:02:58Z; the sorry hits by kernel and folder in the probe of standing-a1 :22, 15 of 15 in SIDEExplicitFormula/C2Field/).
# ### G-DELETES-ONE-BRANCH is not declared: (R382)(3)'s sentence is worded for tools/standing/allow.py :50 and its reader reads the five
# ### step-zero deletes inside the ruling (data/b772_events.txt (12)); at the act part's probe its nine conjuncts read true and the command
# ### bank absent, `record commands` not yet run (data/b772_events.txt (147), (151); the probe of the act part :29). NEWLY the eleven of
# ### the pre-lock print, equal to b771's eleven by name.
DECLARED_B768 = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN')
DECLARED_LINES_B768 = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :23); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1788) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction (the probe of standing-a2 :68); tools/axiom_claim.py outside (W), no bank rewritten, carried as b771 declared it on its face.",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:617); b757 banked (R367)(8)(i)`s check as data/b757_cut.txt, a name the pattern takes, re-cut no paper and banked no search (data/b757_defects.txt (q)), so the arm reads \"acts with more cut banks than searches [757]\" (the probe of standing-a2 :38, :127), as at b771`s pre-run. b772 re-cuts no paper and banks neither a cut bank the pattern takes nor a quotation search (no data/b772_*cut* in the tree, read 2026-11-25T08:02:58Z), so it adds to neither count, and the searches read failing NONE (:38). (R382) names neither the pattern nor b757`s bank, so neither is changed and no pushed bank is rewritten.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1784); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :20, :22; standing-a2 :66), each a file of SIDE-explicit-formula`s SIDEExplicitFormula/C2Field/ folder (the probe of standing-a1 :22 by kernel and folder: 15 of 15), the fifteen b771 declared on its face. b772 moved SIDE-explicit-formula`s main under (R382)(4) alone, 89fd5b54 to ffefddc6 by the gated push after the closing build from source, 89fd5b54 an ancestor of ffefddc6 (data/b772_events.txt (124)), its changes fifty Lean files added under SIDEExplicitFormula/Window/ and none modified (data/b772_events.txt (132)), so the C2Field files stand on main as before and the count stands at b771`s 15; the act`s fifty Window files carry none (the axioms print of run 45521560784, the build from source at ffefddc6 with the restore off, reads 2,038 axiom lines with sorryAx in none, data/b772_events.txt (122)), and the kernel`s clone stood at main when standing-a1 ran (data/b772_events.txt (146)); the counter counts the text.",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter (the ferry`s Component 5, data/b772_ferry.txt :100; (R374)(5) [K10], standing).",
)
NEWLY_B768 = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD', 'G-LOCKGATE-EIGHT', 'G-NOTHING-RAN-AHEAD',
         'G-ROOTDRY-READY', 'G-RULE-SCORES-BEFORE-SEAL', 'G-SEAL-VERIFIES', 'G-SEALED-AFTER-COMPONENTS', 'G-WRITELIST-MIRROR-STATE')
# ### b771's, as b771 wrote them (the carry shifting their names): b772 (the Edit tool, 2026-11-24T00:5xZ, after the ten probes and
# ### `tools/standing/prelock.py print b772` at 00:55:49Z): the arms failing
# ### at the pre-run on real state, declared by name before the lock, each with its reason. b771's six read against b772's probes: G-DELETE-FREE,
# ### G-RUNNER-GATE and G-PUSHOUT-COMMITTED pass at standing-a2 (data/b772_probe_standing-a2.txt :135), so three of b771's stand, each ground
# ### read again and written new, and G-DELETES-ONE-BRANCH beside them, failing beyond the face at b765 and b771 and declared here, its
# ### conjunct read alone (scratch dob772.py, 00:57:36Z). Every cite read at its line before it was written (checks.tpl :821-:834, :1706,
# ### :1779, :1783; b649_checks.py :452-:454; no_sorry_main.py :4-:11; rule_arms.py :389, :617; allow.py :169-:179; tools/acts/b772.py
# ### :472-:478). NEWLY the eleven of the pre-lock print, b771's thirteen less G-PUSHOUT-COMMITTED and G-RUNNER-GATE.
DECLARED_B767 = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN', 'G-DELETES-ONE-BRANCH')
DECLARED_LINES_B767 = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :23); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1783) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction (the probe of standing-a2 :68); tools/axiom_claim.py outside (W), no bank rewritten, carried as b771 declared it on its face (data/b771_registration_2026-11-22.txt).",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:617); b757 banked (R367)(8)(i)`s check as data/b757_cut.txt, a name the pattern takes, re-cut no paper and banked no search (data/b757_defects.txt (q)), so the arm reads \"acts with more cut banks than searches [757]\" (the probe of standing-a2 :38, :127), as at b771`s pre-run. b772 re-cuts no paper and banks neither a cut bank the pattern takes nor a quotation search (no data/b772_*cut* in the tree, read 2026-11-24T00:58:20Z), so it adds to neither count, and the searches read failing NONE (:38). (R382) names neither the pattern nor b757`s bank, so neither is changed and no pushed bank is rewritten.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1779); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :20, :22; standing-a2 :66): each a file of SIDE-explicit-formula`s SIDEExplicitFormula/C2Field/ folder (read by kernel and folder, 00:58:32Z: 15 of 15), b726`s certificates carried onto main with c2-b725`s tree, each a `first` whose second branch is `sorry` after `decide +kernel`, as at b771. b772 moved SIDE-explicit-formula`s main under (R382)(4) alone, 0ba9cd61 to 89fd5b54 by the gated push after the closing build from source, 0ba9cd61 an ancestor of 89fd5b54 (data/b772_events.txt (118), (119)), so the C2Field files stand on main as before and the count stands at b771`s 15; the act`s sixteen Window files carry none (each compiled with sorryAx in none, data/b772_events.txt (109)), and the kernel`s clone stood at main when standing-a1 ran (data/b772_events.txt (138)). The axioms print of run 45236921224, the build from source at 89fd5b54 with the restore off, reads 884 axiom lines with sorryAx in none (data/b772_events.txt (118)); the counter counts the text.",
    "### `G-DELETES-ONE-BRANCH` wants each branch delete of the command capture one branch, no glob, no variable, nothing chained after, each allowed by the ruling`s own delete clauses read through tools/standing/allow.py (tools/standing/fold/checks.tpl :821-:834, the arm at :1706; the act module`s override at tools/acts/b772.py :472-:478, KERNEL_DELETES empty and no rdelete route run); the allowance reader takes a branch`s name only from a clause saying \"delete\" or \"deleted\" (tools/standing/allow.py :169-:179, data/b772_misses.txt (1)), and (R382) words the step-zero removal \"THE REMOVALS\" ((3), data/b772_ferry.txt :15) and in N5 \"the branches removed are\" (:122), so the five step-zero deletes of the relay`s and PLACE-papers` push-b771-* branches (data/b772_events.txt (11)) read OUTSIDE, the allowance naming none (scratch dob772.py, 2026-11-24T00:57:36Z: ok False, five OUTSIDE; the empty set ok True; the same ferry with one clause naming the five \"deleted\" read ok True, AS WANTED). It fails at the act part (the probe of the act part :29), as beyond the face at b765 and b771, its cause read at step zero (data/b772_events.txt (12)); (R382)(3) orders no repair, so the reader is not changed and the deletes stand as made, each by the one-call tool`s route, none forced; no kernel branch removed.",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter (the ferry`s Component 5, data/b772_ferry.txt :120; (R374)(5) [K10], standing).",
)
NEWLY_B767 = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD', 'G-LOCKGATE-EIGHT', 'G-NOTHING-RAN-AHEAD',
         'G-ROOTDRY-READY', 'G-RULE-SCORES-BEFORE-SEAL', 'G-SEAL-VERIFIES', 'G-SEALED-AFTER-COMPONENTS', 'G-WRITELIST-MIRROR-STATE')
# ### b771's, as b771 wrote them (the carry shifting their names): b771 (the Edit tool, 23:1xZ, after the probes and
# ### `tools/standing/prelock.py print b771` at 23:01:45Z, b771 events (118)): b765's four, each ground read again against b771's own state
# ### and written new, and two beyond them, G-RUNNER-GATE (b771 defect (h)) and G-PUSHOUT-COMMITTED (b771 defect (r)); G-DELETE-FREE on
# ### tools/project_set.py :542 (b771 defect (s)). NEWLY_B766 the thirteen of b771's pre-lock print.
DECLARED_B766 = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN', 'G-DELETE-FREE', 'G-RUNNER-GATE', 'G-PUSHOUT-COMMITTED')
DECLARED_LINES_B766 = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :23); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1783) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction; tools/axiom_claim.py outside (W), no bank rewritten, carried as b771 declared it on its face (data/b771_registration_2026-11-21.txt).",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:617); b757 banked (R367)(8)(i)`s check as data/b757_cut.txt, a name the pattern takes, re-cut no paper and banked no search (data/b757_defects.txt (q)), so the arm reads \"acts with more cut banks than searches [757]\" (the probe of standing-a2 :38, :127), as at b771`s pre-run. b772 re-cuts no paper and banks neither a cut bank the pattern takes nor a quotation search (no data/b772_*cut* in the tree), so it adds to neither count, and the searches read failing NONE (:38). (R382) names neither the pattern nor b757`s bank, so neither is changed and no pushed bank is rewritten.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1779); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :20): each SIDE-explicit-formula/SIDEExplicitFormula/C2Field/M<n>.lean, b726`s certificates carried onto main with c2-b725`s tree, each a `first` whose second branch is `sorry` after `decide +kernel`, as at b771. b772 moves no main: SIDE-explicit-formula`s main stands at 0ba9cd61 by the author`s word (data/b772_author_words_preseal.txt :32), the act`s Lean on push-b772-proof alone, which the arm does not read, and the kernel`s clone stood at main when standing-a1 ran (data/b772_events.txt (115)); the count stands at b771`s 15. The axioms print of run 44918855502, the build from source at main 0ba9cd61, reads 593 axiom lines each within the standard three and sorryAx nowhere (data/b771_events.txt (58)), so no fallback branch was taken; the counter counts the text.",
    "### `G-DELETE-FREE` reads the act`s own tools, their code with prose stripped, and of a shared tool the ruling orders edited the lines this act added (tools/standing/fold/checks.tpl :239-:246, :1814), for a delete call of any kind, a temporary folder`s cleanup set apart where the call`s first argument is a name the same file bound from tempfile or a parameter every call of which passes one (tools/standing/deletefree.py :1-:12); it fails on one line, in tools/project_set.py`s write route as [K24] edited it (relay 751b9e7a): `os.remove(os.path.join(CLONE, x))` at :542, the removal from the Project set`s clone of each name its index holds that the close`s export does not, before the set is written (the probe of standing-a2 :80; data/b772_defects.txt (s)). The route runs at the close`s step [23a], in the Project`s clone on the act`s branch, so that the repository equals the export file for file as (R382)(7) [K24] orders; nothing of the relay, PLACE-papers or a kernel is removed by it, and what it removes is kept in its record as `removed`. The tool ran its control in that form (data/b772_repair_controls.txt) and is not edited after it; b771`s line in the control, now :378, is b771`s and not read at b772.",
    "### `G-RUNNER-GATE` wants one command in the capture for each dispatch row, the route`s commands those of `gh workflow run` or of tools/b772_controls.py`s dispatch route not dry (tools/acts/b772.py :1048-:1049, :1054; the predicate at tools/standing/fold/checks.tpl :1231-:1242, the arm at tools/acts/b772.py :1451): the dispatch rows 16 and EF_RUNS 16, every row above the hold, the restore on 14 and off for the closing build and its repeat alone; the route`s commands in the capture 17, the one beyond a row the command of 11:19:08Z whose dispatch route the price row`s guard refused at 11:20:41Z, nothing sent (data/b772_events.txt (59), (116); data/b772_defects.txt (h)). Read on the composed sources the predicate is False as composed and True on a copy without that one command (scratch gate766b.py, 21:34:53Z). The capture is the act`s and is not edited; no dispatch went out beyond the sixteen rows.",
    "### `G-PUSHOUT-COMMITTED` wants the worklist`s STEPZERO commit to carry data/b771_relay_push-b771-closing_push_out.txt alone and to stand an ancestor of HEAD (tools/standing/fold/checks.tpl :1674, the sources at :602), b771`s step zero having committed b764`s closing push-out so; b772`s step zero committed c323bf50, data/b772_address_scan_commits.txt alone (tools/b772_worklist.py :389), because b771`s closing push-out carried the account and (R382)(3) and (7) [K23] put b771`s eight captures, masked, in Component 1, committed together at d09d93ab (data/b772_events.txt (39), (116)). No commit can give the arm its object: the capture stands committed masked with the seven others, and none is rewritten (data/b772_defects.txt (r)).",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter (the ferry`s Component 5, data/b772_ferry.txt :125; (R374)(5) [K10], standing).",
)
NEWLY_B766 = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD', 'G-LOCKGATE-EIGHT', 'G-NOTHING-RAN-AHEAD',
         'G-PUSHOUT-COMMITTED', 'G-ROOTDRY-READY', 'G-RULE-SCORES-BEFORE-SEAL', 'G-RUNNER-GATE', 'G-SEAL-VERIFIES', 'G-SEALED-AFTER-COMPONENTS',
         'G-WRITELIST-MIRROR-STATE')
# ### b771's, as b771 wrote them: the arms failing at the pre-run on real state, declared by name before the lock, each with its reason; set from the probes. b771 (the
# ### Edit tool, 22:2xZ): b764's four, each line read against b772's own state from b772's probes (standing-a1 :20, :23 at 20:33:44Z;
# ### standing-a2 :38, :80, :127 at 20:59:57Z, its 25 failing b771's 25 by name), G-DELETE-FREE now on tools/project_set.py :340 (defect
# ### (t)); every cite read at its line before it was written (checks.tpl :1779, :1783, :1814; b649_checks.py :452-:454; no_sorry_main.py
# ### :4-:11; rule_arms.py :389, :617; deletefree.py :1-:12; project_set.py :308, :332, :340, :348). NEWLY the twelve of
# ### `tools/standing/prelock.py print b772` at 22:11:44Z, G-DELETE-FREE not among them, failing at b771's pre-run.
DECLARED_B765 = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN', 'G-DELETE-FREE')
DECLARED_LINES_B765 = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :23); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1783) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction; tools/axiom_claim.py outside (W), no bank rewritten, carried as b771 declared it on its face (data/b771_registration_2026-11-20.txt).",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:617); b757 banked (R367)(8)(i)`s check as data/b757_cut.txt, a name the pattern takes, re-cut no paper and banked no search (data/b757_defects.txt (q)), so the arm reads \"acts with more cut banks than searches [757]\" (the probe of standing-a2 :38, :127), as at b771`s pre-run. b772 re-cuts no paper and banks neither a cut bank the pattern takes nor a quotation search (no data/b772_*cut* in the tree; the cuts of (7) are written beside the archive, outside the relay), so it adds to neither count, and the searches read fail NONE (:38). (R382) names neither the pattern nor b757`s bank, so neither is changed and no pushed bank is rewritten.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1779); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :20): each SIDE-explicit-formula/SIDEExplicitFormula/C2Field/M<n>.lean, b726`s certificates carried onto main with c2-b725`s tree, each a `first` whose second branch is `sorry` after `decide +kernel`, as at b771. b772`s three files of (5), on main since (4)`s HELD, add no token: the count stands at b771`s 15, and each build that compiled them read sorry warnings 0 (data/b772_events.txt (48), (54), (58)). The axioms print of run 44918855502, the build from source of v0.44`s tree at main 0ba9cd61, reads 593 axiom lines each within the standard three and sorryAx nowhere, the 18 certificate names of print_targets.txt among its targets (read at main by count), so no fallback branch was taken (data/b772_events.txt (58)); the counter counts the text.",
    "### `G-DELETE-FREE` reads the act`s own tools, their code with prose stripped, for a delete call of any kind, a temporary folder`s cleanup set apart where the call`s first argument is a name the same file bound from tempfile or a parameter every call of which passes one (tools/standing/fold/checks.tpl :1814, tools/standing/deletefree.py :1-:12); it fails on one line of tools/project_set.py, (7)`s builder: in its control, `os.remove(os.path.join(tmp, gone))` at :340, the planted removal of one copy from the folder the control made by tempfile.mkdtemp at :332, which the case A COPY REMOVED reads as MISSING, a joined path the reader does not set apart; the tool`s two folder cleanups by shutil.rmtree at :308 and :348 set apart (the probe of standing-a2 :80; data/b772_defects.txt (t)). It removes a file the same control copied under the system`s temporary folder, and nothing of the record is deleted. The tool ran and banked in that form (data/b772_project_set_control.txt) and is not edited, as b771 kept its own for b771 (i); that the reader does not follow a joined temporary path is a fault of tools/standing/, which (R382)(11) moves under (8) and (4) alone, carried to the next reading of the close.",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter (the ferry`s Component 5, data/b772_ferry.txt :132; (R381)(5) [K10], standing).",
)
NEWLY_B765 = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DELETES-ONE-BRANCH', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD', 'G-LOCKGATE-EIGHT',
         'G-NOTHING-RAN-AHEAD', 'G-ROOTDRY-READY', 'G-RULE-SCORES-BEFORE-SEAL', 'G-SEAL-VERIFIES', 'G-SEALED-AFTER-COMPONENTS',
         'G-WRITELIST-MIRROR-STATE')
# ### b764's, as b771 kept them (the carry's substitution shifting their names)
DECLARED_B764 = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN', 'G-DELETE-FREE')
DECLARED_LINES_B764 = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :23); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1783) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction; tools/axiom_claim.py outside (W), no bank rewritten, carried as b771 carried it (data/b771_events.txt (85)).",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:617); b757 banked (R367)(8)(i)`s check as data/b757_cut.txt, a name the pattern takes, re-cut no paper and banked no search (data/b757_defects.txt (q)), so the arm reads \"acts with more cut banks than searches [757]\" (the probe of standing-a2 :38, :127), as at b771`s pre-run. b772 re-cuts no paper and banks neither a cut bank the pattern takes nor a quotation search (no data/b772_*cut.txt in the tree), so it adds to neither count, and the searches read fail NONE (:38). (R382) names neither the pattern nor b757`s bank, so neither is changed and no pushed bank is rewritten.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1779); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :20, :22): each SIDE-explicit-formula/SIDEExplicitFormula/C2Field/M<n>.lean, b726`s certificates (commit c9add92) carried onto main with c2-b725`s tree, each a `first` whose second branch is `sorry` after `decide +kernel`, as at b771. The axioms print of run 44670834879, the run that built v0.43`s tree at main 819e4a83, reads each C2Walk.cert_m<n> with no axiom (its artifact`s axioms.txt :136-:153, as b771 read it, data/b771_events.txt (85)), so no fallback branch was taken and sorryAx stands nowhere in its print; the counter counts the text. b772 writes no Lean byte: its one kernel write is the workflow`s file on push-b772-runner, and the kernel`s clone stood at main when standing-a1 ran (data/b772_events.txt (57)); (R382) removes no kernel branch ((4)), and the M<n> files stand as landed.",
    "### `G-DELETE-FREE` reads the act`s own tools, their code with prose stripped, for a delete call of any kind, a temporary folder`s cleanup set apart where the call`s first argument is a name the same file bound from tempfile or a parameter every call of which passes one (tools/standing/fold/checks.tpl :1814, tools/standing/deletefree.py :1-:12); it fails on five lines of tools/b772_repair_controls.py, the controls` cleanups in their finally blocks at :874-:876, :957-:959, :1047-:1049, :1137-:1139 and :1237-:1239, each `shutil.rmtree(t_, ignore_errors=True)` in a loop over the block`s own tempfile.mkdtemp folders, the path read absolute and its name by the control`s own prefix before the call, a loop variable the reader does not follow (the probe of standing-a2 :80; data/b772_defects.txt (i)). Each removes a folder its own block made under the system`s temporary folder, and nothing of the record is deleted. The tool ran and banked in that form (data/b772_repair_controls.txt) and is not edited, as b762 kept its own for b762 (j); that the reader does not follow a loop variable is a fault of tools/standing/, which (R382)(12) moves under (5) and (7) alone, carried to the next act of the record`s upkeep.",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter (the ferry`s Component 5, data/b772_ferry.txt :155; (R382)(5) [K10]).",
)
NEWLY_B764 = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DELETE-FREE', 'G-DELETES-ONE-BRANCH', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD',
         'G-LOCKGATE-EIGHT', 'G-NOTHING-RAN-AHEAD', 'G-ROOTDRY-READY', 'G-RULE-SCORES-BEFORE-SEAL', 'G-SEAL-VERIFIES', 'G-SEALED-AFTER-COMPONENTS',
         'G-WRITELIST-MIRROR-STATE')
# ### b771's comment on its three, as b771 wrote it (the carry shifting its names): DECLARED and DECLARED_LINES set by hand from b771's probes
# ### (standing-a1 :20, :22, :23 at 01:16:37Z; standing-a2 :38, :80, :127 at 01:21:42Z, and again at 02:30:37Z with the same 25 failing by
# ### name): b763's three, each line read against b771's own state, and G-DELETE-FREE for b771's defect (i). NEWLY the thirteen of
# ### `tools/standing/prelock.py print b771` at 02:38:52Z. b772's set from b772's probes and its pre-lock comparison when they are run.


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
    """the paragraphs of b771's face standing between its blocks: gap[k], the lines after block k up to the next; the lines found by each block's own last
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
         'thirty-four', 'thirty-five', 'thirty-six', 'thirty-seven', 'thirty-eight', 'thirty-nine', 'forty')   # ### b771's: to forty, its summaries past twenty-four; b772's within it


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
    """### b772, from the bank (no count kept by hand): the hook's refusals before this lock counted by kind, against b771's bank, and the kinds
    above b771's count, each one event by [U3] (data/b754_rules.txt (12)). Returns (n, kinds, sentence)."""
    own, prev = _refusal_rows('b772'), _refusal_rows('b771')
    ko, kp = _kinds(own), _kinds(prev)
    kinds = ', '.join('%s %d' % (k, ko[k]) for k in sorted(ko)) or 'NONE'
    pk = ', '.join('%s %d' % (k, kp[k]) for k in sorted(kp)) or 'none'
    if not own:
        return '0', 'NONE', ('The hook refused nothing before this lock (data/b772_hook_refusals.txt absent), so by [U3] no kind stands above '
                             'b771`s count (data/b771_hook_refusals.txt: %s).' % pk)
    rows = '; '.join('%s :%d %s' % (kind, n, t[11:]) for n, t, kind in own)
    above = ', '.join('%s %d against %d' % (k, ko[k], kp.get(k, 0)) for k in sorted(ko) if ko[k] > kp.get(k, 0))
    s = ('The hook refused %d call%s before this lock, each before it ran (data/b772_hook_refusals.txt: %s), counted by kind %s against b771`s '
         'bank`s %s; by [U3] each kind above b771`s count is one event of data/b772_events.txt and takes no letter: %s.'
         % (len(own), '' if len(own) == 1 else 's', rows, kinds, pk, above or 'none above it'))
    return str(len(own)), kinds, s


def summaries():
    """### b772 (the Edit tool, before any run, data/b772_events.txt (59)), from the events bank: the act's summaries of the session, the
    rows of any actor whose head names a SUMMARY or SUMMARIES -- b772 entered each in the host's rows, (7), (26), (30), (34), (39), (46),
    (50), (54), (57) and after, and the reader takes any actor's as b771's did. A row's head is read across its lines, from its tag to the
    first full stop after which most letters of the next thirty characters are small (the body's opening among them); each row counted for
    each summary its head names (a head naming "<WORD> SUMMARIES" by its number word; otherwise one, and one more for each " AND A " in the
    clause naming it). The eighth summary stands in the body of the seat's row (41) alone ("An eighth summary, its boundary at transcript
    :6729"), so BODY_SUMMARIES names it, its phrase read in the row before it is counted. No row is left out by number at b772 (b771's
    reader left out its row (22), a reading of the transcript's stamps; b772's row (22) is [S1]'s controls and names no summary). The count
    read against the chain read's boundaries after the delivery's line by hand before the face is composed (17 at :14563). Returns the
    phrase "<n words> summaries within it (events (a), ..., (z))"."""
    t = open(os.path.join(D, 'b772_events.txt'), encoding='utf-8').read()
    def _row(n_, src_):
        m_ = re.search(r"(?ms)^    \(%d\) .*?(?=^    \(\d+\) |^\S|\Z)" % n_, src_)
        return m_.group(0) if m_ else ''
    FOUND_AFTER_B769 = set()   # ### b772: no row left out by number; the name kept from b771's reader
    # ### b772 (the Edit tool, 2026-11-29T23:13Z, data/b772_events.txt (77)): the eighteenth summary stands in the body of the author's
    # ### row (63) alone ("An eighteenth summary, its boundary at transcript :15275"), as the eighth in (41); the count read against the
    # ### chain read's boundaries by hand before the face is composed: 21, the last at :17646
    BODY_SUMMARIES = {'41': 'An eighth summary, its boundary at transcript :6729', '63': 'An eighteenth summary, its boundary at transcript :15275'}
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
    if DECLARED is None or DECLARED_LINES is None:   # ### b772: the declared arms set from b772's probes before any composition
        print('REFUSED: DECLARED and DECLARED_LINES not set from b772`s probes')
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
    t = t.replace('@@NEWLY@@', 'PENDING (tools/standing/prelock.py print b772 not yet run)' if NEWLY is None else (' '.join('`%s`' % a for a in NEWLY) if NEWLY else 'NONE'))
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
    stale = sorted(set(re.findall(r'b772_registration_(?!%s)[\d-]+' % K.DATE, t)))
    if stale:
        print('REFUSED: a stale face date', stale)
        return 2
    ferry = open(FERRY, encoding='utf-8', newline='').read()
    rows = AM.rows_of('b772')
    row = AM.w_row(ferry, rows, t)
    if t.count(W_ANCHOR) != 1:
        print('REFUSED: the (W) anchor')
        return 2
    if row:
        t = t.replace(W_ANCHOR, row + '\n' + W_ANCHOR)
    regen = AM.regenerate('b772', ferry, t, rows)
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
