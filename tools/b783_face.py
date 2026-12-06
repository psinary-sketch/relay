# -*- coding: utf-8 -*-
"""b783_face.py -- THE ACT'S FACE, COMPOSED: b775's sealed face (lines above its lock block) read unedited, the last face any act wrote
(tools/b783_worklist.py B711_FACE; b776 to b782 composed none), the standing paragraphs between b775's blocks carried by the act shift, the
act's own blocks from tools/b783_face_blocks.txt, the field of pre-face commits read from the logs ((R338)(2)(iv)(a)), and the (W) row of the
standing composer: the files the ruling's clauses order written, read from the ruling, added to the list where it does not cover them (b731's
(R341)(2)(i)). The carried paragraphs are found by b775's own blocks' first and last lines in b775's face, no line number kept.
Writes data/b783_registration_<DATE>.txt alone, and only before the lock: it refuses when the face already carries a lock block. Written by the
Write tool from tools/b775_face.py before any run (data/b783_events.txt, the row of its commit): its OLD, MAP, PAT, LOGS and FIXES; the
refusals' two acts, b783 against b782, each kind above b782's count named by its event rows; the summaries reader with a row that restates a
summary another row counts set apart (SKIP_ROWS); the defects reader taking a row with no FOR THE MEASURE sentence, (R393) ordering no
measure and the record reading the rows so (tools/acts/b783.py _measure_b783); the block file's fills (the cadence's kind in three places, the
defects line computed from the defects bank, Component 5's rest); and the arms declared before the lock (DECLARED, DECLARED_LINES, NEWLY) from
the probes (data/b783_probe_<part>.txt) and the pre-lock print. Each of KIND_HEAD, KIND_PARTS, KIND_SHORT, C4_REST, DECLARED, DECLARED_LINES
and NEWLY stands None until set from its read, and the face is refused while one does. b775's own sets stand in tools/b775_face.py, read by
nothing here.
### (R393) as amended (data/b783_amendments.json row 1): the (W) row and N5's write clause regenerated from the ruling by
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
import b783_worklist as K   # noqa: E402
ACT, PREV = 'b783', 'b782'
OLD, NEW = os.path.join(D, 'b775_registration_2026-12-02.txt'), os.path.join(D, 'b783_registration_%s.txt' % K.DATE)   # ### b783: b775's face by its own date, the worklist's B711_FACE
OLD_BLOCKS, BLOCKS = os.path.join(T, 'b775_face_blocks.txt'), os.path.join(T, 'b783_face_blocks.txt')
FERRY = os.path.join(D, 'b783_ferry.txt')
ORDER = ('HEAD', 'ZERO', 'A', 'B_TOOLS', 'B_LAST', 'C', 'D', 'NEEDLES', 'G2', 'G2_RUN', 'W', 'Z')
KEEP = ('keiper-b725', 'c2-b725', 'detect-b729', 'zq-b730', 'scratch-b724', 'rebuild-b721', 'b732_phase2_frontdoors')
# ### b783 (the Write tool, before any run): the shift of b775's face to b783 (b775 -> b783, b774 -> b782, b776 -> b784, R385 -> R393), one
# ### pass of one alternation so that no name is shifted twice; b776 to b782 wrote no face, so the carried paragraphs' sentences that name
# ### b774's objects are read against b782's banks in the dry and set by FIXES where b782 has no such object
MAP = {'b775_registration_2026-12-02': 'b783_registration_%s' % K.DATE, 'b775': 'b783', 'b774': 'b782', 'b776': 'b784',
       '(R385)': '(R393)', 'R385': 'R393'}
PAT = re.compile('|'.join(re.escape(x) for x in KEEP + ('b775_registration_2026-12-02', '(R385)', 'R385', 'b775', 'b774', 'b776')))
# ### b783: the commits before the act's own as (R393)'s SCOPE READ gives them, relay 9c19a0d2 (b782's closing step row, at its remote)
# ### and PLACE-papers 5570925e (b782's last papers commit, at its remote), the worklist's PRE_RELAY and PRE_PP (tools/b783_worklist.py :66
# ### and :65): the pre-face commits after them
LOGS = ((ROOT, K.PRE_RELAY), (K.PP, K.PRE_PP))
W_ANCHOR = '### No Zeta23 or vendored byte;'
# ### b783: the sentences of b775's face carried between its blocks, read against b783 in the dry and set where (R393), its amendment row,
# ### the cadence or the standing route reads otherwise; set before the face's first write
# ### b783, Component 5 (the Edit tool, 2026-12-06T17:0xZ, after the dry of 16:56Z on 358b866b and before the face's first write): the
# ### carried sentences the dry printed with b775's objects shifted to b783's names where b783's record reads otherwise, each target one
# ### line of the shifted text and found once (scratch carriedof783.py, facedry783a.txt): (G1)'s components, b775's 0 to 4 with 4 its
# ### close (data/b775_ferry.txt :54-:58), b783's 0 to 5 (data/b783_ferry.txt :127-:132); the post-push suite's move, (R385)(8)(d)
# ### and b775's word of 2026-12-02 shifted to (R393), which has no (8)(d), where b783's is amendment row 1 on the author's answer of
# ### 03:14:11Z (data/b783_author_answers.txt :7), in (G2)'s head and its foot; the freeze, b774's face shifted to b782's, which b782
# ### never wrote, where the freeze reads b775's (data/b783_events.txt (105)); the figure arms' reference, b775's figures by the act
# ### module's six overrides (events (117)); the long-phase arm's banks, b775's ten against b775's root by override 4115dec6ec1b (events
# ### (131)); tools/standing/'s version, v1.40.5 (allow.py, hook.py and arms.py unchanged since b782's close 9c19a0d2, VERSION alone
# ### moved among the four, git diff --stat, read only). No text set here carries a token g2_names counts. b783, Component 5 (the Edit
# ### tool, 2026-12-06): v1.40.6 at 1d53344b (amendment row 2: pushcheck.py, standingdry.py and VERSION; allow.py, hook.py and arms.py
# ### still untouched); (the Edit tool, 2026-12-06T22:1xZ) v1.40.7 at f7cf81bd (amendment row 3: pushcheck.py and VERSION; the same three
# ### still untouched).
FIXES = (
    ('COMPONENTS 0-3 AND COMPONENT 4`S BANKS', 'COMPONENTS 0-4 AND COMPONENT 5`S BANKS'),
    ('by (R393)(8)(d), ratified by the author`s word of 2026-12-02 (data/b783_amendments.json row 1)',
     'by amendment row 1, on the author`s answer of 2026-12-06T03:14:11Z to the question of data/b783_put_1.json (data/b783_amendments.json row 1)'),
    ('is a standing arm -- carried from b782`s face, b782`s own arms',
     'is a standing arm -- carried from b775`s face, the last face an act wrote, b776 to b782 having composed none, b775`s own arms'),
    ('### over b782`s banks not carried but by name', '### over b775`s banks not carried but by name'),
    ('against b782`s figures by b703`s predicate',
     'against b775`s figures, the last banked, b776 to b782 having banked none (data/b783_events.txt (117)), by b703`s predicate'),
    ('prev_longest over b782`s ten', 'prev_longest over b775`s ten'),
    ('each against the sha256 b782`s root names;',
     'each against the sha256 b775`s root names (the act module`s override 4115dec6ec1b, b782 having run no pre-run; data/b783_events.txt (131));'),
    ('tools/standing/ at v1.40.3 (allow.py written by no commit of this act)',
     'tools/standing/ at v1.40.7 (allow.py written by no commit of this act, its blob unchanged since b782`s close)'),
    ('((R393)(8)(d), RATIFIED BY THE AUTHOR`S WORD OF 2026-12-02; data/b783_amendments.json ROW 1; data/b783_remote_heads.txt)',
     '(AMENDMENT ROW 1, ON THE AUTHOR`S ANSWER OF 2026-12-06T03:14:11Z; data/b783_amendments.json ROW 1; data/b783_remote_heads.txt)'),
)
# ### b783: the block file's three places for the cadence's kind, read by `tools/standing/cadence.py show b783`; set before the first run
# ### b783, Component 5 (the Edit tool, 2026-12-06T16:5xZ, before any run of this tool): the cadence's show of 16:25:07Z (data/b783_events.txt
# ### (133)): THE KIND PAPER by [K29], the (W) list reaching phase1.5/method/THE_METHOD_CANON.md; the pre-run's ten parts each RUN, b782
# ### having committed no pre-run bank of standing-c to standing-b3, standing-a1, standing-a2 and the act part keeping their place; in the
# ### previous act's mode three RUN and seven NOT RUN, not a sitting, that pass moved to the deposit act by amendment row 1
KIND_HEAD = ('PAPER by [K29], the (W) list reaching a paper`s path (PLACE-papers/phase1.5/method/THE_METHOD_CANON.md, the line of [X]), every '
             'part run at the pre-run because b782 committed no pre-run bank of standing-c to standing-b3, standing-a1, standing-a2 and the act part '
             'keeping their place, and in the previous act`s mode standing-a1, standing-a2 and the act part run and the seven others not, not a '
             'sitting, that pass moved to the deposit act by amendment row 1')
KIND_PARTS = ('standing-a1, standing-a2, standing-c, standing-b1, standing-b2a to standing-b2d, standing-b3 and the act part, all ten')
KIND_SHORT = 'PAPER by [K29]'
# ### b783: Component 5's commits from the record block to this face's tool, each with its step row and its events row; set before the first run
# ### b783, Component 5 (the Edit tool, before any run): the commits after this tool's block file to this face's writing, each in the face's
# ### field and on its step row; set again with their hashes before the face is written where a later commit stands
C4_REST = ('the (W) list banked again from the block file after one refusal of the hook (events (133)); relay 358b866b -- this face`s tool with '
           'its constants, its block file, the entry`s needles, the (W) bank and events (132) and (133), committed before any run of the tool '
           '(16:54:57Z; events (134)); relay 16d38767 -- the tool`s carried sentences set after its first dry, nine FIXES (17:03:51Z; events '
           '(135)); the face written, its needles 42 and 23 standing, the guard held, the command bank written and the scores dry reading N5 '
           'REFUTED on the command bank`s host folders (events (135); defect (o)); relay 830293f3 and b2a155e5 -- the command bank`s profile mask '
           'by an override of the commands route`s text write, widened to the cut stub of the Users folder and the folder`s name alone '
           '(17:40:14Z, 17:44:53Z; events (137), (138); defect (o)); relay e4ffbc0a -- part 2`s bank backticked in the face`s (W) table and the '
           'list banked again, the command banks clean, the guard pair and the needle calls (17:52:35Z; events (139)); relay 55c49115 -- this '
           'constant set to the commits after its tool (17:54:46Z; events (140)); relay 6e8c669a -- the face written again and the scores dry on '
           'it (18:02:55Z; events (141)); relay 9ae9b00a -- the step rows, the relay pushed and read back at its remote (18:04:17Z; events '
           '(142)); relay 2754c1ee -- the closing`s counter line and the gate`s pre-lock override reading an actor list, its standing pattern '
           'carried (18:22:47Z; events (143); defect (p)); relay 6387ed3c -- the satisfiability spec, the closing, the report and the arms` '
           'constants ported to b783`s banks, the spec`s previous face read at b775`s, the face`s row of b782`s gates set with no numeral before '
           'its noun (19:13:50Z; events (144) to (146); defects (q) to (s)); relay 58df6e66 -- this constant set to the commits after its tool '
           '(19:16:10Z; events (147)); relay 7d54c8ba -- the face written again on the ported module (19:18:32Z; events (148)); relay 1a26afb5 '
           '-- the report`s helper bound by assignment after the gate`s report dry (19:23:25Z; events (149)); relay ad23470e -- the spec`s push '
           'branches and tags caps set to b775`s face with SIDE-fano-darkness in it (19:32:58Z; events (150); defect (t)); relay ffbed07d -- the '
           'gate`s commit, the gate`s banks jointly satisfiable (19:38:11Z; events (151)); the gated push refused on this face written again '
           'after its push, nothing pushed (19:39:57Z; defect (u)); relay 9b1684ea and 835a18ed -- the refusal entered with its capture, and '
           'the step rows (19:46:17Z, 19:47:24Z; events (151)); relay 898652be -- the question on this face`s form and the author`s answer, '
           '"Repair the rule before the lock (Recommended)" (19:59:43Z; events (152); defect (v)); relay 317919ec -- the second answer, "Both '
           'changes in v1.40.6 (Recommended)", amendment row 2 and the planted control of v1.40.6, committed before its first run (20:11:51Z; '
           'events (153)); relay b44c5bd3 -- the worklist`s closing version (20:17:26Z; events (154)); relay 1d53344b -- the standing repair '
           'v1.40.6 with its standing dry appended (20:21:46Z; events (155)); relay 5bf9d467 -- its control banked AS WANTED and the act '
           'module`s rows set to two standing changes (20:26:25Z; events (155)); relay 5c43cd63, d9462bca and c60b0f85 -- the worklist`s '
           'second standing row, this tool`s rows and the face written again at v1.40.6 (20:30:30Z-20:36:15Z; events (156) to (158)); relay '
           '1e553afd, 0714c4f6 and 96c09d22 -- the gate`s commit and its step rows, the relay pushed at 96c09d22 (20:45:11Z-20:48:18Z; events '
           '(159)); relay 0b15a431, 09634e85, 7c065b46 and 8b48dc26 -- the root`s dry, the limit kind entered and the face written again twice '
           '(20:59:10Z-21:08:14Z; events (160) to (162); defect (w)); relay 11d7d6fb, fe94d9dc and ad8ccfa6 -- the gate`s two commits and the '
           'root`s dry ready (21:14:30Z-21:18:16Z; events (163)); relay ee7b7cbd and 6dfc4bb5 -- the lock gate refusing the lock on the late '
           'repair, nothing locked (21:22:53Z, 21:24:07Z; events (164); defect (x)); relay c6b77b92 -- the gated push refused on the gate`s '
           'banks written again whole, nothing pushed (21:26:42Z; events (165); defect (y)); the question of data/b783_put_4.json and the '
           'author`s answer of 21:30:23Z, option 1 with two conditions; relay 9df18c3b and 5f31d006 -- amendment row 3, the list of the banks '
           'written whole before the lock taken from the tools` routes and banked, thirty of sixty-eight, and the v1.40.7 control committed '
           'before the repair (21:46:53Z, 21:49:43Z; events (166), (167)); relay 6f2abc78 -- the worklist`s closing version (21:54:27Z; events '
           '(167)); relay f7cf81bd -- the standing repair v1.40.7 with its standing dry appended (21:57:43Z; events (168)); relay 63c1cbb9 -- '
           'its control banked AS WANTED (21:59:35Z; events (168)); relay aeb8cb2c -- the worklist`s third standing row (22:03:28Z; events '
           '(168)); the act module`s rows set to three standing changes and the lock gate`s lift of 1d53344b and f7cf81bd alone, with this '
           'constant set again (events (168)); and each commit after it to this face`s writing -- this '
           'constant set again, the step rows, the gate`s commits and the relay`s push -- each in the field above and on its step row '
           '(data/b783_steps.json) with its events row.')   # ### b783, Component 5 (the Edit tool, 2026-12-06, after 5bf9d467): the commits 58df6e66 to 5bf9d467 named by their hashes; (after the gate's runs of 18:27Z-18:31Z): the commits 55c49115 to 6387ed3c
# ### b783: the arms failing at the pre-run on real state, declared by name before the lock, each with its reason, set by hand from b783's
# ### probes and `tools/standing/prelock.py print b783`; NEWLY the print's list by name
# ### b783, Component 5 (the Edit tool, before any run): from the probes of standing-a1, standing-a2 (its run of 16:11:06Z), standing-b3 and
# ### the act part (data/b783_events.txt (105), (118), (126), (132)), each predicate read at its line: standing-a2's eight on the record as it
# ### stands, standing-b3's one and the act part's three that a step before the lock does not reach (G-ROWGEN-STEPZERO, its route barred by
# ### (R393)(15); G-LISTINGS-BEFORE-CLAUSES and G-ACT-CURRENT, as b774 and b775 declared them). The act part's other ten read steps not yet
# ### made before the lock (the gate's dry step, the closing dry, the rootdry, the guard, this face, the entry, the root, the trail), and
# ### G-DELETES-ONE-BRANCH reads the command bank `record commands` writes before the lock, as at b773, b774 and b775: none declared.
# ### NEWLY the fifteen of scratch prelockvs783.py's compare against b775's lists (events (132)), by name.
DECLARED = ('G-AXIOM-CLAIM', 'G-RULE-RECUT-QUOTE', 'G-NO-SORRY-MAIN', 'G-PUSHOUT-COMMITTED', 'G-ACTROOT-VERIFY', 'G-LISTINGS-BEFORE-CLAUSES',
            'G-ACT-CURRENT', 'G-DELETE-FREE', 'G-PP-SCOPE', 'G-ROWGEN-STEPZERO', 'G-PRIOR-CLOSED-PUSHED', 'G-RULE-CLOSING-DRY')
DECLARED_LINES = (
    "### `G-AXIOM-CLAIM` reads 0 claims (tools/axiom_claim.py at standing-a1: CONTRADICTED 0, UNVERIFIABLE 0, VERIFIED 0, UNBOUND 0, MENTION 0; the probe of standing-a1 :24); its predicate (tools/b649_checks.py :452-:454, carried; the arm at tools/standing/fold/checks.tpl :1803) asks at least one row as well as none CONTRADICTED, so it fails on the empty reading, not on a contradiction (the probe of standing-a2 :69); this act reads each new statement`s axioms from the prints at its tag (data/b783_axiom_prints.txt), a bank the tool does not read; tools/axiom_claim.py outside (W), no bank rewritten, carried as b774 and b775 declared it (tools/b775_face.py :144).",
    "### `G-RULE-RECUT-QUOTE` counts every data/b<act>_*cut.txt as a cut bank of a paper`s re-cut (tools/rule_arms.py :389) and wants a quotation-search bank for each (:614-:620); b757`s data/b757_cut.txt and b774`s data/b774_middle_cut.txt, as b774 and b775 declared them, and this act`s data/b783_second_cut.txt, the name (R393)(4) gives its bank (data/b783_ferry.txt :17), none a paper`s re-cut and none with a search, so the arm reads \"acts with more cut banks than searches [757, 774, 783]\" (the probe of standing-a2 :39, :128). This act writes no paper ((R393)(15)) and banks no quotation search; neither the pattern nor a pushed bank is changed, and the bank keeps the name its clause gives it.",
    "### `G-NO-SORRY-MAIN` wants each kernel`s remote main, its clone`s HEAD and its local main equal and no token `sorry` outside comments and strings in any file a lean_lib of its main reaches, any hit failing the arm (tools/no_sorry_main.py :4-:11; the arm at tools/standing/fold/checks.tpl :1799); it reads 23 kernels, pairs unequal 0, sorry in code 15 (the probe of standing-a1 :21, :23; standing-a2 :67), each a file of SIDE-explicit-formula`s SIDEExplicitFormula/C2Field/ folder (the probe of standing-a1 :23: 15 of 15), the fifteen b773, b774 and b775 declared on their faces (tools/b775_face.py :146). This act moved three kernels` mains by fast-forward to the tags of (5), each new file built with no sorry warning at each of the eight reads (data/b783_dispatch_rows.json), and wrote no file of the C2Field folder, so the count stands at 15; the counter counts the text.",
    "### `G-PUSHOUT-COMMITTED` reads the step-zero commit`s files and ancestry and wants b782`s closing push capture, data/b782_relay_push-b782-closing_push_out.txt, as that commit`s one file (tools/standing/fold/checks.tpl :1694); b782 wrote its closing push into its pre-root capture, data/b782_relay_push-b782-preroot_push_out.txt, the old bytes a prefix of the new, and that capture rides in this act`s opening row e5064199 among seventeen files, the author`s word of step zero naming it one of the two items b782 left (data/b783_stepzero.txt :21; data/b783_author_words_preseal.txt :5), so the arm fails at the probe (the probe of standing-a2 :53) and at the pre-run, as b774 and b775 declared it (tools/b775_face.py :147); the opening row is not rewritten ((R393)(15)), the arm named as found and not loosened.",
    "### `G-ACTROOT-VERIFY` wants the acts recomputed at commit equal to tools/act_close.py act_figures` range, every number from the chain`s first act through this act`s own row where it stands (tools/standing/fold/checks.tpl :1373-:1388, the arm at :1866); b770 halted before its root and was entered by route (ii), so data/act_roots.txt holds no b770 row, and this act`s root is close step [14], after the pre-run: the acts read b659 to b769 and b771 to b782, each AGREE, the boundary`s two lines equal (the probe of standing-b3 :15-:16), b783`s read None (:17), and the first half recomputed by standing-b2a to standing-b2d, b624 to b658, 35 of 35 AGREE (:18), against a range that asks b770 and b783, so the arm fails at the probe (:28), as b774 and b775 declared it for b770 (tools/b775_face.py :148); data/act_roots.txt is not rewritten and no row is entered for b770 at this act.",
    "### `G-LISTINGS-BEFORE-CLAUSES` wants the `--merged` listing in the capture before the act`s opening row and the step-zero bank naming it (the act module`s override b9b9aa5e49ff, tools/acts/b783.py :567, its description naming an earlier act`s listing at 12:03:06Z); b783 lists no branch by --merged and deletes none ((R393) naming no branch to delete and (15) removing no kernel branch; the worklist`s DELETE and KERNEL_DELETES empty), and data/b783_stepzero.txt carries its deletes row (:18) and no listing row, so the clause reads that absence and the arm fails (the probe of the act part :31), as b773`s, b774`s and b775`s did (tools/b775_face.py :149); the step-zero bank is not given a listing row after the fact, the arm named as found and not loosened.",
    "### `G-ACT-CURRENT` wants data/act_current.json naming this act, its neighbours and its ruling, the chain`s row and parts, the withheld field empty, committed alone at step zero, the files of the worklist`s ACT_CURRENT_COMMIT data/act_current.json alone (tools/standing/fold/checks.tpl :1509-:1527, the arm at :1769); b783`s opening row e5064199 carries seventeen files, data/act_current.json with the files laid beside it so that no tool of the act ran before its first commit (data/b783_events.txt (12); data/b783_defects.txt (b)), as b773`s, b774`s and b775`s opening rows did, so the arm fails at the probe (the probe of the act part :43) and at the pre-run, as b774 and b775 declared it (tools/b775_face.py :150); the opening row is not rewritten and no push is forced ((R393)(15)), the class owed to the next act that edits the standing tools.",
    "### `G-DELETE-FREE` reads the act`s tools` code, prose stripped, for a delete word, setting apart a cleanup whose first argument is a name the same file bound from tempfile (tools/standing/deletefree.py :5-:7, :48-:85; the arm at tools/standing/fold/checks.tpl :1834); it reads one line of the act`s tools, tools/b783_fano.py :143, an os.remove of the olean the seat`s build of SIDE-fano-darkness writes into the act`s run folder outside the kernel`s tree, before the build writes it again ((R393)(4)(k)), a folder not bound from tempfile, so the arm fails (the probe of standing-a2 :81), failing at b775`s pre-run as well on b775`s own tools (tools/b775_face.py :151); the act deleted nothing of the record and no file of a kernel. The fano tool ran as committed at relay 1726a4b3 and its bank stands (data/b783_fano_prints.txt), so the line is not edited after its run; the reader`s widening is owed to the next act that edits the standing tools.",
    "### `G-PP-SCOPE` wants the papers` changed files on main since the pre-act head 5570925e within the act`s list, FINDINGS.md and OPEN_TRAILS.md among them, and no rename (tools/standing/fold/checks.tpl :1408-:1412; its description the act module`s section 59, tools/acts/b783.py :2065); the changed files read BIBLIOGRAPHY.md, OPEN_TRAILS.md and phase1.5/method/THE_METHOD_CANON.md, 3 within the allowed 6 (the probe of the act part), and FINDINGS.md takes the entry at close step [12], after the pre-run, so the arm fails at the probe (the probe of standing-a2 :74) and at the pre-run, newly against b775`s pre-run, whose papers` commits had written FINDINGS before its lock, as b774 declared it on its face (tools/b774_face.py :106); it reads true at the closing`s pre-push suite, after the entry.",
    "### `G-ROWGEN-STEPZERO` wants the rowgen route`s step-zero bank, data/b783_rowgen_stepzero.txt, printing CONSTELLATION EXIT 0 ; ROWGEN DIFF EXIT 0 ; TABLES 19 ; RE-POINTED 8 (tools/standing/fold/checks.tpl :915-:916, the arm at :1723); the route reads nineteen tables, one of them a file of phase1.5/method beyond THE_METHOD_CANON.md (data/b775_rowgen_stepzero.txt :12), which (R393)(15) opens none of, so the route is not run and no bank of it stands, and the arm fails (the probe of the act part :28), newly against b775`s pre-run, where the route ran (data/b783_events.txt (131)); the route is not narrowed to pass it and the file is not opened.",
    "### `G-PRIOR-CLOSED-PUSHED` wants b782`s trail record on OPEN_TRAILS in the form every head takes, \"### b782 — lane two\", and b782`s root in the chain (the act module`s section 60, tools/acts/b783.py :2084); b782 closed at relay 9c19a0d2 with its root 8d421394 chained from 65c3da24 (data/act_roots.txt :161), and OPEN_TRAILS at the papers` 8d3dfa06 holds no trail head of b776 to b782, the last b775`s at :20191 (data/b783_events.txt (102)), so the arm reads the record as it stands and fails (the probe of standing-a2 :89), newly against b775`s pre-run; no trail head is written for an earlier act at this act, the arm not loosened.",
    "### `G-RULE-CLOSING-DRY` reads the gate banks from b675 and wants each act`s closing dry-run step CLEAN (tools/rule_arms.py :524-:530, the arm at :672); it reads 108, failing 7, b776 to b782, each closing by its record close with no closing dry-run step (the probe of standing-a2 :33, :123), this act`s not yet required, its gate at step [5]; newly against b775`s pre-run, whose range ended at b775; the seven acts` pushed banks are not rewritten.",
    "### The four figure arms and `G-SISTER-PINS` pass at this act`s probe (the probe of standing-c :30-:33, :43), each read against b775`s figures, the last banked, b776 to b782 having banked none (data/b783_standing_figures.txt; data/b783_events.txt (117)): CORRESPONDENCE 0, README 1, PARTNERS 0, PINS 0 at b775 and at b783, the pins rows 45 and 45 equal.",
    "### An arm failing at step [7] on real state beyond these is printed with its time in the closing message and appended to the post-seal events bank at step [21] for the next corrigendum, not a letter ((R374)(5) [K10], standing).",
)
NEWLY = ('G-ARMS-DECLARED-EQ-RUN', 'G-CLOSING-DRY-STEP', 'G-DELETES-ONE-BRANCH', 'G-DRY-STEP-CLEAN', 'G-GUARD-HELD', 'G-LOCKGATE-EIGHT',
         'G-NOTHING-RAN-AHEAD', 'G-PP-SCOPE', 'G-PRIOR-CLOSED-PUSHED', 'G-ROOTDRY-READY', 'G-ROWGEN-STEPZERO', 'G-RULE-CLOSING-DRY',
         'G-SEAL-VERIFIES', 'G-SEALED-AFTER-COMPONENTS', 'G-WRITELIST-MIRROR-STATE')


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


# ### [U3]: each refusal kind above b782's count (data/b782_hook_refusals.txt: LIMIT 1, PIPE 1), the rows of data/b783_events.txt that enter it
ABOVE_EVENTS = {'READ': ('37', '84', '93', '154', '167'), 'PIPE': ('84',), 'WLIST': ('133', '156', '168'), 'LIMIT': ('160', '161'),
                'LOCKED': ('164',)}   # ### b783, Component 5 (the Edit tool): WLIST 1 at 16:45:08Z, events (133); (the Edit tool, 2026-12-06, after the face of 20:31Z cited neither): READ 1 at 20:06:34Z, events (154), and WLIST 7 at 20:27:44Z-20:27:45Z, events (156); (the Edit tool, 2026-12-06T22:1xZ): LOCKED 1 at 21:21:33Z, events (164), READ 1 at 21:43:11Z, events (167), and WLIST 7 at 22:05:03Z-22:05:05Z, events (168)


def refusals():
    """from the bank (no count kept by hand): the hook's refusals before this lock counted by kind, against b782's bank, and the kinds above
    b782's count, each entered by events rows by [U3] (data/b754_rules.txt (12)). Returns (n, kinds, sentence). Each row read by its time and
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
# ### b783: a row whose head names a summary another row counts: events (13), THE RESTATEMENT AFTER THE SUMMARY OF 23:06:51Z, LATE, the
# ### summary that events (9) counts; set apart, the row it restates named
SKIP_ROWS = {'13': '9'}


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
    """the defects line of the block file's (0), in b775's form, computed from data/b783_defects.txt: each lettered row by its head, "(letter)
    <ACTOR> [CLAIM|CLOSE ; NEW|REPEAT <act> (<letter>)]:", counted by tag, by actor and by NEW or REPEAT, every REPEAT with the class its tag
    names; a row's FOR THE MEASURE sentence read where it stands for the class a carried constant read with its previous meaning (the rule of
    tools/acts/b775.py _measure_r378), and a row with none read as naming none, (R393) ordering no measure (tools/acts/b783.py _measure_b783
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
        cc_s = ('no row carries a FOR THE MEASURE sentence, (R393) ordering no measure, so none names the class a carried constant read '
                'with its previous meaning (tools/acts/b783.py _measure_b783 reads the rows so)')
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
        print('REFUSED: not set from b783`s reads:', ', '.join(unset))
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
    stale = sorted(set(re.findall(r'b783_registration_(?!%s)[\d-]+' % K.DATE, t)))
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
