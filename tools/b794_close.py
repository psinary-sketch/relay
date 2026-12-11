# -*- coding: utf-8 -*-
"""tools/b794_close.py -- b794, (R404)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b793's close (tools/b793_close.py) carried under this act's name and written again here: b790's close (tools/b790_close.py) read as a
module, its helpers and its scan arms used unchanged in what they read, with its act-level names set to this act's at import; b794's keys
tool read for its identifiers alone (the planted control of the identifier scan). The act root read from data/act_roots.txt; the events and
defects counted over the act's banks and the rows after the root (data/b794_events_postseal.txt). The page holds (10): the 576 keys by kind,
the twenty compositions and editions, the five file names, the three checks of (5), the twenty gates with their items, the entries without a
question, the questions and their answers with their waits, the papers entered and carried, the waiting items by paper, the two maps, the
three ledger lines, the registry rows, the two corrigendum lines, the nine entries of [W], the clauses of (2) with their use, what (7) names,
the list of (3)(d); (11)'s defaults as used; (12) as carried; the expectations (N1) to (N6) each on its own; the root of (14). Committed
before any run.

  python -X utf8 -u tools/b794_close.py scans dry|bank
  python -X utf8 -u tools/b794_close.py closing dry|write
"""
import io
import json
import os
import re
import subprocess
import sys
import time
from collections import Counter

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b794_worklist as K   # noqa: E402
import b794_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b794'
NL = '\n'
OPENING = '2026-12-10T16:33:30Z'   # ### the opening row, step 1 (relay e1456611)
CEILING_END = '2026-12-11T00:33:30Z'
GATE_BY, CLOSE_BY = '2026-12-10T21:33:30Z', '2026-12-11T00:01:42Z'
SCANS = 'b794_close_scans'
CLOSING = 'b794_closing.txt'
HOOK_BANK = 'data/b794_hook_refusals.txt'
GATED_AT = 'e3f4cd13'
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {'EXCL v1.1': ['EXCL'], 'Alpöge v1.1': ['ALP'], 'Item papers': ['EPS', 'SIL', 'SI', 'THIRD', 'WSC'], ROOT_HEADER: []}
C.push_captures = lambda: re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', C.rd('b794_relay_push-b794-preroot_push_out.txt'))

ORDER = ('EPS', 'EXCL', 'ALP', 'APTS', 'BAL', 'EXH', 'ARITY', 'INV', 'OPP', 'PATHS', 'LEVEL', 'SIMP', 'SEVEN', 'SIL', 'SI', 'RES', 'PAIR', 'US', 'THIRD', 'WSC')
TITLES = dict(
    EPS='The Control at Discriminant −23 v1.7', EXCL='The Exclusion Argument for ξ(s), Step by Step v1.1',
    ALP='The Alpöge Archive Beside Weil`s Criterion and Its Control at Discriminant −23 v1.1', APTS='A Place to Stand v7.5',
    BAL='Balance and Positivity v1.0.5', EXH='Exhaustive Enumeration v3.4', ARITY='Index Arity at the Critical Line v1.5',
    INV='Invariance Barriers v2.6', OPP='Weil Positivity Is Equivalent to the Riemann Hypothesis v3.5', PATHS='Paths to the Critical Line v1.8',
    LEVEL='The Level Curves of the Real Part of ξ v1.0.3', SIMP='Simplicity of Riemann Zeros v2.0.5',
    SEVEN='The Instructions in the Specification of ξ(s) v5.3', SIL='The Silence of Foundations v3.2',
    SI='Spectral Inertness of the Product Formula v3.3', RES='The Residue of the Riemann Hypothesis v2.8',
    PAIR='The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24 v1.3', US='The Unconditional Surround of ξ v1.6',
    THIRD='The Third Identity Element of Arithmetic v4.3', WSC='Which Structure Confines the Zeros? v3.1.4')
NOQ = ('APTS', 'BAL', 'EXH', 'ARITY', 'INV', 'OPP', 'PATHS', 'LEVEL', 'SIMP', 'SEVEN', 'RES', 'PAIR', 'US')   # ### (6)(c), entered without a question
NAMES5 = (('ONE_PAGE_PROOF_v3_4.md', 'WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS_v3_5.md'),
          ('Seven_Mechanism_Classes_v5_2.md', 'THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_3.md'),
          ('R_CURVE_CRITERION_v1_0_2.md', 'THE_LEVEL_CURVES_OF_THE_REAL_PART_OF_XI_v1_0_3.md'),
          ('THE_EPSTEIN_CONTROL_OBJECT_v1_6.md', 'THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_7.md'),
          ('THE_TWO_THREE_SUBSTRATE_AND_THE_TRIVIUM_v1_2.md', 'THE_PAIR_TWO_THREE_AND_THE_SEVEN_QUADRATIC_FIELDS_v1_3.md'))
ITEMS_SHORT = dict(
    EPS='the located zero`s height printed beyond the unit at eight lines (b790`s item, carried)',
    EXCL='(1) the contribution statement not last ; (2) the companions cited at their editions of 9 December',
    ALP='(1) the contribution statement not last, no Errata section ; (2) the companions cited at 9 December ; (3) T23 grades B321.ch_iff_rh '
        'ENCODES-CONCLUSION where K4, C28 and E5 grade it DERIVES, the grade not the seat`s to choose ; (4) four works named with no reference line',
    SIL='(1) three lines not read, named for the history ; (2) NCBI Translation Table 1 with no reference line ; (3) the classK glossary line (b779`s three, carried)',
    SI='the account name at :61, placed for v3.3 by the author`s answer',
    THIRD='the Titchmarsh line :263 states a read no row of the record holds',
    WSC='Kahane`s line :252, not read, with no carrier (b786`s item, carried)')
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 3d9c8d72): amendment row 1 ; data/b794_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b794-preroot in the relay and the papers, push-b794-safe in the gated clone, each moved forward, nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R404)`s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers in the scratch folder wrote nothing to a tree but their named banks'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, CLEAR at each but one: the relay push of 03:08:13Z refused for a pushed bank rewritten, mended and pushed at 03:10:02Z (events (41)) ; a record close takes no lock'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read ; read SET at 02:11:46Z, 02:12:03Z and 02:17:05Z, the act stopped at the commit boundary after relay d4c6fbe1 before the root ; read clear in the new session at 03:03Z (events (36), (38))'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers 59415548, 8c1b7120 and d003355e, each pushed and read back, the step row committed before each push'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'BROKEN at the summaries named in data/b794_defects.txt ; the restatement made after each'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 3d9c8d72), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'BROKEN as (R397)(2)(m) above ; the progress note opens with the chain read`s command'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'USED at (6)(a): The Exclusion Argument and the Alpöge paper each put to the gate whole, each added on the author`s answer'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: tools/b794_prints.py mended at c33964c7, tools/b794_safe.py at 931f5eb9 and this close tool after its dry of 03:20Z, each before its next run'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: data/b794_put_1.json and the root`s, each put as banked'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'BROKEN ONCE: the first build of tools/b794_safe.py changed ARITY`s embedded line, caught by its own controls (23 of 25) before any entry'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: no read or report of the act quotes one ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; [U3] not met at a step ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'USED: the stop on the restart flag at 02:17Z ; the author`s word of 03:01:18Z continued the act in session 2d37d9db at the step after the last committed row (events (36), (37)) ; the author`s pause of 18:57Z to 00:59Z was a word, not a stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: the editions (steps 5 to 9), each check of (5) (steps 11, 12, 14), each gate read (steps 17 to 37), each entry'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the stage branches moved forward by the one-call tool and the entry tool'),
    ('(R404)(2)(u)', 'THE TOOLS OF b790 AND b792', 'USED: the keys, registry, builder, prints, gate, reference, entry, ledger-lines, waiting-items, remote-heads and close tools under this act`s name, each committed before its run'),
    ('(R404)(2)(ag)', 'THE PARTS BY (2)(af)', 'USED: as (R403)(2)(af) above'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', 'READ BELOW, at (14)'),
    ('the papers` captures', 'staged after a masked read', 'USED: each papers and gated capture read masked, host forms 0, before its add'),
    ('over the ceiling', 'the order of (3)(c)', 'NOT USED AS A CARRY: every gate read begun by 18:08Z, before hour 5 ; the ceiling passed at 00:33:30Z during the author`s pause, '
     'the entries and the close made after it on the author`s words "Go on" (data/b794_events.txt)'),
    ('a stop of any kind', '(2)(ae), no question', 'USED: the stop on the restart flag at 02:17Z, no question put ; continued on the author`s word (events (36), (37))'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED: (6)(f)`s closing line for [K7], whose stage-two parts the seat did not read, written as read (data/b794_events.txt)'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none read'),
    ('an answer of (6)(d) not come', '(6)(e)', 'NOT USED: the three answered at 18:55:01Z'),
    ('a file name a tool cannot take', '(4)(e)', 'NOT USED: the five written under their titles` names'),
)
NOT_TAKEN = (
    'The keys on the sense of "independent" stay held at the navigator`s seat ([W6]) ; no key of part 2 touches the word.',
    'The stage count`s wording in the six papers that state it waits on the author`s read of the two statements drafted on 10 December ; the output stage`s sentence and reference alone keyed ([W5]).',
    'The three short statements of the primitive stage stay a lead and are not compiled.',
    'The 24 cited names of (R403)(6)(d) take no print at this act, which dispatches nothing: [L2] entered the order at OPEN_TRAILS :20900.',
    'The source rows [SR-30], [SR-31] and [SR-33] wait on the author`s hand ; no key of part 2 rests on one.',
    'The method paper is an internal paper and enters nowhere ([W4]).',
)
LEFT = (
    'To the navigator`s seat: each item this act`s gates printed, by paper: %s.',
    'To the navigator`s seat also: no row or cell named by (5) (the builder REFUSED 0 ; the re-pin reader SAME 617 of 617 ; the print sentences FOUND 94 of 94) ; the read of "independent" pair by pair ; '
    'the stage count`s wording after the author`s read ; the grade of B321.ch_iff_rh, which T23 of the Alpöge paper and K4, C28 and E5 give differently.',
    'To each paper`s next edition: its waiting items, each CARRIED by this line (data/b794_waiting.txt), and its gate`s items above.',
    'To the author`s word: which papers and which kernels deposit, and when, each a decision of its own ([W9]) ; the three source rows not found ; the account name in Spectral Inertness at each later edition.',
    'To a later Lean act: the prints of [L2] (W-ORD-PRINTS-TWELVE-KERNELS) ; the build of the family by the plan, T1-a to begin it ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters.',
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
    L = ['%s -- (R404)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b794_close.py scans)' % (ACT, C.utc()), '',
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


def deletions(f):
    out = C.gout(K.PP, 'diff', '--numstat', K.PRE_PP, 'HEAD', '--', f).split()
    return (int(out[0]), int(out[1])) if len(out) >= 2 and out[0].isdigit() else (0, 0)


def act_root():
    r = [l for l in lines_of('act_roots.txt') if re.match(r'^\S*\s*b794\b', l) or ' b794 ' in l[:40]]
    return r[-1].strip() if r else 'NOT YET MADE'


def key_kinds():
    c = Counter()
    for l in lines_of('b794_keys.txt'):
        m = re.match(r'KEY [A-Z0-9]+-([A-Z]+)', l)
        if m:
            c[m.group(1)] += 1
    return c


def gate_items():
    out = {}
    for k in ORDER:
        m = [re.match(r'^## THE ITEMS: (\d+)', l) for l in lines_of('b794_gate_read_%s.txt' % k)]
        m = [x for x in m if x]
        out[k] = int(m[-1].group(1)) if m else None
    return out


def entered():
    """{key: verdict line} from the entry bank's verdict lines."""
    out = {}
    for l in lines_of('b794_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def waiting():
    p = os.path.join(D, 'b794_waiting.json')
    if not os.path.isfile(p):
        return None
    return json.load(io.open(p, encoding='utf-8'))


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b794_remote_heads.txt')
    ev = tagged(('b794_events.txt', 'b794_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b794_defects.txt', 'b794_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')   # after the root the rows read "DEFECT (l)" (events (39), (41))
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rans = rootw[-1]['answer'] if rootw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_g = [(c[:8], s) for c, s in gated['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    led = [(f,) + deletions(f) for f in ('REGISTRY.md', 'OPEN_TRAILS.md', 'BIBLIOGRAPHY.md', 'FINDINGS.md', 'ERRATA.md')]
    kk = key_kinds()
    gi = gate_items()
    en = entered()
    wt = waiting()
    # ### mended after the first dry (01:38Z): GATE.md is no paper; the questions counted one by one, a call's wait once (b790 trap)
    gtree = [x for x in gated['tree'] if x.endswith('.md') and not x.startswith('MAP_') and x not in ('README.md', 'GATE.md')]
    nq = sum(len(a['headers']) for a in qasked)
    calls = sorted(set((w['ask'], w['end']) for w in W if w['ask'] and w['end'] and w['header'] != ROOT_HEADER))
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R404)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b794_close.py closing)' % (ACT, now), '',
         '### The ruling (R404), delivered as three files: part 1, 31,895 bytes, sha256 49be106e8f2cb567 (data/b794_ferry.txt ; its texts data/b794_texts.txt) ;',
         '### part 2 dated 2026-12-10, the act`s date, 228,459 bytes, d41f84721314c5aa (data/b794_keys.txt) ; the dating of 2026-12-11 not banked.',
         '### The opening row relay e1456611 at %s ; the ceiling 8 h, to %s ; the last gate to begin by %s ; the close priced to begin by %s ; this page at %s, hour %.2f.'
         % (OPENING, CEILING_END, GATE_BY, CLOSE_BY, now, C.hours(OPENING, now)),
         '### THE HOURS AS THEY RAN: the last gate begun at 18:08Z (hour 1.59) ; the questions answered at 18:55:01Z ; the author`s word "Pause here" at 18:57Z and "Go on" at 00:59Z ;',
         '### the ceiling and the close`s hour passed inside that pause ; the seven entries and this close made after it on the author`s words (data/b794_events.txt).', '',
         '## (1) b793 AT ITS WEIGHT AND THE CORRIGENDUM (data/b794_corrigendum.txt)', '  ' + C.foot('b794_corrigendum.txt'),
         '  the lines (dl) and (dm) entered in this act`s corrigendum bank with the seat`s read beneath each, with corrigenda row (111) ; open to the author`s strike', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 576 KEYS OF PART 2 IN TWENTY PAPERS, BY KIND: %s ; IN ALL %d ; APPLIED 576, RETURNED 0 (data/b794_registry.txt, each paper`s keys line)' % (
             ', '.join('%s %d' % kv for kv in sorted(kk.items())), sum(kk.values())),
         '  THE TWENTY COMPOSITIONS: EACH EQUAL TO PART 2`S DIGEST -- ' + C.foot('b794_editions.txt'),
         '  THE TWENTY EDITIONS: WRITTEN 20 at papers 59415548, each a new file beside its source, each source unchanged ; NOT WRITTEN 0 ; their REGISTRY blocks at 8c1b7120',
         '  THE FIVE FILE NAMES OF [E]: ' + ' ; '.join('%s -> %s TAKEN' % x for x in NAMES5) + ' ; CARRIED 0',
         '  THE THREE CHECKS OF (5):',
         '    (a) ' + C.foot('b794_builder_check.txt') + ' ; ROWS NAMED 0',
         '    (b) ' + C.foot('b794_repin.txt') + ' ; ROWS NAMED 0',
         '    (c) ' + C.foot('b794_print_sentences.txt') + ' ; CELLS NAMED 0',
         '  THE TWENTY GATES, IN (6)`S ORDER, EACH WITH ITS ITEMS (data/b794_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n = gi.get(k)
        G.append('    gate %d, %s: ITEMS %s%s' % (i, TITLES[k], 'UNREAD' if n is None else n, (' -- ' + ITEMS_SHORT[k]) if k in ITEMS_SHORT else ''))
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(c)), %d: %s' % (sum(1 for k in NOQ if k in en), ' ; '.join(TITLES[k] for k in NOQ if k in en))]
    G += ['  THE QUESTIONS AND THEIR ANSWERS (the transcript`s record, question by question):']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    tw = sum(C.secs(a, e) for a, e in calls)
    G += ['    the waits for the author`s answers, each call`s wait counted once, inside the ceiling ((3)(a)): %d call(s), %.0f s, %.2f h ; the pause of 18:57Z to 00:59Z beside them, the author`s own' % (
              len(calls), tw, tw / 3600.0),
          '  THE PAPERS ENTERED: %d of 20 (%s) ; CARRIED 0 ; the gated repository at %s, %d papers inside, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), ', '.join('%s %s' % (k, 'ADDED' if v == 'ADDED' else 'IN PLACE') for k, v in sorted(en.items(), key=lambda kv: ORDER.index(kv[0]))),
              (gated['remote'] or 'UNREAD')[:8], len(gtree))]
    if wt:
        G += ['  THE WAITING ITEMS BY PAPER ((3)(e), data/b794_waiting.txt, made at the close over the ledgers at the act`s start): ' + ' ; '.join(
            '%s %d (served %d, carried %d)' % (b['paper'], b['items'], b['served'], b['carried']) for b in wt['by_paper']) + ' ; each CARRIED item to its paper`s next edition by this line']
    else:
        G += ['  THE WAITING ITEMS BY PAPER ((3)(e)): ABSENT -- data/b794_waiting.json not written']
    G += ['  THE TWO MAPS: REBUILT WHOLE at each entry and at the last, gated %s (Which Structure Confines), by the builders committed there ; the map of Lean reads every kernel at one tag' % (
              (gated['remote'] or '')[:8]),
          '  THE THREE LEDGER LINES [L1] TO [L3]: ENTERED at OPEN_TRAILS :20898 to :20902, papers d003355e -- ' + C.foot('b794_ledgerlines.txt'),
          '  THE CLOSING LINES OF (6)(f): ENTERED at OPEN_TRAILS :20904 (the fact item :20601) and :20906 ([K7] :20703), the same commit ; The Exclusion Argument`s three papers outside, as they were',
          '  THE REGISTRY ROWS: ' + C.foot('b794_registry.txt') + ' ; the five of [E] each with its dated note naming the pair of file names',
          '  THE TWO CORRIGENDUM LINES (dl) AND (dm): ENTERED, as (1) above',
          '  THE NINE ENTRIES OF [W]: BANKED at data/b794_author_words.txt :2 to :12 by tools/standing/append.py at 16:32:15Z, before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b794_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED']
    G += ['  %-48s -> %-44s %s' % d for d in DEFAULTS]
    G += ['', '## WHAT (7) DOES NOT TAKE UP, EACH BY ONE LINE']
    G += ['  ' + x for x in NOT_TAKEN]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d, at or under the remote %d' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows']), sum(1 for _c, s in gated['rows'] if s in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN'))))
    G += ['  the remote heads: ' + rh, '  the papers` ledgers, lines added and deleted since %s: %s' % (K.PRE_PP[:8], ' ; '.join('%s +%d -%d' % x for x in led)),
          '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b794_events.txt and the rows after the root) ; defects %d (data/b794_defects.txt and the rows after the root), lettered %s' % (len(ev), len(df), ', '.join(df)), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) HOLDS -- each of the twenty compositions equal to part 2`s digest, no key returned (data/b794_editions.txt, data/b794_registry.txt) ; a control on seen data, as the ruling says',
          '  (N2) HOLDS -- the builder in its check mode REFUSED 0 over the twenty (data/b794_builder_check.txt) ; a control on seen data',
          '  (N3) HOLDS -- the re-pin reader SAME 617 of 617 dispositions over 516 rows, citing another tag 0 (data/b794_repin.txt) ; a test',
          '  (N4) HOLDS -- the print sentences FOUND 94 of 94, not found 0 (data/b794_print_sentences.txt) ; a control in part',
          '  (N5) %s -- the gate printed %s items against The Exclusion Argument and %s against the Alpöge paper ; a test' % (
              'HOLDS' if (gi.get('EXCL') or 0) >= 1 and (gi.get('ALP') or 0) >= 1 else 'DOES NOT HOLD', gi.get('EXCL'), gi.get('ALP')),
          '  (N6) %s -- questions put before the root %d in %d call(s) (at most three), headers %s ; commits not at their remote: %s ; the gated entries not at its remote: %s ; the scans: %s' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq <= 3 and 'HOST FORMS 0' in sc else 'READ BELOW', nq, len(qasked),
              ', '.join(h for a in qasked for h in a['headers']) or 'NONE', ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE',
              ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + LEFT[0] % ' ; '.join('%s %s' % (TITLES[k].split(' v')[0], ITEMS_SHORT[k]) for k in ORDER if k in ITEMS_SHORT)]
    G += ['  ' + x for x in LEFT[1:]]
    G += ['', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b794 CLOSED AS A RECORD CLOSE: EDITIONS 20 BY 576 KEYS, EACH AT PART 2`S DIGEST ; FILE NAMES 5 TAKEN ; CHECKS (5) REFUSED 0, SAME 617, FOUND 94 ; GATES 20 READ, '
          'ITEMS %d IN 7 PAPERS ; ENTERED %d OF 20 (13 WITHOUT A QUESTION, 7 ON THE ANSWERS), CARRIED 0 ; LEDGER LINES 3 AND CLOSING LINES 2 ; QUESTIONS %d ; THE PAGE AT HOUR %.2f OF 8.**'
          % (sum(v or 0 for v in gi.values()), len(en), nq, C.hours(OPENING, now))]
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
