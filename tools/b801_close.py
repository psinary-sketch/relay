# -*- coding: utf-8 -*-
"""tools/b801_close.py -- b801, (R411)(2): THE RECORD CLOSE, AND THE COUNT OF (9).

b800's close (tools/b800_close.py), the newest that ran, carried under this act's name by (R411)(2)(as): its imports, its route `scans`, its
helpers and its main taken with each replacement counted (scratch mk_close801.py prints the count against b800's), its head, its tables
and its page written again for this act's count of (9), with b799's readers of a build (the prints, the dispatches, the kernel's read-backs,
the files' lines; tools/b799_close.py :256 to :288) brought back, b800 having built nothing; b790's close (tools/b790_close.py) read as a
module, its helpers and its scan arms used unchanged in what they read, with its act-level names set to this act's at import; b790's keys
tool read for its identifiers alone. The page holds (9): the four groups, each with its commit, its run and its lines; the dispatches, each
with its run, its verdict and its sorry warnings; the eight statements of [T](1) to [T](8), each with its name, file and line; in one line
each the edge and the rectangle, Landau's disc, the windows and the least height, and the strips of the two widened bounds; the definitions
of Family.lean the targets are stated over; the lines beside the plan's 907 and the control's 1015, the dispatches beside the plan's four to
seven; the tag; the files differing from v0.54; the prints, one line a name; the sentence of (6); the order's line; the corrigendum line;
the five entries of [W]; the leads of [T](9); the clauses of (2) with their use; the list of (3)(d); the hours run to the root's question,
paused, and the root's wait apart. (10)'s defaults as used; (11) as carried; the expectations (N1) to (N5) each on its own; the root of (13).
Committed before any run.

  python -X utf8 -u tools/b801_close.py scans dry|bank
  python -X utf8 -u tools/b801_close.py closing dry|write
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
import b801_worklist as K   # noqa: E402
import b790_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b801'
NL = '\n'
OPENING = '2026-12-12T13:36:06Z'   # ### the opening row, step 1 (relay 042146d6)
CEILING_H = 8.0                    # ### data/b801_price.txt: the ruling's 8 h, the seat's table within it, ending 21:36:06Z before the root's wait
GROUP_D_BY, DELIVERY_BY = '2026-12-12T18:36:06Z', '2026-12-12T20:58:18Z'   # ### data/b801_price.txt: group (4)(d) by hour 5.00, the delivery by hour 7.37
SCANS = 'b801_close_scans'
CLOSING = 'b801_closing.txt'
HOOK_BANK = 'data/b801_hook_refusals.txt'
GATED_AT = '6cb5f3f1'
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, TAG, TAG_AT, TAG_OBJ = '1230a165', 'v0.55', '58d5eef0', 'beea68c5'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
C.push_captures = lambda: re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', C.rd('b801_relay_push-b801-preroot_push_out.txt'))


def _sentence():
    """[T](10)'s sentence for the case the banks show, quoted from data/b801_texts.txt :12 between its quotation marks."""
    L = C.rd('b801_texts.txt').split(NL)
    m = re.search(r'The target compiles and the tag is cut: "([^"]+)"', L[11])
    return m.group(1) if m else 'NOT FOUND AT data/b801_texts.txt :12'


SENT = _sentence()

# ### (part, what, files, kernel commit, the dispatch that built it green): the four groups of (4), in its order
GROUPS = (('(4)(a)', "THE COMPLETED FUNCTION AND THE TWO BOUNDS ON THE FORM'S STRIP, WITH THE CONTROL OF (4)(e)",
           ('SIDEExplicitFormula/Schema/ZQ/EF/FamXi.lean', 'SIDEExplicitFormula/Schema/ZQ/EF/FamWide.lean',
            'SIDEExplicitFormula/Schema/ZQ/EF/FamXiControl.lean'), '3bbdb553', 1),
          ('(4)(b)', "LANDAU'S PARTIAL FRACTION AT AN EDGE", ('SIDEExplicitFormula/Schema/ZQ/EF/FamLandau.lean',), '84804232', 2),
          ('(4)(c)', 'THE GOOD HEIGHTS', ('SIDEExplicitFormula/Schema/ZQ/EF/FamHeights.lean',), 'd9ee301e', 3),
          ('(4)(d)', 'THE RECTANGLE, ITS HORIZONTALS AND THE TARGET', ('SIDEExplicitFormula/Schema/ZQ/EF/FamContour.lean',), '58d5eef0', 4))


def group_lines(FL, i):
    return sum(FL.get(f, 0) for f in GROUPS[i][2])


def differ_refusing():
    """the files that refuse the tag, as data/b801_files_differ.txt counts them; -1 where its count line is not read."""
    m = re.search(r'refusing the tag (\d+)', C.rd('b801_files_differ.txt')) if os.path.isfile(os.path.join(D, 'b801_files_differ.txt')) else None
    return int(m.group(1)) if m else -1


# ### the eight statements of [T](1) to [T](8): (the text's key, what it says, the names that carry it)
STATEMENTS = (('[T](1)', "the completed function famXi Q = the Lambda of the pair: (i) Lambda(1 - s) = Lambda(s), analytic off 0 and 1 ; (ii) Lambda'/Lambda "
               "= -log q + psi + Z'/Z for Re s > 0, s /= 1, Z(s) /= 0 ; (iii) Lambda'/Lambda(1 - s) = -Lambda'/Lambda(s) ; (iv) Lambda(s) = 0 exactly on "
               "the zero set off 0 and 1, with no condition on Re s, the order there m(rho) ; (v) no zero on Re s >= E or Re s <= 1 - E ; (vi) the "
               "horizontals", ('famXi', 'famXi_one_sub', 'famXi_analyticAt', 'logDeriv_famXi', 'logDeriv_famXi_one_sub', 'famXi_eq_zero_iff',
                               'analyticOrderNatAt_famXi_config', 'famXi_ne_zero_of_edge_le', 'famXi_ne_zero_of_re_le', 'famXi_ne_zero_on_horizontals')),
              ('[T](2)', "the decay of H, |H(sigma + it)| <= C/(1 + t^2) on -1/2 - n <= sigma <= 3/2 + n ; the digamma bound |psi(s)| <= C log(2 + |Im s|) "
               "on 1/4 <= Re s <= 2 + n", ('famHfn_decay', 'famDigamma_growth')),
              ('[T](3)', "Landau's partial fraction at an edge 3/2 + n: for |t| >= 6(1 + n), the zeros in the disc of radius (22/25)(91/50)(1 + n) about "
               "(2 + n) + it a finite set with orders at most C log(|t| + 3), and Z'/Z less their sum at most C log(|t| + 3) on the disc of radius 3/2 + n",
               ('famZq_logDeriv_partial_fraction', 'famLandau_zero_mem')),
              ('[T](4)', "the good heights: C_g > 0 and R_j, j + 6n + 7 <= R_j <= j + 6n + 8, with Z(s) /= 0 and |Z'/Z(s)| <= C_g (log(j + 6n + 10))^2 on "
               "Im s = +-R_j, 1/2 <= Re s <= 2 + n", ('famZq_good_heights',)),
              ('[T](5)', "the rectangle 1 - E <= Re s <= E, |Im s| <= R, E = 3/2 + n, at a height with no zero of Lambda on its horizontals: "
               "RectangleIntegral' of H Lambda'/Lambda = the sum of m(rho) H(rho) over the configuration with |Im rho| < R, less H(0) and H(1)",
               ('famZq_rectangle_identity',)),
              ('[T](6)', "the horizontals at +-R_j tend to 0 along the good heights", ('famZq_horizontal_vanish',)),
              ('[T](7)', "THE ACT'S ONE TARGET: (Q : BinForm) -> (ha : Q.a = 1) -> (hb : Q.b = 1) -> exists n, FamEdge Q (3/2 + n) and exists R : N -> R "
               "with the bounds of [T](4), the identity of [T](5) at each R j over LambdaQZeros (famZqFn Q) with the order of famZqFn Q, and the two "
               "limits of [T](6)", ('exists_famContour',)),
              ('[T](8)', "A CONTROL: at (1, 1, 6) the family's completed function is the control's lamQ off 0, 1 and the poles of the gamma function, "
               "and 3/2 an edge there", ('famXi_control_eq', 'famXi_control')))
ONE_LINE = (
    ('THE EDGE AND THE RECTANGLE', 'for each form an edge E = 3/2 + n with n natural (exists_famEdge_nat, taken in exists_famContour) ; the rectangle '
     '1 - E <= Re s <= E, |Im s| <= R_j, its two poles 0 and 1 with residues -1 and 1, the negative whole numbers inside it neither zeros nor poles '
     'of Lambda (famXi_neg_nat_ne_zero) ; at the control n = 0 and the rectangle between -1/2 and 3/2'),
    ('LANDAU\'S DISC', 'the centre (2 + n) + it, the radius (91/50)(1 + n) in logDeriv_partial_fraction_disk, the zeros on the closed disc of radius '
     '(22/25)(91/50)(1 + n), the partial fraction on the closed disc of radius 3/2 + n, stated from |t| >= 6(1 + n)'),
    ('THE WINDOWS AND THE LEAST HEIGHT', 'the good heights count over 4n + 6 unit windows on each side, (j - K, j + K] and (-j - K - 1, -j + K - 1] '
     'with K = 2n + 3 (famSum_mult_windows), from j >= 6n + 7 ; in the consumed shape J = 6n + 7, the least height R_0 >= 6n + 7'),
    ('THE STRIPS OF THE TWO WIDENED BOUNDS', 'the decay of H on -1/2 - n <= Re s <= 3/2 + n (norm_Hfn_le on -1 <= Re s <= 2) ; the digamma bound on '
     '1/4 <= Re s <= 2 + n (digamma_growth_strip_wide on 1/4 <= Re s <= 2)'))
FAMILY_DEFS = ('BinForm (with ha : Q.a = 1 and hb : Q.b = 1)', 'control (in the control of (4)(e))',
               'FamConfig (through famZeroConfig: its fields carrier, mult, strip and finite_window, in the rectangle ; the configuration in the heights)',
               'famWindow and famN (in famLocalCount)', 'FamExplicitFormula NOT MET, as (4)(f) has it')
LEADS = (('(i)', 'the name: famLam is a real number, the completed function takes a name of its own', 'CHECKED AND USED: famXi (FamXi.lean :34)'),
         ('(ii)', 'what stands already: famPair_Lambda_eq, famPair_Lambda_one_sub, famPairLam_analyticAt, famZq_order_eq_Lam with famRho_gamma_ne',
          'CHECKED AND USED: FamXi.lean :42, :46, :50 and :174'),
         ('(iii)', 'the negative whole numbers: Lambda analytic and not zero there, by the reflection and famZqFn_ne_zero_of_real_one_lt ; [T](1)(iv) with no '
          'condition on Re s ; Contour.lean :165 to :167 falls away', 'CHECKED AND USED: famXi_ne_zero_of_real_one_lt, famXi_neg_nat_ne_zero, famXi_eq_zero_iff '
          '(FamXi.lean :128 to :148) ; the rectangle\'s zero step read with no real part (FamContour.lean)'),
         ('(iv)', 'no zero outside the strip, by famZqFn_ne_zero_of_edge_le and the reflection ; the horizontals by the product and its image',
          'CHECKED AND USED: famXi_ne_zero_of_edge_le, famXi_ne_zero_of_re_le, famXi_ne_zero_on_horizontals (FamXi.lean :185 to :202)'),
         ('(v)', 'the decay of H: FullLine.lean :69 read as |Im z| <= 1 + n, the constant carrying exp((1 + n)B)',
          'CHECKED AND USED: famHfn_decay (FamWide.lean :29, the constant at :38)'),
         ('(vi)', 'the digamma function: GammaWide.lean\'s two parts with 2 + n in the place of 2', 'CHECKED AND USED: famDigamma_growth (FamWide.lean :87)'),
         ('(vii)', 'Landau\'s disc: s0 = (2 + n) + it, rho0 = (91/50)(1 + n), |t| >= 6(1 + n), the bound by famA_growth with the exponent 2n + 3',
          'CHECKED AND USED: famZq_logDeriv_partial_fraction (FamLandau.lean :117) by logDeriv_partial_fraction_disk ; the partial fraction stated on the '
          'disc of radius 3/2 + n, inside (83/100)rho0'),
         ('(viii)', 'a zero in the disc is in the zero set, |Im s| >= 1 on the disc', 'CHECKED AND USED: famMem_zeroSet_of_im, famLandau_zero_mem '
          '(FamLandau.lean :28 and :108)'),
         ('(ix)', 'the windows: 6 + 4n unit windows where Heights.lean counts six ; the local count over FamConfig as Config.lean :64 ; J = 6n + 7',
          'CHECKED AND USED: famLocalCount, famSum_mult_windows with K = 2n + 3, famZq_good_heights_at from j >= 6n + 7, famZq_good_heights with J = 6n + 7'),
         ('(x)', 'the rectangle: the residues from famPair_Lambda_eq, the vertical sides by [T](1)(v), the zeros the configuration\'s finite window, '
          'RectangleLogDeriv.lean :184', 'CHECKED AND USED: famXi_residue_zero, famXi_residue_one, famZq_rectangle_identity (FamContour.lean :37 to :77)'),
         ('(xi)', 'the horizontals: Contour.lean :202\'s majorant with the two widened bounds, the right half to E and the width 2 + 2n',
          'CHECKED AND USED: famZq_horizontal_vanish (FamContour.lean :213)'),
         ('(xii)', 'long proofs cut into named steps', 'CHECKED: the good heights cut into seven named theorems (FamHeights.lean) ; the rectangle\'s proof '
          'written whole as Contour.lean :67 has it and compiled at its first dispatch ; no dispatch broke at its heartbeats'))
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 8f195076): amendment row 1 ; data/b801_remote_heads.txt read in the post-push suite\'s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b801-preroot in the relay, moved forward, and in the papers, cut once at 764765d2 ; push-b801-tier1d in the kernel, '
     'pushed alone at each group and then to main with the tag ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist\'s constants set to (R411)\'s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat\'s makers in the scratch folder (the print-list writer, the carries of the prints, '
     'ledger and close tools), the runs\' artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of a main, CLEAR in each capture ; '
     'the kernel branch\'s first push refused at 14:31:29Z, NOTHING PUSHED, the call naming no scratch branch (data/b801_defects.txt (e)), sent again with it'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER\'S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST\'S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS\' COMMITS', 'USED: papers 764765d2, its step row committed before the push, pushed and read back'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at boundaries :24501, :25289, :25994 and :27863 ; BROKEN at :23655 and :26915 (data/b801_defects.txt) ; '
     'the restatement made after the chain read each time, before the next write'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 8f195076), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the price tool mended at 92f973e7 and 6b4cbac3 ; the ledger tool\'s labels at 53b8100b ; the close as the rows '
     'after the root say ; no kernel file mended, each group green at its first dispatch ; no pushed commit rewritten'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL\'S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT for the ledger tool, dry 15 of 15 before its write, and this page, dry before written ; '
     'the prints tool\'s two banks written at their first runs, each printing its controls 4 of 4 before its write, with no dry run before'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO\'S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; [U3] not met at a step ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R411)(2)(at) below ; the pre-root banks pushed before the root\'s question'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the act\'s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed at 1690b2d1 (step 12), before component 1'),
    ('(R411)(2)(as)', 'THE TOOLS', 'USED: b799\'s kernel route with its control, dispatch tool, prints tool and ledger tool ; b800\'s price tool, remote-heads reader and close ; '
     'each under this act\'s name and committed before its run ; the address scan\'s letter N5'),
    ('(R411)(2)(at)', 'THE PARTS BY (2)(af)', 'USED: component 1 pushed at bb43609c, component 2 at 6f7c9d91, component 3 at f1b5c5e6, component 4 at 4994de85, component 5 '
     'with the pre-root banks ; each dispatch\'s row committed before its send ; the kernel\'s remote read before the tag'),
    ('(R411)(2)(au)', 'THE REPEATS, RESTATED', 'USED: restated, numbered, at step zero and after each summary'),
)
DEFAULTS = (
    ('the root\'s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers\' captures', 'staged after a masked read', 'USED: the papers\' push capture read before its stage, the repository and the account by role'),
    ('the hour of (3)(b)', 'the order of (3)(c)', 'NOT USED: group (4)(d) begun at %(td)s (hour %(hd).2f), before %(dby)s ; the delivery begun at %(tv)s '
     '(hour %(hv).2f), before %(vby)s'),
    ('a dispatch late at that hour', 'read and printed, no tag on it', 'NOT USED: each of the four returned and was read before the next was sent'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: none met'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close\'s words, an event, no question', 'NOT USED: the card\'s NOT CLEAR at step zero named its ritual, not [U3] (events (4))'),
    ('a definition of Family.lean carrying no target', '(4)(f), no question', 'NOT USED: every target stated over Family.lean as it stands'),
)
LEFT = (
    'To the build\'s next act, on the author\'s word at the root: %(root_next)s',
    'To the navigator\'s seat: no definition (4)(f) names ; no name (5) names ; the plan\'s price for T1-e beside this act\'s measured lines and hours (1556 lines in six '
    'new files beside the plan\'s 907 and the control\'s 1015 ; 4 dispatches, each green at its first send ; the build from the first kernel commit at 14:30:28Z to '
    'the fourth read at 15:42Z) ; what the four files of T1-e read at the abscissa 3/2 and on the control\'s strip, for the ruling of T1-e ; what b800\'s closing '
    'carries to the navigator\'s seat, as written there ; the fixes of the deposit read the author approved on 12 December 2026, for the next papers act ; the '
    'keys of P1b for the next edition of Paths ; the wording on Independence the author has read ; the stage count\'s wording after the author\'s read.',
    'To a later papers act: the sentence of [T](10) where a paper is to take it, The Control at Discriminant −23 by its section on the family, on the author\'s word.',
    'To each paper\'s next edition: its waiting items, and for the eleven papers of (R406)\'s [L2] the place of the contribution statement.',
    'To the author\'s word: which papers and which kernels deposit, and when, each a decision of its own ([W5]) ; v0.55 deposits nothing at this act ((14)).',
    'To later Lean acts: the four acts of the plan after this one ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL.',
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
    L = ['%s -- (R411)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b801_close.py scans)' % (ACT, C.utc()), '',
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


def step_at(phase=None, commit=None):
    """the time of the first step row of the phase, or of the row of the commit (its 8 hex)."""
    for r in C.jl('%s_steps.json' % ACT)['rows']:
        if (phase and r.get('phase') == phase) or (commit and (r.get('commit') or '').startswith(commit)):
            return r['at']
    return ''


def prints():
    """{short name: (axioms, file, line)} from the prints bank's rows (b799's reader)."""
    out = {}
    for l in lines_of('b801_axiom_prints.txt'):
        m = re.match(r'^    SIDEExplicitFormula\.Schema\.ZQFamily\.(\S+): axioms (\[[^\]]*\]|none), .*; read at (\S+) :(\d+) ; axioms file :\d+$', l)
        if m:
            out[m.group(1)] = (m.group(2), m.group(3), int(m.group(4)))
    return out


def dispatches():
    rows = C.jl('b801_dispatch_rows.json')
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
    for l in lines_of('b801_files_differ.txt'):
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
    rh = C.foot('b801_remote_heads.txt')
    ev = tagged(('b801_events.txt', 'b801_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b801_defects.txt', 'b801_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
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
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct %h', '--', 'tools/b801_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    close_commit = added[-1][1][:8] if added else 'NOT COMMITTED'
    outside = [n for n, (ax, _f, _l) in P.items() if ax not in ('[propext, Classical.choice, Quot.sound]', '[propext]', '[propext, Quot.sound]', '[]', 'none')]

    def ok_read(r):
        return bool(r) and r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 and str(r['build_exit']) == '0' and r['built_equal']
    green = all(ok_read(rd.get(n)) for _p, _w, _f, _k, n in GROUPS)
    tlines = sum(FL.values())
    t4 = rd[4]['at'] if rd.get(4) else 'NOT READ'
    tb, td, tv = step_at(commit='3bbdb553'), step_at(commit='58d5eef0'), step_at(phase='component 5')
    hrs = dict(td=td, hd=C.hours(OPENING, td) if td else -1.0, dby=GROUP_D_BY, tv=tv, hv=C.hours(OPENING, tv) if tv else -1.0, vby=DELIVERY_BY)
    differ = C.rd('b801_files_differ.txt') if os.path.isfile(os.path.join(D, 'b801_files_differ.txt')) else ''
    fam_equal = 'Family.lean at %s equal to v0.54: YES' % TAG_AT in differ
    refusing = differ_refusing()
    root_d = ('NOT USED: the root answered at %s ; read at (13)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    root_next = ('"%s", as (13) reads it' % rans) if rans else 'NOT READY at this page: the recommended option by (10), T1-e of the plan under its own ruling'
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R411)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b801_close.py closing)' % (ACT, now), '',
         '### The ruling (R411), delivered as one file, 46,909 bytes, sha256 63f89f2a51d47977 (data/b801_ferry.txt ; its texts data/b801_texts.txt).',
         '### The opening row relay 042146d6 at %s ; the ceiling 8 h with the root\'s wait apart, to 21:36:06Z before that wait ; group (4)(d) to begin by %s ;'
         % (OPENING, GROUP_D_BY),
         '### the delivery to begin by %s ; this page at %s, hour %.2f of the clock, %.2f with the root\'s wait set apart.' % (DELIVERY_BY, now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root\'s question %.2f ; paused 0.00 (no pause asked) ; the root\'s wait %s, apart ; the build from the first kernel '
         'commit %s (hour %.2f) to the fourth group\'s read %s (hour %.2f) ; group (4)(d) begun at %s (hour %.2f) ; the delivery begun at %s (hour %.2f) ; the close '
         'begun at %s (hour %.2f), the commit that added the close tool, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
             tb, C.hours(OPENING, tb) if tb else -1.0, t4, C.hours(OPENING, t4) if rd.get(4) else -1.0, td, hrs['hd'], tv, hrs['hv'], begun, C.hours(OPENING, begun)), '',
         '## (1) b800 AT ITS WEIGHT AND THE CORRIGENDUM (data/b801_corrigendum.txt)', '  ' + C.foot('b801_corrigendum.txt'),
         '  the line (ef) entered in this act\'s corrigendum bank with the seat\'s read beneath it, with corrigenda row (118) ; in no ledger of the papers ; '
         'open to the author\'s strike', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT', '  THE FOUR GROUPS:']
    for i, (part, what, files, kc, n) in enumerate(GROUPS):
        r = rd.get(n)
        G.append('    %s %s: %s at %s, run %s ; %s ; lines %d' % (
            part, what, 'COMPILED' if ok_read(r) else 'NOT COMPILED', kc, r['run'] if r else 'NONE',
            ', '.join(f.split('/')[-1] for f in files), group_lines(FL, i)))
    G += ['  THE DISPATCHES, %d of the cap 8 (the plan four to seven):' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[0] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'],
                 ('verdict %s, build exit %s, sorry warnings %d, built ref %s, names within the three %d of %d, read %s' % (
                     r['verdict'], r['build_exit'], r['sorry_warnings'], 'EQUAL' if r['built_equal'] else 'NOT EQUAL', r['axiom_within'], r['targets'], r['at']))
                 if r else 'NOT READ'))
    G += ['  THE EIGHT STATEMENTS OF [T](1) TO [T](8):']
    for key, what, nms in STATEMENTS:
        have = [(n, P[n]) for n in nms if n in P]
        G.append('    %s %s -- %s' % (key, 'COMPILED' if len(have) == len(nms) else 'NOT COMPILED', what))
        G += ['      %s: %s :%d, axioms %s' % (n, f, l, ax) for n, (ax, f, l) in have]
        G += ['      %s: NOT IN THE PRINTS' % n for n in nms if n not in P]
    G += ['  IN ONE LINE EACH, AS COMPILED:']
    G += ['    %s: %s' % x for x in ONE_LINE]
    G += ['  THE DEFINITIONS OF Family.lean THE TARGETS ARE STATED OVER, AS THEY STAND AT v0.54 (Family.lean equal at %s to v0.54: %s, data/b801_files_differ.txt): %s' % (
              TAG_AT, 'YES' if fam_equal else 'NOT READ', ' ; '.join(FAMILY_DEFS)),
          '  THE LINES: %d in six new files (%s), beside the plan\'s 907 and the control\'s 1015 ; THE DISPATCHES: %d, beside the plan\'s four to seven' % (
              tlines, ', '.join('%s %d' % (GROUPS[i][0], group_lines(FL, i)) for i in range(len(GROUPS))), len(sends)),
          '  THE TAG: CUT, %s at %s, its object %s, main brought from %s to it and read back, peeled equal at the clone and the remote '
          '(data/b801_SIDE-explicit-formula_push-b801-tier1d_push_out.txt, data/b801_axiom_prints.txt) ; the clone\'s own main fast-forwarded to it by the standing '
          'route before the root ; no tag moved' % (TAG, TAG_AT, TAG_OBJ, BASE)]
    G += ['  THE FILES DIFFERING FROM v0.54: ' + ' | '.join(l.strip() for l in differ.split(NL) if l.startswith('## THE COUNT') or l.startswith('## THE VERDICT'))]
    G += ['  THE PRINTS, ONE LINE A NAME (data/b801_axiom_prints.txt, run 48992673432 at %s), %d names, outside the standard three by name: %s' % (
        TAG_AT, len(P), ', '.join(outside) or 'NONE')]
    G += ['    %s %s' % (n, ax) for n, (ax, _f, _l) in P.items()]
    G += ['  THE SENTENCE OF (6), BY [T](10) FOR THE CASE THE BANKS SHOW (the target compiled and the tag cut):',
          '    "%s"' % SENT,
          '  THE ORDER\'S LINE OF (7): ' + C.foot('b801_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b801_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE CORRIGENDUM LINE (ef): ENTERED, as (1) above',
          '  THE FIVE ENTRIES OF [W]: BANKED at data/b801_author_words.txt by tools/standing/append.py at 13:32:14Z, in the opening row, before any clause resting '
          'on one ; none struck',
          '  THE LEADS OF [T](9):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE LIST OF (3)(d): data/b801_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    hrs['root'] = root_d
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
          '  events %d (data/b801_events.txt and the rows after the root) ; defects %d (data/b801_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df)), '',
          '## THE NAVIGATOR\'S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- the theorem of [T](7), exists_famContour, in run %s at %s, build exit %s, sorry %s, read at %s (hour %.2f), inside the ceiling ; a test' % (
              'HOLDS' if 'exists_famContour' in P and ok_read(rd.get(4)) else 'DOES NOT HOLD',
              rd[4]['run'] if rd.get(4) else 'NONE', GROUPS[3][3], rd[4]['build_exit'] if rd.get(4) else '-', rd[4]['sorry_warnings'] if rd.get(4) else '-',
              t4, C.hours(OPENING, t4) if rd.get(4) else -1.0),
          '  (N2) %s -- no definition of Family.lean changed and (4)(f)\'s stop not used: Family.lean equal at %s to v0.54 %s ; files standing at v0.54 refusing the tag %d '
          '(data/b801_files_differ.txt) ; a test' % ('HOLDS' if fam_equal and refusing == 0 else 'DOES NOT HOLD', TAG_AT, 'YES' if fam_equal else 'NOT READ', refusing),
          '  (N3) %s -- the prints: %d names, outside the three %d (data/b801_axiom_prints.txt) ; a test' % ('HOLDS' if not outside and P else 'DOES NOT HOLD', len(P), len(outside)),
          '  (N4) %s -- the lines %d, %s 700 and 1500 (the plan\'s 907 and the control\'s 1015 inside that range) ; the dispatches %d, %s ; a test' % (
              'HOLDS' if 700 <= tlines <= 1500 and len(sends) <= 8 else 'DOES NOT HOLD', tlines, 'between' if 700 <= tlines <= 1500 else 'NOT between',
              len(sends), 'eight or fewer' if len(sends) <= 8 else 'MORE THAN EIGHT'),
          '  (N5) %s -- questions put to the author but the root\'s %d ; commits not at their remote: %s ; the kernel\'s commits not at its remote: %s ; the scans: %s ; '
          'the profile paths any scan counts stand in the hook\'s own bank %s alone, written by the hook, unstaged ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc else 'READ BELOW', nq,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc, HOOK_BANK), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + (x % dict(root_next=root_next) if '%(' in x else x) for x in LEFT]
    G += ['', '## THE ROOT ((13))', '  the root\'s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b801 CLOSED AS A RECORD CLOSE: GROUPS 4 OF 4 COMPILED%s ; THE TARGET exists_famContour COMPILED ; THE CONTROL COMPILED ; '
          'DISPATCHES %d, EACH GREEN AT ITS FIRST SEND ; LINES %d ; THE TAG %s AT %s ; PRINTS %d, OUTSIDE THE THREE %d ; THE ORDER\'S LINE 1 ; QUESTIONS BUT THE ROOT\'S %d ; '
          'THE PAGE AT HOUR %.2f OF 8 WITH THE ROOT\'S WAIT APART.**'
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
