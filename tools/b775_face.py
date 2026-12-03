# -*- coding: utf-8 -*-
"""b775_face.py -- THE ACT'S FACE, COMPOSED: b774's sealed face (lines above its lock block) read unedited, the standing paragraphs between b774's
blocks carried by the act shift, the act's own blocks from tools/b775_face_blocks.txt, the field of pre-face commits read from the logs
((R338)(2)(iv)(a)), and the (W) row of the standing composer: the files the ruling's clauses order written, read from the ruling, added to the
list where it does not cover them (b731's (R341)(2)(i)). The carried paragraphs are found by b774's own blocks' first and last lines in b774's
face, no line number kept.
Writes data/b775_registration_<DATE>.txt alone, and only before the lock: it refuses when the face already carries a lock block. Written by the
Write tool from tools/b774_face.py before any run (data/b775_events.txt (166)): its OLD, MAP, PAT, the LOGS comment, FIXES, the summaries reader
widened to a row of several actors, the refusals' two acts, the block file's five fills (the cadence's kind in three places, the defects line
computed from the defects bank, Component 4's rest), and the arms declared before the lock (DECLARED, DECLARED_LINES, NEWLY) from the probes
(data/b775_probe_<part>.txt) and the pre-lock print. b774's own sets stand in tools/b774_face.py, read by nothing here.
### (R385) as amended (data/b775_amendments.json rows 1 and 2): the (W) row and N5's write clause regenerated from the ruling by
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
import b775_worklist as K   # noqa: E402
OLD, NEW = os.path.join(D, 'b774_registration_2026-12-01.txt'), os.path.join(D, 'b775_registration_%s.txt' % K.DATE)   # ### b775: b774's face by its own date, the one data/b774_registration_*.txt git tracks
OLD_BLOCKS, BLOCKS = os.path.join(T, 'b774_face_blocks.txt'), os.path.join(T, 'b775_face_blocks.txt')
FERRY = os.path.join(D, 'b775_ferry.txt')
ORDER = ('HEAD', 'ZERO', 'A', 'B_TOOLS', 'B_LAST', 'C', 'D', 'NEEDLES', 'G2', 'G2_RUN', 'W', 'Z')
KEEP = ('keiper-b725', 'c2-b725', 'detect-b729', 'zq-b730', 'scratch-b724', 'rebuild-b721', 'b732_phase2_frontdoors')
# ### b775 (the Write tool, before any run, data/b775_events.txt (166)): the shift of b774's face by one act (b774 -> b775, b773 -> b774,
# ### R384 -> R385), one pass of one alternation so that no name is shifted twice; tools/standing/ at v1.40.3 by the act's two standing
# ### commits, 0ecb5479 (v1.40.2) and ff7650e6 (v1.40.3), which b775's own blocks say
MAP = {'b774_registration_2026-12-01': 'b775_registration_%s' % K.DATE, 'b774': 'b775', 'b773': 'b774', '(R384)': '(R385)', 'R384': 'R385'}
PAT = re.compile('|'.join(re.escape(x) for x in KEEP + ('b774_registration_2026-12-01', '(R384)', 'R384', 'b774', 'b773')))
# ### b775: the commits before the act's own as (R385)'s SCOPE READ gives them, relay 32599351 (b774's closing step row, at its remote)
# ### and PLACE-papers b8a61c56 (b774's record, at its remote), the worklist's PRE_RELAY and PRE_PP (tools/b775_worklist.py :54 and :53):
# ### the pre-face commits after them
LOGS = ((ROOT, K.PRE_RELAY), (K.PP, K.PRE_PP))
W_ANCHOR = '### No Zeta23 or vendored byte;'
# ### b775 (the Write tool, before the face's first run, data/b775_events.txt (166)): the sentences of b774's face carried between its blocks
# ### read against b775 (scratch gaps775.txt: 119 lines in the gaps) and set where (R385), its amendment rows, the cadence or the standing
# ### route reads otherwise: the pre-run at this act's kind, PAPER by [K29] (`tools/standing/cadence.py show b775`, data/b775_events.txt
# ### (154)): every part run, standing-b2a to standing-b2d among them, tools/standing/'s tree moved since b774's pre-run, where the shift
# ### left b774's six parts and [K27]'s reading; the post-push suite moved by (R385)(8)(d), ratified by the author's word of 2026-12-02 and
# ### entered as amendment row 1, where the shift left the author's word of 2026-12-01 amending (R385); allow.py read at tools/standing/'s
# ### v1.40.3, written by neither standing commit. Read and standing as carried: the read of each remote's head (D); b774's ten committed
# ### part banks (G2); hook.py written by no commit of this act (G2_RUN; 0ecb5479 and ff7650e6 touch VERSION, figplant.py, the checks and
# ### closing templates, prelock.py, prevdry.py and v1402.py, with tools/b775_remote_heads.py and data/b775_standing_dry.txt); the tools block.
FIXES = (
    ('IN THE SIX PARTS THE CADENCE RUNS AT THIS ACT`S KIND (R202)(3), standing-a1, standing-a2, standing-c, standing-b1, standing-b3 AND THE '
     'ACT PART, standing-b2a TO standing-b2d NOT RUN BY [K27] (`tools/standing/cadence.py show b775`), each its own',
     'IN THE TEN PARTS THE CADENCE RUNS AT THIS ACT`S KIND, PAPER BY [K29] (R202)(3), standing-a1, standing-a2, standing-c, standing-b1, '
     'standing-b2a TO standing-b2d, standing-b3 AND THE ACT PART (`tools/standing/cadence.py show b775`), each its own'),
    ('Read pre-push; the post-push suite moved to the deposit act by the author`s word of 2026-12-01 amending (R385), (2), the read of each '
     'remote`s head standing in its place (data/b775_remote_heads.txt).',
     'Read pre-push; the post-push suite moved to the deposit act by (R385)(8)(d), ratified by the author`s word of 2026-12-02 '
     '(data/b775_amendments.json row 1), the read of each remote`s head standing in its place (data/b775_remote_heads.txt).'),
    ('tools/standing/ at v1.40.1 (allow.py written by no commit of this act)',
     'tools/standing/ at v1.40.3 (allow.py written by no commit of this act)'),
    ('-- at this act`s kind by [K27] standing-b2a to standing-b2d, the first half`s four quarters, not run at the pre-run '
     '(`tools/standing/cadence.py show b775`; the probe of standing-b3 :18: the first half, b624 to b658, not recomputed at this act`s kind),',
     '-- at this act`s kind, PAPER by [K29], standing-b2a to standing-b2d, the first half`s four quarters, run at the pre-run and banked for '
     'standing-b3 (`tools/standing/cadence.py show b775`; the probe of standing-b3 :18: the first half, b624 to b658, 35 acts AGREE as the four '
     'quarters banked it),'),
    ('standing-b2a to standing-b2d not run at the pre-run at this act`s kind by [K27],',
     'standing-b2a to standing-b2d run at the pre-run at this act`s kind by [K29],'),
    ('(THE AUTHOR`S WORD OF 2026-12-01 AMENDING (R385), (2); data/b775_amendments.json ROW 1; data/b775_remote_heads.txt).**',
     '((R385)(8)(d), RATIFIED BY THE AUTHOR`S WORD OF 2026-12-02; data/b775_amendments.json ROW 1; data/b775_remote_heads.txt).**'),
)
# ### b775: the block file's three places for the cadence's kind, read by `tools/standing/cadence.py show b775` through the face's block file
# ### and its (W) bank (scratch cadence775_b.txt, 23:28Z; data/b775_events.txt (154)): THE KIND PAPER, the (W) list reaching the papers' new
# ### files ([K29], v1.38.29); every part run at the pre-run, tools/standing/'s tree moved since b774's pre-run
KIND_HEAD = ('PAPER by [K29], the (W) list reaching the papers` new files, every part run at the pre-run because tools/standing/`s tree moved '
             'since b774`s pre-run (7e7a56f52c2e then, f0a70fd10750 now)')
KIND_PARTS = ('standing-a1, standing-a2, standing-c, standing-b1, standing-b2a to standing-b2d, standing-b3 and the act part, all ten')
KIND_SHORT = 'PAPER by [K29]'
# ### b775: Component 4's commits after the cadence's kind was read from the standing kinds (relay 1dea92c3, events (152)) to the face's
# ### tool, each with its step row (data/b775_steps.json rows 133 to 140) and its events row; the face's own commits read from the logs into
# ### the field above (@@PREFACE@@) and from the step bank by its rows after it
C4_REST = (
    'relay 6e8e20a2 -- this face`s block file, the act file`s port and the (W) bank read from the block file, PATTERNS 110, after the hook`s '
    'one WLIST refusal (23:27:52Z; events (153)); the cadence read PAPER by [K29], every part to run at the pre-run; standing-a1 probed, ARMS 0, '
    'its rows of G-NO-SORRY-MAIN banked for standing-a2; standing-a2 moved to the background by the harness and stopped on a carried stub '
    '(events (154)); relay a1f04236 -- the read-first needles set; standing-a2 probed again, failing 32, seven of them beyond b774`s probe, '
    'read at their operands; relay 27108de6 -- that row (events (155), (156)); relay ae3ad67e -- six of the seven ported to this act`s form '
    'with record 1, G-DELETE-FREE left failing on its four lines (events (156)); the record`s kernels route, the kernels read 24, each main '
    'and its tags unmoved against b774`s face (data/b775_kernels_face.json); every part the cadence runs probed, one at a time, standing-c, '
    'standing-b1, standing-b2a to standing-b2d, standing-b3, the act part and standing-a2, the first half`s four quarters banked for '
    'standing-b3, 35 of 35 AGREE; the pre-lock print, NEWLY FAILING 13; the close order`s step [1] and the four standing figures, '
    'CORRESPONDENCE 0 ; README 1 ; PARTNERS 0 ; PINS 0, each AT OR BELOW b774`s (data/b775_standing_figures.txt); relay 7f46d50d -- the '
    'kernels face, the bank hashes and the figures (02:06:52Z; events (157); defects (c`), (d`)); the worklist`s withheld constants set or '
    'named LEFT EMPTY by their clauses and six arms ported from b774`s form, relay 5f506c5b (02:40:04Z; events (158), (159); defect (e`)); '
    'the act part and standing-a2 probed after the port, passing 19 and 52, failing 12 and 26, none withheld, [K1] NONE in every part '
    '(events (160)); relay 9cc8166d -- those rows and the two summaries entered late (03:12:47Z; events (162); defect (f`)); relay '
    '8f95a8cf -- events (164) and (165); relay 807c1387 -- this face`s tool written by the Write tool from b774`s, its six carried sentences, '
    'its five fills and its declared arms set from the probes and the print, committed before its first run (events (166)); its dry and its '
    'composed face read by hand, two sentences of the gate arms` run paragraph set to the probes of events (160), the hook`s second WLIST '
    'refusal, and the refusals line naming each kind above b774`s count by its event row, committed before the next run (events (167), (168)); '
    'relay 9c59dee8 -- those rows; relay fc558108 -- this face written, its hunks against the hand read capture each read (events (169)); the '
    'entry`s needles, 61, and the trail`s, 26, called, each STANDING, the touch bank`s foot and G-TOUCH-READ standing, the guard HELD, the command '
    'bank written (DISPATCHES 0, BRANCH DELETES 0 OF 0, DETACHED RUNS 3, each a scratch run read at its line), [K5]`s bar call clean, the close '
    'order`s step [2] asked, and the score routes` dry refused on a bank b774`s N3 feet named (events (170)); relay 2d1fdf01 -- N3`s feet set to '
    'this act`s banks, b774`s kept beside (events (171); defect (g`)); relay b6125898 -- N2`s step-zero reader read from each bank by its own '
    'form (events (172); defect (h`)); the score routes` dry again, N1 and N3 HELD, N2 REFUTED on defect (a), N5 REFUTED on the sealed tools` '
    'hashes alone, which wait for the seal, as at b774; the ceiling read again before the lock, SPENT 17.89 h, LEFT 22.11 h OF 40 h, WITHIN '
    'THE CEILING; the misses printed again; CHAIN to step 145; relay c071d0dd -- those (events (173)), and the worklist`s C1_CEILING set to it; '
    'relay ba055610 -- that constant and this paragraph; relay 79e37bef -- this face again, its three hunks each read, and [K5]`s bar call '
    'clean; relay c4409b8e -- CHAIN to step 148 (events (174)); the gate`s first run NOT CLEAR on three lines, THE PREV-MODE DRY CLEAR BY THE '
    'MOVE and THE PRE-LOCK COMPARISON`s thirteen each ON THE FACE: the closing`s tags reader in b774`s form over constants this act leaves '
    'empty, two event heads in a form the standing counter does not read, and a defect row citing a line of the refusals bank, each read '
    'at its reader and set; relay eee7ab00 -- those (events (175); defects (i`) to (k`)); relay d5c84000 -- this face again, the bar call '
    'clean; the gate`s second run CLEAR, its banks NOT SATISFIABLE on one phrase of this paragraph, a numeral before its noun, set after '
    'it (events (176); defect (l`)); relay 9ba92094 to 6ac9718c -- the summary of 04:56:50Z, the face`s number words and an event head '
    'read off the summaries reader (events (177), (178); defects (m`), (n`)), and this face again with no count prediction; the gate`s '
    'third run CLEAR and its banks JOINTLY SATISFIABLE, the screens clean; relay 410944a9 -- the gate commit; relay c31480eb -- CHAIN to '
    'it, the guard`s dry and the probe-path refusal, the root`s dry READY True after it (events (179)); relay 12da921c and d94b7041 -- '
    'this face again and the bar call clean, the summary of 05:19:50Z after it (events (180)), and this face once more.')
# ### b775 (the Write tool, 2026-12-03T03:3xZ, before the face's first run; data/b775_events.txt (166)): the arms failing at the pre-run on
# ### real state, declared by name before the lock, each with its reason, set by hand from b775's probes and `tools/standing/prelock.py
# ### print b775` (02:00Z, scratch prelock775a.txt: NEWLY FAILING 13; data/b775_events.txt (157)), every part the cadence runs at this act's
# ### kind probed (standing-a1 23:29:14Z, standing-c 00:23:40Z, standing-b1 00:36:42Z, standing-b2a to standing-b2d 00:45:16Z to 01:16:12Z,
# ### standing-b3 01:27:19Z, the act part 02:42:02Z and standing-a2 02:52:42Z after the port of events (159); events (154), (157), (160)).
# ### b774's nine read again: seven stand (G-AXIOM-CLAIM, G-RULE-RECUT-QUOTE, G-NO-SORRY-MAIN, G-PUSHOUT-COMMITTED, G-ACTROOT-VERIFY,
# ### G-LISTINGS-BEFORE-CLAUSES, G-ACT-CURRENT); G-PP-SCOPE passes (the probe of standing-a2 :74) and G-SISTER-PINS passes (the probe of
# ### standing-c :33). One beyond b774's: G-DELETE-FREE (the probe of standing-a2 :81). Each ground read again at its line at 03:2xZ-03:3xZ
# ### before it was written, every file counted first: the probes of standing-a1 :14-:27, standing-a2 :36-:90 and :124-:137 (its :32 not
# ### read), standing-b3 :10-:37, standing-c :20-:44 and the act part :20-:49; data/b775_standing_figures.txt :1-:20;
# ### tools/standing/fold/checks.tpl :1368-:1391, :1505-:1530 and the arms' lines by a masked search (its :218 not read); tools/b649_checks.py
# ### :450-:455; tools/rule_arms.py :386-:391, :614-:619; tools/act_close.py :299-:328; tools/no_sorry_main.py :1-:14;
# ### tools/standing/deletefree.py by a search; tools/b775_safe.py :446-:455, tools/b775_safe_leanmap.py :390-:417 and
# ### tools/b775_safe_papermap.py :393-:402; tools/acts/b775.py :296-:305 and its :414 by a masked search; the worklist's constants by a
# ### masked search; the files of 38082c81 and 054a13be by git show; the tracked banks data/b77[45]_*cut* (data/b774_middle_cut.txt alone).
# ### G-DELETES-ONE-BRANCH is not declared: as at b773 and b774, it reads the command bank that `record commands` writes before the lock.
# ### NEWLY the thirteen of the print, by name.
DECLARED = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN', 'G-PUSHOUT-COMMITTED', 'G-ACTROOT-VERIFY', 'G-LISTINGS-BEFORE-CLAUSES',
            'G-ACT-CURRENT', 'G-DELETE-FREE')
DECLARED_LINES = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :24); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1803) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction (the probe of standing-a2 :69); this act writes nothing to a kernel ((R385)(11)) and reads each Correspondence row`s axiom profile from the prints at its tag (data/b775_reach.txt), a bank the tool does not read; tools/axiom_claim.py outside (W), no bank rewritten, carried as b774 declared it on its face (tools/b774_face.py :103).",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:617); b757 banked (R367)(8)(i)`s check as data/b757_cut.txt and b774 its middle cut as data/b774_middle_cut.txt, the name its clause gave it (data/b774_clauses.txt :33), neither a paper`s re-cut and neither with a search, so the arm reads \"acts with more cut banks than searches [757, 774]\" (the probe of standing-a2 :39, :128), as b774 declared it (tools/b774_face.py :104). This act banks no cut, no data/b775_*cut* file standing, and no quotation search, each edition written from its delivered text by its keys ((R385)(4)(a)); neither the pattern nor either pushed bank is changed.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1799); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :21, :23; standing-a2 :67), each a file of SIDE-explicit-formula`s SIDEExplicitFormula/C2Field/ folder (the probe of standing-a1 :23: 15 of 15), the fifteen b773 and b774 declared on their faces (tools/b774_face.py :105). This act moves no kernel`s main and writes no kernel file ((R385)(11), N4; the probe of standing-a1 :20), so the count stands at 15; the counter counts the text.",
    "### `G-PUSHOUT-COMMITTED` reads the step-zero commit`s files and ancestry and wants b774`s closing push capture, data/b774_relay_push-b774-closing_push_out.txt, as that commit`s one file (tools/standing/fold/checks.tpl :1694); the capture rides in this act`s step-zero commit 38082c81 among sixteen files (the worklist`s STEPZERO_CARRIED, tools/b775_worklist.py :607; data/b775_stepzero.txt :45-:49), as b773`s and b774`s orders staged their own, so the arm fails at the probe (the probe of standing-a2 :53) and at the pre-run, as b774 declared it (tools/b774_face.py :107); the step-zero commit is not rewritten ((R385)(11)), the arm named as found and not loosened.",
    "### `G-ACTROOT-VERIFY` wants the acts recomputed at commit equal to tools/act_close.py act_figures` range, every number from the chain`s first act to its last row (tools/standing/fold/checks.tpl :1373-:1388, the arm at :1866; tools/act_close.py :305-:326); b770 halted before its root and was entered by route (ii), so data/act_roots.txt holds no b770 row while the range runs to the last row, b774`s, this act`s not yet written: the acts read b659 to b769 and b771 to b774, each AGREE, the boundary`s two lines equal (the probe of standing-b3 :15-:16), and at this act`s kind by [K29] the first half recomputed by standing-b2a to standing-b2d, b624 to b658, 35 of 35 AGREE (:18), against a range that asks b770, so the arm fails at the probe (:28), as b774 declared it on its face (tools/b774_face.py :108); data/act_roots.txt is not rewritten and no row is entered for b770 at this act.",
    "### `G-LISTINGS-BEFORE-CLAUSES` wants the `--merged` listing in the capture before the act`s opening row and the step-zero bank naming it (tools/acts/b775.py :300-:303, the arm`s line :414, which carries b773`s listing time, 2026-11-30T12:03:06Z); b775 lists no branch by --merged and deletes none ((R385) naming no branch to delete and (11) removing no kernel branch; the worklist`s DELETE none, tools/b775_worklist.py :111), and data/b775_stepzero.txt carries its deletes row (:21-:22) and no listing row, so the clause reads that absence and the arm fails (the probe of the act part :31), as b773`s and b774`s did (tools/b774_face.py :109; data/b775_events.txt (147)); the step-zero bank is not given a listing row after the fact, the arm named as found and not loosened.",
    "### `G-ACT-CURRENT` wants data/act_current.json naming this act, its neighbours and its ruling, the chain`s row and parts, the withheld field empty, committed alone at step zero, the files of the worklist`s ACT_CURRENT_COMMIT data/act_current.json alone (tools/standing/fold/checks.tpl :1509-:1527, the arm at :1769; tools/b775_worklist.py :588); b775`s opening row 054a13be carries fifteen files -- data/act_current.json with parts 1, 2 and 4 of the delivery, the preseal bank, the carried worklist, address scan and prepaths tool with their three carry banks, the act file, the hook`s control, the card and the (W) bank -- laid so that no tool of the act ran before its first commit, as b773`s and b774`s opening rows were, its keys equal at that commit by scratch actchk775.py (data/b775_events.txt (5), (145), (147); data/b775_defects.txt (b`)); so the arm fails at the probe (the probe of the act part :43) and at the pre-run, as b774 declared it (tools/b774_face.py :110); the opening row is not rewritten and no push is forced ((R385)(11)), the class owed to the next act that edits the standing tools.",
    "### `G-DELETE-FREE` reads the act`s tools` code, prose stripped, for a delete word, setting apart a cleanup whose first argument is a name the same file bound from tempfile (tools/standing/deletefree.py :5-:7, :48-:85; the arm at tools/standing/fold/checks.tpl :1834); it reads four lines in three of the act`s seventeen tools, tools/b775_safe.py :452, tools/b775_safe_leanmap.py :396 and :415 and tools/b775_safe_papermap.py :399, each an os.remove of a file joined to a folder tempfile.mkdtemp made, in a loop over that folder`s listing before the folder`s own os.rmdir, which the reader sets apart, so the arm fails (the probe of standing-a2 :81), newly against b774`s pre-run (the pre-lock print); the act deleted nothing of the record. The two builders stand byte for byte in the gated repository at 7775b634 ((S)(4); data/b775_events.txt (89)) and the safe tool ran as committed, so no line of the three is edited after its run; tools/standing/ takes no commit beyond the two of (1)(e) and (g); the reader`s widening to a join on a folder it sets apart is owed to the next act that edits the standing tools (data/b775_events.txt (156)).",
    "### b774`s declared `G-SISTER-PINS` passes at this act`s probe (the probe of standing-c :33), the pins figure 0 against b774`s 1 (data/b775_standing_figures.txt :12), no kernel`s pin moved by this act ((R385)(11)): the figure is read against b774`s rows, which carry SIDE-lv-conservation at the toolchain and Mathlib revision this act`s rows carry (data/b775_standing_figures.json :615-:617; data/b775_events.txt (157)); its positive control fails as wanted by (1)(e)`s plant (the probe of standing-c :33, :43).",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter (the ferry`s Component 4, data/b775_ferry.txt :58; (R374)(5) [K10], standing).",
)
NEWLY = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DELETE-FREE', 'G-DELETES-ONE-BRANCH', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD',
         'G-LOCKGATE-EIGHT', 'G-NOTHING-RAN-AHEAD', 'G-ROOTDRY-READY', 'G-RULE-SCORES-BEFORE-SEAL', 'G-SEAL-VERIFIES',
         'G-SEALED-AFTER-COMPONENTS', 'G-WRITELIST-MIRROR-STATE')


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
    """the paragraphs of b774's face standing between its blocks: gap[k], the lines after block k up to the next; the lines found by each block's own last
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
         'forty-three', 'forty-four', 'forty-five', 'forty-six', 'forty-seven', 'forty-eight', 'forty-nine', 'fifty', 'fifty-one',
         'fifty-two', 'fifty-three', 'fifty-four', 'fifty-five', 'fifty-six', 'fifty-seven', 'fifty-eight', 'fifty-nine', 'sixty')   # ### b775: to sixty, its summaries past fifty
# ### b775 (the Edit tool, 2026-12-03, events (178)): to ninety-nine, the face's write of 05:00:18Z printing its sixty-first summary as a figure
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


ABOVE_EVENTS = {'WLIST': '168'}   # ### [U3]: each refusal kind above b774's count, the row of data/b775_events.txt that enters it


def refusals():
    """### b775, from the bank (no count kept by hand): the hook's refusals before this lock counted by kind, against b774's bank, and the kinds
    above b774's count, each one event by [U3] (data/b754_rules.txt (12)). Returns (n, kinds, sentence). Each row read by its time and kind
    alone; no other field of a row is printed."""
    own, prev = _refusal_rows('b775'), _refusal_rows('b774')
    ko, kp = _kinds(own), _kinds(prev)
    kinds = ', '.join('%s %d' % (k, ko[k]) for k in sorted(ko)) or 'NONE'
    pk = ', '.join('%s %d' % (k, kp[k]) for k in sorted(kp)) or 'none'
    if not own:
        return '0', 'NONE', ('The hook refused nothing before this lock (data/b775_hook_refusals.txt absent), so by [U3] no kind stands above '
                             'b774`s count (data/b774_hook_refusals.txt: %s).' % pk)
    rows = '; '.join('%s :%d %s' % (kind, n, t[11:]) for n, t, kind in own)
    above_k = [k for k in sorted(ko) if ko[k] > kp.get(k, 0)]
    # ### b775 events (168): each kind above b774's count named by its event row, the row read in the events bank and refused where it is
    # ### absent or does not name the kind beside a refusal
    ev_t = open(os.path.join(D, 'b775_events.txt'), encoding='utf-8').read().replace(chr(13), '')
    bodies = dict((m.group(1), m.group(2)) for m in EVENT_ROW.finditer(ev_t))
    for k in above_k:
        e = ABOVE_EVENTS.get(k)
        if not e or k not in bodies.get(e, '') or 'REFUS' not in bodies.get(e, '').upper():
            sys.exit('REFUSED: the kind %s stands above b774`s count (%d against %d) with no event row of data/b775_events.txt naming it '
                     '(ABOVE_EVENTS %r) -- NOTHING WRITTEN' % (k, ko[k], kp.get(k, 0), e))
    above = ', '.join('%s %d against %d (events (%s))' % (k, ko[k], kp.get(k, 0), ABOVE_EVENTS[k]) for k in above_k)
    s = ('The hook refused %d call%s before this lock, each before it ran (data/b775_hook_refusals.txt: %s), counted by kind %s against b774`s '
         'bank`s %s; by [U3] each kind above b774`s count is one event of data/b775_events.txt and takes no letter: %s.'
         % (len(own), '' if len(own) == 1 else 's', rows, kinds, pk, above or 'none above it'))
    return str(len(own)), kinds, s


# ### b775: an events row of one actor or of several ("THE SEAT'S AND THE HOST'S", "THE SEAT'S, THE HARNESS'S AND THE HOST'S"), b774's
# ### reader taking one actor alone, which would leave every row of several actors uncounted
EVENT_ROW = re.compile(r"(?ms)^    \((\d+)\) THE [A-Z']+(?:(?:,| AND) THE [A-Z']+)* \[[^\]]*\]: (.*?)(?=^    \(\d+\) |^\S|\Z)")
# ### b775: a row whose head names its summaries in a plural with no number word, its count read from the boundaries its body lists, each
# ### ":<line> (<time>Z)": events (17), THE SUMMARIES of step zero, five (:90448, :91177, :92193, :93076 and :93923)
BODY_COUNTS = {'17': 5}


def summaries():
    """### b775 (the Write tool, before any run, data/b775_events.txt (166)), from the events bank: the act's summaries of the session, the
    rows of any actor or actors whose head names a SUMMARY or SUMMARIES. A row's head is read across its lines, from its tag to the first
    full stop after which most letters of the next thirty characters are small (the body's opening among them); each row counted for each
    summary its head names (a head naming "<WORD> SUMMARIES" by its number word; a row of BODY_COUNTS by the boundaries its body lists, the
    count refused where the body lists another number; otherwise one, and one more for each " AND A " in the clause naming it). The count
    read against the chain read's boundaries after the delivery's first word (:90302) by hand before the face is composed: 56 at its
    commit, :90448 to :128155 (scratch chain775_s44.txt), each with its row (events (166) the last); 57 at events (168), to :128540
    (scratch chain775_s45.txt), events (167) the last.
    Returns (the phrase "<n words> summaries within it (events (a), ..., (z))", n, the rows with their counts)."""
    t = open(os.path.join(D, 'b775_events.txt'), encoding='utf-8').read().replace(chr(13), '')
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
    """### b775 (the Write tool, before any run, data/b775_events.txt (166)): the defects line of the block file's (0), in b774's form
    (tools/b774_face_blocks.txt :51), computed from data/b775_defects.txt: each lettered row by its head, "(letter) <ACTOR> [CLAIM|CLOSE ;
    NEW|REPEAT <act> (<letter>)]:", counted by tag, by actor and by NEW or REPEAT, every REPEAT with the class its tag names; and the class a
    carried constant read with its previous meaning read from each row's own FOR THE MEASURE sentence by the rule the record reads it
    (tools/acts/b775.py _measure_r378: "the class of a carried constant", not after "not " or "beside ", case-blind), a lettered row with no
    such sentence refused, a lettered row the head pattern does not read refused. An apostrophe in a letter or a tag printed as a backtick."""
    t = open(os.path.join(D, 'b775_defects.txt'), encoding='utf-8').read().replace(chr(13), '')
    heads = re.findall(r"(?m)^    \([a-z]'*\) THE ", t)
    out = []
    for r in re.split(r"(?m)^(?=    \([a-z]'*\) )", t):
        m = re.match(r"^    \(([a-z]'*)\) (THE [A-Z' ]+?) \[(CLAIM|CLOSE) ; (NEW|REPEAT ([^\]]+))\]: ", r)
        if not m:
            continue
        fm = re.search(r'FOR THE MEASURE: (.+?)(?: The defective step|$)', ' '.join(r.split()))
        if not fm:
            raise SystemExit('REFUSED: defect (%s) carries no FOR THE MEASURE sentence' % m.group(1))
        out.append(dict(l=m.group(1), actor=m.group(2), tag=m.group(3), kind=m.group(4).split()[0], ref=(m.group(5) or '').strip(),
                        cc=bool(re.search(r'(?<!not )(?<!beside )the class of a carried constant', fm.group(1), re.I))))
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
    cc = [d for d in out if d['cc']]
    cc_s = ('each row`s FOR THE MEASURE sentence read for the class a carried constant read with its previous meaning, by the rule the record '
            'reads it (tools/acts/b775.py, _measure_r378): %s' % ('none names it' if not cc else '%d (%s)' % (len(cc), ', '.join(L(d['l']) for d in cc))))
    return ('Defects %s-%s are entered (`b775_defects.txt`, %d rows), each before this lock, each tagged CLAIM or CLOSE and NEW or REPEAT: '
            'CLAIM %d %s, CLOSE %d, %s, NEW %d %s, REPEAT %d (%s); %s.'
            % (L(out[0]['l']), L(out[-1]['l']), n, len(claim), lst(claim), n - len(claim), actor_s, len(new), lst(new), len(rep), rep_s, cc_s))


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
    if DECLARED is None or DECLARED_LINES is None:   # ### b775: the declared arms set from b775's probes before any composition
        print('REFUSED: DECLARED and DECLARED_LINES not set from b775`s probes')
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
    t = t.replace('@@NEWLY@@', 'PENDING (tools/standing/prelock.py print b775 not yet run)' if NEWLY is None else (' '.join('`%s`' % a for a in NEWLY) if NEWLY else 'NONE'))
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
    stale = sorted(set(re.findall(r'b775_registration_(?!%s)[\d-]+' % K.DATE, t)))
    if stale:
        print('REFUSED: a stale face date', stale)
        return 2
    ferry = open(FERRY, encoding='utf-8', newline='').read()
    rows = AM.rows_of('b775')
    row = AM.w_row(ferry, rows, t)
    if t.count(W_ANCHOR) != 1:
        print('REFUSED: the (W) anchor')
        return 2
    if row:
        t = t.replace(W_ANCHOR, row + '\n' + W_ANCHOR)
    regen = AM.regenerate('b775', ferry, t, rows)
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
