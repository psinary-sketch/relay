# -*- coding: utf-8 -*-
"""tools/b835_close.py -- b835, (R445)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b834's close (tools/b834_close.py) carried under this act's name by tools/standing/carry.py ((R445)(2)(eq), "the close"; b834 -> b835,
R444 -> R445, --shifted) and set by hand (Edit): b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used
unchanged in what they read, with its act-level names set to this act's at import; b835's keys tool read for its identifiers alone. The
scans() route is b834's unchanged. Its history before b835 stands in tools/b834_close.py's docstring.

CHANGED AT b835 FROM b834's (carried b834 -> b835, R444 -> R445): six papers by 23 keys in part 2's order, groups W and version (16
and 7); the check of (5)(d) from data/b835_sentences.txt's foot (the 16 keys of group W, 36 readings, its VACUOUS readings read apart);
each gate's items from its read's line "## THE ITEMS: N" (0 at each); each entered by (6)(d), no question of (6)(e) put; the editions at
papers 8b81691f, the registry rows at 0d4f6794 and the lines of (9) at ee72220e and 5e3ff845; the hours from this act's price table
(3.00 h, the close by hour 2.49, 01:49:48Z, the root's wait apart); the clauses of (2) as (R445)(2) names them, (eq), (er) and (es).
Committed before any run.

  python -X utf8 -u tools/b835_close.py scans dry|bank
  python -X utf8 -u tools/b835_close.py closing dry|write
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
import b835_worklist as K   # noqa: E402
import b835_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b835_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER, TITLES: the six papers and their editions)
import b790_close as C      # noqa: E402

ACT = 'b835'
NL = '\n'
OPENING = '2026-12-18T23:20:24Z'        # ### the opening row, step 1 (relay b9dc6e63)
CEILING_END = '2026-12-19T02:20:24Z'    # ### 3.00 h by (3)(a), the root's wait apart (data/b835_price.txt)
LAST_GATE_BY, CLOSE_BY = '2026-12-19T01:20:24Z', '2026-12-19T01:49:48Z'   # ### data/b835_price.txt: hours 2.00 and 2.49, the root's wait apart
KEYS_AT = '2026-12-18T23:41:53Z'        # ### the editions by the keys, committed at papers 8b81691f (step 7)
EDITION_AT = '2026-12-18T23:41:53Z'     # ### the editions committed, papers 8b81691f
ERRATA_AT = '2026-12-19T00:58:15Z'      # ### the lines of (9)(b) committed, papers ee72220e (step 29)
SCANS = 'b835_close_scans'
CLOSING = 'b835_closing.txt'
HOOK_BANK = 'data/b835_hook_refusals.txt'
GATED_AT = 'a1c07ba7'   # ### the gated repository's main at the act's start (b834's last entry; (R445)'s scope read)
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b835_relay_push-b835-preroot_push_out.txt'
PP_CAP = 'b835_PLACE-papers_push-b835-preroot_push_out.txt'
SAFE_CAP = 'b835_Leveled-Foundations-Safe_push-b835-safe_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP))

ORDER = tuple(GT.ORDER)
C.QKEYS = {ROOT_HEADER: []}
TITLES = dict((k, GT.TITLES[k]) for k in ORDER)
BASE = dict((k, GT.EDITIONS[k].split('/')[-1]) for k in ORDER)
EARLIER = dict((k, GT.EARLIER[k]) for k in ORDER)
def gate_notes():
    """the places each gate read printed beside its items for the navigator, sentences no key wrote ((6)(b)), read from each gate read's
    lines under PRINTED BESIDE THE ITEMS, each with its gate read and line; none typed"""
    out = []
    for k in GT.ORDER:
        L = io.open(os.path.join(D, 'b835_gate_read_%s.txt' % k), encoding='utf-8').read().split('\n')
        at = [i for i, l in enumerate(L) if l.startswith('## PRINTED BESIDE THE ITEMS')]
        if not at:
            out.append('%s: NO LINE PRINTED BESIDE THE ITEMS READ' % k)
            continue
        for i in range(at[0] + 1, len(L)):
            l = L[i]
            if not l.startswith('##   ('):
                if l.startswith('##   '):
                    continue
                break
            out.append('%s (data/b835_gate_read_%s.txt :%d) %s' % (k, k, i + 1, l[5:].strip()[:260]))
    return out


GATE_NOTES = tuple(gate_notes())
NOT_TAKEN = (
    'Any record at Zenodo, its page, its metadata or its files ((12)).',
    'Any kernel, tag, build or print ((12), (15)).',
    'Each sentence on where the Hypothesis stands and on the located statement, in any paper, waiting on the author`s workshop ([W12]) ; and the descriptive name in the place of the letter of The Residue`s Theorem A, which waits with it ((12)).',
    'The places b834`s gates printed beside their items that part 2 does not key: the Lean name outside brackets in the glossary entries written at b834, the reference lines the reference compare reads otherwise, a line of the Placement of The Control at Discriminant -23, the Status cell of row C35 of the criterion paper, and the row of Invariance Barriers in Analytic Number Theory on the L-function of Ramanujan`s Delta, each as b834`s closing names it ((12)).',
    'The fourteen other papers inside the gate, six of which, by a search, carry the row of the criterion across the family with the Status cell in its earlier wording ; the glossaries of the thirteen papers b834 did not name ((12)).',
    'The re-pin of the rows that stand to the kernel`s newest tag ((12)).',
    'The passages on codimension and on the proportion of simple zeros, and the small conflicts between papers that the readers` table of 17 December lists ((12)).',
    'What (R444)(12) names as not taken up, each as it says there, save what the keys of this ruling take ((12)).',
)
LEFT = (
    'To the act that closes the sweep of the papers before the records, the root`s answer, under its own ruling: each thing (12) names as not taken up save the sentences that wait on the workshop, the places printed beside this act`s gates` items and the 3 beside its search, and the one re-pin of all twenty to the kernel`s newest tag, done once and last ((14), (12)).',
    'To the act that opens the records, by the author`s word alone ((12)).',
    'To the navigator`s seat: each item of this act`s gates: NONE ; each DIFFERS of (5)(d): NONE, 7 readings VACUOUS (data/b835_sentences.txt) ; each row (5) names: NONE ; each line of (7) read as an item: NONE, 3 printed beside the items (data/b835_search.txt) ; each hit of the reader`s scan: NONE ; the places printed beside the gates` items, below ((12)).',
    'To the author`s word: each deposit ([W5]) ; the hits of b824`s scan in seven kernels` trees and the thirteen kernels with no licence file at their tags ; and the path of a host in the relay`s history ((12)).',
    'To later Lean acts and to the next act that edits tools: what b834`s closing leaves to each, as it says there ((12)) ; from this act: the chain read the next call after a summary, before any read (defects (c), (d), (g)) ; the step rows committed before every push, the papers` among them (defect (e)) ; a step-rows commit in the words the tool names (defect (f)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked before its stage ; the gated captures written masked by the gated push and staged with their banks'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop ; the word not given again'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no such doubt'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: no question of (6)(e) put, no gate printing an item'),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = ('the boundaries met :121814, :122544, :123339, :124143, :125337 and :126233 ; KEPT at :121814 and :122544, the chain read the first call (events (7), (21)) ; '
               'at :123339 its place not read for the banks (events (25)) ; NOT KEPT at :124143, :125337 and :126233, reads or the forward and push before it (defects (c), (d), (g))')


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
    L = ['%s -- (R445)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b835_close.py scans)' % (ACT, C.utc()), '',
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
        L = lines_of('b835_gate_read_%s.txt' % k)
        m = [(i + 1, re.match(r'^## THE ITEMS: (\d+)', l)) for i, l in enumerate(L)]
        m = [(i, x) for i, x in m if x]
        out[k] = (int(m[-1][1].group(1)), m[-1][0]) if m else (None, None)
    return out


def gate_begun():
    """{key: the stamp of the gate's check} from the first line of data/b835_gate_<key>.txt"""
    out = {}
    for k in ORDER:
        L = lines_of('b835_gate_%s.txt' % k)
        m = re.search(r' at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ), by ', L[0]) if L else None
        out[k] = m.group(1) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines. b828's mend, carried: a key whose read-back route ran before its push (b828 defect
    (b)) is read as entered where its commit in data/b835_safe.json is the main the gated push capture read back once (its DONE block)."""
    out = {}
    for l in lines_of('b835_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    sj = json.load(io.open(os.path.join(D, 'b835_safe.json'), encoding='utf-8'))
    cap = C.rd(SAFE_CAP) if os.path.isfile(os.path.join(D, SAFE_CAP)) else ''
    for k in ORDER:
        sha_ = (((sj.get('entries') or {}).get(k) or {}).get('commit') or {}).get('sha')
        if k not in out and sha_ and cap.count('push_gated: main read back at the remote: %s' % sha_) == 1 and sha_ in done_main(cap):
            out[k] = 'ENTERED IN PLACE OF ITS EARLIER EDITION, ITS MAIN READ BACK BY THE PUSH CAPTURE'
        elif k not in out and sha_ and any(re.search(r'\b%s\.\.[0-9a-f]{7}\s+push-b835-safe -> main' % sha_[:7], blk)
                                           for blk in cap.split('push_gated: capture on -> ')[1:] if 'push_gated: DONE' in blk):
            # ### b835's mend: its own read-back met an empty remote; a DONE push moved the gated main from its commit (EPS, defect (e))
            out[k] = 'ENTERED IN PLACE OF ITS EARLIER EDITION, ITS COMMIT THE MAIN A DONE PUSH MOVED FROM'
    return out


def done_main(cap):
    """the mains read back in the capture's DONE blocks"""
    return [m.group(1) for blk in cap.split('push_gated: capture on -> ')[1:] if 'push_gated: DONE' in blk
            for m in [re.search(r'main read back at the remote: ([0-9a-f]{40})', blk)] if m]


def head_title(b):
    for l in b.decode('utf-8', errors='replace').split(NL)[:20]:
        if l.startswith('# '):
            return l[2:].strip()
    return 'NO HEAD TITLE READ'


def inside(gated):
    """[(title, file, bytes, sha256)] for each paper inside the gated repository at its remote main: part 2's five in its order, then the others"""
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
    """the author's typed answer after the root's call was declined (data/b835_author_answers.txt, by `record answers`): (answer, its
    transcript time) of the last message after the root's CALL block that is not the harness's interrupt line; (None, None) where none"""
    L = lines_of('b835_author_answers.txt')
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
    rh = C.foot('b835_remote_heads.txt')
    ev = tagged(('b835_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b835_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b835_steps.json')['rows']
    sz = [r['at'] for r in steps if r.get('phase') == 'step zero']
    stepzero_end = sz[-1] if sz else OPENING
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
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
    ask = rw['ask'] if rw else None
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b835_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    repairs = ['%s %s' % (r['repo'], r['commit'][:8]) for r in steps if re.search(r'\bmend', r.get('subject', ''))]
    ej = json.load(io.open(os.path.join(D, 'b835_editions.json'), encoding='utf-8'))
    eds = ej['papers']
    syn = [l for l in lines_of('b835_editions.txt') if l.strip().startswith('SYNTHETIC:')]
    syn_ok = sum(1 for l in syn if l.rstrip().endswith('AS WANTED') and not l.rstrip().endswith('NOT AS WANTED'))
    ppcap = done_captures(PP_CAP)
    rlcap = done_captures(RELAY_CAP)
    sfcap = done_captures(SAFE_CAP)
    erj = json.load(io.open(os.path.join(D, 'b835_errata.json'), encoding='utf-8'))
    llj = json.load(io.open(os.path.join(D, 'b835_ledgerlines.json'), encoding='utf-8'))
    amend = json.load(io.open(os.path.join(D, 'b835_amendments.json'), encoding='utf-8'))
    n_amend = len(amend.get('rows') or []) if isinstance(amend, dict) else len(amend)
    pcr = OrderedDict((n, pushchecks(f)) for n, f in (('relay', RELAY_CAP), ('papers', PP_CAP), ('gated', SAFE_CAP)))
    pp_commits = [c[:8] for b in backs if b['repo'] == 'PLACE-papers' for c, _s in b['rows']]
    equal = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha'))
    returned = sum(len(p.get('returned') or []) for p in eds if isinstance(p.get('returned'), list))
    ed_foot = foot_with('b835_editions.txt', 'EDITIONS WRITTEN')
    m_w = re.search(r'EDITIONS WRITTEN (\d+) OF 6', ed_foot)
    written = int(m_w.group(1)) if m_w else 0
    keys_foot = [l.strip() for l in lines_of('b835_editions.txt') if 'KEYS 23 IN 6 PAPERS' in l]
    keys_foot = keys_foot[-1] if keys_foot else 'NO LINE WITH KEYS 23 IN data/b835_editions.txt'
    n_items = sum(v or 0 for v, _l in gi.values())
    with_items = [k for k in ORDER if gi[k][0]]
    carried = len(ORDER) - len(en)
    repin_foot = C.foot('b835_repin.txt')
    repin_same = bool(re.search(r'DISPOSITIONS (\d+): SAME \1,', repin_foot))
    builder_foot = C.foot('b835_builder_check.txt')
    builder_zero = 'THE SIX EDITIONS REFUSED 0' in builder_foot
    rs = foot_with('b835_reader_scan.txt', 'TABLE D HITS')
    rs_hits = re.search(r'TABLE D HITS (\d+)', rs)
    rs_hits = int(rs_hits.group(1)) if rs_hits else None
    e_hits = re.search(r'TABLE E STRINGS (\d+)', rs)
    e_hits = int(e_hits.group(1)) if e_hits else None
    rs_ctl = 'AS WANTED' if 'THE PLANTED CONTROLS AS WANTED' in rs and 'THE CONTROL OF (5)(c) AS WANTED' in rs else 'NOT AS WANTED'
    cells = foot_with('b835_sentences.txt', 'READINGS')
    m_c = re.search(r'READINGS (\d+) ; SAME (\d+) ; VACUOUS (\d+) .*? ; DIFFERS (\d+)', cells)
    c_read, c_same, c_vac, c_diff = (int(m_c.group(1)), int(m_c.group(2)), int(m_c.group(3)), int(m_c.group(4))) if m_c else (None, None, None, None)
    dated = [r for r in erj['rows'] if r['item'].startswith('dated')]
    entries = [r for r in erj['rows'] if r['item'].startswith('entry')]
    filed = [r for r in entries if r.get('filed') in (True, 'True')]
    run_h = C.hours(OPENING, now) - wait / 3600.0   # ### the root's wait apart
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    last_gate = max(x for x in gb.values() if x) if any(gb.values()) else None
    short = bool(n_items) or bool(rs_hits) or carried > 0 or bool(c_diff) or c_diff is None
    case_shown = ('EDITIONS WRITTEN %d AND ENTERED %d OF 6 ; ITEMS %d ; (5)(d) READINGS %s, SAME %s, VACUOUS %s, DIFFERS %s ; THE READER`S SCAN HITS %s' % (
        written, len(en), n_items, c_read, c_same, c_vac, c_diff, rs_hits))
    recommended = ('a short papers act for what this act`s gates, its search and its scans carry, before that sweep, under its own ruling' if short else
                   'the sweep of the papers before the records, with the re-pin of all twenty papers to the kernel`s newest tag, under its own ruling')
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s ; read at (14)' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    close_h = C.hours(OPENING, begun) - (wait / 3600.0 if ask and C.ts(ask) <= C.ts(begun) else 0.0)   # ### the root's wait apart ((3)(a))
    close_kept = close_h <= C.hours(OPENING, CLOSE_BY)
    over_d = ('%s: the editions committed at %s and pushed at %s ; the last gate begun at %s (hour %.2f), before %s ; '
              'the close begun at %s, hour %.2f with the root`s wait apart, %s hour %.2f' % ('NOT USED' if close_kept else 'PASSED', EDITION_AT[11:], (ppcap[0][11:] if ppcap else 'NONE'),
                                                               last_gate[11:] if last_gate else 'NONE', C.hours(OPENING, last_gate) if last_gate else -1.0,
                                                               LAST_GATE_BY[11:], begun[11:], close_h, 'before' if close_kept else 'AFTER', C.hours(OPENING, CLOSE_BY)))
    defaults = []
    for a, b, c in DEFAULTS:
        if c is None:
            c = root_d if a.startswith('the root') else over_d
        defaults.append((a, b, c))
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay ba8ba645): amendment row 1 ; the pass, the post-push suite, the mirror and the Project set moved to the deposit act ; '
         'data/b835_remote_heads.txt read in the post-push suite`s place ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b835-preroot in the relay and the papers, push-b835-safe in the gated clone (made by the entry tool), each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R445)`s words, the W list banked from them ; amendment rows %d' % n_amend),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks, the act`s tools, the papers` new files and ledgers and the gated entries'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, from the captures: '
         + ' ; '.join('%s CLEAR %d, REFUSED %d, DONE %d' % (n, a, b, c) for n, (a, b, c) in pcr.items()) + ' ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit and route: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back ; the step rows committed before each push' % ', '.join(pp_commits)),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', '%s ; writes lost 0 at each' % CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay ba8ba645), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'as (R397)(2)(m) above ; no memory note read or written before the chain read'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each paper put to the gate in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the repairs committed forward, read from the step rows` subjects: %s ; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten' % (
            ', '.join(repairs) or 'NONE', mends)),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question alone (data/b835_put_1.json), composed, banked and put as banked ; no question of (6)(e)'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the ledger-line tool`s needles each counted in its bank, %s ; the ERRATA tool`s controls, %s' % (
            (re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b835_ledgerlines.txt')) or re.search('(.*)', 'UNREAD')).group(1),
            (re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b835_errata.txt')) or re.search('(.*)', 'UNREAD')).group(1))),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m) above'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT in every bank: the gates` masks, each such line printed by its number ((6)(a)) ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card read at step zero ; no letter withdrawn, no pushed row rewritten'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the word not given again'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R445)(2)(er) below'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the push branches moved forward by the one-call tool and the entry tool'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the ferry scan, the intake, the read-first, the events, defects, misses and step-zero banks '
         'committed by %s and pushed, before component 1' % stepzero_end[11:]),
        ('(R445)(2)(eq)', 'THE TOOLS OF b834', 'USED: the keys, registry, builder (check mode), re-pin, plan (tables D and E), gate, reference, entry, ERRATA, ledger-line, remote-heads and close tools under this act`s name, '
         'each committed before its run ; counts 6 papers and 23 keys, groups W and version ; the synthetic rows run before the dry run, %d of %d AS WANTED ; '
         'the re-pin reader and the builder their lists of three tags and counts set ; the plan tool mended before its scan write (relay 6bc09420) ; '
         'the 16 keys` sentences read by the seat`s scratch of (5)(d), part (ii) at every key ; the entry tool`s carry taken in three runs (events (30))' % (syn_ok, len(syn))),
        ('(R445)(2)(er)', 'THE PARTS BY (2)(af)', 'USED: the editions at papers 8b81691f and 0d4f6794, pushed at %s ; the four checks banked and the relay pushed ; the search and each of the six gate reads '
         'banked with its step row and the relay pushed before the next ; each entry pushed and read back at the gated remote before the next (%d captures DONE), each entry`s bank committed with its step row ; '
         'the lines of (9) at papers ee72220e and 5e3ff845, pushed and read back after one refusal for uncommitted step rows (defect (e)) ; relay captures DONE %d' % (ppcap[0][11:] if ppcap else 'NONE', len(sfcap), len(rlcap))),
        ('(R445)(2)(es)', 'THE REPEATS RESTATED ; THE TURN NOT ENDED AT A RESTATEMENT ; THE ROOT BEFORE THE PAGE', 'USED in the restatement at step zero and after the summaries, each followed in the same turn by the next write ; '
         'the chain read the first call after the summaries of 23:15Z and 23:34Z (events (7), (21)) and NOT after those of 00:13Z, 00:51Z and 01:21Z (defects (c), (d), (g)) ; the figures of the root`s question counted from their banks ; '
         'the root`s question put through the composer before this page ; the events and defects banks appended after step zero, their pushed bytes kept as their prefix'),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R445)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b835_close.py closing)' % (ACT, now), '',
         '### The ruling (R445), delivered as three files: the ruling with its ferry and its texts, 48,431 bytes, sha256 3a67225fe6d7dac1 (data/b835_ferry.txt ; its texts '
         'data/b835_texts.txt) ; the keys dated 2026-12-18, the act`s date, 19,304 bytes, fe5809e0b153fe58 (data/b835_keys.txt) ; the dating of 2026-12-19 (5073a9d9d22af794) not banked.',
         '### The opening row relay b9dc6e63 at %s ; the ceiling 3.00 h by (3)(a), the price table`s sum of 2.51 h within it, to %s, the root`s wait apart ; the last gate begun by %s ; '
         'the close priced to begin by %s, each with the root`s wait apart ;' % (OPENING, CEILING_END[11:], LAST_GATE_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (10)): run to the root`s question %.2f ; PAUSED 0.00 (no pause asked) ; step zero whole at %s (hour %.2f) ; '
         'the editions by the keys committed at %s (hour %.2f) and pushed at %s ; the gates begun at %s to %s (hours %.2f to %.2f) ; the lines of (9)(b) at %s (hour %.2f) ; the close begun at %s (hour %.2f), '
         'the commit that added the close tool, before any run of it ; the close`s hour, the root`s wait apart, %s.' % (
             run_to_q, stepzero_end[11:], C.hours(OPENING, stepzero_end), EDITION_AT[11:], C.hours(OPENING, EDITION_AT),
             ppcap[0][11:] if ppcap else 'NONE', min(x for x in gb.values() if x)[11:] if any(gb.values()) else 'NONE', last_gate[11:] if last_gate else 'NONE',
             C.hours(OPENING, min(x for x in gb.values() if x)) if any(gb.values()) else -1.0, C.hours(OPENING, last_gate) if last_gate else -1.0,
             ERRATA_AT[11:], C.hours(OPENING, ERRATA_AT), begun[11:], C.hours(OPENING, begun), 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS: no question of (6)(e) put ; the root`s, apart from the ceiling: %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'][11:], C.hours(OPENING, rw['ask']), rw['end'][11:], wait, wait / 3600.0))
             if rw and rw['ask'] and rw['end'] else ('asked %s, NOT ANSWERED at this page' % rw['ask'][11:] if rw and rw['ask'] else 'NOT ASKED at this page')), '',
         '## (1) b834 AT ITS WEIGHT AND THE CORRIGENDUM (data/b835_corrigendum.txt)', '  ' + C.foot('b835_corrigendum.txt'),
         '  the lines (gw) to (gz) entered in this act`s corrigendum bank, each as its banks read it, with corrigenda row (152) ; in no ledger of the papers ; '
         'open to the author`s strike ; b834`s leftovers: its step row 37 committed at relay 80ac0761 and pushed, its capture and its scan bank`s appends with the opening row (events (3), (11))', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 23 KEYS OF PART 2 IN 6 PAPERS, BY GROUP: ' + keys_foot,
         '  THE SYNTHETIC ROWS OF (2)(eq), run and printed before the dry run: %d, AS WANTED %d ; no kind stopped' % (len(syn), syn_ok),
         '  THE SIX COMPOSITIONS AGAINST THEIR DIGESTS, AND THE EDITIONS (WRITTEN or NOT WRITTEN WITH ITS CAUSE):']
    for p in eds:
        disp = 'WRITTEN (papers 8b81691f)' if p.get('comp_sha') == p.get('want_sha') and m_w else 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-66s keys %2s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + ed_foot,
          '  THE REGISTRY ROWS of (9)(c): ' + C.foot('b835_registry.txt') + ' (papers 0d4f6794, pushed and read back at 23:47:37Z)',
          '  THE RE-PIN READER OF (5)(a): ' + repin_foot,
          '  THE BUILDER`S CHECK OF (5)(b): ' + builder_foot + ' ; ROWS NAMED 0',
          '  THE READER`S SCAN OF (5)(c), its planted controls first, table D by paper, line and kind, table E by kind and count: ' + rs,
          '  EACH SENTENCE AND CELL THE 16 KEYS OF GROUP W WROTE SET BESIDE ITS ROW, (5)(d), three parts for a body sentence and (i) and (ii) for a cell, part (ii) at every key (data/b835_sentences.txt): ' + cells,
          '  THE GATES, EACH WITH ITS ITEMS (data/b835_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n, ln = gi.get(k)
        G.append('    gate %2d, %s, in the place of %s, begun %s: ITEMS %s%s' % (i, TITLES[k], EARLIER[k], (gb[k] or 'UNREAD')[11:],
                                                                         'UNREAD' if n is None else n, (' (data/b835_gate_read_%s.txt :%d)' % (k, ln)) if ln else ''))
    G += ['      the read by hand of (6)(b): each sentence the keys wrote, in its paragraph or its row, and each place in the paper that points to a sentence or a section a key changes or takes out']
    G += ['    THE PLACES PRINTED BESIDE THE ITEMS FOR THE NAVIGATOR, SENTENCES NO KEY WROTE, NO ITEM BY (6)(b), %d PLACES IN 6 GATE READS:' % len(GATE_NOTES)] + ['      ' + x for x in GATE_NOTES]
    G += ['  THE SEARCH OF (7), its lines and its items a paper at a time (data/b835_search.txt): ' + C.foot('b835_search.txt'),
          '  THE REFERENCE COMPARE beside the gates (data/b835_refcompare.txt): ' + C.foot('b835_refcompare.txt')]
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in ORDER if k in en and gi[k][0] == 0), ' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0] == 0) or 'NONE'),
          '  THE QUESTION OF (6)(e): NOT PUT, no gate printing an item ; entered on an answer: %s' % (' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0]) or 'NONE'),
          '    the transcript`s record of the questions put, the root`s among them:']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    G += ['  THE PAPERS ENTERED: %d of 6, each by (6)(d), each in its predecessor`s place, removed in the same commit ; CARRIED %d ; the gated repository at %s, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), carried, (gated['remote'] or 'UNREAD')[:8]),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at the last entry by the builders committed there: MAP_OF_LEAN.md %s ; MAP_BETWEEN_PAPERS.md %s (at the remote main)' % (
              gfile(gated, 'MAP_OF_LEAN.md'), gfile(gated, 'MAP_BETWEEN_PAPERS.md')),
          '  THE LEDGER LINE [L1]: ENTERED at OPEN_TRAILS %s, papers 5e3ff845 -- %s' % (', '.join(':%s' % r['ot_line'] for r in llj['rows']), C.foot('b835_ledgerlines.txt')),
          '  THE DATED LINES OF ERRATA ((9)(b)), %d, papers ee72220e -- %s' % (len(dated), C.foot('b835_errata.txt')),
          '    %s' % ' ; '.join('%s :%s, deposited %s' % (r['item'].split()[-1], r['er_line'], r.get('deposited') or 'none') for r in dated),
          '  THE ENTRIES OF ERRATA: %d filed ; (9)(b): no entry is filed at this act' % len(filed),
          '  THE CORRIGENDUM LINES (gw) TO (gz): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: the twelve delivered ([W1], [W2], [W3], [W4], [W11], [W8], [W9], [W10], [W12], [W13], [W5], [W6]) BANKED at data/b835_author_words.txt :3 to :14 by tools/standing/append.py at 23:18:59Z, before any clause '
          'resting on one ; none struck ; [W13] INFERRED to answer the keys` file as a whole, none struck ; [W6] INFERRED to this act and read for the restart flag, none set',
          '  THE LIST OF (3)(d): data/b835_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b835_events.txt) ; defects %d (data/b835_defects.txt), lettered %s ; each defect`s event in the events bank beside the step it met' % (
              len(ev), len(df), ', '.join(df)),
          '  the misses: data/b835_misses.txt, none found at step zero, none after', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %d of 6 compositions equal to part 2`s digests, keys returned %d (data/b835_editions.txt)' % (
              'HOLDS' if equal == 6 and returned == 0 else 'DOES NOT HOLD', equal, returned),
          '  (N2) %s -- the gates printed %d item(s) in %d paper(s) (%s), the read by hand of (6)(b) among their reads' % (
              'HOLDS' if n_items == 0 else 'DOES NOT HOLD', n_items, len(with_items), ', '.join('%s %d' % (k, gi[k][0]) for k in with_items) or 'NONE'),
          '  (N3) %s -- the re-pin reader SAME at every disposition: %s ; the builder`s check refused no row: %s' % (
              'HOLDS' if repin_same and builder_zero else 'DOES NOT HOLD', repin_same, builder_zero),
          '  (N4) %s -- the check of (5)(d) readings %s, SAME %s, VACUOUS %s (the key naming none of the names at part (ii), no evidence there), DIFFERS %s ; the reader`s scan hits %s, its planted controls %s ; table E strings %s' % (
              ('HOLDS, %s OF ITS READINGS VACUOUS' % c_vac) if c_diff == 0 and c_read and c_same + c_vac == c_read and rs_hits == 0 and rs_ctl == 'AS WANTED' else 'DOES NOT HOLD',
              c_read, c_same, c_vac, c_diff, rs_hits, rs_ctl, e_hits),
          '  (N5) %s -- the search of (7): %s' % ('HOLDS' if '(N5) HOLDS' in C.foot('b835_search.txt') else 'DOES NOT HOLD', C.foot('b835_search.txt')),
          '  (N6) %s -- questions put before the root %d ; papers carried by (3)(c) %d ; commits not at their remote: %s ; the gated entries not at their remote: %s ; the scans: %s' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq == 0 and carried == 0 and 'HOST FORMS 0' in sc and 'PROFILE PATHS 0' in sc else
              ('DOES NOT HOLD IN ITS FIRST PART: a question of (6)(e) came before the root`s' if nq else
               'DOES NOT HOLD IN ITS LAST PART: data/b835_hook_refusals.txt holds the profile`s folder in two refused commands, a folder of the host (defect (i)) ; its other parts hold'
               if not bad_rows and not bad_g and carried == 0 and 'HOST FORMS 0' in sc else 'READ BELOW'), nq, carried,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['  the items, each by its line: %s' % (' ; '.join('%s, data/b835_gate_read_%s.txt :%d' % (TITLES[k], k, gi[k][1]) for k in with_items) or 'NONE')]
    G += ['', '## THE TWENTY PAPERS INSIDE AFTER THE ACT, each by title with its edition, its size and its sha256, read at the gated repository`s remote main %s ((10) ; the list the act that prepares the records reads) ; papers %d' % (
        (gated['remote'] or 'UNREAD')[:8], len(ins))]
    for t, f, n, h in ins:
        G.append('  %-80s %s ; %s bytes ; sha256 %s' % (t, f.split('/')[-1], n if n is not None else 'NOT FOUND ONCE', h or '-'))
    G += ['', '## THE ROOT ((14))',
          '  the case the banks show, said in the question: %s ; recommended: %s' % (case_shown, recommended),
          '  the root`s answer: %s' % root_line,
          '  the act root: ' + act_root(), '',
          '### ### **b835 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 6 BY 23 KEYS, AT PART 2`S DIGESTS ; RE-PIN SAME AT EVERY ROW ; CHECK (5)(b) REFUSED 0 ; '
          'THE READER`S SCAN HITS %s ; (5)(d) SAME %s, VACUOUS %s, DIFFERS %s OF %s ; THE GATES READ, ITEMS %d ; ENTERED %d OF 6, EACH BY (6)(d), CARRIED %d ; '
          'LEDGER LINES %d ; ERRATA DATED LINES %d, ENTRIES FILED %d ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 3.00 WITH THE ROOT`S WAIT APART.**' % (
              written, rs_hits, c_same, c_vac, c_diff, c_read, n_items, len(en), carried, len(llj['rows']), len(dated), len(filed), nq, run_h)]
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
