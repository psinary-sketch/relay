# -*- coding: utf-8 -*-
"""⟪ACT⟫_checks.py -- THE SUITE OF ⟪ACT⟫, UNDER (⟪RUL⟫): ⟪PREV⟫'S CLOSE COMPLETED; THE CORRIGENDUM, THE DIFFERS AND ERRATA; THE LAW AT -20 AND
-47; THE DERIVATION'S REMAINING STEP; THE OFFSET, POST HOC; THE SURGERY CARRIED; THE ARMS RETIRED; THE COUNT LAW'S ROUTE PRICED; THE TOUCH
READ; SEVEN PARTS AS b706 SPLIT THEM.

### ### Component 7 (the Edit tool): the act's sources, predicates and arms over this act's banks replace ⟪PREV⟫'s (⟪PREV⟫'s decomposition, A0,
### count read, box, two reads, toolset, pin and records, read from banks this act does not write, not carried) -- see the act section: the
### registrations first, the coefficients' law, the derivation graded, the offset post hoc, the surgery carried, the arms retired, the count
### route priced, the DIFFERS and ERRATA entries, the touch read, the arms' tags. (⟪RUL⟫)(10): the arm list is tools/standing/arms.py
### run_list(ARMS), the retired arms out of every part, the seal and the tallies; the claim arms' figure printed beside the suite's.

### ### **EVERY ARM IS A PREDICATE OVER A SUPPLIED SOURCE**, run three ways: LIVE on the sources, NEG on an unmutated copy (it
### must agree with LIVE), POS on a mutated copy (it must FAIL). ### **AN ARM THAT PASSES ITS POSITIVE CONTROL IS DEFECTIVE.**
### ### **NO ARM READS ONLY THE FACE.** An arm that cannot read its source FAILS; it is never skipped.
### ### The arm set is the sealed face's (G2) block (G-ARMS-DECLARED-EQ-RUN). `--prerun` (R202)(3): every arm run at HEAD before the face is
### sealed. `--seal`: the sealed tools' sha256 recorded. Every remote read once per run (OPEN_TRAILS :12703). THE SUITE CALLS NO PLATFORM.
### ### data/b684_rules.txt row (1) and b706's split, carried: every run in SEVEN foreground parts, each its own call in its own message --
### `--part standing-a1` (G-NO-SORRY-MAIN's first half of kernels, banked, NO ARM; v1.18.0), `--part standing-a2` (the rest of the live arms),
### `--part standing-c` (G-PRIORBANK-UNCHANGED, G-NODISCLOSURE-PUBLIC, G-WRITELIST-KINDS, the four standing figures and
### G-READ-RULE-STANDING), `--part standing-b1` (the shared additive files), `--part standing-b2a` .. `standing-b2d` (the act-root chain's first
### half in KS.CHAIN_QUARTERS, each banked, NO ARM; four from v1.18.0), `--part standing-b3` (the second half, b659-⟪ACT⟫, and
### G-ACTROOT-VERIFY once over every banked verdict), `--part act` (the act's arms over this act's banks, the table regenerated in a closing run);
### each under the 590 s guard, NOT RUN beneath the 2,560 MB hold; `--combine <bank>` writes the bank. The chain halves as b693 drew them with
### ⟪ACT⟫ added to the second (the ferry's Component 5).
### ### (R264)(2), THE FREEZE: the standing arms are ⟪PREV⟫'s face's (G2) arms less ⟪PREV⟫'s own arms over ⟪PREV⟫'s banks, carried, the twenty-four rule
### arms of tools/rule_arms.py and G-READ-RULE-STANDING among them; NO standing arm is added (N5). THE REPAIRS (⟪RUL⟫)(3) ORDERS, each a diff in
### relay data/⟪ACT⟫_tool_repairs.txt with its controls (data/⟪ACT⟫_repair_controls.txt, 16 cases): G-REPORT-UNSEALED's key read case-insensitively
### (keys_ci) and G-AXIS-REGISTERED's bank read after joining wrapped lines (joined), both helpers here and the report arm reading through keys_ci;
### the lock gate's argument required; the lean-running test reading banked prints. G-RECEIPT-IN-FULL repointed to read the standing clauses by
### version ((⟪RUL⟫)(4)). This suite carried by tools/⟪ACT⟫_carry.py from tools/⟪PREV⟫_checks.py (the act names substituted) and its act sections
### written by the Edit tool at the spans ⟪PREV⟫'s repair diff names (data/⟪PREV⟫_repairdiff_checks.txt): the sources over this act's banks and the
### arms over them (the weight and readings lines, the repairs, the standing clauses, reading 5, the moves record, the registrations, the fit)
### in place of ⟪PREV⟫'s (the grid, the pairs, the port, the axis).
### The four standing figures read by tools/b706_standing_figures.py (unedited, over b706's roster) against ⟪PREV⟫'s baselines
### (data/⟪PREV⟫_standing_figures.json), each by b703's fig_ok. The standing runner arms (G-WORKFLOW-FILES, G-RUNNER-READ, G-RUNNER-GATE,
### G-MERGES-ON-GATE) read ⟪PREV⟫'S ONE RUN as banked -- no dispatch this act ((⟪RUL⟫)(7)) -- port-b707 at ⟪PREV⟫'s one commit (run 40123142437), its
### conclusion failure (11 of 12 modules, no grade claimed), the branch held, no main moved, no tag made, no merge.
### ### The PRERUN guard held: the per-part seconds bank is written under `if PRERUN:` alone, so no root-named bank is written by the pre-push or
### post-push run; `--guard-dry` prints, for each run mode, what the writer block would write, writing nothing.
### ### Every look-up of a landed line goes through the one conversion (imported from tools/b652_record.py through tools/⟪ACT⟫_record.py).
### ### The harness is b568's to ⟪PREV⟫'s, written by the Write tool from tools/⟪PREV⟫_checks.py, its pure helpers imported from tools/b703_checks.py
### ### (sealed at b703 and unedited); the sources, predicates and arms over this act's banks are ⟪ACT⟫'s (the act's arms over this act's banks,
### ### the ⟪PREV⟫ arms over ⟪PREV⟫'s objects not carried). data/b686_rules.txt row (1): the act arm G-ENTRY-SCORES-EQUAL reads the landed entry; no
### ### scorer reads a ledger line. REQUIRED_BANKS is read against ROOT_EXCLUDE at import (b706's (j)): a required bank the route excludes refuses
### ### the suite before any part runs.
"""
import copy
import fnmatch
import hashlib
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
D, T = os.path.join(ROOT, 'data'), os.path.join(ROOT, 'tools')
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import b616_claims as KC0     # noqa: E402
import ⟪ACT⟫_worklist as KS; K = KS     # noqa: E402  ### v1.10.0, (⟪RUL⟫)(2)(i): KS the suite's own structure, never rebound; K what `--prev` rebinds
import ⟪ACT⟫_record as REC0    # noqa: E402  ### imported before ⟪PREV⟫'s and b703's suites: b698's record tool is then rebound to ⟪ACT⟫ once
from ⟪ACT⟫_record import conv  # noqa: E402
import ⟪PREV⟫_worklist as K707  # noqa: E402  ### the previous act's worklist (its arms, its sealed tools, its heads for --prev)
import b712_worklist as KR    # noqa: E402  ### the act whose runs the standing runner arms read as banked (b712's three; none since, N1)
import b706_worklist as K706  # noqa: E402
import b705_worklist as K705  # noqa: E402
import b704_worklist as K704  # noqa: E402
import b703_worklist as K703  # noqa: E402
import b702_worklist as K702  # noqa: E402
import b701_worklist as K701  # noqa: E402
import b700_worklist as K700  # noqa: E402
import b699_worklist as K699  # noqa: E402
import b698_worklist as K698  # noqa: E402
import b697_worklist as K697  # noqa: E402
import b696_worklist as K696  # noqa: E402
import b695_worklist as K695  # noqa: E402
import rule_arms as RA        # noqa: E402
sys.path.append(os.path.join(ROOT, 'tools', 'standing'))
import act as STANDING_ACT    # noqa: E402  ### b727, (R337)(2): the shared tools read from git
import b704_read_arm as RDA   # noqa: E402
import b703_checks as C3      # noqa: E402  ### the pure helpers alone (no source, no predicate over an act's banks)

git, gs, blob, read, rd, jl, cr0, raw, blob_id = C3.git, C3.gs, C3.blob, C3.read, C3.rd, C3.jl, C3.cr0, C3.raw, C3.blob_id
files_of, read_blob, iso_epoch, utc_epoch, free_mb, strip_prose, wl_globs, tri = (C3.files_of, C3.read_blob, C3.iso_epoch, C3.utc_epoch,
                                                                                   C3.free_mb, C3.strip_prose, C3.wl_globs, C3.tri)
kern_now, appended, run_test, live_arms, g2_of, _ct, _root_named_at_commit = C3.kern_now, C3.appended, C3.run_test, C3.live_arms, C3.g2_of, C3._ct, C3._root_named_at_commit
put, oline, fline, rline, landed, unwrap, procs_ok, planted_ok = C3.put, C3.oline, C3.fline, C3.rline, C3.landed, C3.unwrap, C3.procs_ok, C3.planted_ok
nsm_hits, no_sorry_main, ac_count, axiom_claim, module_header = C3.nsm_hits, C3.no_sorry_main, C3.ac_count, C3.axiom_claim, C3.module_header
_fn_src, _entry_block, _owners, instruments_ok, table_final_ok, _chain_rows = C3._fn_src, C3._entry_block, C3._owners, C3.instruments_ok, C3.table_final_ok, C3._chain_rows
root_banks_committed_ok, kernels_untouched, lsr_ok, g2_names, no_delete, publish_uncalled = (
    C3.root_banks_committed_ok, C3.kernels_untouched, C3.lsr_ok, C3.g2_names, C3.no_delete, C3.publish_uncalled)


def kernels_untouched(S):   # ### v1.24.0, (R354)(2)(v), b743 events (11): the act's own listed push-* branches taken out before the face is compared
    from standing import facebranches as FBR
    return C3.kernels_untouched(dict(S, kern_now=FBR.strip(S['kern_now'], FBR.listed(ACTN))))
_rl, _mut, _live, _planted, _raise_fig, fig_ok, sister_pins_ok = C3._rl, C3._mut, C3._live, C3._planted, C3._raise_fig, C3.fig_ok, C3.sister_pins_ok
from standing import figplant as FIGP   # noqa: E402  ### v1.40.2, (R385)(1)(e), b775: the four figure arms' plant raises the figure to one more than the previous act's
_raise_fig = FIGP.raise_fig             # ### (tools/standing/figplant.py; its control data/standing_figure_plant_controls.txt); b703's helper not edited
import act_close as AC        # noqa: E402  ### (⟪RUL⟫)(4): the close's shared functions, one form for every tool (a repair at ⟪ACT⟫)
import act_letters as AL      # noqa: E402  ### (⟪RUL⟫)(6)(v), v5 row (78): the one lettering, the corrigendum tool's and this suite's
from standing import arms as STA    # noqa: E402  ### (⟪RUL⟫)(4)(i): the previous act's longest phase from its root-named part banks
from standing import close as STC   # noqa: E402  ### (⟪RUL⟫)(4)(ii), (vi): the withheld field from the ruling, neg_shown's three lists
from standing import postseal as PSL   # noqa: E402  ### v1.21.0, (R351)(2)(iv)
from standing import refused as RFC    # noqa: E402  ### v1.32.0, (R362)(7)(ii): G-RULE-REMOTE-REREAD over the calls that ran


def _owners(rows):
    """(⟪RUL⟫)(4)(iii), standing clauses v4 row (64), ONE COUNTER: (navigator, seat) from tools/act_close.py defect_owners, the one function
    every tool imports -- b703's _owners counted the seat as every row not the navigator's (22 at ⟪PREV⟫) where the trail arm counted THE SEAT'S
    alone (21); both now read the one count (a repair at ⟪ACT⟫, banked by diff)."""
    o = AC.defect_owners(rows)
    return o['NAVIGATOR'], o['SEAT']
_post_seal_named, edit_route_ok, PART_FOOT, KIND = C3._post_seal_named, C3.edit_route_ok, C3.PART_FOOT, C3.KIND

NL = chr(10)
PP = K.PP
EF = K.EF_DIR                 # ### SIDE-explicit-formula, read unmoved this act
LV = K.LV_DIR                 # ### the kernel this act wrote: port-b707 given one commit, held; no main moved
KI = K.JOIN_DIR               # ### the join kernel, read unmoved
FACE = os.path.join(D, '⟪ACT⟫_registration_%s.txt' % K.DATE)
B707_FACE = os.path.join(ROOT, *K.B711_FACE.split('/'))   # ### the previous act's face (⟪PREV⟫'s, data/⟪PREV⟫_registration_2026-10-25.txt), the standing arms' source
PRE = dict(relay=K.PRE_RELAY, pp=K.PRE_PP)
EXPORT = K.EXPORT
RERUN = '--rerun-postpush' in sys.argv
MID = '--mid' in sys.argv
PRERUN = '--prerun' in sys.argv
SEAL = '--seal' in sys.argv
COMBINE = '--combine' in sys.argv
GUARD_DRY = '--guard-dry' in sys.argv
# ### v1.14.0, (⟪RUL⟫)(2)(i): a part with no mode named before the lock gate has permitted the lock is a probe, written to the probe paths, never a name the pre-push suite writes
PROBE = not (MID or RERUN or PRERUN or GUARD_DRY or '--prev' in sys.argv) and __import__('standing.probes', fromlist=['auto']).auto('⟪ACT⟫', D)
MID = MID or PROBE
# ### (⟪RUL⟫)(2)(iii), standing clauses v2 row (54): `--prev --part <p>` runs every arm of the part on the PREVIOUS ACT'S banks before the seal --
# ### the banks' act prefix, the face, the worklist and the pre-act heads read as ⟪PREV⟫'s (_prev_rebind, at the foot) -- and banks each arm's
# ### verdict beside ⟪PREV⟫'s own (data/⟪PREV⟫_exercise.json): an arm passes there unless ⟪PREV⟫ failed it. ACTN is the act whose banks the run reads.
PREV = '--prev' in sys.argv
# ### standing clauses v5 (ii): the act's figures from one source, read at run time from the step bank and the chain (tools/act_close.py
# ### act_figures) -- the act, the next act, the chain rows and the root check's range; none is carried as a constant (⟪PREV⟫'s (e)-(h))
AF = AC.act_figures()
ACT_NOW, NEXT_ACT, PREV_ACT = AF['act'], AF['next_act'], 'b%d' % (int(AF['act'][1:]) - 1)
ACTN = PREV_ACT if PREV else ACT_NOW
PART =sys.argv[sys.argv.index('--part') + 1] if '--part' in sys.argv and len(sys.argv) > sys.argv.index('--part') + 1 else None
# ### v1.22.0, (R352)(2)(ii), b741 event (4): one remote read per repository per suite run, the parts after the first reading the run cache; each read timed
from standing import remotecache as RCACHE   # noqa: E402
RC_MODE = 'prev' if PREV else 'probe' if PROBE else 'prerun' if PRERUN else 'mid' if MID else 'seal' if SEAL else 'run'
RC_KEY = RCACHE.run_key(ACTN, RC_MODE, (ROOT.replace('\\', '/'), PP, EF))
RC_LOG = {}
KC0.remote_refs = RCACHE.wrap(KC0.remote_refs, RC_KEY, RC_LOG)
from standing import lsrread as LSRD; from standing import hostmask as HMK   # noqa: E402,E702  ### v1.26.0, (⟪RUL⟫)(3)(v): RETRIED an event with its two timings, CACHED no pass; v1.38.32, (R380)(8) [K32]: the host's folders masked in every line and bank this suite writes, on line 152, the line count kept
L = []
# ### the sealed figures, the floors the count arms read at HEAD (standing from (R291)(3)): one prompt -- the root's ((⟪RUL⟫)(8): "the root's
# ### prompt once"; no prompt before the seal this act), one call, its answer checked once per (R278)(4); the letters at the seal, every one the
# ### seat's (set at the seal from the defects bank)
⟪SLOT 1⟫


def _bank_utc(text):
    """the UTC stamp a bank's head line carries, '(YYYY-MM-DDTHH:MM:SSZ)', as an epoch; None where absent."""
    m = re.search(r'\((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', NL.join((text or '').split(NL)[:2]))
    return iso_epoch(m.group(1)) if m else None


REPAIRED_TOOLS = K.REPAIRED_TOOLS
NEW_TOOLS = K.NEW_TOOLS
# ### the instruments read unedited: b703's list with b703's figures tool, b695's to ⟪PREV⟫'s sealed tools, their new and repaired tools (⟪PREV⟫'s two
# ### shared tools and the roster among them, unedited this act), less this act's sealed tools
INST_BASE = tuple(C3.INST_BASE) + ('b703_standing_figures.py',)
INST = tuple(sorted((set(INST_BASE) | set(K695.SEALED) | set(K696.SEALED) | set(K697.SEALED) | set(K698.SEALED) | set(K699.SEALED) | set(K700.SEALED)
                     | set(K701.SEALED) | set(K702.SEALED) | set(K703.SEALED) | set(K704.SEALED) | set(K704.NEW_TOOLS) | set(K704.REPAIRED_TOOLS)
                     | set(K705.SEALED) | set(K705.NEW_TOOLS) | set(K705.REPAIRED_TOOLS) | set(K706.SEALED) | set(K706.REPAIRED_TOOLS)
                     | set(KR.SEALED) | set(getattr(KR, 'NEW_TOOLS', ())) | set(getattr(KR, 'REPAIRED_TOOLS', ()))
                     | set(p[6:] if p.startswith('tools/') else p for p in getattr(KR, 'REPAIRED_DATA', ()))
                     | set(K707.SEALED) | set(getattr(K707, 'NEW_TOOLS', ())) | set(getattr(K707, 'REPAIRED_TOOLS', ()))
                     | set(p[6:] if p.startswith('tools/') else p for p in getattr(K707, 'REPAIRED_DATA', ())))
                    - set(K.SEALED) - set(REPAIRED_TOOLS) - set(NEW_TOOLS) - {'⟪ACT⟫_report.py'}))


def _renamed():
    return dict((r['versioned'], r['unversioned']) for r in (jl('b706_partners.json').get('rows') or []) if r.get('versioned') and r.get('unversioned'))


# ### the corpus documents this act does not write: b703's list at the files of record after (R316)(3); no document is cut this act
def currents_for(*ks):
    """v1.32.0, (R362)(7)(iii), b751 events (3): the corpus documents less every file written on main by an act whose writes lie in the span read
    (each worklist's PP_EDITED); returns (CURRENTS, {act's worklist name: the files excluded})."""
    ex = {}
    for k_ in ks:
        ex[getattr(k_, '__name__', str(k_))] = tuple(getattr(k_, 'PP_EDITED', ()) or ())
    every = set(p for v in ex.values() for p in v)
    return tuple(p for p in dict.fromkeys(_renamed().get(p, p) for p in C3.CURRENTS) if p not in every), ex


# ### v1.32.0, (R362)(7)(iii): a `--prev` run reads the span from ⟪PREV⟫'s pre-act head to HEAD, so ⟪PREV⟫'s writes and this act's both lie in it;
# ### before this repair the list was computed here, at import, from this act's PP_EDITED alone, and `--prev` rebound K after it (b751's run on
# ### b750's banks read b750's sitting writes -- ERRATA, SPIRAL_MAP, REGISTRY, INSTRUMENTS, README -- as edits). _prev_rebind recomputes it.
CURRENTS, CURRENTS_EXCLUDED = currents_for(KS)   # ### less the files (⟪RUL⟫)(5)(iii)-(iv) edits on main
TABLE_FILES = K.TABLE_FILES
WF, PT = '.github/workflows/build-module.yml', 'print_targets.txt'
PORT_LABEL = KR.PORT_LABEL    # ### b712's runs, read as banked by the standing runner arms (no dispatch at ⟪PREV⟫ or this act)
CARRIED_NAMES = ('record', 'checks', 'closing', 'reg_gate', 'regspec', 'corrigendum', 'citation', 'worklist', 'standing', 'report')   # ### ⟪ACT⟫'s carry banks (no tests tool carried: (⟪RUL⟫)'s Component 0 runs no test)
B1_ARMS = ('G-SHARED-ADDITIVE',)
B2_ARMS = ()
B3_ARMS = ('G-ACTROOT-VERIFY',)
C_ARMS = ('G-PRIORBANK-UNCHANGED', 'G-NODISCLOSURE-PUBLIC', 'G-WRITELIST-KINDS', 'G-CORRESPONDENCE-CURRENCY', 'G-README-CURRENCY', 'G-PARTNER-COPIES',
          'G-SISTER-PINS', 'G-READ-RULE-STANDING')
# ### v1.18.0, (⟪RUL⟫)(2)(vi), b737 events (2), (5), (7), (9): b675 rules row (2)'s split -- standing-a in two (G-NO-SORRY-MAIN's kernels halved,
# ### standing-a1 the first half banked, NO ARM), the chain's first half in four quarters (standing-b2a-b2d, KS.CHAIN_QUARTERS, each banked, NO ARM)
NEED = {'standing-a1': ('live_a',), 'standing-a2': ('live', 'rules'), 'standing-c': ('written', 'figures'), 'standing-b1': ('additive',),
        'standing-b3': ('chain_b',), 'act': ('efremote', 'lvremote')}
QUARTER_PARTS = tuple('standing-b2' + chr(97 + q) for q in range(len(KS.CHAIN_QUARTERS)))
NEED.update((p, ('chain_a%d' % (q + 1),)) for q, p in enumerate(QUARTER_PARTS))
CHAIN_KEYS = tuple('chain_a%d' % (q + 1) for q in range(len(KS.CHAIN_QUARTERS))) + ('chain_b',)
PROJ = 'C:/Users/echo chamber/.claude/projects/D--'
SESSION = '%s/%s.jsonl' % (PROJ, K.SESSION_ID)
STD3 = ('Classical.choice', 'Quot.sound', 'propext')
NEXT_RULES_GLOB = 'relay/data/⟪ACT⟫_rules.txt'   # ### (⟪RUL⟫)(12): data/⟪ACT⟫_rules.txt and data/⟪ACT⟫_rules.txt named by form; this act writes no rules bank
# ### (R315)(2)(b), b705's repaired predicate, carried: the root bank's items read against the root route's own item list, and the required list
# ### read against ROOT_EXCLUDE here, at import (b706's (j)); the binary banks (.gz) are not root items (data/b680_rules.txt row (1)), their hashes banks are
# ### this act's banks by its components, set by the Edit tool after the lock, before the seal, in place of ⟪PREV⟫'s carried names (the DIFFERS,
# ### ERRATA, the offset read, the surgery, the arm history and retirement, the count price: no bank of this act's) (events (4))
# ### Component 8, the Edit tool: this act's banks by its components, in place of ⟪PREV⟫'s carried names (its coefficients, challenge, pin, price)
⟪SLOT 2⟫
                  'data/⟪ACT⟫_standing_figures.txt', 'data/⟪ACT⟫_stepzero.txt', 'data/⟪ACT⟫_report.txt',
                  'data/⟪ACT⟫_citation_check.txt', 'data/⟪ACT⟫_readfirst.txt', 'data/⟪ACT⟫_kernels_face.json')
⟪SLOT 3⟫
from standing import rootbanks as STR   # noqa: E402  ### the class repair (3)(vi): the import check made one standing function
STR.guard(REQUIRED_BANKS, REC0.R.ROOT_EXCLUDE)
STR.guard_listable(REQUIRED_BANKS, ACT_NOW, K.SHARED_APPENDED)   # ### v1.9.0, (⟪RUL⟫)(2)(iii)


def rec(s=''):
    s = HMK.mask(s); L.append(s)   # noqa: E702  ### v1.38.32, (R380)(8) [K32]: the line masked at its source, banked and printed so
    print(s)


def _act_code(path):
    """the act's code in a tool: the whole file for this act's own tools; for a shared tool the ruling orders edited ((⟪RUL⟫)(3)-(4)) the lines
    this act added to it alone (`git diff` from the act's base, its `+` lines) -- the shared tool's earlier code is its own act's, read by that
    act's arms (b378's fixture cleans its temporary directory, a line this act did not write)."""
    if os.path.basename(path) not in REPAIRED_TOOLS:
        return read(path)
    d = gs(ROOT, 'diff', PRE['relay'], '--', 'tools/' + os.path.basename(path))
    return NL.join(l[1:] for l in d.split(NL) if l.startswith('+') and not l.startswith('+++'))


def is_pushed():
    return (gs(ROOT, 'rev-parse', 'origin/main') == gs(ROOT, 'rev-parse', 'HEAD')
            and gs(ROOT, 'log', '-1', '--pretty=%s').startswith(ACT_NOW)
            and 'data/%s_components.txt' % ACT_NOW in gs(ROOT, 'show', '--name-only', '--pretty=format:', 'HEAD'))


def sealed_now():
    out = {}
    for t in K.SEALED:
        b = raw(os.path.join(T, t))
        out[t] = hashlib.sha256(b).hexdigest() if b is not None else None
    return out


def written_files():
    res = []
    for repo, name, pre in ((ROOT, 'relay', PRE['relay']), (PP, 'PLACE-papers', PRE['pp'])):
        ch = set(x for x in gs(repo, 'diff', '--name-only', pre).split(NL) if x.strip())
        ch |= set(x for x in gs(repo, 'diff', '--name-only', pre, 'HEAD').split(NL) if x.strip())
        res += ['%s/%s' % (name, x) for x in ch]
    return sorted(res)


def capture_now():
    return REC0.capture()


def prev_now():
    return REC0.prev_capture()


def ra_sources(lock):
    """tools/rule_arms.py's sources over the seat's session from (⟪RUL⟫)'s anchor, its call trace extended by any continuation session's
    (K.SESSIONS_AFTER, none so far) through rule_arms.transcript."""
    R_ = RA.sources(ACT_NOW, SESSION, K.ANCHOR, KS.PARTS, lock, PRE['relay'], PRE['pp'])
    for sid, anc in K.SESSIONS_AFTER:
        R_['calls'] = list(R_.get('calls') or []) + RA.transcript('%s/%s.jsonl' % (PROJ, sid), anc)
    # ### (⟪RUL⟫)(4)(i): G-RULE-LONG-PHASE-SPLIT's figures from the previous act's part banks, each read against its root's sha256 (the
    # ### combined bank rule_arms.py :305 reads is one no act writes); a refused bank is counted apart and never read
    pl = STA.prev_longest(PREV_ACT, __import__('standing.prelock', fromlist=['parts_of']).parts_of(PREV_ACT))   # ### v1.18.0: the previous act's own parts, its banks' names
    R_['prev_longest'], R_['prev_parts'], R_['prev_refused'] = pl['longest'], pl['parts_read'], pl['refused']
    return R_


def conv_alone():
    P = 'p' + 'oss('
    toks = ['def _' + P, 'def ' + P, '._' + P, '.' + P, ' ' + P, '(' + P, '=' + P, 'Q.' + 'line_of', 'Q.' + 'guard_absent', 'Q.' + 'append_to',
            'def ' + 'conv(']
    bad = []
    for f in sorted(os.listdir(T)):
        if (f.startswith('⟪ACT⟫_') and f.endswith('.py')) or f in REPAIRED_TOOLS or f in NEW_TOOLS:
            t = strip_prose(read(os.path.join(T, f)))
            if any(x in t for x in toks):
                bad.append(f)
    return bad


def spec_planted():
    import ⟪ACT⟫_regspec as SPEC
    P = SPEC.planted()
    ctl = [ok for _w, ok in SPEC.controls()]
    return dict(read=[ok for _s, ok, _w in P], controls=ctl, shapes=[s for s, _o, _w in P])


def _deps(ax):
    return REC0._deps(ax)


def _tag_peel(repo, tag):
    return gs(repo, 'rev-parse', '--verify', '--quiet', 'refs/tags/%s^{commit}' % tag)


def _rebuild_state():
    """(⟪RUL⟫)(7)(iii), N5: each wave 1 kernel's rebuild branch -- its local tip, its remote tip (the tracking ref the push wrote), whether the tip is
    the pin or descends from it, whether it is on main, the tags pointing at the tip, the pin's tag peeled, and main now."""
    out = {}
    for k, tag, p in K.WAVE1:
        repo = 'D:/' + k
        pin = gs(repo, 'rev-parse', '--verify', '--quiet', p + '^{commit}')
        tip = gs(repo, 'rev-parse', '--verify', '--quiet', 'refs/heads/' + K.REBUILD_BRANCH)
        out[k] = dict(pin=pin, tip=tip, remote=gs(repo, 'rev-parse', '--verify', '--quiet', 'refs/remotes/origin/' + K.REBUILD_BRANCH),
                      from_pin=bool(tip) and subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', pin, tip]).returncode == 0,
                      on_main=bool(tip) and subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', tip, 'main']).returncode == 0,
                      tip_tags=[x for x in gs(repo, 'tag', '--points-at', tip).split(NL) if x.strip()] if tip else [],
                      tag_peel=_tag_peel(repo, tag), main=gs(repo, 'rev-parse', 'main'),
                      count=gs(repo, 'rev-list', '--count', '%s..%s' % (pin, tip)) if tip else '',
                      wf_main=bool(read_blob(repo, 'main:.github/workflows/build-module.yml')),
                      wf_tip=read_blob(repo, '%s:.github/workflows/build-module.yml' % tip) if tip else None,
                      author=gs(repo, 'log', '--format=%an <%ae>', '%s..%s' % (pin, tip)) if tip else '')
    return out


def wf_state():
    """⟪PREV⟫'s runs at two kernels, read as banked (N1: no dispatch this act, b710's form over b709's run): at SIDE-lv-conservation the workflow at
    port-b707's tip equal to the workflow at b709's commit, written before ⟪PREV⟫; the lakefile and its Mathlib requirement; the print list ABSENT at
    the branch; ⟪PREV⟫'s two commits on the branch each the one module. At SIDE-faces-join the workflow at main equal to the manifest commit's; the
    lakefile's Mathlib requirement; the print list present (FacesJoin); ⟪PREV⟫'s one write the lakefile. The constants ⟪PREV⟫'s (K707)."""
    out = {}
    for kern, repo, tip, base, writes, want in ((K.KERNEL, LV, KR.PORT_NEW_TIP, KR.PORT_BASE, (KR.PORT_EDIT1, KR.PORT_NEW_TIP), [KR.PORT_FILE]),
                                                ('SIDE-faces-join', KI, KR.JOIN_NEW_TIP, KR.JOIN_TIP, (KR.JOIN_NEW_TIP,), ['lakefile.toml'])):
        src = read_blob(repo, '%s:%s' % (tip, WF)) or ''
        before = read_blob(repo, '%s:%s' % (base, WF)) or ''
        lf = read_blob(repo, '%s:lakefile.lean' % tip) or read_blob(repo, '%s:lakefile.toml' % tip) or ''
        req = re.search(r'(?is)require\s+(?:"?mathlib"?|\[\[require\]\]\s*name\s*=\s*"mathlib")', lf)
        pt = read_blob(repo, '%s:%s' % (tip, PT)) or ''
        wrote = gs(repo, 'log', '-1', '--format=%H', tip, '--', WF)
        act_writes = [[x for x in gs(repo, 'diff-tree', '--no-commit-id', '--name-only', '-r', c).split(NL) if x.strip()] for c in writes]
        out[kern] = dict(text=src, before=before, wrote=wrote, wrote_before_act=bool(wrote) and wrote not in writes,
                         lakefile=bool(lf.strip()), mathlib=bool(req), targets=[l.strip() for l in pt.split(NL) if l.strip()], print_list_absent=not pt.strip(),
                         act_writes=act_writes, want=[want] * len(writes))
    return out


STANDING = sorted((set(g2_of(B707_FACE)) - set(K707.ACT_ARMS)) | set(KS.STANDING_ADDED))
TESTS = ('test_no_sorry_main.py', 'test_axiom_claim.py', 'test_module_header.py', 'test_conversion_b652.py')


# ================================================================== THE CHAIN SPLIT BY ACT (b693's halves, ⟪ACT⟫ added; the first half in two quarters)
def chain_names():
    return [l.split()[0] for l in rd('act_roots.txt').split(NL) if l.strip() and not l.startswith('corrigendum ')]


def _acts_between(lo_hi):
    lo, hi = (int(x[1:]) for x in lo_hi)
    return [a for a in chain_names() if lo <= int(a[1:]) <= hi]


def half_acts(i):
    return _acts_between(KS.CHAIN_HALVES[i])


def quarter_acts(q):
    return _acts_between(KS.CHAIN_QUARTERS[q])


def boundary():
    a, b = KS.CHAIN_HALVES[0][1], KS.CHAIN_HALVES[1][0]
    rows = dict((l.split()[0], l.split()) for l in rd('act_roots.txt').split(NL) if l.strip() and not l.startswith('corrigendum '))
    ra, rb = rows.get(a) or [], rows.get(b) or []
    root_a, prev_b = (ra[1] if len(ra) > 1 else ''), (rb[2] if len(rb) > 2 else '')
    return dict(first=a, second=b, root=root_a, previous=prev_b, equal=bool(root_a) and root_a == prev_b)


def _verify(acts):
    import act_root as AR
    acts = set(acts)
    try:
        v = AR.verify(remote=KC0.remote_refs, acts=acts)
        reads = dict((k, v_) for k, v_ in dict(AR.READS_AT).items() if k in acts)
    except Exception as e:
        v, reads = [('raised', type(e).__name__, [])], {}
    return [list(x) for x in v], reads


def half_verify(i):
    return _verify(half_acts(i))


def quarter_verify(q):
    return _verify(quarter_acts(q))


def nsm_split():
    """### v1.18.0, (⟪RUL⟫)(2)(vi): tools/no_sorry_main.py's kernels in its own order, (all, the first half standing-a1 reads, the rest standing-a2 reads)."""
    import no_sorry_main as NSM
    names = NSM.kernels()
    h = (len(names) + 1) // 2
    return names, names[:h], names[h:]


def live_half(i):
    """### v1.18.0: i 0, standing-a1: G-NO-SORRY-MAIN over the first half alone; i 1, standing-a2: over the rest, G-AXIOM-CLAIM and the module
    headers over every kernel; standing-a2's main joins standing-a1's banked rows before the arms (C3.live_arms' reading, halved)."""
    import no_sorry_main as NSM
    import axiom_claim as AC
    import module_header as MH
    names, first, rest = nsm_split()
    t0 = time.time()
    nsm = NSM.run(rest if i else first, KC0.remote_refs)
    t1 = time.time()
    if not i:
        return dict(names=first, nsm=nsm, ac=[], ac_counts={}, mh=[], mh_per={}, secs=(t1 - t0, 0, 0))
    idx, counts = AC.index()
    ac_rows, _ac_per = AC.run(names, idx)
    t2 = time.time()
    mh_per, mh_rows = MH.run(names)
    t3 = time.time()
    return dict(names=names, nsm=nsm, ac=ac_rows, ac_counts=counts, mh=mh_rows, mh_per=mh_per, secs=(t1 - t0, t2 - t1, t3 - t2))


def _run_key(base):
    return base.replace('⟪ACT⟫_', '').replace('.txt', '')


def half_bank(i, key):
    """i is 'a1', 'a2' (the first half's quarters) or 'b' (the second half)."""
    return '⟪ACT⟫_chain_half_%s_%s.json' % (i, key)


def write_half(i, key, verdicts, reads, span):
    j = dict(at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), head=gs(ROOT, 'rev-parse', 'HEAD'), half='%s-%s' % span,
             acts=verdicts, reads=reads, boundary=boundary())
    p = os.path.join(D, half_bank(i, key))
    _membrane(p)
    with open(p + '.tmp', 'wb') as fh:
        fh.write((json.dumps(j, indent=1, ensure_ascii=False) + NL).encode('utf-8'))
    os.replace(p + '.tmp', p)


def _first_ts(cmds, pred):
    ts = [r['ts'] for r in cmds if r['tool'] in ('Bash', 'PowerShell') and pred(r['cmd'])]
    return iso_epoch(min(ts)[:19] + 'Z') if ts else None


def _primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(2, n + 1) if s[i]]


def prime_powers_in(lo, hi):
    """the prime powers p^k with lo < p^k <= hi, counted (the fine grid's rungs; the registration's DERIVED figures recounted here)."""
    out = 0
    for p in _primes_upto(hi):
        q = p
        while q <= hi:
            if q > lo:
                out += 1
            q *= p
    return out


⟪SLOT 4⟫
def sources(need=()):
    """the sources the arms read; `need` (by part) names the heavy phases this part computes: 'live' (the three arms at HEAD), 'rules' (the
    rule arms' trace), 'written' (the written files, the public bytes, the prior banks), 'figures' (the four standing figures), 'chain_a1',
    'chain_a2' (the first half's quarters) and 'chain_b' (the second half), 'additive' (the shared files), 'efremote' (one ls-remote of
    SIDE-explicit-formula, the act part alone: main, the tags and the scratch branches' absence at the remote)."""
    import b616_record as R6
    import edit_route as ER
    import b641_record as R41
    import additive_shared as ADD
    import chain_page as CP
    REC = REC0
    # ### v1.39.8, (R382)(4) [S3], THE SUITE'S STATE READ ONE TIME (tools/standing/statecache.py): the banks and the state of the dict below read by
    # ### the run's first part and stored; a later part of the same run, every input unchanged (the relay's and the papers' status by the bytes of
    # ### each path, the kernels' heads, the settings), reads them from the cache; its commands captured afresh; RELAY_STATE_CACHE=off reads none
    _SC = __import__('standing.statecache', fromlist=['load'])
    # ### v1.39.21, (R382)(5) and (8): the cache read and written only where [S3] serves the act (tools/standing/legacy.py CARRIED) or in a
    # ### replay's child; an act before it reads the banks and the state in each part, as carried from b771, and computes no key
    _SC.ACT = '⟪ACT⟫'
    _sck, _scfp = _SC.key(RC_KEY, ROOT, (ROOT, PP), extra=('D:/.claude/settings.json',), heads=(EF, LV, KI)) if _SC.in_force() else ('-', None)
    _hit, _scw = _SC.load(_sck)
    _scr = _SC.patch_readers(ER, REC.R)   # ### v1.39.11 [S3]: the session's transcript read by its new lines (statecache.capture, bg_calls_of)
    face = read(FACE)
    lockn = sorted(f for f in os.listdir(D) if f.startswith('⟪ACT⟫_lockgate_notes'))
    tools = sorted(os.path.join(T, f) for f in os.listdir(T) if (f.startswith('⟪ACT⟫_') and f.endswith('.py')) or f in REPAIRED_TOOLS or f in NEW_TOOLS)
    local = os.path.join(ROOT, *K.LOCAL_BANK.split('/'))
    cit = jl('⟪ACT⟫_citation_check.json')
    try:
        REC.R._defect_short()
        refuses = False
    except TypeError:
        refuses = True
    t0 = time.time()
    cmds = capture_now()
    ranking = (rd('b705_i6_ranking.txt') or '').split(NL)
    gz_g, gz_p = os.path.join(D, '⟪ACT⟫_grid.json.gz'), os.path.join(D, '⟪ACT⟫_pairs.json.gz')
    S = dict(_hit, REC=REC, ER=ER, cmds=cmds, tracked=lambda p: bool(gs(ROOT, 'ls-files', '--', p).strip())) if _hit is not None else dict(
        REC=REC, ER=ER, face=face, ferry=rd('⟪ACT⟫_ferry.txt'), scan=rd('⟪ACT⟫_ferry_scan.txt'), stepz=rd('⟪ACT⟫_stepzero.txt'),
        readfirst=rd('⟪ACT⟫_readfirst.txt'), defects=rd('⟪ACT⟫_defects.txt'),
        lock=read(os.path.join(D, lockn[-1])) if lockn else '', lock_epoch=utc_epoch(face, 'locked at (UTC)'),
        seal=subprocess.run([sys.executable, '-X', 'utf8', os.path.join(T, 'reg_seal.py'), '--verify', FACE], capture_output=True, text=True,
                            encoding='utf-8', errors='replace').stdout,
        answers=rd('⟪ACT⟫_author_answers.txt'), answersj=jl('⟪ACT⟫_author_answers.json'), prerun=rd('⟪ACT⟫_arms_prerun.txt'), rl=jl('⟪ACT⟫_record_lines.json'),
        tests=jl('⟪ACT⟫_tests_stepzero.json'), testst=rd('⟪ACT⟫_tests_stepzero.txt'), withheld=jl('⟪ACT⟫_tests_withheld.json'),
        tracked_tests=sorted(os.path.basename(x) for x in gs(ROOT, 'ls-tree', '--name-only', PRE['relay'], 'tools/').split(NL)
                             if re.match(r'^test_.*\.(py|sh)$', os.path.basename(x))),
        sealj=jl('⟪ACT⟫_seal_hashes.json'), sealnow=sealed_now(), cmds=cmds, prev_cmds=prev_now(), cmdj=jl('⟪ACT⟫_commands.json'),
        cmdt=rd('⟪ACT⟫_commands.txt'), reads_bank=rd('⟪ACT⟫_read_calls.txt'), reads_json=jl('⟪ACT⟫_read_calls.json'),
        planted={t: run_test(t) for t in TESTS}, spec=spec_planted(), conv_bad=conv_alone(), suite=__import__('standing.repeat', fromlist=['src']).src(T, '⟪ACT⟫', 'checks'),
        citation=rd(K.CITATION_BANK), cit_at=iso_epoch(cit.get('first_at') or cit.get('at') or ''), cit_misses=cit.get('misses') or [],
        gate=rd('⟪ACT⟫_reg_gate.txt'), rowgen=rd('⟪ACT⟫_rowgen_stepzero.txt'),
        branch_lists=dict((repo, gs(repo, 'branch', '--list', *bs)) for repo, bs in K.DELETE),
        kept_tips=dict((b, gs(repo, 'rev-parse', '--verify', '--quiet', 'refs/heads/' + b)) for repo, b in K.KEPT_BRANCHES),
        repairdiffs=dict((n_, rd('⟪ACT⟫_repairdiff_%s.txt' % n_)) for n_ in CARRIED_NAMES), carry_banks=dict((n_, rd('⟪ACT⟫_carry_%s.txt' % n_)) for n_ in CARRIED_NAMES),
        spans=rd('⟪ACT⟫_carry_spans.txt'), rec_src=__import__('standing.repeat', fromlist=['src']).src(T, '⟪ACT⟫', 'record'),
        closing_src=__import__('standing.repeat', fromlist=['src']).src(T, '⟪ACT⟫', 'closing'),
        defshort=dict(prev=len(REC._defect_short(PREV_ACT)), refuses=refuses),
        defshort_⟪ACT⟫=REC._defect_short(ACTN), letters_seal=REC.letters_at_seal(ACTN),
        corrj=jl('⟪ACT⟫_corrigendum.json'), corrt=rd('⟪ACT⟫_corrigendum.txt'), corrigenda=rd('b675_corrigenda.txt'),
        corrigenda_tri=tri(ROOT, 'data/b675_corrigenda.txt', PRE['relay']),
        guard=rd('⟪ACT⟫_guard_dry.txt'), guardj=jl('⟪ACT⟫_guard_dry.json'),
        rootdry=rd('⟪ACT⟫_root_banks_dry.txt'), rootdryj=jl('⟪ACT⟫_root_banks_dry.json'),
        figj=jl('⟪ACT⟫_standing_figures.json'), figt=rd('⟪ACT⟫_standing_figures.txt'),
        # ### the standing clauses v6 (written at this act's step zero, (⟪RUL⟫)(2)) and its control, this act's bank
        standing_bank=read(os.path.join(ROOT, *STANDING_BANK.split('/'))), standing_v4=read(os.path.join(ROOT, *K.DATA_STANDING_V4.split('/'))),
        standing_v4_pre=cr0(blob(ROOT, '%s:%s' % (PRE['relay'], K.DATA_STANDING_V4))),
        standing_ctlj=jl('⟪ACT⟫_standing_control.json'), standing_ctl=rd('⟪ACT⟫_standing_control.txt'),
        visibility=read(os.path.join(ROOT, *K.REPO_VISIBILITY.split('/'))),
        membrane_src=read(os.path.join(T, 'act_membrane.py')), act_close_src=read(os.path.join(T, 'act_close.py')),
        letters_src=read(os.path.join(T, 'act_letters.py')), corr_src=read(os.path.join(T, '⟪ACT⟫_corrigendum.py')),
        hook_src=read(os.path.join(T, 'standing', 'hook.py')), hook_ctl=rd('⟪ACT⟫_hook_control.txt'), hook_refusals=rd('⟪ACT⟫_hook_refusals.txt'),
        settings=read('D:/.claude/settings.json'),
        # ### (⟪RUL⟫)(3)-(11): the act's figures and the arms' tags; the corrigendum's companions (the DIFFERS entry, ERRATA's); ⟪ACT⟫'s
        # ### registrations at each of their four commits and at HEAD, the prediction, the controls and the coefficients; the derivation; the
        # ### offset read; the surgery; the arms' history and retirement, the standing run list; the count route's price; the touch read
        act_cur=jl('act_current.json'), act_cur_z=_s(blob(ROOT, '%s:%s' % (K.ACT_CURRENT_COMMIT, K.ACT_CURRENT))),
        arm_tags=jl('arm_tags.json'), verifier_src=read(os.path.join(T, 'mirror_verify.py')),
        differs=rd('⟪ACT⟫_differs.txt'), errata=rd('⟪ACT⟫_errata.txt'), errata_pp=read(os.path.join(PP, 'ERRATA.md')),
⟪SLOT 5⟫
        reg_blobs=dict((p, (_s(blob(ROOT, '%s:%s' % (c, p))) or None, _s(blob(ROOT, 'HEAD:' + p)) or None)) for p, c in K.REG_COMMITS),
⟪SLOT 6⟫
        anc=dict((k, subprocess.run(['git', '-C', ROOT, 'merge-base', '--is-ancestor', a, b]).returncode == 0)
⟪SLOT 7⟫
        retired=list(STA.retired()), arms_src=read(os.path.join(T, 'standing', 'arms.py')),
        arms_src_now=cr0(raw(os.path.join(T, 'standing', 'arms.py'))), arms_src_pre=cr0(blob(ROOT, '%s:tools/standing/arms.py' % PRE['relay'])),
        count_route=rd('b719_count_route_price.txt'), count_route_now=cr0(raw(os.path.join(D, 'b719_count_route_price.txt'))),
        count_route_pre=cr0(blob(ROOT, '%s:data/b719_count_route_price.txt' % PRE['relay'])),
        errata_pp_now=cr0(raw(os.path.join(PP, 'ERRATA.md'))),
        standing_v7_now=cr0(raw(os.path.join(ROOT, *STANDING_BANK.split('/')))), standing_v7_pre=cr0(blob(ROOT, '%s:%s' % (PRE['relay'], STANDING_BANK))),
        arm_tags_raw=cr0(raw(os.path.join(D, 'arm_tags.json'))), arm_tags_pre=cr0(blob(ROOT, '%s:data/arm_tags.json' % PRE['relay'])),
        errata_pp_pre=cr0(blob(PP, '%s:ERRATA.md' % PRE['pp'])),
        version=read(os.path.join(T, 'standing', 'VERSION')),
        touch=rd('⟪ACT⟫_touch.txt'),
        author_words_pre=rd('⟪ACT⟫_author_words_preseal.txt'), author_words=rd('⟪ACT⟫_author_words.txt'),
        # ### N1: no dispatch at ⟪PREV⟫ or this act -- b712's runs read as banked (⟪PREV⟫'s form): its dispatch bank, its runner rows, its run banks
        port1j=jl('b712_port_port1.json'), port2j=jl('b712_port_port2.json'), dispj=jl('b712_dispatches.json'),
        runner_rows=jl('b712_runner_rows.json'), disp_now=os.path.exists(os.path.join(D, '⟪ACT⟫_dispatches.json')),
        runs={'port1': rd('b712_port_port1.txt'), 'port2': rd('b712_port_port2.txt'), 'join': rd('b712_runner_SIDE-faces-join_join.txt')},
        lv_wf_tip=read_blob(LV, '%s:%s' % (K.PORT_NEW_TIP, WF)) or '',
        lv_tip_on_main=subprocess.run(['git', '-C', LV, 'merge-base', '--is-ancestor', K.PORT_NEW_TIP, 'main']).returncode == 0,
        lv_main=gs(LV, 'rev-parse', 'main'), lv_v0100=_tag_peel(LV, 'v0.10.0'), lv_port=gs(LV, 'rev-parse', '--verify', '--quiet', 'refs/heads/' + K.PORT_BRANCH),
        lv_tags=[t for t in gs(LV, 'tag', '--list').split(NL) if t.strip()], lv_tip_tags=[t for t in gs(LV, 'tag', '--points-at', K.PORT_NEW_TIP).split(NL) if t.strip()],
        lv_remote={},
        join_files=[x for x in gs(KI, 'diff', '--name-only', KR.JOIN_TIP, KR.JOIN_NEW_TIP).split(NL) if x.strip()] if os.path.isdir(KI) else [],
        pp_remote_recut=None,
        rules=rd('⟪ACT⟫_rules.txt'),
        report=rd('⟪ACT⟫_report.txt'), reportj=jl('⟪ACT⟫_report.json'), report_tool=__import__('standing.repeat', fromlist=['has_tool']).has_tool(T, '⟪ACT⟫', 'report'),
        ef_main=gs(EF, 'rev-parse', 'main'), ef_tags=dict((t, _tag_peel(EF, t)) for t in ('v0.37', 'v0.1', 'v0.2')),
        ef_log=[l for l in gs(EF, 'log', '--first-parent', '--format=%H', K.EF_V037 + '..main').split(NL) if l.strip()],
        ef_tags_all=[t for t in gs(EF, 'tag', '--list').split(NL) if t.strip()], ef_remote={},
        join_main=gs(KI, 'rev-parse', 'main') if os.path.isdir(KI) else '', join_tags=[t for t in gs(KI, 'tag', '--list').split(NL) if t.strip()] if os.path.isdir(KI) else [],
        rf_diff=None, rf_hand_now=blob(ROOT, 'HEAD:data/⟪ACT⟫_readfirst.txt'),
        rf_hand_z=blob(ROOT, '%s:data/⟪ACT⟫_readfirst.txt' % K.STEPZERO_BANKS) if K.STEPZERO_BANKS else None,
        asec=jl('⟪ACT⟫_arm_seconds.json'), asect=rd('⟪ACT⟫_arm_seconds.txt'),
        shared=dict((p, (cr0(blob(ROOT, '%s:%s' % (PRE['relay'], p))), cr0(raw(os.path.join(ROOT, *p.split('/')))), cr0(blob(ROOT, 'HEAD:' + p))))
                    for p in K.SHARED_APPENDED),
⟪SLOT 8⟫
        files=dict(stepzero=files_of(ROOT, K.STEPZERO_BANKS) if K.STEPZERO_BANKS else [], c1=files_of(ROOT, K.C1_RELAY), c1pp=files_of(PP, K.C1_PP),
⟪SLOT 9⟫
                   reg=files_of(ROOT, K.REG_COMMIT), actcur=files_of(ROOT, K.ACT_CURRENT_COMMIT)),
        tracked=lambda p: bool(gs(ROOT, 'ls-files', '--', p).strip()),
        standing=STANDING, wf=wf_state(),
        export_present=os.path.exists(os.path.join(ROOT, *EXPORT.split('/'))), export_log=gs(ROOT, 'log', '--all', '--format=%h', '--', EXPORT),
        export_index=gs(ROOT, 'ls-files', '--', EXPORT), export_status=gs(ROOT, 'status', '--porcelain', '--', EXPORT),
        local_present=os.path.exists(local), local_log=gs(ROOT, 'log', '--all', '--format=%h', '--', K.LOCAL_BANK),
        local_index=gs(ROOT, 'ls-files', '--', K.LOCAL_BANK), local_status=gs(ROOT, 'status', '--porcelain', '--', K.LOCAL_BANK),
        arj=jl('⟪ACT⟫_act_root.json'), arj0=jl('⟪PREV⟫_act_root.json'), art=rd('⟪ACT⟫_act_root.txt'), rootsf=rd('act_roots.txt'),
        rootbanks=jl('⟪ACT⟫_root_banks.json'), route_list=REC.root_banks(),
        pushout=(files_of(ROOT, K.STEPZERO) if K.STEPZERO else [], bool(K.STEPZERO) and subprocess.run(['git', '-C', ROOT, 'merge-base', '--is-ancestor', K.STEPZERO, 'HEAD']).returncode == 0),
        inst={f: (cr0(blob(ROOT, PRE['relay'] + ':tools/' + f)), cr0(raw(os.path.join(T, *f.split('/')))), cr0(blob(ROOT, 'HEAD:tools/' + f)))
              for f in INST},
        find=read(os.path.join(PP, 'FINDINGS.md')), ot=read(os.path.join(PP, 'OPEN_TRAILS.md')),
        currents={p: tri(PP, p, PRE['pp']) for p in CURRENTS},
        pp_renames=gs(PP, 'diff', '--name-status', '-M', PRE['pp'], 'HEAD'),
        ot_pre=cr0(blob(PP, PRE['pp'] + ':OPEN_TRAILS.md')), ot_now=cr0(raw(os.path.join(PP, 'OPEN_TRAILS.md'))),
        fi_pre=cr0(blob(PP, PRE['pp'] + ':FINDINGS.md')), fi_now=cr0(raw(os.path.join(PP, 'FINDINGS.md'))),
        page_changed=[x for x in (gs(PP, 'diff', '--name-only', PRE['pp'], 'HEAD', '--', K.FACES_PAGE) + NL + gs(PP, 'diff', '--name-only', '--', K.FACES_PAGE)).split(NL) if x.strip()],
        kern_face=(jl('⟪ACT⟫_kernels_face.json').get('kernels') or {}), kerns_read=list(dict.fromkeys(REC._kerns())) + ['SIDE-faces-join'],
        tools=tools, tooltext={f: strip_prose(_act_code(f)) for f in tools},
        artefacts=gs(ROOT, 'ls-files', 'data/anthropic-zeta23'),
        mustfail=not os.path.exists(os.path.join(D, '⟪ACT⟫_mustnotexist.txt')),
        steps=jl('⟪ACT⟫_steps.json').get('rows') or [],
        fj=jl('⟪ACT⟫_findings.json'), tj=jl('⟪ACT⟫_trail.json'), sc=jl('⟪ACT⟫_scores.json'), desk=rd('⟪ACT⟫_desk_notes.txt'), tfj=jl('⟪ACT⟫_table_final.json'),
        lsr=None,
        rlog=[(l.split(' ', 2)[0], l.split(' ', 2)[2] if l.count(' ') >= 2 else '', int(l.split(' ', 2)[1])) for l in
              gs(ROOT, 'log', '--reverse', '--format=%h %ct %s', PRE['relay'] + '..HEAD').split(NL) if l.strip()],
        plog=[(l.split(' ', 2)[0], l.split(' ', 2)[2] if l.count(' ') >= 2 else '', int(l.split(' ', 2)[1])) for l in
              gs(PP, 'log', '--reverse', '--format=%h %ct %s', PRE['pp'] + '..HEAD').split(NL) if l.strip()],
    )
    _scs = _SC.store(_sck, S, restored=('REC', 'ER', 'tracked'), part=PART) if _hit is None else (False, [], _scw)   # ### v1.39.8 [S3]: stored before the part's own phases
    S['state_cache'] = ('READ FROM THE CACHE: ' if _hit is not None else 'READ BY THIS PART; ') + _scs[2] + ' ; the key ' + _sck
    S['state_cache'] += ' ; %s: %s' % (_scr, _SC.reads_line())   # ### v1.39.11 [S3]
    S['first_delete_ts'] = _first_ts(cmds, lambda c: bool(REC.delete_shape(c)[0]))
    S['first_listing_ts'] = _first_ts(cmds, lambda c: re.search(r'branch\s+--merged', c) is not None)
    S['onset_cmds'] = [r['n'] for r in cmds if r['tool'] in ('Bash', 'PowerShell') and re.search(r'python[^\n|&;]*(b70\d_onset\.py|witness_balls\.py|witness_terms\.py)', r['cmd'])]
    if 'efremote' in need:
        refs = {}
        for l in git(EF, 'ls-remote', 'origin')[1].split(NL):
            if '\t' in l:
                sha, ref = l.split('\t', 1)
                refs[ref.strip()] = sha.strip()
        S['ef_remote'] = refs
        S['pp_remote_recut'] = git(PP, 'ls-remote', 'origin', 'refs/heads/' + K.RECUT_BRANCH)[1].strip()   # ### (⟪RUL⟫)(2)(iii): the branch at its tip
    if 'lvremote' in need:
        refs = {}
        for l in git(LV, 'ls-remote', 'origin')[1].split(NL):
            if '\t' in l:
                sha, ref = l.split('\t', 1)
                refs[ref.strip()] = sha.strip()
        S['lv_remote'] = refs
    S['root_at_commit'] = _root_named_at_commit(S['arj'])
    S['secs_ct'] = dict((p, _ct(ROOT, gs(ROOT, 'log', '-1', '--format=%H', '--', 'data/⟪ACT⟫_arm_seconds_%s.json' % p))) for p in KS.PARTS)
    S['root_ct'] = _ct(ROOT, (S['arj'].get('commit') or {}).get('relay') or '')
    S['phase_secs'] = {'the banks and the state': time.time() - t0}
    S['pp_allowed'] = sorted(set(K.PP_WRITTEN))
    t1 = time.time()
    S['live'] = live_half(1) if 'live' in need else live_half(0) if 'live_a' in need else dict(names=[], nsm=[], ac=[], ac_counts={}, mh=[], mh_per={}, secs=(0, 0, 0))
    S['phase_secs']['the three arms at HEAD' + (' (G-NO-SORRY-MAIN`s first half alone)' if 'live_a' in need else '' if 'live' in need else ' (not in this part)')] = time.time() - t1
    t1 = time.time()
    S['ra'] = ra_sources(S['lock_epoch']) if 'rules' in need else {}
    S['phase_secs']['the rule arms` trace' + ('' if 'rules' in need else ' (not in this part)')] = time.time() - t1
    t1 = time.time()
    if 'figures' in need:
        import b706_standing_figures as SF6   # ### b706's tool, unedited: the readers over b706's roster at the unversioned names
        base = jl('⟪PREV⟫_standing_figures.json')
        S['fig'] = SF6.all_figures(baseline=((base.get('pins') or {}).get('rows') or {}), remote=KC0.remote_refs)
        S['fig_prev'] = base
        S['fig_prev_name'] = '⟪PREV⟫_standing_figures.json (⟪PREV⟫`s figures; the readers over b706`s roster, data/b706_roster_read.json)'
    else:
        S['fig'], S['fig_prev'], S['fig_prev_name'] = {}, {}, ''
    S['phase_secs']['the four standing figures' + ('' if 'figures' in need else ' (not in this part)')] = time.time() - t1
    t1 = time.time()
    S['kerns_read'] = list(dict.fromkeys(S['kerns_read'] + ['SIDE-dirichlet-mod-24'])); S['kern_now'] = kern_now(S['kern_face']) if S['kern_face'] else {}   # noqa: E702  ### v1.36.6, (R369)(4)(iv): the reader of the kernels face (:611's list) names SIDE-dirichlet-mod-24, as its writer does (record.tpl :634); on this line, :611's bytes kept for b758's sealed override by mark (f8d771e18f03, an edit of them refusing b758's render), the line count kept
    ch = set(x for x in gs(PP, 'diff', '--name-only', PRE['pp']).split(NL) if x.strip())
    ch |= set(x for x in gs(PP, 'diff', '--name-only', PRE['pp'], 'HEAD').split(NL) if x.strip())
    S['pp_changed'] = sorted(ch)
    S['ledger_adds'] = appended(S['fi_pre'], S['fi_now']) + NL + appended(S['ot_pre'], S['ot_now'])
    S['globs'] = wl_globs(face)
    S['outside'] = [n for n in R41.OAI_NEEDLES if n in S['ledger_adds']]
    if 'written' in need:
        S['written'] = written_files()
        S['nd_sets'] = R6.nd_sets()
        pub = [S['ledger_adds']]
        for f in sorted(os.listdir(D)):
            if f.startswith(('⟪ACT⟫_', 'audit_⟪ACT⟫_')) and os.path.isfile(os.path.join(D, f)) and not f.endswith(('.gz', '.png', '.jsonl')):
                pub.append(read(os.path.join(D, f)))
        pub += [read(f) for f in tools]
        pub += [S['lv_wf_tip'] or '']
        S['nd_pub'] = R6.nd_hits(NL.join(pub), S['nd_sets'])[0]
        shared = set(ADD.shared_files()) | set(K.SHARED_APPENDED)
        pre_ids = {}
        for l in git(ROOT, 'ls-tree', '-r', PRE['relay'], '--', 'data/')[1].split(NL):
            if '\t' in l:
                meta, p = l.split('\t', 1)
                pre_ids[p] = meta.split()[2]
        bad = []
        for p, i in pre_ids.items():
            if os.path.basename(p) in TABLE_FILES or p in shared:
                continue
            fp = os.path.join(ROOT, p)
            rb = open(fp, 'rb').read() if os.path.exists(fp) else None
            if rb is None or i not in (blob_id(rb), blob_id(cr0(rb))):
                bad.append(p)
        S['prior_bad'], S['prior_n'] = bad, len(pre_ids)
    else:
        S['written'], S['nd_pub'], S['prior_bad'], S['prior_n'] = [], {}, [], 0
    S['phase_secs']['the written files, the public bytes and the prior banks' + ('' if 'written' in need else ' (not in this part)')] = time.time() - t1
    t1 = time.time()
    S['roots_pre'] = cr0(blob(ROOT, PRE['relay'] + ':data/act_roots.txt'))
    S['roots_now'] = cr0(raw(os.path.join(D, 'act_roots.txt')))
    S['bank_mtimes'] = {}
    for it in (S['arj'].get('items') or []):
        p = it.split()[0]
        if p.startswith('data/') and os.path.exists(os.path.join(ROOT, *p.split('/'))):
            S['bank_mtimes'][p] = os.path.getmtime(os.path.join(ROOT, *p.split('/')))
    import act_root as AR
    S['order_slack'] = AR.ORDER_SLACK
    S['boundary'] = boundary()
    S['ar_verify'], S['ar_reads'], S['half_a'] = [], {}, {}
    for q in range(len(KS.CHAIN_QUARTERS)):
        if 'chain_a%d' % (q + 1) in need:
            S['ar_verify'], S['ar_reads'] = quarter_verify(q)
    if 'chain_b' in need:
        S['ar_verify'], S['ar_reads'] = half_verify(1)
    S['phase_secs']['the act-root chain`s part' + ('' if any(x in need for x in CHAIN_KEYS) else ' (not in this part)')] = time.time() - t1
    t1 = time.time()
    if 'additive' in need:
        try:
            S['additive'] = ADD.check(worktree=True)
        except Exception as e:
            S['additive'] = [('raised', type(e).__name__, [('x', [])])]
    else:
        S['additive'] = []
    S['phase_secs']['the shared additive files' + ('' if 'additive' in need else ' (not in this part)')] = time.time() - t1
    return S


# ### the eight test files not clean at step zero: the three b706 carried and the five readers the renames of (R316)(3) broke (data/⟪ACT⟫_defects.txt, the events);
# ### test_chain_page.py TIMED OUT at 580 s twice at this act's step zero (data/⟪ACT⟫_stepzero.txt :56), no case read, so its failing list is empty
STEPZERO_FAILING = {'test_chain_page.py': [], 'test_chain_page_b629.py': ['(8)'], 'test_chain_page_b638.py': ['(4)', '(5)', '(6)', '(7)'],
                    'test_composer_b646.py': ['(10)', '(11)', '(17)', '(19)'], 'test_composer_b647.py': ['(4)', '(5)', '(7)', '(9)', '(17)', '(18)'],
                    'test_composer_b649.py': [], 'test_g_chain_page.py': ['(1)'], 'test_name_b649.py': ['(5)']}


def tests_ok(S):
    """Component 8, the Edit tool: this act's step zero ran no test (data/⟪ACT⟫_stepzero.txt :63-:64, N1: no lean on the host) -- its tests
    section saying so, no tests bank of this act's written, nothing withheld; ⟪PREV⟫'s run of the tracked test files (tests_ok_⟪PREV⟫) not carried."""
    return 'not run at this step zero' in S['stepz'] and 'N1: no lean on the host' in S['stepz'] and not S['tests'] and not S['testst'] \
        and not S['withheld']


def tests_ok_⟪PREV⟫(S):
    j = S['tests']
    names = sorted(S['tracked_tests'])
    nf = dict((n, x['failing']) for n, x in j.items() if x['rc'] != 0 or x['failing'])
    return bool(names) and sorted(j) == names and sorted(nf) == sorted(STEPZERO_FAILING) \
        and all(sorted(nf[n]) == sorted(STEPZERO_FAILING[n]) for n in nf if STEPZERO_FAILING[n]) \
        and 'b704_nodes_zeta.txt' in (j.get('test_chain_page.py') or {}).get('args', []) \
        and S['withheld'] == {} and 'test_elab_reader_b634.py' in j \
        and ('TEST FILES %d ; RUN %d ; WITHHELD 0 ; NOT CLEAN 8' % (len(names), len(names))) in unwrap(S['testst'])


UNANSWERED = "The user doesn't want to proceed with this tool use"


def post_seal_named(face):
    """(⟪PRUL⟫)(3)(i): the face's row `### POST-SEAL PROMPTS NAMED: <n>[ (the root`s prompt)]` read as n; NONE or no row reads 0."""
    m = re.search(r'### POST-SEAL PROMPTS NAMED: (NONE|\d+)', face or '')
    return 0 if not m or m.group(1) == 'NONE' else int(m.group(1))


def answers_bank_ok(a, answersj, lock_epoch, face, act, floors):
    """the answers bank's form for <act>, pure in its arguments: its prompt count the bank's own, each prompt with two options or more and its
    result, the calls at or above the floors, and every call after the lock named on the face's post-seal row ((⟪PRUL⟫)(3)(i))."""
    m = re.search(r'^### %s -- THE AUTHOR`S ANSWERS, (\d+) prompt\(s\)' % act, a, re.M)
    heads = re.findall(r'^### PROMPT \d+ \(', a, re.M)
    calls = re.findall(r'^### CALL tool-use id ', a, re.M)
    res = re.findall(r'^RESULT \(transcript line [^)]*\): (.*)$', a, re.M)
    if not m or int(m.group(1)) != len(heads) or len(heads) < floors['prompts'] or len(calls) < floors['calls']:
        return False
    per = [len(re.findall(r'^  OPTION \d+', p, re.M)) for p in re.split(r'^### PROMPT \d+ \(', a, flags=re.M)[1:]]
    lk = lock_epoch
    after = [c for c in (answersj or {}).get('calls') or [] if lk and iso_epoch((c.get('ts') or '')[:19] + 'Z') and iso_epoch((c.get('ts') or '')[:19] + 'Z') > lk]
    return all(x >= 2 for x in per) and len(res) == len(calls) and not any(UNANSWERED in r or '### NO RESULT' in r for r in res) \
        and len(after) <= post_seal_named(face)


def answers_ok(S):
    """the answers bank at HEAD under answers_bank_ok, this act's floors."""
    return answers_bank_ok(S['answers'], S['answersj'], S['lock_epoch'], S['face'], ACTN, FLOORS)


def no_local_lean(S):
    return bool(S['cmds']) and not [r for r in S['cmds'] if r['tool'] in ('Bash', 'PowerShell') and S['REC'].local_lean(r['cmd'])]


# ================================================================== (⟪RUL⟫) STEP ZERO: THE CITATION CHECK, THE BRANCHES, THE READ-FIRST BANK
# ### the ferry's read-first list (data/⟪ACT⟫_ferry.txt :47) by its banked rows (data/⟪ACT⟫_readfirst.txt :16-:33), the act's own beyond it :36-:39
# ### Component 8, the Edit tool: the readfirst bank's rows as ⟪ACT⟫'s step zero wrote them (⟪PREV⟫'s needles, carried by the substitution, named
# ### banks of b719's and b718's under ⟪PREV⟫'s name)
⟪SLOT 10⟫
NAMED_PUSH = sorted(b for _r, bs in K.DELETE for b in bs)   # ### (⟪RUL⟫)(8): five refs, relay's three (closing, preroot, record) and PLACE-papers' two
SCRATCH = ()                  # ### no scratch branch deleted this act: port-b707 kept ((⟪RUL⟫)(7))
from standing import allow as STW   # noqa: E402  ### (⟪PRUL⟫)(3)(i): the allowances read from the ruling and the author's words, not floors in the code


def readfirst_ok(S):
    z = unwrap(S['readfirst'])
    return bool(z) and all(x in z for x in READFIRST_NEEDLES) and "THE FERRY'S READ-FIRST LIST" in z and "THE ACT'S OWN BEYOND THE LIST" in z


def branches_ok(S):
    """(⟪RUL⟫)(7): the three refs gone from relay's and PLACE-papers' lists (push-⟪PREV⟫-closing and push-⟪PREV⟫-record on relay, push-⟪PREV⟫-record on
    PLACE-papers), each named in the step-zero bank's branch row with its tip; port-b707 kept at its tip cb0aea56."""
    z = unwrap(S['stepz'])
    left = dict((r, sorted(x.strip() for x in v.split(NL) if x.strip())) for r, v in S['branch_lists'].items())
    return all(v == [] for v in left.values()) and len(left) == 2 and len(NAMED_PUSH) == 5 and all(b in z for b in NAMED_PUSH) \
        and 'port-b707' in z and 'KEPT' in z and S['kept_tips'].get(K.PORT_BRANCH) == K.PORT_TIP


def branches_banked_ok(S):
    """the deletes recorded in the step-zero bank (its branch row names each branch, its repository and its tip), the bank in the step-zero
    banks' commit; the citation check before the first delete; port-b707 kept at its tip."""
    z = unwrap(S['stepz'])
    fd = S['first_delete_ts']
    tips = re.findall(r'push-⟪PREV⟫-\w+ \(([0-9a-f]{7,8})', z)
    return len(tips) >= len(NAMED_PUSH) == 5 and 'data/⟪ACT⟫_stepzero.txt' in S['files']['stepzero'] and bool(fd) \
        and bool(S['cit_at']) and S['cit_at'] < fd and S['kept_tips'].get(K.PORT_BRANCH) == K.PORT_TIP


def deletes_one_ok(S):
    """every branch delete of the act one branch, no glob, no variable, nothing chained after; (⟪PRUL⟫)(3)(i): each delete's branch read against the
    ruling's own delete clauses and the author's words through tools/standing/allow.py (deletes_read), not a list in this code -- port-b707,
    the ruling's NOT deleted, refused there; every branch the step-zero list names deleted."""
    sh_ = [r for r in S['cmds'] if r['tool'] in ('Bash', 'PowerShell')]
    shapes = [(S['REC'].delete_shape(r['cmd']), S['REC'].chained_after(r['cmd'])) for r in sh_]
    shapes = [(s, c) for s, c in shapes if s[0]]
    got = sorted(x for (d, _g, _v), _c in shapes for x in d)
    rd_ = STW.deletes_read([('-', b) for b in got], S['ferry'], STW.words_of(ACTN))
    # ### v1.15.0, (R345)(2)(iii): the kept clause read by the standing reader in either of the ruling's wordings, no act's override; "port-b707 kept;" stands for the acts that wrote it
    return bool(shapes) and all(len(d) == 1 and not gl and not vs and not c for (d, gl, vs), c in shapes) \
        and rd_['ok'] and all(b in got for b in NAMED_PUSH) and K.PORT_BRANCH not in got \
        and (K.PORT_BRANCH in rd_['kept'] or ('%s kept;' % K.PORT_BRANCH) in S['ferry'] or bool(STW.kept_clause(S['ferry']))) \
        and ('BRANCH DELETES OF ONE BRANCH, NO GLOB, NO VARIABLE AND NOTHING CHAINED AFTER %d OF %d' % (len(shapes), len(shapes))) in S['cmdt']


def listings_before_ok(S):
    """the listing `git branch --merged` printed in the capture before the first delete; every branch deleted named in the step-zero bank's row
    as merged (no branches bank this act)."""
    z = unwrap(S['stepz'])
    return bool(S['first_listing_ts']) and bool(S['first_delete_ts']) and S['first_listing_ts'] < S['first_delete_ts'] \
        and 'each listed by --merged first' in z and all(b in z for b in NAMED_PUSH)


def dry_step_ok(S):
    g = S['gate']
    return '--- THE DRY-RUN STEP ((R267)(2))' in g and 'ENTRY : table cells NONE ; screens QUIET' in g and 'TRAIL : table cells NONE ; screens QUIET' in g \
        and 'THE TRAIL`S DEFECTS LINE EQUAL TO THE DEFECTS BANK True' in g and 'THE TRAIL`S RESOLVED LINE EQUAL TO THE DEFECTS BANK True' in g \
        and '### ### **THE DRY-RUN STEP : CLEAN**' in g and '### ### **GATE VERDICT : CLEAR**' in g


# ### (⟪RUL⟫)(2)(iii), standing clauses v2 row (54), ARMS READ STRUCTURE: the gate's '### NO VERDICT LINE' rows read by the bank each row names and
# ### not by a list of names -- b709's and ⟪PREV⟫'s lists named their own acts' banks, and the carry's substitution turned ⟪PREV⟫'s entry into a bank
# ### that does not exist (data/⟪PREV⟫_prints_v0.17.txt for b708's data/b708_prints_v0.17.txt). A row passes where its bank exists, is not empty and
# ### carries no verdict line by the closing tool's own reader (tools/⟪ACT⟫_closing.py VLINE); a row naming no bank, an absent or empty bank, or a
# ### verdict-bearing bank printed without its verdict fails. The gate writes no JSON bank, so its text is read (data/⟪ACT⟫_repair_controls.txt (iii)).
# ### ⟪ACT⟫'s repair before the seal (defect (q)): the reader is the one that printed the row -- the closing's section rows print by its `vtail`
# ### (tools/⟪ACT⟫_closing.py :99-:101, a verdict at the line's first column), not by `vline` (:91, any indent), which the comment above named;
# ### an indented bank foot (data/⟪ACT⟫_pins_census.txt's controls line) read as a verdict the closing never prints.
NO_VERDICT_ROW = re.compile(r'\(relay (data/[^\s)]+)\): ### NO VERDICT LINE')
VLINE_FORM = re.compile(r'(?ms)^### ### \*\*(.*?)\*\*\s*$')


def no_verdict_line_ok(g, root=ROOT):
    for l in (g or '').split(NL):
        if '### NO VERDICT LINE' not in l:
            continue
        m = NO_VERDICT_ROW.search(l)
        if not m:
            return False
        p = os.path.join(root, *m.group(1).split('/'))
        t = open(p, encoding='utf-8', errors='replace').read() if os.path.isfile(p) else ''
        if not t.strip() or VLINE_FORM.search(t):
            return False
    return True


# ### ⟪ACT⟫'s closing sections (tools/⟪ACT⟫_closing.py act_sections), each title read in the gate's record and in the closing's source
⟪SLOT 11⟫


def closing_dry_ok(S):
    g = S['gate']
    return '--- THE CLOSING DRY-RUN STEP (b675 rules row 1)' in g and '### ### **THE CLOSING DRY-RUN STEP : CLEAN**' in g \
        and ('%s closed:' % ACT_NOW) in g and all(('THE %s' % s) in g for s in CLOSING_SECTIONS) and 'THE STANDING REPORT' in g \
        and not_found_outside_design(g, ACT_NOW) == [] \
        and '### THE STANDING ARMS' in g and '### THE KERNELS' in g and 'CLAIM ' in g and no_verdict_line_ok(g)


def citation_ok(S):
⟪SLOT 12⟫
    c = S['citation']
    m = re.search(r'(?<!ANSWER )CITES CHECKED (\d+) ; OK (\d+) ; MISSES (\d+)', c)
    return bool(m) and int(m.group(1)) == int(m.group(2)) + int(m.group(3)) > 0 and 'A GATE STEP AT STEP ZERO' in c \
⟪SLOT 13⟫
        and bool(S['cit_at']) and bool(S['t'].get('stepzero')) \
        and S['cit_at'] < S['t']['stepzero'] and bool(S['t'].get('c1')) and S['t']['stepzero'] <= S['t']['c1']


def rowgen_ok(S):
    return '### ### **CONSTELLATION EXIT 0 ; ROWGEN DIFF EXIT 0 ; TABLES 19 ; RE-POINTED 8.**' in S['rowgen']


def weight_ok(S):
    # ### this act's needles: ⟪PREV⟫'s head line as its closing prints it (data/⟪PREV⟫_closing.txt :1) and the record's commits the repaired builder read
⟪SLOT 14⟫


# ### (R315)(2)(c), b705's repaired predicate, carried: the checks the root prompt requires are admitted after the seal, each printed with its
# ### time by the record tool's control; every other check before the lock and before the step it governs.
ROOT_PROMPT = re.compile(r'\broot\b', re.I)


def _answers_checked(S, floors, act=708, lock_key='lock_epoch'):
    c = S['citation']
    stamps = re.findall(r'### \(R278\)\(4\) THE MID-ACT CHECK \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\): the (?:navigator`s )?answer carrying \'([^\']+)\'', c)
    figs = re.findall(r'ANSWER CITES CHECKED (\d+) ; OK (\d+) ; MISSES (\d+)(?: -- RAISED: ([^*]*?))?\.\*\*', c)
    last = {}
    for (t_, n_), f_ in zip(stamps, figs):
        last[n_] = f_
    later = all(m_ == '0' or (bool(r_) and all(re.match(r'^data/b(\d{3})_\S+$', x.strip()) and int(re.match(r'^data/b(\d{3})_', x.strip()).group(1)) > act
                                               for x in (r_ or '').split(';') if x.strip())) for _c, _o, m_, r_ in last.values())
    lk = S[lock_key] or 10 ** 12
    times = [iso_epoch(t_) for t_, _n in stamps]
    rootc = [(x, t_, n) for x, (t_, n) in zip(times, stamps) if x and x >= lk]
    return len(stamps) >= max(floors, 1) and len(figs) >= len(stamps) and later and all(times) and bool(rootc) == (S.get(lock_key) is not None and bool(S.get('root_prompted', rootc)))


def answers_checked_ok(S):
    return _answers_checked(S, FLOORS['checks'])


# ### no word of the author's before the seal this act (no data/⟪ACT⟫_author_words_preseal.txt): every check stamp is the root prompt's
PRESEAL_NEEDLES = ()


def answers_before_ok(S):
    """(⟪PRUL⟫)(3)(i): the prompts the answers bank carries read against the allowance tools/standing/allow.py reads from the ruling ("the root's
    prompt put once") and the author's-words heads (prompts_read), not a floor in this code -- every prompt allowed, none unbanked; each check
    stamp after the lock and at or before the root (data/⟪ACT⟫_act_root.json, within the chain's order slack), one at least."""
    st = re.findall(r'### \(R278\)\(4\) THE MID-ACT CHECK \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\): the (?:navigator`s )?answer carrying \'([^\']+)\'', S['citation'])
    lk = S['lock_epoch']
    root_at = S['arj'].get('at_epoch')
    pre = [(iso_epoch(t), n) for t, n in st if n in PRESEAL_NEEDLES]
    post = [iso_epoch(t) for t, n in st if n not in PRESEAL_NEEDLES]
    pr = STW.prompts_read(S['answers'], S['ferry'], STW.words_of(ACTN))
    return pr['ok'] and len(pr['rows']) >= 1 and lk is not None and root_at is not None and len(post) >= 1 and None not in post \
        and not pre and all(lk <= x <= root_at + S['order_slack'] for x in post)


CHECK_STAMP = re.compile(r'(### \(R278\)\(4\) THE MID-ACT CHECK \()\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ(\))')


def answers_plant(S):
    """(⟪RUL⟫)(2)(iv), standing clauses v2 row (55): G-ANSWERS-BEFORE-WRITES given a control that fails -- every check stamp in the citation bank
    moved after the write it governs, the landing and the lock and the root among them (to 2099-01-01T00:00:00Z), so the mutated copy carries
    an answer checked after it was acted on. ⟪PREV⟫'s plant appended a prompt to the answers bank where the predicate reads one prompt or more,
    so the mutated copy passed and the control could not fire (⟪PREV⟫'s events; data/⟪ACT⟫_repair_controls.txt (iv))."""
    return put(S, 'citation', CHECK_STAMP.sub(r'\g<1>2099-01-01T00:00:00Z\2', S['citation']))


# ================================================================== (⟪RUL⟫)(1)-(2): THE RECORD LINES, THE CORRIGENDUM, THE WRITE LIST
def scorer_banks_ok(S):
    n = ''.join(strip_prose(_fn_src(S['rec_src'], f)) for f in ('_n1', '_n2', '_n3', '_n4'))
    sc = strip_prose(_fn_src(S['rec_src'], 'scores'))
    ft = strip_prose(_fn_src(S['rec_src'], '_finding_text'))
    # ### Component 7: ⟪ACT⟫'s scorers read the command bank and the pin's rows (N1), the derivation (N2-N3), the seal and step banks (N4); N3
    # ### reads the act's findings BANK (data/⟪ACT⟫_findings.json, `_findings.json`), not the ledger, so the bank's name is read apart
    return bool(n) and '_commands.json' in n and '_pin_rows.json' in n and '_derivation.txt' in n \
        and '_seal_hashes.json' in n and '_steps.json' in n and 'jl(HASHES)' in n \
        and not re.search(r'\b(FIND|OT)\b|FINDINGS|OPEN_TRAILS|(?<!_)findings|entry_line', n) \
        and "os.path.isfile(os.path.join(D, '%s_scores.json' % ACT))" in sc and 'scores_line(S)' in ft and "jl('%s_scores.json' % ACT)" in ft


def entry_scores_ok(S):
    want = conv(S['REC'].scores_line(S['sc'])) if S['sc'] else None
    blk = _entry_block(S)
    got = [l for l in blk.split(NL) if l.startswith('**The scores.**')]
    return bool(want) and bool(S['sc']) and got == [want]


# ### the title by its objects (the ferry's Component 6), compared after case-folding the article alone (b706's repaired predicate, carried):
# ### ⟪ACT⟫'s objects (the ferry's Component 7 form, adjusted to what the act did): the least negative index and b(n) at each discriminant, the
# ### law on its clauses; H-24 (refuted on the pair, its two readings) and H-47; the derivation to the step named; the offset post hoc with its
# ### hypothesis; the surgery carried; the arms retired
# ### ⟪ACT⟫'s title by its objects (the record tool's _title, printed by a scratch script writing nothing), set by the Edit tool after the lock,
# ### before the seal, in place of ⟪PREV⟫'s carried needles (events (4))
# ### Component 8, the Edit tool: ⟪ACT⟫'s title (the ferry's Component 8 form adjusted to what the act did), from the banks as they stand
⟪SLOT 15⟫


def _fold_article(t):
    """b706's fold of the article, carried."""
    return re.sub(r'^(## )(The|A|An)( )', lambda m: m.group(1) + m.group(2).lower() + m.group(3), t)


def entry_title_ok(S):
    # ### v1.20.0, (R350)(2)(i), b739 events (3): the needles read under the fold the title gets (tools/standing/armnorm.py), not unfolded
    import armnorm as AN
    e = S['fj'].get('entry_line')
    t = S['REC']._title()
    return bool(e) and fline(S, e) == conv(t) and AN.title_ok(t, AN.at_close(TITLE_NEEDLES, '⟪ACT⟫'))   # ### v1.38.15, (R374)(5) [K6]: the roster figure read at the close


def trail_tail(S):
    t = S['ot']
    i = t.find(conv(S['REC'].TRAIL_HEAD()))
    return t[i:] if i >= 0 else ''


# ### (⟪RUL⟫)(2)(i), standing clauses v2 row (52): the trail's Defects and Resolved lines and the three trail-equality arms read THE LETTERS ENTERED
# ### BEFORE THE SEAL (S['letters_seal']: the list the seal records, tools/⟪ACT⟫_record.py letters_at_seal) and not the defects bank as it stands
# ### -- a finding after the seal is an event in the closing's events section, not a letter (⟪PREV⟫'s three trail arms failed on the late letter (i)).
# ### Where the act is not sealed the list is None and the arms fail.
def trail_defects_ok(S):
    m = re.search(r'^\*\*Defects\*\* \(relay data/⟪ACT⟫_defects\.txt\): (.*)\.$', trail_tail(S), re.M)
    seal = S['letters_seal']
    return seal is not None and 'THE TRAIL`S DEFECTS LINE EQUAL TO THE DEFECTS BANK True' in S['gate'] and bool(m) \
        and m.group(1) == conv(__import__('standing.ledgers', fromlist=['defects_body']).defects_body(ACTN, seal))   # ### v1.35.0, [U2]: the one reading


RESOLVED = re.compile(r'^\*\*Resolved by the seat, for the author’s strike:\*\* .*\((\d+)\) the (\w+) navigator (?:miss|misses)'
⟪SLOT 16⟫


def trail_resolved_ok(S):
    m = RESOLVED.search(trail_tail(S))
    if S['letters_seal'] is None:
        return False
    nav, seat = _owners(S['letters_seal'])
    cw = (lambda n_, a_=(PREV_ACT if PREV else ACT_NOW): __import__('standing.nextact', fromlist=['count_word']).count_word(n_, a_, S['REC'].num_word))   # ### v1.38.3, [K8]: the count word of the act whose trail is read
    return 'THE TRAIL`S RESOLVED LINE EQUAL TO THE DEFECTS BANK True' in S['gate'] and bool(m) and cw(nav) == m.group(2) \
        and cw(seat) == m.group(3)


def corrigendum_ok(S):
⟪SLOT 17⟫
    j = S['corrj']
    e = j.get('entry_line')
    now, pre, head = S['corrigenda_tri']
    evs, dfs = j.get('events') or [], j.get('defects') or []
    try:
        lets = AL.read([d.get('letter') for d in dfs])   # ### the one lettering: ⟪PREV⟫'s defects' letters as the corrigendum names them
    except ValueError:
        return False
    items = evs + dfs
    claims = sorted(['e%d' % x['row'] for x in evs if x.get('tag') == 'CLAIM'] + [d['letter'] for d in dfs if d.get('tag') == 'CLAIM'])
    return bool(e) and fline(S, e) == conv(j.get('title') or '\x00') and [x.get('row') for x in evs] == list(range(1, 16)) \
⟪SLOT 18⟫
        and all(x.get('column') == 'NEW' or (x.get('column') or '').startswith('REPEAT') for x in items) \
⟪SLOT 19⟫
        and pre is not None and (now or b'').startswith(pre) and (head or b'').startswith(pre) and 'FINDINGS :%d' % e in S['corrt'] \
        and 'data/⟪ACT⟫_corrigendum.txt' in S['files']['c1']


def writelist_mirror_state_ok(S):
    """(⟪RUL⟫)(2): the face's (W) row for the mirror builder names tools/mirror_prevbuild.json beside the zip and its stage; N5 reads it as the
    builder's own (the record tool's N5_RELAY_TOOLS)."""
    w = S['face'][S['face'].find('(W) THE WRITE LIST'):S['face'].find('(Z) THE NOTHINGS')]
    row = [l for l in w.split(NL) if 'mirror_build.ps1' in l]
    return bool(row) and 'tools/mirror_prevbuild.json' in NL.join(w.split(NL)[w.split(NL).index(row[0]):w.split(NL).index(row[0]) + 2]) \
        and 'mirror_prevbuild.json' in tuple(S['REC'].R.N5_RELAY_TOOLS)


def rules_row_ok(S):
    """the rules that bind this act, read where they stand: b710's row (1), the standing clauses carried by version (the ferry names v3, the bank at
    VERSION 3); b709's row (1), the carry read by diff (this act's carry banks); b708's row (1), the report tool outside the sealed list, the
⟪SLOT 20⟫
    written where an author's word orders a row: ⟪ACT⟫'s carries row (1), (⟪RUL⟫)(1)'s rule, in Component 1's commit and no other row;
⟪SLOT 21⟫
    r1 = rd('⟪ACT⟫_rules.txt')
    return '(1) THE STANDING CLAUSES CARRIED BY VERSION' in rd('b710_rules.txt') and bool(re.search(r'^VERSION: 7$', S['standing_bank'], re.M)) \
        and '(1) THE CARRY IS READ BY DIFF' in rd('b709_rules.txt') and all(S['carry_banks'].get(n) for n in ('record', 'checks', 'closing')) \
        and '(1) THE REPORT TOOL IS KEPT OUT OF THE SEALED LIST UNTIL THE ROOT' in rd('b708_rules.txt') \
⟪SLOT 22⟫
        and not any('report' in t for t in K.SEALED) and '⟪ACT⟫_report.py' not in (S['sealj'].get('tools') or {})


def report_lines_ok(j, keys, n):
    """(⟪RUL⟫)(2)(iii), standing clauses v2 row (54): the report read by the JSON bank its tool writes (data/<act>_report.json, its `lines`) and not
    by its text: n lines or more, every one a string, each key found in the lines case-insensitively (keys_ci over the lines alone). b709's
    report (data/b709_report.json) passes on b709's five keys, where the sealed needle on the text wanted RATIO in capitals and failed."""
    ls = (j or {}).get('lines')
    return isinstance(ls, list) and len(ls) >= n and all(isinstance(x, str) for x in ls) and keys_ci(NL.join(ls), keys)


# ### the standing report's lines in footing order -- KERNEL (the rebuild, each run by its id), CERTIFIED (the table over h = 3, 4, 5; the C2
# ### rule's output NONE), REGISTERED (the h = 3, 4 predictions; the fourteen blind), HELD (the offset post hoc, the frozen line, the draft) --
# ### each read by a phrase its line carries; set by the Edit tool at Component 8, in place of ⟪PREV⟫'s carried keys
⟪SLOT 23⟫
               'HELD -- the draft at v5')
FOOTINGS = ['KERNEL', 'CERTIFIED', 'REGISTERED', 'HELD']


def report_unsealed_ok(S, keys=None, n=8):
    """the report bank written by the unsealed report tool before the root, read by its JSON bank ((⟪RUL⟫)(2)(iii)): its `at` after the lock and at
    or before the root's time; the tool outside the sealed list; its lines the ferry's (report_lines_ok), its footings in the order (⟪RUL⟫)(3)
    names, every source seated; the scores line not in the bank (printed after the root, written nowhere)."""
    j = S['reportj']
    at = iso_epoch(j.get('at') or '') if j else None
    root_at = S['arj'].get('at_epoch')
    return bool(j) and S['report_tool'] and '⟪ACT⟫_report.py' not in K.SEALED and at is not None and S['lock_epoch'] is not None and at > S['lock_epoch'] \
        and root_at is not None and at <= root_at + S['order_slack'] and report_lines_ok(j, keys or REPORT_KEYS, n) \
        and list(j.get('footing') or {}) == FOOTINGS and j.get('unseated') == [] and 'SCORES' not in NL.join(j.get('lines') or []).upper()


def keys_ci(text, keys):
    """(⟪RUL⟫)(3), the carry-time repair of G-REPORT-UNSEALED's needle: each key read case-insensitively (⟪PREV⟫'s sealed arm wanted RATIO in capitals
    and its report printed "the twelve ratios", so the arm failed after the seal on its own needle)."""
    low = (text or '').lower()
    return all(k.lower() in low for k in keys)


def joined(text):
    """(⟪RUL⟫)(3), the carry-time repair of G-AXIS-REGISTERED's needle: the bank read after joining its wrapped lines -- every run of white space,
    the line breaks and the continuation indents among them, read as one space (⟪PREV⟫'s registrations bank wrapped the ranking's quotation across
    its lines 12-13, so the arm's one-string needle found nothing there after the seal)."""
    return ' '.join((text or '').split())


GUARD_WRITE = "sp = os.path.join(D, '⟪ACT⟫_arm_seconds_%s.json' % PART)"   # ### the write's own line, stripped; matched whole, not by a needle


def guard_ok(S):
    s = S['suite'].split(NL)
    i = next((k for k, l in enumerate(s) if l.strip() == GUARD_WRITE), None)
    j = S['guardj']
    return i is not None and s[i - 1].strip() == 'if PRERUN:' and 'POST-ROOT PATH WRITES NONE' in S['guard'] \
        and (j.get('writes') or {}).get('pre-push') == [] and (j.get('writes') or {}).get('post-push') == [] \
        and (j.get('writes') or {}).get('prerun') == ['data/⟪ACT⟫_arm_seconds_<part>.json']


def postroot_writes_none(S):
    j = S['guardj']
    w = j.get('writes') or {}
    return 'POST-ROOT PATH WRITES NONE' in S['guard'] and w.get('pre-push') == [] and w.get('post-push') == [] and bool(S['root_ct']) \
        and sorted(S['secs_ct']) == sorted(KS.PARTS) and all(v is not None and v <= S['root_ct'] for v in S['secs_ct'].values())


def trail_lines_equal_defects(S):
    tail = trail_tail(S)
    dm = re.search(r'^\*\*Defects\*\* \(relay data/⟪ACT⟫_defects\.txt\): (.*)\.$', tail, re.M)
    rm = RESOLVED.search(tail)
    bank = [b_ for b_ in AC.defect_owners(S['letters_seal'] or [])['by'] if b_[1] in ('NAVIGATOR', 'SEAT')]
    want = _owners(S['letters_seal'] or [])   # ### (⟪RUL⟫)(4)(iii): the one counter (a repair at ⟪ACT⟫)
    if not dm or not rm or not bank:
        return False
    have_d = __import__('standing.ledgers', fromlist=['owners_of']).owners_of(ACTN, dm.group(1))   # ### v1.35.0, [U2]: the one reading of the line:
    # ### before b757 the heads' owner words counted as KIND reads them, as before; from b757 the owners' counts the line prints (tools/standing/ledgers.py)
    have_r = (rm.group(2), rm.group(3))
    return have_d == want and have_r == (S['REC'].num_word(want[0]), S['REC'].num_word(want[1]))


def read_rule_standing_ok(S):
    return RDA.reading_text(S['reads_bank'])[0]


def _read_plant(S):
    return put(S, 'reads_bank', S['reads_bank'] + NL + '  99999 | 2099-01-01T00:00:00Z | 500 | offset None | limit None | WHOLE | planted.py')


def wl_ok(S):
    return C3.wl_ok(S) and S.get('next_rules', NEXT_RULES_GLOB) in S['globs']


# ================================================================== THE RUNNER (this act's three runs: the port's two on port-b707, the join's one at its re-pinned main)
IDENT_WF = ('secrets.', 'psinary', 'seale', 'york', 'hotmail', 'orcid', '0009-0008')


def wf_ok(S, rules_needle='(1) THE PROBE ROUTE\'S TARGET IS print_targets.txt WHOLE'):
    """b705's repaired reading over this act's runs: each workflow its base's blob unchanged and written before ⟪ACT⟫, no identifier, the hold, the
    lakefile and its cache step; at the port the print list ABSENT at the branch, so the print step is read as not run and no grade claimed (the
    port's dispatch rows saying so, `whole` False by it); at the join the print list FacesJoin, the join's row `whole` True printing its one
    module; this act's writes each the one file wanted."""
    for k, v in S['wf'].items():
        t = v['text'].lower()
        if not v['text'] or v['text'] != v['before'] or not v['wrote_before_act'] or any(w in t for w in IDENT_WF):
            return False
        if 'workflow_dispatch' not in t or 'hold_mb: "2560"' not in t:
            return False
        if not v['lakefile'] or (('lake exe cache get' in t) != v['mathlib']):
            return False
        if v['act_writes'] != v['want']:
            return False
    rows = S['dispj'].get('rows') or []
    port, join = [r for r in rows if r.get('label') == PORT_LABEL], [r for r in rows if r.get('label') == 'join']
    lv, ki = S['wf'].get(K.KERNEL) or {}, S['wf'].get('SIDE-faces-join') or {}
    return sorted(S['wf']) == sorted([K.KERNEL, 'SIDE-faces-join']) and lv.get('print_list_absent') is True and not lv.get('targets') \
        and ki.get('targets') == ['faces_join'] and len(port) == 2 and all(r.get('whole') is False and 'ABSENT' in (r.get('print_list') or '') for r in port) \
        and len(join) == 1 and join[0].get('whole') is True and join[0].get('print_modules') == ['FacesJoin'] \
        and rd('b705_rules.txt').count(rules_needle) == 1 and rebuild_wf_ok(S)


def rebuild_wf_ok(S):
    """(⟪RUL⟫)(7)(iii), ⟪ACT⟫: the workflow at each rebuild branch's tip -- five kernels carrying build-module.yml on main and their branch at the
    pin (the workflow read from main); SIDE-frobenius none on main, its tip's workflow SIDE-explicit-formula's with the author's two lines (the
    push trigger to the branch, the target fixed) and nothing else, no identifier of the author, no secret, the hold kept."""
    import difflib
    st = S['rebuild_state'] or {}
    fr = st.get('SIDE-frobenius') or {}
    src = read_blob(EF, 'HEAD:.github/workflows/build-module.yml') or ''
    tip = fr.get('wf_tip') or ''
    d = [x for x in difflib.unified_diff(src.split(NL), tip.split(NL), lineterm='', n=0) if x[:1] in '+-' and x[:3] not in ('+++', '---')]
    return all(v['wf_main'] for k, v in st.items() if k != 'SIDE-frobenius') and fr.get('wf_main') is False \
        and d == ['+  push: { branches: [%s] }' % K.REBUILD_BRANCH, '-      TARGET: ${{ inputs.target }}', '+      TARGET: SIDEFrobenius'] \
        and not any(w in tip.lower() for w in IDENT_WF) and 'hold_mb: "2560"' in tip.lower()


def runner_ok(S):
    """(⟪RUL⟫)(7)(iii), N1: the rebuild read by its run ids -- one run per wave 1 kernel, six, each the worklist's, each read once with the build
    exit read from its artifact; the bank's head figures equal to its rows (pushed 6, runs 6, read 6, builds 6, held 0, unread 0); the one
    sorry printed by its axiom line (SIDE-lv-conservation, sorryAx in T3_perClass_to_combinations) and graded "builds and is not complete";
    SIDE-frobenius's refused dispatch printed, its trigger-only halt with its control, and its push run on the author's two lines."""
    t, rows = S['rebuild'] or '', S['rebuild_rows'] or []
    reads = dict((r['kernel'], r) for r in rows if r.get('kind') == 'read')
    disp = dict((r['kernel'], r) for r in rows if r.get('kind') == 'dispatch')
    runs = dict(K.REBUILD_RUNS)
    return sorted(reads) == sorted(runs) == sorted(k for k, _t, _p in K.WAVE1) and all(str(reads[k]['run']) == str(runs[k]) == str(disp[k]['run']) for k in runs) \
        and all(r['verdict'] == 'BUILDS' and r['build_exit'] == '0' for r in reads.values()) \
        and 'PUSHED 6 ; DISPATCHED 6 (six at most) ; DISPATCH REFUSED 1 ; READ 6 ; BUILDS 6 OF 6 ; HELD (BREAKS) 0 ; NOT READ 0' in t \
        and [k for k, r in reads.items() if r['sorry_warnings']] == ['SIDE-lv-conservation'] \
        and "sorryAx in ['SIDELvConservation.T3.T3_perClass_to_combinations']" in t and 'builds and is not complete' in t \
        and 'DISPATCH REFUSED' in t and 'HALTED: no trigger-only change can build' in t and 'THE AUTHOR`S SECOND WORD' in t \
        and disp['SIDE-frobenius'].get('via') == 'push' and _verdict(t).startswith('6 OF 6 WAVE 1 KERNELS BUILD AT THEIR OWN PINS')


# ### the rebuild's routes as run: a command's head running the tool (the capture also holds refused commands naming them in their text)
REBUILD_ROUTE = re.compile(r'(?:^|&&\s*|;\s*)python(?:\s+-[A-Za-z]+(?:\s+utf8)?)*\s+\S*tools/⟪ACT⟫_rebuild\.py (push|dispatch|push_run|plan)\b', re.M)


def gate_ok(S):
⟪SLOT 24⟫
    rows = S['rebuild_rows'] or []
    order = True
    for k, _t, _p in K.WAVE1:
        seq = [r.get('kind') for r in rows if r.get('kernel') == k and r.get('kind') in ('push', 'push2', 'dispatch', 'read')]
        order = order and bool(seq) and seq[0] == 'push' and seq[-1] == 'read' and seq.count('dispatch') == 1 \
            and seq.index('dispatch') < seq.index('read')
    mem = [r for r in rows if r.get('kind') in ('push', 'push2', 'dispatch', 'dispatch_refused', 'read')]
⟪SLOT 25⟫
    return bool(mem) and all((r.get('free_mb') or 0) >= KS.HOLD for r in mem) and order \
⟪SLOT 26⟫


def merges_ok(S):
    """no kernel merge and no tag this act: each wave 1 kernel's rebuild branch at its pin or descending from it, not on main, no tag at its tip,
    its local tip equal to its remote-tracking tip, the pin's tag still peeling to the pin; the branch commits beyond a pin SIDE-frobenius's
    two alone, each by the seat's neutral identity; SIDE-explicit-formula's main and v0.37 unmoved; SIDE-lv-conservation's main, deposit and
    port-b707 unmoved, its tags as they stood; the join kernel's main and its one tag."""
    st = S['rebuild_state'] or {}
    beyond = dict((k, v['count']) for k, v in st.items() if v['count'] not in ('0', ''))
    tag = dict((k, t) for k, t, _p in K.WAVE1)
    # ### a branch at its pin is the tagged commit already on main, carrying the pin's one tag; a branch beyond its pin is off main, untagged
    # ### (the predicate's first form wanted every branch off main and untagged, which no branch at its pin can be -- refused by the probe)
    at_pin_ok = lambda k, v: v['tip'] == v['pin'] and v['on_main'] and v['tip_tags'] == [tag[k]]
    beyond_ok = lambda v: v['tip'] != v['pin'] and not v['on_main'] and not v['tip_tags']
    return sorted(st) == sorted(tag) \
        and all(v['tip'] and v['from_pin'] and v['remote'] == v['tip'] and v['tag_peel'] == v['pin']
                and (at_pin_ok(k, v) if v['count'] == '0' else beyond_ok(v)) for k, v in st.items()) \
⟪SLOT 27⟫
        and S['ef_main'] == K.EF_MAIN and S['ef_tags'].get('v0.37') == K.EF_V037 \
        and S['lv_main'] == K.LV_MAIN and S['lv_v0100'] == K.LV_V0100 and S['lv_port'] == K.PORT_NEW_TIP and not S['lv_tip_on_main'] \
        and [t for t in S['lv_tags'] if t.startswith('v0.1') and t > 'v0.13.0'] == [K.LV_TAG] \
        and S['join_main'] == K.JOIN_NEW_TIP and S['join_tags'] == [K.JOIN_TAG[0]]


# ================================================================== SCOPE, THE SEAL, THE ROOT, THE RECORD
def seal_hashes_ok(S):
    j = S['sealj']
    at = iso_epoch(j.get('at') or '')
    rec_ = j.get('tools') or {}
    return bool(rec_) and at is not None and S['lock_epoch'] is not None and S['lock_epoch'] <= at \
        and sorted(rec_) == sorted(K.SEALED) and all(S['sealnow'].get(t) == rec_[t] for t in K.SEALED)


POST_SEAL = tuple('%s %s' % (ACT_NOW, w) for w in ('seal', 'pre-root', 'root', 'record', '--', 'closing', 'entry'))


def _component_commit(s):
    return s.startswith(ACT_NOW) and not s.startswith(POST_SEAL)


def _step_phase(rows, repo, h):
    """the phase the act's step bank gives a commit (its row by repository and by the commit's abbreviated hash), None where it has no row.
    (⟪RUL⟫)(4)(ii), v4 row (63): a row's every commit read through tools/act_close.py step_commits (a repair at ⟪ACT⟫)."""
    return next((r.get('phase') for r in rows if r.get('repo') == repo and any(c.startswith(h) for c in AC.step_commits([r]))), None)


def sealed_after_ok(S):
    """(⟪RUL⟫)(2), a carry-time repair (⟪PREV⟫'s (i)): THE ACT'S STEP BANK (data/⟪ACT⟫_steps.json, a row per commit by the record tool's step route,
    written after the commit: the repository, the commit, the phase the seat names from the record tool's STEP_PHASES) and not the commits'
    subjects. v1.4.0, (R334)(2)(iv): THE LOCK COMMIT READ BY ITS PHASE -- the one relay row of phase `lock` names it and its commit time is
    the lock (b723's lock commit took `gate` and the arm failed at every reading, its event (5)); every other commit has a row whose phase is
    pre-seal exactly where it precedes the lock, a bookkeeping-only commit (the act's step bank, hashes bank, hook refusals: b723's 2be0135c,
    whose own row no commit can carry) exempt; PLACE-papers carries a pre-seal commit. tools/standing/repeat.py sealed_after."""
    rows = S['steps']
    if not rows:
        return False
    ok, why = __import__('standing.repeat', fromlist=['sealed_after']).sealed_after(
        rows, S['rlog'], S['plog'], S['REC'].PRE_SEAL_PHASES, __import__('standing.repeat', fromlist=['files_of']).files_of(ROOT, PP), '⟪ACT⟫')
    if not ok:
        print('    ### G-SEALED-AFTER-COMPONENTS: %s' % why)
    return ok



def nothing_ahead_ok(face, lock_epoch, logs, steps, face_first=None):
    """(⟪PRUL⟫)(3)(ii), standing clauses v3: THE GATE'S COMMIT READ FROM THE STEP BANK. A face cannot carry the hash of the commit that stamps it,
    so the gate's commit is the one step-bank row of phase `gate` (or, for an act before the repair, the row the control names), and every
    other commit at or before the lock is declared on the face by its 7-hex prefix. Pure in its arguments: logs [(hash, subject, epoch)],
    steps the step bank's rows.
    (⟪RUL⟫)(4)(ii), standing clauses v4 row (63), EVERY COMMIT OF A STEP: the gate's commits are every commit of the step-bank rows of phase
    `gate` (tools/act_close.py step_commits), one or more; ⟪PREV⟫'s arm wanted exactly one row and read its one commit, and so read the gate's
    second commit dcb3b286 undeclared (a repair at ⟪ACT⟫, banked by diff)."""
    gates = AC.step_commits(steps, phase='gate')
    if 'WHAT RAN AHEAD OF THIS SEAL' not in (face or '') or lock_epoch is None or not gates:
        return False
    # ### Component 8, after the lock and before the seal (an event): the face cannot carry the hash of the commit that first adds it, nor of
    # ### any commit after that one; ⟪PREV⟫ phased those `gate`, ⟪ACT⟫ phased its face commit and three after it `component 8`. A commit from the
    # ### face's first commit to the lock is read from the step bank, any phase; every commit before the face's first commit stays declared by
    # ### its hash on the face, as before.
    stepped = AC.step_commits(steps)
    fe = [t for h, s, t in logs if face_first and (h.startswith(face_first[:7]) or face_first.startswith(h[:7]))]
    fe = min(fe) if fe else None
    return all(__import__('standing.faceform', fromlist=['declared']).declared(h, face) for h, s, t in logs if t <= lock_epoch and not any(gc.startswith(h[:7]) for gc in gates)
               and not (fe is not None and t >= fe and any(c.startswith(h[:7]) for c in stepped)))


def _root_banked(S, act, nrows, prev_key='arj0', route_key='route_list', required=REQUIRED_BANKS, exclude=None):
    import act_root as AR
    j, j0 = S['arj'], S[prev_key]
    rows = _chain_rows(S)
    items = j.get('items') or []
    paths = sorted(it.split()[0] for it in items if it.startswith('data/'))
    ex = exclude or S['REC'].R.ROOT_EXCLUDE
    return bool(j) and len(rows) == nrows and rows[nrows - 1][:3] == [act, j.get('root'), j0.get('root')] \
        and AR.root_of(items, j.get('previous', '')) == j.get('root') and ('root %s' % j.get('root')) in S['art'] \
        and sorted(j['reads']['heads']) == sorted(AR.repositories('HEAD')) and S['roots_pre'] is not None \
        and (S['roots_now'] or b'').startswith(S['roots_pre']) \
        and paths == sorted(S[route_key]) \
        and not [p for p in paths if ex.match(os.path.basename(p)) or p.endswith(('.gz', '.png', '.jsonl'))
                 or 'b628_intake_crank' in p or 'b647_navigator_memory' in p] \
        and all(p in paths for p in required) and (j.get('commit') or {}).get('relay')


def root_banked_ok(S):
    return _root_banked(S, ACT_NOW, AF['own_row'])   # ### v5 (ii): the act's own row the chain's next, read at run time


def root_last_ok(S):
    j = S['arj']
    at = j.get('at_epoch')
    items = [it.split()[0] for it in j.get('items') or [] if it.startswith('data/')]
    return at is not None and 'data/⟪ACT⟫_seal_hashes.json' in items and len(S['bank_mtimes']) == len(items) \
        and all(m <= at + S['order_slack'] for m in S['bank_mtimes'].values())


def verify_ok(S):
    """the chain recomputed at commit in parts: the first half's banked quarters (QUARTER_PARTS over KS.CHAIN_QUARTERS) and
    standing-b3's second half (b659-⟪ACT⟫), every act AGREE, the boundary link equal, b680 read through its corrigendum row, ⟪ACT⟫ written LF.
    v1.38.27, (R378)(8) [K27]: at an act that writes Lean and no paper (tools/standing/cadence.py's kind) the four quarters are not run and
    standing-b3's join marks its first half `quarters` False: the range read from the second half's first act, the boundary's two lines of
    relay data/act_roots.txt read as before (standing-b3's own), and no first half's boundary asked."""
    ha = S['half_a'] or {}
    kq = ha.get('quarters', True)
    v = [tuple(x[:2]) for x in (ha.get('acts') or [])] + [tuple(x[:2]) for x in (S['ar_verify'] or [])]
    r = dict(ha.get('reads') or {}, **(S['ar_reads'] or {}))
    af = AC.act_figures(act=ACT_NOW)   # ### v5 (ii): the range read now, through the act's own row where it stands (⟪PREV⟫'s literal stale)
    want = ['b%d' % i for i in af['range'] if kq or i >= int(KS.CHAIN_HALVES[1][0][1:])]
    return ha.get('head') == gs(ROOT, 'rev-parse', 'HEAD') and [x[0] for x in v] == want \
        and all(x[1] == 'AGREE' for x in v) and (r.get('b%d' % af['range_last']) or {}).get('crlf') == 0 and (r.get('b680') or {}).get('corrected') == 4 \
        and S['boundary'].get('equal') is True \
        and (not kq or ((ha.get('boundary') or {}).get('equal') is True and (ha.get('boundary') or {}).get('root') == S['boundary'].get('root')))


def unedited_all(S):
    return all(a is not None and a == b == c for a, b, c in S['currents'].values()) and len(S['currents']) == len(CURRENTS)


def currents_detail(S):
    """v1.32.0, (R362)(7)(iii): G-CURRENTS-UNEDITED's detail line -- the documents read, the files excluded and the act whose writes excluded them,
    each differing document with the side that differs (working tree, the pre-act head, HEAD)."""
    cu = S.get('currents') or {}
    dif = []
    for p, (a, b, c) in sorted(cu.items()):
        if not (a is not None and a == b == c):
            dif.append('%s (%s)' % (p, ', '.join(w for w, x in (('working tree ABSENT', a is None), ('the pre-act head %s ABSENT' % PRE['pp'][:7], b is None),
                                                                 ('working tree != HEAD', a is not None and a != c), ('the pre-act head != HEAD', b is not None and b != c)) if x) or 'HEAD ABSENT'))
    return 'G-CURRENTS-UNEDITED: read %d against the pre-act head %s ; excluded as written on main %s ; differing %d %s' % (
        len(cu), PRE['pp'][:7], '; '.join('%s %s' % (k_, list(v) or 'none') for k_, v in CURRENTS_EXCLUDED.items()), len(dif), dif or 'NONE')


def corpus_scope_ok(S):
⟪SLOT 28⟫
    ch = S['pp_changed']
    ren = [l for l in S['pp_renames'].split(NL) if l[:1] in ('R', 'D')]
    return bool(ch) and set(ch) <= set(S['pp_allowed']) and 'FINDINGS.md' in ch and 'OPEN_TRAILS.md' in ch and not ren


# ### the face's dry-run needles for the entry ((G1), THE DRY-RUN NEEDLES -- ENTRY, 24), set by the Edit tool at Component 8 from the record
# ### tool's ⟪ACT⟫ composer, in place of ⟪PREV⟫'s carried needles (the coefficients, the REGISTRY cells, the challenge, the pin)
⟪SLOT 29⟫


def finding_ok(S):
    e = S['fj'].get('entry_line')
    tail = _entry_block(S)
    return bool(e) and fline(S, e) == conv(S['fj'].get('title') or '\x00') and all(conv(x) in tail for x in ENTRY_NEEDLES)


def scored(S, k):
    v = S['sc'].get(k)
    try:
        _k, w, _t = S['REC'].read_score_row(k, v)
    except Exception:
        return False
    return w.split(' ')[0].split(',')[0].rstrip(';') in ('HELD', 'REFUTED', 'NOT', 'HOLDS', 'PENDING') and ('(%s)' % k) in S['desk']


def closing_sentence_ok(S):
    t = re.sub(r"\s*',?\s*\n\s*'\s*", ' ', S['closing_src'])  # ### v1.6.0, (R336)(2)(iii): the search text unwrapped; a hard-wrapped sentence matches
    return (('no identifier of the author ' + 'in any outbound') in t and ('plain requests to ' + 'github.com') in t or 'FF.outbound_clause(' in t) \
        and '### THE CITATION CHECK' in t and '### THE RECORD LINES' in t and '### THE DRY RUN' in t \
        and all(('THE %s' % s) in t for s in CLOSING_SECTIONS) \
        and 'THE STANDING ARMS' in t and 'counter_line()' in t and 'claim_figure(' in t \
        and '### THE KERNELS' in t and 'author_words_section' in t \
        and '### THE MIRROR' in t and '### THE CARRY`S DIFFS' in t


# ================================================================== THIS ACT'S ARMS OVER ITS OWN BANKS (Component 5)
⟪SLOT 30⟫


def defects_ok(S):
    rows = re.findall(r"^    \(([a-z])\) THE (NAVIGATOR|SEAT|CARRIED)\b", S['defects'], re.M)
    want = [list(x) for x in FLOORS['defects']]
    return len(rows) >= len(want) and [list(r) for r in rows[:len(want)]] == want and all(o in ('NAVIGATOR', 'SEAT', 'CARRIED') for _l, o in rows) \
        and [l for l, o in rows if o == 'NAVIGATOR'] == list(NAV_LETTERS)


def repairs_ok(S):
    """(⟪RUL⟫)(3): every change diffed in data/⟪ACT⟫_tool_repairs.txt by tools/standing/repairs.py -- (A) the extraction, 17 pairs against their
    sources and none not found; (B) the standing files without a pair; (C) the act's edits to its carried tools since its step zero and the
    shared edit of data/act_current.json (tools/mirror_verify.py), one diff per tool, their count the foot's; (D) the toolset's own repairs since
    ⟪PREV⟫'s close, ten files changed, three new (allow.py, rootbanks.py, words.py); fourteen standing files; in Component 2's commit, re-banked
    before the lock."""
    t = S['repairs']
    m = re.search(r'^### ### \*\*PAIRS 17 ; NOT FOUND 0\s+; STANDING FILES 14 ; THE ACT`S CARRIED TOOLS EDITED (\d+) ; THE TOOLSET`S FILES CHANGED 10 \(NEW 3\)\.\*\*', t, re.M)
    c = t.split('## (C) ', 1)[1].split('## (D) ', 1)[0] if '## (C) ' in t else ''
    diffs = re.findall(r'^diff --git a/(\S+) b/', c, re.M)
    news = re.findall(r'^### tools/standing/(\S+) : NEW,', t, re.M)
    return '## (A) THE EXTRACTION' in t and '## (B) ' in t and '## (D) ' in t and bool(m) and int(m.group(1)) == len(diffs) \
        and all(('tools/' + f) in diffs for f in K.REPAIRED_TOOLS) and all(p.startswith('tools/') for p in diffs) \
        and sorted(news) == ['allow.py', 'rootbanks.py', 'words.py'] \
        and len(re.findall(r'^### PAIR tools/standing/', t, re.M)) == 17 and S['tracked']('data/⟪ACT⟫_tool_repairs.txt') \
        and 'data/⟪ACT⟫_tool_repairs.txt' in S['files']['c2']


def rootdry_ok(S):
    j = S['rootdryj']
    at = iso_epoch(j.get('at') or '')
    return bool(j) and j.get('ready') is True and at is not None and S['lock_epoch'] is not None and at <= S['lock_epoch'] \
        and 'READY True' in unwrap(S['rootdry']) and ('the root route`s dry run READY %s' % j.get('ready')) in unwrap(S['face'])


def readfirst_diff_ok(S):
    return 'THE HAND LIST' in unwrap(S['rf_diff']) and S['rf_hand_now'] is not None and S['rf_hand_z'] is not None and S['rf_hand_now'] == S['rf_hand_z']


def parts_prerun_ok(S):
    t = S['prerun']
    return all(('### PART %s : ARMS' % p) in t for p in KS.PARTS) and 'under the 590 s guard True' in t and 'PRE-SEAL (R202)(3)' in t


def arm_seconds_ok(S):
    j = S['asec']
    return sorted(j.get('parts') or []) == sorted(KS.PARTS) if isinstance(j.get('parts'), (list, dict)) else (
        sorted(j) >= [] and all(p in json.dumps(j) for p in KS.PARTS) and 'THE PER-PART SECONDS' in S['asect'].upper())


def figures_banked_ok(S):
    """the four figures banked by b706's tool over b706's roster against ⟪PREV⟫'s baselines, each at or below ⟪PREV⟫'s; the partners rows one copy
    per table, the figure 0."""
    j, f7 = S['figj'], jl('⟪PREV⟫_standing_figures.json')
    figs = dict((k, (j.get(k) or {}).get('figure')) for k in ('correspondence', 'readme', 'partners', 'pins'))
    prev = dict((k, (f7.get(k) or {}).get('figure')) for k in figs)
    pr = (j.get('partners') or {}).get('rows') or []
    return all(isinstance(figs[k], int) and isinstance(prev[k], int) and figs[k] <= prev[k] for k in figs) and figs['partners'] == 0 \
        and len(pr) == 20 and all((r.get('reason') or '').startswith('ONE COPY') for r in pr) and j.get('roster') == 'b706_roster_read.json' \
        and j.get('baseline') == '⟪PREV⟫_standing_figures.json' and 'FIGURES AT ⟪ACT⟫' in S['figt']


# ================================================================== (⟪RUL⟫)(2)-(7) AND N1-N3: THE ACT'S OBJECTS
def act_current_ok(S):
    """(⟪PRUL⟫)(3)(ii): the act's figures from one source -- data/act_current.json naming this act, the previous and the next, its ruling, the
    chain's row and its parts, the withheld field empty and the shared edits as the worklist names them; committed alone at step zero
    (4cabf3b7), the figures there the same in the keys read."""
    j = S['act_cur']
    try:
        z = json.loads(S['act_cur_z'] or '{}')
    except ValueError:
        z = {}
    # ### v1.18.0, (⟪RUL⟫)(2)(vi): the parts as step zero committed them read against KS.PARTS_AT_STEP_ZERO where a component split them (b675 rules row (2)), the working list against KS.PARTS
    keep = ('act', 'prev', 'next', 'ruling', 'prev_ruling', 'pre_relay', 'pre_pp', 'chain_row', 'prev_root', 'withheld', 'replay')
    if list(z.get('parts') or []) != list(getattr(KS, 'PARTS_AT_STEP_ZERO', KS.PARTS)):
        return False
    # ### b727, (R337)(2): shared_edits, the one hand list (the worklist's REPAIRED_TOOLS is read from it), against the shared tools git shows changed
    shared = STANDING_ACT.shared_tools_changed(ROOT, K.PRE_RELAY, ACTN)
    return j.get('act') == ACTN and j.get('prev') == PREV_ACT and j.get('next') == K.NEXT_ACT and j.get('ruling') == '⟪RUL⟫' \
        and j.get('chain_row') == AF['own_row'] and list(j.get('parts') or []) == list(KS.PARTS) and j.get('withheld') == [] \
        and sorted(j.get('shared_edits') or []) == shared and bool(z) and all(z.get(k) == j.get(k) for k in keep) \
        and S['files']['actcur'] == [K.ACT_CURRENT]


COEFFS_FOOT = re.compile(r'\*\*n0\(-35\) = (\d+), b = (-?[\d/]+) ; n0\(-40\) = (\d+), b = (-?[\d/]+) ; ROWS (\d+): HELD (\d+), REFUTED (\d+), NOT SCORABLE (\d+) ; '
                         r'THE LAW (HELD|REFUTED) ; H-DECOMP (HELD|REFUTED) ; PRED-35 (HELD|REFUTED), PRED-40 (HELD|REFUTED) ; FORCED (\d+) APART ;')
COEFF_ROW = re.compile(r'(?m)^  (THE LAW clause [12](?: \(strong\))?|PRED-(?:35|40)|H-DECOMP T\(-\d+, \d\)|H-DECOMP \(overall\)|H-RR at -(?:35|40) \(NOT BLIND\))'
                       r'\s+(-\d+)?\s+(HELD|REFUTED|NOT SCORABLE)\s')
FORCED_ROW = re.compile(r'(?m)^  H-DECOMP F\(-\d+, \d\)\s+-\d+\s+FORCED, AS FORCED\s')
DERIV_FOOT = re.compile(r'\*\*CHECKS (\d+) STEPS x (\d+) DISCRIMINANTS AND THE C2 TABLE: ALL AS WANTED ; PLANTS: ALL FAIL AS WANTED ; THE GRADE: THE -2 OF BOTH '
                        r'CONFIGURATIONS A THEOREM IN C2 AT OMEGA 4 WITH ITS HYPOTHESES, -40`S -1/2 FROM THE SAME TABLE ; CLAUSE 1 REFUTED AT -40 ; THE STEP THAT '
                        r'REMAINS AT h > 2 NAMED ;')
PIN_HEAD = re.compile(r'THE PIN AT (\d+) OF (\d+) ELIGIBLE \(BUILDS\) ; PUSHED (\d+) ; DISPATCHED (\d+) ; READ (\d+) ; HELD \(BREAKS\) (\d+) ; NOT READ (\d+) ; '
                      r'EXCLUDED (\d+) ;')
import b719_arms as ARH   # noqa: E402  ### b719's guards (its Component 6), read unedited: no retirement this act ((⟪RUL⟫), the run list of 116 binds); the carry's shift named ⟪PREV⟫_arms, which does not exist, set back at Component 8
GUARD_ARMS = tuple(sorted(ARH.GUARDS))
OAI = ('openai', 'OpenAI', 'Quasi-Riemann', 'QuasiRiemann', 'seven_eighths', 'Comparator')   # ### tools/b641_record.py OAI_NEEDLES, read there
CHALLENGE_FILE = 'SIDEExplicitFormula/Challenge/H2SignIffRH.lean'


def registrations_first_ok(S):
⟪SLOT 31⟫


def prediction_first_ok(S):
⟪SLOT 32⟫


def coeffs_law_ok(S):
⟪SLOT 33⟫


def derivation_graded_ok(S):
⟪SLOT 34⟫


def offset_post_hoc_ok(S):
⟪SLOT 35⟫


def surgery_carried_ok(S):
⟪SLOT 36⟫


def arms_retired_ok(S):
⟪SLOT 37⟫
    rec_ = ((S['arm_tags'].get('retired') or {}).get('arms') or []) if isinstance(S['arm_tags'], dict) else []
⟪SLOT 38⟫
    return K.RETIRED_COUNT == 0 and S['arms_src_now'] == S['arms_src_pre'] and bool(S['arms_src_now']) and sorted(S['retired']) == sorted(rec_) \
⟪SLOT 39⟫


def count_route_priced_ok(S):
⟪SLOT 40⟫


def differs_errata_ok(S):
    """(⟪RUL⟫)(1)-(2): no DIFFERS entry and no ERRATA entry this act -- ERRATA.md byte-equal to its blob at the act's base, no ⟪ACT⟫ differs or
    errata bank, the worklist naming no line or id for either; the weight line and the corrigendum at FINDINGS in Component 1's PLACE-papers
    commit, FINDINGS the one file there."""
    return S['errata_pp_now'] == S['errata_pp_pre'] and bool(S['errata_pp_now']) and not S['differs'] and not S['errata'] \
        and K.DIFFERS_LINE is None and K.ERRATA_LINE is None and K.ERRATA_ID is None and S['files']['c1pp'] == ['FINDINGS.md'] \
        and 'weight' in fline(S, K.WEIGHT_LINE).lower()


def touch_read_ok(S):
⟪SLOT 41⟫
    (no row unmarked), at least one row; no touch tool built (no tools/⟪ACT⟫_touch.py)."""
    rows = [l for l in (S['touch'] or '').split(NL) if re.match(r'^  \(\d+\) ', l)]
    return bool(rows) and all(re.search(r'\b(AGREES|DIFFERS)\b', l) for l in rows) and not os.path.exists(os.path.join(T, '⟪ACT⟫_touch.py'))


def arm_tags_ok(S):
    """⟪PREV⟫'s tags read: every arm of the suite (the whole list, the retired among it) tagged CLAIM or CLOSE in data/arm_tags.json, no tag naming
    an arm the suite does not carry, every tag one of the two words; the claim arms thirty-eight; the file byte-equal to its blob at the act's
    base (outside (⟪RUL⟫)(8)'s (W) list)."""
    tags = (S['arm_tags'].get('tags') or {}) if isinstance(S['arm_tags'], dict) else {}
    names = [a[0] for a in ARMS_ALL]
    # ### the act shift the file cannot take this act (outside (⟪RUL⟫)(9)'s (W) list): the file last written at b719 names G-R329-ENTERED, the
    # ### suite carries G-⟪RUL⟫-ENTERED -- the one difference allowed, both ways, the old name CLOSE; the closing's tally counts G-⟪RUL⟫-ENTERED
    # ### apart as untagged (Component 8, the Edit tool: the carry's substitution had made the file's name G-⟪PRUL⟫-ENTERED, which it does not carry)
⟪SLOT 42⟫
    shift = (sorted(set(names) - set(tags)), sorted(set(tags) - set(names)))
⟪SLOT 43⟫
        and set(tags.values()) <= {'CLAIM', 'CLOSE'} and sum(1 for v in tags.values() if v == 'CLAIM') == 38 and S['arm_tags_raw'] == S['arm_tags_pre']


def hook_wired_ok(S):
    """v5 row (77): the hook in the seat's project settings (D:/.claude/settings.json) on Read|Bash|PowerShell naming the standing toolset's
    tools/standing/hook.py (the act read from data/act_current.json at each call), unedited through v1.2.0 (its blob at the act's base the same);
    b715's offline control 16 of 16 over the four refusal kinds, read where b715 banked it (data/b715_hook_control.txt; the carry's act shift
    named a ⟪PREV⟫ bank that does not exist, repaired at Component 6); this act's refusals written to its own bank."""
    st = S['settings'] or ''
    hc = rd('b715_hook_control.txt')
    return 'PreToolUse' in st and 'standing/hook.py' in st.replace('\\\\', '/') and 'Read|Bash|PowerShell' in st \
        and 'def judge(' in (S['hook_src'] or '') and 'act_current.json' in (S['hook_src'] or '') \
        and cr0(blob(ROOT, '%s:tools/standing/hook.py' % PRE['relay'])) == cr0(raw(os.path.join(T, 'standing', 'hook.py'))) \
        and '### ### **CASES 16 ; AS WANTED 16 ; REFUSAL KINDS ENV,PIPE,READ,REDIR ; ALLOWED CASES 6 ; ALL AS WANTED True**' in hc \
        and bool(S['hook_refusals'])


def lettering_one_ok(S):
    """v5 row (78): one lettering -- tools/act_letters.py defining the sequence and its reader, this suite importing it, the corrigendum arm
    reading its letters through it. (⟪RUL⟫)(3) orders tags, not letters: this act's corrigendum tool letters nothing (⟪PREV⟫'s defects keep their
    letters (a)-(r), its events their rows), so it carries no lettering of its own -- no `after(` and no letter sequence built in its code
    (the carried clause "the corrigendum tool importing it" read ⟪PREV⟫'s tool, which lettered b715's events; repaired at Component 6)."""
    ls, cs, su = strip_prose(S['letters_src'] or ''), strip_prose(S['corr_src'] or ''), strip_prose(S['suite'] or '')
    return 'def read(' in ls and 'def after(' in ls and 'import act_letters as AL' in su \
        and not re.search(r'\bafter\(|ascii_lowercase|chr\(ord\(', cs) and 'AL.read(' in strip_prose(_fn_src(S['suite'], 'corrigendum_ok'))


def membrane_ok(S):
    """the carried membrane: tools/act_membrane.py's guard read by its text (guard and guard_path, data/act_roots.txt read), the record tool's
    shared writers rebound through it, the suite's writer calling it before every write."""
    m = strip_prose(S['membrane_src'])
    return 'def guard(' in m and 'def guard_path(' in m and 'act_roots.txt' in m and 'MEM.guard(ACT, name, R.ROOT_EXCLUDE)' in S['rec_src'] \
        and S['suite'].count('_membrane(') >= 8


def no_dispatch_ok(S):
    """N1: no runner dispatch and no lean process this act -- no dispatch bank of ⟪ACT⟫'s, the command capture's dispatches none and its local lean
    none (the record tool's command bank), the capture read live non-empty."""
    return not S['disp_now'] and bool(S['cmdj']) and (S['cmdj'].get('dispatches') or []) == [] and not S['cmdj'].get('local_lean') and bool(S['cmds'])


def _s(x):
    return x.decode('utf-8', 'replace') if isinstance(x, bytes) else (x or '')


def _verdict(t):
    """a bank's verdict: the `### ### **...**` line, its continuation lines (each `### `-led) joined by one space -- the offset read's and the
    count route's verdicts wrap across three and two lines (a carry-time repair of this act's own reader, Component 7)."""
    m = re.search(r'^### ### \*\*(.*?)\*\*[ \t]*$', t or '', re.M | re.S)
    return ' '.join(re.sub(r'(?m)^### ', '', m.group(1)).split()) if m else ''


def _own(files):
    """a component commit's files less the step bank, whose row for the commit before rides in it (the record tool's step route)."""
    return [f for f in files if f != 'data/⟪ACT⟫_steps.json']


def _ctl_first(t, ctl, fig):
    """a bank's controls section printed before its figures section, both present."""
    i, j = (t or '').find(ctl), (t or '').find(fig)
    return 0 <= i < j



def receipt_ok(S):
    """the banked ferry received in full, its ruling's end and the ferry's tail; by version (⟪PREV⟫'s repointing, carried): every "standing clauses
    v<N>" the ferry names outside a quotation read against data/standing_clauses_v<N>.txt, present at its VERSION line (this act's ferry names
    v7, which binds unchanged: no standing control written this act), and v7 byte-equal to its blob at the act's base."""
    f = S['ferry']
    named = sorted(set(int(m.group(1)) for m in re.finditer(r'standing clauses v(\d+)', re.sub(r'“[^”]*”', '', ' '.join(f.split())), re.I)))
    have = all(re.search(r'^VERSION: %d$' % v, read(os.path.join(D, 'standing_clauses_v%d.txt' % v)) or '', re.M) for v in named)
⟪SLOT 44⟫
        and bool(S['standing_v7_now']) and S['standing_v7_now'] == S['standing_v7_pre']


ARMS_ALL = [
⟪SLOT 45⟫
     lambda S: receipt_ok(S), lambda S: put(S, 'ferry', S['ferry'].replace(K.TAIL, ''))),
    ('G-SCAN-CLEAN', 'the ferry scan`s verdict line', lambda S: re.search(r'^\s*### VERDICT: ### \*\*0 HIT\(S\) REPORTED', S['scan'], re.M) is not None,
     lambda S: put(S, 'scan', S['scan'].replace('0 HIT(S)', '1 HIT(S)'))),
    ('G-PROCS-LISTED', 'the step-zero bank: tail, lean, lake, python and claude named, the seat`s claude alone, none of the others; no task stopped, no orphan, nothing stopped by PID',
     lambda S: procs_ok(S), lambda S: put(S, 'stepz', S['stepz'].replace('python 0', 'python 1'))),
    ('G-STEPZERO-TESTS', 'the step-zero bank`s tests section: not run at this step zero, N1 (no lean on the host); no tests bank of this act`s, nothing withheld (⟪PREV⟫`s run of the tracked test files not carried)',
     lambda S: tests_ok(S), lambda S: put(S, 'stepz', S['stepz'].replace('not run at this step zero', 'run at this step zero'))),
    ('G-PUSHOUT-COMMITTED', 'the step-zero commit`s files and ancestry', lambda S: S['pushout'][0] == ['data/⟪PREV⟫_relay_push-⟪PREV⟫-closing_push_out.txt'] and S['pushout'][1],
     lambda S: put(S, 'pushout', (['data/x'], True))),
    ('G-BRANCHES-DELETED', 'relay`s and PLACE-papers` branch lists by the five push-⟪PREV⟫* names, the step-zero bank`s branch row, port-b707 and recut-b712-silence standing at their tips',
     lambda S: branches_ok(S), lambda S: put(S, 'branch_lists', dict(S['branch_lists'], **{'D:/relay': 'push-⟪PREV⟫'}))),
    ('G-READFIRST-CITED', 'the read-first bank: every item of the ferry`s list cited by path and line', lambda S: readfirst_ok(S),
     lambda S: put(S, 'readfirst', '')),
    ('G-ANSWERS-BANKED', 'the answers bank read at HEAD: its prompts and calls at or above the sealed floors (none before the root), each with its options and result, any call after the lock named on the face',
     lambda S: answers_ok(S), lambda S: put(S, 'answers', re.sub(r'(?m)^(### ⟪ACT⟫ -- THE AUTHOR`S ANSWERS, )(\d+)', lambda m: m.group(1) + str(int(m.group(2)) + 1),
                                                                 S['answers']))),
    ('G-LOCAL-BANK-UNTRACKED', 'b628`s local intake bank: present, untracked, in no commit', lambda S: S['local_present'] and S['local_log'] == ''
     and S['local_index'] == '' and S['local_status'].startswith('??'), lambda S: put(S, 'local_log', 'abc1234')),
    ('G-EXPORT-UNTRACKED', 'the navigator`s export: present, untracked, in no commit', lambda S: S['export_present'] and S['export_log'] == ''
     and S['export_index'] == '' and S['export_status'].startswith('??'), lambda S: put(S, 'export_index', EXPORT)),
    ('G-EDIT-ROUTE', 'the record tool`s one reading (tools/edit_route.py`s arms and sed in any form) over this act`s whole capture and the previous act`s after its post-push suite (⟪PREV⟫`s own session, b701`s form), read live',
     lambda S: edit_route_ok(S),
     lambda S: put(S, 'cmds', S['cmds'] + [dict(n=0, tool='Bash', ts='', src='planted', cmd="sed -n 1p tools/⟪ACT⟫_record.py")])),
    ('G-NO-LOCAL-LEAN', 'the act`s command capture, read live: no command of the seat runs lean or lake on this host (N1)', lambda S: no_local_lean(S),
     lambda S: put(S, 'cmds', S['cmds'] + [dict(n=0, tool='Bash', ts='', src='planted', cmd='lake env lean ChainProbe.lean')])),
    ('G-WEIGHT-LINE', 'FINDINGS at the record-lines bank`s line, found by conv: ⟪PREV⟫`s weight line, its head line as the closing prints it and the record`s commits beside it', lambda S: weight_ok(S), lambda S: _rl(S, 0, 1)),
⟪SLOT 46⟫
    # ### ACT ARMS (Component 5)
    ('G-DRY-STEP-CLEAN', 'the gate`s record: the dry-run step CLEAN, the trail`s Defects and Resolved lines equal to the bank, the gate CLEAR',
     lambda S: dry_step_ok(S), lambda S: put(S, 'gate', '')),
    ('G-CLOSING-DRY-STEP', 'the gate`s record: the closing tool run dry before the lock, its sections read (the corrigendum and the repairs, the standing clauses and the hook, the tier moves, the head, the readings, the pilot and its one line, the standing report, the standing arms, the kernels), every NO VERDICT LINE row read by the bank it names ((⟪RUL⟫)(2)(iii): the bank present and carrying no verdict line by the closing`s reader; no list of names)',
     lambda S: closing_dry_ok(S), lambda S: put(S, 'gate', S['gate'].replace('THE CLOSING DRY-RUN STEP : CLEAN', 'THE CLOSING DRY-RUN STEP : NOT CLEAN'))),
⟪SLOT 47⟫
     lambda S: citation_ok(S), lambda S: put(S, 'citation', '')),
    ('G-⟪RUL⟫-ENTERED', 'the trail record`s ratification line', lambda S: '**(⟪RUL⟫) ratified.**' in trail_tail(S),
     lambda S: put(S, 'ot', S['ot'].replace('**(⟪RUL⟫) ratified.**', '**(⟪RUL⟫) read.**'))),
    ('G-ROWGEN-STEPZERO', 'the rowgen bank`s verdict line (the roster re-pointed, 8)', lambda S: rowgen_ok(S), lambda S: put(S, 'rowgen', '')),
    ('G-BRANCHES-BANKED', 'the step-zero bank`s branch row (no branches bank this act): the five refs named with their tips, in the step-zero commit, the citation check before the first delete; the one kept branch at its tip',
⟪SLOT 48⟫
    ('G-DELETES-ONE-BRANCH', '(⟪PRUL⟫)(3)(i): the command capture`s branch deletes, each one branch, no glob, no variable, nothing chained after, each allowed by the ruling`s own delete clauses read through tools/standing/allow.py (port-b707 the ruling`s NOT deleted); the command bank`s count',
     lambda S: deletes_one_ok(S), lambda S: put(S, 'ferry', STW.plant_kept(S['ferry'], NAMED_PUSH) or S['ferry'])),
    ('G-LISTINGS-BEFORE-CLAUSES', 'N3: the `--merged` listing in the capture before the first delete; every branch deleted among those banked before any delete; the step-zero bank`s listings row',
     lambda S: listings_before_ok(S), lambda S: put(S, 'first_listing_ts', 10 ** 12)),
    ('G-ANSWERS-CHECKED', 'the citation bank`s mid-act prints: the first prompt`s answer and the root prompt`s, each with its time, the root`s after the lock',
     lambda S: answers_checked_ok(S), lambda S: put(S, 'citation', '')),
    ('G-ANSWERS-BEFORE-WRITES', '(⟪PRUL⟫)(3)(i): the answers bank`s prompts read against the ruling`s "root`s prompt put once" and the banked words through tools/standing/allow.py, none unbanked; every check stamp after the lock and at or before the root; the plant moving every stamp past the root',
     lambda S: answers_before_ok(S), lambda S: answers_plant(S)),
    ('G-SCORER-READS-BANKS', 'the record tool`s scorers: banks alone, no ledger line (data/b686_rules.txt row (1))', lambda S: scorer_banks_ok(S),
     lambda S: put(S, 'rec_src', '')),
    ('G-ENTRY-SCORES-EQUAL', 'the landed entry`s scores line against the scores bank', lambda S: entry_scores_ok(S), lambda S: put(S, 'sc', {})),
⟪SLOT 49⟫
     lambda S: entry_title_ok(S), lambda S: put(S, 'fj', dict(S['fj'], entry_line=1))),
⟪SLOT 50⟫
     lambda S: corrigendum_ok(S), lambda S: put(S, 'corrj', {})),
    ('G-WRITELIST-MIRROR-STATE', '(⟪RUL⟫)(9): the face`s (W) row for the mirror builder naming tools/mirror_prevbuild.json beside the zip and its stage; the record tool`s N5 reading it as the builder`s',
     lambda S: writelist_mirror_state_ok(S), lambda S: put(S, 'face', S['face'].replace('tools/mirror_prevbuild.json', 'tools/mirror_x.json'))),
⟪SLOT 51⟫
     lambda S: rules_row_ok(S), lambda S: put(S, 'standing_bank', S['standing_bank'].replace('VERSION: 7', 'VERSION: 6'))),
    ('G-REPORT-UNSEALED', 'the standing report bank by the unsealed tool before the root: its stamp after the lock and at or before the root`s, its eight lines by its JSON in footing order (KERNEL, CERTIFIED, REGISTERED, HELD), every source seated, its keys read case-insensitively, no scores line in it, the tool unsealed',
     lambda S: report_unsealed_ok(S), lambda S: put(S, 'reportj', dict(S['reportj'], lines=(S['reportj'].get('lines') or [])[:1]))),
    ('G-GUARD-HELD', 'the suite`s writer block guarded by `if PRERUN:` and its dry run banked', lambda S: guard_ok(S), lambda S: put(S, 'guard', '')),
    ('G-POSTROOT-WRITES-NONE', 'the per-part seconds banks` commit times against the root`s', lambda S: postroot_writes_none(S), lambda S: put(S, 'guard', '')),
    ('G-TRAIL-LINES-EQUAL-DEFECTS', 'the landed trail`s Defects and Resolved lines against the owners of the letters entered before the seal ((⟪RUL⟫)(2)(i))', lambda S: trail_lines_equal_defects(S),
     lambda S: put(S, 'letters_seal', (S['letters_seal'] or []) + ["(z) THE SEAT'S: A LETTER PLANTED BEFORE THE SEAL AND MISSING FROM THE TRAIL"])),
    ('G-TRAIL-DEFECTS-EQUAL', 'the gate`s record and the landed trail`s Defects line against the repaired reader`s rows', lambda S: trail_defects_ok(S),
     lambda S: put(S, 'gate', '')),
    ('G-TRAIL-RESOLVED-EQUAL', 'the gate`s record and the landed trail`s Resolved line against the bank`s owners', lambda S: trail_resolved_ok(S),
     lambda S: put(S, 'gate', '')),
    ('G-DEFECTS-LETTERED', 'the defects bank: the sealed floors` rows with their owners in order, every one the seat`s',
     lambda S: defects_ok(S), lambda S: put(S, 'defects', '')),
    ('G-ROOTDRY-READY', 'data/b706_rules.txt row (1): the root route run dry on the pre-root tree before the lock, READY True, printed in the face`s (0)',
     lambda S: rootdry_ok(S), lambda S: _mut(S, 'rootdryj', lambda d: d.update(ready=False))),
    ('G-FIGURES-BANKED', 'the four standing figures banked by b706`s tool over b706`s roster against ⟪PREV⟫`s baselines, each at or below ⟪PREV⟫`s, the partners figure 0 with one copy per table',
     lambda S: figures_banked_ok(S), lambda S: put(S, 'figj', {})),
    # ### v1.4.0, (R334)(2)(v): G-READFIRST-DIFF-BANKED RETIRED in the template -- it read data/<act>_readfirst_diff.txt, retired with the
    # ### closure reader ((R332)(2)(iii)); b723 and b724 retired it by override; standing/repeat.py retired_reads finds no other such read
    ('G-MEMBRANE-WIRED', 'the carried membrane: tools/act_membrane.py`s guard reading data/act_roots.txt, the record tool`s shared writers rebound through it, the suite`s writers calling it',
     lambda S: membrane_ok(S), lambda S: put(S, 'membrane_src', S['membrane_src'].replace('def guard_path(', 'def guard_p('))),
    ('G-HOOK-WIRED', 'v5 row (77): the PreToolUse hook in D:/.claude/settings.json on Read|Bash|PowerShell naming tools/standing/hook.py, unedited through v1.2.0; b715`s offline control 16 of 16 (data/b715_hook_control.txt); this act`s refusals in its own bank',
     lambda S: hook_wired_ok(S), lambda S: put(S, 'settings', (S['settings'] or '').replace('standing/hook.py', '⟪ACT⟫_hook.py'))),
    ('G-LETTERING-ONE', 'v5 row (78): tools/act_letters.py the one lettering, imported by this suite, the corrigendum arm reading through it; the corrigendum tool lettering nothing of its own ((⟪RUL⟫)(3): tags, not letters)',
     lambda S: lettering_one_ok(S), lambda S: put(S, 'corr_src', (S['corr_src'] or '') + NL + 'X = AL.after(PREV_LETTERS, 9)')),
    ('G-ACT-CURRENT', '(⟪RUL⟫)(3): data/act_current.json naming ⟪ACT⟫, ⟪PREV⟫, ⟪ACT⟫, ⟪RUL⟫, the chain row act_figures reads, the seven parts, withheld empty, the shared edit; committed alone at step zero, its figures unchanged since',
     lambda S: act_current_ok(S), lambda S: _mut(S, 'act_cur', lambda d: d.update(withheld=['G-X']))),
⟪SLOT 52⟫
     lambda S: arms_retired_ok(S), lambda S: put(S, 'retired', list(S['retired']) + ['G-SEAL-VERIFIES'])),
⟪SLOT 53⟫
     lambda S: differs_errata_ok(S), lambda S: put(S, 'differs', '### a planted DIFFERS bank')),
⟪SLOT 54⟫
     lambda S: touch_read_ok(S), lambda S: put(S, 'touch', (S['touch'] or '') + NL + '  (99) an unmarked row')),
⟪SLOT 55⟫
     lambda S: arm_tags_ok(S), lambda S: _mut(S, 'arm_tags', lambda d: (d.get('tags') or {}).pop('G-ARM-TAGS', None))),
    ('G-PARTS-PRERUN', 'the pre-run bank: seven parts, each named with its arms and seconds, the longest under the 590 s guard', lambda S: parts_prerun_ok(S),
     lambda S: put(S, 'prerun', '')),
    ('G-ARM-SECONDS-BANKED', 'the per-part seconds bank gathered before the seal', lambda S: arm_seconds_ok(S), lambda S: put(S, 'asec', {})),
    ('G-SPEC-PLANTED', 'tools/⟪ACT⟫_regspec.py`s planted rows run live through the record tool`s readers, and rows of another shape refused',
     lambda S: bool(S['spec']['read']) and all(S['spec']['read']) and all(S['spec']['controls']) and any('runner' in x for x in S['spec']['shapes']),
     lambda S: _mut(S, 'spec', lambda d: d['controls'].append(False))),
    ('G-CONVERSION-ONE', 'every ⟪ACT⟫ tool`s code: no conversion defined (conv imported from b652_record); the suite importing it',
     lambda S: S['conv_bad'] == [] and 'from ⟪ACT⟫_record import conv' in S['suite'], lambda S: put(S, 'conv_bad', ['⟪ACT⟫_checks.py'])),
    ('G-WORKFLOW-FILES', 'b712`s runs` workflows, read as banked (no dispatch at either kernel since; this act`s one dispatch, at SIDE-effects, read by G-PIN-READ): build-module.yml at port-b707`s new tip and at SIDE-faces-join`s re-pinned main, each its base`s blob unchanged, no author identifier, no secret, the hold, the lakefile and its cache step; at the port the print list absent (the print step read as not run, no grade claimed, the dispatch rows `whole` False), at the join the print list faces_join, its module FacesJoin; this act`s writes the one module twice and the one lakefile',
     lambda S: wf_ok(S), lambda S: _mut(S, 'wf', lambda d: d[K.KERNEL].update(text=d[K.KERNEL]['text'] + ' secrets.X'))),
    # ### event (8), before the seal, the Edit tool: both plants and descriptions carried ⟪PREV⟫'s challenge and pin objects (no key this act);
    # ### the descriptions now the predicates' own, the plants on the rebuild bank and its rows
⟪SLOT 56⟫
     lambda S: runner_ok(S), lambda S: put(S, 'rebuild', (S['rebuild'] or '').replace('builds and is not complete', 'builds'))),
⟪SLOT 57⟫
     lambda S: gate_ok(S), lambda S: put(S, 'rebuild_rows', [dict(r, free_mb=100) for r in (S['rebuild_rows'] or [])])),
⟪SLOT 58⟫
     # ### Component 8, the Edit tool: the plant a tag at SIDE-frobenius's rebuild tip (the carried plant moved ef_log, which the repaired
     # ### predicate no longer reads, and passed -- the probe's POS PASS)
     lambda S: merges_ok(S), lambda S: put(S, 'rebuild_state', dict(S['rebuild_state'], **{'SIDE-frobenius': dict(S['rebuild_state']['SIDE-frobenius'], tip_tags=['v0.0.0-plant'])}))),
    ('G-NO-SORRY-MAIN', 'tools/no_sorry_main.py run at HEAD over every kernel, its remote read once by this run: no `sorry` in code, every pair equal',
     lambda S: no_sorry_main(S), lambda S: _live(S, lambda d: d['nsm'][0]['hits'].append(('x.lean', 1, 'sorry')))),
    ('G-NO-SORRY-MAIN-PLANTED', 'tools/test_no_sorry_main.py run: 5 of 5', lambda S: planted_ok(S, 'test_no_sorry_main.py', 5),
     lambda S: _planted(S, 'test_no_sorry_main.py')),
    ('G-AXIOM-CLAIM', 'tools/axiom_claim.py run at HEAD over every kernel against the banked prints: no claim CONTRADICTED', lambda S: axiom_claim(S),
     lambda S: _live(S, lambda d: d['ac'].append(dict(d['ac'][0], verdict='CONTRADICTED')))),
    ('G-AXIOM-CLAIM-PLANTED', 'tools/test_axiom_claim.py run: 12 of 12', lambda S: planted_ok(S, 'test_axiom_claim.py', 12),
     lambda S: _planted(S, 'test_axiom_claim.py')),
    ('G-MODULE-HEADER', 'tools/module_header.py run at HEAD over every kernel: no header OVERREACHES', lambda S: module_header(S),
     lambda S: _live(S, lambda d: d['mh'].append(dict(kernel='x', file='x.lean', line=1, name='x', why='planted')))),
    ('G-MODULE-HEADER-PLANTED', 'tools/test_module_header.py run: 12 of 12', lambda S: planted_ok(S, 'test_module_header.py', 12),
     lambda S: _planted(S, 'test_module_header.py')),
    ('G-CONVERSION-TEST', 'tools/test_conversion_b652.py run: 7 of 7', lambda S: planted_ok(S, 'test_conversion_b652.py', 7),
     lambda S: _planted(S, 'test_conversion_b652.py')),
⟪SLOT 59⟫
     # ### the plant a file outside the act's allowed set (⟪PREV⟫'s planted day1/ONE_PAGE_PROOF.md, which (⟪RUL⟫)(6) allows this act, left the arm
     # ### passing on the mutated copy and the seal refused on it; repaired after the lock and before the seal, events (5))
     lambda S: corpus_scope_ok(S), lambda S: put(S, 'pp_changed', S['pp_changed'] + ['README.md'])),
    ('G-CURRENTS-UNEDITED', 'the map, the census, the monograph, the Dirichlet page, the surround, SIMPLICITY, FOUNDATIONS, INSTRUMENTS, PATHS, the substrate pages, the companions, the README, the faces page, REGISTRY and the archives, each at its file of record: working tree, before and HEAD',
     lambda S: unedited_all(S), lambda S: put(S, 'currents', dict(S['currents'], **{'ERRATA.md': (b'x', b'y', b'y')}))),
    ('G-KERNELS-UNTOUCHED', 'every kernel`s main, tags, branches and tracked status against the face read before the seal (SIDE-lv-conservation read with port-b707 at b712`s commit, its tag v0.14.0 the act`s one tier-one move, and its checkout at main; SIDE-faces-join at its re-pinned main and tag)',
     lambda S: kernels_untouched(S), lambda S: put(S, 'kern_now', {})),
    ('G-INSTRUMENTS-UNEDITED', '⟪PREV⟫`s to b695`s sealed tools and the earlier tools, the readers, the push tool, the act-root tool, the generators` tests, the corrigendum tools, edit_route.py, chain_page.py, the figures tools, b704`s read arm, e0_rule.py, the shared tools and ⟪PREV⟫`s report tool: before, working tree and HEAD',
     lambda S: instruments_ok(S), lambda S: put(S, 'inst', dict(S['inst'], **{'additive_shared.py': (b'a', b'b', b'b')}))),
    ('G-SHARED-ADDITIVE', 'tools/additive_shared.py over the shared data files', lambda S: bool(S['additive']) and all(rc == [] for _p, _h, rc in S['additive']),
     lambda S: put(S, 'additive', [('data/glossary.txt', 'x', [('changed', [])])])),
    ('G-PRIORBANK-UNCHANGED', 'every relay data bank tracked at the act`s base 248c5a97 but the shared additive files (act_roots.txt and the corrigenda bank among them) and the table`s files, by blob id',
     lambda S: S['prior_bad'] == [] and S['prior_n'] > 0, lambda S: put(S, 'prior_bad', ['data/⟪PREV⟫_stepzero.txt'])),
    ('G-FINDINGS-APPEND-ONLY', 'FINDINGS before and now', lambda S: S['fi_pre'] is not None and (S['fi_now'] or b'').startswith(S['fi_pre']),
     lambda S: put(S, 'fi_now', b'x' + (S['fi_now'] or b''))),
    ('G-TRAIL-APPEND-ONLY', 'OPEN_TRAILS before and now', lambda S: S['ot_pre'] is not None and (S['ot_now'] or b'').startswith(S['ot_pre']),
     lambda S: put(S, 'ot_now', b'x' + (S['ot_now'] or b''))),
    ('G-NODISCLOSURE-PUBLIC', 'TECHNE-Core`s needle sets over every public byte the act writes: the ledger lines, the banks, the tools, and the workflow and module at the port branch`s new tip beside them',
     lambda S: bool(S['nd_pub']) and not any(S['nd_pub'].values()), lambda S: put(S, 'nd_pub', {'method': 1})),
    ('G-OUTSIDE-NAMED-NOWHERE', 'the ledger lines appended', lambda S: S['outside'] == [], lambda S: put(S, 'outside', ['x'])),
    ('G-DELETE-FREE', 'the act`s tools` code, prose stripped', lambda S: __import__('deletefree').ok(S),   # ### v1.35.2, (⟪RUL⟫)(6), carried (9): a temporary folder's cleanup set apart by the code (tools/standing/deletefree.py)
     lambda S: put(S, 'tooltext', dict(S['tooltext'], x='os' + '.remove(p)'))),
    ('G-PUBLISH-UNCALLED', 'the act`s tools` code read by the deposit route`s state (tools/standing/publishstate.py, v1.20.0, (R350)(2)(iv)): UNCALLED or METADATA EDIT, NO NEW VERSION, no PUBLISH',
     lambda S: __import__('publishstate').ok(S['tooltext']),
     lambda S: put(S, 'tooltext', dict(S['tooltext'], x='z_' + 'publish()'))),
    ('G-SEALED-AFTER-COMPONENTS', 'the lock time against every relay and PLACE-papers commit of the act by its row in the act`s step bank, data/⟪ACT⟫_steps.json ((⟪RUL⟫)(2); not by its subject)', lambda S: sealed_after_ok(S),
     lambda S: put(S, 'plog', S['plog'] + [('deadbee', '⟪ACT⟫ record', 1)])),
    ('G-NOTHING-RAN-AHEAD', 'section (0) and the logs before the lock: every commit before it declared by its hash, the gate`s commit read from the step bank`s one `gate` row ((⟪PRUL⟫)(3)(ii))',
     lambda S: nothing_ahead_ok(S['face'], S['lock_epoch'], S['rlog'] + S['plog'], S['steps'],
                                (gs(ROOT, 'log', '--diff-filter=A', '--format=%H', '--', 'data/' + os.path.basename(FACE)).split() or [''])[-1]),
     lambda S: put(S, 'rlog', S['rlog'] + [('deadbeef', 'x', 1)])),
    ('G-LOCKGATE-EIGHT', 'the lock gate`s verdict line', lambda S: 'GATES READ : 8. ### PASSING : 8.' in S['lock'] and 'VERDICT : LOCK PERMITTED' in S['lock'],
     lambda S: put(S, 'lock', S['lock'].replace('PASSING : 8.', 'PASSING : 7.'))),
    ('G-SEAL-VERIFIES', 'reg_seal --verify', lambda S: any('SEAL INTACT' in l for l in S['seal'].split(NL)), lambda S: put(S, 'seal', '')),
    ('G-SEAL-HASHES', 'the seal bank against the sealed tools now', lambda S: seal_hashes_ok(S),
     lambda S: put(S, 'sealnow', dict(S['sealnow'], **{K.SEALED[0]: 'x'}))),
    ('G-ARMS-PRERUN', 'the pre-run bank: every arm run at HEAD before the lock, its count printed (R202)(3), in seven parts summed',
     lambda S: S['lock_epoch'] is not None and re.search(r'ARMS RUN : %d\.' % len(ARMS), S['prerun']) is not None and 'PRE-SEAL (R202)(3)' in S['prerun'],
     lambda S: put(S, 'prerun', '')),
    # ### ⟪PREV⟫'s trail head as OPEN_TRAILS :16044 carries it (counted once on OPEN_TRAILS by the Grep tool's count mode at Component 6); the
    # ### carried literal named b714's head ("act one hundred and forty-one, the keystone heads act") under ⟪PREV⟫'s ruling, a head no act wrote
    # ### ⟪ACT⟫'s carry kept b718's head ("act one hundred and forty-five, the derivation act"); ⟪PREV⟫'s own head at OPEN_TRAILS :16172 set here
    # ### by the Edit tool after the lock, before the seal (the pre-run's standing-a part, events (1))
⟪SLOT 60⟫
     and S['rootsf'].count(NL + PREV_ACT + ' ') == 1, lambda S: put(S, 'ot', S['ot'].replace('### ⟪PREV⟫ — lane two', '### ⟪PREV⟫ - lane two'))),
    ('G-TABLE-FINAL', 'the final table bank', lambda S: table_final_ok(S), lambda S: put(S, 'tfj', dict(S['tfj'], grade_moved=[['x', 'y']]))),
    ('G-ACTROOT-BANKED', 'data/act_roots.txt`s chain row for the act at the row act_figures reads (the corrigendum row apart), the root bank and its items against the root route`s own item list (ROOT_EXCLUDE per data/b706_rules.txt row (1), the required list read against it at import), the repairs, the corrigendum, the closure, the scan, the replay, the coverage, the controls, the hook, the roster, the pins, the chain rows, the census diff and the report among them, no bank the route excludes',
     lambda S: root_banked_ok(S), lambda S: put(S, 'rootsf', S['rootsf'] + ACT_NOW + ' x y' + NL)),
    ('G-ROOT-BANKS-COMMITTED', 'the root route`s banked reading and every named bank`s blob at the root`s recorded commit: clean and equal at HEAD, HEAD the remote main, the recorded hash carried by the recorded commit',
     lambda S: root_banks_committed_ok(S), lambda S: put(S, 'rootbanks', dict(S['rootbanks'], pushed=False))),
    ('G-ACTROOT-LAST', 'every bank the root names, its write time against the root`s', lambda S: root_last_ok(S),
     lambda S: put(S, 'bank_mtimes', dict(S['bank_mtimes'], **{'data/x': 10 ** 12}))),
    ('G-ACTROOT-VERIFY', 'the chain recomputed at commit in parts by act with the suite`s own remote reads: ' + ', '.join('%s`s banked %s-%s' % (p, a, b) for p, (a, b) in zip(QUARTER_PARTS, KS.CHAIN_QUARTERS)) + ' and standing-b3`s b659-⟪ACT⟫ all AGREE, the boundary link equal, b680 read through its corrigendum row (4 banks), ⟪ACT⟫ written LF',
     lambda S: verify_ok(S), lambda S: put(S, 'ar_verify', (S['ar_verify'] or [])[:-1])),
    ('G-FINDINGS-ENTRY', 'FINDINGS at the findings bank`s line, its title the record tool`s through conv, and its parts, the corrigendum, the standing toolset, the replay, the class repairs, the roster, the pins census and the census rows among them', lambda S: finding_ok(S),
     lambda S: put(S, 'fj', dict(S['fj'], entry_line=1))),
    ('G-TRAIL-RECORD', 'OPEN_TRAILS from the trail bank`s line, the head through conv', lambda S: bool(S['tj'].get('line'))
     and oline(S, S['tj']['line']) == conv(S['REC'].TRAIL_HEAD()), lambda S: put(S, 'tj', dict(S['tj'], line=1))),
    ('G-TRAIL-CARRIES-ROOT', 'the trail record and the root bank', lambda S: bool(S['arj'].get('root')) and ('⟪ACT⟫ `%s`' % S['arj'].get('root')) in trail_tail(S),
     lambda S: put(S, 'arj', dict(S['arj'], root='0' * 64))),
    ('G-TRAIL-CARRIES-SEAL', 'the sealed tools by name in the trail bank`s rows, each agreeing (data/⟪ACT⟫_trail.json `sealed`, the ledger tool`s since v1.35.0), or "<tool> agree" in the trail record`s text where the bank carries no rows (v1.36.2, (R368)(6))', lambda S: __import__('standing.ledgers', fromlist=['seal_carried']).seal_carried(K.SEALED, trail_tail(S), S['tj']),
     lambda S: put(put(S, 'ot', S['ot'].replace('%s agree' % K.SEALED[0], '%s differ' % K.SEALED[0])), 'tj', dict(S['tj'], sealed=[dict(r, at_record='differ') for r in (S['tj'].get('sealed') or [])]) if 'sealed' in S['tj'] else S['tj'])),
    ('G-NEXT-ACT-NAMED', 'the trail record`s next line naming the next act as act_figures reads it (v5 (ii); ⟪PREV⟫`s needle named its own act)',
     lambda S: ('**Next:** %s' % NEXT_ACT) in trail_tail(S),
     lambda S: put(S, 'ot', S['ot'].replace('**Next:** %s' % NEXT_ACT, '**Next:** %s' % ACT_NOW))),
] + [('G-N%d-SCORED' % i, 'the scores through the record tool`s reader, and the desk', (lambda k: lambda S: scored(S, k))('N%d' % i),
      lambda S: put(S, 'desk', '')) for i in range(1, 6)] + [
    ('G-SEAT-EXPECTATIONS-SCORED', 'the scores and the desk', lambda S: all(scored(S, k) for k in ('S1', 'S2', 'S3')), lambda S: put(S, 'desk', '')),
    ('G-WRITELIST-KINDS', 'every tracked file written since 248c5a97 and c02f47c1 against the (W) globs, the list admitting the next act`s rules file by form',
     lambda S: wl_ok(S), lambda S: put(S, 'written', S['written'] + ['relay/tools/x.py'])),
    ('G-ARMS-DECLARED-EQ-RUN', 'the (G2) block against this suite`s arm list', lambda S: S['declared_eq_run'], lambda S: put(S, 'declared_eq_run', False)),
    ('G-ARMS-NO-LIVE-LIMB', 'the harness`s own positive-control results', lambda S: S.get('no_live_limb', True), lambda S: put(S, 'no_live_limb', False)),
    ('G-MUSTFAIL', 'a file that must not exist', lambda S: S['mustfail'], lambda S: put(S, 'mustfail', False)),
    ('G-ARTEFACTS-NOT-COMMITTED', 'relay`s tracked files', lambda S: S['artefacts'] == '', lambda S: put(S, 'artefacts', 'data/anthropic-zeta23/x')),
    ('G-PUSHED-PREDICATE-THREE-CLAUSED', 'this suite`s own text', lambda S: ("gs(ROOT, 'rev-parse', 'origin/main') == gs(ROOT, 'rev-parse', 'HEAD')" in S['suite']
                                                                            and ".startswith(ACT_NOW)" in S['suite'] and "'data/%s_components.txt' % ACT_NOW in" in S['suite']),
     lambda S: put(S, 'suite', '')),
    ('G-CLOSING-SENTENCE', 'tools/⟪ACT⟫_closing.py: the closing sentence in the rule`s words with the plain reads named; the citation check, the record lines, the dry run, the corrigendum, the derivation, the controls` ripe work, the two reads, the toolset at v1.2.0, the federation pin, the records, the touch read, the standing arms, the kernels, the author`s word from its bank, the mirror, the carry`s diffs',
     lambda S: closing_sentence_ok(S), lambda S: put(S, 'closing_src', S['closing_src'].replace('no identifier of the author ' + 'in any', 'x').replace('FF.outbound_clause(', 'x'))),
    ('G-LSREMOTE-ONE-PER-REPO', 'the part`s ls-remote calls per repository, read after every other arm of the part has run (OPEN_TRAILS :12703); v1.22.0: a repository read from the suite run`s cache counts as read, with no call; v1.26.0, (⟪RUL⟫)(3)(v): a retried read (two calls in one read) passes as an EVENT with its two timings, and a part read wholly from the cache is CACHED: VACUOUS, counted as no pass (tools/standing/lsrread.py)',
     lambda S: LSRD.ok(S['lsr'] if S['lsr'] is not None else dict(KC0.LSR), RC_LOG), lambda S: put(S, 'lsr', {PP: 3})),
    ('G-CORRESPONDENCE-CURRENCY', 'every roster paper`s Correspondence rows by tools/b706_standing_figures.py (b703`s reading over b706`s roster at the unversioned names) against the kernel`s current tag and the statement at the cited tag: the changed-statement rows no more than ⟪PREV⟫`s figure',
     lambda S: fig_ok(S, 'correspondence'), lambda S: _raise_fig(S, 'correspondence')),
    ('G-README-CURRENCY', 'the PLACE-papers README`s currency rows against ls-remote by tools/b705_standing_figures.py through b706`s (the dated appends and the deposited versions excluded by their text): the stale lines no more than ⟪PREV⟫`s figure',
     lambda S: fig_ok(S, 'readme'), lambda S: _raise_fig(S, 'readme')),
    ('G-PARTNER-COPIES', 'the lines differing between the two copies of each roster paper`s Correspondence table by tools/b706_standing_figures.py: one copy per table from b706 on, the figure 0, no more than ⟪PREV⟫`s 0',
     lambda S: fig_ok(S, 'partners'), lambda S: _raise_fig(S, 'partners')),
    ('G-SISTER-PINS', 'each kernel`s lean-toolchain and Mathlib revision beside the federation`s by tools/b703_standing_figures.py through b706`s: no kernel the faces page names moved pin against the baseline',
     lambda S: sister_pins_ok(S), lambda S: _raise_fig(S, 'pins')),
    ('G-READ-RULE-STANDING', 'tools/b704_read_arm.py over the read bank at HEAD (the author`s word at b704`s sort; from b705 every call counts): no Read call of a file of two hundred lines or more without an offset, without a limit or with a limit above two hundred',
     lambda S: read_rule_standing_ok(S), lambda S: _read_plant(S)),
] + [(nm, 'tools/rule_arms.py (the author`s word on (R293)(6); (R301)(6) for four; G-RULE-SUITE-PARTS as repaired under (R302)(2) and (⟪RUL⟫)(2); G-RULE-BINARY-HASHES as repaired under (R306)(2); G-RULE-RECUT-QUOTE`s sources as repaired under (R313)(2)) -- ' + reads,
      (lambda p: lambda S: p(S['ra']))((lambda R: PSL.reading(RA, R, '⟪ACT⟫')[0]) if nm == PSL.ARM else (lambda R: RFC.reading(RA, R)[0]) if nm == RFC.ARM else pred), (lambda pl: lambda S: put(S, 'ra', pl(S['ra'])))(plant)) for nm, reads, pred, plant in RA.ARMS]   # ### v1.21.0, (R351)(2)(iv); v1.35.1, (R366)(6): the post-seal arm through its reading, not a bool wrapped as a tuple
# ### (⟪RUL⟫)(10): the run list -- the whole list less tools/standing/arms.py RETIRED; every part, the (G2) block, the seal and the tallies read
# ### ARMS; G-ARM-TAGS reads the whole list (the retired keep their tags)
ARMS = STA.run_list(ARMS_ALL)


def _part_of(name):
    if name in KS.ACT_ARMS:
        return 'act'
    if name in B1_ARMS:
        return 'standing-b1'
    if name in B2_ARMS:
        return 'standing-b2a'
    if name in B3_ARMS:
        return 'standing-b3'
    if name in C_ARMS:
        return 'standing-c'
    return 'standing-a2'


def regenerate():
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(T, 'standing', 'tablescratch.py'), '⟪ACT⟫'], capture_output=True, text=True, encoding='utf-8', errors='replace')   # ### v1.34.0, (R364)(3)(xi), b752 (d), b753 (d): the generator`s emit to the act`s scratch folder, nothing under the relay written; the tracked table moves by the record`s table_final at the close
    try:
        diff = json.loads(open(os.path.join(__import__('standing.tablescratch', fromlist=['folder']).folder('⟪ACT⟫'), 'terminal_table_diff.json'), encoding='utf-8').read() or '{}')
    except Exception:
        diff = {}
    return r.returncode, diff


def _prev_verdicts(EX):
    """(⟪RUL⟫)(2)(iii): each arm's verdict on ⟪PREV⟫'s banks beside ⟪PREV⟫'s own (⟪PREV⟫'s post-push combine, data/⟪PREV⟫_exercise.json `exercise`, its
    `live` per arm): PASS ON PREV; FAILED AS ⟪PREV⟫ FAILED it; DIVERGE where ⟪PREV⟫ passed it and it fails here; NOT RUN BY ⟪PREV⟫ where ⟪PREV⟫ has no
    row and it fails here (an arm new at ⟪ACT⟫ that cannot read ⟪PREV⟫'s banks)."""
    own = C3.jl('⟪PREV⟫_exercise.json').get('exercise') or {}
    out = dict(pass_on_prev=[], fail_as_prev=[], diverge=[], not_run_by_prev=[])
    for n, e in EX.items():
        if e['live']:
            out['pass_on_prev'].append(n)
        elif n not in own:
            out['not_run_by_prev'].append(n)
        elif (own[n] or {}).get('live') is False:
            out['fail_as_prev'].append(n)
        else:
            out['diverge'].append(n)
    return out


# ### (⟪RUL⟫)(4)(ii): the withheld field read from the ruling (data/act_current.json `withheld`, empty this act: G-RULE-LONG-PHASE-SPLIT sealed,
# ### its input repaired by (4)(i)), each entry withheld only while its condition holds (tools/standing/close.py withheld_entries)
WITHHELD = tuple(STC.withheld_entries(C3.jl('act_current.json').get('withheld') or []))


def neg_shown():
    """(⟪RUL⟫)(2)(iv), standing clauses v2 row (55): the suite refuses to seal an arm whose NEG control -- the mutated copy, the POS column of a
    part's table (its planted source; the arm must FAIL on it) -- has not been shown to fail, read from the pre-run's exercise banks
    (data/⟪ACT⟫_exercise_<part>.json, `mode` prerun, every part's). (⟪RUL⟫)(4)(vi): by tools/standing/close.py neg_shown, its three lists read
    by name (shown, bad, withheld), the withheld entries those of the ruling's field whose condition holds."""
    banks = dict((p, C3.jl('⟪ACT⟫_exercise_%s_⟪ACT⟫.json' % p) or C3.jl('⟪ACT⟫_exercise_%s.json' % p)) for p in KS.PARTS)
    r = STC.neg_shown([(a[0], _part_of(a[0])) for a in ARMS], banks, list(WITHHELD))
    print(''.join('  VACUOUS, NEITHER A PASS NOR A FAILURE: %s%s' % (n, NL) for n in r.vacuous), end=''); return r.shown, r.bad, r.withheld   # ### v1.8.0, (⟪RUL⟫)(2)(ii)


def prev_run_missing():
    """(⟪RUL⟫)(2)(iii): the parts carrying arms whose run on ⟪PREV⟫'s banks is not banked (data/⟪ACT⟫_prevrun_exercise_<part>.json, `mode` prev)."""
    return [p for p in sorted(set(_part_of(a[0]) for a in ARMS)) if C3.jl('⟪ACT⟫_prevrun_exercise_%s.json' % p).get('mode') != 'prev']


def seal():
    face = read(FACE)
    lock = utc_epoch(face, 'locked at (UTC)')
    p = os.path.join(D, '⟪ACT⟫_seal_hashes.json')
    if lock is None:
        print('### THE FACE IS NOT LOCKED -- NOTHING RECORDED')
        return 3
    if os.path.exists(p):
        print('### THE HASHES ARE RECORDED ALREADY -- NOTHING RECORDED TWICE')
        return 3
    shown, bad, withheld = neg_shown()
    missing = prev_run_missing()
    for n, why in withheld:
        print('  WITHHELD, NOT EXERCISABLE: %-46s %s' % (n, why))
    if bad or missing:
        print('### (⟪RUL⟫)(2)(iv): %d OF %d ARMS WITHOUT THEIR NEG CONTROL SHOWN FAILING ON A MUTATED COPY IN THE PRE-RUN:' % (len(bad), len(ARMS)))
        for n, why in bad:
            print('  %-46s %s' % (n, why))
        print('### (⟪RUL⟫)(2)(iii): THE PARTS WHOSE ARMS ARE NOT RUN ON ⟪PREV⟫`S BANKS BEFORE THE SEAL: %s' % (missing or 'NONE'))
        print('### ### **THE SEAL REFUSED -- NOTHING RECORDED.**')
        return 3
    dtext = rd('⟪ACT⟫_defects.txt')
    now = sealed_now()
    # ### (⟪RUL⟫)(2)(i): the letters entered before the seal, recorded with it -- the trail's lines and the three trail-equality arms read these
    j = dict(at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), lock=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(lock)), tools=now,
             relay_head=gs(ROOT, 'rev-parse', 'HEAD'), letters=REC0.letters_of(dtext), defects_sha256=hashlib.sha256(dtext.encode('utf-8')).hexdigest(),
             neg_shown=len(shown), withheld=[dict(arm=n, reason=why) for n, why in withheld], prev_run=dict((p_, dict((k_, len(v_)) for k_, v_ in C3.jl('⟪ACT⟫_prevrun_exercise_%s.json' % p_).items()
                                                          if k_ in ('pass_on_prev', 'fail_as_prev', 'diverge', 'not_run_by_prev')))
                                                 for p_ in sorted(set(_part_of(a[0]) for a in ARMS))))
    b = (json.dumps(j, indent=1, ensure_ascii=False) + NL).encode('utf-8')
    _membrane(p)
    with open(p + '.tmp', 'wb') as fh:
        fh.write(b)
    os.replace(p + '.tmp', p)
    for t in K.SEALED:
        print('  %-38s %s' % (t, now[t]))
    print('  the letters entered before the seal %d: %s' % (len(j['letters']), ', '.join(s[:3] for s in j['letters']) or 'NONE'))
    print('  the arms with their NEG control shown failing %d of %d ; withheld, not exercisable, %d (%s) ; the runs on ⟪PREV⟫`s banks %s' % (
        len(shown), len(ARMS), len(withheld), ', '.join(n for n, _w in withheld) or 'NONE', j['prev_run']))
    print('  written: ⟪ACT⟫_seal_hashes.json')
    return 0


def _base_name(pushed):
    if PREV:
        return '⟪ACT⟫_prevrun.txt'
    if PRERUN:
        return '⟪ACT⟫_arms_prerun.txt'
    if PROBE:
        return __import__('standing.probes', fromlist=['BASE']).BASE % '⟪ACT⟫'
    if MID and len(sys.argv) > sys.argv.index('--mid') + 1:
        return sys.argv[sys.argv.index('--mid') + 1]
    if RERUN and len(sys.argv) > sys.argv.index('--rerun-postpush') + 1:
        return sys.argv[sys.argv.index('--rerun-postpush') + 1]
    return '⟪ACT⟫_checks_postpush.txt' if pushed else '⟪ACT⟫_checks.txt'


def _part_name(base, part):
    return base.replace('.txt', '_%s.txt' % part)


def _membrane(p):
    """(⟪RUL⟫)(2)(ii), standing clauses v2 row (53): the membrane before every bank this suite writes (tools/act_membrane.py guard_path, this act's
    ROOT_EXCLUDE): the post-push parts' banks are excluded kinds (checks*, lsr*, exercise*, chain_*); the pre-run's, the run on ⟪PREV⟫'s banks and
    the seal's record are root items, refused once the root is appended."""
    import act_membrane as MEM
    MEM.guard_path(ACT_NOW, p, REC0.R.ROOT_EXCLUDE)


def _write(name, lines):
    out = os.path.join(D, name)
    b = (NL.join(HMK.mask_lines(lines)) + NL).encode('utf-8')   # ### v1.38.32, (R380)(8) [K32]
    _membrane(out)
    with open(out + '.tmp', 'wb') as fh:
        fh.write(b)
    os.replace(out + '.tmp', out)
    return out


def writer_plan(prerun, rerun, mid, pushed):
    """the banks the writer block at the end of a part would write, by mode -- the part bank and the ls-remote bank in every mode, the exercise
    bank in every mode, the per-part seconds bank under `if PRERUN:` alone. Read by `--guard-dry`; the writer block beneath follows this plan
    exactly (the arm G-GUARD-HELD reads the block's own text)."""
    base = '⟪ACT⟫_arms_prerun.txt' if prerun else ('⟪ACT⟫_checks_postpush.txt' if (rerun or pushed) else '⟪ACT⟫_checks.txt')
    out = [('data/' + _part_name(base, '<part>')), ('data/' + _part_name(base, '<part>').replace('⟪ACT⟫_arms_prerun', '⟪ACT⟫_lsr_prerun').replace('⟪ACT⟫_checks', '⟪ACT⟫_lsr').replace('.txt', '.json')),
           'data/⟪ACT⟫_exercise_<part>.json']
    seconds = ['data/⟪ACT⟫_arm_seconds_<part>.json'] if prerun else []
    return out, seconds


def guard_dry():
    for mode, args in (('prerun', (True, False, False, False)), ('pre-push', (False, False, False, False)), ('post-push', (False, True, False, True))):
        out, seconds = writer_plan(*args)
        print('  MODE %-9s | the part`s banks: %s | the per-part seconds bank: %s' % (mode, ', '.join(out), ', '.join(seconds) or 'NONE'))
    print('  ### POST-ROOT PATH WRITES NONE of the root-named per-part seconds banks: the pre-push and post-push modes write no data/⟪ACT⟫_arm_seconds_<part>.json')
    return 0


def withheld_field():
    """the author's word (7): the arms in the seal record's withheld field (data/⟪ACT⟫_seal_hashes.json `withheld`, written by seal()); before
    the seal, none. Every tally the suite writes after the seal reads it."""
    return [w.get('arm') for w in (C3.jl('⟪ACT⟫_seal_hashes.json').get('withheld') or [])]


def _tally(EX, W):
    """the author's word (7): a part's figures from its exercise rows -- an arm in the withheld field W counted neither among the passes nor
    among the live failures (nor the controls' figures); every other arm as before. Returns (live failing, positive-control passes,
    negative-control failures, withheld)."""
    fail = [n for n, e in EX.items() if n not in W and not e['live']]
    defective = [n for n, e in EX.items() if n not in W and e['pos']]
    negfail = sum(1 for n, e in EX.items() if n not in W and e['neg'] != e['live'])
    return fail, defective, negfail, [n for n in EX if n in W]


ARM_ROW = re.compile(r'^  (G-[\w-]+)\s+(PASS|FAIL)\s+(PASS|FAIL)\s+(PASS|FAIL|VAC)\s+[\d.]+\s+(.*)$', re.M)


def _combine_tally(parts, W):
    """the author's word (7): the combine's figures summed from the parts' footers, an arm in the withheld field W taken out by its row -- a
    part written before the field (the pre-run's) counted it as it fell, so its row's LIVE, NEG and POS are taken off the sums; a part written
    after prints the row WITHHELD and its footer left it out. Returns (arms, passing, failing, neg failures, pos passes, failing names,
    pos-pass names, withheld names). By tools/standing/close.py combine_tally (the coverage table's [7], [17], [20]; replayed EQUAL)."""
    return STC.combine_tally(parts, W)


def combine():
    base = sys.argv[sys.argv.index('--combine') + 1]
    parts, heads = [], []
    for part in KS.PARTS:
        t = rd(_part_name(base, part))
        m = PART_FOOT.search(t)
        if not m or m.group(1) != part:
            print('### THE PART BANK %s HAS NO FOOTER -- NOTHING WRITTEN' % _part_name(base, part))
            return 2
        parts.append((part, m, t))
        heads.append(t.split(NL)[1] if len(t.split(NL)) > 1 else '')
    n, lp, lf, ng, pc, fails, defs, wh = _combine_tally(parts, withheld_field())
    deq = all(STC.part_declared(m) for _p, m, _t in parts)   # ### v1.38.27, (R378)(8) [K27]: a part the cadence did not run (NOTRUN, ARMS 0) read as declared
    nread = []   # ### v1.38.5, (R374)(5) [K16]: each part's own verdict from its remote-reads bank; NOT READ counted apart from a pass
    for p_, _m, _t in parts:
        lj_ = jl(_part_name(base, p_).replace('⟪ACT⟫_arms_prerun', '⟪ACT⟫_lsr_prerun').replace('⟪ACT⟫_checks', '⟪ACT⟫_lsr').replace('.txt', '.json')) or {}
        pr_ = ('NOT READ', 'read from a bank under the cadence') if lj_.get('cadence') else \
            ((lj_['part_read'], lj_.get('part_read_why') or '') if lj_.get('part_read') else LSRD.part_read(lj_.get('classed'), lj_.get('events') or ()))
        if pr_[0] == 'NOT READ':
            nread.append('%s (%s)' % (p_, pr_[1]))
    nread_line = '  ### ### **v1.38.5, (R374)(5) [K16]: PARTS READ %d ; PARTS NOT READ %d, COUNTED APART FROM A PASS%s.**' % (
        len(parts) - len(nread), len(nread), (': ' + '; '.join(nread)) if nread else '')
    carried = [f for f in fails if f in CARRIED_FAILING]
    ok = lf == len(carried) and pc == 0 and ng == 0 and deq
    out = ['=' * 104, heads[0].replace('PART %s ' % KS.PARTS[0], '%d PARTS SUMMED ' % len(KS.PARTS)), '=' * 104] + [
        '  ### PART %s : ARMS %s ; %s s' % (p, m.group(2), m.group(10)) for p, m, _t in parts] + [
        '  ### the parts` seconds summed %d ; the longest part %s s, under the 590 s guard %s' % (
            sum(int(m.group(10)) for _p, m, _t in parts), max(int(m.group(10)) for _p, m, _t in parts),
            max(int(m.group(10)) for _p, m, _t in parts) < 590),
        '  ### the failures declared on the face as carried (section (G2)): %s ; failing among them %s ; failing beyond them %s' % (
            list(CARRIED_FAILING) or 'NONE', carried or 'NONE', [f for f in fails if f not in CARRIED_FAILING] or 'NONE'),
        '  ### ### **ARMS RUN : %d. ### LIVE PASSING : %d. ### LIVE FAILING : %d %s. ### WITHHELD, NOT EXERCISABLE : %d %s.**' % (
            n, lp, lf, fails or '', len(wh), wh or ''),
        '  ### ### **NEGATIVE-CONTROL FAILURES : %d. ### POSITIVE-CONTROL PASSES : %d %s.**' % (ng, pc, defs or ''), STC.vacuous_line(parts), nread_line,
        '  ### ### **VERDICT : %s%s%s**' % ('ALL ARMS PASS AND EVERY CONTROL BEHAVES' if (ok and not fails) else
                                           'EVERY ARM PASSES BUT THE CARRIED FAILURE DECLARED ON THE FACE, AND EVERY CONTROL BEHAVES' if ok else 'NOT CLEAN',
                                           ' ; WITHHELD, NOT EXERCISABLE, COUNTED NEITHER PASSING NOR FAILING: %s' % ', '.join(wh) if wh else '',
                                           ' ; PARTS NOT READ, COUNTED APART FROM A PASS: %d' % len(nread) if nread else ''),
        '=' * 104, '']
    for p, _m, t in parts:
        out += ['### THE PART BANK %s, WHOLE:' % _part_name(base, p)] + t.rstrip(NL).split(NL) + ['']
    _write(base, out)
    ex = {}
    for part in KS.PARTS:
        ex.update((jl('⟪ACT⟫_exercise_%s_⟪ACT⟫.json' % part) or jl('⟪ACT⟫_exercise_%s.json' % part)).get('exercise') or {})
    if ex and base in ('⟪ACT⟫_checks.txt', '⟪ACT⟫_checks_postpush.txt'):
        e = (json.dumps(dict(exercise=ex, run=n, live_failing=fails, defective=defs, neg_failures=ng, withheld=wh), indent=1, ensure_ascii=False) + NL).encode('utf-8')
        p_ = os.path.join(D, '⟪ACT⟫_exercise.json')
        _membrane(p_)
        with open(p_ + '.tmp', 'wb') as fh:
            fh.write(e)
        os.replace(p_ + '.tmp', p_)
    print(NL.join(out[3:16]))
    print('  written: %s' % base)
    return 0 if ok else 1


# ### the carried failures declared on the face by name (section (0)), read off the dev runs before the face is written. v1.4.0,
# ### (R334)(2)(iii): READ FROM THE FACE, not kept by hand -- its line "DECLARED BEFORE THE LOCK, BY NAME:** `G-...`" (tools/standing/repeat.py
# ### carried_failing); b723's template literal named b720's two (G-DELETES-ONE-BRANCH, G-DELETE-FREE) where b723's face declared G-AXIOM-CLAIM
# ### (b723 (g')). Before the face is written the tuple is empty, and the suite's reading of a failing arm is then not carried.
_FACE_TEXT = open(FACE, encoding='utf-8').read() if os.path.exists(FACE) else ''
CARRIED_FAILING = __import__('standing.repeat', fromlist=['carried_failing']).carried_failing(_FACE_TEXT)


# ### v1.30.0: placed below every line-keyed override (the acts before b735 key checks overrides to :2042), so the lines above keep their numbers
def not_found_outside_design(g, act):
    """v1.30.0, (⟪RUL⟫)(3)(v), b749 events (10): the gate record's "): ### NOT FOUND" rows, less those naming a file written after the lock by
    design (standing.act.by_design): such a bank is "not yet written" by its route at the gate, not a needle missed. b749's gate record
    (data/b749_reg_gate.txt) carried one, on data/b749_author_answers.txt, and the arm failed though every other clause held."""
    bd = __import__('standing.act', fromlist=['by_design']).by_design('b%s' % str(act).lstrip('b'))
    out = []
    for l in (g or '').split(NL):
        if '): ### NOT FOUND' in l:
            m = re.search(r'\((?:relay )?(data/\S+?)(?:,[^)]*)?\): ### NOT FOUND', l)
            if not (m and m.group(1) in bd):
                out.append(l.strip()[:120])
    return out


def main():
    if SEAL:
        return seal()
    if COMBINE:
        return combine()
    if GUARD_DRY:
        return guard_dry()
    if PART not in KS.PARTS:
        print('### every run in %d foreground parts -- give `--part %s`' % (len(KS.PARTS), ' | '.join(KS.PARTS)))
        return 2
    fm = free_mb()
    if fm < KS.HOLD:
        print('%s  ### THE HOST`S FREE MEMORY %d MB, BENEATH THE HOLD %d MB: PART %s NOT RUN ((R294)(2))' % (
            time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), fm, KS.HOLD, PART))
        return 3
    # ### v1.34.0, (R364)(3)(xxi): the part reads both volumes and the restart flag where it reads the memory, by tools/standing/hold.py
    if __import__('standing.hold', fromlist=['refuses']).refuses('suite part %s' % PART, hold=KS.HOLD, free=fm):
        return 3
    t_start = time.time()
    pushed = RERUN or (not PRERUN and not MID and not PREV and is_pushed())
    base = __import__('standing.repeat', fromlist=['part_guards']).part_guards(PART, '⟪ACT⟫', ROOT, pushed, bool(RERUN or PRERUN or MID or PREV)) or _base_name(pushed)   # ### v1.4.0 (vii), (iii)
    if not PROBE:   # ### v1.31.0, (⟪RUL⟫)(3)(i), b750 events (3), (7): the predecessor's bank in this mode before the part runs (a re-run or mid-act run may stand on the mode's own banks)
        _alt = (['⟪ACT⟫_checks_postpush.txt'] if RERUN else ['⟪ACT⟫_checks.txt', '⟪ACT⟫_checks_postpush.txt'] if MID else [])
        _ord = __import__('standing.repeat', fromlist=['order_refusal']).order_refusal(PART, tuple(KS.PARTS), lambda p_: [_part_name(b_, p_) for b_ in [base] + _alt],
                                                                                      lambda n_: os.path.exists(os.path.join(D, n_)))
        if _ord:
            print('%s  ### %s' % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), _ord))
            return 4
    # ### v1.34.9, (R366)(6)[U1], relay data/b754_rules.txt (10): THE CADENCE OF THE PASSES, in force from b757 (tools/standing/cadence.py): a part the
    # ### cadence holds writes its banks from the bank it would repeat (or, not run, says so) under the mode's names; a part that runs records its reads
    _CAD = __import__('standing.cadence', fromlist=['decide'])
    _cd = _CAD.decide('⟪ACT⟫', PART, _CAD.mode_of(PREV, PRERUN, MID, PROBE, RERUN, pushed), ROOT, _CAD.roots(ROOT, PP, PROJ))
    if not _cd['run']:
        # ### v1.38.27, (R378)(8) [K27]: a part not run at the act's kind writes its banks under the names this run gives (every mode's), its exercise bank in this run's mode
        _hk = dict(text=_part_name(base, PART), ex_mode='prev' if PREV else 'prerun' if PRERUN else 'mid' if MID else 'post-push' if pushed else 'pre-push') if _cd.get('kind') else {}
        return _CAD.held(_cd, '⟪ACT⟫', ROOT, D, rc_key=RC_KEY, membrane=_membrane, t0=t_start, carried=CARRIED_FAILING, **_hk)
    _reads = _CAD.Reads(_CAD.roots(ROOT, PP, PROJ)).start() if _CAD.in_force('⟪ACT⟫') else None
    # ### v1.38.27, (R378)(8) [K27]: at an act that writes Lean and no paper the four chain parts are not run and standing-b3 joins no bank of theirs; v1.38.29, (R379)(8) [K29]: at one that writes no paper and no Lean likewise
    if PART == 'standing-b3' and _CAD.chain_quarters_run('⟪ACT⟫', ROOT):   # ### v1.25.0, (⟪RUL⟫)(2)(iii), b744 events (2): the four chain parts' banks before b3, or b3 does not run
        _hb = [half_bank('a%d' % (q + 1), _run_key(base)) for q in range(len(KS.CHAIN_QUARTERS))]
        _ab = __import__('standing.repeat', fromlist=['b3_absent']).b3_absent(_hb, lambda n: os.path.exists(os.path.join(D, n)))
        if _ab:
            print('%s  ### PART standing-b3 NOT RUN: THE CHAIN PARTS` BANKS ABSENT FOR THIS RUN (%s): %s -- run standing-b2a to standing-b2d first ((⟪RUL⟫)(2)(iii))' % (
                time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), _run_key(base), ', '.join(_ab)))
            return 4
    rec('=' * 104)
    rec('⟪ACT⟫ -- THE SUITE. ### **%s READING.** ### PART %s ### every arm exercised on both controls.' % (
        'ON ⟪PREV⟫`S BANKS ((⟪RUL⟫)(2)(iii))' if PREV else 'PRE-SEAL (R202)(3)' if PRERUN else 'MID-ACT' if MID else 'POST-PUSH' if pushed else 'PRE-PUSH', PART))
    rec('### the host`s free memory at the part`s start %d MB (the hold %d MB)' % (fm, KS.HOLD))
    if PRERUN or MID:
        rec('### run at (UTC) : %s   ### %s' % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                                              'the standing line of (R202)(3): every arm run at HEAD before the face is sealed, its count printed.'
                                              if PRERUN else 'a mid-act re-run; no table regenerated.'))
    rec('=' * 104)
    S = sources(NEED[PART])
    rec('  ### v1.39.8, (R382)(4) [S3], THE RUN`S STATE: %s' % S.get('state_cache'))
    S['pushed'] = pushed
    if PART == 'standing-b3' and not _CAD.chain_quarters_run('⟪ACT⟫', ROOT):   # ### v1.38.27, (R378)(8) [K27]: no first half joined; G-ACTROOT-VERIFY reads b3's half and the boundary
        S['half_a'] = dict(head=gs(ROOT, 'rev-parse', 'HEAD'), acts=[], reads={}, boundary={}, quarters=False)
    elif PART == 'standing-b3':
        jh = _JL_OWN or jl
        qs = [jh(half_bank('a%d' % (q + 1), _run_key(base))) for q in range(len(KS.CHAIN_QUARTERS))]
        heads = set(x.get('head') for x in qs)
        reads = {}
        for x in qs:
            reads.update(x.get('reads') or {})
        S['half_a'] = dict(head=qs[0].get('head') if len(heads) == 1 else None, acts=[a for x in qs for a in (x.get('acts') or [])],
                           reads=reads, boundary=next((x.get('boundary') for x in reversed(qs) if x.get('boundary')), {}))
    if PART == 'standing-a2':
        # ### v1.18.0, (⟪RUL⟫)(2)(vi): standing-a1's banked first half joined before the arms, at this HEAD and over the first half's kernels, or not at all (G-NO-SORRY-MAIN then reads too few rows and FAILS)
        a1 = (_JL_OWN or jl)(half_bank('nsm1', _run_key(base)))
        _all, first, _rest = nsm_split()
        got = [r.get('kernel') for r in (a1.get('acts') or [])]
        S['live']['a1'] = dict(head=a1.get('head'), at=a1.get('at'), kernels=len(got), joined=a1.get('head') == gs(ROOT, 'rev-parse', 'HEAD') and got == first)
        if S['live']['a1']['joined']:
            S['live']['nsm'] = list(a1['acts']) + list(S['live']['nsm'])
    t1 = time.time()
    regen = PART == 'act' and not (RERUN or PRERUN or MID or PREV)
    rc_gen, gen_diff = regenerate() if regen else (0, dict(rerun=True))
    S['phase_secs']['the table regenerated' + ('' if regen else ' (not in this part or run)')] = time.time() - t1
    rec('  ### THE PHASES, IN SECONDS: %s' % '; '.join('%s %.0f' % kv for kv in S['phase_secs'].items()))
    rec('  ### THE LONGEST PHASE %.0f s ; above 450 s: %s (b675 rules row 2)' % (max(S['phase_secs'].values()), max(S['phase_secs'].values()) > 450))
    declared = g2_names(S['face'])
    names = [a[0] for a in ARMS]
    S['declared_eq_run'] = sorted(names) == declared and len(names) == len(set(names))
    arms = [a for a in ARMS if _part_of(a[0]) == PART]
    rec('  arms in the (G2) block : %d ; in the suite : %d ; run in this part : %d' % (len(declared), len(names), len(arms)))
    if set(names) != set(declared):
        rec('  ### declared not run : %s' % sorted(set(declared) - set(names)))
        rec('  ### run not declared : %s' % sorted(set(names) - set(declared)))
    rec('  ### (R264)(2) THE FREEZE: the standing arms (⟪PREV⟫`s face less its own arms and the arms tools/standing/arms.py retires; none added) %d ; '
        'carried here %d ; the act`s arms over its own banks %s ; arms beyond both %s' % (
            len(S['standing']), len(set(names) & set(S['standing'])), sorted(set(names) - set(S['standing'])),
            sorted(set(names) - set(S['standing']) - set(KS.ACT_ARMS)) or 'NONE'))
    rec('  ### standing arms not carried here: %s' % (sorted(set(S['standing']) - set(names)) or 'NONE'))
    if 'figures' in NEED[PART]:
        rec('  ### THE FOUR STANDING FIGURES, each against the previous act`s (%s):' % S['fig_prev_name'])
        for k in ('correspondence', 'readme', 'partners', 'pins'):
            rec('  ###   %-15s live %s ; previous %s' % (k, (S['fig'].get(k) or {}).get('figure'), (S['fig_prev'].get(k) or {}).get('figure')))
    if S.get('currents'):
        rec('  ### ' + currents_detail(S))   # ### v1.32.0, (R362)(7)(iii): G-CURRENTS-UNEDITED's detail line
    if 'rules' in NEED[PART]:
        rec('  ### THE RULE ARMS, EACH WITH ITS COUNT (tools/rule_arms.py; rows read, rows failing, the reading); the call trace %d calls:' % len(
            S['ra'].get('calls') or []))
        for nm in RA.NAMES:
            ok_, n_, b_, note = RFC.reading(RA, S['ra']) if nm == RFC.ARM else PSL.reading(RA, S['ra'], '⟪ACT⟫') if nm == PSL.ARM else RA.reading(nm, S['ra'])   # ### v1.32.0, (R362)(7)(ii); v1.35.1 the post-seal ordinal
            rec('  ###   %-28s %-4s read %d ; failing %d ; %s' % (nm, 'PASS' if ok_ else 'FAIL', n_, b_, note[:260]))
    chain_part = next((x for x in CHAIN_KEYS if x in NEED[PART]), None)
    if chain_part:
        key, span = ('b', KS.CHAIN_HALVES[1]) if chain_part == 'chain_b' else (chain_part[6:], KS.CHAIN_QUARTERS[int(chain_part[7:]) - 1])
        av = S['ar_verify']
        bd = S['boundary']
        rec('  ### THE ACT-ROOT CHAIN`S PART %s, %s-%s, recomputed at commit: %s' % (key.upper(), span[0], span[1],
                                                                                 '; '.join('%s %s%s' % (a, v, (' (' + '; '.join(w) + ')') if w else '') for a, v, w in av) or 'no act rooted'))
        rec('  ### THE BOUNDARY (relay data/act_roots.txt): %s root %s ; %s previous %s ; equal %s' % (bd['first'], bd['root'], bd['second'], bd['previous'], bd['equal']))
        if key != 'b':
            rec('  ### the reads at commit, %s: %s' % (span[1], S['ar_reads'].get(span[1])))
            rec('  ### PART %s CARRIES NO ARM: its verdicts banked for standing-b3 in relay data/%s' % (PART, half_bank(key, _run_key(base))))
        else:
            ha = S['half_a'] or {}
            rec('  ### the reads at commit, b680: %s ; %s: %s' % (S['ar_reads'].get('b680'), ACT_NOW, S['ar_reads'].get(ACT_NOW)))
            if not ha.get('quarters', True):   # ### v1.38.27, (R378)(8) [K27]; v1.38.29, (R379)(8) [K29]: the act's own kind, its rule and version
                _kd = _CAD.kind_of('⟪ACT⟫', ROOT)
                rec('  ### THE FIRST HALF, %s-%s, NOT RECOMPUTED AT THIS ACT`S KIND (%s, tools/standing/cadence.py %s, %s): %s not run; '
                    'G-ACTROOT-VERIFY reads this part`s half, %s-%s, and the boundary`s two lines of relay data/act_roots.txt' % (
                        KS.CHAIN_QUARTERS[0][0], KS.CHAIN_QUARTERS[-1][1], _kd['rule'], _kd['version'], _kd['kind'],
                        ', '.join(QUARTER_PARTS), span[0], span[1]))
            else:
                rec('  ### THE FIRST HALF AS %s BANKED IT (relay %s): %d acts, AGREE %d, at HEAD %s (now %s), its boundary equal %s' % (
                    ', '.join(QUARTER_PARTS), ', '.join('data/' + half_bank('a%d' % (q + 1), _run_key(base)) for q in range(len(QUARTER_PARTS))),
                    len(ha.get('acts') or []), sum(1 for x in ha.get('acts') or [] if x[1] == 'AGREE'),
                    (ha.get('head') or '-')[:12], gs(ROOT, 'rev-parse', 'HEAD')[:12], (ha.get('boundary') or {}).get('equal')))
        write_half(key, _run_key(base), av, S['ar_reads'], span)
    sj = S['sealj'].get('tools') or {}
    rec('  ### THE SEALED TOOLS, recorded at the seal %s : %s' % (S['sealj'].get('at', '### NOT RECORDED'), '; '.join(
        '%s %s' % (t, ('agree' if sj.get(t) == S['sealnow'].get(t) else 'DIFFER') if t in sj else 'not recorded') for t in K.SEALED)))
    off = S['REC'].edit_route_offences(S['cmds'] + S['prev_cmds'])
    rec('  ### G-EDIT-ROUTE%s read %d captured commands of this act and %d of the previous act after its post-push suite; offences %d: %s' % (' (RETIRED by tools/standing/arms.py since b719 and not run: the offences a reading, no failure; v1.35.2, (R366)(6), carried (11))' if 'G-EDIT-ROUTE' in STA.RETIRED else '',
        len(S['cmds']), len(S['prev_cmds']), len(off), ['#%s %s' % (r['n'], [k for k, _ in o]) for r, o in off] or 'none'))
    if 'G-NOTHING-RAN-AHEAD' in names:   # ### v1.35.2, (⟪RUL⟫)(6), carried (10): the arm's failure names its commits
        rec(__import__('ranahead').line(S, (gs(ROOT, 'log', '--diff-filter=A', '--format=%H', '--', 'data/' + os.path.basename(FACE)).split() or [''])[-1]))
    mc = re.search(r'(?<!ANSWER )CITES CHECKED \d+ ; OK \d+ ; MISSES \d+', S['citation'])
    rec('  ### THE CITATION CHECK: %s' % (mc.group(0) if mc else '### NOT READ'))
⟪SLOT 61⟫
        len(S['pp_changed']), len(S['pp_allowed']), sorted(set(S['pp_changed']) - set(S['pp_allowed'])) or 'NONE'))
⟪SLOT 62⟫
        S['ef_main'][:12], (S['ef_tags'].get('v0.37') or '')[:12], S['lv_main'][:12], (S['lv_v0100'] or '-')[:12], (S['lv_port'] or '-')[:12],
        (S['join_main'] or '-')[:12], len(S['cmdj'].get('dispatches') or []) if S['cmdj'] else -1))
    if 'live' in NEED[PART]:
        lv = S['live']
        rec('  ### THE THREE ARMS AT HEAD (seconds %s):' % ', '.join('%.0f' % x for x in lv['secs']))
        a1 = lv.get('a1') or {}
        rec('  ###   G-NO-SORRY-MAIN`s first half as standing-a1 banked it (relay data/%s): %d kernels, at HEAD %s (now %s), at %s, joined %s' % (
            half_bank('nsm1', _run_key(base)), a1.get('kernels') or 0, (a1.get('head') or '-')[:12], gs(ROOT, 'rev-parse', 'HEAD')[:12], a1.get('at') or '-', a1.get('joined')))
    if 'live_a' in NEED[PART]:
        lv = S['live']
        rec('  ### G-NO-SORRY-MAIN`S FIRST HALF AT HEAD (%.0f s): %d kernels, pairs unequal %d, sorry in code %d ; %s .. %s' % (
            lv['secs'][0], len(lv['nsm']), sum(1 for r in lv['nsm'] if not r['equal']), len(nsm_hits(S)), lv['names'][0] if lv['names'] else '-', lv['names'][-1] if lv['names'] else '-'))
        rec('  ### PART %s CARRIES NO ARM: its rows banked for standing-a2 in relay data/%s' % (PART, half_bank('nsm1', _run_key(base))))
        write_half('nsm1', _run_key(base), lv['nsm'], {}, (lv['names'][0] if lv['names'] else '-', lv['names'][-1] if lv['names'] else '-'))
        rec('  ###   G-NO-SORRY-MAIN read %d kernels` mains, pairs unequal %d; sorry in code %d: %s' % (
            len(lv['nsm']), sum(1 for r in lv['nsm'] if not r['equal']), len(nsm_hits(S)), '; '.join('%s %s:%d' % h for h in nsm_hits(S)) or 'none'))
        rec('  ###   G-AXIOM-CLAIM read %d claims: CONTRADICTED %d, UNVERIFIABLE %d, VERIFIED %d, UNBOUND %d, MENTION %d' % (
            sum(1 for r in lv['ac'] if r['verdict'] != 'OUT OF SCOPE'), ac_count(lv['ac'], 'CONTRADICTED'), ac_count(lv['ac'], 'UNVERIFIABLE'),
            ac_count(lv['ac'], 'VERIFIED'), ac_count(lv['ac'], 'UNBOUND'), ac_count(lv['ac'], 'MENTION')))
        rec('  ###   G-MODULE-HEADER read %d headers: OVERREACHES %d rows %s' % (sum(v['headers'] for v in lv['mh_per'].values()), len(lv['mh']),
                                                                             ['%s %s:%s' % (x.get('kernel'), x.get('file'), x.get('line')) for x in lv['mh']][:6] or ''))
    rec('  %-46s %-5s %-5s %-5s %-8s %s' % ('arm', 'LIVE', 'NEG', 'POS', 'secs', 'verdict'))
    rec('  ' + '-' * 106)
    W = withheld_field()
    # ### v1.38.1, (R374)(5) [K1], THE VALUE NOT YET SET (tools/standing/toset.py): before the arms, in every mode but the run on the previous act's
    # ### banks, each arm that names a constant of the act's worklist still to set is printed with its constants and not run on it; its row reads
    # ### WITHHELD, NOT RUN, counted neither passing nor failing (W for this run's tally); the seal reads it HELD (tools/standing/close.py neg_shown)
    HELD = {} if PREV else __import__('standing.toset', fromlist=['held']).held(arms, KS.__file__, globals())
    rec('  ### v1.38.1, (R374)(5) [K1]: THE ARMS OF THIS PART THAT NAME A CONSTANT STILL TO SET, NOT RUN ON IT: %s' % (
        '; '.join('%s (%s)' % (a_, ', '.join(c_)) for a_, c_ in sorted(HELD.items())) or ('NONE (the run on ⟪PREV⟫`s banks holds none)' if PREV else 'NONE')))
    W = list(W) + [a_ for a_ in sorted(HELD) if a_ not in W]
    fail, defective, negfail, EX, SECS = [], [], 0, {}, {}
    for name, reads, pred, pos in arms:
        if name == 'G-ARMS-NO-LIVE-LIMB':
            S['no_live_limb'] = not defective
        if name in HELD:
            SECS[name] = 0.0
            EX[name] = dict(live=False, neg=False, pos=False, vacuous=False, pos_raised=None, shown_failing=False, reads=reads, secs=0.0, held=HELD[name])
            rec('  %-46s %-5s %-5s %-5s %-8.3f %s' % (name, 'FAIL', 'FAIL', 'FAIL', 0.0, 'WITHHELD, NOT RUN: STILL TO SET %s' % ', '.join(HELD[name])))
            continue
        ta = time.time()
        raised_ = None
        if PREV:   # ### v1.38.7, (R374)(5) [K17]: the live reading on ⟪PREV⟫'s banks traced, for the cause of a DIVERGE row (_prev_cause)
            globals()['_K17_TRACE'] = dict(worklist=[], state=[], banks=[])
        try:
            live = bool(pred(_RecS(S, _K17_TRACE['state']) if PREV else S))
        except Exception as e:
            live = False
            raised_ = '%s: %s' % (type(e).__name__, str(e)[:120])
            rec('  ### %s raised %s: %s' % (name, type(e).__name__, str(e)[:160]))
        trace_ = _K17_TRACE
        globals()['_K17_TRACE'] = None
        try:
            neg = bool(pred(copy.copy(S)))
        except Exception:
            neg = False
        pos_raised, m = None, None   # ### (⟪RUL⟫)(2)(iv): a plant or a predicate that raised on the mutated copy has not SHOWN the control failing
        try:
            m = pos(copy.copy(S))
            if isinstance(m, dict):
                posv = bool(pred(m))
            else:
                posv, pos_raised = False, 'the plant returned no source'
        except Exception as e:
            posv, pos_raised = False, '%s: %s' % (type(e).__name__, str(e)[:120])
        SECS[name] = round(time.time() - ta, 4)
        if not live:
            fail.append(name)
        if neg != live:
            negfail += 1
        vac = STC.plant_vacuous(S, m, posv)   # ### v1.8.0, (⟪RUL⟫)(2)(ii): the plant mutated nothing: neither a pass nor a failure of the arm
        cached = name == 'G-LSREMOTE-ONE-PER-REPO' and LSRD.verdict(S['lsr'] if S['lsr'] is not None else dict(KC0.LSR), RC_LOG)[0] in ('CACHED', 'NONE')   # ### v1.27.0, (⟪RUL⟫)(3)(vi): NONE vacuous too
        vac = vac or cached   # ### v1.26.0, (⟪RUL⟫)(3)(v): a part read wholly from the run cache: CACHED, counted as no pass
        defective.append(name) if (posv and not vac) else None
        EX[name] = dict(live=live, neg=neg, pos=posv and not vac, vacuous=vac, pos_raised=pos_raised, shown_failing=(not posv and pos_raised is None), reads=reads, secs=SECS[name])
        if PREV:
            EX[name].update(raised=raised_, trace=trace_)   # ### v1.38.7, [K17]
        rec('  %-46s %-5s %-5s %-5s %-8.3f %s' % (name, 'PASS' if live else 'FAIL', 'PASS' if neg else 'FAIL', 'VAC' if vac else 'PASS' if posv else 'FAIL', SECS[name],
                                                 'WITHHELD, NOT EXERCISABLE' if name in W else 'CACHED: EVERY REMOTE FROM THE RUN CACHE, VACUOUS, NO PASS' if cached else 'VACUOUS: THE PLANT MUTATED NOTHING' if vac else
                                                 'OK' if (live and neg and not posv) else ('### POS PASSES -- DEFECTIVE' if posv else
                                                                                           '### FAILS -- THE CARRIED FAILURE DECLARED ON THE FACE' if name in CARRIED_FAILING else '### FAILS')))
    if not arms:
        rec('  (no arm in this part)')
    fail, defective, negfail, wh = _tally(EX, W)
    rec('')
    if 'written' in NEED[PART]:
        rec('  ### tracked files written (%d), each against the (W) globs: uncovered %s' % (len(S['written']), [f for f in S['written']
                                                                                              if not any(fnmatch.fnmatch(f, p) for p in S['globs'])] or 'NONE'))
        rec('  ### G-PRIORBANK-UNCHANGED checked %d relay data banks tracked at %s by blob id; changed %s' % (S['prior_n'], PRE['relay'], S['prior_bad'] or 'NONE'))
    lsr = dict(KC0.LSR)
    rec('  ### OPEN_TRAILS :12703: ls-remote calls this part, per repository: %d repositories, at most %d each' % (len(lsr), max(lsr.values()) if lsr else 0))
    rcs = RCACHE.summary(RC_LOG)
    rec('  ### v1.22.0, (R352)(2)(ii): THE REMOTE READS OF THIS SUITE RUN (key %s): repositories %d ; read by this part %d ; from the run cache %d ; the reads` seconds %.1f ; the slowest %s %.2f s' % (
        RC_KEY, rcs[0], rcs[1], rcs[2], rcs[3], rcs[4][0], rcs[4][1]))
    lsv = LSRD.verdict(lsr, RC_LOG)   # ### v1.26.0, (⟪RUL⟫)(3)(v)
    rec('  ### v1.26.0, (R356)(3)(v): THE REMOTE READS CLASSED: %s ; %s' % (lsv[0], ' ; '.join(lsv[1]) or 'no retry'))
    PRD = LSRD.part_read(lsv[0], lsv[1], EX, W)   # ### v1.38.5, (R374)(5) [K16]: the part's own verdict, counted apart from a pass where NOT READ
    rec('  ### v1.38.5, (R374)(5) [K16]: THE PART %s %s%s' % (PART, PRD[0], (' -- %s ; COUNTED APART FROM A PASS' % PRD[1]) if PRD[0] == 'NOT READ' else ''))
    if regen:
        rec('  ### ### **(R107): THE GENERATOR WAS RE-RUN BY THIS SUITE.** ### exit %d.' % rc_gen)
        rec('  ###   rows added %d ; rows gone %d ; grade-or-profile changed %d %s' % (len(gen_diff.get('added') or []), len(gen_diff.get('gone') or []),
                                                                                 len(gen_diff.get('changed') or []), (gen_diff.get('changed') or '')[:20]))
    pv = _prev_verdicts(EX) if PREV else {}
    if PREV:
        rec('  ### (⟪RUL⟫)(2)(iii) THE ARMS ON ⟪PREV⟫`S BANKS, beside ⟪PREV⟫`s own verdicts (relay data/⟪PREV⟫_exercise.json, ⟪PREV⟫`s post-push combine):')
        for k_ in ('pass_on_prev', 'fail_as_prev', 'diverge', 'not_run_by_prev'):
            rec('  ###   %-16s %d %s' % (k_.upper(), len(pv[k_]), pv[k_] or ''))
        # ### v1.38.7, (R374)(5) [K17], finding 1: each DIVERGE and NOT RUN row given its cause from its live reading's trace
        pv['causes'] = dict((n_, _prev_cause(EX[n_])) for n_ in pv['diverge'] + pv['not_run_by_prev'])
        for n_ in pv['diverge'] + pv['not_run_by_prev']:
            rec('  ###     THE CAUSE, %s: %s' % (n_, pv['causes'][n_]))
        rec('  ### v1.38.7, (R374)(5) [K17]: THE WORKLIST NAMES THIS RUN READ AS ⟪ACT⟫`S OR MERGED (tools/standing/repeat.py prev_value): %s' % (
            ', '.join(sorted(_K17_RUN)) or 'NONE'))
        rec('  ### ### **ON ⟪PREV⟫`S BANKS: PASS %d ; FAILED AS ⟪PREV⟫ FAILED %d ; DIVERGE %d (⟪PREV⟫ passed, here failed) ; NOT RUN BY ⟪PREV⟫ %d (here failed).**' % (
            len(pv['pass_on_prev']), len(pv['fail_as_prev']), len(pv['diverge']), len(pv['not_run_by_prev'])))
    secs = time.time() - t_start
    rec('  ### the arms` own seconds summed %.1f, the slowest %s' % (sum(SECS.values()), ', '.join('%s %.2f' % kv for kv in sorted(SECS.items(), key=lambda x: -x[1])[:3]) or 'NONE'))
    rec('  ### the run took %.0f s' % secs)
    rec('  ### PART %s : ARMS %d ; LIVE PASSING %d ; LIVE FAILING %d %s ; NEGATIVE-CONTROL FAILURES %d ; POSITIVE-CONTROL PASSES %d %s ; '
        'DECLARED EQ RUN %s ; %d s ; WITHHELD, NOT EXERCISABLE %d %s' % (PART, len(arms), len(arms) - len(fail) - len(wh) - sum(1 for n_, e_ in EX.items() if e_.get('vacuous') and e_['live'] and n_ not in W), len(fail), json.dumps(fail) if fail else 'NONE',
                                                                      negfail, len(defective), json.dumps(defective) if defective else 'NONE', S['declared_eq_run'],
                                                                      int(secs), len(wh), json.dumps(wh) if wh else 'NONE'))
    rec('=' * 104)
    out = _write(_part_name(base, PART), L)
    lp = os.path.join(D, _part_name(base, PART).replace('⟪ACT⟫_arms_prerun', '⟪ACT⟫_lsr_prerun').replace('⟪ACT⟫_checks', '⟪ACT⟫_lsr').replace('.txt', '.json'))
    lb = (json.dumps(HMK.mask_obj(dict(run=os.path.basename(out), lsr=lsr, key=RC_KEY, times=RC_LOG, classed=lsv[0], events=lsv[1], part_read=PRD[0], part_read_why=PRD[1])), indent=1, ensure_ascii=False) + NL).encode('utf-8')   # ### v1.38.32, (R380)(8) [K32]: the run cache's map keyed by path, masked
    _membrane(lp)
    with open(lp + '.tmp', 'wb') as fh:
        fh.write(lb)
    os.replace(lp + '.tmp', lp)
    ex = dict(exercise=EX, run=len(arms), live_failing=fail, defective=defective, neg_failures=negfail, withheld=wh, part=PART,
              mode='prev' if PREV else 'prerun' if PRERUN else 'mid' if MID else 'post-push' if pushed else 'pre-push',
              at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), relay_head=gs(ROOT, 'rev-parse', 'HEAD'))
    ex.update(pv)
    ex.update(_CAD.run_fields(_cd, _reads))   # ### v1.34.9, [U1]: from b757, the cadence's decision and the part's read record
    ep = os.path.join(D, __import__('standing.repeat', fromlist=['exercise_name']).exercise_name('⟪ACT⟫', PART, ex['mode'], lambda n: bool(gs(ROOT, 'ls-files', 'data/' + n))))   # ### v1.10.0, (⟪RUL⟫)(2)(iii)
    _membrane(ep)
    with open(ep + '.tmp', 'wb') as fh:
        fh.write((json.dumps(HMK.mask_obj(ex), indent=1, ensure_ascii=False) + NL).encode('utf-8'))   # ### v1.38.32, (R380)(8) [K32]
    os.replace(ep + '.tmp', ep)
    # ### THE GUARD HELD -- the per-part seconds bank (root-named, gathered by the record tool's armsecs before the seal) is written by the pre-run
    # ### alone, as tools/b700_checks.py :1669 had it and b702 restored; the pre-push and post-push runs write no root-named bank
    if PRERUN:
        sp = os.path.join(D, '⟪ACT⟫_arm_seconds_%s.json' % PART)
        _membrane(sp)
        with open(sp + '.tmp', 'wb') as fh:
            fh.write((json.dumps(dict(at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), part=PART, arms=SECS, phases=S['phase_secs'], run_secs=int(secs)),
                                 indent=1, ensure_ascii=False) + NL).encode('utf-8'))
        os.replace(sp + '.tmp', sp)
    print('  written: %s' % os.path.basename(out))
    if PREV:
        return 0 if not (pv['diverge'] or pv['not_run_by_prev']) else 1
    carried_only =[f for f in fail if f not in CARRIED_FAILING] == [] and not defective and negfail == 0
    return 0 if (not fail and not defective and negfail == 0) else (4 if carried_only else 1)


class _PrevWorklist(object):
    """(⟪RUL⟫)(2)(iii): the worklist a run on ⟪PREV⟫'s banks reads -- ⟪PREV⟫'s value for every name ⟪PREV⟫'s worklist carries, this act's for the suite's
    own structure (the arms by part, the parts, the hold, the chain's halves) and for a name ⟪PREV⟫'s lacks. The components' commits are this
    act's too: ⟪PREV⟫'s worklist reuses the names in other shapes (its C5_RELAY a pair, its C6_RELAY one commit), and only the act's own arms
    read them (sources, the ancestry pairs, the times and the files) -- found after the lock, before the seal, by the first `--prev` run's
    crash in sources (a tuple handed to git merge-base); an event of the seat's, not a letter."""
    # ### v1.10.0, (⟪RUL⟫)(2)(i): NO LIST. standing.repeat.own_names computes, from the two modules' exports, the names read as this act's; the suite's
    # ### own structure reads KS, bound before the rebinding, and so is no name here.

    def __init__(self, own, prev):
        self._own, self._prev = own, prev

    def __getattr__(self, n):
        # ### v1.4.0 (iii); v1.10.0 (⟪RUL⟫)(2)(i); v1.38.7, (R374)(5) [K17]: a keyed table merged with this act's keys (standing.repeat.prev_value)
        v, how, add = __import__('standing.repeat', fromlist=['prev_value']).prev_value(self._prev, self._own, n)
        if how != 'PREV':
            w_ = '%s %s%s' % (n, how, (' +' + ','.join(add)) if add else '')
            _K17_RUN.add(w_)
            if _K17_TRACE is not None:
                _K17_TRACE['worklist'].append(w_)
        return v


# ### v1.38.7, (R374)(5) [K17]: THE CAUSE OF A DIVERGE ROW, read from the arm's live reading on ⟪PREV⟫'s banks. The trace is set for the live call
# ### alone (the arm loop): the worklist names read as this act's or merged, each state key read with whether it was empty, the banks read
# ### empty through the rebinding; the run's names read as this act's or merged, printed once.
_K17_TRACE = None
_K17_RUN = set()


def _k17_empty(v):
    return v is None or v == '' or (isinstance(v, (dict, list, tuple, set)) and not v)


class _RecS(dict):
    """v1.38.7, [K17]: the state an arm reads on ⟪PREV⟫'s banks, each key it reads recorded with whether it was empty; a write goes through."""

    def __init__(self, base, log):
        dict.__init__(self, base)
        self._base, self._log = base, log

    def __getitem__(self, k):
        v = dict.__getitem__(self, k)
        self._log.append((k, _k17_empty(v)))
        return v

    def get(self, k, d=None):
        v = dict.get(self, k, d)
        self._log.append((k, _k17_empty(v)))
        return v

    def __setitem__(self, k, v):
        dict.__setitem__(self, k, v)
        self._base[k] = v


def _prev_cause(e):
    """v1.38.7, (R374)(5) [K17], finding 1: an arm's cause of failing on ⟪PREV⟫'s banks where ⟪PREV⟫ passed it: what it raised; the worklist names it
    read as ⟪ACT⟫'s or merged; the state keys it read empty; the banks it read empty through the rebinding. Where none of these: the predicate's own
    reading of ⟪PREV⟫'s banks, its needle ⟪ACT⟫'s."""
    t, c = e.get('trace') or {}, []
    if e.get('raised'):
        c.append('RAISED %s' % e['raised'])
    w = sorted(set(t.get('worklist') or ()))
    if w:
        c.append('THE WORKLIST READ AS ⟪ACT⟫`S OR MERGED: %s' % ', '.join(w))
    s = sorted(set(k for k, emp in (t.get('state') or ()) if emp))
    if s:
        c.append('THE STATE READ EMPTY (%d): %s' % (len(s), ', '.join(s[:12]) + (' ...' if len(s) > 12 else '')))
    b = sorted(set(t.get('banks') or ()))
    if b:
        c.append('BANKS READ EMPTY (%d): %s' % (len(b), ', '.join(b[:8]) + (' ...' if len(b) > 8 else '')))
    return ' ; '.join(c) or 'NONE OF THESE: THE PREDICATE`S OWN READING OF ⟪PREV⟫`S BANKS, ITS NEEDLE ⟪ACT⟫`S'


_JL_OWN = None   # defect (j): the chain halves are this run's own banks, read past the rebinding


def _prev_rebind():
    """(⟪RUL⟫)(2)(iii), `--prev`: every bank the arms read through rd and jl under this act's prefix read as ⟪PREV⟫'s (data/⟪ACT⟫_<x> as
    data/⟪PREV⟫_<x>), the face ⟪PREV⟫'s, the worklist through _PrevWorklist, the pre-act heads ⟪PREV⟫'s. The tools stay this act's; the banks alone are
    the previous act's. An arm whose source the rebinding does not reach (a literal path, a ⟪ACT⟫-only bank) reads this act's and is printed as it
    falls, beside ⟪PREV⟫'s own verdict."""
    global rd, jl, FACE, K, PRE, _JL_OWN, CURRENTS, CURRENTS_EXCLUDED

    def pv(n):
        return ('⟪PREV⟫_' + n[5:]) if isinstance(n, str) and n.startswith('⟪ACT⟫_') else n

    rd0, jl0 = rd, jl
    _JL_OWN = jl0

    def _k17(n, v):   # ### v1.38.7, (R374)(5) [K17]: a bank read empty during an arm's live reading, for its cause
        if _K17_TRACE is not None and not v:
            _K17_TRACE['banks'].append(pv(n))
        return v
    rd = lambda n: _k17(n, rd0(pv(n)))   # noqa: E731
    jl = lambda n: _k17(n, jl0(pv(n)))   # noqa: E731
    FACE = B707_FACE
    K = _PrevWorklist(K, K707)
    PRE = dict(relay=K707.PRE_RELAY, pp=K707.PRE_PP)
    CURRENTS, CURRENTS_EXCLUDED = currents_for(K707, KS)   # ### v1.32.0, (R362)(7)(iii): both acts' writes lie in the span read


if PREV:
    _prev_rebind()


if __name__ == '__main__':
    sys.exit(main())
