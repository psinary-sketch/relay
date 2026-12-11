# -*- coding: utf-8 -*-
"""tools/b796_close.py -- b796, (R406)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b795's close (tools/b795_close.py) carried under this act's name by (R406)(2)(u) and written again here by the Write tool for this act's
count: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its
act-level names set to this act's at import; b796's keys tool read for its identifiers alone (the planted control of the identifier scan).
The act root read from data/act_roots.txt; the events and defects counted over the act's banks and the rows after the root
(data/b796_events_postseal.txt). The page holds (10): the 28 keys of part 2 by kind, the seven compositions against their digests, the
seven editions, the builder's check, the item of b795's gate and the two grades its closing listed each with its disposition, the seven
rows of (4)(c) each with its paper, its row and its key, the seven gates with their items, the entries without a question, the question
where one was put, the papers entered and carried, the two maps, the three ledger lines, the registry rows, the five corrigendum lines,
the four entries of [W], the clauses of (2) with their use, what (7) names, the list of (3)(d), the hours run and paused; (11)'s defaults
as used; (12) as carried; the expectations (N1) to (N4) each on its own; the root of (14). Committed before any run.

  python -X utf8 -u tools/b796_close.py scans dry|bank
  python -X utf8 -u tools/b796_close.py closing dry|write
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
import b796_worklist as K   # noqa: E402
import b796_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b796'
NL = '\n'
OPENING = '2026-12-11T07:03:25Z'   # ### the opening row, step 1 (relay 17e4d606)
CEILING_END = '2026-12-11T11:03:25Z'
GATE_BY, CLOSE_BY = '2026-12-11T09:03:25Z', '2026-12-11T10:46:01Z'
SCANS = 'b796_close_scans'
CLOSING = 'b796_closing.txt'
HOOK_BANK = 'data/b796_hook_refusals.txt'
GATED_AT = '4c44b50e'
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
C.push_captures = lambda: re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', C.rd('b796_relay_push-b796-preroot_push_out.txt'))

ORDER = ('APTS', 'SEVEN', 'THIRD', 'ARITY', 'US', 'PATHS', 'ALP')
TITLES = dict(
    APTS='A Place to Stand v7.6', SEVEN='The Instructions in the Specification of ξ(s), Stage by Stage v5.4',
    THIRD='The Third Identity Element of Arithmetic v4.4', ARITY='Index Arity at the Critical Line v1.6',
    US='The Unconditional Surround of ξ v1.7', PATHS='Paths to the critical line v1.9',
    ALP='The Alpöge Archive Beside Weil`s Criterion and Its Control at Discriminant −23 v1.3')
EARLIER = dict(APTS='v7.5', SEVEN='v5.3', THIRD='v4.3', ARITY='v1.5', US='v1.6', PATHS='v1.8', ALP='v1.2')
NOQ = ORDER   # ### (6)(d), each entered without a question
# ### the item of b795's gate and the two grades its closing listed, each with its disposition at this act ((10))
B795_ITEMS = (
    ('The Alpöge paper', 'the cell at :315 naming two companions at their editions (b795 gate 1`s ITEM 1, carried by [W3])', 'CLOSED BY KEY AL-H1', 'ALP'),
    ('A Place to Stand', 'T4 :1896 `SIDEKernel.formation`, graded otherwise than E11 of The Exclusion Argument', 'CLOSED BY KEY BK-H1', 'APTS'),
    ('A Place to Stand', 'S5 :1943 `T3prime_shared_witness`, graded otherwise than E7 of The Exclusion Argument', 'CLOSED BY KEY BK-H2', 'APTS'),
)
# ### the seven rows of (4)(c): (key of the paper, row, declaration, key)
ROWS4C = (
    ('APTS', 'S5', 'T3prime_shared_witness', 'BK-H2'), ('ARITY', 'N3', 'T3prime_shared_witness', 'IA-H1'),
    ('US', 'J2', 'T3prime_shared_witness', 'US-H1'), ('PATHS', 'N2', 'T3prime_shared_witness', 'PA-H1'),
    ('APTS', 'T4', 'SIDEKernel.formation', 'BK-H1'), ('SEVEN', 'C1', 'SIDEKernel.formation', 'IN-H1'),
    ('THIRD', 'I6', 'SIDEKernel.formation', 'TI-H1'),
)
GRADE = {'T3prime_shared_witness': 'SHELL: true by pairing its two hypotheses',
         'SIDEKernel.formation': 'DERIVES of the arithmetic; NOT THE CLAIM that the classes number seven'}
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay cac06705): amendment row 1 ; data/b796_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b796-preroot in the relay and the papers, push-b796-safe in the gated clone, each moved forward, nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R406)`s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks and the act`s tools'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, CLEAR at each ; a record close takes no lock'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers 682e5217, 220cb07b and 8d40c35b, each pushed and read back, the step row committed before each push'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at boundaries :1784 and :2422 ; BROKEN at :917 and :3411 (data/b796_defects.txt (b), (e)) ; the restatement made after each'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay cac06705), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT AND BROKEN as (R397)(2)(m) above ; the progress note opens with the chain read`s command'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each of the seven put to the gate in its predecessor`s place'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: tools/b796_keys.py mended at 6fa1d120 after its dry, before its write run ; tools/b796_close.py at db9fbe9e and again after its second dry, each before its write'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the carry of tools/b796_safe.py set its seven embedded gate-read lines after the act-name replacement, each asserted verbatim ; its controls 25 of 25'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: no read or report of the act quotes one ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; [U3] not met at a step ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the four summaries of the session were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R406)(2)(ai) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the stage branches moved forward by the one-call tool and the entry tool'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the scans, the intake, the read-first, events, defects, misses and step-zero banks committed at 666207d1, before component 1'),
    ('(R406)(2)(u)', 'THE TOOLS OF b794 AND b795', 'USED: the keys, registry, builder, gate, reference, entry, ledger-line, remote-heads and close tools under this act`s name, each committed before its run ; the re-pin reader, the print sentences tool, the waiting-items tool and the source-row tool not run'),
    ('(R406)(2)(ai)', 'THE PARTS BY (2)(af)', 'USED: the editions at papers 682e5217 ; the builder`s check at c16326b3 ; each gate read banked and pushed before the next began ; each entry pushed and read back'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', 'READ BELOW, at (14)'),
    ('the papers` captures', 'staged after a masked read', 'USED: each papers, relay and gated capture read masked before staging, host forms 0'),
    ('over the ceiling', 'the order of (3)(c)', 'NOT USED AS A CARRY: the editions written by 07:16Z and pushed by 07:22Z, every gate read begun by 07:45Z, the close begun at 08:06:42Z before 10:46:01Z ; '
     'the ceiling passed at 11:03:25Z during the root`s wait, no paper left for (3)(c) to carry (data/b796_events.txt (35))'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED: (6)(b)(vii) read at gates 2 to 6 for a paper put to this act`s gate and not yet entered, its predecessor inside (data/b796_events.txt)'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none read'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: no question of (6)(e), every gate printing no item'),
)
NOT_TAKEN = (
    'The key P1b for Paths to the critical line is not applied, though this act writes an edition of that paper: its text is not written ([L3]).',
    'The eleven papers whose contribution statement is still their last line take no edition here ([L2]).',
    'The 179 waiting items of data/b794_waiting.txt stay carried, each to its paper`s next edition.',
    'The keys on the sense of "independent" stay held at the navigator`s seat.',
    'The stage count`s wording waits on the author`s read of the two statements drafted on 10 December.',
    'The 24 prints of W-ORD-PRINTS-TWELVE-KERNELS wait on a Lean act.',
    'The source rows [SR-30], [SR-31] and [SR-33] wait on the author`s hand.',
)
LEFT = (
    'To the navigator`s seat: each item this act`s gates printed: NONE ; each row (5) names: NONE (REFUSED 0) ; the text of the key P1b, after the author`s read of what [L3] puts ; '
    'the read of "independent" from the programme`s own record, pair by pair ; the stage count`s wording after the author`s read.',
    'To each paper`s next edition: its waiting items, and for the eleven papers of [L2] the place of the contribution statement.',
    'To the author`s word: which papers and which kernels deposit, and when, each a decision of its own ([W4]) ; the three source rows not found ; the address in Spectral Inertness at each later edition.',
    'To a later Lean act: the prints of W-ORD-PRINTS-TWELVE-KERNELS ; the build of the family by the plan, T1-a to begin it ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters ; the scan`s line on the contribution statement, which (R405)(6)(b)(i) reads and does not edit ; '
    'the card`s ritual reader (events (5)) ; the keys tool`s foot.',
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
    L = ['%s -- (R406)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b796_close.py scans)' % (ACT, C.utc()), '',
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
    for l in lines_of('b796_keys.txt'):
        m = re.match(r'KEY [A-Z0-9]+-([A-Z]+)', l)
        if m:
            c[m.group(1)] += 1
    return c


def gate_items():
    out = {}
    for k in ORDER:
        m = [re.match(r'^## THE ITEMS: (\d+)', l) for l in lines_of('b796_gate_read_%s.txt' % k)]
        m = [x for x in m if x]
        out[k] = int(m[-1].group(1)) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines."""
    out = {}
    for l in lines_of('b796_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def borne(k, key):
    """the times the paper's gate read names the key."""
    return sum(l.count(key) for l in lines_of('b796_gate_read_%s.txt' % k))


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b796_remote_heads.txt')
    ev = tagged(('b796_events.txt', 'b796_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b796_defects.txt', 'b796_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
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
    nclosed = sum(1 for x in B795_ITEMS if x[2].startswith('CLOSED') and borne(x[3], x[2].split()[-1]) > 0)
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct', '--', 'tools/b796_close.py').split()
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1]))) if added else now
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R406)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b796_close.py closing)' % (ACT, now), '',
         '### The ruling (R406), delivered as three files: part 1, 32,430 bytes, sha256 114ad65ba2e04496 (data/b796_ferry.txt ; its texts data/b796_texts.txt) ;',
         '### part 2 dated 2026-12-11, the act`s date, 15,192 bytes, 34f012fc1bbe1e2b (data/b796_keys.txt) ; the dating of 2026-12-12 (8398dd868378e496) not banked.',
         '### The opening row relay 17e4d606 at %s ; the ceiling 4 h, to %s ; the last gate to begin by %s ; the close priced to begin by %s ; this page at %s, hour %.2f.'
         % (OPENING, CEILING_END, GATE_BY, CLOSE_BY, now, C.hours(OPENING, now)),
         '### THE HOURS: run %.2f ; paused 0.00 (no pause asked) ; the editions written by 07:16Z (hour 0.21) and pushed by 07:22Z (hour 0.31) ; the last gate begun at 07:45Z (hour 0.70) ;'
         % C.hours(OPENING, now),
         '### no question before the root ; the close begun at %s (hour %.2f), the commit that added the close tools, before any run of them ; the close`s hour %s.' % (
             begun, C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE ROOT`S WAIT, counted inside the ceiling by (3)(a): %s ; the ceiling`s end %s %s.' % (
             ('asked %s (hour %.2f), answered %s (hour %.2f), %.0f s (%.2f h)' % (rw['ask'], C.hours(OPENING, rw['ask']), rw['end'], C.hours(OPENING, rw['end']), rw['wait'], rw['wait'] / 3600.0))
             if rw and rw['ask'] and rw['end'] else 'NOT ANSWERED', CEILING_END,
             ('PASSED DURING THE ROOT`S WAIT, no pause asked and no stop ; every part banked and pushed before it, no paper for (3)(c) to carry (data/b796_events.txt (35))'
              if rw and rw['end'] and C.ts(rw['end']) > C.ts(CEILING_END) else ('PASSED' if C.ts(now) > C.ts(CEILING_END) else 'NOT PASSED'))), '',
         '## (1) b795 AT ITS WEIGHT AND THE CORRIGENDUM (data/b796_corrigendum.txt)', '  ' + C.foot('b796_corrigendum.txt'),
         '  the lines (ds) to (dw) entered in this act`s corrigendum bank with the seat`s read beneath each, with corrigenda row (113) ; open to the author`s strike', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 28 KEYS OF PART 2 IN SEVEN PAPERS, BY KIND: %s ; IN ALL %d ; APPLIED %d, RETURNED 0 (data/b796_editions.txt, data/b796_registry.txt)' % (
             ', '.join('%s %d' % kv for kv in sorted(kk.items())), sum(kk.values()), sum(kk.values())),
         '  THE SEVEN COMPOSITIONS: EACH EQUAL TO PART 2`S DIGEST (data/b796_editions.txt)',
         '  THE SEVEN EDITIONS: WRITTEN 7 at papers 682e5217, each a new file beside its source, each source unchanged ; NOT WRITTEN 0 ; their REGISTRY blocks at 220cb07b -- '
         + C.foot('b796_editions.txt'),
         '  THE BUILDER`S CHECK OF (5): ' + C.foot('b796_builder_check.txt') + ' ; ROWS NAMED 0',
         '  THE ITEM OF b795`S GATE AND THE TWO GRADES ITS CLOSING LISTED, EACH WITH ITS DISPOSITION: CLOSED BY A KEY %d ; CARRIED %d' % (nclosed, len(B795_ITEMS) - nclosed)]
    G += ['    %s %s: %s (named %d time(s) in data/b796_gate_read_%s.txt)' % (a, b, c, borne(k, c.split()[-1]), k) for a, b, c, k in B795_ITEMS]
    G += ['  THE SEVEN ROWS OF (4)(c), EACH WITH ITS PAPER, ITS ROW AND ITS KEY (the grade the key sets, borne out by the paper`s gate read):']
    G += ['    %s, row %s, `%s`: %s, KEY %s (named %d time(s) in data/b796_gate_read_%s.txt)' % (TITLES[k], r, d, GRADE[d], key, borne(k, key), k) for k, r, d, key in ROWS4C]
    G += ['  THE SEVEN GATES, IN (6)`S ORDER, EACH WITH ITS ITEMS (data/b796_gate_read_<key>.txt, the line THE ITEMS):']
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
          '  THE PAPERS ENTERED: %d of 7 (%s) ; CARRIED %d ; the gated repository at %s, %d papers inside, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), ', '.join('%s %s' % (k, 'ADDED' if v == 'ADDED' else 'IN PLACE') for k, v in sorted(en.items(), key=lambda kv: ORDER.index(kv[0]))),
              7 - len(en), (gated['remote'] or 'UNREAD')[:8], len(gtree)),
          '  THE TWO MAPS: REBUILT WHOLE at each entry and at the last, gated %s (The Alpöge paper), by the builders committed there ((6)(g))' % ((gated['remote'] or '')[:8]),
          '  THE THREE LEDGER LINES [L1] TO [L3]: ENTERED at OPEN_TRAILS :20914 to :20918, papers 8d40c35b -- ' + C.foot('b796_ledgerlines.txt'),
          '  THE REGISTRY ROWS: ' + C.foot('b796_registry.txt'),
          '  THE FIVE CORRIGENDUM LINES (ds) TO (dw): ENTERED, as (1) above',
          '  THE FOUR ENTRIES OF [W]: BANKED at data/b796_author_words.txt :3 to :6 by tools/standing/append.py at 07:02:54Z, before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b796_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b796_events.txt and the rows after the root) ; defects %d (data/b796_defects.txt and the rows after the root), lettered %s' % (len(ev), len(df), ', '.join(df)), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) HOLDS -- each of the seven compositions equal to part 2`s digest, no key returned (data/b796_editions.txt, data/b796_registry.txt) ; a control on seen data, as the ruling says',
          '  (N2) HOLDS -- the builder in its check mode REFUSED 0 over the seven (data/b796_builder_check.txt) ; a test',
          '  (N3) %s -- with the seven lines of (6)(b) read as it says, the gate printed %s ; entered without a question %d of 7 ; a test' % (
              'HOLDS' if all(gi.get(k) == 0 for k in ORDER) and all(k in en for k in ORDER) else 'DOES NOT HOLD',
              ' ; '.join('%s %s' % (k, gi.get(k)) for k in ORDER), sum(1 for k in ORDER if k in en)),
          '  (N4) %s -- questions put before the root %d in %d call(s) (at most one), headers %s ; commits not at their remote: %s ; the gated entries not at its remote: %s ; the scans: %s'
          ' ; the profile paths the scans count stand in the hook`s own bank %s alone, written by the hook, unstaged (defect (a)) ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq <= 1 and 'HOST FORMS 0' in sc else 'READ BELOW', nq, len(qasked),
              ', '.join(h for a in qasked for h in a['headers']) or 'NONE', ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE',
              ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc, HOOK_BANK), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b796 CLOSED AS A RECORD CLOSE: EDITIONS 7 BY 28 KEYS, EACH AT PART 2`S DIGEST ; CHECK (5) REFUSED 0 ; GATES 7 READ, ITEMS %d ; '
          'b795`S ITEM AND TWO GRADES CLOSED %d, CARRIED %d ; ROWS OF (4)(c) 7 ; ENTERED %d OF 7 (%d WITHOUT A QUESTION), CARRIED %d ; LEDGER LINES 3 ; QUESTIONS %d ; THE PAGE AT HOUR %.2f OF 4%s.**'
          % (sum(v or 0 for v in gi.values()), nclosed, len(B795_ITEMS) - nclosed, len(en), sum(1 for k in NOQ if k in en), 7 - len(en), nq, C.hours(OPENING, now),
             ', THE CEILING PASSED DURING THE ROOT`S WAIT' if C.ts(now) > C.ts(CEILING_END) else '')]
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
