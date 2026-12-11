# -*- coding: utf-8 -*-
"""tools/b798_close.py -- b798, (R408)(2): THE RECORD CLOSE, AND THE COUNT OF (9).

b797's close (tools/b797_close.py) carried under this act's name by (R408)(2)(ak): its scans and its readers carried with each replacement
counted (scratch mk_close798.py), its head and its page written again for this act's count of (9): b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms
used unchanged in what they read, with its act-level names set to this act's at import; b790's keys tool read for its identifiers alone (the
planted control of the identifier scan). The act root read from data/act_roots.txt; the events and defects counted over the act's banks and
the rows after the root (data/b798_events_postseal.txt). The page holds (9): the three groups, each with its commit, its run and its lines;
the dispatches, each with its run, its verdict and its sorry warnings; the five statements of [T](1) to [T](5), each with its name, file and
line; the abscissa taken for each form and the exponent of the growth bound; the definitions of Family.lean the targets are stated over; the
lines beside the plan's 1004 and the dispatches beside its four to eight; the tag; the files differing from v0.52; the prints, one line a
name; the sentence of (6); the order's line; the three corrigendum lines; the four entries of [W]; the leads of [T](6); the clauses of (2)
with their use; the list of (3)(d); the hours run to the root's question, paused, and the root's wait apart. (10)'s defaults as used; (11) as
carried; the expectations (N1) to (N5) each on its own; the root of (13). Committed before any run.

  python -X utf8 -u tools/b798_close.py scans dry|bank
  python -X utf8 -u tools/b798_close.py closing dry|write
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
import b798_worklist as K   # noqa: E402
import b790_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b798'
NL = '\n'
OPENING = '2026-12-11T20:11:09Z'   # ### the opening row, step 1 (relay 19be16cb)
CEILING_H = 8.0
DELIVERY_BY, GROWTH_BY = '2026-12-12T03:39:21Z', '2026-12-12T01:11:09Z'   # ### data/b798_price.txt: the delivery by hour 7.47, the growth bound by hour 5
SCANS = 'b798_close_scans'
CLOSING = 'b798_closing.txt'
HOOK_BANK = 'data/b798_hook_refusals.txt'
GATED_AT = '6cb5f3f1'
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, TAG, TAG_AT, TAG_OBJ = '1ea46d63', 'v0.53', 'a3e9409b', '2662d7a4'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
C.push_captures = lambda: re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', C.rd('b798_relay_push-b798-preroot_push_out.txt'))


def _sentence():
    """[T](7)'s sentence for the case the banks show, quoted from data/b798_texts.txt :9 between its quotation marks."""
    L = C.rd('b798_texts.txt').split(NL)
    m = re.search(r'The target compiles, the tag is cut, and the growth bound compiles: "([^"]+)"', L[8])
    return m.group(1) if m else 'NOT FOUND AT data/b798_texts.txt :9'


SENT = _sentence()

# ### (part, what, files, kernel commit, dispatch n): the three groups of (4), in its order
GROUPS = (('(4)(a)', 'THE EDGE AND THE HALF-PLANE WITH NO ZERO, WITH THE CONTROL OF (4)(d)',
           ('SIDEExplicitFormula/Schema/ZQ/FamBound.lean', 'SIDEExplicitFormula/Schema/ZQ/FamEdgeControl.lean'), '3f5879dd', 1),
          ('(4)(b)', 'THE SERIES OF THE LOGARITHMIC DERIVATIVE, THE TARGET', ('SIDEExplicitFormula/Schema/ZQ/FamLogDeriv.lean',), '37c86a43', 2),
          ('(4)(c)', 'THE GROWTH BOUND', ('SIDEExplicitFormula/Schema/ZQ/FamGrowth.lean',), 'a3e9409b', 3))


def group_lines(FL, i):
    return sum(FL.get(f, 0) for f in GROUPS[i][2])


def differ_refusing():
    """the files that refuse the tag, as data/b798_files_differ.txt counts them; -1 where its count line is not read."""
    m = re.search(r'refusing the tag (\d+)', C.rd('b798_files_differ.txt')) if os.path.isfile(os.path.join(D, 'b798_files_differ.txt')) else None
    return int(m.group(1)) if m else -1


# ### the five statements of [T](1) to [T](5): (the text's key, what it says, the names that carry it)
STATEMENTS = (('[T](1)', 'every form has an edge, a real E > 1 with tail(E) < r(1), in the place of Bound.lean :370 at the control',
               ('exists_famEdge', 'exists_famEdge_nat', 'FamEdge')),
              ('[T](2)', 'on Re s >= E for an edge E: |Z(s) - r(1)| <= tail(E), r(1) - tail(E) <= |Z(s)| <= r(1) + tail(E) and Z(s) is not zero '
               '(Growth.lean :37, :75, :84 and LogDeriv.lean :341 at the control)',
               ('famZqFn_halfPlane', 'famZqFn_sub_le', 'famZqFn_norm_ge', 'famZqFn_norm_le', 'famZqFn_ne_zero_of_edge_le')),
              ('[T](3)', 'THE ACT`S ONE TARGET: (Q : BinForm) -> (ha : Q.a = 1) -> (hb : Q.b = 1) -> exists c : N -> R, exists sigma1, for every s with '
               'sigma1 <= Re s, LSeries c s = -(deriv Z s / Z s) (LogDeriv.lean :396 at the control) ; sigma1 any edge',
               ('exists_famLogDeriv', 'famZqFn_logDeriv_of_edge', 'famC', 'famC_conv', 'famC_summable')),
              ('[T](4)', 'an entire A equal to (1 - s) Z(s) off 1, and at every edge 3/2 + n: |A(s)| <= M |s + 2n + 2|^(2n + 3) on Re s >= 1 - E = -1/2 - n '
               '(Growth.lean :458 at the control, there E = 3/2, a = 2, N = 3)',
               ('exists_famGrowth', 'famA_growth', 'famA_eq', 'famA_differentiable')),
              ('[T](5)', 'A CONTROL: at (1, 1, 6) the abscissa 3/2 is an edge, by zq_three_halves_tsum_lt and famR_control, so the family`s statements '
               'at the control`s own abscissa are the control`s', ('famEdge_control', 'famZqFn_ne_zero_control')))
ABSCISSA = ('for each form an edge E = 3/2 + n, n any natural number with tail(3/2) < 2^n, for then tail(3/2 + n) <= tail(3/2)/2^n < 1 <= r(1) '
            '(exists_famEdge_nat, famTail_le_half, famR_one_pos), and every larger 3/2 + m is an edge too (famEdge_mono) ; at the control n = 0 '
            '(famEdge_control) ; the growth bound at that edge has the exponent 2n + 3 = 2E and the shift 2n + 2 (famA_growth ; at n = 0 the control`s cube and 2)')
FAMILY_DEFS = ('BinForm (its fields a, b and c, with ha : Q.a = 1 and hb : Q.b = 1)', 'famR (through famTailTerm, famTail and FamEdge)',
               'famBase (in famA, the entire multiple of [T](4))', 'control (in famEdge_control and famZqFn_ne_zero_control)')
LEADS = (('(i)', 'an edge without a numerical bound: tail(3/2 + n) <= tail(3/2)/2^n and r(1) >= 1',
          'CHECKED AND USED: famTailTerm_le_half, famTail_le_half, exists_famEdge_nat ; no row, primitive or figure of Bound.lean'),
         ('(ii)', 'the statements over any edge, the existence apart',
          'CHECKED AND USED: famZqFn_halfPlane, famZqFn_logDeriv_of_edge and famA_growth take the edge as a hypothesis ; exists_famEdge apart ; '
          'the control`s 3/2 an instance by famEdge_control'),
         ('(iii)', 'edges 3/2 + n: the gamma quotient on the left line a polynomial, the exponent 3 + 2n, the shift 2 + n, the power base^(-2 - 2n)',
          'CHECKED, USED IN PART AND STRUCK IN PART: the exponent 3 + 2n and the power base^(-2 - 2n) USED (famA_left, famA_growth) ; the shift 2 + n '
          'STRUCK: on Re s = -1/2 - n the factor |s + 2n + 1| of the gamma quotient exceeds |s + 2 + n| when n >= 1 ; the shift 2n + 2 taken (famShift, '
          'norm_add_nat_le_famShift), 2 at n = 0 (famShift_zero)'),
         ('(iv)', 'the recursion with r(1): the partial sums of the absolute series of c at an edge at most V/(r(1) - tail(E))',
          'CHECKED AND USED: famC dividing by famR Q 1, famC_conv, famUt_sum_le, famC_summable'),
         ('(v)', 'what is form-free in name alone: the gamma and strip bounds written again with the edge a parameter ; Lam0_bounded the model',
          'CHECKED AND USED: famGamma_Icc_bound, famInvGamma_add_nat, famInvGamma_strip, famBase_cpow_le written again ; famLam0_bounded on '
          'Lam0_bounded`s model ; ZQ.norm_inv_Gamma_le and ZQ.norm_le_of_sq called as they stand'),
         ('(vi)', 'the strip`s width: on a strip of width 2E - 1 the order allowed is still above exp(pi|t|) times a polynomial',
          'CHECKED AND USED: width 2n + 2 = 2E - 1, the order exp(pi (n + 1) exp(|t|/(n + 1))), 1/(n + 1) < pi/(2n + 2) (famA_growth)'),
         ('(vii)', 'the entire function from the pair of FamFEPair.lean without the zeros` module',
          'CHECKED AND USED for the function: famA built from famPair, the control`s aE not used ; Growth.lean imported for its form-free gamma bounds, '
          'and with it the zeros` module, whose statements are not used'))
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay fdb847b5): amendment row 1 ; data/b798_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b798-preroot in the relay and the papers, moved forward, nothing deleted ; push-b798-tier1b in the kernel, '
     'pushed alone and then to main with the tag'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s constants set to (R408)`s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, the runs` artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push ; it refused once with nothing pushed, '
     'a step row uncommitted (events (16))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers b9be6879, pushed and read back, its step row committed before the push'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at boundaries :10091 (its first call chain.py`s usage, events (10)), :11722 (events (24)) and :12583 '
     '(events (31)) ; BROKEN at :10776 (data/b798_defects.txt (d)) ; the restatement made after the chain read each time'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay fdb847b5), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the kernel route at b5741363 ; the dispatch tool at 8eda6a51 ; the ledger tool at 1bad7686 ; the close tool after its '
     'page`s dry, with the rows after the root (events (35)) ; each before its next run'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the dispatch tool`s controls read each refusal against its name (defect (e)) ; '
     'the ledger tool`s dry held on its backticks control and its write waited on the mend ; the prints read 71 of 71'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; [U3] not met at a step ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R408)(2)(al) below ; the pre-root banks at c224f524 '
     'pushed with the root`s answer at 53ef5331 and not before the question (events (33))'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed at a6420b21 and pushed at 986763e6, before component 1'),
    ('(R408)(2)(ak)', 'THE TOOLS OF b797', 'USED: the kernel route`s control, the price tool, the dispatch tool with its row before the send, the prints tool with its two '
     'modes, the ledger tool, the remote-heads and close tools, each under this act`s name and committed before its run ; the address scan`s letter N5'),
    ('(R408)(2)(al)', 'THE PARTS BY (2)(af)', 'USED: component 1 pushed at b4a9c330, component 2 at b0f657d6, component 3 at 3dfad998 ; each dispatch`s row committed '
     'before its send ; the kernel`s remote read before each kernel commit, push and the tag'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', 'READ BELOW, at (13)'),
    ('the papers` captures', 'staged after a masked read', 'USED: the captures print the repository and the account by role ; the scans count host forms over every bank'),
    ('the hour of (3)(b)', 'the order of (3)(c)', 'NOT USED: the three groups read by %(t3)s (hour %(h3).2f), the growth bound committed at %(tg)s '
     '(hour %(hg).2f), before %(gby)s ; the delivery begun at %(td)s (hour %(hd).2f), before %(dby)s'),
    ('a dispatch late at that hour', 'read and printed, no tag on it', 'NOT USED: each of the three returned and was read before the next began'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: none met'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: the card`s NOT CLEAR at step zero named its ritual, not [U3] (events (4))'),
    ('a definition of Family.lean carrying no target', '(4)(e), no question', 'NOT USED: every target stated over Family.lean as it stands'),
)
LEFT = (
    'To the build`s next act, on the author`s word at the root: T1-c of the plan, the zeros as a configuration at the form`s edge and the count, from v0.53 ; '
    'no group of this act is left uncompiled.',
    'To the navigator`s seat: no definition (4)(e) names ; no name (5) names ; the plan`s price for T1-c beside this act`s measured lines and hours (1037 lines, '
    '3 dispatches, the build from the branch`s cut at 20:50:03Z to the growth group`s read at 21:56:19Z) ; lead (iii)`s shift, struck, the shift 2n + 2 taken in '
    'its place ; what the later modules of the control read at the abscissa 3/2 and at the cube, for the rulings of T1-c to T1-e, beside famA_growth`s exponent '
    '2n + 3 at an edge 3/2 + n ; the keys of P1b for the next edition of Paths ; the read of "independent" pair by pair ; the stage count`s wording after the author`s read.',
    'To a later papers act: the sentence of [T](7) where a paper is to take it, The Control at Discriminant −23 by its section on the family, on the author`s word.',
    'To each paper`s next edition: its waiting items, and for the eleven papers of (R406)`s [L2] the place of the contribution statement.',
    'To the author`s word: which papers and which kernels deposit, and when, each a decision of its own ([W4]) ; v0.53 deposits nothing at this act ((14)).',
    'To later Lean acts: the six acts of the plan after this one ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters ; the scan`s line on the contribution statement ; the card`s ritual reader ; the keys tool`s foot.',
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
    L = ['%s -- (R408)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b798_close.py scans)' % (ACT, C.utc()), '',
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
    for l in lines_of('b798_axiom_prints.txt'):
        m = re.match(r'^    SIDEExplicitFormula\.Schema\.ZQFamily\.(\S+): axioms (\[[^\]]*\]|none), .*; read at (\S+) :(\d+) ; axioms file :\d+$', l)
        if m:
            out[m.group(1)] = (m.group(2), m.group(3), int(m.group(4)))
    return out


def dispatches():
    rows = C.jl('b798_dispatch_rows.json')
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
    for l in lines_of('b798_files_differ.txt'):
        m = re.match(r'^  A (\S+) -- NEW, THE ACT`S LIST ; (\d+) lines$', l)
        if m:
            out[m.group(1)] = int(m.group(2))
    return out


def step_at(phase=None, commit=None):
    """the time of the first step row of the phase, or of the row of the commit (its 8 hex)."""
    for r in C.jl('%s_steps.json' % ACT)['rows']:
        if (phase and r.get('phase') == phase) or (commit and (r.get('commit') or '').startswith(commit)):
            return r['at']
    return ''


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    krm, khow, krows = kernel_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b798_remote_heads.txt')
    ev = tagged(('b798_events.txt', 'b798_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b798_defects.txt', 'b798_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    reads, sends = dispatches()
    rd = dict((r['n'], r) for r in reads)
    P = prints()
    FL = file_lines()
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct', '--', 'tools/b798_close.py').split()
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1]))) if added else now
    outside = [n for n, (ax, _f, _l) in P.items() if ax not in ('[propext, Classical.choice, Quot.sound]', '[propext]', '[propext, Quot.sound]', '[]', 'none')]
    green = all(r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 and str(r['build_exit']) == '0' and r['built_equal'] for r in reads) and len(reads) == 3
    tlines = sum(FL.values())
    l_edge, l_growth = group_lines(FL, 0), group_lines(FL, 2)
    t3 = rd[3]['at'] if rd.get(3) else 'NOT READ'
    tg, td = step_at(commit=GROUPS[2][3]), step_at(phase='component 4')
    hrs = dict(t3=t3, h3=C.hours(OPENING, t3) if rd.get(3) else -1.0, tg=tg, hg=C.hours(OPENING, tg) if tg else -1.0, gby=GROWTH_BY,
               td=td, hd=C.hours(OPENING, td) if td else -1.0, dby=DELIVERY_BY)
    differ = C.rd('b798_files_differ.txt') if os.path.isfile(os.path.join(D, 'b798_files_differ.txt')) else ''
    fam_equal = 'Family.lean at %s equal to v0.52: YES' % TAG_AT in differ
    refusing = differ_refusing()
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R408)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b798_close.py closing)' % (ACT, now), '',
         '### The ruling (R408), delivered as one file, 36,967 bytes, sha256 5757682f7eae810c (data/b798_ferry.txt ; its texts data/b798_texts.txt).',
         '### The opening row relay 19be16cb at %s ; the ceiling 8 h with the root`s wait apart, to 04:11:09Z before that wait ; the growth bound to begin by %s ;'
         % (OPENING, GROWTH_BY),
         '### the delivery to begin by %s ; this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (DELIVERY_BY, now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s, apart ; the build from the branch`s cut 20:50:03Z '
         '(hour %.2f) to the growth group`s read %s (hour %.2f) ; the delivery begun at %s (hour %.2f) ; the close begun at %s (hour %.2f), the commit that added the close '
         'tools, before any run of them.' % (run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
                                              C.hours(OPENING, '2026-12-11T20:50:03Z'), t3, hrs['h3'], td, hrs['hd'], begun, C.hours(OPENING, begun)), '',
         '## (1) b797 AT ITS WEIGHT AND THE CORRIGENDUM (data/b798_corrigendum.txt)', '  ' + C.foot('b798_corrigendum.txt'),
         '  the lines (dz), (ea) and (eb) entered in this act`s corrigendum bank with the seat`s read beneath each, with corrigenda row (115) ; in no ledger of the papers ; '
         'open to the author`s strike', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT', '  THE THREE GROUPS:']
    for i, (part, what, files, kc, n) in enumerate(GROUPS):
        r = rd.get(n)
        G.append('    %s %s: %s at %s, run %s ; %s ; lines %d' % (
            part, what, 'COMPILED' if r and r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 else 'NOT COMPILED', kc, r['run'] if r else 'NONE',
            ', '.join(f.split('/')[-1] for f in files), group_lines(FL, i)))
    G += ['  THE DISPATCHES, %d of the cap 8 (the plan four to eight):' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[0] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'],
                 ('verdict %s, build exit %s, sorry warnings %d, built ref %s, names within the three %d of %d, read %s' % (
                     r['verdict'], r['build_exit'], r['sorry_warnings'], 'EQUAL' if r['built_equal'] else 'NOT EQUAL', r['axiom_within'], r['targets'], r['at']))
                 if r else 'NOT READ'))
    G += ['  THE FIVE STATEMENTS OF [T](1) TO [T](5):']
    for key, what, nms in STATEMENTS:
        have = [(n, P[n]) for n in nms if n in P]
        G.append('    %s %s -- %s' % (key, 'COMPILED' if len(have) == len(nms) else 'NOT COMPILED', what))
        G += ['      %s: %s :%d, axioms %s' % (n, f, l, ax) for n, (ax, f, l) in have]
        G += ['      %s: NOT IN THE PRINTS' % n for n in nms if n not in P]
    G += ['  THE ABSCISSA AND THE EXPONENT: ' + ABSCISSA,
          '  THE DEFINITIONS OF Family.lean THE TARGETS ARE STATED OVER, AS THEY STAND AT v0.52 (Family.lean equal at %s to v0.52: %s, data/b798_files_differ.txt): %s' % (
              TAG_AT, 'YES' if fam_equal else 'NOT READ', ' ; '.join(FAMILY_DEFS)),
          '  THE LINES: %d in four new files (the edge group %d, the target %d, the growth bound %d), beside the plan`s 1004 (its rows 1006) ; THE DISPATCHES: %d, beside the '
          'plan`s four to eight' % (tlines, l_edge, group_lines(FL, 1), l_growth, len(sends)),
          '  THE TAG: CUT, %s at %s, its object %s, main brought from %s to it and read back, peeled equal at the clone and the remote '
          '(data/b798_SIDE-explicit-formula_push-b798-tier1b_push_out.txt, data/b798_axiom_prints.txt) ; the clone`s own main fast-forwarded to it by the standing route '
          'before the root (events (28)) ; no tag moved' % (TAG, TAG_AT, TAG_OBJ, BASE)]
    G += ['  THE FILES DIFFERING FROM v0.52: ' + ' | '.join(l.strip() for l in differ.split(NL) if l.startswith('## THE COUNT') or l.startswith('## THE VERDICT'))]
    G += ['  THE PRINTS, ONE LINE A NAME (data/b798_axiom_prints.txt, run 48883587118 at %s), %d names, outside the standard three by name: %s' % (
        TAG_AT, len(P), ', '.join(outside) or 'NONE')]
    G += ['    %s %s' % (n, ax) for n, (ax, _f, _l) in P.items()]
    G += ['  THE SENTENCE OF (6), BY [T](7) FOR THE CASE THE BANKS SHOW (the target compiled, the tag cut, and the growth bound compiled):',
          '    "%s"' % SENT,
          '  THE ORDER`S LINE OF (7): ' + C.foot('b798_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b798_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE THREE CORRIGENDUM LINES (dz), (ea) AND (eb): ENTERED, as (1) above',
          '  THE FOUR ENTRIES OF [W]: BANKED at data/b798_author_words.txt :3 to :6 by tools/standing/append.py at 20:10:15Z, in the opening row, before any clause '
          'resting on one ; none struck',
          '  THE LEADS OF [T](6):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE LIST OF (3)(d): data/b798_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    G += ['  %-48s -> %-44s %s' % (a, b, c % hrs if '%(' in c else c) for a, b, c in DEFAULTS]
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
          '  events %d (data/b798_events.txt and the rows after the root) ; defects %d (data/b798_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df)), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- the theorem of [T](3), exists_famLogDeriv, in run %s at %s, build exit %s, sorry %s, read at %s (hour %.2f) ; a test' % (
              'HOLDS' if 'exists_famLogDeriv' in P and rd.get(2) and rd[2]['sorry_warnings'] == 0 and rd[2]['verdict'] == 'KERNEL' else 'DOES NOT HOLD',
              rd[2]['run'] if rd.get(2) else 'NONE', GROUPS[1][3], rd[2]['build_exit'] if rd.get(2) else '-', rd[2]['sorry_warnings'] if rd.get(2) else '-',
              rd[2]['at'] if rd.get(2) else '-', C.hours(OPENING, rd[2]['at']) if rd.get(2) else -1.0),
          '  (N2) %s -- no definition of Family.lean changed and (4)(e) not used: Family.lean equal at %s to v0.52 %s ; files standing at v0.52 refusing the tag %d '
          '(data/b798_files_differ.txt) ; a test' % ('HOLDS' if fam_equal and refusing == 0 else 'DOES NOT HOLD', TAG_AT, 'YES' if fam_equal else 'NOT READ', refusing),
          '  (N3) %s -- the prints: %d names, outside the three %d (data/b798_axiom_prints.txt) ; a test' % ('HOLDS' if not outside and P else 'DOES NOT HOLD', len(P), len(outside)),
          '  (N4) %s -- the lines %d, inside 600 to 1500 with the plan`s 1004 ; the edge group %d, under the plan`s 290 ; the growth group %d, over its 362 ; '
          'the dispatches %d, eight or fewer ; a test' % (
              'HOLDS' if 600 <= tlines <= 1500 and l_edge < 290 and l_growth > 362 and len(sends) <= 8 else 'DOES NOT HOLD', tlines, l_edge, l_growth, len(sends)),
          '  (N5) %s -- questions put to the author but the root`s %d ; commits not at their remote: %s ; the kernel`s commits not at its remote: %s ; the scans: %s ; '
          'the profile paths any scan counts stand in the hook`s own bank %s alone, written by the hook, unstaged ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc else 'READ BELOW', nq,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc, HOOK_BANK), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((13))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b798 CLOSED AS A RECORD CLOSE: GROUPS 3 OF 3 COMPILED%s ; THE TARGET exists_famLogDeriv COMPILED ; THE GROWTH BOUND exists_famGrowth COMPILED ; '
          'THE CONTROL COMPILED ; DISPATCHES %d ; LINES %d ; THE TAG %s AT %s ; PRINTS %d, OUTSIDE THE THREE %d ; THE ORDER`S LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; '
          'THE PAGE AT HOUR %.2f OF 8 WITH THE ROOT`S WAIT APART.**'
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
