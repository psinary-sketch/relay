# -*- coding: utf-8 -*-
"""tools/b800_close.py -- b800, (R410)(2): THE RECORD CLOSE, AND THE COUNT OF (9).

b799's close (tools/b799_close.py) carried under this act's name by (R410)(2)(ap): its imports, its route `scans` and its helpers taken with
each replacement counted (scratch mk_close800.py), its head, its tables and its page written again for this act's count of (9); b790's close
(tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its act-level names set to this
act's at import; b790's keys tool read for its identifiers alone. b799's readers of a build (the prints, the dispatches, the kernel's
read-backs, the files' lines) are not carried: this act builds nothing ((R410)(14)). The page holds (9): the bank of [P] with its commit and
the earliest run after it; each tool with its commit and its earliest run; the controls, each with its printed result at each run; the
timings of PART C; the units of each run with their dispositions; the five scores; the figures printed BESIDE; the five entries of FINDINGS
and the line of OPEN_TRAILS, each with its line and its read-back; the corrigendum; the four entries of [W]; the places where the seat's
reading differed from [P]; the notes of [P] marked as the navigator's, each with its disposition; the clauses of (2) with their use; the list
of (3)(d); the hours run to the root's question by run, paused, and the root's wait apart. (10)'s defaults as used; (11) as carried; the
expectations (N1) to (N5) each on its own; the root of (13). Committed before any run.

  python -X utf8 -u tools/b800_close.py scans dry|bank
  python -X utf8 -u tools/b800_close.py closing dry|write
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
import b800_worklist as K   # noqa: E402
import b790_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b800'
NL = '\n'
OPENING = '2026-12-12T04:07:22Z'   # ### the opening row, step 1 (relay 36644392)
CEILING_H = 8.64                   # ### data/b800_price.txt: the ruling's 8 h, the seat's table 8.64 h by (3)(a), ending 12:45:46Z before the root's wait
PC_BY, LINES7_BY = '2026-12-12T10:07:22Z', '2026-12-12T11:33:46Z'   # ### data/b800_price.txt: (P-c) begun by hour 6.00, the lines of (7) by hour 7.44
SCANS = 'b800_close_scans'
CLOSING = 'b800_closing.txt'
HOOK_BANK = 'data/b800_hook_refusals.txt'
GATED_AT = '6cb5f3f1'
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
C.push_captures = lambda: re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', C.rd('b800_relay_push-b800-preroot_push_out.txt'))

# ### the tools of the act: (tool, its commit before its run, its mends, its earliest run and where it is banked)
TOOLS = (
    ('tools/b800_price.py', '3cde08ee', 'none', 'its one run, the price table, committed at 8189f613 (step 5)'),
    ('tools/b800_pencil.py', '5e84ea68', '25981230 (a parenthesis, before any run), f712576d ((T-4)), 5c390225 ((T-5)), 24d6c6b9, 3ddcf847 and fe42a873 '
     '((D-2)), the routes pd_check at 8240c6dd and pc_reach at d281c25c, each committed before its run',
     'its earliest run (T-3) at 05:02:41Z over 25981230, banked with the controls at 50e0b21d'),
    ('tools/b800_ledgers.py', '7ec83df6', 'none', 'its dry run at 07:24:32Z, its write at 07:24:39Z, its readback at 07:27:52Z, banked at 0e26bd83'),
    ('tools/b800_remote_heads.py', '7ec83df6', 'none', 'its read before the root, banked with the pre-root banks'),
    ('tools/b800_close.py', 'the commit that added it (below)', 'as the rows after the root say', 'its scans before the root, banked with the pre-root banks'),
    ('tools/b800_onset.py', 'NOT WRITTEN', '-', 'NOT RUN: the reach read of (P-c) closed it ((5) PART A: "Where the reach read of (P-c) allows a run")'),
    ('tools/b800_worklist.py, tools/b800_address_scan.py, tools/b800_prepaths.py', 'the opening row 36644392', 'the worklist\'s stubs filled before it (defect (a))',
     'carried by tools/standing/fold.py carry at step zero, run by the one-call tool at each commit'),
)
# ### the hours of each run, from the events bank (24) to (28): (run, begun, scored, the hours used, the share)
RUNS = (('(P-e)', '05:21Z', '06:14:18Z', 0.88, 1.0), ('(P-b)', '06:15Z', '06:40:08Z', 0.43, 2.0), ('(P-a)', '06:41Z', '06:47:59Z', 0.13, 0.5),
        ('(P-d)', '06:49Z', '07:05:44Z', 0.36, 1.5), ('(P-c)', '07:13Z', '07:14:15Z', 0.02, 0.5))
# ### the notes of [P] marked as the navigator's, each with its disposition ((9))
NOTES = (
    ('[P](0)', 'the genus products, THE NAVIGATOR\'S TABLE', 'CHECKED AND USED: (T-3) at all eighteen fields, two fundamental discriminants of each product, no row struck '
     '(data/b800_pencil_controls.txt :3 to :21)'),
    ('[P](0)', 'the tolerances of the trace, the navigator\'s figures for the seat to take or change (0.005 for the real part, one part in a hundred for t*)',
     'CHECKED AND USED, the real part\'s tightened: 0.001 for the real part, t* within one part in a hundred or 1e-4, the least step 1e-11, committed '
     'at 5e84ea68 before any trace (tools/b800_pencil.py :18 to :21)'),
    ('[P](e)', 'THE NAVIGATOR\'S READING of how far to search, 8 times the root of |D| or height 40', 'CHECKED AND USED: each of the eighteen lowest '
     'pairs found in the band that holds it, none at the cap (data/b800_pe.txt)'),
    ('[P](e)', 'THE NAVIGATOR\'S READING of the call\'s words and its data read since', 'CHECKED AND USED: the bounds of 20 November unmoved ; the entry of '
     'FINDINGS says what was seen and when, and the forecast REFUTED stated before the run'),
    ('[P](a)', 'THE NAVIGATOR\'S READING of a least count of five qualifying pairs', 'CHECKED AND USED: 24 qualify'),
    ('[P](d)', 'THE NAVIGATOR\'S READING of the room through the births', 'CHECKED AND USED: room+(T) and room-(T) the least |t*| on each side among the '
     'births below T, and the entry says so'),
    ('[P](d)', 'note (i), the zeros of zeta_K to 445 by Arb, complete by their counts', 'CHECKED AND USED: of zeta 232, of L(s, chi_-23) 453 against '
     'theta(445)/pi + S(445), COMPLETE (data/b800_pd.txt :3)'),
    ('[P](d)', 'notes (ii) to (iv), one value of R at each midpoint, the turning points refined in order, the other intervals by the Wronskian\'s sign',
     'CHECKED AND STRUCK: (D-2) failed three times ; the seat\'s probe found an interval with no pole where R turns three times and an interval holding '
     'three poles where bisection on the ends\' signs finds one ; in their place every interval on a grid of steps at most 0.05, committed at fe42a873 '
     'before any datum of (P-d) (events (21))'),
    ('[P](c)', 'THE NAVIGATOR\'S READING of the ladder', 'NOT MET: no onset computed'),
    ('[P](c)', 'line (iii) of the reach read, THE NAVIGATOR\'S ESTIMATE', 'CHECKED AND USED: printed in the reach read with the seat\'s arithmetic beside it, '
     'radii 31, 62 and 155 at d = 0.1, 0.05 and 0.02 (data/b800_pc.txt :5)'),
    ('the ferry', 'whether b667\'s engine carries the principal form of an even discriminant', 'CHECKED: it does not ; at the seven even fields '
     'zeta_K + G in balls, as [P](e) says and the misses bank names (data/b800_misses.txt (1))'),
)
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 5f641677): amendment row 1 ; data/b800_remote_heads.txt read in the post-push suite\'s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b800-preroot in the relay and the papers, moved forward, nothing deleted ; no kernel push'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist\'s constants set to (R410)\'s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat\'s probes and makers in the scratch folder (probe800d.py, rho800.py and the '
     'carries) ; the tool\'s unit files are the banks of (5) PART D'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push ; it refused once with nothing '
     'pushed, a step row uncommitted (data/b800_defects.txt (i))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER\'S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST\'S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(i)', 'A RUN\'S BANK APPENDED AND COMMITTED AT EACH UNIT', 'USED: (P-e) at each field, (P-b) at each call of four, (P-d) at each of its two '
     'calls ; (P-a) banked in one call and committed after it, its unit the call (events (26)) ; no stop, so no unit read again'),
    ('(R397)(2)(j)', 'INSIDE A RUN NO QUESTION', 'USED: no question put inside a run'),
    ('(R397)(2)(l)', 'THE PAPERS\' COMMITS', 'USED: papers dfdd6649, its step row committed before the push, pushed and read back'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'BROKEN at boundaries :19374, :20258 and :21268 (data/b800_defects.txt (c), (f), (h)) ; '
     'KEPT at :22641 ; the restatement made after the chain read each time, before the next write'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 5f641677), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: tools/b800_pencil.py mended forward six times and given two routes, each before its next run '
     '(TOOLS above) ; no pushed commit rewritten'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL\'S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the ledger tool\'s dry 15 of 15 before its write ; this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO\'S FIGURE', 'KEPT: heights to the unit and real parts to four places in every bank\'s summary, '
     'ledger line and this page ; the unit files quoted nowhere ; the ledger tool\'s control on five places'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; [U3] not met at a step ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R410)(2)(aq) below ; the pre-root banks pushed before the root\'s question'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed at 5afd30d9 and pushed with their step rows at e9375b86, before component 1'),
    ('(R410)(2)(ap)', 'THE TOOLS', 'USED: b799\'s price tool, ledger tool, remote-heads reader and close under this act\'s name, each committed before its run ; '
     'the ledger tool\'s two routes carried from b789\'s, with b799\'s readback ; tools/b789_lowest_pair.py imported unedited by the new tool'),
    ('(R410)(2)(aq)', 'THE PARTS BY (2)(af)', 'USED: step zero pushed at e9375b86, the readings at d7e16cd3, the tools and controls at fff8917a, (P-e) at '
     'f1301731, (P-b) at 8b6ea71e, (P-a) at d303730a, (P-d) and (P-c) at bb4849c7, the lines of (7) with the pre-root banks'),
    ('(R410)(2)(ar)', 'THE REPEATS OF b799, RESTATED', 'USED: restated, numbered, at step zero and after each summary (events (11), (17), (23) and the rows after them)'),
)
DEFAULTS = (
    ('the root\'s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers\' captures', 'staged after a masked read', 'USED: the papers\' push capture read before its stage, the repository and the account by role'),
    ('the end of a share or the hour of (3)(b)', 'the default of (3)(c)', 'NOT USED: each run scored inside its share ; (P-c) begun at hour 3.09 (events (28)), before '
     + PC_BY + ' ; the lines of (7) begun at 07:23:36Z (hour 3.27, the carried tools\' commit 7ec83df6), before ' + LINES7_BY),
    ('inside a run', '(R397)(2)(j)', 'USED: no question'),
    ('a control that fails', 'PART B', 'USED: (T-5) failed once and (D-2) three times, each before any datum it guards, each mended forward and AS WANTED '
     'before its run went on ; no prediction closed NOT RUN by a control'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: none met'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close\'s words, an event, no question', 'NOT USED: the card\'s NOT CLEAR at step zero named its ritual, not [U3] (events (4))'),
    ('a term of the bank read two ways', '(4), the bank\'s words, no question', 'NOT USED: no term read otherwise than [P] (data/b800_readings_gates.txt)'),
)
LEFT = (
    'To the build\'s next act, on the author\'s word at b799\'s root ([W1]) and the author\'s answer at this act\'s root (12:43:18Z, the recommended option): '
    'T1-d of the plan, under (R411), from v0.54.',
    'To a later computing act, under a reading of its own: (P-c), closed NOT RUN by its reach, with the route its entry names, a route for the Weil form of a '
    'member by that member\'s zeros, which rests on a list of a general member\'s zeros and so on the count T1-c compiled for the family of forms and on its '
    'counterpart for the pencil, which no kernel holds.',
    'To the navigator\'s seat: the price of each run beside its share ((P-e) 0.88 h of 1, (P-b) 0.43 of 2, (P-a) 0.13 of 0.5, (P-d) 0.36 of 1.5, (P-c) its reach '
    'read alone) ; no place where the seat\'s reading differed from [P] ; the grid of (P-d) in the place of notes (ii) to (iv), with the two cases (D-2) found ; '
    'the keys for the homes below.',
    'To a later papers act, on the author\'s word, none written here: for (P-b), (P-d) and (P-e), a sentence beside "Where the meeting points are" in Simplicity '
    'of Riemann Zeros, and for (P-e) also beside The mechanism in Which Structure Confines the Zeros? ; for (P-a), beside the located zero in The Control at '
    'Discriminant −23 ; for (P-c), beside The figure in Which Structure Confines the Zeros?.',
    'To each paper\'s next edition: its waiting items.',
    'To the author\'s word: which papers and which kernels deposit, and when, each a decision of its own ([W4]).',
    'To later Lean acts: the acts of the plan from T1-d on ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: what b799\'s closing carries to it ([U3] and the eight letters, the scan\'s line on the contribution statement, the card\'s '
    'ritual reader, the keys tool\'s foot), with the four shapes its citation check halted on (b799\'s defect (f)).',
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
    L = ['%s -- (R410)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b800_close.py scans)' % (ACT, C.utc()), '',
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

def rows_of(name, rx):
    return [m for m in (re.match(rx, l) for l in lines_of(name)) if m]


def controls():
    """{key: [verdict, ...]} in the order the controls bank prints them."""
    out = {}
    for m in rows_of('b800_pencil_controls.txt', r'^## \(([TAD]-\d)\) (AS WANTED|FAILED)(?: ; \d+ s)?$'):
        out.setdefault(m.group(1), []).append(m.group(2))
    return out


def scores():
    return dict((m.group(1), (m.group(2), m.group(3))) for m in rows_of('b800_scores.txt', r'^\((P-[a-e])\) (HELD|REFUTED|NOT RUN): (.*) \| (\S+)$'))


def score_at(k):
    m = [x for x in rows_of('b800_scores.txt', r'^\((P-[a-e])\) .* \| (\S+)$') if x.group(1) == k]
    return m[-1].group(2) if m else ''


def readback():
    rb = rows_of('b800_ledgers_readback_c4.txt', r'^  \[(\S+)\] \| (\S+) \| :(\d+) \| (.+)$')
    return [(m.group(1), m.group(2), int(m.group(3)), m.group(4)) for m in rb]


def step_time(c8):
    return step_at(commit=c8)


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b800_remote_heads.txt')
    ev = tagged(('b800_events.txt', 'b800_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b800_defects.txt', 'b800_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    nq = sum(len(a['headers']) for a in qasked)
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct %h', '--', 'tools/b800_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    close_commit = added[-1][1][:8] if added else 'NOT COMMITTED'
    CT = controls()
    SC = scores()
    RB = readback()
    pe = rows_of('b800_pe.txt', r'^field (-\d+) \| (FINISHED|NOT TRACED|BEYOND REACH|NOT REACHED) \| .*\| (TRACED|NOT TRACED) \| .*'
                                r'the lowest zero of zeta a parent: (YES|NO) \| BESIDE: ratio ([\d.]+) ; (.*) \| (\S+)$')
    pb = rows_of('b800_pb.txt', r'^pair (off\d+) \| height (\d+), .* \| (TRACED|NOT TRACED)\b.*$')
    pa = rows_of('b800_pa.txt', r'^pair (off\d+) \| height (\d+), [^|]* \| (QUALIFYING|NOT QUALIFYING|LEFT OUT)\b.*$')
    pd = [l for l in lines_of('b800_pd.txt') if l.startswith('## ')]
    pc = [l for l in lines_of('b800_pc.txt') if l.startswith('## ')]
    t2 = [l for l in lines_of('b800_pencil_controls.txt') if l.startswith('## (T-2) -24')]
    traced = sum(1 for m in pe if m.group(3) == 'TRACED') + sum(1 for m in pb if m.group(3) == 'TRACED')
    begun_tr = len(pe) + len(pb)
    t1 = [l for l in lines_of('b800_pencil_controls.txt') if l.startswith('## (T-1) -23')]
    ctl_tr = '(T-1) %s, (T-2) %s' % ('TRACED' if t1 and '; TRACED ;' in t1[-1] else 'READ ABOVE', 'TRACED' if t2 and '| TRACED |' in t2[-1] else 'READ ABOVE')
    finals = dict((k, v[-1]) for k, v in CT.items())
    fails = ', '.join('%s %d' % (k, v.count('FAILED')) for k, v in CT.items() if 'FAILED' in v) or 'none'
    t_read, t_pencil, t_first = step_time('60e72140'), step_time('5e84ea68'), '2026-12-12T05:02:41Z'
    t_ledc, t_ledrun = step_time('7ec83df6'), '2026-12-12T07:24:32Z'
    t_close = begun
    n1 = bool(t_read and t_pencil and C.ts(t_read) < C.ts(t_pencil) < C.ts(t_first) and C.ts(t_read) < C.ts(t_ledc) < C.ts(t_ledrun))
    four = ('P-e', 'P-b', 'P-a', 'P-d')
    n3 = all(k in SC and SC[k][0] in ('HELD', 'REFUTED') and C.ts(score_at(k)) < C.ts('2026-12-12T12:45:46Z') for k in four)
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R410)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b800_close.py closing)' % (ACT, now), '',
         '### The ruling (R410), delivered as one file, 54,520 bytes, sha256 5a415055d6fd4777 (data/b800_ferry.txt ; its texts data/b800_texts.txt).',
         '### The opening row relay 36644392 at %s ; the ceiling 8.64 h by the seat\'s table ((3)(a), data/b800_price.txt), to 12:45:46Z before the root\'s wait ;' % OPENING,
         '### (P-c) to begin by %s and the lines of (7) by %s ; this page at %s, hour %.2f of the clock, %.2f with the root\'s wait set apart.' % (
             PC_BY, LINES7_BY, now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root\'s question %.2f ; paused 0.00 (no pause asked) ; the root\'s wait %s, apart ; by run, below ; the close '
         'begun at %s (hour %.2f), the commit that added the close tool, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
             begun, C.hours(OPENING, begun)), '',
         '## (1) b799 AT ITS WEIGHT AND THE CORRIGENDUM (data/b800_corrigendum.txt)', '  ' + C.foot('b800_corrigendum.txt'),
         '  the line (ee) entered in this act\'s corrigendum bank with the seat\'s read beneath it, with corrigenda row (117) ; in no ledger of the papers ; '
         'open to the author\'s strike', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT',
         '  THE BANK OF [P]: data/b800_readings.txt, committed by itself at relay 60e72140 (%s), both gates at 0eea184c (data/b800_readings_gates.txt: %s) ; '
         'the earliest run after it: (T-3) of tools/b800_pencil.py at %s' % (t_read, C.foot('b800_readings_gates.txt').replace('### ### ', ''), t_first),
         '  THE TOOLS, each with its commit before its run, its mends and its earliest run:']
    G += ['    %s: committed at %s ; mends %s ; %s' % t for t in TOOLS]
    G += ['    (the close: added at %s)' % close_commit,
          '  THE CONTROLS, each with its printed result at each run (data/b800_pencil_controls.txt), the last the guarding run:']
    G += ['    %s %s' % (k, ' then '.join(v)) for k, v in CT.items()]
    G += ['  THE TIMINGS OF PART C (data/b800_pencil_price.txt):']
    G += ['    ' + l[3:] for l in lines_of('b800_pencil_price.txt') if l.startswith('## ')]
    G += ['  (P-e), THE CONTROL FIELD AND THE SEVENTEEN (data/b800_pe.txt):',
          '    -24 (the control field, (T-2)): %s' % ('FINISHED, TRACED' if t2 and '| TRACED |' in t2[0] else 'READ ABOVE')]
    G += ['    %s %s, %s ; the lowest zero of zeta a parent %s ; BESIDE: ratio %s, %s' % (m.group(1), m.group(2), m.group(3), m.group(4), m.group(5), m.group(6))
          for m in pe]
    G += ['  (P-b), THE PAIRS TO HEIGHT 325, THE SEEN PAIR LEFT OUT (data/b800_pb.txt): %d, TRACED %d, NOT TRACED %d, NOT REACHED %d' % (
        len(pb), sum(1 for m in pb if m.group(3) == 'TRACED'), sum(1 for m in pb if m.group(3) == 'NOT TRACED'), 45 - len(pb))]
    G += ['    ' + ' ; '.join('%s %s' % (m.group(1), m.group(3)) for m in pb[i:i + 9]) for i in range(0, len(pb), 9)]
    G += ['  (P-a), THE SAME PAIRS (data/b800_pa.txt): QUALIFYING %d, NOT QUALIFYING %d, LEFT OUT %d' % tuple(
        sum(1 for m in pa if m.group(3) == k) for k in ('QUALIFYING', 'NOT QUALIFYING', 'LEFT OUT'))]
    G += ['    ' + ' ; '.join('%s %s' % (m.group(1), m.group(3)) for m in pa[i:i + 7]) for i in range(0, len(pa), 7)]
    G += ['  (P-d), THE RANGE, THE INTERVALS, THE BIRTHS AND THE CHECK (data/b800_pd.txt):']
    G += ['    ' + l[3:] for l in pd]
    G += ['  (P-c), THE LINES OF ITS REACH READ AND EACH DATUM COMPUTED (data/b800_pc.txt): no onset computed']
    G += ['    ' + l[3:] for l in pc]
    G += ['  THE FIVE SCORES (data/b800_scores.txt):']
    G += ['    (%s) %s: %s' % (k, SC[k][0], SC[k][1]) if k in SC else '    (%s) NOT IN THE BANK' % k for k in ('P-e', 'P-b', 'P-a', 'P-d', 'P-c')]
    G += ['  THE FIGURES PRINTED BESIDE, EACH WITH NO SCORE: (P-e) the ratio of the lowest pair\'s height to the root of |D| at each field, the kinds of the parents and '
          'whether the lowest dip is the birth, each row above ; (P-b) the correlation with the SEEN pair counted, -0.16, the pairs NOT TRACED none, and each '
          'path\'s greatest distance from the line (data/b800_pb.txt) ; (P-d) THE CHECK of [P](d), above',
          '  THE FIVE ENTRIES OF FINDINGS AND THE LINE OF OPEN_TRAILS, each with its line at the papers\' remote (data/b800_ledgers_readback_c4.txt):']
    G += ['    [%s] %s :%d, %s' % r for r in RB]
    G += ['    ' + C.foot('b800_ledgers_readback_c4.txt').replace('### ### ', ''),
          '    no registry row, no source row, no fact item and no line of MAP_OF_LEAN written ((7))',
          '  THE CORRIGENDUM (ee): ENTERED, as (1) above',
          '  THE FOUR ENTRIES OF [W]: BANKED at data/b800_author_words.txt :3 to :6 by tools/standing/append.py at 04:01:56Z, in the opening row, before any '
          'clause resting on one ; none struck',
          '  THE PLACES WHERE THE SEAT\'S READING OF THE BANK DIFFERED FROM [P]: NONE (data/b800_readings_gates.txt ; data/b800_misses.txt (1) names the even '
          'fields\' evaluator as [P](e) has it)',
          '  THE NOTES OF [P] MARKED AS THE NAVIGATOR\'S:']
    G += ['    %s %s: %s' % x for x in NOTES]
    G += ['  THE LIST OF (3)(d): data/b800_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '  THE HOURS BY RUN (events (24) to (28)):']
    G += ['    %s begun %s, scored %s, used %.2f h of its share %.1f' % r for r in RUNS]
    G += ['', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in CLAUSES]
    root_d = ('NOT USED: the root answered at %s ; read at (13)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    G += ['  %-48s -> %-44s %s' % (a, b, c % dict(root=root_d) if '%(' in c else c) for a, b, c in DEFAULTS]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote\'s main, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  the kernels: no commit and no tag at this act ((14)), read by the remote heads below')
    G.append('  the gated repository: remote main %s ; the act\'s commits after %s: %d (it takes no file at this act)' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b800_events.txt and the rows after the root) ; defects %d (data/b800_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df)), '',
          '## THE NAVIGATOR\'S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- the bank of [P] at 60e72140 (%s) before tools/b800_pencil.py\'s commit 5e84ea68 (%s) and its earliest run (%s) ; the ledger tool at '
          '7ec83df6 (%s) before its dry run (%s) ; the close at %s before its scans ; read for the tools of (5) and (7): the price tool, the carried tools and '
          'the citation check ran at step zero before [P], as (3) orders the price before the readings, and computed no datum of a prediction ; a record of conduct' % (
              'HOLDS AS READ' if n1 else 'DOES NOT HOLD', t_read, t_pencil, t_first, t_ledc, t_ledrun, close_commit),
          '  (N2) %s -- at the guarding runs %s ; the failing runs before them: %s, each before any datum it guards, mended forward ; a control' % (
              'HOLDS' if finals and all(v == 'AS WANTED' for v in finals.values()) else 'DOES NOT HOLD',
              ', '.join('%s %s' % (k, v) for k, v in finals.items()), fails),
          '  (N3) %s -- %s, each scored before 12:45:46Z ; a test' % ('HOLDS' if n3 else 'DOES NOT HOLD',
                                                                    ' ; '.join('(%s) %s at %s' % (k, SC[k][0] if k in SC else 'NONE', score_at(k)) for k in four)),
          '  (N4) %s -- traces begun at the fields of (P-e) and the pairs of (P-b) together %d, TRACED %d, nine in ten %s ; beside, the controls\' traces %s ; a test' % (
              'HOLDS' if begun_tr and traced * 10 >= 9 * begun_tr else 'DOES NOT HOLD', begun_tr, traced, 'MET' if begun_tr and traced * 10 >= 9 * begun_tr else 'NOT MET', ctl_tr),
          '  (N5) %s -- questions put to the author but the root\'s %d ; commits not at their remote: %s ; the scans: %s ; the profile paths any scan counts stand '
          'in the hook\'s own bank %s alone, written by the hook, unstaged ; a record of conduct' % (
              'HOLDS TO THIS PAGE' if not bad_rows and nq == 0 and 'HOST FORMS 0' in sc else 'READ BELOW', nq,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', sc, HOOK_BANK), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((13))', '  the root\'s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b800 CLOSED AS A RECORD CLOSE: (P-e) %s ; (P-b) %s ; (P-a) %s ; (P-d) %s ; (P-c) %s ; CONTROLS %d OF %d AS WANTED AT THEIR GUARDING RUNS ; '
          'TRACED %d OF %d ; FINDINGS 5 AND OPEN_TRAILS 1, READ BACK %d OF %d ; QUESTIONS BUT THE ROOT\'S %d ; THE PAGE AT HOUR %.2f OF 8.64 WITH THE ROOT\'S WAIT APART.**'
          % tuple([SC[k][0] if k in SC else 'NONE' for k in ('P-e', 'P-b', 'P-a', 'P-d', 'P-c')] +
                  [sum(1 for v in finals.values() if v == 'AS WANTED'), len(finals), traced, begun_tr,
                   sum(1 for r in RB if r[3] == 'EQUAL AT THE REMOTE'), len(RB), nq, run_h])]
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
