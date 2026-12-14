# -*- coding: utf-8 -*-
"""tools/b809_close.py -- b809, (R419)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b806's close (tools/b806_close.py) carried under this act's name by (R419)(2)(bq) by scratch mk_close809.py: b790's close (tools/b790_close.py)
read as a module, its helpers and its scan arms used unchanged in what they read, with its act-level names set to this act's at import;
b809's keys tool read for its identifiers alone (the planted control of the identifier scan). The scans() route is b806's, its words set to
(R419). The act root read from data/act_roots.txt; the events and defects counted over the act's banks and the rows after the root
(data/b809_events_postseal.txt). The page holds (10): the 118 keys of part 2 by group, the three compositions against their digests, the
three editions, the synthetic rows of the two kinds, the lines of the axioms file of (4)(c), the re-pin reader's count, the builder's
check, the three gates with their items, the entries without a question, the question where one was put, the papers entered and carried,
the two maps, the two ledger lines, the dated lines of ERRATA, the registry rows, the corrigendum lines, the three entries of [W], the
clauses of (2) with their use, what (7) names, the list of (3)(d), the hours run and paused; (11)'s defaults as used; (12) as carried, the
seat's read of whether W-ORD-ZQ-FAMILY closes among it; the expectations (N1) to (N4) each on its own; the root of (14). By (3)(a) the
root's wait stands apart from the ceiling. Committed before any run.

  python -X utf8 -u tools/b809_close.py scans dry|bank
  python -X utf8 -u tools/b809_close.py closing dry|write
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
import b809_worklist as K   # noqa: E402
import b809_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b809'
NL = '\n'
OPENING = '2026-12-14T03:43:56Z'   # ### the opening row, step 1 (relay 8fe6d961)
CEILING_END = '2026-12-14T07:43:56Z'
GATE_BY, CLOSE_BY, EDITIONS_BY = '2026-12-14T06:43:56Z', '2026-12-14T07:29:32Z', '2026-12-14T04:43:56Z'   # ### data/b809_price.txt
SCANS = 'b809_close_scans'
CLOSING = 'b809_closing.txt'
HOOK_BANK = 'data/b809_hook_refusals.txt'
GATED_AT = 'a47cd3c3'
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b809_relay_push-b809-preroot_push_out.txt'))

ORDER = ('EPS', 'APTS', 'PATHS')
TITLES = dict(EPS='The Control at Discriminant −23 v1.10', APTS='A Place to Stand v7.9', PATHS='Paths to the Critical Line v1.12')
EARLIER = dict(EPS='v1.9', APTS='v7.8', PATHS='v1.11')
NOQ = ORDER   # ### (6)(d), each entered without a question
GROUPS = dict(F='GROUP F, the family`s statement as a theorem in the Control`s section 6 and its rows', R='GROUP R, the re-pin of the Control`s rows to v0.60',
              C='GROUP C, the conjunction`s count in A Place to Stand (T9, section 25.3) and Paths to the Critical Line (R9) ([L2], [W2])',
              V='THE VERSION LINES, one or more a paper')
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay f5b1db63): amendment row 1 ; data/b809_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b809-preroot in the relay and the papers, push-b809-safe in the gated clone, each moved forward, nothing deleted ; the relay`s made by `branch` after a forward refused (defect (d))'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R419)`s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks and the act`s tools'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, CLEAR at each but one, which refused at the tool and pushed nothing (defect (e)) ; a record close takes no lock'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers 142ccf0d, f0ad9d77 and 5ae68516, each pushed and read back ; the step row committed before each push, the first after one refusal at the tool (defect (e))'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at boundaries :61789, :62624 and :63579 ; BROKEN at :60975 (writes before it, defect (a))'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay f5b1db63), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each of the three put to the gate in its predecessor`s place'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the errata tool mended at 23c9b064 after its first dry (events (37)) ; the makers` counted replacements set again in the scratch folder before any write (events (22), (27))'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT in the carries: the entries tool`s three embedded gate-read lines asserted verbatim, its selftest 25 of 25 ; the ledger-lines tool`s '
     'needles each counted in its bank, 21 of 21 ; BROKEN once: the errata tool`s carried check not read against the file it reads (defect (g))'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: the mask of (6)(a) in the gate`s and the sweep`s banks, each line that states the control`s located zero printed by its number ; '
     'the seat`s reads and reports quote no figure ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card read at step zero (events (5)) ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'USED at step zero: after the stop of 03:15:48Z and the lost connection, the author`s word at 03:34:16Z and at 03:41:20Z continued the act, no question put (events (9), (11))'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R419)(2)(br) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the stage branches moved forward by the one-call tool and the entry tool'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the scans, the intake, the read-first, the lines of (4)(c), events, defects, misses and step-zero banks committed by 2974da9c (step 6), before component 1'),
    ('(R419)(2)(bq)', 'THE TOOLS OF b806', 'USED: the keys, registry, builder, re-pin, gate, reference, entry, ledger-line, ERRATA, remote-heads and close tools under this act`s name, each committed before its run ; '
     'the synthetic rows run before the dry run, 14 AS WANTED, INSERT-AFTER 3 and REMOVE-LINE 2 ; the re-pin reader run at v0.60 ; the print sentences tool, the waiting-items tool and the source-row tool not run'),
    ('(R419)(2)(br)', 'THE PARTS BY (2)(af)', 'USED: the editions at papers 142ccf0d with their registry rows at f0ad9d77 ; the re-pin reader and the builder`s check at 352fac17 ; each gate read banked and pushed before the next began ; '
     'each entry pushed and read back ; the ledger lines and the dated lines at papers 5ae68516, the relay pushed and read back at b988f29d'),
    ('(R419)(2)(bs)', 'THE REPEATS RESTATED', 'USED in the restatement at step zero and after the summaries of 03:57:34Z, 04:21:07Z and 04:46:42Z ; after that of 03:15:37Z only after writes (defect (a))'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', 'READ BELOW, at (14)'),
    ('the papers` captures', 'staged after a masked read', 'USED: each papers, relay and gated capture staged through the one-call tool`s scan, host forms 0'),
    ('over the ceiling', 'the order of (3)(c)', 'NOT USED: the editions written at 04:07:20Z and pushed at 04:13:43Z, every gate read begun by 04:28:56Z, the close begun before 07:29:32Z ; no paper for (3)(c) to carry'),
    ('a stop of any kind', '(2)(ae), no question', 'USED at step zero: the stop after 03:15:48Z and the lost connection, each continued by the author`s word, no question (events (9), (11))'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR entered'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: no question of (6)(e), every gate printing no item'),
)
NOT_TAKEN = (
    'A SENTENCE ON THE FAMILY in a paper other than The Control at Discriminant −23: Which Structure Confines the Zeros? and the criterion paper cite the control paper`s statements at '
    'their own tags and take theirs at their next editions.',
    'What an explicit formula reads at a form that does not represent 1: no paper states one and the kernel compiles none.',
    'A build of the kernel from its source that completes under the runner`s hold, with the workflow`s sentence on the run a tag is cut on: a tools act of its own, on the author`s word at this root or after.',
    'The title of Chapter 16 of A Place to Stand and the word in its Chapter 24, the author`s to rule: each stands in v7.9 as in v7.8.',
    'The four papers of [L2] of (R413) that wait on their next editions for the place of the contribution statement.',
    'What (R416)(7) held at the navigator`s seat or for the author`s word stays held, each as it says there.',
)
LEFT = (
    'To a tools act, on the author`s word: the build of the kernel from its source in a form that completes under the runner`s hold, and the workflow`s sentence on the run a tag is '
    'cut on ; v0.56 to v0.60 rest on restored builds.',
    'To the navigator`s seat: each item this act`s gates printed: NONE ; each row (4)(d) or (5) names: NONE (the re-pin reader 110 of 110 SAME, the builder REFUSED 0) ; what (7) holds at the '
    'seat ; the seat`s misses (1) to (3) (data/b809_misses.txt) ; of (9)(b), whether a deposited edition states the count as the claim: Paths to the Critical Line has none ; A Place to '
    'Stand`s v5.10.2 is not in the papers` repository and its text was NOT READ at this act, its correspondence tables added after it (REGISTRY :813), so it holds no row T9.',
    'To the navigator`s seat, WHETHER W-ORD-ZQ-FAMILY CLOSES WITH [L1], the seat`s read of the order`s body (OPEN_TRAILS :17716) at v0.60: one declaration over every positive '
    'definite binary form (familyStatement_holds, within the three standard axioms) ; the count at every form ; the instance at −23, (1, 1, 6), from it (familyBody_control) ; '
    'the explicit formula at every form that represents 1 (familyBody_of_represents_one) and at no other. THE ORDER DOES NOT CLOSE BY ITS BODY AS WRITTEN, which asks the explicit '
    'formula of every form ; it is whole in its build and its papers act as [L1] reads its sentence again ; whether it closes on that reading is the navigator`s to rule (events (41)).',
    'To each paper`s next edition: its waiting items ; for Which Structure Confines the Zeros? and the criterion paper, the family`s statement as a theorem.',
    'To the author`s word: the title of Chapter 16 ; which papers and which kernels deposit, and when, each a decision of its own ([W3]) ; the marks on the read of "independent" ; '
    'the six matters of the deposit map.',
    'To later Lean acts: a later computing act for the prediction b800 did not run, which the family`s members now give a compiled setting ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; '
    'W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters ; the scan`s line on the contribution statement ; the card`s ritual reader ; the keys tool`s foot ; the citation readers` '
    'four halts and the citation template ; the mask of (6)(a) made the gate`s and the sweep`s own ; the reference comparison of (6)(b)(ix) ; the order of the tag and the prints by '
    'name (data/b808_defects.txt (g)) ; a carried check read against the file it reads at the carry (defect (g)).',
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
    L = ['%s -- (R419)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b809_close.py scans)' % (ACT, C.utc()), '',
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
    for l in lines_of('b809_keys.txt'):
        m = re.match(r'KEY [A-Z0-9]+-([A-Z]+)', l)
        if m:
            c[m.group(1)] += 1
    return c


def gate_items():
    out = {}
    for k in ORDER:
        m = [re.match(r'^## THE ITEMS: (\d+)', l) for l in lines_of('b809_gate_read_%s.txt' % k)]
        m = [x for x in m if x]
        out[k] = int(m[-1].group(1)) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines."""
    out = {}
    for l in lines_of('b809_safe.txt'):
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
    rh = C.foot('b809_remote_heads.txt')
    ev = tagged(('b809_events.txt', 'b809_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b809_defects.txt', 'b809_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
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
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct', '--', 'tools/b809_close.py').split()
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1]))) if added else now
    ej = json.load(io.open(os.path.join(D, 'b809_editions.json'), encoding='utf-8'))
    eds = ej['papers']
    syn = [l for l in lines_of('b809_editions.txt') if l.strip().startswith('SYNTHETIC:')]
    syn_ok = sum(1 for l in syn if l.rstrip().endswith('AS WANTED') and not l.rstrip().endswith('NOT AS WANTED'))
    ppcap = re.findall(CAP_RX, C.rd('b809_PLACE-papers_push-b809-preroot_push_out.txt'))
    erj = json.load(io.open(os.path.join(D, 'b809_errata.json'), encoding='utf-8'))
    llj = json.load(io.open(os.path.join(D, 'b809_ledgerlines.json'), encoding='utf-8'))
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R419)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b809_close.py closing)' % (ACT, now), '',
         '### The ruling (R419), delivered as three files: part 1, 34,129 bytes, sha256 11acb24c41b3646d (data/b809_ferry.txt ; its texts data/b809_texts.txt) ;',
         '### part 2 dated 2026-12-14, the act`s date, 61,313 bytes, b5af7f377feeb464 (data/b809_keys.txt) ; the dating of 2026-12-13 (e039414d8f05523b) not banked.',
         '### The opening row relay 8fe6d961 at %s ; the ceiling 4 h, to %s, the root`s wait apart ((3)(a)) ; the editions by %s ; the last gate to begin by %s ; the close priced to begin by %s ;'
         % (OPENING, CEILING_END, EDITIONS_BY, GATE_BY, CLOSE_BY),
         '### this page at %s, hour %.2f of the clock.' % (now, C.hours(OPENING, now)),
         '### THE HOURS: paused 0.00 (no pause asked) ; the editions written at 04:07:20Z (hour %.2f) and pushed at the papers` first capture %s (hour %.2f) ; the last gate begun at 04:28:56Z (hour %.2f) ;'
         % (C.hours(OPENING, '2026-12-14T04:07:20Z'), ppcap[0] if ppcap else 'NONE', C.hours(OPENING, ppcap[0]) if ppcap else 0.0, C.hours(OPENING, '2026-12-14T04:28:56Z')),
         '### the last entry at 04:39:36Z (hour %.2f) ; no question before the root ; the close begun at %s (hour %.2f), the commit that added the close tools, before any run of them ; the close`s hour %s.' % (
             C.hours(OPENING, '2026-12-14T04:39:36Z'), begun, C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE ROOT`S WAIT, apart from the ceiling by (3)(a): %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'], C.hours(OPENING, rw['ask']), rw['end'], rw['wait'], rw['wait'] / 3600.0))
             if rw and rw['ask'] and rw['end'] else 'NOT ANSWERED'),
         '### THE HOURS RUN, the root`s wait set apart: %.2f of 4 ; paused 0.00.' % (
             C.hours(OPENING, now) - ((rw['wait'] or 0) / 3600.0 if rw and rw['wait'] else 0.0)), '',
         '## (1) b808 AT ITS WEIGHT AND THE CORRIGENDUM (data/b809_corrigendum.txt)', '  ' + C.foot('b809_corrigendum.txt'),
         '  the lines (es), (et) and (eu) entered in this act`s corrigendum bank with the seat`s read beneath each, NOT READ OTHERWISE BY THE BANKS, with corrigenda row (126) ; open to the author`s strike', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 118 KEYS OF PART 2 IN THREE PAPERS, BY GROUP: %s ; IN ALL %d (data/b809_editions.txt)' % (
             ' ; '.join('%s %d' % (GROUPS.get(g, g), n) for g, n in sorted(kk.items(), key=lambda kv: 'FRCV'.find(kv[0]))), sum(kk.values())),
         '    ' + feet('b809_editions.txt')[0] if feet('b809_editions.txt') else '    NO VERDICT LINE',
         '  THE SYNTHETIC ROWS OF (2)(bq), run and printed before the dry run: %d, AS WANTED %d, INSERT-AFTER and REMOVE-LINE among them ; no kind stopped' % (len(syn), syn_ok),
         '  THE LINES OF THE AXIOMS FILE OF (4)(c), THREE AND THE NAMES OF CT-F14: ' + C.foot('b809_axioms_read.txt'),
         '  THE THREE COMPOSITIONS AGAINST THEIR DIGESTS, AND THE THREE EDITIONS (WRITTEN or NOT WRITTEN WITH ITS CAUSE):']
    for p in eds:
        G.append('    %-62s keys %3s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], len(p.get('rows') or []) or p.get('keys'), str(p.get('comp_sha'))[:16],
                                                                      str(p.get('want_sha'))[:16], 'WRITTEN' if p.get('verdict', '').startswith(('EQUAL', 'WRITTEN')) or p.get('comp_sha') == p.get('want_sha') else 'NOT WRITTEN: ' + str(p.get('verdict'))))
    G += ['    ' + (feet('b809_editions.txt')[-1] if feet('b809_editions.txt') else 'NO VERDICT LINE'),
          '  THE REGISTRY ROWS: ' + C.foot('b809_registry.txt'),
          '  THE RE-PIN READER OF (4)(d): ' + C.foot('b809_repin.txt'),
          '  THE BUILDER`S CHECK OF (5): ' + C.foot('b809_builder_check.txt') + ' ; ROWS NAMED 0',
          '  THE THREE GATES, IN (6)`S ORDER, EACH WITH ITS ITEMS (data/b809_gate_read_<key>.txt, the line THE ITEMS):']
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
          '  THE PAPERS ENTERED: %d of 3 (%s) ; CARRIED %d ; the gated repository at %s, %d papers inside, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), ', '.join('%s %s' % (k, 'ADDED' if v == 'ADDED' else 'IN PLACE') for k, v in sorted(en.items(), key=lambda kv: ORDER.index(kv[0]))),
              3 - len(en), (gated['remote'] or 'UNREAD')[:8], len(gtree)),
          '  THE TWO MAPS: REBUILT WHOLE at each entry and at the last, gated %s (Paths to the critical line), by the builders committed there ((6)(g))' % ((gated['remote'] or '')[:8]),
          '  THE TWO LEDGER LINES [L1] AND [L2]: ENTERED at OPEN_TRAILS %s, papers 5ae68516 -- %s' % (
              ', '.join(':%d' % r['ot_line'] for r in llj['rows']), C.foot('b809_ledgerlines.txt')),
          '  THE ENTRIES OF ERRATA: NONE FILED, as (9)(b) says ; THE DATED LINES -- %s' % C.foot('b809_errata.txt'),
          '    the dated lines, one for each edition: %s' % ', '.join('%s :%d' % (r['item'].split()[-1], r['er_line']) for r in erj['rows'] if r['item'].startswith('dated')),
          '  THE CORRIGENDUM LINES (es), (et) AND (eu): ENTERED, as (1) above',
          '  THE THREE ENTRIES OF [W]: BANKED at data/b809_author_words.txt :3 to :5 by tools/standing/append.py at 03:14:27Z, before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b809_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b809_events.txt and the rows after the root) ; defects %d (data/b809_defects.txt and the rows after the root), lettered %s' % (len(ev), len(df), ', '.join(df)),
          '  the seat`s misses: data/b809_misses.txt, items (1) to (3), each carried as (12) below where it asks a later hand', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- each of the three compositions equal to part 2`s digest, no key returned (data/b809_editions.txt) ; a control on seen data, as the ruling says' % (
              'HOLDS' if 'RETURNED UNDER (4)(b) 0 ; RETURNED UNDER (4)(d) 0 ; EDITIONS EQUAL TO PART 2 3' in (feet('b809_editions.txt') or [''])[0] else 'READ BELOW'),
          '  (N2) %s -- the re-pin reader found every row of the Correspondence at v0.60 (data/b809_repin.txt) and the builder in its check mode refused no row of the three (data/b809_builder_check.txt) ; in part a control, the runs tests' % (
              'HOLDS' if 'SAME 110, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0' in C.foot('b809_repin.txt') and 'THE THREE REFUSED 0' in C.foot('b809_builder_check.txt') else 'DOES NOT HOLD'),
          '  (N3) %s -- with the lines of (6)(b) read as it says, the gate printed an item against %d paper(s) of 3 (one at most expected): %s ; entered without a question %d of 3 ; a test' % (
              'HOLDS' if sum(1 for k in ORDER if gi.get(k)) <= 1 and all(gi.get(k) is not None for k in ORDER) else 'DOES NOT HOLD',
              sum(1 for k in ORDER if gi.get(k)), ' ; '.join('%s %s' % (k, gi.get(k)) for k in ORDER), sum(1 for k in ORDER if k in en)),
          '  (N4) %s -- questions put before the root %d in %d call(s) (at most one), headers %s ; commits not at their remote: %s ; the gated entries not at its remote: %s ; the scans: %s ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq <= 1 and 'HOST FORMS 0' in sc else 'READ BELOW', nq, len(qasked),
              ', '.join(h for a in qasked for h in a['headers']) or 'NONE', ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE',
              ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b809 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 3 BY 118 KEYS, EACH AT PART 2`S DIGEST ; RE-PIN 110 OF 110 SAME ; CHECK (5) REFUSED 0 ; GATES 3 READ, ITEMS %d ; '
          'ENTERED %d OF 3 (%d WITHOUT A QUESTION), CARRIED %d ; LEDGER LINES %d ; ERRATA ENTRIES %d, DATED LINES %d ; QUESTIONS %d ; THE PAGE AT HOUR %.2f OF THE CLOCK.**'
          % (sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha')), sum(v or 0 for v in gi.values()), len(en), sum(1 for k in NOQ if k in en), 3 - len(en),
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
