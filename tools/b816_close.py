# -*- coding: utf-8 -*-
"""tools/b816_close.py -- b816, (R426)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b815's close (tools/b815_close.py) carried under this act's name by tools/standing/fold.py carry ((R426)(2)(cl)) and set by hand for this
act by the Write tool: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read,
with its act-level names set to this act's at import; b816's keys tool read for its identifiers alone (the planted control of the identifier
scan). The scans() route is b815's unchanged, its words (R426). The act root read from data/act_roots.txt; the events and defects counted over
the act's banks.

CHANGED FROM b815's: one paper, A Place to Stand v7.12 in the place of v7.11 (the gate tool's ORDER, the ERRATA tool's PAPERS), its title and
earlier edition read from those tools, not typed; the groups J and V read from part 2's KEY lines; no read of (4)(e) (not in this ruling);
the gate with its items read from the gate read's line THE ITEMS; the entry without a question by (6)(d) and no question of (6)(e); one dated
line of ERRATA and no entry ((9)(c)); the root's case read from the gate's items and the entry; the times and commits each from this act's
step rows (data/b816_steps.json) and tools' stamps, as each comment names; the clauses of (R426)(2) with their uses at this act; the
expectations (N1) to (N4) of (R426). The push checks counted from the three captures; the root's question, answer and wait read from the
transcript and the composer's bank (C.waits()), and no root word typed into the tool; the hours paused 0, no pause asked. Committed before any
run.

  python -X utf8 -u tools/b816_close.py scans dry|bank
  python -X utf8 -u tools/b816_close.py closing dry|write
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
import b816_worklist as K   # noqa: E402
import b816_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b816_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER: the one paper and its edition)
import b816_errata as ER    # noqa: E402  (PAPERS: the short title and the deposit, read at the dated line)
import b790_close as C      # noqa: E402

ACT = 'b816'
NL = '\n'
OPENING = '2026-12-15T23:17:54Z'        # ### the opening row, step 1 (relay 6bb11524)
CEILING_END = '2026-12-16T01:17:54Z'    # ### 2 h by (3)(a), the root's wait apart (data/b816_price.txt)
GATE_BY, CLOSE_BY = '2026-12-16T00:17:54Z', '2026-12-16T00:52:06Z'   # ### data/b816_price.txt: hour 1.00 and hour 1.57
STEPZERO_END = '2026-12-15T23:30:52Z'   # ### step zero's last banks, relay c4da56a8 (step 5)
EDITIONS_BY = '2026-12-16T00:00:52Z'    # ### half an hour after it ((3)(c))
EDITION_AT = '2026-12-15T23:38:49Z'     # ### the edition committed, papers 2d9f93c6 (step 7)
GATE_AT = '2026-12-15T23:57:30Z'        # ### the gate's check begun, its stamp (data/b816_gate_APTS.txt :1; events (24))
ENTRY_AT = '2026-12-16T00:10:11Z'       # ### the entry's relay commit 60a2d0f3, step 16 (events (26))
SCANS = 'b816_close_scans'
CLOSING = 'b816_closing.txt'
HOOK_BANK = 'data/b816_hook_refusals.txt'
GATED_AT = 'b5b9459f'   # ### the gated repository's main at the act's start (b815's last entry)
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b816_relay_push-b816-preroot_push_out.txt'
PP_CAP = 'b816_PLACE-papers_push-b816-preroot_push_out.txt'
SAFE_CAP = 'b816_Leveled-Foundations-Safe_push-b816-safe_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP))

ORDER = tuple(GT.ORDER)
SHORT = dict((P[0], P[1]) for P in ER.PAPERS)
DEPOSITED = dict((P[0], P[2]) for P in ER.PAPERS)
TITLES = dict((k, '%s %s' % (SHORT[k], ER.version(GT.EDITIONS[k]))) for k in ORDER)
EARLIER = dict((k, ER.version(GT.EARLIER[k])) for k in ORDER)
GROUPS = dict(J='GROUP J, the four sentences b815`s gate printed as items, in A Place to Stand',
              V='THE VERSION KEYS, at the head and at the foot')
B815_ITEMS = ':717 (§15.1), :1035 (§19.1, step (9)), :1590 (§28.4) and :1748 (the view of the layers) of v7.11 (data/b815_gate_read_APTS.txt :78 to :84)'
NOT_TAKEN = (
    'What (R425)(7) names, each as it says there ((7)).',
    'The row for ζ in the table of §3 of Index Arity at the Critical Line, printed for the author`s sight by b815`s gate read as no item: it stands as it '
    'is unless the author says otherwise, and a key for it is the navigator`s to draft on that word ((7)).',
    'The lines b815`s closing printed from Invariance Barriers and The Instructions, each no item, which take no key ((7)).',
    'An entry of ERRATA on the word in the monograph`s deposited edition, which the navigator drafts after reading that edition, with the entry on the '
    'lemma of Appendix R10 ((7)).',
)
LEFT = (
    'To the navigator`s seat: THE ITEMS OF THIS ACT`S GATE: NONE (data/b816_gate_read_APTS.txt, THE ITEMS: 0) ; each row (4)(d) or (5) names: NONE (the '
    're-pin reader SAME at every disposition, the builder REFUSED 0) ; what (7) holds at the seat, each line above ; the two misses of '
    'data/b816_misses.txt, part 2`s head naming b816`s gate for b815`s and (11) citing [W7] for [W6].',
    'To the paper`s next edition: its waiting items: none added by this act`s gate.',
    'THE CONTENT OF THE WAVE`S PAPERS AFTER THIS ACT ([W3]): the papers inside the gate change by the small last editions of the deposit alone, and '
    'research that comes after is collected apart under the author`s rubric for work after this wave, entered in the ledgers and in no paper of the wave, '
    'until the author says otherwise ; by [W3]`s inferred reading the hold begins at this act`s close.',
    'To the author`s word: what (R421)(12) leaves to it, each as it says there ; and the path of the host in the relay`s history.',
    'To later Lean acts and to the next act that edits tools: what (R421)(12), (R423)(11), (R424)(12) and b815`s closing leave to each, as they say there ; '
    'and from this act: the re-pin bank`s foot naming (N2) where this act`s expectation is (N3), and the builder`s console print reading THE NINETEEN '
    '(events (21)) ; the entry tool`s needle for (6)(d) carried from b815`s ferry (defect (g)) ; a pushed bank edited in place, refused by the push tool '
    '(events (27)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: each push capture read masked straight after its push, before it was staged'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop at this act'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR entered'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: no question of (6)(e), the gate printing no item'),
    ('the host`s restart flag', 'an event, the act going on ([W6], cited as [W7])', 'NOT USED: the flag read at each commit, none set'),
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
    # ### a refused push reads "REFUSED AT THE TOOL (pushcheck exit 13)" ; matched by its exit, once a refusal (b815's mend)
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
    L = ['%s -- (R426)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b816_close.py scans)' % (ACT, C.utc()), '',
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
    for l in lines_of('b816_keys.txt'):
        m = re.match(r'KEY [A-Z0-9]+-([A-Z]+)\d', l)
        if m:
            c[m.group(1)] += 1
    return c


def gate_items():
    out = {}
    for k in ORDER:
        m = [re.match(r'^## THE ITEMS: (\d+)', l) for l in lines_of('b816_gate_read_%s.txt' % k)]
        m = [x for x in m if x]
        out[k] = int(m[-1].group(1)) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines."""
    out = {}
    for l in lines_of('b816_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def feet(name):
    return [l for l in lines_of(name) if l.startswith('### ###')]


def maps_line():
    hit = [l for l in lines_of('b816_safe.txt') if 'MAP OF LEAN' in l]
    if not hit:
        return 'NO MAPS LINE IN data/b816_safe.txt'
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
    rh = C.foot('b816_remote_heads.txt')
    ev = tagged(('b816_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b816_defects.txt',), r'^    \(([a-z]+)\) ')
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
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b816_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    ej = json.load(io.open(os.path.join(D, 'b816_editions.json'), encoding='utf-8'))
    eds = ej['papers']
    syn = [l for l in lines_of('b816_editions.txt') if l.strip().startswith('SYNTHETIC:')]
    syn_ok = sum(1 for l in syn if l.rstrip().endswith('AS WANTED') and not l.rstrip().endswith('NOT AS WANTED'))
    ppcap = done_captures(PP_CAP)
    erj = json.load(io.open(os.path.join(D, 'b816_errata.json'), encoding='utf-8'))
    llj = json.load(io.open(os.path.join(D, 'b816_ledgerlines.json'), encoding='utf-8'))
    amend = json.load(io.open(os.path.join(D, 'b816_amendments.json'), encoding='utf-8'))
    n_amend = len(amend.get('rows') or []) if isinstance(amend, dict) else len(amend)
    pcr = dict((n, pushchecks(f)) for n, f in (('relay', RELAY_CAP), ('papers', PP_CAP), ('gated', SAFE_CAP)))
    pp_commits = [c[:8] for b in backs if b['repo'] == 'PLACE-papers' for c, _s in b['rows']]
    equal = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha'))
    written = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha') and p.get('read_back') in (True, 'True'))
    returned = sum(len(p.get('returned') or []) for p in eds if isinstance(p.get('returned'), list))
    n_items = sum(v or 0 for v in gi.values())
    carried = len(ORDER) - len(en)
    repin_same = bool(re.search(r'DISPOSITIONS (\d+): SAME \1,', C.foot('b816_repin.txt')))
    builder_zero = 'THE ONE EDITION REFUSED 0' in C.foot('b816_builder_check.txt')
    run_h = C.hours(OPENING, now) - wait / 3600.0
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    other = n_items > 0 or carried > 0
    case_shown = (('A GATE PRINTED AN ITEM OR THE PAPER WAS CARRIED: items %d ; papers carried %d' % (n_items, carried)) if other else
                  'THE GATE PRINTED NO ITEM AND THE PAPER ENTERED')
    recommended = 'a short papers act for what this act`s gate printed or carried' if other else 'a plan act for the deposit of the gated set'
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s ; read at (14)' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = ('NOT USED: the edition pushed at %s, the gate begun at %s (hour %.2f), the close begun at %s (hour %.2f), before %s' % (
        (ppcap[0][11:] if ppcap else 'NONE'), GATE_AT[11:], C.hours(OPENING, GATE_AT), begun[11:], C.hours(OPENING, begun), CLOSE_BY[11:]))
    defaults = []
    for a, b, c in DEFAULTS:
        if c is None:
            c = root_d if a.startswith('the root') else over_d
        defaults.append((a, b, c))
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 8f5ea796): amendment row 1 ; the pass, the post-push suite, the mirror and the Project set moved to the deposit act ; '
         'data/b816_remote_heads.txt read in the post-push suite`s place ; THE STANDING RULE TO MIRROR AFTER THE LAST PUSH TAKES THIS EXCEPTION: no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b816-preroot in the relay and the papers, push-b816-safe in the gated clone (made by the entry tool), each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R426)`s words ; amendment rows %d' % n_amend),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks, the act`s tools and the papers` new file'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, from the captures: '
         + ' ; '.join('%s CLEAR %d, REFUSED %d, DONE %d' % (n, a, b, c) for n, (a, b, c) in pcr.items()) + ' ; the refused push sent again after its bank was restored and committed (events (27)) ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit and route: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back ; the step rows committed before each push' % ', '.join(pp_commits)),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at :26733 and :28826 (events (12) and (29)) ; NOT KEPT at :27813 (the gate`s run before it, defect (f)) ; writes lost 0 at each'),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 8f5ea796), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'as (R397)(2)(m) above ; no memory note read or written before the chain read'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: the one paper put to the gate in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the entry tool`s needle set at 49c6d490 before its next run (defect (g)) ; the events bank`s tags corrected in '
         'data/b816_events_2.txt, the pushed lines restored (events (27)) ; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten' % mends),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question put as banked ; no question of (6)(e)'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT in the carries: the entry tool`s word from the gate read, its self-test 25 of 25 after '
         'the needle`s repair ; the ledger-line tool`s needles each counted in its bank, %s ; the ERRATA tool`s form lines and section read at the papers` HEAD, %s' % (
             re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b816_ledgerlines.txt')).group(1), re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b816_errata.txt')).group(1))),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m) above'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT in every bank: the gate`s mask took the heading :898 and one line of the sweep, each printed by its number ((6)(a)) ; '
         'every scratch read masked by (15) whole ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card read at step zero (events (5)) ; no letter withdrawn, no pushed row rewritten'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop at this act'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R426)(2)(cm) below'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the push branches moved forward by the one-call tool'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the ferry scan, the intake, the read-first, the events, defects, misses and step-zero banks '
         'committed by c4da56a8 (step 5) and pushed, before component 1'),
        ('(R426)(2)(cl)', 'THE TOOLS OF b815', 'USED: the keys, registry, builder, re-pin, gate, reference, entry, ledger-line, ERRATA, remote-heads and close tools under this act`s '
         'name, each committed before its run ; counts 1 paper and 6 keys, groups J and V ; the synthetic rows run before the dry run, %d of %d AS WANTED, REPLACE-PART among '
         'them ; each label searched for the act before`s names ; the re-pin reader its list and counts set and nothing else of it edited ; the print sentences tool, the '
         'waiting-items tool and the source-row tool not run' % (syn_ok, len(syn))),
        ('(R426)(2)(cm)', 'THE PARTS BY (2)(af)', 'USED: the edition at papers 2d9f93c6 with its registry row at 7af2ff0b, pushed at %s, with the re-pin reader and the builder`s check '
         'banked and pushed ; the gate read banked and pushed ; the entry pushed and read back, its banks pushed ; the ledger line and the dated line at papers f89e4d31, pushed '
         'and read back' % (ppcap[0][11:] if ppcap else 'NONE')),
        ('(R426)(2)(cn)', 'THE REPEATS RESTATED', 'USED in the restatement at step zero and after each summary ; met again in kind: a traceback printing a host folder (defects (e) and (h)), the chain read '
         'after a write (defect (f)), a needle not set from its line (defect (g)) ; the close`s commits under the phase word "component 3"'),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R426)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b816_close.py closing)' % (ACT, now), '',
         '### The ruling (R426), delivered as three files: part 1, 31,738 bytes, sha256 24277cabb5c066e9 (data/b816_ferry.txt ; its texts data/b816_texts.txt) ;',
         '### part 2 dated 2026-12-15, the act`s date, 5,167 bytes, 4d7357a2becf7036 (data/b816_keys.txt) ; the dating of 2026-12-16 (c44a5559926c6f51) not banked.',
         '### The opening row relay 6bb11524 at %s ; the ceiling 2 h by (3)(a), to %s, the root`s wait apart ; the edition by %s ; the gate to begin by %s ; '
         'the close priced to begin by %s ;' % (OPENING, CEILING_END, EDITIONS_BY[11:], GATE_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (10)): run to the root`s question %.2f ; PAUSED 0.00 (no pause asked) ; step zero whole at %s (hour %.2f) ; the edition committed at %s '
         '(hour %.2f) and pushed at the papers` first capture that reads DONE, %s (hour %.2f, %.2f h after step zero) ; the gate begun at %s (hour %.2f) ; the entry at %s '
         '(hour %.2f) ; the close begun at %s (hour %.2f), the commit that added the close tool, before any run of it ; the close`s hour %s.' % (
             run_to_q, STEPZERO_END[11:], C.hours(OPENING, STEPZERO_END), EDITION_AT[11:], C.hours(OPENING, EDITION_AT),
             ppcap[0][11:] if ppcap else 'NONE', C.hours(OPENING, ppcap[0]) if ppcap else -1.0, C.hours(STEPZERO_END, ppcap[0]) if ppcap else -1.0,
             GATE_AT[11:], C.hours(OPENING, GATE_AT), ENTRY_AT[11:], C.hours(OPENING, ENTRY_AT),
             begun[11:], C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE ROOT`S WAIT, apart from the ceiling by (3)(a): %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'][11:], C.hours(OPENING, rw['ask']), rw['end'][11:], wait, wait / 3600.0))
             if rw and rw['ask'] and rw['end'] else ('asked %s, NOT ANSWERED at this page' % rw['ask'][11:] if rw and rw['ask'] else 'NOT ASKED at this page')), '',
         '## (1) b815 AT ITS WEIGHT AND THE CORRIGENDUM (data/b816_corrigendum.txt)', '  ' + C.foot('b816_corrigendum.txt'),
         '  the lines (fm) and (fn) entered in this act`s corrigendum bank with the seat`s read beneath each, with corrigenda row (133) ; in no ledger of the papers ; '
         'open to the author`s strike ; b815`s leftovers committed at relay 4af23f70 (events (3))', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 6 KEYS OF PART 2 IN THE ONE PAPER, BY GROUP: %s ; IN ALL %d (data/b816_keys.txt, read by its KEY lines)' % (
             ' ; '.join('%s %d' % (GROUPS.get(g, g), n) for g, n in sorted(kk.items(), key=lambda kv: 'JV'.find(kv[0]))), sum(kk.values())),
         '  THE SYNTHETIC ROWS OF (2)(cl), run and printed before the dry run: %d, AS WANTED %d, REPLACE-PART among them ; no kind stopped' % (len(syn), syn_ok),
         '  THE COMPOSITION AGAINST ITS DIGEST, AND THE EDITION (WRITTEN or NOT WRITTEN WITH ITS CAUSE):']
    for p in eds:
        if p.get('comp_sha') == p.get('want_sha') and p.get('read_back') in (True, 'True'):
            disp = 'WRITTEN (papers 2d9f93c6)'
        else:
            disp = 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-62s keys %3s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + (feet('b816_editions.txt')[0] if feet('b816_editions.txt') else 'NO VERDICT LINE'),
          '    ' + (feet('b816_editions.txt')[-1] if feet('b816_editions.txt') else 'NO VERDICT LINE'),
          '    THE EDITION WRITTEN: %d of 1 ; NOT WRITTEN %d at this page' % (written, len(eds) - written),
          '  THE REGISTRY ROW of (9)(d): ' + C.foot('b816_registry.txt') + ' (papers 7af2ff0b)',
          '  THE RE-PIN READER OF (4)(d): ' + C.foot('b816_repin.txt'),
          '  THE BUILDER`S CHECK OF (5): ' + C.foot('b816_builder_check.txt') + ' ; ROWS NAMED 0',
          '  THE GATE, WITH ITS ITEMS (data/b816_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n = gi.get(k)
        G.append('    gate %d, %s, in the place of %s: ITEMS %s' % (i, TITLES[k], EARLIER[k], 'UNREAD' if n is None else n))
    G += ['      b815`s four items, %s, each re-cut by a key of group J and read in its paragraph' % B815_ITEMS,
          '      the read by hand of (6)(b): the four sentences of group J in their paragraphs, and every sentence of v7.12 saying "independent", "independently" or '
          '"independence", 71 on 62 lines, set beside the list of b815`s gate read sentence by sentence ; one heading not named there by number (:373, §8.1`s head) read '
          'and no item',
          '    THE LINES PRINTED FOR THE CLOSING OR FOR THE AUTHOR`S SIGHT: NONE at this act`s gate']
    G += ['  THE ENTRY WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in ORDER if k in en), ' ; '.join(TITLES[k] for k in ORDER if k in en) or 'NONE'),
          '  THE QUESTION OF (6)(e): NONE PUT, the gate printing no item',
          '    the transcript`s record of the questions put, the root`s among them:']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    G += ['  THE PAPER ENTERED: %d of 1, in its predecessor`s place ; CARRIED %d ; the gated repository at %s, %d papers inside, private by data/repo_visibility.txt and read private at the entry' % (
              len(en), carried, (gated['remote'] or 'UNREAD')[:8], len(gtree)),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at the entry by the builders committed there: %s (data/b816_safe.txt)' % maps_line(),
          '  THE LEDGER LINE [L1]: ENTERED at OPEN_TRAILS %s, papers f89e4d31 -- %s' % (', '.join(':%d' % r['ot_line'] for r in llj['rows']), C.foot('b816_ledgerlines.txt')),
          '  THE DATED LINE OF ERRATA ((9)(b)) -- %s' % C.foot('b816_errata.txt'),
          '    the dated line, naming the deposited edition v5.10.2: %s' % ', '.join(
              '%s :%d' % (r['item'].split()[-1], r['er_line']) for r in erj['rows'] if r['item'].startswith('dated')),
          '    NO ENTRY OF ERRATA FILED ((9)(c)): entries %d' % sum(1 for r in erj['rows'] if r['item'].startswith('entry')),
          '  THE CORRIGENDUM LINES (fm) AND (fn): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: the six delivered ([W1] to [W6]) BANKED at data/b816_author_words.txt :3 to :8 by tools/standing/append.py at 23:17:09Z (its head), before any clause '
          'resting on one ; none struck ; [W6] read for the restart flag, none set',
          '  THE LIST OF (3)(d): data/b816_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b816_events.txt, its tags at (19) to (24) corrected in data/b816_events_2.txt) ; defects %d (data/b816_defects.txt), lettered %s ; each defect`s '
          'event in the events bank beside the step it met' % (len(ev), len(df), ', '.join(df)),
          '  the misses: data/b816_misses.txt, none at step zero ; (1) part 2`s head naming b816`s gate for b815`s ; (2) (11) citing [W7] for [W6]', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %d of 1 composition equal to part 2`s digest, keys returned %d (data/b816_editions.txt) ; a control, as the ruling says' % (
              'HOLDS' if equal == 1 and returned == 0 else 'DOES NOT HOLD', equal, returned),
          '  (N2) %s -- the gate printed %s item(s) against A Place to Stand v7.12, the read by hand of (6)(b) among its reads (data/b816_gate_read_APTS.txt) ; the test with weight' % (
              'HOLDS' if gi.get('APTS') == 0 else 'DOES NOT HOLD', 'UNREAD' if gi.get('APTS') is None else gi.get('APTS')),
          '  (N3) %s -- the re-pin reader SAME at every disposition: %s ; the builder`s check refused no row: %s ; close to a control' % (
              'HOLDS' if repin_same and builder_zero else 'DOES NOT HOLD', repin_same, builder_zero),
          '  (N4) %s -- questions put before the root %d ; the paper carried by (3)(c) %d ; commits not at their remote: %s ; the gated entry not at its remote: %s ; the scans: %s ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq == 0 and carried == 0 and 'HOST FORMS 0' in sc else 'READ BELOW', nq, carried,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))',
          '  the case the banks show, said in the question: %s ; recommended: %s' % (case_shown, recommended),
          '  the root`s answer: %s' % root_line,
          '  the act root: ' + act_root(), '',
          '### ### **b816 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 1 BY 6 KEYS, AT PART 2`S DIGEST ; RE-PIN SAME AT EVERY ROW ; CHECK (5) REFUSED 0 ; THE GATE READ, '
          'ITEMS %d ; ENTERED %d OF 1 WITHOUT A QUESTION, CARRIED %d ; LEDGER LINES %d ; ERRATA DATED LINES %d, ENTRIES %d ; QUESTIONS BUT THE ROOT`S %d ; '
          'THE PAGE AT HOUR %.2f OF 2 WITH THE ROOT`S WAIT APART.**' % (
              written, n_items, len(en), carried, len(llj['rows']), sum(1 for r in erj['rows'] if r['item'].startswith('dated')),
              sum(1 for r in erj['rows'] if r['item'].startswith('entry')), nq, run_h)]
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
