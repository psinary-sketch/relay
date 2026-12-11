# -*- coding: utf-8 -*-
"""tools/b795_close.py -- b795, (R405)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b794's close (tools/b794_close.py) carried under this act's name by (R405)(2)(u) and written again here by the Write tool for this act's
count: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its
act-level names set to this act's at import; b795's keys tool read for its identifiers alone (the planted control of the identifier scan).
The act root read from data/act_roots.txt; the events and defects counted over the act's banks and the rows after the root
(data/b795_events_postseal.txt). The page holds (10): the 19 keys of part 2 by kind, the three compositions against their digests, the three
editions, the builder's check, the read of (5)(b) with its three verdicts, the thirteen items of b794's gates each with its disposition, the
three gates with their items, the entries without a question, the question and its answer with its wait, the papers entered and carried,
the two maps, the three ledger lines, the registry rows, the two source rows, the five corrigendum lines, the seven entries of [W], the
clauses of (2) with their use, what (7) names, the list of (3)(d), the hours run and paused; (11)'s defaults as used; (12) as carried; the
expectations (N1) to (N5) each on its own; the root of (14). Committed before any run.

  python -X utf8 -u tools/b795_close.py scans dry|bank
  python -X utf8 -u tools/b795_close.py closing dry|write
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
import b795_worklist as K   # noqa: E402
import b795_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b795'
NL = '\n'
OPENING = '2026-12-11T04:56:40Z'   # ### the opening row, step 1 (relay cc442107)
CEILING_END = '2026-12-11T08:56:40Z'
GATE_BY, CLOSE_BY = '2026-12-11T06:56:40Z', '2026-12-11T06:59:40Z'
SCANS = 'b795_close_scans'
CLOSING = 'b795_closing.txt'
HOOK_BANK = 'data/b795_hook_refusals.txt'
GATED_AT = 'ea7c9450'
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {'Alpöge v1.2': ['ALP'], ROOT_HEADER: []}
C.push_captures = lambda: re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', C.rd('b795_relay_push-b795-preroot_push_out.txt'))

ORDER = ('ALP', 'EXCL', 'SIL')
TITLES = dict(
    ALP='The Alpöge Archive Beside Weil`s Criterion and Its Control at Discriminant −23 v1.2',
    EXCL='The Exclusion Argument for ξ(s), Step by Step v1.2', SIL='The Silence of Foundations v3.3')
EARLIER = dict(ALP='v1.1', EXCL='v1.1', SIL='v3.2')
NOQ = ('EXCL', 'SIL')   # ### (6)(d), entered without a question
ITEMS_SHORT = dict(ALP='(1) the cell at :315 names A Place to Stand at v7.4 and The Instructions at v5.2, a sentence naming an edition of a companion ((6)(b)(vi)), no key of part 2 touching it')
# ### b794's thirteen items, each with its disposition at this act ((10)), from the three gate reads and the read of (5)(b)
B794_ITEMS = (
    ('The Alpöge paper', '(1) the contribution statement not last, no section for readers of an earlier edition', 'READ BY (6)(b)(i) AND (ii)', 'data/b795_gate_read_ALP.txt'),
    ('The Alpöge paper', '(2) the companions cited at their editions of 9 December', 'CLOSED BY KEYS AL-H4 AND AL-H9 (:324, :432) ; the sentence at :315 stands as gate 1`s ITEM 1', 'data/b795_gate_read_ALP.txt'),
    ('The Alpöge paper', '(3) T23 grading B321.ch_iff_rh otherwise than K4, C28 and E5', 'CLOSED BY KEY AL-H1 (DERIVES)', 'data/b795_gate_read_ALP.txt'),
    ('The Alpöge paper', '(4) works named with no reference line', 'CLOSED BY KEYS AL-H2 AND AL-H3', 'data/b795_gate_read_ALP.txt'),
    ('The Exclusion Argument', '(1) the contribution statement not last', 'READ BY (6)(b)(i)', 'data/b795_gate_read_EXCL.txt'),
    ('The Exclusion Argument', '(2) the companions cited at their editions', 'CLOSED BY KEYS EX-H1 TO EX-H6 AND EX-H9', 'data/b795_gate_read_EXCL.txt'),
    ('The Silence of Foundations', '(1) three works named for the history, not read', 'READ BY (6)(b)(iii)', 'data/b795_gate_read_SIL.txt'),
    ('The Silence of Foundations', '(2) the table of the standard genetic code with no reference line', 'CLOSED BY KEY SF-H2, the row [SR-37] entered', 'data/b795_gate_read_SIL.txt'),
    ('The Silence of Foundations', '(3) the glossary row for classK', 'CLOSED BY KEY SF-H1', 'data/b795_gate_read_SIL.txt'),
    ('The Third Identity Element of Arithmetic', 'the read of Titchmarsh`s treatise at :263 that no row held', 'CLOSED BY THE READ OF (5)(b), the row [SR-36] entered', 'data/b795_titchmarsh_read.txt'),
    ('Which Structure Confines the Zeros?', 'Kahane`s line :252, not read', 'READ BY (6)(b)(iii)', 'the ruling (R405)(6)(b)(iii)'),
    ('The Control at Discriminant −23', 'its located zero stated beyond the unit at eight lines', 'READ BY (6)(b)(iv)', 'the ruling (R405)(6)(b)(iv)'),
    ('Spectral Inertness of the Product Formula', 'the address at :61', 'READ BY (6)(b)(v)', 'the ruling (R405)(6)(b)(v)'),
)
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay c802216a): amendment row 1 ; data/b795_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b795-preroot in the relay and the papers, push-b795-safe in the gated clone, each moved forward, nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R405)`s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers, the treatise`s copy and its page images in the scratch folder, nothing written to a tree but the named banks'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, CLEAR at each ; a record close takes no lock'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers 805f01e1, 4e80910e and 8e695148, each pushed and read back, the step row committed before each push'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'BROKEN at the summaries named in data/b795_defects.txt ; the restatement made after each, before the next write'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay c802216a), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'BROKEN as (R397)(2)(m) above ; the progress note opens with the chain read`s command'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each of the three put to the gate in its predecessor`s place'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: tools/b795_keys.py mended at f18baba3 after its dry, tools/b795_ledgers.py at 724ab07e after its dry, each before its next run'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: data/b795_put_1.json and the root`s, each put as banked'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the carry of tools/b795_safe.py printed two embedded gate-read lines its act-name replacement had changed, set back before the write ; its controls 25 of 25'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: no read or report of the act quotes one ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; [U3] not met at a step ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the four summaries of the session were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: the editions, the check of (5)(a), the read of (5)(b), each gate read, each entry'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the stage branches moved forward by the one-call tool and the entry tool'),
    ('(R405)(2)(u)', 'THE TOOLS OF b792 AND b794', 'USED: the keys, registry, builder, gate, reference, entry, ledger-line, source-row, remote-heads and close tools under this act`s name, each committed before its run ; the re-pin reader, the print sentences tool and the waiting-items tool not run'),
    ('(R405)(2)(ag)', 'THE PARTS BY (2)(af)', 'USED: as (R403)(2)(af) above'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the read-before bank, the intake, the price table, the misses bank and the step-zero bank committed at fb2f7679, before component 1'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', 'READ BELOW, at (14)'),
    ('the papers` captures', 'staged after a masked read', 'USED: each papers, relay and gated capture read masked, host forms 0 ; one staged before the masked read of its newest lines, read before its commit (data/b795_defects.txt)'),
    ('over the ceiling', 'the order of (3)(c)', 'NOT USED AS A CARRY: the editions written by 05:16Z, every gate read begun by 05:39Z, the close begun before 06:59:40Z'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED: (5)(b)`s "a dated line under the entry of the treatise" written as a dated line naming its entry :327 in a new section, as b792 placed its own (data/b795_events.txt)'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none read'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: answered at 05:43:31Z'),
    ('the file of (5)(b) not found', 'the item carried, no question', 'NOT USED: found once by its size and digest'),
)
NOT_TAKEN = (
    'The seventeen papers whose contribution statement is their last line take no edition here ([L3]).',
    'The key P1b for Paths to the critical line stays open ([L2]).',
    'The 179 waiting items of data/b794_waiting.txt stay carried, each to its paper`s next edition ; no key of part 2 served one.',
    'The keys on the sense of "independent" stay held at the navigator`s seat.',
    'The stage count`s wording waits on the author`s read of the two statements drafted on 10 December.',
    'The 24 prints of W-ORD-PRINTS-TWELVE-KERNELS wait on a Lean act.',
    'The source rows [SR-30], [SR-31] and [SR-33] wait on the author`s hand.',
)
LEFT = (
    'To the navigator`s seat: each item this act`s gates printed, by paper: %s ; no row named by (5)(a) (REFUSED 0) ; no verdict of (5)(b) not borne out ; '
    'the key P1b ; the read of "independent" pair by pair ; the stage count`s wording after the author`s read.',
    'To each paper`s next edition: its waiting items ; for the seventeen papers of [L3] the place of the contribution statement ; the Alpöge paper`s :315 ; '
    'for A Place to Stand, the two grades gate 2`s read lists, T4 :1896 and S5 :1943 (data/b795_gate_read_EXCL.txt).',
    'To the author`s word: which papers and which kernels deposit, and when, each a decision of its own ([W7]) ; the three source rows not found ; the address in Spectral Inertness at each later edition.',
    'To a later Lean act: the prints of W-ORD-PRINTS-TWELVE-KERNELS ; the build of the family by the plan, T1-a to begin it ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters ; the scan`s line on the contribution statement, which (6)(b)(i) reads and does not edit ; '
    'the card`s ritual reader (events (5)) ; the keys tool`s foot, which counts its editions of twenty (data/b795_defects.txt).',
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
    L = ['%s -- (R405)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b795_close.py scans)' % (ACT, C.utc()), '',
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
    r = [l for l in lines_of('act_roots.txt') if re.match(r'^\S*\s*b795\b', l) or ' b795 ' in l[:40]]
    return r[-1].strip() if r else 'NOT YET MADE'


def key_kinds():
    c = Counter()
    for l in lines_of('b795_keys.txt'):
        m = re.match(r'KEY [A-Z0-9]+-([A-Z]+)', l)
        if m:
            c[m.group(1)] += 1
    return c


def gate_items():
    out = {}
    for k in ORDER:
        m = [re.match(r'^## THE ITEMS: (\d+)', l) for l in lines_of('b795_gate_read_%s.txt' % k)]
        m = [x for x in m if x]
        out[k] = int(m[-1].group(1)) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines."""
    out = {}
    for l in lines_of('b795_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def verdicts():
    t = C.rd('b795_titchmarsh_read.txt')
    m = re.search(r'BORNE OUT (\d+), BORNE OUT WITH A DIFFERENCE THAT CHANGES NO SENSE (\d+), NOT BORNE OUT (\d+)', t)
    return tuple(int(x) for x in m.groups()) if m else None


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b795_remote_heads.txt')
    ev = tagged(('b795_events.txt', 'b795_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b795_defects.txt', 'b795_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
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
    vd = verdicts()
    gtree = [x for x in gated['tree'] if x.endswith('.md') and not x.startswith('MAP_') and x not in ('README.md', 'GATE.md')]
    nq = sum(len(a['headers']) for a in qasked)
    calls = sorted(set((w['ask'], w['end']) for w in W if w['ask'] and w['end'] and w['header'] != ROOT_HEADER))
    nclosed = sum(1 for x in B794_ITEMS if x[2].startswith('CLOSED'))
    nread = sum(1 for x in B794_ITEMS if x[2].startswith('READ BY'))
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct', '--', 'tools/b795_close.py').split()
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1]))) if added else now
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R405)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b795_close.py closing)' % (ACT, now), '',
         '### The ruling (R405), delivered as three files: part 1, 37,533 bytes, sha256 f2107f59a5e40627 (data/b795_ferry.txt ; its texts data/b795_texts.txt) ;',
         '### part 2 dated 2026-12-11, the act`s date, 12,680 bytes, a5a231314f5cbb27 (data/b795_keys.txt) ; the dating of 2026-12-12 (c46649cc4fd78819) not banked.',
         '### The opening row relay cc442107 at %s ; the ceiling 4 h, to %s ; the last gate to begin by %s ; the close priced to begin by %s ; this page at %s, hour %.2f.'
         % (OPENING, CEILING_END, GATE_BY, CLOSE_BY, now, C.hours(OPENING, now)),
         '### THE HOURS: run %.2f ; paused 0.00 (no pause asked) ; the editions written by 05:16Z (hour 0.33) ; the last gate begun at 05:39Z (hour 0.71) ; the question answered at 05:43:31Z ;'
         % C.hours(OPENING, now),
         '### the close begun at %s (hour %.2f), the commit that added the close tools, before any run of them ; the close`s hour %s.' % (
             begun, C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'), '',
         '## (1) b794 AT ITS WEIGHT AND THE CORRIGENDUM (data/b795_corrigendum.txt)', '  ' + C.foot('b795_corrigendum.txt'),
         '  the lines (dn) to (dr) entered in this act`s corrigendum bank with the seat`s read beneath each, with corrigenda row (112) ; open to the author`s strike', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 19 KEYS OF PART 2 IN THREE PAPERS, BY KIND: %s ; IN ALL %d ; APPLIED 19, RETURNED 0 (data/b795_editions.txt, data/b795_registry.txt)' % (
             ', '.join('%s %d' % kv for kv in sorted(kk.items())), sum(kk.values())),
         '  THE THREE COMPOSITIONS: EACH EQUAL TO PART 2`S DIGEST (data/b795_editions.txt)',
         '  THE THREE EDITIONS: WRITTEN 3 at papers 805f01e1, each a new file beside its source, each source unchanged ; NOT WRITTEN 0 ; their REGISTRY blocks at 4e80910e -- '
         + C.foot('b795_editions.txt') + ' (its "OF 20" the keys tool`s count carried from b794, defect (d))',
         '  THE BUILDER`S CHECK OF (5)(a): ' + C.foot('b795_builder_check.txt') + ' ; ROWS NAMED 0',
         '  THE READ OF (5)(b): %s (data/b795_titchmarsh_read.txt) ; the row [SR-36] ENTERED' % (
             ('BORNE OUT %d ; BORNE OUT WITH A DIFFERENCE THAT CHANGES NO SENSE %d ; NOT BORNE OUT %d' % vd) if vd else 'UNREAD'),
         '  b794`S THIRTEEN ITEMS, EACH WITH ITS DISPOSITION: CLOSED %d ; READ BY (6)(b) %d ; CARRIED %d' % (nclosed, nread, len(B794_ITEMS) - nclosed - nread)]
    G += ['    %s %s: %s (%s)' % x for x in B794_ITEMS]
    G += ['  THE THREE GATES, IN (6)`S ORDER, EACH WITH ITS ITEMS (data/b795_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n = gi.get(k)
        G.append('    gate %d, %s, in the place of %s: ITEMS %s%s' % (i, TITLES[k], EARLIER[k], 'UNREAD' if n is None else n, (' -- ' + ITEMS_SHORT[k]) if k in ITEMS_SHORT else ''))
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in NOQ if k in en), ' ; '.join(TITLES[k] for k in NOQ if k in en))]
    G += ['  THE QUESTION AND ITS ANSWER (the transcript`s record):']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    tw = sum(C.secs(a, e) for a, e in calls)
    G += ['    the waits for the author`s answers before the root, each call`s wait counted once, inside the ceiling ((3)(a)): %d call(s), %.0f s, %.2f h' % (
              len(calls), tw, tw / 3600.0),
          '  THE PAPERS ENTERED: %d of 3 (%s) ; CARRIED %d ; the gated repository at %s, %d papers inside, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), ', '.join('%s %s' % (k, 'ADDED' if v == 'ADDED' else 'IN PLACE') for k, v in sorted(en.items(), key=lambda kv: ORDER.index(kv[0]))),
              3 - len(en), (gated['remote'] or 'UNREAD')[:8], len(gtree)),
          '  THE TWO MAPS: REBUILT WHOLE at each entry and at the last, gated %s (The Silence of Foundations), by the builders committed there ((6)(g))' % ((gated['remote'] or '')[:8]),
          '  THE THREE LEDGER LINES [L1] TO [L3]: ENTERED at OPEN_TRAILS :20908 to :20912, papers 8e695148 -- ' + C.foot('b795_ledgerlines.txt'),
          '  THE REGISTRY ROWS: ' + C.foot('b795_registry.txt'),
          '  THE TWO SOURCE ROWS: [SR-37] a row at BIBLIOGRAPHY :507, a page read in the browser and no file ; [SR-36] a dated line at :511 under the treatise`s entry :327 ; section 16 at :501, papers 8e695148 -- '
          + C.foot('b795_sources.txt'),
          '  THE FIVE CORRIGENDUM LINES (dn) TO (dr): ENTERED, as (1) above',
          '  THE SEVEN ENTRIES OF [W]: BANKED at data/b795_author_words.txt :2 to :10 by tools/standing/append.py at 04:55:08Z, before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b795_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b795_events.txt and the rows after the root) ; defects %d (data/b795_defects.txt and the rows after the root), lettered %s' % (len(ev), len(df), ', '.join(df)), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) HOLDS -- each of the three compositions equal to part 2`s digest, no key returned (data/b795_editions.txt, data/b795_registry.txt) ; a control on seen data, as the ruling says',
          '  (N2) HOLDS -- the builder in its check mode REFUSED 0 over the three (data/b795_builder_check.txt) ; a test',
          '  (N3) %s -- the read of the treatise: %s (data/b795_titchmarsh_read.txt) ; a test' % (
              'HOLDS, two of the three with a printed difference that changes no sense' if vd and vd[2] == 0 else 'DOES NOT HOLD',
              ('borne out %d, with a difference %d, not borne out %d' % vd) if vd else 'UNREAD'),
          '  (N4) %s -- with the six lines of (6)(b) read as it says, the gate printed %s ; the Alpöge paper put to the question of (6)(e) ; a test' % (
              'HOLDS' if all((gi.get(k) or 0) == 0 for k in ORDER) else 'DOES NOT HOLD', ' ; '.join('%s %s' % (k, gi.get(k)) for k in ORDER)),
          '  (N5) %s -- questions put before the root %d in %d call(s) (at most one), headers %s ; commits not at their remote: %s ; the gated entries not at its remote: %s ; the scans: %s' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq <= 1 and 'HOST FORMS 0' in sc else 'READ BELOW', nq, len(qasked),
              ', '.join(h for a in qasked for h in a['headers']) or 'NONE', ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE',
              ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + LEFT[0] % ' ; '.join('%s %s' % (TITLES[k].split(' v')[0], ITEMS_SHORT[k]) for k in ORDER if k in ITEMS_SHORT)]
    G += ['  ' + x for x in LEFT[1:]]
    G += ['', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b795 CLOSED AS A RECORD CLOSE: EDITIONS 3 BY 19 KEYS, EACH AT PART 2`S DIGEST ; CHECK (5)(a) REFUSED 0 ; READ (5)(b) %s ; GATES 3 READ, ITEMS %d ; '
          'b794`S 13 ITEMS CLOSED %d, READ %d, CARRIED %d ; ENTERED %d OF 3 (%d WITHOUT A QUESTION, %d ON THE ANSWER), CARRIED %d ; LEDGER LINES 3 ; SOURCE ROWS 2 ; QUESTIONS %d ; THE PAGE AT HOUR %.2f OF 4.**'
          % (('NOT BORNE OUT %d' % vd[2]) if vd else 'UNREAD', sum(v or 0 for v in gi.values()), nclosed, nread, len(B794_ITEMS) - nclosed - nread,
             len(en), sum(1 for k in NOQ if k in en), sum(1 for k in en if k not in NOQ), 3 - len(en), nq, C.hours(OPENING, now))]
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
