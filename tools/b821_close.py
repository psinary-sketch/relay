# -*- coding: utf-8 -*-
"""tools/b821_close.py -- b821, (R431)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b820's close (tools/b820_close.py, read whole at this act's component 3) carried under this act's name ((R431)(2)(da), "the close as b820
mended it") and written whole for this act by the Write tool: b790's close (tools/b790_close.py) read as a module, its helpers and its scan
arms used unchanged in what they read, with its act-level names set to this act's at import; b821's keys tool read for its identifiers alone
(the planted control of the identifier scan). The scans() route is b820's unchanged, its words (R431).

CHANGED FROM b820's: ten papers by 23 keys in part 2's order (the gate tool's ORDER, EDITIONS, EARLIER and TITLES), none typed; the groups
P, M and V read from data/b821_editions.txt's foot; no copy of scripts at this act (its rows, its control and its line of (N4) gone); the
reader's scan read from data/b821_reader_scan2.txt (its route scan2) with the first bank's foot beside; the eight rows of (7) read from
data/b821_rows7.txt's foot; each gate's items from its read's line "## THE ITEMS: N"; the entries read from data/b821_safe.txt's verdict
lines, seven by (6)(d) and three by (6)(e) on the author's answer (data/b821_put_1.json); the ten dated lines with [D1] and the four
entries of ERRATA and the ledger line from their json banks; the twenty papers inside after the act read at the gated repository's remote
main, each by title with its edition, its size and its sha256, the ten that part 2 does not name among them by their own heads; the
clauses of (R431)(2) with their uses; the expectations (N1) to (N5) of (R431). The push checks counted from the three captures; the
questions, their answers and waits read from the transcript and the composer's banks (C.waits()), no word typed into the tool; the hours
paused 0, no pause asked. Committed before any run.

  python -X utf8 -u tools/b821_close.py scans dry|bank
  python -X utf8 -u tools/b821_close.py closing dry|write
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time
from collections import OrderedDict

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b821_worklist as K   # noqa: E402
import b821_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b821_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER, TITLES: the ten papers and their editions)
import b790_close as C      # noqa: E402

ACT = 'b821'
NL = '\n'
OPENING = '2026-12-16T14:32:53Z'        # ### the opening row, step 1 (relay 3f45b790)
CEILING_END = '2026-12-16T18:44:17Z'    # ### 4.19 h by (3)(b), the root's wait apart (data/b821_price.txt)
LAST_GATE_BY, CLOSE_BY = '2026-12-16T17:32:53Z', '2026-12-16T18:10:05Z'   # ### data/b821_price.txt: hours 3.00 and 3.62
KEYS_AT = '2026-12-16T15:13:26Z'        # ### the keys tool's write (events (24))
EDITION_AT = '2026-12-16T15:13:47Z'     # ### the editions committed, papers c8f08c35 (step 7)
ERRATA_AT = '2026-12-16T17:22:29Z'      # ### the lines of (9) committed, papers 058e610b (step 41)
SCANS = 'b821_close_scans'
CLOSING = 'b821_closing.txt'
HOOK_BANK = 'data/b821_hook_refusals.txt'
GATED_AT = 'da3f3b6f'   # ### the gated repository's main at the act's start (b820's last entry; (R431)'s scope read)
ROOT_HEADER = 'Next act'
Q6E_HEADER = 'Three papers'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b821_relay_push-b821-preroot_push_out.txt'
PP_CAP = 'b821_PLACE-papers_push-b821-preroot_push_out.txt'
SAFE_CAP = 'b821_Leveled-Foundations-Safe_push-b821-safe_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP))

ORDER = tuple(GT.ORDER)
QE = ('INV', 'BAL', 'EXCL')   # ### the three of (6)(e), in part 2's order, as data/b821_put_1.json names them
C.QKEYS = {ROOT_HEADER: [], Q6E_HEADER: list(QE)}
TITLES = dict((k, GT.TITLES[k]) for k in ORDER)
BASE = dict((k, GT.EDITIONS[k].split('/')[-1]) for k in ORDER)
EARLIER = dict((k, GT.EARLIER[k]) for k in ORDER)
GATE_NOTES = (
    'The Control at Discriminant −23: the section CT-M1 takes out names four ids of ERRATA where (6)(b) says three, each held by ERRATA at its heading, printed by the seat`s read for the navigator, no item (data/b821_gate_read_EPS.txt :48 to :51)',
    'Paths to the critical line: one note for the navigator, carried to the item of Balance and Positivity: the words "an order is entered in Balance and Positivity" stand in four other papers and in the gated maps (data/b821_gate_read_PATHS.txt ; data/b821_gate_read_BAL.txt, the lines appended)',
    'the row (ii) of (7): HELD THERE, the note naming the book`s own page for the argument, a note for the navigator (data/b821_rows7.txt)',
)
NOT_TAKEN = (
    'Any record at Zenodo, its page, its metadata or its files ((12)).',
    'The text of each record`s page and of the community`s page, which the navigator holds in draft with the author`s marks ((12)).',
    'The two diagrams of the monograph`s public record, which stand with its earlier versions ((12)).',
    'The sentence on SIDE-frobenius in three papers, the paragraph of the criterion paper that names each primitive character without a label, and the words '
    'of Index Arity at the Critical Line for its row N5, each left as it stands ((12)).',
    'The ten papers inside the gate that part 2 does not name ((12)).',
    'Any kernel, tag, build or print ((12), (15)).',
    'What (R425)(7), (R426)(7), (R427)(12) and (R430)(12) name as not taken up, each as it says there, save what this ruling`s keys take ((12)).',
)
LEFT = (
    'To the navigator`s seat: THE ITEMS OF THIS ACT`S GATES, three in three papers, each by its line in the gate read named below, carried to a short '
    'papers act by one line here on the author`s answer of (6)(e) ; each row (5) names: NONE (the re-pin reader SAME at every disposition, the builder '
    'REFUSED 0) ; each hit of the reader`s scan: NONE ; each row of (7) read NOT HELD THERE: NONE ; an entry not filed: NONE ; the seat`s three notes above.',
    'To the act that prepares the records, under its own ruling: the list of (10), THE TWENTY PAPERS INSIDE AFTER THE ACT below, and the plan b817 banked '
    '(data/b817_deposit_plan.txt).',
    'To the author`s word: each deposit ([W5]) ; and the path of a host in the relay`s history, which the author`s answer on the matter of the relay`s banks '
    'leaves to the author`s own word before any record opens.',
    'THE CONTENT OF THE WAVE`S PAPERS AFTER THIS ACT: the papers inside the gate change after it by a short papers act for an item of this act`s alone, and '
    'research that comes after is collected apart under the author`s rubric for work after this wave, until the author says otherwise.',
    'To later Lean acts and to the next act that edits tools: what b818`s, b819`s and b820`s closings leave to each, as they say there ; and from this act: '
    'the card`s ritual reads a restatement only as ten numbered lines or fewer with no sub-line, alone in its text record (events and defects of this act).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: each push capture read masked straight after its push, before it was staged'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'USED in kind: the word given again at 14:47:30Z, 15:02:52Z and 15:37:25Z, each read as continuing the open act, no step run again ; no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED: the card`s ritual NOT CLEAR at step zero and after :55011 and :56300, each entered as an event, the act going on (events (6), (38), (43))'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('the answer of (6)(e) not come', '(6)(f)', None),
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
    L = ['%s -- (R431)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b821_close.py scans)' % (ACT, C.utc()), '',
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


def feet(name):
    return [l for l in lines_of(name) if l.startswith('### ###')]


def foot_with(name, needle):
    f = [l for l in feet(name) if needle in l]
    return f[-1] if f else 'NO LINE WITH %s IN data/%s' % (needle, name)


def gate_items():
    """{key: (items, line number)} from each gate read's line "## THE ITEMS: N", the line the entry tool reads"""
    out = {}
    for k in ORDER:
        L = lines_of('b821_gate_read_%s.txt' % k)
        m = [(i + 1, re.match(r'^## THE ITEMS: (\d+)', l)) for i, l in enumerate(L)]
        m = [(i, x) for i, x in m if x]
        out[k] = (int(m[-1][1].group(1)), m[-1][0]) if m else (None, None)
    return out


def gate_begun():
    """{key: the stamp of the gate's check} from the first line of data/b821_gate_<key>.txt"""
    out = {}
    for k in ORDER:
        L = lines_of('b821_gate_%s.txt' % k)
        m = re.search(r' at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ), by ', L[0]) if L else None
        out[k] = m.group(1) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines."""
    out = {}
    for l in lines_of('b821_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def head_title(b):
    for l in b.decode('utf-8', errors='replace').split(NL)[:20]:
        if l.startswith('# '):
            return l[2:].strip()
    return 'NO HEAD TITLE READ'


def inside(gated):
    """[(title, file, bytes, sha256)] for each paper inside the gated repository at its remote main: part 2's ten in its order, then the others"""
    ref = gated['remote'] or 'HEAD'
    tree = [x for x in gated['tree'] if x.endswith('.md') and not x.split('/')[-1].startswith('MAP_') and x.split('/')[-1] not in ('README.md', 'GATE.md')]
    out, used = [], set()
    for k in ORDER:
        hit = [x for x in tree if x.split('/')[-1] == BASE[k]]
        if len(hit) != 1:
            out.append((TITLES[k], BASE[k], None, None))
            continue
        b = subprocess.run(['git', '-C', K.GATED_DIR, 'show', '%s:%s' % (ref, hit[0])], capture_output=True).stdout
        used.add(hit[0])
        out.append((TITLES[k], hit[0], len(b), hashlib.sha256(b).hexdigest()))
    for x in tree:
        if x in used:
            continue
        b = subprocess.run(['git', '-C', K.GATED_DIR, 'show', '%s:%s' % (ref, x)], capture_output=True).stdout
        out.append((head_title(b) + ' (not of part 2)', x, len(b), hashlib.sha256(b).hexdigest()))
    return out


def gfile(gated, name):
    ref = gated['remote'] or 'HEAD'
    hit = [x for x in gated['tree'] if x.split('/')[-1] == name]
    if len(hit) != 1:
        return 'NOT FOUND ONCE'
    b = subprocess.run(['git', '-C', K.GATED_DIR, 'show', '%s:%s' % (ref, hit[0])], capture_output=True).stdout
    return '%d bytes, sha256 %s' % (len(b), hashlib.sha256(b).hexdigest()[:16])


def typed_root_answer():
    """the author's typed answer after the root's call was declined (data/b821_author_answers.txt, by `record answers`): (answer, its
    transcript time) of the last message after the root's CALL block that is not the harness's interrupt line; (None, None) where none"""
    L = lines_of('b821_author_answers.txt')
    at = [i for i, l in enumerate(L) if l.startswith('### PROMPT') and ('(%s)' % ROOT_HEADER) in l]
    if not at:
        return None, None
    msgs = [re.match(r'^### THE AUTHOR`S MESSAGE \(transcript line (\d+)\), verbatim: (.*)$', l) for l in L[at[-1]:]]
    msgs = [m for m in msgs if m and not m.group(2).startswith('[Request interrupted')]
    if not msgs:
        return None, None
    n, text = int(msgs[-1].group(1)), msgs[-1].group(2).strip()
    tline = ''
    with io.open(C.transcripts()[0], encoding='utf-8', errors='replace') as fh:
        for i, raw in enumerate(fh, 1):
            if i == n:
                tline = raw
                break
    m = re.search(r'"timestamp":\s*"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?Z)"', tline)
    return text, (m.group(1) if m else None)


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    for w in W:   # ### the root's call declined and answered in the author's own words
        if w['header'] == ROOT_HEADER and not w['answer']:
            ta, tt = typed_root_answer()
            if ta and tt:
                w['answer'], w['end'], w['wait'] = '%s (typed after the call was declined)' % ta, tt, C.secs(w['ask'], tt)
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b821_remote_heads.txt')
    ev = tagged(('b821_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b821_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b821_steps.json')['rows']
    sz = [r['at'] for r in steps if r.get('phase') == 'step zero']
    stepzero_end = sz[-1] if sz else OPENING
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    qw = [w for w in W if w['header'] == Q6E_HEADER]
    qe = qw[-1] if qw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    nq = sum(len(a['headers']) for a in qasked)
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_g = [(c[:8], s) for c, s in gated['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    led = [(f,) + deletions(f) for f in ('REGISTRY.md', 'OPEN_TRAILS.md', 'BIBLIOGRAPHY.md', 'FINDINGS.md', 'ERRATA.md')]
    gi = gate_items()
    gb = gate_begun()
    en = entered()
    ins = inside(gated)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    qwait = qe['wait'] if qe and qe['wait'] else 0.0
    ask = rw['ask'] if rw else None
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b821_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    ej = json.load(io.open(os.path.join(D, 'b821_editions.json'), encoding='utf-8'))
    eds = ej['papers']
    syn = [l for l in lines_of('b821_editions.txt') if l.strip().startswith('SYNTHETIC:')]
    syn_ok = sum(1 for l in syn if l.rstrip().endswith('AS WANTED') and not l.rstrip().endswith('NOT AS WANTED'))
    ppcap = done_captures(PP_CAP)
    rlcap = done_captures(RELAY_CAP)
    sfcap = done_captures(SAFE_CAP)
    erj = json.load(io.open(os.path.join(D, 'b821_errata.json'), encoding='utf-8'))
    llj = json.load(io.open(os.path.join(D, 'b821_ledgerlines.json'), encoding='utf-8'))
    amend = json.load(io.open(os.path.join(D, 'b821_amendments.json'), encoding='utf-8'))
    n_amend = len(amend.get('rows') or []) if isinstance(amend, dict) else len(amend)
    pcr = OrderedDict((n, pushchecks(f)) for n, f in (('relay', RELAY_CAP), ('papers', PP_CAP), ('gated', SAFE_CAP)))
    pp_commits = [c[:8] for b in backs if b['repo'] == 'PLACE-papers' for c, _s in b['rows']]
    equal = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha'))
    returned = sum(len(p.get('returned') or []) for p in eds if isinstance(p.get('returned'), list))
    ed_foot = foot_with('b821_editions.txt', 'EDITIONS WRITTEN')
    m_w = re.search(r'EDITIONS WRITTEN (\d+) OF 10', ed_foot)
    written = int(m_w.group(1)) if m_w else 0
    keys_foot = foot_with('b821_editions.txt', 'KEYS 23')
    n_items = sum(v or 0 for v, _l in gi.values())
    with_items = [k for k in ORDER if gi[k][0]]
    carried = len(ORDER) - len(en)
    repin_foot = C.foot('b821_repin.txt')
    repin_same = bool(re.search(r'DISPOSITIONS (\d+): SAME \1,', repin_foot))
    builder_foot = C.foot('b821_builder_check.txt')
    builder_zero = 'THE TEN EDITIONS REFUSED 0' in builder_foot
    rs_first = C.foot('b821_reader_scan.txt')
    rs_ctl = foot_with('b821_reader_scan2.txt', 'THE PLANTED CONTROL OF (5)(c)')
    rs_d = foot_with('b821_reader_scan2.txt', 'TABLE D, WIDENED')
    rs_e = foot_with('b821_reader_scan2.txt', 'TABLE E:')
    rs_hits = re.search(r'HITS (\d+) IN', rs_d)
    rs_hits = int(rs_hits.group(1)) if rs_hits else None
    e_kinds = re.findall(r'(A FOLDER OF A HOST|AN ADDRESS|AN ACCOUNT NAME|A PRIVATE NAME|THE AUTHOR`S NAME OUTSIDE A BYLINE) (\d+)', rs_e)
    e_hits = sum(int(n) for _w, n in e_kinds) if e_kinds else None
    r7 = C.foot('b821_rows7.txt')
    r7_held = len(re.findall(r'\) HELD THERE', r7))
    r7_not = re.search(r'NOT HELD THERE (\d+)', r7)
    r7_not = int(r7_not.group(1)) if r7_not else None
    dated = [r for r in erj['rows'] if r['item'].startswith('dated')]
    entries = [r for r in erj['rows'] if r['item'].startswith('entry')]
    filed = [r for r in entries if r.get('filed') in (True, 'True')]
    run_h = C.hours(OPENING, now) - wait / 3600.0   # ### the root's wait apart alone; (6)(e)'s counted inside the ceiling by (3)(a)
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    last_gate = max(x for x in gb.values() if x) if any(gb.values()) else None
    short = bool(n_items) or bool(rs_hits) or carried > 0 or len(filed) < 4 or bool(r7_not)
    case_shown = ('EDITIONS WRITTEN %d AND ENTERED %d OF 10 ; ITEMS %d IN %d PAPERS (%s), entered on the author`s answer of (6)(e) and carried ; THE ROWS OF (7) '
                  'HELD THERE %d, NOT HELD THERE %s ; THE READER`S SCAN HITS %s ; ENTRIES OF ERRATA %d OF 4 FILED' % (
                      written, len(en), n_items, len(with_items), ', '.join('%s %d' % (TITLES[k], gi[k][0]) for k in with_items) or 'NONE',
                      r7_held, r7_not, rs_hits, len(filed)))
    recommended = ('a short papers act for what this act`s gates and scans carry, under its own ruling' if short else
                   'an act that prepares the records of the deposit and opens none, under its own ruling')
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s ; read at (14)' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = ('NOT USED: the editions committed at %s and pushed at %s ; the last gate begun at %s (hour %.2f), before %s ; '
              'the close begun at %s (hour %.2f), before %s' % (EDITION_AT[11:], (ppcap[0][11:] if ppcap else 'NONE'),
                                                               last_gate[11:] if last_gate else 'NONE', C.hours(OPENING, last_gate) if last_gate else -1.0,
                                                               LAST_GATE_BY[11:], begun[11:], C.hours(OPENING, begun), CLOSE_BY[11:]))
    q_d = ('NOT USED: the answer came at %s, before %s' % (qe['end'][11:], CLOSE_BY[11:])) if qe and qe['end'] else 'USED: no answer at this page'
    defaults = []
    for a, b, c in DEFAULTS:
        if c is None:
            c = root_d if a.startswith('the root') else (q_d if a.startswith('the answer of (6)(e)') else over_d)
        defaults.append((a, b, c))
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 48fe42d2): amendment row 1 ; the pass, the post-push suite, the mirror and the Project set moved to the deposit act ; '
         'data/b821_remote_heads.txt read in the post-push suite`s place ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b821-preroot in the relay and the papers, push-b821-safe in the gated clone (made by the entry tool), each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R431)`s words, the W list banked from them ; amendment rows %d' % n_amend),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks, the act`s tools, the papers` new files and ledgers and the gated entries'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, from the captures: '
         + ' ; '.join('%s CLEAR %d, REFUSED %d, DONE %d' % (n, a, b, c) for n, (a, b, c) in pcr.items()) + ' ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit and route: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back ; the step rows committed before each push' % ', '.join(pp_commits)),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at :50744, :51475, :52174, :53191, :54088, :55011, :56300 and :57150 ; writes lost 0 at each'),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 48fe42d2), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'as (R397)(2)(m) above ; no memory note read or written before the chain read'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each paper put to the gate in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the registry tool mended forward at f0cd8410, the plan tool`s planted control at 257842a6, the entry tool`s words for the three of (6)(e) set forward at 1dc57813 ; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten' % mends),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the question of (6)(e) put as banked (data/b821_put_1.json) ; the root`s question put as banked'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the ledger-line tool`s needles each counted in its bank, %s ; the ERRATA tool`s group M sections set beside their predecessors, %s' % (
            (re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b821_ledgerlines.txt')) or re.search('(.*)', 'UNREAD')).group(1),
            (re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b821_errata.txt')) or re.search('(.*)', 'UNREAD')).group(1))),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m) above'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT in every bank: the gates` masks, each such line printed by its number ((6)(a)) ; the keys of The Control at Discriminant −23 and IB-P1 read with no figure quoted ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card read at step zero ; no letter withdrawn, no pushed row rewritten'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'USED in kind: the word given again at 14:47:30Z, 15:02:52Z and 15:37:25Z, each read as continuing the open act at the step after the last committed step row ; no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R431)(2)(db) below'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the push branches moved forward by the one-call tool and the entry tool'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the ferry scan, the intake, the read-first, the events, defects, misses and step-zero banks '
         'committed by %s and pushed, before component 1' % stepzero_end[11:]),
        ('(R431)(2)(da)', 'THE TOOLS OF b820', 'USED: the keys, registry, builder (check mode), re-pin, plan (tables D and E), gate, reference, entry, ERRATA, ledger-line, remote-heads and close tools under this act`s name, '
         'each committed before its run ; counts 10 papers and 23 keys, groups P, M and V ; the synthetic rows run before the dry run, %d of %d AS WANTED, REPLACE-LINE among them ; '
         'each label searched for the act before`s names ; the re-pin reader its list and counts set and nothing else of it edited ; the scripts tool, the print tools of b818 and b819, '
         'the waiting-items tool and the source-row tool not run' % (syn_ok, len(syn))),
        ('(R431)(2)(db)', 'THE PARTS BY (2)(af)', 'USED: the editions at papers c8f08c35 and 78692261, pushed at %s ; the three checks banked and pushed ; each gate read banked and pushed before the next ; '
         'each entry read back at the gated remote (%d captures DONE), its banks committed, its step row written and the relay pushed before the next ; the lines of (9) at papers 058e610b, '
         'pushed and read back ; relay captures DONE %d' % (ppcap[0][11:] if ppcap else 'NONE', len(sfcap), len(rlcap))),
        ('(R431)(2)(dc)', 'THE REPEATS RESTATED', 'USED in the restatement at step zero and after each summary ; met again in kind: a restatement out of its form (defects (a), (f)), '
         'a check typed before its subject was read (defects (b), (e)), a second git write in one message refused by the hook (defect (g)), a push before its step row refused by the tool (defect (h)) ; no pushed bank edited in place'),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R431)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b821_close.py closing)' % (ACT, now), '',
         '### The ruling (R431), delivered as three files: the ruling with its ferry and its texts, 54,733 bytes, sha256 688545f1e79030db (data/b821_ferry.txt ; its texts '
         'data/b821_texts.txt) ; the keys dated 2026-12-16, the act`s date, 22,313 bytes, 34a72663b16a194c (data/b821_keys.txt) ; the dating of 2026-12-17 (1057f979f3b822de) not banked.',
         '### The opening row relay 3f45b790 at %s ; the ceiling 4.19 h by (3)(b), to %s, the root`s wait apart ; the last gate begun by %s ; '
         'the close priced to begin by %s ;' % (OPENING, CEILING_END, LAST_GATE_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart (the wait of (6)(e) counted inside the ceiling by (3)(a)).' % (
             now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (10)): run to the root`s question %.2f ; PAUSED 0.00 (no pause asked) ; step zero whole at %s (hour %.2f) ; the keys written at %s (hour %.2f) ; '
         'the editions committed at %s (hour %.2f) and pushed at %s ; the gates begun at %s to %s (hours %.2f to %.2f) ; the lines of (9) at %s (hour %.2f) ; the close begun at %s (hour %.2f), '
         'the commit that added the close tool, before any run of it ; the close`s hour %s.' % (
             run_to_q, stepzero_end[11:], C.hours(OPENING, stepzero_end), KEYS_AT[11:], C.hours(OPENING, KEYS_AT), EDITION_AT[11:], C.hours(OPENING, EDITION_AT),
             ppcap[0][11:] if ppcap else 'NONE', min(x for x in gb.values() if x)[11:] if any(gb.values()) else 'NONE', last_gate[11:] if last_gate else 'NONE',
             C.hours(OPENING, min(x for x in gb.values() if x)) if any(gb.values()) else -1.0, C.hours(OPENING, last_gate) if last_gate else -1.0,
             ERRATA_AT[11:], C.hours(OPENING, ERRATA_AT), begun[11:], C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE WAITS: the question of (6)(e) %s, inside the ceiling by (3)(a) ; the root`s, apart from the ceiling: %s.' % (
             ('asked %s, answered %s, %.0f s (%.2f h)' % (qe['ask'][11:], qe['end'][11:], qwait, qwait / 3600.0)) if qe and qe['ask'] and qe['end'] else 'NOT READ',
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'][11:], C.hours(OPENING, rw['ask']), rw['end'][11:], wait, wait / 3600.0))
             if rw and rw['ask'] and rw['end'] else ('asked %s, NOT ANSWERED at this page' % rw['ask'][11:] if rw and rw['ask'] else 'NOT ASKED at this page')), '',
         '## (1) b820 AT ITS WEIGHT AND THE CORRIGENDUM (data/b821_corrigendum.txt)', '  ' + C.foot('b821_corrigendum.txt'),
         '  the lines (fu) and (fv) entered in this act`s corrigendum bank, each as its banks read it, with corrigenda row (138) ; in no ledger of the papers ; '
         'open to the author`s strike ; b820`s leftovers committed at relay b037312c (events (3))', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 23 KEYS OF PART 2 IN 10 PAPERS, BY GROUP: ' + keys_foot,
         '  THE SYNTHETIC ROWS OF (2)(da), run and printed before the dry run: %d, AS WANTED %d ; no kind stopped' % (len(syn), syn_ok),
         '  THE TEN COMPOSITIONS AGAINST THEIR DIGESTS, AND THE EDITIONS (WRITTEN or NOT WRITTEN WITH ITS CAUSE):']
    for p in eds:
        disp = 'WRITTEN (papers c8f08c35)' if p.get('comp_sha') == p.get('want_sha') and m_w else 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-66s keys %2s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + ed_foot,
          '  THE REGISTRY ROWS of (9)(d): ' + C.foot('b821_registry.txt') + ' (papers 78692261)',
          '  THE RE-PIN READER OF (5)(a): ' + repin_foot,
          '  THE BUILDER`S CHECK OF (5)(b): ' + builder_foot + ' ; ROWS NAMED 0',
          '  THE READER`S SCAN OF (5)(c), its first run standing as banked: ' + rs_first,
          '    its route scan2, its planted control first: ' + rs_ctl,
          '    ' + rs_d,
          '    ' + rs_e,
          '    the read by hand of its residue: data/b821_reader_scan_handread.txt, none sending its reader to a thing that reads private',
          '  THE GATES, EACH WITH ITS ITEMS (data/b821_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n, ln = gi.get(k)
        G.append('    gate %2d, %s, in the place of %s, begun %s: ITEMS %s%s' % (i, TITLES[k], EARLIER[k], (gb[k] or 'UNREAD')[11:],
                                                                         'UNREAD' if n is None else n, (' (data/b821_gate_read_%s.txt :%d)' % (k, ln)) if n else ''))
    G += ['      the read by hand of (6)(b): each sentence the keys wrote, in its paragraph or its row ; in each paper of group M each bullet, row or sentence of the section beside the place it names']
    G += ['    THE SEAT`S NOTES CARRIED TO THE NAVIGATOR, NO ITEM BY (6)(b)`s KINDS, %d:' % len(GATE_NOTES)] + ['      ' + x for x in GATE_NOTES]
    G += ['  THE EIGHT ROWS OF (7), READ BY SECTION (data/b821_rows7.txt): ' + r7,
          '  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in ORDER if k in en and k not in QE), ' ; '.join(TITLES[k] for k in ORDER if k in en and k not in QE) or 'NONE'),
          '  THE QUESTION OF (6)(e) (data/b821_put_1.json), for the three with items: %s ; the answer %s ; the entries on it, %d: %s' % (
              ('asked %s, answered %s, the wait %.0f s (%.2f h)' % (qe['ask'][11:], qe['end'][11:], qwait, qwait / 3600.0)) if qe and qe['end'] else 'NOT ANSWERED',
              '"%s"' % qe['answer'] if qe and qe['answer'] else 'NONE', sum(1 for k in QE if k in en), ' ; '.join(TITLES[k] for k in QE if k in en)),
          '    the transcript`s record of the questions put, the root`s among them:']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    G += ['  THE PAPERS ENTERED: %d of 10, each in its predecessor`s place, removed in the same commit ; CARRIED %d ; the gated repository at %s, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), carried, (gated['remote'] or 'UNREAD')[:8]),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at the last entry by the builders committed there: MAP_OF_LEAN.md %s ; MAP_BETWEEN_PAPERS.md %s (at the remote main)' % (
              gfile(gated, 'MAP_OF_LEAN.md'), gfile(gated, 'MAP_BETWEEN_PAPERS.md')),
          '  THE LEDGER LINE [L1]: ENTERED at OPEN_TRAILS %s, papers 058e610b -- %s' % (', '.join(':%s' % r['ot_line'] for r in llj['rows']), C.foot('b821_ledgerlines.txt')),
          '  THE DATED LINES OF ERRATA ((9)(b)), %d, [D1] among them -- %s' % (len(dated), C.foot('b821_errata.txt')),
          '    %s' % ' ; '.join('%s :%s, deposited %s' % (r['item'].split()[2] if r['item'].startswith('dated line [D1]') else r['item'].split()[-1], r['er_line'], r.get('deposited') or 'none') for r in dated),
          '  THE FOUR ENTRIES OF ERRATA ((9)(c)):']
    for r in entries:
        G.append('    %s at ERRATA :%s -- %s' % (r['item'].split()[-1], r.get('er_line'), ('FILED ; ' + r.get('cause', '')) if r.get('filed') in (True, 'True') else 'NOT FILED: %s' % r.get('cause')))
    G += ['  THE CORRIGENDUM LINES (fu) AND (fv): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: the six delivered ([W1] to [W6]) BANKED at data/b821_author_words.txt :3 to :8 by tools/standing/append.py at 14:32:26Z, before any clause '
          'resting on one ; none struck ; [W6] read for the restart flag, none set',
          '  THE LIST OF (3)(d): data/b821_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b821_events.txt) ; defects %d (data/b821_defects.txt), lettered %s ; each defect`s event in the events bank beside the step it met' % (
              len(ev), len(df), ', '.join(df)),
          '  the misses: data/b821_misses.txt, none found at step zero, none after', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %d of 10 compositions equal to part 2`s digests, keys returned %d (data/b821_editions.txt)' % (
              'HOLDS' if equal == 10 and returned == 0 else 'DOES NOT HOLD', equal, returned),
          '  (N2) %s -- the gates printed %d item(s) in %d paper(s) (%s), the read by hand of (6)(b) among their reads ; the four entries filed %d of 4' % (
              'HOLDS' if n_items == 0 and len(filed) == 4 else 'DOES NOT HOLD', n_items, len(with_items), ', '.join('%s %d' % (k, gi[k][0]) for k in with_items) or 'NONE', len(filed)),
          '  (N3) %s -- the re-pin reader SAME at every disposition: %s ; the builder`s check refused no row: %s' % (
              'HOLDS' if repin_same and builder_zero else 'DOES NOT HOLD', repin_same, builder_zero),
          '  (N4) %s -- the eight rows of (7) HELD THERE %d, NOT HELD THERE %s ; the reader`s scan hits %s, its planted control %s ; table E strings %s' % (
              'HOLDS' if r7_held == 8 and r7_not == 0 and rs_hits == 0 and 'AS WANTED' in rs_ctl else 'DOES NOT HOLD', r7_held, r7_not,
              rs_hits, 'AS WANTED' if 'AS WANTED' in rs_ctl else 'NOT AS WANTED', e_hits),
          '  (N5) %s -- questions put before the root %d, that of (6)(e) alone ; papers carried by (3)(c) %d ; commits not at their remote: %s ; the gated entries not at their remote: %s ; the scans: %s' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq <= 1 and carried == 0 and 'HOST FORMS 0' in sc else 'READ BELOW', nq, carried,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['  the three items, each by its line: ' + ' ; '.join('%s, data/b821_gate_read_%s.txt :%d' % (TITLES[k], k, gi[k][1]) for k in with_items)]
    G += ['', '## THE TWENTY PAPERS INSIDE AFTER THE ACT, each by title with its edition, its size and its sha256, read at the gated repository`s remote main %s ((10) ; the list the act that prepares the records reads) ; papers %d' % (
        (gated['remote'] or 'UNREAD')[:8], len(ins))]
    for t, f, n, h in ins:
        G.append('  %-80s %s ; %s bytes ; sha256 %s' % (t, f.split('/')[-1], n if n is not None else 'NOT FOUND ONCE', h or '-'))
    G += ['', '## THE ROOT ((14))',
          '  the case the banks show, said in the question: %s ; recommended: %s' % (case_shown, recommended),
          '  the root`s answer: %s' % root_line,
          '  the act root: ' + act_root(), '',
          '### ### **b821 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 10 BY 23 KEYS, AT PART 2`S DIGESTS ; RE-PIN SAME AT EVERY ROW ; CHECK (5)(b) REFUSED 0 ; '
          'THE READER`S SCAN HITS %s ; THE GATES READ, ITEMS %d IN %d PAPERS ; THE ROWS OF (7) HELD THERE %d OF 8 ; ENTERED %d OF 10, %d WITHOUT A QUESTION AND %d ON THE ANSWER OF (6)(e), CARRIED %d ; '
          'LEDGER LINES %d ; ERRATA DATED LINES %d, ENTRIES FILED %d OF 4 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 4.19 WITH THE ROOT`S WAIT APART.**' % (
              written, rs_hits, n_items, len(with_items), r7_held, len(en), sum(1 for k in en if k not in QE),
              sum(1 for k in QE if k in en), carried, len(llj['rows']), len(dated), len(filed), nq, run_h)]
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
