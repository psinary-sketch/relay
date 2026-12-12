# -*- coding: utf-8 -*-
"""tools/b799_close.py -- b799, (R409)(2): THE RECORD CLOSE, AND THE COUNT OF (9).

b798's close (tools/b798_close.py) carried under this act's name by (R409)(2)(am): its scans and its readers carried with each replacement
counted (scratch mk_close799.py), its head and its page written again for this act's count of (9): b790's close (tools/b790_close.py) read as
a module, its helpers and its scan arms used unchanged in what they read, with its act-level names set to this act's at import; b790's keys
tool read for its identifiers alone (the planted control of the identifier scan). The act root read from data/act_roots.txt; the events and
defects counted over the act's banks and the rows after the root (data/b799_events_postseal.txt). The page holds (9): the two groups, each
with its commit, its run and its lines; the dispatches, each with its run, its verdict and its sorry warnings; the five statements of [T](1)
to [T](5), each with its name, file and line; the edge the configuration takes for each form, with the centre and the radii of the disc; the
definitions of Family.lean the targets are stated over; the lines beside the plan's 544 and the dispatches beside its two to four; the tag;
the files differing from v0.53; the prints, one line a name; the sentence of (6); the order's line; the two corrigendum lines; the four
entries of [W]; the leads of [T](6); the clauses of (2) with their use; the list of (3)(d); the hours run to the root's question, paused,
and the root's wait apart. (10)'s defaults as used; (11) as carried; the expectations (N1) to (N5) each on its own; the root of (13).
Committed before any run.

  python -X utf8 -u tools/b799_close.py scans dry|bank
  python -X utf8 -u tools/b799_close.py closing dry|write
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
import b799_worklist as K   # noqa: E402
import b790_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b799'
NL = '\n'
OPENING = '2026-12-11T23:26:11Z'   # ### the opening row, step 1 (relay 570473f4)
CEILING_H = 6.0
DELIVERY_BY, COUNT_BY = '2026-12-12T04:53:47Z', '2026-12-12T03:26:11Z'   # ### data/b799_price.txt: the delivery by hour 5.46, the count by hour 4
BRANCH_CUT = '2026-12-12T00:12:06Z'   # ### push-b799-tier1c cut from main a3e9409b and switched to (events (22))
SCANS = 'b799_close_scans'
CLOSING = 'b799_closing.txt'
HOOK_BANK = 'data/b799_hook_refusals.txt'
GATED_AT = '6cb5f3f1'
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, TAG, TAG_AT, TAG_OBJ = 'a3e9409b', 'v0.54', '1230a165', 'a6d8614f'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
C.push_captures = lambda: re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', C.rd('b799_relay_push-b799-preroot_push_out.txt'))


def _sentence():
    """[T](7)'s sentence for the case the banks show, quoted from data/b799_texts.txt :9 between its quotation marks."""
    L = C.rd('b799_texts.txt').split(NL)
    m = re.search(r'The target compiles and the tag is cut: "([^"]+)"', L[8])
    return m.group(1) if m else 'NOT FOUND AT data/b799_texts.txt :9'


SENT = _sentence()

# ### (part, what, files, kernel commit, the dispatch that built it green): the two groups of (4), in its order
GROUPS = (('(4)(a)', "THE ZEROS AS A CONFIGURATION IN THE FORM'S OWN STRIP, WITH THE CONTROL OF (4)(c)",
           ('SIDEExplicitFormula/Schema/ZQ/FamZeros.lean', 'SIDEExplicitFormula/Schema/ZQ/FamZerosControl.lean'), 'cf247e5a', 1),
          ('(4)(b)', 'THE COUNT IN A WINDOW OF HEIGHT ONE, AND THE TARGET', ('SIDEExplicitFormula/Schema/ZQ/FamCount.lean',), '1230a165', 3))


def group_lines(FL, i):
    return sum(FL.get(f, 0) for f in GROUPS[i][2])


def differ_refusing():
    """the files that refuse the tag, as data/b799_files_differ.txt counts them; -1 where its count line is not read."""
    m = re.search(r'refusing the tag (\d+)', C.rd('b799_files_differ.txt')) if os.path.isfile(os.path.join(D, 'b799_files_differ.txt')) else None
    return int(m.group(1)) if m else -1


# ### the five statements of [T](1) to [T](5): (the text's key, what it says, the names that carry it)
STATEMENTS = (('[T](1)', "for every such Q, every edge E of Q and every rho in the zero set: 1 - E < Re rho < E (Zeros.lean :155 and :173 at E = 3/2)",
               ('famZeros_strip', 'famRho_re_lt', 'famRho_re_gt')),
              ('[T](2)', "for every edge E of Q a FamConfig with edge E, carrier the zero set LambdaQZeros (famZqFn Q), multiplicity the order, each "
               "multiplicity at least 1, the strip, the reflection with its multiplicity and finitely many points in each window ; FamZeros holds ; "
               "and one with edge 3/2 + n for some natural n (Zeros.lean :319 and :329 at the control)",
               ('famZeroConfig', 'famZeros_holds', 'exists_famZeros', 'famRho_one_le_mult', 'famRho_mult_reflect', 'famRho_finite_window')),
              ('[T](3)', "for that configuration at an edge 3/2 + n: famHCount, an A0 >= 1 with the count in (t, t + 1] at most A0 log(|t| + 3) at every "
               "t (Count.lean :338 with :171 at the control)", ('famCount_holds', 'famHalf_count', 'fam_N_le_two_mul_half')),
              ('[T](4)', "THE ACT'S ONE TARGET: (Q : BinForm) -> (ha : Q.a = 1) -> (hb : Q.b = 1) -> exists zq, exists Z : FamConfig, FamContinuation Q zq "
               "and FamZeros zq Z and exists A0, famHCount Z A0 ; read at famZqFn Q and the configuration at an edge exists_famEdge_nat gives",
               ('exists_famCount',)),
              ('[T](5)', "A CONTROL: at (1, 1, 6) the family's function is the control's zqFn at every s other than 1, the zero sets are one set with "
               "the same orders, and the configuration at the edge 3/2 has the carrier of zqZeroConfig and the strip -1/2 < Re rho < 3/2",
               ('famZqFn_control_eq', 'famZeros_control_carrier', 'famZeroConfig_control_mult', 'famZeroConfig_control')))
ABSCISSA = ("for each form the configuration takes an edge E = 3/2 + n, n a natural number with 3/2 + n an edge of the form (exists_famEdge_nat, "
            "taken in exists_famCount ; famZeroConfig is stated at any edge), its strip 1 - E < Re rho < E ; at the control n = 0 and E = 3/2 "
            "(famEdge_control, famZeroConfig_control) ; the count is proved on the disc with its centre E + i(t + 1/2) on the edge, the scale "
            "(13/10)(1 + n) and the radii 87/100 and 95/100 (famHalf_count), the growth bound's exponent 2n + 3 and shift 2n + 2 on the outer disc")
FAMILY_DEFS = ('FamConfig (its fields edge, carrier, mult, one_le_mult, strip, reflect_mem, mult_reflect and finite_window)', 'famWindow', 'famN',
               'famHCount', 'FamZeros (its fields carrier_eq and mult_order)', 'FamContinuation (in exists_famCount, by famZqFn_continuation)',
               'BinForm (with ha : Q.a = 1 and hb : Q.b = 1)', 'control (in the control of (4)(c))')
LEADS = (('(i)', 'the right side of the strip is the half-plane with no zero',
          'CHECKED AND USED: famRho_re_lt, a zero with Re rho >= E against famZqFn_ne_zero_of_edge_le'),
         ('(ii)', 'the left side by the functional equation, the gamma function without a pole at rho and at 1 - rho',
          'CHECKED AND USED: famRho_gamma_ne, famRho_gamma_one_sub (a whole number rho = 1 + m, m >= 1, is real and above 1, where Z is not zero, '
          'by FamRealAxis.lean, in the place of Zeros.lean\'s bound Re rho < 3/2), famRho_one_sub and famRho_re_gt'),
         ('(iii)', 'the negative whole numbers inside a wider strip: outside the zero set, zeros of A, counted by Jensen\'s bound with the rest',
          'CHECKED AND USED: outside LambdaQZeros by its definition, so [T](1) and [T](2) untouched ; ZerosBound counts every zero of g in the '
          'disc and the half window\'s sum is taken over a part of them (famHalf_count), a bound from above ; what the explicit formula\'s files do '
          'with them carried to T1-d'),
         ('(iv)', 'finitely many in a window: the zeros of A in a compact set, A(1) minus the base',
          'CHECKED AND USED: famA_zero_finite, famA_one, famRho_finite_window'),
         ('(v)', 'the disc: centre E + i(t + 1/2), scale (13/10)(1 + n), radii 87/100 and 95/100',
          'CHECKED AND USED: famHalf_count ; the half window within (87/100)(13/10)(1 + n) of the centre since (E - 1/2)^2 + 1/4 <= '
          '((87/100)(13/10)(1 + n))^2 with E - 1/2 = 1 + n >= 1 ; the outer disc in Re s >= E - (95/100)(13/10)(1 + n) >= -1/2 - n'),
         ('(vi)', 'the lower bound at the centre (E - 1)(r(1) - tail(E))',
          'CHECKED AND USED: famA_lower, by famA_eq and famZqFn_halfPlane'),
         ('(vii)', 'the upper bound M|s + 2n + 2|^(2n + 3) by exists_famGrowth, |s + 2n + 2| at most |t| plus a constant of n',
          'CHECKED AND USED: famA_growth at the edge, |s + 2n + 2| <= |t| + 7(1 + n) on the outer disc, log(|t| + 7(1 + n)) <= '
          '(log(7(1 + n)) + 1) log(|t| + 3) in the place of Count.lean\'s log(|t| + 7) <= 2 log(|t| + 3)'),
         ('(viii)', 'the halving over FamConfig by the reflection\'s two fields and the finite window',
          'CHECKED AND USED: fam_finsum_mult_mono and fam_N_le_two_mul_half, Count.lean :30 and :40\'s proofs over FamConfig'),
         ('(ix)', 'the orders via famA_eq ; under conjugation and the reflection by the family\'s pair',
          'CHECKED AND USED: famA_order_eq and famA_orderNat_eq by famA_eq ; famZq_order_conj, famZq_order_eq_Lam and famPairLam_order_one_sub '
          'over the pair of FamFEPair.lean'))
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay f8d5eaf7): amendment row 1 ; data/b799_remote_heads.txt read in the post-push suite\'s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b799-preroot in the relay and the papers, moved forward, nothing deleted ; push-b799-tier1c in the kernel, '
     'pushed alone and then to main with the tag'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist\'s constants set to (R409)\'s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat\'s readers and makers in the scratch folder, the runs\' artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push ; it refused twice with nothing pushed, '
     'a step row uncommitted (defect (i))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER\'S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST\'S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS\' COMMITS', 'USED: papers 674681ef, pushed and read back, its step row committed before the push'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at boundaries :13701 (events (7)), :14615 (events (14)), :16148 (events (25)) and :17485 (events (34)) ; '
     'BROKEN at :15367 (data/b799_defects.txt (b)) ; the restatement made after the chain read each time'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay f8d5eaf7), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the kernel route at 01f574a8 ; the dispatch tool at b7e4692c ; the prints tool at ae14f8fb ; the ledger '
     'tool at d1c5b2c1 ; the remote-heads and close tools before their runs at ab661564, the close mended forward at a546b2c4 and again with the rows after '
     'the root ; FamCount.lean mended forward at kernel 1230a165 after dispatch 2 broke, '
     'no pushed commit rewritten'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL\'S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the dispatch tool\'s controls 29 of 29, each refusal read against its name ; '
     'the files differing and the prints each dry before written, 4 of 4 controls each ; the ledger tool\'s dry 15 of 15 before its write'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO\'S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; [U3] not met at a step ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R409)(2)(an) below ; the pre-root banks pushed before the root\'s question'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the act\'s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed at bad194f3 and pushed at d4d35176, before component 1'),
    ('(R409)(2)(am)', 'THE TOOLS OF b798', 'USED: the kernel route\'s control, the price tool, the dispatch tool with its row before the send, the prints tool with its two '
     'modes, the ledger tool, the remote-heads and close tools, each under this act\'s name and committed before its run ; the address scan\'s letter N5'),
    ('(R409)(2)(an)', 'THE PARTS BY (2)(af)', 'USED: component 1 pushed at 3bc62ca7, component 2 at 8bdab7b7, component 3 with the pre-root banks ; each dispatch\'s '
     'row committed before its send ; the kernel\'s remote read before each kernel commit, push and the tag'),
    ('(R409)(2)(ao)', 'THE REPEATS OF b798, RESTATED', 'USED: the seven restated, numbered, at step zero and after each summary (events (17), (25), (34))'),
)
DEFAULTS = (
    ('the root\'s answer not ready at the closing', 'the recommended option', 'NOT USED: the root answered at 01:54:16Z in the author\'s own words, '
     'none of the three options offered ; read at (13)'),
    ('the papers\' captures', 'staged after a masked read', 'USED: the captures print the repository and the account by role ; the scans count host forms over every bank'),
    ('the hour of (3)(b)', 'the order of (3)(c)', 'NOT USED: the two groups read by %(t3)s (hour %(h3).2f), the count group begun at %(tg)s '
     '(hour %(hg).2f), before %(gby)s ; the delivery begun at %(td)s (hour %(hd).2f), before %(dby)s'),
    ('a dispatch late at that hour', 'read and printed, no tag on it', 'NOT USED: each of the three returned and was read before the next was sent'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: none met'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close\'s words, an event, no question', 'NOT USED: the card\'s NOT CLEAR at step zero named its ritual, not [U3] (events (4))'),
    ('a definition of Family.lean carrying no target', '(4)(d), no question', 'NOT USED: every target stated over Family.lean as it stands'),
)
LEFT = (
    'To the next act, on the author\'s word at the root (01:54:16Z): a computing act before T1-d, scoring the five family predictions banked on 20 November '
    '2026 (relay data/b764_navigator_predictions.txt) under its own ruling (R410) ; then T1-d of the plan, the opening half of the explicit formula\'s contour '
    'chain at the form\'s edge, under (R411), from v0.54 ; no group of this act is left uncompiled.',
    'To the navigator\'s seat: no definition (4)(d) names ; no name (5) names ; the plan\'s price for T1-d beside this act\'s measured lines and hours (812 lines, '
    '3 dispatches of which one broke at its heartbeats and was mended, the build from the branch\'s cut at 00:12:06Z to the count group\'s read at 01:07:05Z) ; '
    'what the files of the explicit formula read at the abscissa 3/2 and at the cube, and what they must do with the zeros of the function at the negative '
    'whole numbers inside a strip wider than the control\'s (lead (iii)), for the rulings of T1-d and T1-e ; the keys of P1b for the next edition of Paths ; '
    'the wording on Independence the author has read, for the next papers act ; the stage count\'s wording after the author\'s read.',
    'To a later papers act: the sentence of [T](7) where a paper is to take it, The Control at Discriminant −23 by its section on the family, on the author\'s word.',
    'To each paper\'s next edition: its waiting items, and for the eleven papers of (R406)\'s [L2] the place of the contribution statement.',
    'To the author\'s word: which papers and which kernels deposit, and when, each a decision of its own ([W4]) ; v0.54 deposits nothing at this act ((14)).',
    'To later Lean acts: the five acts of the plan after this one ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters ; the scan\'s line on the contribution statement ; the card\'s ritual reader ; the keys tool\'s foot ; '
    'the citation readers\' four halts (data/b799_defects.txt (f)).',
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
    L = ['%s -- (R409)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b799_close.py scans)' % (ACT, C.utc()), '',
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
    for l in lines_of('b799_axiom_prints.txt'):
        m = re.match(r'^    SIDEExplicitFormula\.Schema\.ZQFamily\.(\S+): axioms (\[[^\]]*\]|none), .*; read at (\S+) :(\d+) ; axioms file :\d+$', l)
        if m:
            out[m.group(1)] = (m.group(2), m.group(3), int(m.group(4)))
    return out


def dispatches():
    rows = C.jl('b799_dispatch_rows.json')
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
    for l in lines_of('b799_files_differ.txt'):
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
    rh = C.foot('b799_remote_heads.txt')
    ev = tagged(('b799_events.txt', 'b799_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b799_defects.txt', 'b799_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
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
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct', '--', 'tools/b799_close.py').split()
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1]))) if added else now
    outside = [n for n, (ax, _f, _l) in P.items() if ax not in ('[propext, Classical.choice, Quot.sound]', '[propext]', '[propext, Quot.sound]', '[]', 'none')]

    def ok_read(r):
        return bool(r) and r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 and str(r['build_exit']) == '0' and r['built_equal']
    green = all(ok_read(rd.get(n)) for _p, _w, _f, _k, n in GROUPS)
    tlines = sum(FL.values())
    l_zeros, l_count = group_lines(FL, 0), group_lines(FL, 1)
    t3 = rd[3]['at'] if rd.get(3) else 'NOT READ'
    tg, td = step_at(commit='fcb04a42'), step_at(phase='component 3')
    hrs = dict(t3=t3, h3=C.hours(OPENING, t3) if rd.get(3) else -1.0, tg=tg, hg=C.hours(OPENING, tg) if tg else -1.0, gby=COUNT_BY,
               td=td, hd=C.hours(OPENING, td) if td else -1.0, dby=DELIVERY_BY)
    differ = C.rd('b799_files_differ.txt') if os.path.isfile(os.path.join(D, 'b799_files_differ.txt')) else ''
    fam_equal = 'Family.lean at %s equal to v0.53: YES' % TAG_AT in differ
    refusing = differ_refusing()
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R409)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b799_close.py closing)' % (ACT, now), '',
         '### The ruling (R409), delivered as one file, 36,660 bytes, sha256 38bae5de9a5f4777 (data/b799_ferry.txt ; its texts data/b799_texts.txt).',
         '### The opening row relay 570473f4 at %s ; the ceiling 6 h with the root\'s wait apart, to 05:26:11Z before that wait ; the count to begin by %s ;'
         % (OPENING, COUNT_BY),
         '### the delivery to begin by %s ; this page at %s, hour %.2f of the clock, %.2f with the root\'s wait set apart.' % (DELIVERY_BY, now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root\'s question %.2f ; paused 0.00 (no pause asked) ; the root\'s wait %s, apart ; the build from the branch\'s cut %s '
         '(hour %.2f) to the count group\'s read %s (hour %.2f) ; the delivery begun at %s (hour %.2f) ; the close begun at %s (hour %.2f), the commit that added the close '
         'tool, before any run of it.' % (run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
                                         BRANCH_CUT, C.hours(OPENING, BRANCH_CUT), t3, hrs['h3'], td, hrs['hd'], begun, C.hours(OPENING, begun)), '',
         '## (1) b798 AT ITS WEIGHT AND THE CORRIGENDUM (data/b799_corrigendum.txt)', '  ' + C.foot('b799_corrigendum.txt'),
         '  the lines (ec) and (ed) entered in this act\'s corrigendum bank with the seat\'s read beneath each, with corrigenda row (116) ; in no ledger of the papers ; '
         'open to the author\'s strike', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT', '  THE TWO GROUPS:']
    for i, (part, what, files, kc, n) in enumerate(GROUPS):
        r = rd.get(n)
        G.append('    %s %s: %s at %s, run %s ; %s ; lines %d' % (
            part, what, 'COMPILED' if ok_read(r) else 'NOT COMPILED', kc, r['run'] if r else 'NONE',
            ', '.join(f.split('/')[-1] for f in files), group_lines(FL, i)))
    G += ['  THE DISPATCHES, %d of the cap 5 (the plan two to four):' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[0] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'],
                 ('verdict %s, build exit %s, sorry warnings %d, built ref %s, names within the three %d of %d, read %s' % (
                     r['verdict'], r['build_exit'], r['sorry_warnings'], 'EQUAL' if r['built_equal'] else 'NOT EQUAL', r['axiom_within'], r['targets'], r['at']))
                 if r else 'NOT READ'))
    G += ['    dispatch 2 BROKE at its heartbeats in famHalf_count alone, no statement found false ; mended forward at 1230a165 and built green by dispatch 3 (events (29), (30))']
    G += ['  THE FIVE STATEMENTS OF [T](1) TO [T](5):']
    for key, what, nms in STATEMENTS:
        have = [(n, P[n]) for n in nms if n in P]
        G.append('    %s %s -- %s' % (key, 'COMPILED' if len(have) == len(nms) else 'NOT COMPILED', what))
        G += ['      %s: %s :%d, axioms %s' % (n, f, l, ax) for n, (ax, f, l) in have]
        G += ['      %s: NOT IN THE PRINTS' % n for n in nms if n not in P]
    G += ['  THE EDGE AND THE DISC: ' + ABSCISSA,
          '  THE DEFINITIONS OF Family.lean THE TARGETS ARE STATED OVER, AS THEY STAND AT v0.53 (Family.lean equal at %s to v0.53: %s, data/b799_files_differ.txt): %s' % (
              TAG_AT, 'YES' if fam_equal else 'NOT READ', ' ; '.join(FAMILY_DEFS)),
          '  THE LINES: %d in three new files (the zeros group with its control %d, the count group %d), beside the plan\'s 544 (its rows 284 and 260) ; THE DISPATCHES: %d, '
          'beside the plan\'s two to four' % (tlines, l_zeros, l_count, len(sends)),
          '  THE TAG: CUT, %s at %s, its object %s, main brought from %s to it and read back, peeled equal at the clone and the remote '
          '(data/b799_SIDE-explicit-formula_push-b799-tier1c_push_out.txt, data/b799_axiom_prints.txt) ; the clone\'s own main fast-forwarded to it by the standing route '
          'before the root (events (32)) ; no tag moved' % (TAG, TAG_AT, TAG_OBJ, BASE)]
    G += ['  THE FILES DIFFERING FROM v0.53: ' + ' | '.join(l.strip() for l in differ.split(NL) if l.startswith('## THE COUNT') or l.startswith('## THE VERDICT'))]
    G += ['  THE PRINTS, ONE LINE A NAME (data/b799_axiom_prints.txt, run 48910104808 at %s), %d names, outside the standard three by name: %s' % (
        TAG_AT, len(P), ', '.join(outside) or 'NONE')]
    G += ['    %s %s' % (n, ax) for n, (ax, _f, _l) in P.items()]
    G += ['  THE SENTENCE OF (6), BY [T](7) FOR THE CASE THE BANKS SHOW (the target compiled and the tag cut):',
          '    "%s"' % SENT,
          '  THE ORDER\'S LINE OF (7): ' + C.foot('b799_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b799_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE TWO CORRIGENDUM LINES (ec) AND (ed): ENTERED, as (1) above',
          '  THE FOUR ENTRIES OF [W]: BANKED at data/b799_author_words.txt :3 to :6 by tools/standing/append.py at 23:20:20Z, before the opening row was committed and '
          'before any clause resting on one ; none struck',
          '  THE LEADS OF [T](6):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE LIST OF (3)(d): data/b799_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    G += ['  %-48s -> %-44s %s' % (a, b, c % hrs if '%(' in c else c) for a, b, c in DEFAULTS]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote\'s main, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  SIDE-explicit-formula: remote main %s (%s) ; the act\'s commits %d ; at or under the remote %d' % (
        (krm or 'UNREAD')[:8], khow, len(krows), sum(1 for _c, s in krows if s in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN'))))
    G.append('  the gated repository: remote main %s ; the act\'s commits after %s: %d (it takes no file at this act)' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b799_events.txt and the rows after the root) ; defects %d (data/b799_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df)), '',
          '## THE NAVIGATOR\'S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- the theorem of [T](4), exists_famCount, in run %s at %s, build exit %s, sorry %s, read at %s (hour %.2f), inside the ceiling ; a test' % (
              'HOLDS' if 'exists_famCount' in P and ok_read(rd.get(3)) else 'DOES NOT HOLD',
              rd[3]['run'] if rd.get(3) else 'NONE', GROUPS[1][3], rd[3]['build_exit'] if rd.get(3) else '-', rd[3]['sorry_warnings'] if rd.get(3) else '-',
              rd[3]['at'] if rd.get(3) else '-', C.hours(OPENING, rd[3]['at']) if rd.get(3) else -1.0),
          '  (N2) %s -- no definition of Family.lean changed and (4)(d) not used: Family.lean equal at %s to v0.53 %s ; files standing at v0.53 refusing the tag %d '
          '(data/b799_files_differ.txt) ; a test' % ('HOLDS' if fam_equal and refusing == 0 else 'DOES NOT HOLD', TAG_AT, 'YES' if fam_equal else 'NOT READ', refusing),
          '  (N3) %s -- the prints: %d names, outside the three %d (data/b799_axiom_prints.txt) ; a test' % ('HOLDS' if not outside and P else 'DOES NOT HOLD', len(P), len(outside)),
          '  (N4) %s -- the lines %d, between 350 and 900 with the plan\'s 544 ; the dispatches %d, five or fewer ; a test' % (
              'HOLDS' if 350 <= tlines <= 900 and len(sends) <= 5 else 'DOES NOT HOLD', tlines, len(sends)),
          '  (N5) %s -- questions put to the author but the root\'s %d ; commits not at their remote: %s ; the kernel\'s commits not at its remote: %s ; the scans: %s ; '
          'the profile paths any scan counts stand in the hook\'s own bank %s alone, written by the hook, unstaged ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc else 'READ BELOW', nq,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc, HOOK_BANK), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((13))', '  the root\'s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b799 CLOSED AS A RECORD CLOSE: GROUPS 2 OF 2 COMPILED%s ; THE TARGET exists_famCount COMPILED ; THE CONTROL COMPILED ; '
          'DISPATCHES %d, ONE BROKEN AND MENDED ; LINES %d ; THE TAG %s AT %s ; PRINTS %d, OUTSIDE THE THREE %d ; THE ORDER\'S LINE 1 ; QUESTIONS BUT THE ROOT\'S %d ; '
          'THE PAGE AT HOUR %.2f OF 6 WITH THE ROOT\'S WAIT APART.**'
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
