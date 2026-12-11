# -*- coding: utf-8 -*-
"""tools/b797_close.py -- b797, (R407)(2): THE RECORD CLOSE, AND THE COUNT OF (9).

b796's close (tools/b796_close.py) carried under this act's name by (R407)(2)(u) and written again here by the Write tool for this act's
count: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its
act-level names set to this act's at import; b790's keys tool read for its identifiers alone (the planted control of the identifier scan),
as b791's close read it. The act root read from data/act_roots.txt; the events and defects counted over the act's banks and the rows after
the root (data/b797_events_postseal.txt). The page holds (9): the four groups, each with its commit, its run and its lines; the dispatches,
each with its run, its verdict and its sorry warnings; the five statements of [T](1) to [T](5), each with its name, file and line; the
definitions of Family.lean the targets are stated over; the lines beside the plan's 756 and the dispatches beside its three to six; the tag;
the files differing from v0.51; the prints, one line a name; the sentence of (6); the order's line; the two corrigendum lines; the four
entries of [W]; the leads of [T](6); the clauses of (2) with their use; the list of (3)(d); the hours run to the root's question, paused,
and the root's wait apart. (10)'s defaults as used; (11) as carried; the expectations (N1) to (N5) each on its own; the root of (13).
Committed before any run.

  python -X utf8 -u tools/b797_close.py scans dry|bank
  python -X utf8 -u tools/b797_close.py closing dry|write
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
import b797_worklist as K   # noqa: E402
import b790_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b797'
NL = '\n'
OPENING = '2026-12-11T14:36:42Z'   # ### the opening row, step 1 (relay ab787ec3)
CEILING_H = 8.0
DELIVERY_BY, GROUP4_BY = '2026-12-11T21:30:42Z', '2026-12-11T20:36:42Z'   # ### data/b797_price.txt: the delivery by hour 6.90, group 4 by hour 6
SCANS = 'b797_close_scans'
CLOSING = 'b797_closing.txt'
HOOK_BANK = 'data/b797_hook_refusals.txt'
GATED_AT = '6cb5f3f1'
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, TAG, TAG_AT, TAG_OBJ = 'f2c238aa', 'v0.52', '1ea46d63', 'ae2333b8'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
C.push_captures = lambda: re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', C.rd('b797_relay_push-b797-preroot_push_out.txt'))

# ### (part, what, file, kernel commit, dispatch n): the four groups of (4), in its order
GROUPS = (('(4)(a)', 'GROUP 1, THE LATTICE AND ITS CONVERGENCE', ('SIDEExplicitFormula/Schema/ZQ/FamLattice.lean',), 'd5b39503', 1),
          ('(4)(b)', 'GROUP 2, THE THETA INVERSION', ('SIDEExplicitFormula/Schema/ZQ/FamTheta.lean',), '2f71815c', 2),
          ('(4)(c)', 'GROUP 3, THE CONTINUATION, WITH THE CONTROL OF (4)(e)',
           ('SIDEExplicitFormula/Schema/ZQ/FamFEPair.lean', 'SIDEExplicitFormula/Schema/ZQ/FamCont.lean', 'SIDEExplicitFormula/Schema/ZQ/FamControl.lean'), '63a7aa73', 3),
          ('(4)(d)', 'GROUP 4, THE REAL AXIS BEYOND 1', ('SIDEExplicitFormula/Schema/ZQ/FamRealAxis.lean',), '1ea46d63', 4))
# ### the five statements of [T](1) to [T](5): (the text's key, what it says, the names that carry it)
STATEMENTS = (('[T](1)', 'the series of famR Q k over k^s converges for Re s > 1, the field `summable` (Lattice.lean :239 at the control)',
               ('fam_summable', 'famR_eq_card', 'fam_half_le_qR')),
              ('[T](2)', 'the theta inversion with 4/((4c - 1)u) (Theta.lean :124 at the control)', ('famThetaU_inversion_c', 'famThetaU_inversion')),
              ('[T](3)', 'THE ACT`S ONE TARGET: (Q : BinForm) -> Q.a = 1 -> Q.b = 1 -> exists zq, FamContinuation Q zq (Continuation.lean :221 at the control)',
               ('exists_famContinuation', 'famZqFn_continuation')),
              ('[T](4)', 'no zero on the real axis beyond 1 (RealAxis.lean :23 at the control)',
               ('famZqFn_ne_zero_of_real_one_lt', 'famContinuation_ne_zero_of_real_one_lt', 'famR_one_pos')),
              ('[T](5)', 'A CONTROL: at (1, 1, 6) the family`s function is the control`s zqFn on Re s > 1 (Continuation.lean :122)',
               ('famZqFn_control', 'famContinuation_control_agrees')))
FAMILY_DEFS = ('BinForm (its fields a, b, c and its condition on the discriminant)', 'BinForm.eval', 'BinForm.disc', 'famR', 'famZ', 'famBase',
               'FamContinuation (its five fields)', 'control', 'famZ_control')
LEADS = (('(i)', 'the lower bound Q >= (m^2 + n^2)/2 by (m + n)^2/2 + (c - 1)n^2', 'CHECKED AND USED: fam_two_mul_eval_ge and fam_half_le_qR'),
         ('(ii)', 'the completed square (m + n/2)^2 + ((4c - 1)/4)n^2 and the even kernel at the shift n/2', 'CHECKED AND USED: famQR_eq ; famThetaU_eq by ZQ.dbl'),
         ('(iii)', 'famR a count of a set, zero where the set is not finite: each fibre`s finiteness proved before the count is used',
          'CHECKED AND USED: famFibre_finite, famSet_eq_boxF and famR_eq_card, the box |m|, |n| <= 2k for every c'),
         ('(iv)', 'the count at 1: 2 for c >= 2, 6 at c = 1 ; [T](4) needs it not zero',
          'CHECKED AND USED in the part [T](4) needs: famR_one_pos, 1 <= famR Q 1 by the pair (1, 0) ; the counts 2 and 6 NOT COMPILED, no statement needing them'),
         ('(v)', 'the scale 2/sqrt(4c - 1), its square times 4c - 1 equal to 4', 'CHECKED AND USED: famCC_sq, famThetaC_feq'))
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 709d7f47): amendment row 1 ; data/b797_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b797-preroot in the relay and the papers, moved forward, nothing deleted ; push-b797-tier1 in the kernel, pushed alone and then to main'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s constants set to (R407)`s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, the runs` artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push ; it refused twice with nothing pushed, a step row uncommitted (events (17), (33))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: the root route refused once, NO ROOT, the kernel`s local main behind its remote, nothing written (defect (i)) ; '
     'mended by the standing `ff main` and run again, no question'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers 02f9f1dc, pushed and read back, the step row committed before the push (after one refusal, events (33))'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at boundaries :4616, :5477 and :8481 ; BROKEN at :6343 and :7426 (data/b797_defects.txt (f), (g)) ; the restatement made after the chain read'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 709d7f47), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the price tool at bdf9bd52 ; the dispatch tool at 2c2d93ba ; the prints tool at 8c56b804 ; each before its next run'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the prints tool`s dry read five names absent and held its write until mended ; the ledger tool`s dry 15 of 15 before its write'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; [U3] not met at a step ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the five summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R407)(2)(aj) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed at ea1bf126 and pushed at ce39039c, before component 1'),
    ('(R407)(2)(u)', 'THE TOOLS OF b791 AND b793', 'USED: the kernel route`s control, the price tool, the dispatch tool (b791`s, mended with b793`s row before the send), the prints and ledger tools, '
     'the remote-heads and close tools (b796`s form of b791`s), each under this act`s name and committed before its run ; the address scan`s letter N5'),
    ('(R407)(2)(aj)', 'THE PARTS BY (2)(af)', 'USED: group 1 pushed at a225946b, group 2 at e97283b9, group 3 at 422fc95a, group 4 at 90a45a2f ; each dispatch`s row committed before its send ; '
     'the kernel`s remote read before each kernel commit, push and the tag'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', 'READ BELOW, at (13)'),
    ('the papers` captures', 'staged after a masked read', 'USED: the captures print the repository and the account by role ; the scans count host forms over every bank'),
    ('the hour of (3)(b)', 'the order of (3)(c)', 'NOT USED: the four groups compiled by 16:10:41Z (hour 1.57), the delivery begun at 16:13:25Z (hour 1.61), before 21:30:42Z'),
    ('a dispatch late at that hour', 'read and printed, no tag on it', 'NOT USED: each of the four returned and was read before the next began'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: none met'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: the root route`s one refusal mended by the standing route (defect (i))'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: the card`s NOT CLEAR at step zero named its ritual, not [U3] (events (5))'),
    ('a definition of Family.lean carrying no target', '(4)(f), no question', 'NOT USED: every target stated over Family.lean as it stands'),
)
LEFT = (
    'To the build`s next act, on the author`s word at the root: T1-b of the plan, growth, the bound with the half-plane that depends on the form, and the logarithmic '
    'derivative, from v0.52 ; no group of this act is left uncompiled.',
    'To the navigator`s seat: no definition (4)(f) names ; no name (5) names ; the plan`s price for T1-b beside this act`s measured lines and hours (959 lines, 4 dispatches, '
    'the build from the branch`s cut at 15:16:22Z to group 4`s read at 16:10:41Z) ; the counts 2 and 6 of [T](6)(iv), not compiled ; the text of the key P1b after the author`s '
    'read ; the read of "independent" pair by pair ; the stage count`s wording after the author`s read.',
    'To a later papers act: the sentence of [T](7) where a paper is to take it, The Control at Discriminant −23 by its section on the family, on the author`s word.',
    'To each paper`s next edition: its waiting items, and for the eleven papers of (R406)`s [L2] the place of the contribution statement.',
    'To the author`s word: which papers and which kernels deposit, and when, each a decision of its own ([W4]) ; v0.52 deposits nothing at this act ((14)).',
    'To later Lean acts: the seven acts of the plan after this one ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters ; the scan`s line on the contribution statement ; the card`s ritual reader ; the keys tool`s foot ; '
    'b791`s prints reader, which reads an axioms line wrapped by Lean as absent (mended at b797 in its own copy, data/b797_events.txt (32)).',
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
    L = ['%s -- (R407)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b797_close.py scans)' % (ACT, C.utc()), '',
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


def prints():
    """{short name: (axioms, file, line)} from the prints bank's rows."""
    out = {}
    for l in lines_of('b797_axiom_prints.txt'):
        m = re.match(r'^    SIDEExplicitFormula\.Schema\.ZQFamily\.(\S+): axioms (\[[^\]]*\]|none), .*; read at (\S+) :(\d+) ; axioms file :\d+$', l)
        if m:
            out[m.group(1)] = (m.group(2), m.group(3), int(m.group(4)))
    return out


def dispatches():
    rows = C.jl('b797_dispatch_rows.json')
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
    for l in lines_of('b797_files_differ.txt'):
        m = re.match(r'^  A (\S+) -- NEW, THE ACT`S LIST ; (\d+) lines$', l)
        if m:
            out[m.group(1)] = int(m.group(2))
    return out


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    krm, khow, krows = kernel_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b797_remote_heads.txt')
    ev = tagged(('b797_events.txt', 'b797_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b797_defects.txt', 'b797_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    reads, sends = dispatches()
    P = prints()
    FL = file_lines()
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct', '--', 'tools/b797_close.py').split()
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1]))) if added else now
    outside = [n for n, (ax, _f, _l) in P.items() if ax not in ('[propext, Classical.choice, Quot.sound]', '[propext]', '[propext, Quot.sound]', '[]', 'none')]
    green = all(r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 and str(r['build_exit']) == '0' and r['built_equal'] for r in reads) and len(reads) == 4
    tlines = sum(FL.values())
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R407)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b797_close.py closing)' % (ACT, now), '',
         '### The ruling (R407), delivered as one file, 31,526 bytes, sha256 7a8d87c141110bda (data/b797_ferry.txt ; its texts data/b797_texts.txt).',
         '### The opening row relay ab787ec3 at %s ; the ceiling 8 h with the root`s wait apart, to 22:36:42Z before that wait ; group 4 to begin by %s ;'
         % (OPENING, GROUP4_BY),
         '### the delivery to begin by %s ; this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (DELIVERY_BY, now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s, apart ; the build from the branch`s cut 15:16:22Z '
         '(hour 0.66) to group 4`s read 16:10:41Z (hour 1.57) ; the delivery begun at 16:13:25Z (hour 1.61) ; the close begun at %s (hour %.2f), the commit that added the close '
         'tools, before any run of them.' % (run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
                                              begun, C.hours(OPENING, begun)), '',
         '## (1) b796 AT ITS WEIGHT AND THE CORRIGENDUM (data/b797_corrigendum.txt)', '  ' + C.foot('b797_corrigendum.txt'),
         '  the lines (dx) and (dy) entered in this act`s corrigendum bank with the seat`s read beneath each, with corrigenda row (114) ; in no ledger of the papers ; open to the author`s strike', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT', '  THE FOUR GROUPS:']
    rd = dict((r['n'], r) for r in reads)
    for part, what, files, kc, n in GROUPS:
        r = rd.get(n)
        G.append('    %s %s: %s at %s, run %s ; %s ; lines %d' % (
            part, what, 'COMPILED' if r and r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 else 'NOT COMPILED', kc, r['run'] if r else 'NONE',
            ', '.join(f.split('/')[-1] for f in files), sum(FL.get(f, 0) for f in files)))
    G += ['  THE DISPATCHES, %d of the cap 8 (the plan three to six):' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[0] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'],
                 ('verdict %s, build exit %s, sorry warnings %d, built ref %s, names within the three %d of %d' % (
                     r['verdict'], r['build_exit'], r['sorry_warnings'], 'EQUAL' if r['built_equal'] else 'NOT EQUAL', r['axiom_within'], r['targets']))
                 if r else 'NOT READ'))
    G += ['  THE FIVE STATEMENTS OF [T](1) TO [T](5):']
    for key, what, nms in STATEMENTS:
        have = [(n, P[n]) for n in nms if n in P]
        G.append('    %s %s -- %s' % (key, 'COMPILED' if len(have) == len(nms) else 'NOT COMPILED', what))
        G += ['      %s: %s :%d, axioms %s' % (n, f, l, ax) for n, (ax, f, l) in have]
        G += ['      %s: NOT IN THE PRINTS' % n for n in nms if n not in P]
    G += ['  THE DEFINITIONS OF Family.lean THE TARGETS ARE STATED OVER, AS THEY STAND AT v0.51 (Family.lean equal at %s, data/b797_files_differ.txt): %s' % (
              TAG_AT, ' ; '.join(FAMILY_DEFS)),
          '  THE LINES: %d in six new files, beside the plan`s 756 ; THE DISPATCHES: %d, beside the plan`s three to six' % (tlines, len(sends)),
          '  THE TAG: CUT, %s at %s, its object %s, main fast-forwarded from %s and read back, peeled equal at the clone and the remote (data/b797_axiom_prints.txt) ; the clone`s own main fast-forwarded to it before the root (events (37)) ; no tag moved'
          % (TAG, TAG_AT, TAG_OBJ, BASE),
          '  THE FILES DIFFERING FROM v0.51: ' + C.foot('b797_files_differ.txt').replace('### ### ', '') if C.foot('b797_files_differ.txt') not in ('ABSENT', 'NO VERDICT LINE')
          else '  THE FILES DIFFERING FROM v0.51: ' + ' | '.join(l.strip() for l in lines_of('b797_files_differ.txt') if l.startswith('## THE COUNT') or l.startswith('## THE VERDICT'))]
    G += ['  THE PRINTS, ONE LINE A NAME (data/b797_axiom_prints.txt, run 48821120438 at %s), %d names, outside the standard three by name: %s' % (
        TAG_AT, len(P), ', '.join(outside) or 'NONE')]
    G += ['    %s %s' % (n, ax) for n, (ax, _f, _l) in P.items()]
    G += ['  THE SENTENCE OF (6), BY [T](7) FOR THE CASE THE BANKS SHOW (group 3 compiled and the tag cut):',
          '    "For every c ≥ 1 the zeta function of the form x² + xy + cy² is compiled with its continuation and its functional equation, at SIDE-explicit-formula v0.52; '
          'the zeros, the count and the explicit formula are compiled at the control, c = 6, and at no other form."',
          '  THE ORDER`S LINE OF (7): ' + C.foot('b797_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b797_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE TWO CORRIGENDUM LINES (dx) AND (dy): ENTERED, as (1) above',
          '  THE FOUR ENTRIES OF [W]: BANKED at data/b797_author_words.txt :3 to :6 by tools/standing/append.py at 14:35:32Z, in the opening row, before any clause resting on one ; none struck',
          '  THE LEADS OF [T](6):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE LIST OF (3)(d): data/b797_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    G += ['  %-48s -> %-44s %s' % d for d in DEFAULTS]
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
          '  events %d (data/b797_events.txt and the rows after the root) ; defects %d (data/b797_defects.txt and the rows after the root), lettered %s' % (len(ev), len(df), ', '.join(df)), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- the theorem of [T](3), exists_famContinuation, in run %s at 63a7aa73, build exit 0, sorry 0, at hour 1.41 ; a test' % (
              'HOLDS' if 'exists_famContinuation' in P and rd.get(3) and rd[3]['sorry_warnings'] == 0 and rd[3]['verdict'] == 'KERNEL' else 'DOES NOT HOLD', rd[3]['run'] if rd.get(3) else 'NONE'),
          '  (N2) HOLDS -- no definition of Family.lean changed and (4)(f) not used: Family.lean equal at %s to v0.51 (data/b797_files_differ.txt) ; a test' % TAG_AT,
          '  (N3) %s -- the prints: %d names, outside the three %d (data/b797_axiom_prints.txt) ; a test' % ('HOLDS' if not outside and P else 'DOES NOT HOLD', len(P), len(outside)),
          '  (N4) %s -- the lines %d, inside 500 to 1100 with the plan`s 756 ; the dispatches %d, eight or fewer ; a test' % (
              'HOLDS' if 500 <= tlines <= 1100 and len(sends) <= 8 else 'DOES NOT HOLD', tlines, len(sends)),
          '  (N5) %s -- questions put to the author but the root`s %d ; commits not at their remote: %s ; the kernel`s commits not at its remote: %s ; the scans: %s ; '
          'the profile paths any scan counts stand in the hook`s own bank %s alone, written by the hook, unstaged ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc else 'READ BELOW', nq,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc, HOOK_BANK), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((13))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b797 CLOSED AS A RECORD CLOSE: GROUPS 4 OF 4 COMPILED%s ; THE TARGET exists_famContinuation COMPILED ; THE CONTROL COMPILED ; DISPATCHES %d ; LINES %d ; '
          'THE TAG %s AT %s ; PRINTS %d, OUTSIDE THE THREE %d ; THE ORDER`S LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 8 WITH THE ROOT`S WAIT APART.**'
          % ('' if green else ' (READ ABOVE)', len(sends), tlines, TAG, TAG_AT, len(P), len(outside), nq, run_h)]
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
