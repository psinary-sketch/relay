# -*- coding: utf-8 -*-
"""tools/b814_close.py -- b814, (R424)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b812's close (tools/b812_close.py) carried under this act's name by (R424)(2)(cf), written by the Write tool: b790's close
(tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its act-level names set to this
act's at import; b814's keys tool read for its identifiers alone (the planted control of the identifier scan). The scans() route is b812's,
its words set to (R424). The act root read from data/act_roots.txt; the events and defects counted over the act's banks.

CHANGED FROM b812's beyond the tables: twenty papers in (6)'s order (the gate tool's ORDER), their titles and earlier editions read from the
gate tool and the ERRATA tool, not typed; the control paper's edition by the author's word [W9] (data/b814_editions_accepted.txt), its
composition one blank line from part 2's digest; the four groups F, R, S and the version keys V read from part 2's KEY lines; the push
checks counted from the three captures, not typed; the lines the gate reads printed for the closing, each by its bank and line; the root's
question, answer and wait read from the transcript and the composer's bank (C.waits()), and no root word typed into the tool; the hours
paused 0, no pause asked. Committed before any run.

  python -X utf8 -u tools/b814_close.py scans dry|bank
  python -X utf8 -u tools/b814_close.py closing dry|write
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
import b814_worklist as K   # noqa: E402
import b814_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b814_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER: (6)'s order and the twenty editions)
import b814_errata as ER    # noqa: E402  (PAPERS: the short titles and the deposits, read at the dated lines)
import b790_close as C      # noqa: E402

ACT = 'b814'
NL = '\n'
OPENING = '2026-12-15T14:57:11Z'        # ### the opening row, step 1 (relay c7e73a0f)
CEILING_END = '2026-12-15T22:57:11Z'    # ### 8 h by (3)(a), the root's wait apart (data/b814_price.txt)
GATE_BY, CLOSE_BY = '2026-12-15T19:57:11Z', '2026-12-15T22:16:59Z'   # ### data/b814_price.txt: hour 5.00 and hour 7.33
STEPZERO_END = '2026-12-15T15:13:10Z'   # ### step zero's last commit, relay 68197708 (step 5, events (18))
EDITIONS_BY = '2026-12-15T16:43:10Z'    # ### 1.5 h after it ((3)(c))
EDITIONS_AT, EPS_AT = '2026-12-15T15:25:20Z', '2026-12-15T16:05:51Z'   # ### the nineteen written (events (23)), the control paper by [W9] (events (31))
LAST_GATE_AT = '2026-12-15T17:08:47Z'   # ### gate 20's check begun (events (33))
LAST_ENTRY_AT = '2026-12-15T18:13:13Z'  # ### entry 20's relay commit a5eb9610, step 58 (events (36))
SCANS = 'b814_close_scans'
CLOSING = 'b814_closing.txt'
HOOK_BANK = 'data/b814_hook_refusals.txt'
GATED_AT = '53f15d19'   # ### the gated repository's main at the act's start (b812's last entry)
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b814_relay_push-b814-preroot_push_out.txt'
PP_CAP = 'b814_PLACE-papers_push-b814-preroot_push_out.txt'
SAFE_CAP = 'b814_Leveled-Foundations-Safe_push-b814-safe_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP))

ORDER = tuple(GT.ORDER)
SHORT = dict((P[0], P[1]) for P in ER.PAPERS)
KIND = dict((P[0], P[2]) for P in ER.PAPERS)
DEPOSITED = dict((P[0], P[3]) for P in ER.PAPERS)
TITLES = dict((k, '%s %s' % (SHORT[k], ER.version(GT.EDITIONS[k]))) for k in ORDER)
EARLIER = dict((k, ER.version(GT.EARLIER[k])) for k in ORDER)
NOQ = ORDER   # ### (6)(d): each entered without a question
ONQ = ()      # ### (6)(e): no question put, no gate printing an item
GROUPS = dict(F='GROUP F, the sentences and their rows in fourteen papers (thirteen and the correction in The Instructions)',
              R='GROUP R, every row of the twenty that cites SIDE-explicit-formula, at v0.61',
              S='GROUP S, each paper`s sentences on its pin',
              V='THE VERSION KEYS, one a paper and two for A Place to Stand')
# ### the lines the gate reads printed for the closing, each NOT AN ITEM, by bank and line
GATE_LINES = (
    'The Control at Discriminant −23 v1.11 (data/b814_gate_read_EPS.txt :107): the Summary`s §6 sentence beside :278`s "the explicit formula apart", '
    'with §6`s heading ; :302`s "negative" beside the order of ℂ in which the kernel writes the failure ; each a wording the next edition may make exact.',
    'Weil Positivity Is Equivalent to the Riemann Hypothesis v3.8 (data/b814_gate_read_OPP.txt :66) and Invariance Barriers v2.7 '
    '(data/b814_gate_read_INV.txt :63): their pointers to the control paper`s Theorem 6 waited on that paper`s edition ; v1.11 holds Theorem 6 at '
    ':298 and the control`s verdict at :302 (data/b814_gate_read_EPS.txt :99 to :102) and entered first, so each pointer is served inside the gate.',
    'Invariance Barriers v2.7 (data/b814_gate_read_INV.txt :63): :119`s "those forms", read by its antecedent and its pointer E3 ; the next edition '
    'may repeat "that represents 1".',
    'The Exclusion Argument for ξ(s), Step by Step v1.3 (data/b814_gate_read_EXCL.txt :57): :113`s "the same statement at ζ and at Z" beside E18`s '
    'family, of which ζ is no member ; a wording the next edition may make exact.',
    'Index Arity at the Critical Line v1.7 (data/b814_gate_read_ARITY.txt :48): :49`s carried "that" and "It", which named Weil`s criterion at ζ, '
    'now stand after A3`s sentence.',
)
SEVEN_LINE = ('THE CORRECTION IN THE INSTRUCTIONS ((9)(b)): the deposited edition v3.3 of The Instructions (REGISTRY row d1-5, REGISTRY.md :87) holds '
              'the sentence the edition v5.5 corrects (outputs/DEPOSITED-v1.1.2/Seven_Mechanism_Classes.md :67, read by tools/b814_errata.py) ; the '
              'entry of ERRATA is the navigator`s to draft for the act after, none being filed at this act.')
NOT_TAKEN = (
    'A whole read to the letter of Parts I, II and IV of A Place to Stand, which the navigator`s seat owes before any key is cut in them ((7)).',
    'A test function that detects at a form other than the control, and a second detection from coefficients alone, which the author`s word at '
    'b812`s root set aside ((7)).',
    'What an explicit formula reads at a form that does not represent 1 ((7)).',
    'A Lean statement of the identities between the forms of discriminant −23 and the field`s L-functions, which The Control at Discriminant −23 '
    'states in its §1 and lists among its statements with no Lean statement ((7)).',
    'The docstring of FamilyStatement (Schema/ZQ/Family.lean :150), which waits on a Lean act ((7)).',
    'The deposited edition of A Place to Stand and the conjunction`s count ; the title of Chapter 16 and the word in Chapter 24 ; the four papers '
    'of [L2] of (R413) ((7)).',
    'The path of the host in the relay`s history (data/b810_defects.txt (i)), which is the author`s to rule and which no act rewrites without the '
    'author`s word ((7)).',
)
LEFT = (
    'To the navigator`s seat: THE ITEMS OF THIS ACT`S GATES: NONE (twenty reads, each THE ITEMS: 0, the read by hand of (6)(b) among them) ; the lines '
    'printed for the closing above, each not an item.',
    'To the navigator`s seat: each row (4)(d) or (5) names: NONE (the re-pin reader SAME at every disposition, the builder REFUSED 0 over the twenty) ; '
    'the navigator`s miss (1) (data/b814_misses.txt: part 2`s digest for the control paper one blank line short of its own keys, key CT-F4) ; '
    'the entry of ERRATA for The Instructions` deposited edition v3.3, to draft for the act after ((9)(b)).',
    'To the navigator`s seat: what (7) holds at the seat, and the read to the letter of A Place to Stand`s Parts I, II and IV.',
    'To each paper`s next edition: its waiting items ; none added by this act`s gates ; the wordings printed for the closing above.',
    'To the author`s word: what (R421)(12) leaves to it, each as it says there ; and the matter of (7)`s closing sentence, the path of the host in '
    'the relay`s history.',
    'To later Lean acts and to the next act that edits tools: what (R421)(12) and (R423)(11) leave to each, as they say there ; and from this act, '
    'push_gated`s refusal on an uncommitted step row, met at the papers` first push of 15:30:05Z.',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` and the gated captures each read masked before its stage ; two relay '
     'captures staged before their masked reads, each read before its commit (defects (f) and (g))'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop at this act'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR entered'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: no question of (6)(e) put, no gate printing an item'),
    ('the host`s restart flag', 'an event, the act going on ([W4])', 'NOT USED: the flag read at each commit, none set'),
)


def done_captures(name):
    """the stamps of the captures in a push bank whose block reads DONE (a refused push read apart)"""
    t = C.rd(name) if os.path.isfile(os.path.join(D, name)) else ''
    out = []
    for blk in t.split('push_gated: capture on -> ')[1:]:
        m = re.match(r'\S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', blk)
        if m and 'push_gated: DONE' in blk:
            out.append(m.group(1))
    return out


def pushchecks(name):
    t = C.rd(name) if os.path.isfile(os.path.join(D, name)) else ''
    # ### a refused push reads "REFUSED AT THE TOOL (pushcheck exit 13)" (the papers` capture :4) ; matched by its exit, once a refusal
    # ### (mended after the closing dry of 18:42:12Z, whose matcher read 0 against events (24))
    return t.count('pushcheck CLEAR'), len(re.findall(r'\(pushcheck exit \d+\)', t)), len(done_captures(name))


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R424)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b814_close.py scans)' % (ACT, C.utc()), '',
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
    for l in lines_of('b814_keys.txt'):
        m = re.match(r'KEY [A-Z0-9]+-([A-Z]+)', l)
        if m:
            c[m.group(1)] += 1
    return c


def gate_items():
    out = {}
    for k in ORDER:
        m = [re.match(r'^## THE ITEMS: (\d+)', l) for l in lines_of('b814_gate_read_%s.txt' % k)]
        m = [x for x in m if x]
        out[k] = int(m[-1].group(1)) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines."""
    out = {}
    for l in lines_of('b814_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def feet(name):
    return [l for l in lines_of(name) if l.startswith('### ###')]


def maps_line():
    hit = [l for l in lines_of('b814_safe.txt') if 'MAP OF LEAN' in l]
    if not hit:
        return 'NO MAPS LINE IN data/b814_safe.txt'
    a = re.search(r'MAP OF LEAN: PAPERS (\d+) ; TABLES (\d+) ; ROWS (\d+) ; DECLARATIONS (\d+) ; CITATIONS (\d+), BY A SECOND METHOD (\d+), (EQUAL|DIFFERS) ; REFUSED (\d+)', hit[-1])
    b = re.search(r'BETWEEN PAPERS: PAPERS (\d+) ; POINTERS (\d+), INWARD (\d+), OUTWARD (\d+) ; BY A SECOND METHOD (\d+), (EQUAL|DIFFERS)', hit[-1])
    if not a or not b:
        return 'THE MAPS LINE NOT READ'
    return ('THE MAP OF LEAN %s papers, %s rows, %s citations, by a second method %s, %s, refused %s ; THE MAP BETWEEN PAPERS %s pointers, by a second '
            'method %s, %s' % (a.group(1), a.group(3), a.group(5), a.group(6), a.group(7), a.group(8), b.group(2), b.group(5), b.group(6)))


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b814_remote_heads.txt')
    ev = tagged(('b814_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b814_defects.txt',), r'^    \(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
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
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b814_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    ej = json.load(io.open(os.path.join(D, 'b814_editions.json'), encoding='utf-8'))
    aj = json.load(io.open(os.path.join(D, 'b814_editions_accepted.json'), encoding='utf-8'))
    eds = ej['papers']
    acc = dict((p['edition'], p) for p in aj['papers'])
    syn = [l for l in lines_of('b814_editions.txt') if l.strip().startswith('SYNTHETIC:')]
    syn_ok = sum(1 for l in syn if l.rstrip().endswith('AS WANTED') and not l.rstrip().endswith('NOT AS WANTED'))
    ppcap = done_captures(PP_CAP)
    erj = json.load(io.open(os.path.join(D, 'b814_errata.json'), encoding='utf-8'))
    llj = json.load(io.open(os.path.join(D, 'b814_ledgerlines.json'), encoding='utf-8'))
    amend = json.load(io.open(os.path.join(D, 'b814_amendments.json'), encoding='utf-8'))
    n_amend = len(amend.get('rows') or []) if isinstance(amend, dict) else len(amend)
    pcr = dict((n, pushchecks(f)) for n, f in (('relay', RELAY_CAP), ('papers', PP_CAP), ('gated', SAFE_CAP)))
    pp_commits = [c[:8] for b in backs if b['repo'] == 'PLACE-papers' for c, _s in b['rows']]
    written = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha')) + sum(1 for p in aj['papers'] if p.get('read_back'))
    run_h = C.hours(OPENING, now) - wait / 3600.0
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    case_shown = ('NO GATE PRINTED AN ITEM AND NO PAPER WAS CARRIED: the twenty papers stand inside at one tag of the kernel'
                  if sum(v or 0 for v in gi.values()) == 0 and len(en) == len(ORDER) else 'A GATE PRINTED AN ITEM OR A PAPER WAS CARRIED')
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s ; read at (14)' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), a plan act for the deposit of the gated set'
    over_d = ('NOT USED: the editions pushed by %s, the last gate begun at %s (hour %.2f), the close begun at %s (hour %.2f), before %s' % (
        (ppcap[0][11:] if ppcap else 'NONE'), LAST_GATE_AT[11:], C.hours(OPENING, LAST_GATE_AT), begun[11:], C.hours(OPENING, begun), CLOSE_BY[11:]))
    defaults = [(a, b, c if c else (root_d if a.startswith('the root') else over_d)) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay c9394e2e): amendment row 1 ; the pass, the post-push suite, the mirror and the Project set moved to the deposit act ; '
         'data/b814_remote_heads.txt read in the post-push suite`s place ; THE STANDING RULE TO MIRROR AFTER THE LAST PUSH TAKES THIS EXCEPTION: no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b814-preroot in the relay and the papers, push-b814-safe in the gated clone (made by the one-call tool), each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R424)`s words ; amendment rows %d' % n_amend),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks, the act`s tools and the papers` new files'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, from the captures: '
         + ' ; '.join('%s CLEAR %d, REFUSED %d, DONE %d' % (n, a, b, c) for n, (a, b, c) in pcr.items()) + ' ; a refused push sent again after its step row`s commit ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit and route: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back ; the step rows committed before each push' % ', '.join(pp_commits)),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at :11599, :12510, :14590, :15820 and :18950 (events (19), (27), (32) and the rows after (37)) ; NOT KEPT at '
         ':10734 (defect (a)), :13598 (one read-only Grep before it, defect (d)) and :17566 (writes before it, defect (e)) ; writes lost 0 at each'),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay c9394e2e), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'as (R397)(2)(m) above ; no memory note read or written before the chain read'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each of the twenty put to the gate in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the keys and registry tools mended at 41a5c9ff before their next run (events (22)) ; six tools mended for [W9] at a5e5e924 '
         '(events (31)) ; the ERRATA tool mended at d5b3d24c before its next run (xi kept in the headings) ; this close tool mended forward %d time(s) after its first commit ; '
         'no pushed commit rewritten' % mends),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question alone, put as banked (data/b814_put_*.json) ; no question of (6)(e)'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT in the carries: the entry tool`s twenty words from the gate reads, its self-test 25 of 25 ; '
         'the ledger-line tool`s needles each counted in its bank, %s ; the ERRATA tool`s form lines and sections read at the papers` HEAD, %s' % (
             re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b814_ledgerlines.txt')).group(1), re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b814_errata.txt')).group(1))),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m) above'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: at the control paper`s gate every line holding a figure of five or more places printed by its number '
         '((6)(a)) ; the seat`s reads by hand masking each such figure ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card read at step zero (events (6)) ; no letter withdrawn, no pushed row rewritten'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop at this act'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R424)(2)(cg) below'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the push branches moved forward by the one-call tool'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the ferry scan, the intake, the read-first, the events, defects, misses and step-zero banks '
         'committed by 68197708 (step 5), before component 1'),
        ('(R424)(2)(cf)', 'THE TOOLS OF b812', 'USED: the keys, registry, builder, re-pin, gate, reference, entry, ledger-line, ERRATA, remote-heads and close tools under this act`s '
         'name, each committed before its run ; the synthetic rows run before the dry run, %d of %d AS WANTED, REPLACE-PART and INSERT-AFTER among them ; the re-pin reader its list '
         'and counts set and nothing else of it edited ; the print sentences tool, the waiting-items tool and the source-row tool not run' % (syn_ok, len(syn))),
        ('(R424)(2)(cg)', 'THE PARTS BY (2)(af)', 'USED: the nineteen editions at papers a3c4e33c with their registry rows at 39f53dcd, pushed at %s ; the re-pin reader and the '
         'builder`s check at 5e7ef24c ; the control paper by [W9] at 09f1cc2c and 74a8e8bf ; each gate read pushed before the next ; each entry pushed and read back, its banks '
         'pushed before the next ; the ledger line and the dated lines at papers ad210609, pushed and read back' % (ppcap[0][11:] if ppcap else 'NONE')),
        ('(R424)(2)(ch)', 'THE REPEATS RESTATED', 'USED in the restatement at step zero and after each summary'),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R424)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b814_close.py closing)' % (ACT, now), '',
         '### The ruling (R424), delivered as three files: part 1, 40,969 bytes, sha256 3572fe1e500ef76b (data/b814_ferry.txt ; its texts data/b814_texts.txt) ;',
         '### part 2 dated 2026-12-15, the act`s date, 274,437 bytes, e5e05769496c8f97 (data/b814_keys.txt) ; the dating of 2026-12-16 (1b9a710b04ac295c) not banked ;',
         '### the first delivery of 40,064 bytes withdrawn and replaced whole by the author`s word, one event, no miss (events (3)).',
         '### The opening row relay c7e73a0f at %s ; the ceiling 8 h by (3)(a), to %s, the root`s wait apart ; the editions by %s ; the last gate to begin by %s ; '
         'the close priced to begin by %s ;' % (OPENING, CEILING_END, EDITIONS_BY[11:], GATE_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (10)): run to the root`s question %.2f ; PAUSED 0.00 (no pause asked) ; step zero whole at %s (hour %.2f) ; the nineteen editions written at %s '
         '(hour %.2f) and pushed at the papers` first capture that reads DONE, %s (hour %.2f, %.2f h after step zero) ; the control paper written by [W9] at %s (hour %.2f) ; '
         'the last gate begun at %s (hour %.2f) ; the last entry at %s (hour %.2f) ; the close begun at %s (hour %.2f), the commit that added the close tool, before any run '
         'of it ; the close`s hour %s.' % (
             run_to_q, STEPZERO_END[11:], C.hours(OPENING, STEPZERO_END), EDITIONS_AT[11:], C.hours(OPENING, EDITIONS_AT),
             ppcap[0][11:] if ppcap else 'NONE', C.hours(OPENING, ppcap[0]) if ppcap else -1.0, C.hours(STEPZERO_END, ppcap[0]) if ppcap else -1.0,
             EPS_AT[11:], C.hours(OPENING, EPS_AT), LAST_GATE_AT[11:], C.hours(OPENING, LAST_GATE_AT), LAST_ENTRY_AT[11:], C.hours(OPENING, LAST_ENTRY_AT),
             begun[11:], C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE ROOT`S WAIT, apart from the ceiling by (3)(a): %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'][11:], C.hours(OPENING, rw['ask']), rw['end'][11:], wait, wait / 3600.0))
             if rw and rw['ask'] and rw['end'] else ('asked %s, NOT ANSWERED at this page' % rw['ask'][11:] if rw and rw['ask'] else 'NOT ASKED at this page')), '',
         '## (1) b813 AT ITS WEIGHT AND THE CORRIGENDUM (data/b814_corrigendum.txt)', '  ' + C.foot('b814_corrigendum.txt'),
         '  the lines (fg), (fh) and (fi) entered in this act`s corrigendum bank with the seat`s read beneath each, with corrigenda row (131) ; in no ledger of the papers ; '
         'open to the author`s strike ; b813`s leftovers committed at relay 77246949 (events (2))', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 464 KEYS OF PART 2 IN TWENTY PAPERS, BY GROUP: %s ; IN ALL %d (data/b814_keys.txt, read by its KEY lines)' % (
             ' ; '.join('%s %d' % (GROUPS.get(g, g), n) for g, n in sorted(kk.items(), key=lambda kv: 'FRSV'.find(kv[0]))), sum(kk.values())),
         '    ' + (feet('b814_editions.txt')[0] if feet('b814_editions.txt') else 'NO VERDICT LINE'),
         '  THE SYNTHETIC ROWS OF (2)(cf), run and printed before the dry run: %d, AS WANTED %d, REPLACE-PART and INSERT-AFTER among them ; no kind stopped' % (len(syn), syn_ok),
         '  THE TWENTY COMPOSITIONS AGAINST THEIR DIGESTS, AND THE TWENTY EDITIONS (WRITTEN or NOT WRITTEN WITH ITS CAUSE):']
    for p in eds:
        a = acc.get(p['edition'])
        if p.get('comp_sha') == p.get('want_sha'):
            disp = 'WRITTEN (papers a3c4e33c)'
        elif a and a.get('read_back') and a.get('comp_sha') == p.get('comp_sha'):
            disp = ('NOT WRITTEN BY (4)(a) at its first run, one blank line from part 2 (key CT-F4, events (21)) ; WRITTEN by the author`s word [W9] at its own composition '
                    '(papers 09f1cc2c, data/b814_editions_accepted.txt)')
        else:
            disp = 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-62s keys %3s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + (feet('b814_editions.txt')[-1] if feet('b814_editions.txt') else 'NO VERDICT LINE'),
          '    ' + C.foot('b814_editions_accepted.txt'),
          '    THE EDITIONS WRITTEN: %d of 20 ; NOT WRITTEN 0 at this page' % written,
          '  THE REGISTRY ROWS of (9)(c): ' + C.foot('b814_registry.txt') + ' ; and ' + C.foot('b814_registry_accepted.txt'),
          '  THE RE-PIN READER OF (4)(d): ' + C.foot('b814_repin.txt'),
          '    and ' + C.foot('b814_repin_accepted.txt'),
          '  THE BUILDER`S CHECK OF (5): ' + C.foot('b814_builder_check.txt') + ' ; ROWS NAMED 0',
          '    and ' + C.foot('b814_builder_check_twenty.txt') + ' ; ROWS NAMED 0',
          '  THE TWENTY GATES, IN (6)`S ORDER, EACH WITH ITS ITEMS (data/b814_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n = gi.get(k)
        G.append('    gate %2d, %s, in the place of %s: ITEMS %s' % (i, TITLES[k], EARLIER[k], 'UNREAD' if n is None else n))
    G += ['      the read by hand of (6)(b) in each: each sentence its keys wrote beside the statement it names at v0.61, and every other sentence on the criterion at '
          'the family (for the six of the re-pin alone, every sentence on the criterion at the control) ; none of the six kinds of item',
          '    THE LINES PRINTED FOR THE CLOSING, EACH NOT AN ITEM:']
    G += ['      ' + x for x in GATE_LINES]
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in NOQ if k in en), ' ; '.join(TITLES[k] for k in NOQ if k in en)),
          '  THE QUESTION OF (6)(e) AND ITS ANSWER: NONE PUT, no gate printing an item ; the transcript`s record of the questions put, the root`s among them:']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    G += ['  THE ENTRIES ON AN ANSWER ((6)(e)), %d: NONE, no question put' % sum(1 for k in ONQ if k in en),
          '  THE PAPERS ENTERED: %d of 20, each in its predecessor`s place ; CARRIED %d ; the gated repository at %s, %d papers inside, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), len(ORDER) - len(en), (gated['remote'] or 'UNREAD')[:8], len(gtree)),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at each entry and at the last by the builders committed there: %s (data/b814_safe.txt)' % maps_line(),
          '  THE LEDGER LINE [L1]: ENTERED at OPEN_TRAILS %s, papers ad210609 -- %s' % (', '.join(':%d' % r['ot_line'] for r in llj['rows']), C.foot('b814_ledgerlines.txt')),
          '  THE ENTRIES OF ERRATA: NONE FILED, as (9)(b) says ; THE DATED LINES -- %s' % C.foot('b814_errata.txt'),
          '    the dated lines, one for each edition, eight naming its deposited edition and twelve saying the paper has none: %s' % ', '.join(
              '%s :%d' % (r['item'].split()[-1], r['er_line']) for r in erj['rows'] if r['item'].startswith('dated')),
          '    ' + SEVEN_LINE,
          '  THE CORRIGENDUM LINES (fg), (fh) AND (fi): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: the eight delivered ([W1] to [W8], [W8] before [W7]) BANKED at data/b814_author_words.txt :2 to :11 by tools/standing/append.py at 14:55:48Z, '
          'before any clause resting on one ; [W9], the author`s word of 15:55:20Z, appended at :14 at 15:57:07Z ; none struck ; [W4] read and not used, no flag set',
          '  THE LIST OF (3)(d): data/b814_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED']
    G += ['  %-48s -> %-44s %s' % d for d in defaults]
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
          '  events %d (data/b814_events.txt) ; defects %d (data/b814_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df)),
          '  the misses: data/b814_misses.txt, none of the seat`s at step zero, item (1) the navigator`s by [W9], carried as (12) below', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- nineteen compositions equal to part 2`s digests, no key returned ; the control paper`s composition one blank line from part 2`s digest (key CT-F4, '
          'the navigator`s miss (1)), accepted as v1.11 by the author`s word [W9] (data/b814_editions.txt, data/b814_editions_accepted.txt) ; a control on seen data, as the ruling says' % (
              'DOES NOT HOLD AS WORDED' if sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha')) == 19 else 'READ BELOW'),
          '  (N2) %s -- the re-pin reader SAME at every disposition over the nineteen and over v1.11, none NOT READ (data/b814_repin.txt, data/b814_repin_accepted.txt), and the builder '
          'in its check mode refused no row of the twenty (data/b814_builder_check_twenty.txt) ; in part a control, the rows this act adds and the Pair paper`s a test' % (
              'HOLDS' if 'SAME 545, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0' in C.foot('b814_repin.txt') and 'SAME 121, MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0'
              in C.foot('b814_repin_accepted.txt') and 'THE TWENTY REFUSED 0' in C.foot('b814_builder_check_twenty.txt') else 'DOES NOT HOLD'),
          '  (N3) %s -- with the lines of (6)(b) read as it says and the read by hand among its reads, the gate printed an item against %d paper(s) of 20 (none expected) ; '
          'entered without a question %d of 20 ; a test' % (
              'HOLDS' if sum(1 for k in ORDER if gi.get(k)) == 0 and all(gi.get(k) is not None for k in ORDER) else 'DOES NOT HOLD',
              sum(1 for k in ORDER if gi.get(k)), sum(1 for k in NOQ if k in en)),
          '  (N4) %s -- questions put before the root %d in %d call(s), headers %s ; papers carried by (3)(c) %d ; commits not at their remote: %s ; the gated entries not at '
          'its remote: %s ; the scans: %s ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq == 0 and len(en) == len(ORDER) and 'HOST FORMS 0' in sc else 'READ BELOW', nq, len(qasked),
              ', '.join(h for a in qasked for h in a['headers']) or 'NONE', len(ORDER) - len(en), ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE',
              ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))',
          '  the case the banks show, said in the question: %s' % case_shown,
          '  the root`s answer: %s' % root_line,
          '  the act root: ' + act_root(), '',
          '### ### **b814 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 20 BY 464 KEYS, NINETEEN AT PART 2`S DIGEST AND ONE BY [W9] ; RE-PIN SAME AT EVERY ROW ; CHECK (5) REFUSED 0 ; '
          'GATES 20 READ, ITEMS %d ; ENTERED %d OF 20 (%d WITHOUT A QUESTION, %d ON AN ANSWER), CARRIED %d ; LEDGER LINES %d ; ERRATA ENTRIES %d, DATED LINES %d ; QUESTIONS BUT '
          'THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 8 WITH THE ROOT`S WAIT APART.**' % (
              written, sum(v or 0 for v in gi.values()), len(en), sum(1 for k in NOQ if k in en), sum(1 for k in ONQ if k in en), len(ORDER) - len(en),
              len(llj['rows']), sum(1 for r in erj['rows'] if r['item'].startswith('E-')), sum(1 for r in erj['rows'] if r['item'].startswith('dated')), nq, run_h)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN')
    if re.search(r'\d+\.\d{5,}', text):
        sys.exit('### THE PAGE WOULD CARRY A FIGURE OF FIVE OR MORE PLACES -- NOTHING WRITTEN')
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
