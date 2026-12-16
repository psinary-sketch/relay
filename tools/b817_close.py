# -*- coding: utf-8 -*-
"""tools/b817_close.py -- b817, (R427)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b816's close (tools/b816_close.py) carried under this act's name by tools/standing/fold.py carry ((R427)(2)(co)) and written whole for this
act by the Write tool: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read,
with its act-level names set to this act's at import; b817's keys tool read for its identifiers alone (the planted control of the identifier
scan). The scans() route is b816's unchanged, its words (R427). The act root read from data/act_roots.txt; the events and defects counted over
the act's banks.

CHANGED FROM b816's: two papers, the criterion paper v3.9 and Index Arity at the Critical Line v1.9 (the gate tool's ORDER, the ERRATA tool's
PAPERS), titles and earlier editions read from those tools, not typed; the groups K, H and V read from part 2's KEY lines; the gates' items read
from the items banks beside the reads (data/b817_gate_items_<key>.txt, defect (e)); the two entries without a question by (6)(d), no question
of (6)(e); the plan of (7), its five tables and its matters read from data/b817_deposit_plan.txt and the seat's read beside it; two dated lines
of ERRATA and no entry ((9)(c)); the root's case read from the plan's tables by (14); the times and commits each from this act's step rows
(data/b817_steps.json) and the tools' stamps, as each comment names; the clauses of (R427)(2) with their uses at this act; the expectations
(N1) to (N5) of (R427). The push checks counted from the three captures; the root's question, answer and wait read from the transcript and the
composer's bank (C.waits()), and no root word typed into the tool; the hours paused 0, no pause asked. Committed before any run.

  python -X utf8 -u tools/b817_close.py scans dry|bank
  python -X utf8 -u tools/b817_close.py closing dry|write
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
import b817_worklist as K   # noqa: E402
import b817_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b817_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER: the two papers and their editions)
import b817_errata as ER    # noqa: E402  (PAPERS: the short titles and the deposits, read at the dated lines)
import b790_close as C      # noqa: E402

ACT = 'b817'
NL = '\n'
OPENING = '2026-12-16T01:19:22Z'        # ### the opening row, step 1 (relay 8396ea4c)
CEILING_END = '2026-12-16T05:19:22Z'    # ### 4 h by (3)(a), the root's wait apart (data/b817_price.txt)
GATE_BY, PLAN_BY, CLOSE_BY = '2026-12-16T02:19:22Z', '2026-12-16T03:19:22Z', '2026-12-16T04:55:22Z'   # ### data/b817_price.txt: hours 1.00, 2.00, 3.60
STEPZERO_END = '2026-12-16T01:32:14Z'   # ### step zero's last banks, relay 2e2517c6 (step 4)
EDITIONS_BY = '2026-12-16T02:02:14Z'    # ### half an hour after it ((3)(c))
EDITION_AT = '2026-12-16T01:40:14Z'     # ### the editions committed, papers 0fc03312 (step 6)
GATE_AT = {'OPP': '2026-12-16T02:00:55Z', 'ARITY': '2026-12-16T02:04:49Z'}   # ### each gate's check begun, its stamp (data/b817_gate_<key>.txt :1)
ENTRY_AT = '2026-12-16T02:15:58Z'       # ### the entries' relay commit ca6330ce, step 16 (events (29))
PLAN_AT = '2026-12-16T02:27:16Z'        # ### the plan tool's write begun, its stamp (data/b817_deposit_plan.txt :1; events (31))
SCANS = 'b817_close_scans'
CLOSING = 'b817_closing.txt'
HOOK_BANK = 'data/b817_hook_refusals.txt'
GATED_AT = 'c018ce0f'   # ### the gated repository's main at the act's start (b816's entry)
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b817_relay_push-b817-preroot_push_out.txt'
PP_CAP = 'b817_PLACE-papers_push-b817-preroot_push_out.txt'
SAFE_CAP = 'b817_Leveled-Foundations-Safe_push-b817-safe_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP))

ORDER = tuple(GT.ORDER)
SHORT = dict((P[0], P[1]) for P in ER.PAPERS)
DEPOSITED = dict((P[0], P[2]) for P in ER.PAPERS)
TITLES = dict((k, '%s %s' % (SHORT[k], ER.version(GT.EDITIONS[k]))) for k in ORDER)
EARLIER = dict((k, ER.version(GT.EARLIER[k])) for k in ORDER)
GROUPS = dict(K='GROUP K, in the criterion paper', H='GROUP H, the row for ζ in Index Arity`s §3', V='THE VERSION KEYS, one a paper')
GATE_NOTES = (
    'the criterion paper: C33`s undecided seven ; "At ζ itself" set over the list v3.8 opened otherwise (data/b817_gate_read_OPP.txt :53, :62 to :63, :80)',
    'Index Arity: a reader may take "(A2)" for the verdict, which A3`s status holds (data/b817_gate_read_ARITY.txt :43, :55) ; its dated line of ERRATA '
    'sets the verdict beside A3 (events (33))',
)
TABLES = (   # ### (letter, the foot's needle for its rows, the seat's read after the hand read)
    ('A', r'TABLE A: ROWS (\d+) ; CELLS NOT READ (\d+)', 'the six group cells read by hand from REGISTRY`s blocks, none of the d1 group ; (P3) seven companions by the registry where the matcher read 5 ; the 8 differences 0 by hand ; NOT READ after the read 0'),
    ('B', r'TABLE B: KERNELS (\d+) ;.*?CELLS NOT READ (\d+)', 'every cited tag at its remote naming the cited commit ; no later tag ; all public ; Zenodo records for 4, each older than the cited tag ; NOT READ after the read 0'),
    ('C', r'TABLE C: THE MONOGRAPH`S PUBLIC FILES (\d+) ;.*?CELLS NOT READ (\d+)', 'public files with no paper inside 3 by hand where the matcher read 5 (two of them earlier names of d1-5 and d1-8) ; the versions` listing HTTP 400, NOT READ after the read 1'),
    ('D', r'TABLE D: PAPERS \d+ READ ; LINES (\d+) ;.*?CELLS NOT READ (\d+)', 'a private repository in 3 papers, as the navigator`s lead ; NOT READ after the read 0'),
    ('E', r'TABLE E: FILES (\d+) ;.*?CELLS NOT READ (\d+)', 'every kind 0, no byline line ; NOT READ after the read 0'),
)
SEAT_MATTERS = ('(S2) 14 kernels with no Zenodo record found', '(S4) 4 kernel records older than the cited tag, a new version of each recommended',
                '(S5) 2 SIDE-explicit-formula rows not in the print (MAP_OF_LEAN.md :170, :172)')
NOT_TAKEN = (
    'What (R425)(7) and (R426)(7) name, each as it says there, the row for ζ of Index Arity apart, which group H took ((12)).',
    'A print of the axioms of SIDE-dirichlet-mod-24 at its tag, a build, listed among the matters ((12)).',
    'The text of each record`s page, which the navigator holds in draft and enters in the ruling of the act that opens the records ((12)).',
    'The entries of ERRATA the navigator owes on the monograph`s deposited edition ((12)).',
)
LEFT = (
    'To the navigator`s seat: THE ITEMS OF THIS ACT`S GATES: NONE (data/b817_gate_items_OPP.txt and _ARITY.txt, THE ITEMS: 0) ; each row (4)(d) or (5) '
    'names: NONE (the re-pin reader SAME at every disposition, the builder REFUSED 0) ; each cell of the plan NOT READ: the monograph record`s versions` '
    'listing (HTTP 400) ; the list of matters, block [P]`s 7 and the seat`s 3, with the author`s answers as they come ; the seat`s three notes of the gate reads, '
    'each above.',
    'To each paper`s next edition: its waiting items, none added by this act`s gates ; its lines of table D, where the author`s answer on that matter gives them a key.',
    'THE CONTENT OF THE WAVE`S PAPERS AFTER THIS ACT ([W2], [W3]): the papers inside the gate change by the last editions of the deposit alone, which carry '
    'what the plan`s matters settle and no new content, and research that comes after is collected apart under the author`s rubric for work after this wave, '
    'until the author says otherwise.',
    'To the author`s word: what (R421)(12) leaves to it, each as it says there ; and the path of the host in the relay`s history, which the list of matters names.',
    'To later Lean acts and to the next act that edits tools: what (R421)(12), (R423)(11), (R424)(12), b815`s closing and b816`s closing leave to each, as they '
    'say there ; and from this act: the plan tool`s child output split on LF alone (defect (i)) ; the entry tool`s carrier read from a line the gate reads must '
    'hold (defect (e)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: each push capture read masked straight after its push, before it was staged'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop at this act'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR entered'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: no question of (6)(e), the gates printing no item'),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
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
    # ### a refused push reads "REFUSED AT THE TOOL (pushcheck exit 13)" ; matched by its exit, once a refusal (b816's mend)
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
    L = ['%s -- (R427)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b817_close.py scans)' % (ACT, C.utc()), '',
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
    for l in lines_of('b817_keys.txt'):
        m = re.match(r'KEY [A-Z0-9]+-([A-Z]+)\d', l)
        if m:
            c[m.group(1)] += 1
    return c


def gate_items():
    """{key: items} from the items bank written beside each gate read (defect (e)), the line the entry tool reads"""
    out = {}
    for k in ORDER:
        m = [re.match(r'^## THE ITEMS: (\d+)', l) for l in lines_of('b817_gate_items_%s.txt' % k)]
        m = [x for x in m if x]
        out[k] = int(m[-1].group(1)) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines."""
    out = {}
    for l in lines_of('b817_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def feet(name):
    return [l for l in lines_of(name) if l.startswith('### ###')]


def maps_line():
    hit = [l for l in lines_of('b817_safe.txt') if 'MAP OF LEAN' in l]
    if not hit:
        return 'NO MAPS LINE IN data/b817_safe.txt'
    a = re.search(r'MAP OF LEAN: PAPERS (\d+) ; TABLES (\d+) ; ROWS (\d+) ; DECLARATIONS (\d+) ; CITATIONS (\d+), BY A SECOND METHOD (\d+), (EQUAL|DIFFERS) ; REFUSED (\d+)', hit[-1])
    b = re.search(r'BETWEEN PAPERS: PAPERS (\d+) ; POINTERS (\d+), INWARD (\d+), OUTWARD (\d+) ; BY A SECOND METHOD (\d+), (EQUAL|DIFFERS)', hit[-1])
    if not a or not b:
        return 'THE MAPS LINE NOT READ'
    return ('THE MAP OF LEAN %s papers, %s rows, %s citations, by a second method %s, %s, refused %s ; THE MAP BETWEEN PAPERS %s pointers, by a second '
            'method %s, %s' % (a.group(1), a.group(3), a.group(5), a.group(6), a.group(7), a.group(8), b.group(2), b.group(5), b.group(6)))


def plan_tables():
    """[(letter, rows, cells NOT READ by the tool, the seat's read)] from the plan bank's table feet; None where a foot is not read"""
    t = C.rd('b817_deposit_plan.txt')
    out = []
    for x, rx, read in TABLES:
        m = re.search(rx, t)
        out.append((x, int(m.group(1)) if m else None, int(m.group(2)) if m else None, read))
    return out


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b817_remote_heads.txt')
    ev = tagged(('b817_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b817_defects.txt',), r'^    \(([a-z]+)\) ')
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
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b817_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    ej = json.load(io.open(os.path.join(D, 'b817_editions.json'), encoding='utf-8'))
    eds = ej['papers']
    syn = [l for l in lines_of('b817_editions.txt') if l.strip().startswith('SYNTHETIC:')]
    syn_ok = sum(1 for l in syn if l.rstrip().endswith('AS WANTED') and not l.rstrip().endswith('NOT AS WANTED'))
    ppcap = done_captures(PP_CAP)
    rlcap = done_captures(RELAY_CAP)
    erj = json.load(io.open(os.path.join(D, 'b817_errata.json'), encoding='utf-8'))
    llj = json.load(io.open(os.path.join(D, 'b817_ledgerlines.json'), encoding='utf-8'))
    amend = json.load(io.open(os.path.join(D, 'b817_amendments.json'), encoding='utf-8'))
    n_amend = len(amend.get('rows') or []) if isinstance(amend, dict) else len(amend)
    pcr = dict((n, pushchecks(f)) for n, f in (('relay', RELAY_CAP), ('papers', PP_CAP), ('gated', SAFE_CAP)))
    pp_commits = [c[:8] for b in backs if b['repo'] == 'PLACE-papers' for c, _s in b['rows']]
    equal = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha'))
    written = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha') and p.get('read_back') in (True, 'True'))
    returned = sum(len(p.get('returned') or []) for p in eds if isinstance(p.get('returned'), list))
    n_items = sum(v or 0 for v in gi.values())
    carried = len(ORDER) - len(en)
    repin_same = bool(re.search(r'DISPOSITIONS (\d+): SAME \1,', C.foot('b817_repin.txt')))
    builder_zero = 'THE TWO EDITIONS REFUSED 0' in C.foot('b817_builder_check.txt')
    pt = plan_tables()
    tables_whole = all(r is not None for _x, r, _n, _s in pt)
    e_foot = [l for l in feet('b817_deposit_plan.txt') if 'TABLE E:' in l]
    e_kinds = re.findall(r'(A FOLDER OF A HOST|AN ADDRESS|AN ACCOUNT NAME|A PRIVATE NAME|THE AUTHOR`S NAME OUTSIDE A BYLINE) (\d+)', e_foot[-1] if e_foot else '')
    e_hits = sum(int(n) for _w, n in e_kinds) if e_kinds else None
    d_foot = [l for l in feet('b817_deposit_plan.txt') if 'TABLE D:' in l]
    d_priv = re.search(r'PAPERS NAMING A PRIVATE REPOSITORY (\d+)', d_foot[-1] if d_foot else '')
    d_priv = int(d_priv.group(1)) if d_priv else None
    n_matters = 7 + len(SEAT_MATTERS)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    other = not tables_whole or e_hits != 0
    case_shown = ('THE PLAN`S TABLES BANKED WHOLE AND TABLE E COUNTING NO HIT: rows %s ; cells NOT READ by the tool %s, after the seat`s read 1 ; table E hits by '
                  'kind %s ; matters %d' % (', '.join('%s %s' % (x, r) for x, r, _n, _s in pt), ', '.join('%s %s' % (x, n) for x, _r, n, _s in pt),
                                            ', '.join('%s %s' % (w.lower(), n) for w, n in e_kinds) or 'UNREAD', n_matters)) if not other else (
        'A TABLE NOT BANKED OR TABLE E COUNTING A HIT: rows %s ; table E hits %s' % (', '.join('%s %s' % (x, r) for x, r, _n, _s in pt), e_hits))
    recommended = ('an act that writes the last editions of the deposit, under its own ruling, once the author has answered the plan`s matters' if not other
                   else 'another the author names')
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s ; read at (14)' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = ('NOT USED: the editions pushed at %s, the second gate begun at %s (hour %.2f), the plan begun at %s (hour %.2f), the close begun at %s '
              '(hour %.2f), before %s' % ((ppcap[0][11:] if ppcap else 'NONE'), GATE_AT['ARITY'][11:], C.hours(OPENING, GATE_AT['ARITY']), PLAN_AT[11:],
                                         C.hours(OPENING, PLAN_AT), begun[11:], C.hours(OPENING, begun), CLOSE_BY[11:]))
    defaults = []
    for a, b, c in DEFAULTS:
        if c is None:
            c = root_d if a.startswith('the root') else over_d
        defaults.append((a, b, c))
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 156d50f9): amendment row 1 ; the pass, the post-push suite, the mirror and the Project set moved to the deposit act ; '
         'data/b817_remote_heads.txt read in the post-push suite`s place ; THE STANDING RULE TO MIRROR AFTER THE LAST PUSH TAKES THIS EXCEPTION: no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b817-preroot in the relay and the papers, push-b817-safe in the gated clone (made by the entry tool), each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R427)`s words ; amendment rows %d' % n_amend),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks, the act`s tools, the papers` new files and ledgers and the gated entries'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, from the captures: '
         + ' ; '.join('%s CLEAR %d, REFUSED %d, DONE %d' % (n, a, b, c) for n, (a, b, c) in pcr.items()) + ' ; the refused push of the papers sent again after the step rows were committed ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit and route: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back ; the step rows committed before each push' % ', '.join(pp_commits)),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at :29855, :30791 and :32752 (events (10), (20), and the restatement of 02:50Z) ; NOT KEPT at :31743 (the stage of ARITY before it, defect (f)) ; writes lost 0 at each'),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 156d50f9), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'as (R397)(2)(m) above ; no memory note read or written before the chain read'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each paper put to the gate in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the reference tool`s label at a4f7f534 (defect (d)) ; the entry tool`s carrier set to the items banks at c869f413 (defect (e)) ; '
         'the plan tool`s control at 613dfeb7 (defect (h)) ; the ERRATA tool`s sentence at 36bd5bcc ; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten' % mends),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question put as banked ; no question of (6)(e) ; the matters of (7)(f) printed and not put'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT in the carries: the ledger-line tool`s needles each counted in its bank, %s ; the ERRATA tool`s form lines and sections read at the papers` HEAD, %s, '
         'its sentence for Index Arity set after the dry read' % (re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b817_ledgerlines.txt')).group(1), re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b817_errata.txt')).group(1))),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m) above'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT in every bank: the gates` masks, each such line printed by its number ((6)(a)) ; every scratch read masked by (15) whole ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card read at step zero (events (5)) ; no letter withdrawn, no pushed row rewritten'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop at this act'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED, NOT KEPT AT TWO ENDS: as (R427)(2)(cp) below'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the push branches moved forward by the one-call tool'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the ferry scan, the intake, the read-first, the events, defects, misses and step-zero banks '
         'committed by 2e2517c6 (step 4) and pushed, before component 1'),
        ('(R427)(2)(co)', 'THE TOOLS OF b816, THE PLAN TOOL NEW', 'USED: the keys, registry, builder, re-pin, gate, reference, entry, ledger-line, ERRATA, remote-heads and close tools under this act`s '
         'name, each committed before its run ; counts 2 papers and 11 keys, groups K, H and V ; the synthetic rows run before the dry run, %d of %d AS WANTED, REPLACE-PART across lines among '
         'them ; each label searched for the act before`s names (defect (d) the one missed) ; the re-pin reader its list and counts set and nothing else of it edited ; the plan tool written new, '
         'committed before its run, its six controls run first ; the print sentences tool, the waiting-items tool and the source-row tool not run' % (syn_ok, len(syn))),
        ('(R427)(2)(cp)', 'THE PARTS BY (2)(af)', 'USED: the editions at papers 0fc03312 and 717e944f, pushed at %s, the re-pin and the builder`s check banked and the relay pushed at %s ; the gate reads '
         'each pushed (%s) ; the entries pushed and read back at the gated remote ; NOT KEPT at two ends: the entries` relay banks (ca6330ce) and the plan`s bank (66f1efec) were each committed '
         'and not pushed before the next part began, the relay next pushed at %s (defect (j)) ; the lines of (9) at papers 3be5b773, pushed and read back' % (
             ppcap[0][11:] if ppcap else 'NONE', rlcap[1][11:] if len(rlcap) > 1 else 'NONE', ', '.join(x[11:] for x in rlcap[2:4]), rlcap[4][11:] if len(rlcap) > 4 else 'NONE')),   # ### the fifth DONE capture, which carried both parts' banks (defect (j)); the mend after the dry of 03:21:07Z read the latest
        ('(R427)(2)(cq)', 'THE REPEATS RESTATED', 'USED in the restatement at step zero and after each summary ; met again in kind: a needle typed from the act before (defect (a)), a one-line check '
         'with no catch (defect (b)), a mask printing a fragment of the profile (defect (c)), a planted label of the act before (defect (d)), the chain read after a write (defect (f)), a scratch '
         'run before it was written (defect (g)) ; a pushed bank corrected beside it (defect (e))'),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R427)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b817_close.py closing)' % (ACT, now), '',
         '### The ruling (R427), delivered as three files: the ruling with its ferry and its texts, 45,386 bytes, sha256 8d28a4f235f25505 (data/b817_ferry.txt ; its texts '
         'data/b817_texts.txt) ; the keys dated 2026-12-16, the act`s date, 10,921 bytes, 24793ffa7eae4c64 (data/b817_keys.txt) ; the dating of 2026-12-17 (6649951da993475e) not banked.',
         '### The opening row relay 8396ea4c at %s ; the ceiling 4 h by (3)(a), to %s, the root`s wait apart ; the editions by %s ; the second gate to begin by %s ; '
         'the plan`s run by %s ; the close priced to begin by %s ;' % (OPENING, CEILING_END, EDITIONS_BY[11:], GATE_BY[11:], PLAN_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (10)): run to the root`s question %.2f ; PAUSED 0.00 (no pause asked) ; step zero whole at %s (hour %.2f) ; the editions committed at %s '
         '(hour %.2f) and pushed at the papers` first capture that reads DONE, %s (hour %.2f, %.2f h after step zero) ; the gates begun at %s and %s (hours %.2f and %.2f) ; '
         'the entries` banks at %s (hour %.2f) ; the plan`s run begun at %s (hour %.2f) ; the close begun at %s (hour %.2f), the commit that added the close tool, before any run '
         'of it ; the close`s hour %s.' % (
             run_to_q, STEPZERO_END[11:], C.hours(OPENING, STEPZERO_END), EDITION_AT[11:], C.hours(OPENING, EDITION_AT),
             ppcap[0][11:] if ppcap else 'NONE', C.hours(OPENING, ppcap[0]) if ppcap else -1.0, C.hours(STEPZERO_END, ppcap[0]) if ppcap else -1.0,
             GATE_AT['OPP'][11:], GATE_AT['ARITY'][11:], C.hours(OPENING, GATE_AT['OPP']), C.hours(OPENING, GATE_AT['ARITY']), ENTRY_AT[11:], C.hours(OPENING, ENTRY_AT),
             PLAN_AT[11:], C.hours(OPENING, PLAN_AT), begun[11:], C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE ROOT`S WAIT, apart from the ceiling by (3)(a): %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'][11:], C.hours(OPENING, rw['ask']), rw['end'][11:], wait, wait / 3600.0))
             if rw and rw['ask'] and rw['end'] else ('asked %s, NOT ANSWERED at this page' % rw['ask'][11:] if rw and rw['ask'] else 'NOT ASKED at this page')), '',
         '## (1) b816 AT ITS WEIGHT AND THE CORRIGENDUM (data/b817_corrigendum.txt)', '  ' + C.foot('b817_corrigendum.txt'),
         '  the lines (fo) and (fp) entered in this act`s corrigendum bank with the seat`s read beneath each, with corrigenda row (134) ; in no ledger of the papers ; '
         'open to the author`s strike ; b816`s leftovers committed at relay b77eca28 (events (3))', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 11 KEYS OF PART 2 IN THE TWO PAPERS, BY GROUP: %s ; IN ALL %d (data/b817_keys.txt, read by its KEY lines)' % (
             ' ; '.join('%s %d' % (GROUPS.get(g, g), n) for g, n in sorted(kk.items(), key=lambda kv: 'KHV'.find(kv[0]))), sum(kk.values())),
         '  THE SYNTHETIC ROWS OF (2)(co), run and printed before the dry run: %d, AS WANTED %d, REPLACE-PART across lines among them ; no kind stopped' % (len(syn), syn_ok),
         '  THE TWO COMPOSITIONS AGAINST THEIR DIGESTS, AND THE TWO EDITIONS (WRITTEN or NOT WRITTEN WITH ITS CAUSE):']
    for p in eds:
        if p.get('comp_sha') == p.get('want_sha') and p.get('read_back') in (True, 'True'):
            disp = 'WRITTEN (papers 0fc03312)'
        else:
            disp = 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-62s keys %3s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + (feet('b817_editions.txt')[0] if feet('b817_editions.txt') else 'NO VERDICT LINE'),
          '    ' + (feet('b817_editions.txt')[-1] if feet('b817_editions.txt') else 'NO VERDICT LINE'),
          '    THE EDITIONS WRITTEN: %d of 2 ; NOT WRITTEN %d at this page' % (written, len(eds) - written),
          '  THE REGISTRY ROWS of (9)(d): ' + C.foot('b817_registry.txt') + ' (papers 717e944f)',
          '  THE RE-PIN READER OF (4)(d): ' + C.foot('b817_repin.txt'),
          '  THE BUILDER`S CHECK OF (5): ' + C.foot('b817_builder_check.txt') + ' ; ROWS NAMED 0',
          '  THE GATES, EACH WITH ITS ITEMS (data/b817_gate_items_<key>.txt, the line THE ITEMS, beside data/b817_gate_read_<key>.txt):']
    for i, k in enumerate(ORDER, 1):
        n = gi.get(k)
        G.append('    gate %d, %s, in the place of %s: ITEMS %s' % (i, TITLES[k], EARLIER[k], 'UNREAD' if n is None else n))
    G += ['      the read by hand of (6)(b): each sentence the keys wrote, in its paragraph, beside the rows it names, each row read to its end']
    G += ['    THE SEAT`S NOTES CARRIED TO THE NAVIGATOR, NO ITEM BY (6)(b)`s KINDS, 3:'] + ['      ' + x for x in GATE_NOTES]
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in ORDER if k in en), ' ; '.join(TITLES[k] for k in ORDER if k in en) or 'NONE'),
          '  THE QUESTION OF (6)(e): NONE PUT, the gates printing no item',
          '    the transcript`s record of the questions put, the root`s among them:']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    G += ['  THE PAPERS ENTERED: %d of 2, each in its predecessor`s place ; CARRIED %d ; the gated repository at %s, %d papers inside, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), carried, (gated['remote'] or 'UNREAD')[:8], len(gtree)),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at the last entry by the builders committed there: %s (data/b817_safe.txt)' % maps_line(),
          '  THE PLAN OF (7), data/b817_deposit_plan.txt (begun %s, hour %.2f), with the seat`s read beside it, data/b817_deposit_plan_read.txt:' % (PLAN_AT[11:], C.hours(OPENING, PLAN_AT)),
          '    ' + (feet('b817_deposit_plan.txt')[0] if feet('b817_deposit_plan.txt') else 'NO CONTROLS LINE') + ' (one control a table, and one of the matters, each run first)']
    for x, r, n, s in pt:
        G.append('    TABLE %s: ROWS %s ; CELLS NOT READ BY THE TOOL %s ; its control AS WANTED ; the seat`s read: %s' % (x, 'UNREAD' if r is None else r, 'UNREAD' if n is None else n, s))
    G += ['    THE MATTERS: %d, block [P]`s (M1) to (M7) and the seat`s 3 after its read, printed and not put ; the seat`s added: %s ; (S1) and (S3) of the tool withdrawn by the read as '
          'the matcher`s yield' % (n_matters, ' ; '.join(SEAT_MATTERS)),
          '  THE LEDGER LINE [L1]: ENTERED at OPEN_TRAILS %s, papers 3be5b773 -- %s' % (', '.join(':%s' % r['ot_line'] for r in llj['rows']), C.foot('b817_ledgerlines.txt')),
          '  THE DATED LINES OF ERRATA ((9)(b)) -- %s' % C.foot('b817_errata.txt'),
          '    the dated lines: %s' % ' ; '.join('%s :%s, deposited %s' % (r['item'].split()[-1], r['er_line'], r.get('deposited')) for r in erj['rows'] if r['item'].startswith('dated')),
          '    NO ENTRY OF ERRATA FILED ((9)(c)): entries %d' % sum(1 for r in erj['rows'] if r['item'].startswith('entry')),
          '  THE CORRIGENDUM LINES (fo) AND (fp): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: the six delivered ([W1] to [W6]) BANKED at data/b817_author_words.txt :3 to :8 by tools/standing/append.py at 01:18:59Z (its head), before any clause '
          'resting on one ; none struck ; [W6] read for the restart flag, none set',
          '  THE LIST OF (3)(d): data/b817_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED']
    G += ['  %-48s -> %-44s %s' % d for d in defaults]
    G += ['', '## WHAT (12) NAMES AS NOT TAKEN UP, EACH BY ONE LINE']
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
          '  events %d (data/b817_events.txt) ; defects %d (data/b817_defects.txt), lettered %s ; each defect`s event in the events bank beside the step it met' % (
              len(ev), len(df), ', '.join(df)),
          '  the misses: data/b817_misses.txt, none at step zero, none after', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %d of 2 compositions equal to part 2`s digests, keys returned %d (data/b817_editions.txt)' % (
              'HOLDS' if equal == 2 and returned == 0 else 'DOES NOT HOLD', equal, returned),
          '  (N2) %s -- the gates printed %s item(s) against the two papers, the read by hand of (6)(b) among their reads' % (
              'HOLDS' if all(gi.get(k) == 0 for k in ORDER) else 'DOES NOT HOLD', ', '.join('%s %s' % (k, gi.get(k)) for k in ORDER)),
          '  (N3) %s -- the re-pin reader SAME at every disposition: %s ; the builder`s check refused no row: %s' % (
              'HOLDS' if repin_same and builder_zero else 'DOES NOT HOLD', repin_same, builder_zero),
          '  (N4) %s -- table E hits %s by kind (%s) ; table D`s papers naming a private repository %s, three wanted' % (
              'HOLDS' if e_hits == 0 and d_priv == 3 else 'DOES NOT HOLD', e_hits, ', '.join('%s %s' % (w.lower(), n) for w, n in e_kinds) or 'UNREAD', d_priv),
          '  (N5) %s -- questions put before the root %d ; papers carried %d ; commits not at their remote: %s ; the gated entries not at their remote: %s ; the scans: %s' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq == 0 and carried == 0 and 'HOST FORMS 0' in sc else 'READ BELOW', nq, carried,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))',
          '  the case the banks show, said in the question: %s ; recommended: %s' % (case_shown, recommended),
          '  the root`s answer: %s' % root_line,
          '  the act root: ' + act_root(), '',
          '### ### **b817 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 2 BY 11 KEYS, AT PART 2`S DIGESTS ; RE-PIN SAME AT EVERY ROW ; CHECK (5) REFUSED 0 ; THE GATES READ, '
          'ITEMS %d ; ENTERED %d OF 2 WITHOUT A QUESTION, CARRIED %d ; THE PLAN BANKED, TABLES %d OF 5, MATTERS %d ; LEDGER LINES %d ; ERRATA DATED LINES %d, ENTRIES %d ; '
          'QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 4 WITH THE ROOT`S WAIT APART.**' % (
              written, n_items, len(en), carried, sum(1 for _x, r, _n, _s in pt if r is not None), n_matters, len(llj['rows']),
              sum(1 for r in erj['rows'] if r['item'].startswith('dated')), sum(1 for r in erj['rows'] if r['item'].startswith('entry')), nq, run_h)]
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
