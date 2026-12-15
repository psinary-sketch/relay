# -*- coding: utf-8 -*-
"""tools/b815_close.py -- b815, (R425)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b814's close (tools/b814_close.py) carried under this act's name by (R425)(2)(ci), written by the Write tool: b790's close
(tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its act-level names set to this
act's at import; b815's keys tool read for its identifiers alone (the planted control of the identifier scan). The scans() route is b814's,
its words set to (R425). The act root read from data/act_roots.txt; the events and defects counted over the act's banks.

CHANGED FROM b814's beyond the tables: seven papers in (6)'s order (the gate tool's ORDER), their titles and earlier editions read from the
gate tool and the ERRATA tool, not typed; no accepted edition (each of the seven at part 2's digest); the groups I, B, G, R, E and the
version keys V read from part 2's KEY lines; the read of (4)(e) by its case line; the gate of A Place to Stand with its 4 items, each by
its line, and its entry on the author's answer to the one question of (6)(e) (QKEYS names its header); the six entries without a question;
the entry E-2026-12-15-1 counted from the ERRATA bank; the root's case read from the gates' items and the entries; the push checks counted
from the three captures; the root's question, answer and wait read from the transcript and the composer's bank (C.waits()), and no root word
typed into the tool; the hours paused 0, no pause asked. Committed before any run.

  python -X utf8 -u tools/b815_close.py scans dry|bank
  python -X utf8 -u tools/b815_close.py closing dry|write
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
import b815_worklist as K   # noqa: E402
import b815_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b815_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER: (6)'s order and the seven editions)
import b815_errata as ER    # noqa: E402  (PAPERS: the short titles and the deposits, read at the dated lines)
import b790_close as C      # noqa: E402

ACT = 'b815'
NL = '\n'
OPENING = '2026-12-15T20:24:36Z'        # ### the opening row, step 1 (relay adf66709)
CEILING_END = '2026-12-16T00:24:36Z'    # ### 4 h by (3)(a), the root's wait apart (data/b815_price.txt)
GATE_BY, CLOSE_BY = '2026-12-15T23:24:36Z', '2026-12-15T23:55:48Z'   # ### data/b815_price.txt: hour 3.00 and hour 3.52
STEPZERO_END = '2026-12-15T20:40:32Z'   # ### step zero's last commit, relay 29ca6011 (step 6, events (19))
EDITIONS_BY = '2026-12-15T21:40:32Z'    # ### 1 h after it ((3)(c))
TATE_AT = '2026-12-15T20:45:17Z'        # ### the read of (4)(e) committed, relay c65de89c (step 7, events (22)), before the keys tool's dry run
EDITIONS_AT = '2026-12-15T20:53:40Z'    # ### the seven written (data/b815_editions.json, written_at ; events (24))
LAST_GATE_AT = '2026-12-15T21:37:43Z'   # ### gate 7's check begun (events (43))
LAST_ENTRY_AT = '2026-12-15T22:08:09Z'  # ### entry 7's relay commit bc180bb9, step 31 (events (46))
SCANS = 'b815_close_scans'
CLOSING = 'b815_closing.txt'
HOOK_BANK = 'data/b815_hook_refusals.txt'
GATED_AT = '318e0a5f'   # ### the gated repository's main at the act's start (b814's last entry)
ROOT_HEADER = 'Next act'
Q_HEADER = 'Place v7.11'   # ### the one question of (6)(e) (data/b815_put_1.json)
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: [], Q_HEADER: ['APTS']}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b815_relay_push-b815-preroot_push_out.txt'
PP_CAP = 'b815_PLACE-papers_push-b815-preroot_push_out.txt'
SAFE_CAP = 'b815_Leveled-Foundations-Safe_push-b815-safe_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP))

ORDER = tuple(GT.ORDER)
SHORT = dict((P[0], P[1]) for P in ER.PAPERS)
DEPOSITED = dict((P[0], P[2]) for P in ER.PAPERS)
TITLES = dict((k, '%s %s' % (SHORT[k], ER.version(GT.EDITIONS[k]))) for k in ORDER)
EARLIER = dict((k, ER.version(GT.EARLIER[k])) for k in ORDER)
ONQ = ('APTS',)   # ### (6)(e): entered on the author's answer, its items carried
NOQ = tuple(k for k in ORDER if k not in ONQ)   # ### (6)(d): each entered without a question
GROUPS = dict(I='GROUP I, the word "independent", in three papers',
              B='GROUP B, sentences of the monograph`s Parts II and IV',
              G='GROUP G, the wordings b814`s gate reads printed for its closing, in four papers',
              R='GROUP R, Invariance Barriers on the condition of (4)(e)',
              E='GROUP E, the row in The Instructions` note beside [E1]',
              V='THE VERSION KEYS, one a paper and two for A Place to Stand')
# ### the 4 items of A Place to Stand v7.11, each by its line (data/b815_gate_read_APTS.txt :78 to :84, and the question data/b815_put_1.json)
ITEMS = (
    ':717 (§15.1 The Formation): the four stages, "each producing a determinate number of independent structural constraints"',
    ':1035 (§19.1, step (9)): "so the classes act on zero locations independently"',
    ':1590 (§28.4 The E-Difficulty Conjecture): "TYPE I problems (determined, symmetric, with structurally independent constraint classes)", ξ named as the case',
    ':1748 (the view of the layers before the Correspondence): "inter-class independence" named a part of the SIDE framework, ζ its formative application',
)
# ### the lines the gate reads printed for the closing or for the author's sight, each NOT AN ITEM, by bank and line
GATE_LINES = (
    'The Instructions in the Specification of ξ(s) v5.6 (data/b815_gate_read_SEVEN.txt :44, :66): :103, the output stage`s non-derivation with its two '
    'families, printed for the closing beside A Place to Stand v7.11 :1614 ; the transformation stage`s sentences on C₃, C₄ and C₅ (:71) carried by (7).',
    'Index Arity at the Critical Line v1.8 (data/b815_gate_read_ARITY.txt :47): :43`s "not proved", read as at v1.7, printed for the author`s sight.',
    'Invariance Barriers v2.8 (data/b815_gate_read_INV.txt :44): key IB-R1`s "what Riemann–Roch gives", read as the side of the theory that Poisson '
    'summation gives and not as theorems of Tate`s thesis, printed for the author`s sight.',
)
E1_LINE = ('THE ENTRY [E1] ((9)(c)): The Instructions` edition v5.6 written, the entry filed as E-2026-12-15-1, in the form of ERRATA :1501 to :1513, its '
           'Status set from the banks (corrected at v5.5 and v5.6, v5.6 entered in the gated repository at 6e05254c).')
NOT_TAKEN = (
    'The sentence on C₃, C₄ and C₅ at the transformation stage of The Instructions and the arrow from the archimedean place to the functional equation in '
    'the monograph`s §15.1, which wait on Tate read at the text for that question, a read other than (4)(e)`s ((7)).',
    'The row for ξ in the monograph`s table of completeness theorems and its sentence on the syllogism, each left as it stands by the author`s word [W5] ((7)).',
    'The title of the monograph`s Chapter 16 and the word in its Chapter 24 ((7)).',
    'An entry of ERRATA on the lemma of distinctness that Appendix R10 reports, which the navigator drafts after reading the deposited edition at that '
    'lemma ((7)).',
    'The three research leads and the inventory that the papers The Exclusion Argument replaces still hold, which go to the ledger as lines for later '
    'research and into no paper of this wave ((7)).',
    'A whole read of Conservation of Spectra, which the navigator`s seat owes ((7)).',
    'What (R424)(7) names, each as it says there ((7)).',
)
LEFT = (
    'To the navigator`s seat: THE ITEMS OF THIS ACT`S GATES: A Place to Stand v7.11, 4 items (data/b815_gate_read_APTS.txt :78 to :84), entered on the '
    'author`s answer with the four carried to its next edition ; the six other gates none ; the lines printed for the closing above, each not an item.',
    'To the navigator`s seat: each row (4)(d) or (5) names: NONE (the re-pin reader SAME at every disposition, the builder REFUSED 0 over the seven) ; '
    'Invariance Barriers where (4)(e) did not write it: NONE, the read found the theorem and the paper entered.',
    'To the navigator`s seat: what (7) holds at the seat, each line above.',
    'To each paper`s next edition: A Place to Stand, its four items ; the six others, none added by this act`s gates.',
    'THE CONTENT OF THE WAVE`S PAPERS AFTER THIS ACT ([W3]): what this act`s gates printed, A Place to Stand`s four items, is taken up by a short papers '
    'act ; beyond that the papers inside the gate change by the small last editions of the deposit alone, and research after is collected apart under the '
    'author`s rubric for work after this wave, in the ledgers and in no paper of the wave, until the author says otherwise.',
    'To the author`s word: what (R421)(12) leaves to it, each as it says there ; and the path of the host in the relay`s history.',
    'To later Lean acts and to the next act that edits tools: what (R421)(12), (R423)(11) and (R424)(12) leave to each, as they say there ; and from this '
    'act: THE ROUTE`S MISREADING OF THE ANSWERS BANK, two rows headed THE AUTHOR`S MESSAGE that are image placeholders from the reads of SRC-32`s pages '
    '(events (44)) ; the builder`s printed lines saying NINETEEN where the seven were checked (events (27)) ; a relay push whose console print stopped '
    'before the read-back that its capture holds (events (46)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: each push capture read masked straight after its push, before it was staged'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop at this act'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR entered'),
    ('the answer of (6)(e) not come', '(6)(f)', None),
    ('the host`s restart flag', 'an event, the act going on ([W7])', 'NOT USED: the flag read at each commit, none set'),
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
    # ### a refused push reads "REFUSED AT THE TOOL (pushcheck exit 13)" ; matched by its exit, once a refusal (b814's mend)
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
    L = ['%s -- (R425)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b815_close.py scans)' % (ACT, C.utc()), '',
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
    for l in lines_of('b815_keys.txt'):
        m = re.match(r'KEY [A-Z0-9]+-([A-Z]+)\d', l)
        if m:
            c[m.group(1)] += 1
    return c


def gate_items():
    out = {}
    for k in ORDER:
        m = [re.match(r'^## THE ITEMS: (\d+)', l) for l in lines_of('b815_gate_read_%s.txt' % k)]
        m = [x for x in m if x]
        out[k] = int(m[-1].group(1)) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines."""
    out = {}
    for l in lines_of('b815_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def feet(name):
    return [l for l in lines_of(name) if l.startswith('### ###')]


def tate_case():
    L = lines_of('b815_tate_read.txt')
    for i, l in enumerate(L):
        if l.startswith('## THE CASE OF (4)(e)') and i + 1 < len(L):
            return L[i + 1].strip()
    return 'THE CASE LINE NOT READ'


def maps_line():
    hit = [l for l in lines_of('b815_safe.txt') if 'MAP OF LEAN' in l]
    if not hit:
        return 'NO MAPS LINE IN data/b815_safe.txt'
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
    rh = C.foot('b815_remote_heads.txt')
    ev = tagged(('b815_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b815_defects.txt',), r'^    \(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    qw = [w for w in W if w['header'] == Q_HEADER]
    qw = qw[-1] if qw else None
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
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b815_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    ej = json.load(io.open(os.path.join(D, 'b815_editions.json'), encoding='utf-8'))
    eds = ej['papers']
    syn = [l for l in lines_of('b815_editions.txt') if l.strip().startswith('SYNTHETIC:')]
    syn_ok = sum(1 for l in syn if l.rstrip().endswith('AS WANTED') and not l.rstrip().endswith('NOT AS WANTED'))
    ppcap = done_captures(PP_CAP)
    erj = json.load(io.open(os.path.join(D, 'b815_errata.json'), encoding='utf-8'))
    llj = json.load(io.open(os.path.join(D, 'b815_ledgerlines.json'), encoding='utf-8'))
    amend = json.load(io.open(os.path.join(D, 'b815_amendments.json'), encoding='utf-8'))
    n_amend = len(amend.get('rows') or []) if isinstance(amend, dict) else len(amend)
    pcr = dict((n, pushchecks(f)) for n, f in (('relay', RELAY_CAP), ('papers', PP_CAP), ('gated', SAFE_CAP)))
    pp_commits = [c[:8] for b in backs if b['repo'] == 'PLACE-papers' for c, _s in b['rows']]
    equal = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha'))
    written = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha') and p.get('read_back') in (True, 'True'))
    returned = sum(len(p.get('returned') or []) for p in eds if isinstance(p.get('returned'), list))
    n_items = sum(v or 0 for v in gi.values())
    carried = len(ORDER) - len(en)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    other = n_items > 0 or carried > 0
    case_shown = (('A GATE PRINTED AN ITEM THAT CHANGES WHAT A PAPER SAYS: A Place to Stand v7.11, %d items, entered with the items carried to its next '
                   'edition ; papers carried %d' % (gi.get('APTS') or 0, carried)) if other else
                  'NO GATE PRINTED AN ITEM AND NO PAPER WAS CARRIED')
    recommended = 'a short papers act for what this act`s gates printed or carried' if other else 'a plan act for the deposit of the gated set'
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s ; read at (14)' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = ('NOT USED: the editions pushed by %s, the last gate begun at %s (hour %.2f), the close begun at %s (hour %.2f), before %s' % (
        (ppcap[0][11:] if ppcap else 'NONE'), LAST_GATE_AT[11:], C.hours(OPENING, LAST_GATE_AT), begun[11:], C.hours(OPENING, begun), CLOSE_BY[11:]))
    q_d = ('NOT USED: the answer came at %s, %.0f s after the question, before the hour the close must begin' % (qw['end'][11:], qw['wait'])
           if qw and qw['end'] and qw['wait'] else 'USED: no answer read at this page')
    defaults = []
    for a, b, c in DEFAULTS:
        if c is None:
            c = root_d if a.startswith('the root') else (q_d if a.startswith('the answer of (6)(e)') else over_d)
        defaults.append((a, b, c))
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 93449ef1): amendment row 1 ; the pass, the post-push suite, the mirror and the Project set moved to the deposit act ; '
         'data/b815_remote_heads.txt read in the post-push suite`s place ; THE STANDING RULE TO MIRROR AFTER THE LAST PUSH TAKES THIS EXCEPTION: no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b815-preroot in the relay and the papers, push-b815-safe in the gated clone (made by the one-call tool), each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R425)`s words ; amendment rows %d' % n_amend),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks, the act`s tools and the papers` new files'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, from the captures: '
         + ' ; '.join('%s CLEAR %d, REFUSED %d, DONE %d' % (n, a, b, c) for n, (a, b, c) in pcr.items()) + ' ; a refused push sent again after its step row`s commit ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit and route: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back ; the step rows committed before each push' % ', '.join(pp_commits)),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at :21500, :22628, :23513 and :24908 (events (20), (29), (40) and (47)) ; NOT KEPT at :20554 '
         '(writes before it, defect (a)) ; writes lost 0 at each'),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 93449ef1), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'as (R397)(2)(m) above ; no memory note read or written before the chain read'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each of the seven put to the gate in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the gate tool`s three labels set at e17d3d44 before its next run (defect (f)) ; this close tool mended forward %d '
         'time(s) after its first commit ; no pushed commit rewritten' % mends),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the one question of (6)(e) (data/b815_put_1.json) and the root`s, each put as banked'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT in the carries: the entry tool`s six words from the gate reads and A Place to Stand`s from '
         'the answers bank, its self-test 25 of 25 ; the ledger-line tool`s needles each counted in its bank, %s ; the ERRATA tool`s form lines and sections read at the papers` '
         'HEAD, %s' % (re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b815_ledgerlines.txt')).group(1), re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b815_errata.txt')).group(1))),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m) above'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT in every bank: at the control paper`s gate each line stating its zero printed by its number ((6)(a)) ; '
         'a scratch read`s console print of :13 at gate 4, in no bank (defect (g)), its mask widened before its next run ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card read at step zero (events (5)) ; no letter withdrawn, no pushed row rewritten'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop at this act'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R425)(2)(cj) below'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the push branches moved forward by the one-call tool'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the ferry scan, the intake, the read-first, the events, defects, misses and step-zero banks '
         'committed by 29ca6011 (step 6), before component 1'),
        ('(R425)(2)(ci)', 'THE TOOLS OF b814', 'USED: the keys, registry, builder, re-pin, gate, reference, entry, ledger-line, ERRATA, remote-heads and close tools under this act`s '
         'name, each committed before its run ; the synthetic rows run before the dry run, %d of %d AS WANTED, REPLACE-PART and INSERT-AFTER among them ; the re-pin reader its list '
         'and counts set and nothing else of it edited ; the print sentences tool, the waiting-items tool and the source-row tool not run' % (syn_ok, len(syn))),
        ('(R425)(2)(cj)', 'THE PARTS BY (2)(af)', 'USED: the read of (4)(e) at c65de89c ; the seven editions at papers b5bb6881 with their registry rows at fc0bb273, pushed at %s ; '
         'the re-pin reader and the builder`s check ; each gate read pushed before the next ; each entry pushed and read back, its banks pushed before the next ; the ledger '
         'line, the dated lines and the entry at papers 1e461226, pushed and read back' % (ppcap[0][11:] if ppcap else 'NONE')),
        ('(R425)(2)(ck)', 'THE REPEATS RESTATED', 'USED in the restatement at step zero and after each summary ; the close`s commits under the phase word "component 3"'),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R425)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b815_close.py closing)' % (ACT, now), '',
         '### The ruling (R425), delivered as three files: part 1, 42,020 bytes, sha256 103f163affa45548 (data/b815_ferry.txt ; its texts data/b815_texts.txt) ;',
         '### part 2 dated 2026-12-15, the act`s date, 22,742 bytes, 4fa06fe4750090ff (data/b815_keys.txt) ; the dating of 2026-12-16 (89fac8e25bb1b3d2) not banked.',
         '### The opening row relay adf66709 at %s ; the ceiling 4 h by (3)(a), to %s, the root`s wait apart ; the editions by %s ; the last gate to begin by %s ; '
         'the close priced to begin by %s ;' % (OPENING, CEILING_END, EDITIONS_BY[11:], GATE_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (10)): run to the root`s question %.2f ; PAUSED 0.00 (no pause asked) ; step zero whole at %s (hour %.2f) ; the read of (4)(e) at %s (hour %.2f) ; '
         'the seven editions written at %s (hour %.2f) and pushed at the papers` first capture that reads DONE, %s (hour %.2f, %.2f h after step zero) ; the last gate begun at %s '
         '(hour %.2f) ; the last entry at %s (hour %.2f) ; the close begun at %s (hour %.2f), the commit that added the close tool, before any run of it ; the close`s hour %s.' % (
             run_to_q, STEPZERO_END[11:], C.hours(OPENING, STEPZERO_END), TATE_AT[11:], C.hours(OPENING, TATE_AT), EDITIONS_AT[11:], C.hours(OPENING, EDITIONS_AT),
             ppcap[0][11:] if ppcap else 'NONE', C.hours(OPENING, ppcap[0]) if ppcap else -1.0, C.hours(STEPZERO_END, ppcap[0]) if ppcap else -1.0,
             LAST_GATE_AT[11:], C.hours(OPENING, LAST_GATE_AT), LAST_ENTRY_AT[11:], C.hours(OPENING, LAST_ENTRY_AT),
             begun[11:], C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE ROOT`S WAIT, apart from the ceiling by (3)(a): %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'][11:], C.hours(OPENING, rw['ask']), rw['end'][11:], wait, wait / 3600.0))
             if rw and rw['ask'] and rw['end'] else ('asked %s, NOT ANSWERED at this page' % rw['ask'][11:] if rw and rw['ask'] else 'NOT ASKED at this page')), '',
         '## (1) b814 AT ITS WEIGHT AND THE CORRIGENDUM (data/b815_corrigendum.txt)', '  ' + C.foot('b815_corrigendum.txt'),
         '  the lines (fj), (fk) and (fl) entered in this act`s corrigendum bank with the seat`s read beneath each, with corrigenda row (132) ; in no ledger of the papers ; '
         'open to the author`s strike ; b814`s leftovers committed at relay a8311619 (events (2))', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 36 KEYS OF PART 2 IN SEVEN PAPERS, BY GROUP: %s ; IN ALL %d (data/b815_keys.txt, read by its KEY lines)' % (
             ' ; '.join('%s %d' % (GROUPS.get(g, g), n) for g, n in sorted(kk.items(), key=lambda kv: 'IBGREV'.find(kv[0]))), sum(kk.values())),
         '  THE READ OF (4)(e) (data/b815_tate_read.txt): THE CASE: %s ; its section 4.2 and Theorem 4.2.1 with their headings as printed ; group R stands' % tate_case(),
         '  THE SYNTHETIC ROWS OF (2)(ci), run and printed before the dry run: %d, AS WANTED %d, REPLACE-PART and INSERT-AFTER among them ; no kind stopped' % (len(syn), syn_ok),
         '  THE SEVEN COMPOSITIONS AGAINST THEIR DIGESTS, AND THE SEVEN EDITIONS (WRITTEN or NOT WRITTEN WITH ITS CAUSE):']
    for p in eds:
        if p.get('comp_sha') == p.get('want_sha') and p.get('read_back') in (True, 'True'):
            disp = 'WRITTEN (papers b5bb6881)'
        else:
            disp = 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-62s keys %3s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + (feet('b815_editions.txt')[0] if feet('b815_editions.txt') else 'NO VERDICT LINE'),
          '    ' + (feet('b815_editions.txt')[-1] if feet('b815_editions.txt') else 'NO VERDICT LINE'),
          '    THE EDITIONS WRITTEN: %d of 7 ; NOT WRITTEN %d at this page' % (written, len(eds) - written),
          '  THE REGISTRY ROWS of (9)(d): ' + C.foot('b815_registry.txt') + ' (papers fc0bb273)',
          '  THE RE-PIN READER OF (4)(d): ' + C.foot('b815_repin.txt'),
          '  THE BUILDER`S CHECK OF (5): ' + C.foot('b815_builder_check.txt') + ' ; ROWS NAMED 0',
          '  THE SEVEN GATES, IN (6)`S ORDER, EACH WITH ITS ITEMS (data/b815_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n = gi.get(k)
        G.append('    gate %d, %s, in the place of %s: ITEMS %s' % (i, TITLES[k], EARLIER[k], 'UNREAD' if n is None else n))
    G += ['      THE ITEMS OF A PLACE TO STAND v7.11, each a sentence of the monograph`s own that no key wrote or touched, calling the classes or their constraints '
          'independent of one another:']
    G += ['        item %d %s' % (i, x) for i, x in enumerate(ITEMS, 1)]
    G += ['      the read by hand of (6)(b) in each: each sentence its keys wrote, in its paragraph, and each other sentence saying "independent" or "independence" '
          'of the classes, the sources, the paths or the lines of work ; the six kinds of item read as (6)(b) names them',
          '    THE LINES PRINTED FOR THE CLOSING OR FOR THE AUTHOR`S SIGHT, EACH NOT AN ITEM:']
    G += ['      ' + x for x in GATE_LINES]
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in NOQ if k in en), ' ; '.join(TITLES[k] for k in NOQ if k in en)),
          '  THE QUESTION OF (6)(e) AND ITS ANSWER, WITH ITS WAIT: %s' % (
              ('put %s, answered %s, the wait %.0f s (%.2f h), inside the ceiling by (3)(a) ; the answer "%s" (data/b815_put_1.json, data/b815_author_answers.txt)' % (
                  qw['ask'][11:], qw['end'][11:], qw['wait'], qw['wait'] / 3600.0, qw['answer'])) if qw and qw['ask'] and qw['end'] else 'NOT READ AT THIS PAGE'),
          '    the transcript`s record of the questions put, the root`s among them:']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    G += ['  THE ENTRIES ON AN ANSWER ((6)(e)), %d: %s, its 4 items carried to its next edition by this page' % (
              sum(1 for k in ONQ if k in en), ' ; '.join(TITLES[k] for k in ONQ if k in en) or 'NONE'),
          '  THE PAPERS ENTERED: %d of 7, each in its predecessor`s place ; CARRIED %d ; the gated repository at %s, %d papers inside, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), carried, (gated['remote'] or 'UNREAD')[:8], len(gtree)),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at each entry and at the last by the builders committed there: %s (data/b815_safe.txt)' % maps_line(),
          '  THE LEDGER LINE [L1]: ENTERED at OPEN_TRAILS %s, papers 1e461226 -- %s' % (', '.join(':%d' % r['ot_line'] for r in llj['rows']), C.foot('b815_ledgerlines.txt')),
          '  THE DATED LINES AND THE ENTRY OF ERRATA -- %s' % C.foot('b815_errata.txt'),
          '    the dated lines, one for each edition, two naming its deposited edition and five saying the paper has none: %s' % ', '.join(
              '%s :%d' % (r['item'].split()[-1], r['er_line']) for r in erj['rows'] if r['item'].startswith('dated')),
          '    the entry: %s' % ', '.join('%s at :%d (%d lines)' % (r['item'].split()[-1], r['er_line'], r['lines']) for r in erj['rows'] if r['item'].startswith('entry')),
          '    ' + E1_LINE,
          '  THE CORRIGENDUM LINES (fj), (fk) AND (fl): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: the eight delivered ([W1] to [W8]) BANKED at data/b815_author_words.txt :2 to :11 by tools/standing/append.py at 20:20:50Z, before any clause '
          'resting on one ; none struck ; [W7] read for the restart flag, none set',
          '  THE LIST OF (3)(d): data/b815_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b815_events.txt) ; defects %d (data/b815_defects.txt), lettered %s ; each defect`s event in the events bank beside the step it met' % (
              len(ev), len(df), ', '.join(df)),
          '  the misses: data/b815_misses.txt, none of the seat`s at step zero', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %d of 7 compositions equal to part 2`s digests, keys returned %d (data/b815_editions.txt) ; a control on seen data, as the ruling says' % (
              'HOLDS' if equal == 7 and returned == 0 else 'DOES NOT HOLD', equal, returned),
          '  (N2) %s -- the read of (4)(e): %s ; Invariance Barriers v2.8 written and entered (data/b815_tate_read.txt, data/b815_safe.txt) ; a test' % (
              'HOLDS' if tate_case().startswith('THE TEXT NAMES SO A THEOREM') and 'INV' in en else 'DOES NOT HOLD', tate_case()),
          '  (N3) %s -- with the lines of (6)(b) read as it says and the read by hand among its reads, the gate printed an item against %d paper(s) of 7 (none expected): '
          'A Place to Stand v7.11, %d items, each a sentence of its own that no key touched ; entered without a question %d of 7 ; a test' % (
              'HOLDS' if n_items == 0 and all(gi.get(k) is not None for k in ORDER) else 'DOES NOT HOLD',
              sum(1 for k in ORDER if gi.get(k)), gi.get('APTS') or 0, sum(1 for k in NOQ if k in en)),
          '  (N4) %s -- questions put before the root %d in %d call(s), headers %s (the one question of (6)(e), which the ruling allows) ; papers carried by (3)(c) %d ; '
          'commits not at their remote: %s ; the gated entries not at its remote: %s ; the scans: %s ; a test' % (
              ('HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq == 0 and carried == 0 and 'HOST FORMS 0' in sc else
               ('DOES NOT HOLD AS WORDED: one question put before the root ; its other parts hold to this page' if nq == 1 and not bad_rows and not bad_g and carried == 0
                and 'HOST FORMS 0' in sc else 'READ BELOW')), nq, len(qasked),
              ', '.join(h for a in qasked for h in a['headers']) or 'NONE', carried, ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE',
              ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))',
          '  the case the banks show, said in the question: %s ; recommended: %s' % (case_shown, recommended),
          '  the root`s answer: %s' % root_line,
          '  the act root: ' + act_root(), '',
          '### ### **b815 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 7 BY 36 KEYS, EACH AT PART 2`S DIGEST ; THE READ OF (4)(e) %s ; RE-PIN SAME AT EVERY ROW ; CHECK (5) '
          'REFUSED 0 ; GATES 7 READ, ITEMS %d ; ENTERED %d OF 7 (%d WITHOUT A QUESTION, %d ON AN ANSWER, ITS ITEMS CARRIED), CARRIED %d ; LEDGER LINES %d ; ERRATA ENTRIES %d, '
          'DATED LINES %d ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 4 WITH THE ROOT`S WAIT APART.**' % (
              written, 'FOUND THE THEOREM' if tate_case().startswith('THE TEXT NAMES SO A THEOREM') else 'DID NOT FIND IT', n_items, len(en),
              sum(1 for k in NOQ if k in en), sum(1 for k in ONQ if k in en), carried, len(llj['rows']),
              sum(1 for r in erj['rows'] if r['item'].startswith('entry')), sum(1 for r in erj['rows'] if r['item'].startswith('dated')), nq, run_h)]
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
