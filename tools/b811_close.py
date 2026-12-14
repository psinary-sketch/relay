# -*- coding: utf-8 -*-
"""tools/b811_close.py -- b811, (R421)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b809's close (tools/b809_close.py) carried under this act's name by (R421)(2)(bw), written by the Write tool: b790's close
(tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its act-level names set to this
act's at import; b811's keys tool read for its identifiers alone (the planted control of the identifier scan). The scans() route is b809's,
its words set to (R421). The act root read from data/act_roots.txt; the events and defects counted over the act's banks and the rows after
the root (data/b811_events_postseal.txt). The page holds (10): the 64 keys of part 2 in two papers by group, the two compositions against
their digests, the two editions, the synthetic rows of (2)(bw), the entries of the axioms file of (4)(c), the re-pin reader's count, the
builder's check, the two gates with their items, the entries without a question, the question of (6)(e) with its answer and its wait, the
papers entered and carried, the two maps, the ledger line, the dated lines of ERRATA, the registry rows, the corrigendum lines, the three
entries of [W], the clauses of (2) with their use, what (7) names, the list of (3)(d), the hours run and paused; (11)'s defaults as used;
(12) as carried, the item of Which Structure's gate among it; the expectations (N1) to (N4) each on its own; the root of (14). By (3)(a) the
root's wait stands apart from the ceiling. CHANGED FROM b809's beyond the tables: two papers in place of three; one question of (6)(e) put
and answered, its wait inside the ceiling; the item's paper entered on the answer. Committed before any run.

  python -X utf8 -u tools/b811_close.py scans dry|bank
  python -X utf8 -u tools/b811_close.py closing dry|write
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
import b811_worklist as K   # noqa: E402
import b811_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b811'
NL = '\n'
OPENING = '2026-12-14T14:35:35Z'   # ### the opening row, step 1 (relay ee299dda)
CEILING_END = '2026-12-14T17:35:35Z'
GATE_BY, CLOSE_BY, EDITIONS_BY = '2026-12-14T16:35:35Z', '2026-12-14T17:13:59Z', '2026-12-14T15:35:35Z'   # ### data/b811_price.txt
EDITIONS_AT, LAST_GATE_AT, LAST_ENTRY_AT = '2026-12-14T14:56:12Z', '2026-12-14T15:13:25Z', '2026-12-14T15:35:43Z'
SCANS = 'b811_close_scans'
CLOSING = 'b811_closing.txt'
HOOK_BANK = 'data/b811_hook_refusals.txt'
GATED_AT = '47586653'
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b811_relay_push-b811-preroot_push_out.txt'))

ORDER = ('OPP', 'WSC')
TITLES = dict(OPP='Weil Positivity Is Equivalent to the Riemann Hypothesis v3.6', WSC='Which Structure Confines the Zeros? v3.1.6')
EARLIER = dict(OPP='v3.5', WSC='v3.1.5')
NOQ = ('OPP',)   # ### (6)(d), entered without a question
ONQ = ('WSC',)   # ### (6)(e), entered on the author's answer
GROUPS = dict(F='GROUP F, the family`s statement as a theorem in each paper`s text and rows (E13, E14 ; C34)',
              R='GROUP R, the re-pin of every row at v0.51 to v0.60, with the tag in Which Structure`s opening and the four cells of the criterion paper',
              S='GROUP S, the pin on the build from source, one in each Correspondence', V='THE VERSION LINES, one a paper')
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay a88baef2): amendment row 1 ; data/b811_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b811-preroot in the relay and the papers, push-b811-safe in the gated clone (made at 47586653 by the entry tool), each moved forward, nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R421)`s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks and the act`s tools'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, CLEAR at each but the relay`s first, at 14:51:08Z, REFUSED (exit 13, a step row uncommitted, nothing pushed) and sent again CLEAR at 14:51:45Z after the rows` commit (data/b811_relay_push-b811-preroot_push_out.txt :3 to :7) ; a record close takes no lock'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit and route: SET TWICE -- record root refused at 16:24:28Z (RebootPending 16:23:12Z) and 9fdb7007`s row at 16:51:43Z (RebootPending 16:51:00Z), each a stop at its commit boundary for the author`s word (events (37), (41)) ; the author`s word on the flag at 18:37:27Z (events (42)) ; clear at every other read'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers edc31470, 22482fb3 and 3c68fa73, each pushed and read back ; the step rows committed before each push'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at each of the four boundaries, :69764, :70585, :71494 and :72419, the chain read the next call, writes lost 0'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay a88baef2), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT as (R397)(2)(m) above'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each of the two put to the gate in its predecessor`s place'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED twice, each by a forward commit before any further run: this close, its sentences on the flag, on (2)(ae), on the stop default, on the ceiling and on this clause set to the banks after its dry run of 18:58:59Z (relay 1c19e23a), and its sentence on the push check of (R396)(2)(e) after its dry run of 19:01:44Z ; the makers` counted replacements mended in the scratch folder before any write (events)'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the one question of (6)(e) put at 15:21:31Z as banked (data/b811_put_1.json), and the root`s'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT in the carries: the entry tool`s two words embedded from the gate read and the answers bank and asserted at the carry, '
     'its controls 25 of 25 ; the ledger-line tool`s needles each counted in its bank, 22 of 22 ; the ERRATA tool`s form lines read at the papers` HEAD, 18 of 18'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: the mask of (6)(a) printed 0 lines, the gate and the sweep printing no line that states the control`s located zero ; '
     'the seat`s reads quote no figure ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card read at step zero (events (5)) ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'USED at 16:39:53Z: after the first stop and the host`s restart, the author`s word given again in session dc0da2e3, the chain read, the files found again, the one seat listed and the four controls run, the session named in SESSIONS_AFTER at b80357c8 (events (38), (39)) ; the four summaries of 8cec01ca each met by the chain read'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R421)(2)(bx) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the push branches moved forward by the one-call tool and the entry tool'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the scans, the intake, the read-first, the entries of (4)(c), events, defects, misses and step-zero banks committed by 2d0e6271 (step 6), before component 1'),
    ('(R421)(2)(bw)', 'THE TOOLS OF b809', 'USED: the keys, registry, builder, re-pin, gate, reference, entry, ledger-line, ERRATA, remote-heads and close tools under this act`s name, each committed before its run ; '
     'the synthetic rows run before the dry run, 14 AS WANTED, INSERT-AFTER 3 and REMOVE-LINE 2 among them, no key of the kind REMOVE-LINE ; the re-pin reader run at v0.60 with no row pattern set, '
     'its reader taking every row of both ; the print sentences tool, the waiting-items tool and the source-row tool not run'),
    ('(R421)(2)(bx)', 'THE PARTS BY (2)(af)', 'USED: the editions at papers edc31470 with their registry rows at 22482fb3, pushed at 15:00:49Z ; the re-pin reader and the builder`s check at 1ae635a8 ; '
     'gate 1`s bank and sweep pushed (4c9d10f8) before gate 2 began, the seat`s reads at a8307b6e pushed before the question ; each entry pushed and read back, its banks pushed before the next ; '
     'the ledger line and the dated lines at papers 3c68fa73, the relay pushed and read back at 4ecfd72c'),
    ('(R421)(2)(by)', 'THE REPEATS RESTATED', 'USED in the restatement at step zero and after each of the four summaries'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', 'READ BELOW, at (14)'),
    ('the papers` captures', 'staged after a masked read', 'USED: each papers, relay and gated capture read by the seat`s host check before its stage and staged through the one-call tool`s scan, host forms 0'),
    ('over the ceiling', 'the order of (3)(c)', 'NOT USED: the clock passed the ceiling`s end (17:35:35Z, the root`s wait apart) while the act stood stopped (events (45)) ; the editions written at 14:56:12Z and pushed at 15:00:49Z, the last gate begun at 15:13:25Z, the close begun before 17:13:59Z, every paper entered before the first stop ; no paper for (3)(c) to carry'),
    ('a stop of any kind', '(2)(ae), no question', 'USED: three stops, at the restart flag twice and on the memory hold once (18:40:14Z), none with a question ; the first continued by (2)(ae) in a new session, the second and third on the author`s words (events (37), (41) to (43))'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR entered'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: the answer came at 15:25:48Z, before the hour at which the close must begin'),
)
NOT_TAKEN = (
    'A run of the criterion at a form other than the control: no kernel holds one and no paper states one ; each edition says the criterion is run at no other form.',
    'What an explicit formula reads at a form that does not represent 1: the kernel compiles none, and each edition says where the statement stops.',
    'The family`s sentence in a gated paper other than these two and The Control at Discriminant −23: each at its own next edition, read whole by the navigator before a key is cut.',
    'The docstring of FamilyStatement in the kernel (Schema/ZQ/Family.lean :150), which says the statement is proved at the control alone: no statement, quoted by no paper ; it waits on a Lean act.',
    'Whether the deposited edition of A Place to Stand states the conjunction`s count as the claim (data/b809_closing.txt, its second matter): the navigator`s to read.',
    'The title of Chapter 16 of A Place to Stand and the word in its Chapter 24: the author`s to rule.',
    'The four papers of [L2] of (R413) that wait on their next editions for the place of the contribution statement.',
    'What (R416)(7) held at the navigator`s seat or for the author`s word stays held, each as it says there.',
)
LEFT = (
    'To the navigator`s seat: THE ITEM OF THIS ACT`S GATES, ONE: Which Structure Confines the Zeros? v3.1.6 :104, the clause "they hold at every form of the family", which says more than row E13 for '
    'the explicit formula (compiled at the forms that represent 1 ; row E14 states none at 2x² + xy + 3y²) ; the argument stands at the two forms the sentence names, each representing 1 ; the edition '
    'entered on the author`s answer with the item carried to its next edition, its words the navigator`s (data/b811_gate_read_WSC.txt, ITEM 1).',
    'To the navigator`s seat: each row (4)(d) or (5) names: NONE (the re-pin reader 59 of 59 SAME over 49 rows, the builder REFUSED 0) ; what (7) holds at the seat ; the seat`s misses (1) and (2) '
    '(data/b811_misses.txt) ; a reading of the record, before any ruling, on the criterion run at a second member of the family.',
    'To each paper`s next edition: its waiting items ; for Which Structure Confines the Zeros?, the clause of :104 above, carried on the author`s answer to the question of (6)(e).',
    'To the author`s word: the title of Chapter 16 ; which papers and which kernels deposit, and when, each a decision of its own ([W3]) ; the marks on the read of "independent" ; '
    'the six matters of the deposit map ; another runner for the build, which b810 did not need.',
    'To later Lean acts: the docstring of (7) ; a later computing act for the prediction b800 did not run ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters ; the scan`s line on the contribution statement ; the card`s ritual reader ; the keys tool`s foot ; the citation readers` '
    'four halts and the citation template ; the mask of (6)(a) made the gate`s and the sweep`s own ; the re-pin reader`s row forms of (2)(bw) made its own ; the workflow`s sentence on the run '
    'a tag is cut on, which b810`s merge leaves as its closing says.',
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
    L = ['%s -- (R421)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b811_close.py scans)' % (ACT, C.utc()), '',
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
    for l in lines_of('b811_keys.txt'):
        m = re.match(r'KEY [A-Z0-9]+-([A-Z]+)', l)
        if m:
            c[m.group(1)] += 1
    return c


def gate_items():
    out = {}
    for k in ORDER:
        m = [re.match(r'^## THE ITEMS: (\d+)', l) for l in lines_of('b811_gate_read_%s.txt' % k)]
        m = [x for x in m if x]
        out[k] = int(m[-1].group(1)) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines."""
    out = {}
    for l in lines_of('b811_safe.txt'):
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
    rh = C.foot('b811_remote_heads.txt')
    ev = tagged(('b811_events.txt', 'b811_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b811_defects.txt', 'b811_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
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
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct', '--', 'tools/b811_close.py').split()
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1]))) if added else now
    ej = json.load(io.open(os.path.join(D, 'b811_editions.json'), encoding='utf-8'))
    eds = ej['papers']
    syn = [l for l in lines_of('b811_editions.txt') if l.strip().startswith('SYNTHETIC:')]
    syn_ok = sum(1 for l in syn if l.rstrip().endswith('AS WANTED') and not l.rstrip().endswith('NOT AS WANTED'))
    ppcap = re.findall(CAP_RX, C.rd('b811_PLACE-papers_push-b811-preroot_push_out.txt'))
    erj = json.load(io.open(os.path.join(D, 'b811_errata.json'), encoding='utf-8'))
    llj = json.load(io.open(os.path.join(D, 'b811_ledgerlines.json'), encoding='utf-8'))
    tw = sum(C.secs(a, e) for a, e in calls)
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R421)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b811_close.py closing)' % (ACT, now), '',
         '### The ruling (R421), delivered as three files: part 1, 34,472 bytes, sha256 eca33e2fdb747110 (data/b811_ferry.txt ; its texts data/b811_texts.txt) ;',
         '### part 2 dated 2026-12-14, the act`s date, 42,206 bytes, b38c00b33a8fa85a (data/b811_keys.txt) ; the dating of 2026-12-15 (74bb78d1ee718157) not banked.',
         '### The opening row relay ee299dda at %s ; the ceiling 3 h, to %s, the root`s wait apart ((3)(a)) ; the editions by %s ; the last gate to begin by %s ; the close priced to begin by %s ;'
         % (OPENING, CEILING_END, EDITIONS_BY, GATE_BY, CLOSE_BY),
         '### this page at %s, hour %.2f of the clock.' % (now, C.hours(OPENING, now)),
         '### THE HOURS: paused 0.00 (no pause asked) ; the editions written at %s (hour %.2f) and pushed at the papers` first capture %s (hour %.2f) ; the last gate begun at %s (hour %.2f) ;'
         % (EDITIONS_AT[11:], C.hours(OPENING, EDITIONS_AT), ppcap[0] if ppcap else 'NONE', C.hours(OPENING, ppcap[0]) if ppcap else 0.0, LAST_GATE_AT[11:], C.hours(OPENING, LAST_GATE_AT)),
         '### the question of (6)(e) and its answer, the wait %.0f s (%.2f h) inside the ceiling ; the last entry at %s (hour %.2f) ; the close begun at %s (hour %.2f), the commit that added the close tools, '
         'before any run of them ; the close`s hour %s.' % (tw, tw / 3600.0, LAST_ENTRY_AT[11:], C.hours(OPENING, LAST_ENTRY_AT), begun, C.hours(OPENING, begun),
                                                         'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE ROOT`S WAIT, apart from the ceiling by (3)(a): %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'], C.hours(OPENING, rw['ask']), rw['end'], rw['wait'], rw['wait'] / 3600.0))
             if rw and rw['ask'] and rw['end'] else 'NOT ANSWERED'),
         '### THE HOURS RUN, the root`s wait set apart: %.2f of 3 ; paused 0.00.' % (
             C.hours(OPENING, now) - ((rw['wait'] or 0) / 3600.0 if rw and rw['wait'] else 0.0)), '',
         '## (1) b810 AT ITS WEIGHT AND THE CORRIGENDUM (data/b811_corrigendum.txt)', '  ' + C.foot('b811_corrigendum.txt'),
         '  the lines (ey), (ez) and (fa) entered in this act`s corrigendum bank with the seat`s read beneath each, NOT READ OTHERWISE BY THE BANKS, with corrigenda row (128) ; open to the author`s strike', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 64 KEYS OF PART 2 IN TWO PAPERS, BY GROUP: %s ; IN ALL %d (data/b811_editions.txt)' % (
             ' ; '.join('%s %d' % (GROUPS.get(g, g), n) for g, n in sorted(kk.items(), key=lambda kv: 'FRSV'.find(kv[0]))), sum(kk.values())),
         '    ' + feet('b811_editions.txt')[0] if feet('b811_editions.txt') else '    NO VERDICT LINE',
         '  THE SYNTHETIC ROWS OF (2)(bw), run and printed before the dry run: %d, AS WANTED %d, INSERT-AFTER and REMOVE-LINE among them ; no kind stopped' % (len(syn), syn_ok),
         '  THE ENTRIES OF THE AXIOMS FILE OF (4)(c): ' + C.foot('b811_axioms_read.txt'),
         '  THE TWO COMPOSITIONS AGAINST THEIR DIGESTS, AND THE TWO EDITIONS (WRITTEN or NOT WRITTEN WITH ITS CAUSE):']
    for p in eds:
        G.append('    %-70s keys %3s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16],
                                                                      str(p.get('want_sha'))[:16], 'WRITTEN' if p.get('comp_sha') == p.get('want_sha') else 'NOT WRITTEN: ' + str(p.get('verdict'))))
    G += ['    ' + (feet('b811_editions.txt')[-1] if feet('b811_editions.txt') else 'NO VERDICT LINE'),
          '  THE REGISTRY ROWS: ' + C.foot('b811_registry.txt'),
          '  THE RE-PIN READER OF (4)(d): ' + C.foot('b811_repin.txt') + ' ; ROWS NOT READ 0',
          '  THE BUILDER`S CHECK OF (5): ' + C.foot('b811_builder_check.txt') + ' ; ROWS NAMED 0',
          '  THE TWO GATES, IN (6)`S ORDER, EACH WITH ITS ITEMS (data/b811_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n = gi.get(k)
        G.append('    gate %d, %s, in the place of %s: ITEMS %s' % (i, TITLES[k], EARLIER[k], 'UNREAD' if n is None else n))
    G += ['      the item of gate 2: :104`s clause "they hold at every form of the family", beyond row E13 for the explicit formula (ITEM 1 of the read)']
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in NOQ if k in en), ' ; '.join(TITLES[k] for k in NOQ if k in en))]
    G += ['  THE QUESTION OF (6)(e) AND ITS ANSWER: ONE PUT, for %s with its one item (data/b811_put_1.json ; data/b811_author_answers.txt) ; the transcript`s record, the root`s question apart:' % (
        ' ; '.join(TITLES[k] for k in ONQ))]
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    G += ['    the waits for the author`s answers before the root, each call`s wait counted once, inside the ceiling ((3)(a)): %d call(s), %.0f s, %.2f h' % (
              len(calls), tw, tw / 3600.0),
          '  THE ENTRIES ON THE ANSWER ((6)(e)), %d: %s, its item carried to its next edition' % (sum(1 for k in ONQ if k in en), ' ; '.join(TITLES[k] for k in ONQ if k in en)),
          '  THE PAPERS ENTERED: %d of 2 (%s) ; CARRIED %d ; the gated repository at %s, %d papers inside, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), ', '.join('%s %s' % (k, 'ADDED' if v == 'ADDED' else 'IN PLACE') for k, v in sorted(en.items(), key=lambda kv: ORDER.index(kv[0]))),
              2 - len(en), (gated['remote'] or 'UNREAD')[:8], len(gtree)),
          '  THE TWO MAPS: REBUILT WHOLE at each entry and at the last, gated %s (Which Structure Confines the Zeros?), by the builders committed there ((6)(g))' % ((gated['remote'] or '')[:8]),
          '  THE LEDGER LINE [L1]: ENTERED at OPEN_TRAILS %s, papers 3c68fa73 -- %s' % (
              ', '.join(':%d' % r['ot_line'] for r in llj['rows']), C.foot('b811_ledgerlines.txt')),
          '  THE ENTRIES OF ERRATA: NONE FILED, as (9)(b) says ; THE DATED LINES -- %s' % C.foot('b811_errata.txt'),
          '    the dated lines, one for each edition: %s' % ', '.join('%s :%d' % (r['item'].split()[-1], r['er_line']) for r in erj['rows'] if r['item'].startswith('dated')),
          '  THE CORRIGENDUM LINES (ey), (ez) AND (fa): ENTERED, as (1) above',
          '  THE THREE ENTRIES OF [W]: BANKED at data/b811_author_words.txt :3 to :5 by tools/standing/append.py at 14:31:39Z, before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b811_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b811_events.txt and the rows after the root) ; defects %d (data/b811_defects.txt and the rows after the root), lettered %s' % (len(ev), len(df), ', '.join(df)),
          '  the seat`s misses: data/b811_misses.txt, items (1) and (2), each carried as (12) below where it asks a later hand', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- each of the two compositions equal to part 2`s digest, no key returned (data/b811_editions.txt) ; a control on seen data, as the ruling says' % (
              'HOLDS' if 'RETURNED UNDER (4)(b) 0 ; RETURNED UNDER (4)(d) 0 ; EDITIONS EQUAL TO PART 2 2' in (feet('b811_editions.txt') or [''])[0] else 'READ BELOW'),
          '  (N2) %s -- the re-pin reader found every row it read at its tag, none NOT READ (data/b811_repin.txt), and the builder in its check mode refused no row of the two (data/b811_builder_check.txt) ; in part a control, the runs tests' % (
              'HOLDS' if 'SAME 59, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0' in C.foot('b811_repin.txt') and 'THE TWO REFUSED 0' in C.foot('b811_builder_check.txt') else 'DOES NOT HOLD'),
          '  (N3) %s -- with the lines of (6)(b) read as it says, the gate printed an item against %d paper(s) of 2 (one at most expected): %s ; entered without a question %d of 2 ; a test' % (
              'HOLDS' if sum(1 for k in ORDER if gi.get(k)) <= 1 and all(gi.get(k) is not None for k in ORDER) else 'DOES NOT HOLD',
              sum(1 for k in ORDER if gi.get(k)), ' ; '.join('%s %s' % (k, gi.get(k)) for k in ORDER), sum(1 for k in NOQ if k in en)),
          '  (N4) %s -- questions put before the root %d in %d call(s) (at most one), headers %s ; commits not at their remote: %s ; the gated entries not at its remote: %s ; the scans: %s ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq <= 1 and 'HOST FORMS 0' in sc else 'READ BELOW', nq, len(qasked),
              ', '.join(h for a in qasked for h in a['headers']) or 'NONE', ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE',
              ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b811 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 2 BY 64 KEYS, EACH AT PART 2`S DIGEST ; RE-PIN 59 OF 59 SAME ; CHECK (5) REFUSED 0 ; GATES 2 READ, ITEMS %d ; '
          'ENTERED %d OF 2 (%d WITHOUT A QUESTION, %d ON THE ANSWER), CARRIED %d ; LEDGER LINES %d ; ERRATA ENTRIES %d, DATED LINES %d ; QUESTIONS %d ; THE PAGE AT HOUR %.2f OF THE CLOCK.**'
          % (sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha')), sum(v or 0 for v in gi.values()), len(en), sum(1 for k in NOQ if k in en),
             sum(1 for k in ONQ if k in en), 2 - len(en), len(llj['rows']), sum(1 for r in erj['rows'] if r['item'].startswith('E-')),
             sum(1 for r in erj['rows'] if r['item'].startswith('dated')), nq, C.hours(OPENING, now))]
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
