# -*- coding: utf-8 -*-
"""tools/b803_close.py -- b803, (R413)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b796's close (tools/b796_close.py) carried under this act's name by (R413)(2)(ay) and written again here by the Write tool for this act's
count: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its
act-level names set to this act's at import; b803's keys tool read for its identifiers alone (the planted control of the identifier scan).
The scans() route is b796's, its words set to (R413). The act root read from data/act_roots.txt; the events and defects counted over the
act's banks and the rows after the root (data/b803_events_postseal.txt). The page holds (10): the 121 keys of part 2 by group, the eleven
compositions against their digests, the eleven editions, the synthetic rows, the builder's check, the eleven gates with their items, the
entries without a question, the question where one was put, the papers entered and carried, the two maps, the three ledger lines, the three
entries of ERRATA with their numbers and the dated lines, the registry rows, the corrigendum line, the six entries of [W], the reading of
(4)(d), the clauses of (2) with their use, what (7) names, the list of (3)(d), the hours run and paused; (11)'s defaults as used; (12) as
carried; the expectations (N1) to (N4) each on its own; the root of (14). By (3)(a) the root's wait stands apart from the ceiling.
Committed before any run.

  python -X utf8 -u tools/b803_close.py scans dry|bank
  python -X utf8 -u tools/b803_close.py closing dry|write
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
import b803_worklist as K   # noqa: E402
import b803_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b803'
NL = '\n'
OPENING = '2026-12-13T00:03:28Z'   # ### the opening row, step 1 (relay 575984fe)
CEILING_END = '2026-12-13T05:03:28Z'
GATE_BY, CLOSE_BY, EDITIONS_BY = '2026-12-13T03:03:28Z', '2026-12-13T04:49:04Z', '2026-12-13T01:33:28Z'   # ### data/b803_price.txt
SCANS = 'b803_close_scans'
CLOSING = 'b803_closing.txt'
HOOK_BANK = 'data/b803_hook_refusals.txt'
GATED_AT = '6cb5f3f1'
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b803_relay_push-b803-preroot_push_out.txt'))

ORDER = ('EPS', 'APTS', 'SIMP', 'RES', 'WSC', 'SI', 'SIL', 'EXH', 'THIRD', 'PATHS', 'BAL')
TITLES = dict(
    EPS='The Control at Discriminant −23 v1.8', APTS='A Place to Stand v7.7', SIMP='Simplicity of Riemann Zeros v2.0.6',
    RES='The Residue of the Riemann Hypothesis v2.9', WSC='Which Structure Confines the Zeros? v3.1.5',
    SI='Spectral Inertness of the Product Formula v3.4', SIL='The Silence of Foundations v3.4',
    EXH='Exhaustive Enumeration as a Mathematical Method v3.5', THIRD='The Third Identity Element of Arithmetic v4.5',
    PATHS='Paths to the critical line v1.10', BAL='Balance and Positivity v1.0.6')
EARLIER = dict(EPS='v1.7', APTS='v7.6', SIMP='v2.0.5', RES='v2.8', WSC='v3.1.4', SI='v3.3', SIL='v3.3', EXH='v3.4', THIRD='v4.4', PATHS='v1.9',
               BAL='v1.0.5')
NOQ = ORDER   # ### (6)(d), each entered without a question
GROUPS = dict(H='GROUP A, the fixes of the deposit read ([W2])', G='GROUP B, the navigator`s wordings ([W3], [W4])',
              F='GROUP F, the family`s sentence in The Control at Discriminant −23', S='GROUP S, the two predictions that held ([W4])',
              M='GROUP M, the contribution statement moved ([W5])', V='THE VERSION LINES, one or more a paper')
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay dbd29988): amendment row 1 ; data/b803_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b803-preroot in the relay and the papers, push-b803-safe in the gated clone, each moved forward, nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R413)`s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks and the act`s tools'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, CLEAR at each but one, which refused at the tool and pushed nothing (defect (d)) ; a record close takes no lock'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers 47802e80, d2cfd3c5 and 4a8103c1, each pushed and read back ; the step row committed before each push, the third after one refusal at the tool (defect (d))'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at boundaries :36568 and :38756 ; BROKEN at :35416 (late, defect (b)) and :37574 (none, defect (e))'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay dbd29988), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each of the eleven put to the gate in its predecessor`s place'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: tools/b803_errata.py mended at 40d52b74 after its dry, before its write run (events (25)) ; tools/b803_close.py after its first closing dry, before its write'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the carry of tools/b803_safe.py set its eleven embedded gate-read lines after the act-name replacement, each asserted verbatim ; its selftest 25 of 25'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT by the seat`s reads and reports ; NOT KEPT by the gate`s and the sweep`s form: three banks quote whole a line that states the control`s located zero, as b790`s and b794`s sweeps did (data/b803_misses.txt (6)) ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card`s NOT CLEAR at step zero entered and carried by (11) (events (5)) ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries of the session were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R413)(2)(az) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the stage branches moved forward by the one-call tool and the entry tool'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the scans, the intake, the read-first, events, defects, misses and step-zero banks committed by 084d43e0 (step 6), before component 1'),
    ('(R413)(2)(ay)', 'THE TOOLS OF b794, b795 AND b796', 'USED: the keys, registry, builder, gate, reference, entry, ledger-line, remote-heads and close tools under this act`s name, each committed before its run ; '
     'the ERRATA tool written new, no tool of b794 writing ERRATA (data/b803_misses.txt (5)) ; the synthetic rows run before the dry run, 14 AS WANTED ; the re-pin reader, the print sentences tool, the waiting-items tool and the source-row tool not run'),
    ('(R413)(2)(az)', 'THE PARTS BY (2)(af)', 'USED: the editions at papers 47802e80 ; the builder`s check at 0c06fdd0 ; each gate read banked and pushed before the next began ; each entry pushed and read back ; the entries of ERRATA at papers 4a8103c1'),
    ('(R413)(2)(ba)', 'THE REPEATS RESTATED', 'USED in the restatement at step zero and after the summaries of 00:28:35Z and 01:36:19Z ; NOT MADE after that of 00:56:08Z (defect (e))'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', 'READ BELOW, at (14)'),
    ('the papers` captures', 'staged after a masked read', 'USED: each papers, relay and gated capture read masked before staging, host forms 0'),
    ('over the ceiling', 'the order of (3)(c)', 'NOT USED: the editions written by 00:17:34Z, every gate read begun by 00:59Z, the close begun before 04:49:04Z ; no paper for (3)(c) to carry'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'USED at step zero: the card`s NOT CLEAR on the restatement alone, entered as events (5) and carried, no question put'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: no question of (6)(e), every gate printing no item'),
)
NOT_TAKEN = (
    'THE RE-PIN OF THE ROWS AT v0.51: not taken up ; the rows that cite SIDE-explicit-formula at v0.51 stay at that tag, for a later papers act with the re-pin reader.',
    'THE PRINT SENTENCES: no key of part 2 sets a cell that says a name`s axioms are in the print of a build.',
    'THE PRINTS OF b802`S 27 NAMES in b799`s form: taken again at the build`s next act by a prints dispatch whose targets are the print list`s names ; until then the closure`s reading stands beside the names.',
    'The unscored figures b800 printed beside the call (P-e) are written into no paper.',
    'The prediction (P-c) waits on a route through the member`s zeros.',
    'The four papers of [L2] that take no edition here take the move of the contribution statement at their next editions.',
    'The Placement sections, (ST)³ with the question of C₃ and C₄, the wording on "independent", the key P1b, the vocabulary of the monograph`s section on how the account was reached, '
    'its References` entries for two books, the type of "seven named discriminants" in its Chapter 7 and row B1, the papers on three other problems in its §28.3 and the example in Paths §7: '
    'held at the navigator`s seat or waiting on the author`s word, each as part 2`s head says.',
    'The waiting items of data/b794_waiting.txt that no key of part 2 serves stay carried.',
    'Nothing of the build`s Tier 2 is begun.',
)
LEFT = (
    'To the build`s next act, on the author`s word: T2 of the plan, the forms x² + cy², from v0.56, under its own ruling ; with it the prints of v0.56 taken again by a dispatch whose '
    'targets are the print list`s names, so that the 27 names of b802 are printed in b799`s form.',
    'To the navigator`s seat: each item this act`s gates printed: NONE ; each row (5) names: NONE (REFUSED 0) ; what (7) holds at the seat ; the plan`s price for T2 beside the measured '
    'lines and hours of Tier 1`s five acts ; the seat`s misses (6) to (9) (data/b803_misses.txt): the control`s located zero quoted whole by the gate`s and the sweep`s form, '
    '"convergent" of the five paths at A Place to Stand v7.7 :27, :875, :1076, :1292 and :2135, the capital after a semicolon at Paths to the critical line v1.10 :219.',
    'To each paper`s next edition: its waiting items ; the re-pin of its rows at v0.51 ; for the four papers of [L2] the place of the contribution statement ; for the monograph the five '
    'lines of "convergent" ; for Paths to the critical line its line :219.',
    'To the author`s word: which papers and which kernels deposit, and when, each a decision of its own ([W6]) ; the marks on the read of "independent" ; the six matters of the deposit map.',
    'To later Lean acts: the three acts of the plan after Tier 1 ; a later computing act for the prediction b800 did not run ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters ; the scan`s line on the contribution statement ; the card`s ritual reader ; the keys tool`s foot ; the citation readers` '
    'four halts ; a mask on the figures of the control`s zeros in the gate`s and the sweep`s quotes (misses (6)) ; the reference comparison`s reading of a list as the References (misses (7)).',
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
    L = ['%s -- (R413)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b803_close.py scans)' % (ACT, C.utc()), '',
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
    r = [l for l in lines_of('act_roots.txt') if re.match(r'^\S*\s*%s\b' % ACT, l) or (' %s ' % ACT) in l[:40]]
    return r[-1].strip() if r else 'NOT YET MADE'


def key_kinds():
    c = Counter()
    for l in lines_of('b803_keys.txt'):
        m = re.match(r'KEY [A-Z0-9]+-([A-Z]+)', l)
        if m:
            c[m.group(1)] += 1
    return c


def gate_items():
    out = {}
    for k in ORDER:
        m = [re.match(r'^## THE ITEMS: (\d+)', l) for l in lines_of('b803_gate_read_%s.txt' % k)]
        m = [x for x in m if x]
        out[k] = int(m[-1].group(1)) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines."""
    out = {}
    for l in lines_of('b803_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def feet(name):
    return [l for l in lines_of(name) if l.startswith('### ###')]


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b803_remote_heads.txt')
    ev = tagged(('b803_events.txt', 'b803_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b803_defects.txt', 'b803_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rans = rootw[-1]['answer'] if rootw else None
    rw = rootw[-1] if rootw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_g = [(c[:8], s) for c, s in gated['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    led = [(f,) + deletions(f) for f in ('REGISTRY.md', 'OPEN_TRAILS.md', 'BIBLIOGRAPHY.md', 'FINDINGS.md', 'ERRATA.md')]
    kk = key_kinds()
    gi = gate_items()
    en = entered()
    gtree = [x for x in gated['tree'] if x.endswith('.md') and not x.startswith('MAP_') and x not in ('README.md', 'GATE.md')]
    nq = sum(len(a['headers']) for a in qasked)
    calls = sorted(set((w['ask'], w['end']) for w in W if w['ask'] and w['end'] and w['header'] != ROOT_HEADER))
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct', '--', 'tools/b803_close.py').split()
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1]))) if added else now
    ej = json.load(io.open(os.path.join(D, 'b803_editions.json'), encoding='utf-8'))
    eds = ej['papers']
    syn = [l for l in lines_of('b803_editions.txt') if l.strip().startswith('SYNTHETIC:')]
    syn_ok = sum(1 for l in syn if l.rstrip().endswith('AS WANTED') and not l.rstrip().endswith('NOT AS WANTED'))
    ppcap = re.findall(CAP_RX, C.rd('b803_PLACE-papers_push-b803-preroot_push_out.txt'))
    erj = json.load(io.open(os.path.join(D, 'b803_errata.json'), encoding='utf-8'))
    llj = json.load(io.open(os.path.join(D, 'b803_ledgerlines.json'), encoding='utf-8'))
    # ### a word of the author's after block [W] that strikes: the block's own lines and its header (which says what a strike does) are not one
    strike = [l for l in lines_of('b803_author_words.txt') if re.search(r'(?i)\bstrike|\bstruck', l) and not l.startswith(('[W', '----', '##'))]
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R413)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b803_close.py closing)' % (ACT, now), '',
         '### The ruling (R413), delivered as three files: part 1, 41,123 bytes, sha256 5fa989e456133061 (data/b803_ferry.txt ; its texts data/b803_texts.txt) ;',
         '### part 2 dated 2026-12-13, the act`s date, 62,849 bytes, 4a33b5baeab52785 (data/b803_keys.txt) ; the dating of 2026-12-12 (3b51962ac29c54ff) not banked.',
         '### The opening row relay 575984fe at %s ; the ceiling 5 h, to %s, the root`s wait apart ((3)(a)) ; the editions by %s ; the last gate to begin by %s ; the close priced to begin by %s ;'
         % (OPENING, CEILING_END, EDITIONS_BY, GATE_BY, CLOSE_BY),
         '### this page at %s, hour %.2f of the clock.' % (now, C.hours(OPENING, now)),
         '### THE HOURS: paused 0.00 (no pause asked) ; the editions written at 00:17:34Z (hour %.2f) and pushed at the papers` first capture %s (hour %.2f) ; the last gate begun at 00:59Z (hour %.2f) ;'
         % (C.hours(OPENING, '2026-12-13T00:17:34Z'), ppcap[0] if ppcap else 'NONE', C.hours(OPENING, ppcap[0]) if ppcap else 0.0, C.hours(OPENING, '2026-12-13T00:59:00Z')),
         '### the last entry at 01:25:20Z (hour %.2f) ; no question before the root ; the close begun at %s (hour %.2f), the commit that added the close tools, before any run of them ; the close`s hour %s.' % (
             C.hours(OPENING, '2026-12-13T01:25:20Z'), begun, C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE ROOT`S WAIT, apart from the ceiling by (3)(a): %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'], C.hours(OPENING, rw['ask']), rw['end'], rw['wait'], rw['wait'] / 3600.0))
             if rw and rw['ask'] and rw['end'] else 'NOT ANSWERED'),
         '### THE HOURS RUN, the root`s wait set apart: %.2f of 5 ; paused 0.00.' % (
             C.hours(OPENING, now) - ((rw['wait'] or 0) / 3600.0 if rw and rw['wait'] else 0.0)), '',
         '## (1) b802 AT ITS WEIGHT AND THE CORRIGENDUM (data/b803_corrigendum.txt)', '  ' + C.foot('b803_corrigendum.txt'),
         '  the line (eh) entered in this act`s corrigendum bank with the seat`s read beneath it, NOT READ OTHERWISE BY THE BANKS, with corrigenda row (120) ; open to the author`s strike', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 121 KEYS OF PART 2 IN ELEVEN PAPERS, BY GROUP: %s ; IN ALL %d (data/b803_editions.txt)' % (
             ' ; '.join('%s %d' % (GROUPS.get(g, g), n) for g, n in sorted(kk.items(), key=lambda kv: 'HGFSMV'.find(kv[0]))), sum(kk.values())),
         '    ' + feet('b803_editions.txt')[0] if feet('b803_editions.txt') else '    NO VERDICT LINE',
         '  THE SYNTHETIC ROWS OF (2)(ay), run and printed before the dry run: %d, AS WANTED %d, PARAGRAPH-AFTER and INSERT-AFTER among them ; no kind stopped' % (len(syn), syn_ok),
         '  THE ELEVEN COMPOSITIONS AGAINST THEIR DIGESTS, AND THE ELEVEN EDITIONS (WRITTEN or NOT WRITTEN WITH ITS CAUSE):']
    for p in eds:
        G.append('    %-62s keys %3s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], len(p.get('rows') or []) or p.get('keys'), str(p.get('comp_sha'))[:16],
                                                                      str(p.get('want_sha'))[:16], 'WRITTEN' if p.get('verdict', '').startswith(('EQUAL', 'WRITTEN')) or p.get('comp_sha') == p.get('want_sha') else 'NOT WRITTEN: ' + str(p.get('verdict'))))
    G += ['    ' + (feet('b803_editions.txt')[-1] if feet('b803_editions.txt') else 'NO VERDICT LINE'),
          '  THE REGISTRY ROWS: ' + C.foot('b803_registry.txt'),
          '  THE BUILDER`S CHECK OF (5): ' + C.foot('b803_builder_check.txt') + ' ; ROWS NAMED 0',
          '  THE ELEVEN GATES, IN (6)`S ORDER, EACH WITH ITS ITEMS (data/b803_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n = gi.get(k)
        G.append('    gate %d, %s, in the place of %s: ITEMS %s' % (i, TITLES[k], EARLIER[k], 'UNREAD' if n is None else n))
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in NOQ if k in en), ' ; '.join(TITLES[k] for k in NOQ if k in en))]
    G += ['  THE QUESTION OF (6)(e) AND ITS ANSWER: NONE PUT, every gate printing no item (the transcript`s record, the root`s question apart):']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    tw = sum(C.secs(a, e) for a, e in calls)
    G += ['    the waits for the author`s answers before the root, each call`s wait counted once, inside the ceiling ((3)(a)): %d call(s), %.0f s, %.2f h' % (
              len(calls), tw, tw / 3600.0),
          '  THE PAPERS ENTERED: %d of 11 (%s) ; CARRIED %d ; the gated repository at %s, %d papers inside, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), ', '.join('%s %s' % (k, 'ADDED' if v == 'ADDED' else 'IN PLACE') for k, v in sorted(en.items(), key=lambda kv: ORDER.index(kv[0]))),
              11 - len(en), (gated['remote'] or 'UNREAD')[:8], len(gtree)),
          '  THE TWO MAPS: REBUILT WHOLE at each entry and at the last, gated %s (Balance and Positivity), by the builders committed there ((6)(g))' % ((gated['remote'] or '')[:8]),
          '  THE THREE LEDGER LINES [L1] TO [L3]: ENTERED at OPEN_TRAILS %s, papers 4a8103c1 -- %s' % (
              ', '.join(':%d' % r['ot_line'] for r in llj['rows']), C.foot('b803_ledgerlines.txt')),
          '  THE THREE ENTRIES OF ERRATA AND THE DATED LINES: %s -- %s' % (
              ' ; '.join('%s at :%d' % (r['item'], r['er_line']) for r in erj['rows'] if r['item'].startswith('E-')), C.foot('b803_errata.txt')),
          '    the dated lines, one for each edition: %s' % ', '.join('%s :%d' % (r['item'].split()[-1], r['er_line']) for r in erj['rows'] if r['item'].startswith('dated')),
          '  THE CORRIGENDUM LINE (eh): ENTERED, as (1) above',
          '  THE SIX ENTRIES OF [W]: BANKED at data/b803_author_words.txt :3 to :8 by tools/standing/append.py at 00:01:21Z, before any clause resting on one ; none struck',
          '  THE READING OF (4)(d), THE THREE PATHS NAMED: %s (keys BK-G2, BK-G3, BK-G4 and BK-G15 applied)' % ('STANDING, no word of the author strikes it' if not strike else 'READ BELOW: ' + strike[0][:80]),
          '  THE LIST OF (3)(d): data/b803_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b803_events.txt and the rows after the root) ; defects %d (data/b803_defects.txt and the rows after the root), lettered %s' % (len(ev), len(df), ', '.join(df)),
          '  the seat`s misses: data/b803_misses.txt, items (1) to (9), each carried as (12) below where it asks a later hand', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- each of the eleven compositions equal to part 2`s digest, no key returned (data/b803_editions.txt) ; a control on seen data, as the ruling says' % (
              'HOLDS' if 'RETURNED UNDER (4)(b) 0 ; RETURNED UNDER (4)(d) 0 ; EDITIONS EQUAL TO PART 2 11' in (feet('b803_editions.txt') or [''])[0] else 'READ BELOW'),
          '  (N2) %s -- the builder in its check mode refused no row of the eleven (data/b803_builder_check.txt) ; a test' % (
              'HOLDS' if 'THE ELEVEN REFUSED 0' in C.foot('b803_builder_check.txt') else 'DOES NOT HOLD'),
          '  (N3) %s -- with the lines of (6)(b) read as it says, the gate printed an item against %d paper(s) of 11 (two at most expected): %s ; entered without a question %d of 11 ; a test' % (
              'HOLDS' if sum(1 for k in ORDER if gi.get(k)) <= 2 and all(gi.get(k) is not None for k in ORDER) else 'DOES NOT HOLD',
              sum(1 for k in ORDER if gi.get(k)), ' ; '.join('%s %s' % (k, gi.get(k)) for k in ORDER), sum(1 for k in ORDER if k in en)),
          '  (N4) %s -- questions put before the root %d in %d call(s) (at most one), headers %s ; commits not at their remote: %s ; the gated entries not at its remote: %s ; the scans: %s ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq <= 1 and 'HOST FORMS 0' in sc else 'READ BELOW', nq, len(qasked),
              ', '.join(h for a in qasked for h in a['headers']) or 'NONE', ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE',
              ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b803 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 11 BY 121 KEYS, EACH AT PART 2`S DIGEST ; CHECK (5) REFUSED 0 ; GATES 11 READ, ITEMS %d ; '
          'ENTERED %d OF 11 (%d WITHOUT A QUESTION), CARRIED %d ; LEDGER LINES %d ; ERRATA ENTRIES %d, DATED LINES %d ; QUESTIONS %d ; THE PAGE AT HOUR %.2f OF THE CLOCK.**'
          % (sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha')), sum(v or 0 for v in gi.values()), len(en), sum(1 for k in NOQ if k in en), 11 - len(en),
             len(llj['rows']), sum(1 for r in erj['rows'] if r['item'].startswith('E-')), sum(1 for r in erj['rows'] if r['item'].startswith('dated')), nq,
             C.hours(OPENING, now))]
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
