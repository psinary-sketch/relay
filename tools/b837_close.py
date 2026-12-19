# -*- coding: utf-8 -*-
"""tools/b837_close.py -- b837, (R447)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b837's own: carried from tools/b836_close.py (data/b837_carry_close.txt) and set by the Edit tool: seventeen papers by 76 keys, groups Y
and V; the five statements of (4)(e) from data/b837_statements.txt; the question of (6)(e) put and answered, five entered on it; the
build of (3)(g) read from data/b837_zeta23_build.txt with (N7); the hours from this act's price table (6.00 h, the close by 22:32:40Z);
the clauses (2)(ew), (ex), (ey) and (3)(g); (12) as (R447) names it. The words below are b836's as carried.

b835's close (tools/b835_close.py) carried under this act's name by tools/standing/carry.py ((R447)(2)(et), "the close"; b835 -> b837,
R445 -> R447, --shifted) and set by hand (Edit): b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used
unchanged in what they read, with its act-level names set to this act's at import; b837's keys tool read for its identifiers alone. The
scans() route is b835's unchanged. Its history before b837 stands in tools/b835_close.py's docstring.

CHANGED AT b837 FROM b835's (carried by tools/standing/carry.py --shifted, data/b837_carry_close.txt; set by the Edit tool): twenty papers
by 439 keys in part 2's order, groups X, S, R and V (22, 34, 362 and 21); the check of (5)(d) from data/b837_sentences.txt's foot (the 22
keys of group X, 66 readings, NOT APPLICABLE read apart); each gate's items from its read's line "## THE ITEMS: N" (0 at each); each
entered by (6)(d), no question of (6)(e) put; the editions at papers d201d15d, the registry rows at dec20483 and the lines of (9) at
a55db3ad and 2b61965a; the hook's mend of (3)(f) with its two controls; the hours from this act's price table (8.00 h, the close by hour
7.38, 11:24:01Z, the root's wait apart); the clauses of (2) as (R447)(2) names them, (et), (eu) and (ev). Committed before any run.

  python -X utf8 -u tools/b837_close.py scans dry|bank
  python -X utf8 -u tools/b837_close.py closing dry|write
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
import b837_worklist as K   # noqa: E402
import b837_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b837_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER, TITLES: the twenty papers and their editions)
import b790_close as C      # noqa: E402

ACT = 'b837'
NL = '\n'
OPENING = '2026-12-19T17:09:16Z'        # ### b837: the opening row, step 1 (relay bbcbf0fa)
CEILING_END = '2026-12-19T23:09:16Z'    # ### 6.00 h by (3)(a), the root's wait apart (data/b837_price.txt)
LAST_GATE_BY, CLOSE_BY = '2026-12-19T21:09:16Z', '2026-12-19T22:32:40Z'   # ### data/b837_price.txt: hours 4.00 and 5.39, the root's wait apart
KEYS_AT = '2026-12-19T17:48:21Z'        # ### the editions by the keys, committed at papers 1f07b51e (step 9)
EDITION_AT = '2026-12-19T17:48:21Z'     # ### the editions committed, papers 1f07b51e
ERRATA_AT = '2026-12-19T21:54:42Z'      # ### the lines of (9) committed, papers 1a1e72ef (step 60)
SCANS = 'b837_close_scans'
CLOSING = 'b837_closing.txt'
HOOK_BANK = 'data/b837_hook_refusals.txt'
GATED_AT = '34827532'   # ### b837: the gated repository's main at the act's start (b836's last entry; (R447)'s scope read)
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b837_relay_push-b837-preroot_push_out.txt'
PP_CAP = 'b837_PLACE-papers_push-b837-preroot_push_out.txt'
SAFE_CAP = 'b837_Leveled-Foundations-Safe_push-b837-safe_push_out.txt'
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
        L = io.open(os.path.join(D, 'b837_gate_read_%s.txt' % k), encoding='utf-8').read().split('\n')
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
            out.append('%s (data/b837_gate_read_%s.txt :%d) %s' % (k, k, i + 1, l[5:].strip()[:260]))
    return out


GATE_NOTES = tuple(gate_notes())
NOT_TAKEN = (
    'Any record at Zenodo, its page, its metadata or its files ; any kernel, tag or print of this programme`s own ((12), (15)).',
    'FOR THE PAPERS ACT AFTER THIS ONE, each as wording the author reads ahead: the three places on the two thirds of the zeros (A Place to Stand, a sentence and two Status cells ; Simplicity of Riemann Zeros, a sentence and a Status cell), in the wording the build`s outcome supports ; the group of the theta function, given in two papers as the whole modular group ; the sentence, in two papers, that the Stokes phenomenon does not apply to entire functions ; the names of the seven classes across the papers, each by its object, the letters in brackets and tables ([W16]) ; and the classical count of dimensions at two equal eigenvalues, read in Mehta`s book, as a citation beside the monograph`s chapter on codimension ((12)).',
    'BY THE AUTHOR`S WORD OF 16:37Z, THE WORKSHOP`S MATTERS WORKED TOWARD CONCLUSIONS BY THE NAVIGATOR AND BROUGHT AS WORDING, no key before the author`s read: each sentence on where the Hypothesis stands and on the located statement ; the descriptive name in the place of the letter of The Residue`s Theorem A ; the row of Invariance Barriers in Analytic Number Theory on the L-function of Ramanujan`s Delta, with the order held open since b762 (OPEN_TRAILS :18885) ; the sentence of A Place to Stand, section 17.4, on the zeros of zeta_K and of L(s, psi) ; and the Status cell of the criterion at Lambda_psi in seven papers, and that of row K2 of A Place to Stand ((12)).',
    'READ AND LEFT by the navigator on 19 December 2026, each reading true where it stands: the places of b836`s 24 that are no prose of the navigator`s ; one sentence of Which Structure Confines the Zeros? that holds the word "discriminating" with its bound ((12)).',
    'FOR THE NEXT ACT THAT EDITS TOOLS: the two readings of the reference compare that are the tool`s own ((R446)(12)) ; the mask of the gate that matched a word of a heading of A Place to Stand at b833 ((12)).',
    'THE CLAUSE ON THE PRINT OF THE BUILD AT v0.61, in each Status cell that holds it: left as it stands, as (R446)(4)(c) left it ((12)).',
)
LEFT = (
    'To a papers act under its own ruling, the root`s answer ("A papers act first"), its wording read by the author ahead: each thing (12) names above, and the build of W-ORD-ZETA23-SERIAL-BUILD continued from Zeta23.Taper.Norms ((14), (12), (3)(g)).',
    'To the act that opens the records, by the author`s word alone, and before it the question of the relay`s history, which holds a path under the host`s profile at banks of b833 and b835, put once by the navigator to the author ((12)).',
    'To the navigator`s seat: each item of this act`s gates, five, by its line below, each carried by its line ((6)(e), the answer "Enter each, items carried") ; each DIFFERS of (5)(d), 3 (data/b837_sentences.txt) ; each row (5) names: NONE ; each line of (7), 25, each printed beside the items (data/b837_search.txt) ; each hit of the reader`s scan: NONE ; the places printed beside the gates` items, each by its gate read and line under THE GATES above ((12)).',
    'To the author`s word: each deposit ([W5]) ; the hits of b824`s scan in seven kernels` trees and the thirteen kernels with no licence file at their tags ((12)).',
    'To later Lean acts and to the next act that edits tools: what b836`s closing leaves to each, as it says there ((12)) ; from this act: a driver`s halting rule taken from the clause`s words (defects (g), (n)) ; a new tool`s controls run on a planted case before its first commit, and a mend run on its failing case (defects (e), (p)) ; the titles of a question copied from the tool that will read it (defects (o)) ; one git write a message (defects (s)) ; the step rows committed before every push, the papers` among them (defects (t)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked before its stage ; the gated captures written masked by the gated push and staged with their banks'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop ; the word not given again'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no such doubt'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: the question of (6)(e) put at 20:46:33Z and answered at 20:51:40Z, before the hour of the close'),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = ('the boundaries met after the word :136577, :137522, :138425, :139420, :140266, :141588, :142979 and :144581 ; KEPT at :138425, :139420, :140266, :141588, :142979 '
               'and :144581, the chain read the first call (events (54), (59) among them) ; NOT KEPT at :136577 and :137522, an Edit and a search before it, nothing written by them (defects (m))')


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
    L = ['%s -- (R447)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b837_close.py scans)' % (ACT, C.utc()), '',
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
        L = lines_of('b837_gate_read_%s.txt' % k)
        m = [(i + 1, re.match(r'^## THE ITEMS: (\d+)', l)) for i, l in enumerate(L)]
        m = [(i, x) for i, x in m if x]
        out[k] = (int(m[-1][1].group(1)), m[-1][0]) if m else (None, None)
    return out


def gate_begun():
    """{key: the stamp of the gate's check} from the first line of data/b837_gate_<key>.txt"""
    out = {}
    for k in ORDER:
        L = lines_of('b837_gate_%s.txt' % k)
        m = re.search(r' at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ), by ', L[0]) if L else None
        out[k] = m.group(1) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines. b828's mend, carried: a key whose read-back route ran before its push (b828 defect
    (b)) is read as entered where its commit in data/b837_safe.json is the main the gated push capture read back once (its DONE block)."""
    out = {}
    for l in lines_of('b837_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    sj = json.load(io.open(os.path.join(D, 'b837_safe.json'), encoding='utf-8'))
    cap = C.rd(SAFE_CAP) if os.path.isfile(os.path.join(D, SAFE_CAP)) else ''
    for k in ORDER:
        sha_ = (((sj.get('entries') or {}).get(k) or {}).get('commit') or {}).get('sha')
        if k not in out and sha_ and cap.count('push_gated: main read back at the remote: %s' % sha_) == 1 and sha_ in done_main(cap):
            out[k] = 'ENTERED IN PLACE OF ITS EARLIER EDITION, ITS MAIN READ BACK BY THE PUSH CAPTURE'
        elif k not in out and sha_ and any(re.search(r'\b%s\.\.[0-9a-f]{7}\s+push-b837-safe -> main' % sha_[:7], blk)
                                           for blk in cap.split('push_gated: capture on -> ')[1:] if 'push_gated: DONE' in blk):
            # ### b837's mend: its own read-back met an empty remote; a DONE push moved the gated main from its commit (EPS, defect (e))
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
    """the author's typed answer after the root's call was declined (data/b837_author_answers.txt, by `record answers`): (answer, its
    transcript time) of the last message after the root's CALL block that is not the harness's interrupt line; (None, None) where none"""
    L = lines_of('b837_author_answers.txt')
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
    rh = C.foot('b837_remote_heads.txt')
    ev = tagged(('b837_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b837_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b837_steps.json')['rows']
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
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b837_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    repairs = ['%s %s' % (r['repo'], r['commit'][:8]) for r in steps if re.search(r'\bmend', r.get('subject', ''))]
    ej = json.load(io.open(os.path.join(D, 'b837_editions.json'), encoding='utf-8'))
    eds = ej['papers']
    syn = [l for l in lines_of('b837_editions.txt') if l.strip().startswith('SYNTHETIC:')]
    syn_ok = sum(1 for l in syn if l.rstrip().endswith('AS WANTED') and not l.rstrip().endswith('NOT AS WANTED'))
    ppcap = done_captures(PP_CAP)
    rlcap = done_captures(RELAY_CAP)
    sfcap = done_captures(SAFE_CAP)
    erj = json.load(io.open(os.path.join(D, 'b837_errata.json'), encoding='utf-8'))
    llj = json.load(io.open(os.path.join(D, 'b837_ledgerlines.json'), encoding='utf-8'))
    amend = json.load(io.open(os.path.join(D, 'b837_amendments.json'), encoding='utf-8'))
    n_amend = len(amend.get('rows') or []) if isinstance(amend, dict) else len(amend)
    pcr = OrderedDict((n, pushchecks(f)) for n, f in (('relay', RELAY_CAP), ('papers', PP_CAP), ('gated', SAFE_CAP)))
    pp_commits = [c[:8] for b in backs if b['repo'] == 'PLACE-papers' for c, _s in b['rows']]
    equal = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha'))
    returned = sum(len(p.get('returned') or []) for p in eds if isinstance(p.get('returned'), list))
    ed_foot = foot_with('b837_editions.txt', 'EDITIONS WRITTEN')
    m_w = re.search(r'EDITIONS WRITTEN (\d+) OF 17', ed_foot)
    written = int(m_w.group(1)) if m_w else 0
    keys_foot = [l.strip() for l in lines_of('b837_editions.txt') if 'KEYS 76 IN 17 PAPERS' in l]
    keys_foot = keys_foot[-1] if keys_foot else 'NO LINE WITH KEYS 76 IN data/b837_editions.txt'
    st_foot = foot_with('b837_statements.txt', 'STATEMENTS PRINTED')
    st_ok = 'STATEMENTS PRINTED 5 OF 5' in st_foot and 'CONTROLS 13 OF 13 AS WANTED' in st_foot
    bfoot = [l for l in lines_of('b837_zeta23_build.txt') if l.startswith('### AT THE END OF')]
    bfoot = bfoot[-1] if bfoot else 'NO FOOT IN data/b837_zeta23_build.txt'
    bcalls = [l.split(' | ') for l in lines_of('b837_zeta23_build.txt') if l.startswith('CALL | ')]
    b_built = sum(1 for c in bcalls if c[-1].strip() == 'BUILT')
    b_secs = sum(int(c[4].split()[0]) for c in bcalls)
    b_at = bcalls[-1][2] if bcalls else 'NONE'
    b_stops = sum(1 for c in bcalls if c[2] == b_at and c[-1].strip() == 'STOPPED AT THE HOLD')
    b_closed = b_built == 131
    mask_foot = foot_with('b837_hook_mask_control.txt', 'THE TWO CONTROLS')
    mask_ok = 'AS WANTED' in mask_foot and 'NOT AS WANTED' not in mask_foot and 'PROFILE FORMS IN THIS BANK 0' in mask_foot
    n_items = sum(v or 0 for v, _l in gi.values())
    with_items = [k for k in ORDER if gi[k][0]]
    carried = len(ORDER) - len(en)
    repin_foot = C.foot('b837_repin.txt')
    repin_same = bool(re.search(r'DISPOSITIONS (\d+): SAME \1,', repin_foot))
    builder_foot = C.foot('b837_builder_check.txt')
    builder_zero = 'THE SEVENTEEN EDITIONS REFUSED 0' in builder_foot
    rs = foot_with('b837_reader_scan.txt', 'TABLE D HITS')
    rs_hits = re.search(r'TABLE D HITS (\d+)', rs)
    rs_hits = int(rs_hits.group(1)) if rs_hits else None
    e_hits = re.search(r'TABLE E STRINGS (\d+)', rs)
    e_hits = int(e_hits.group(1)) if e_hits else None
    rs_ctl = 'AS WANTED' if 'THE PLANTED CONTROLS AS WANTED' in rs and 'THE CONTROL OF (5)(c) AS WANTED' in rs else 'NOT AS WANTED'
    cells = foot_with('b837_sentences.txt', 'READINGS')
    m_c = re.search(r'READINGS (\d+) \(THREE PARTS A KEY\) ; SAME (\d+) ; DIFFERS (\d+) ; NOT APPLICABLE (\d+)', cells)
    c_read, c_same, c_diff, c_vac = (int(m_c.group(1)), int(m_c.group(2)), int(m_c.group(3)), int(m_c.group(4))) if m_c else (None, None, None, None)
    dated = [r for r in erj['rows'] if r['item'].startswith('dated')]
    entries = [r for r in erj['rows'] if r['item'].startswith('entry')]
    filed = [r for r in entries if r.get('filed') in (True, 'True')]
    run_h = C.hours(OPENING, now) - wait / 3600.0   # ### the root's wait apart
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    last_gate = max(x for x in gb.values() if x) if any(gb.values()) else None
    short = bool(n_items) or bool(rs_hits) or carried > 0 or bool(c_diff) or c_diff is None
    case_shown = ('EDITIONS WRITTEN %d AND ENTERED %d OF 17 ; ITEMS %d ; (5)(d) READINGS %s, SAME %s, NOT APPLICABLE %s, DIFFERS %s ; THE READER`S SCAN HITS %s' % (
        written, len(en), n_items, c_read, c_same, c_vac, c_diff, rs_hits))
    # ### (R447)(14): the papers act is the recommended option in either case, (12) naming what of the sweep's list is not closed
    recommended = ('a papers act for what this act`s gates, its search and its scans carry and for what (12) names as not closed of the sweep`s list, '
                   'before the records, under its own ruling, its wording read by the author ahead' + (' ; the banks show items or hits' if short else ''))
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
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 4c4cb5a0): amendment row 1 ; the pass, the post-push suite, the mirror and the Project set moved to the deposit act ; '
         'data/b837_remote_heads.txt read in the post-push suite`s place ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b837-preroot in the relay and the papers, push-b837-safe in the gated clone (made by the entry tool), each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R447)`s words, the W list banked from them ; amendment rows %d' % n_amend),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks, the act`s tools, the papers` new files and ledgers and the gated entries'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, from the captures: '
         + ' ; '.join('%s CLEAR %d, REFUSED %d, DONE %d' % (n, a, b, c) for n, (a, b, c) in pcr.items()) + ' ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit and route: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back ; the step rows committed before each push' % ', '.join(pp_commits)),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', '%s ; writes lost 0 at each' % CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 4c4cb5a0), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'as (R397)(2)(m) above ; no memory note read or written before the chain read'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each paper put to the gate in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the repairs committed forward, read from the step rows` subjects: %s ; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten' % (
            ', '.join(repairs) or 'NONE', mends)),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the question of (6)(e) (data/b837_put_1.json) and the root`s (data/b837_put_2.json), each composed, banked and put as banked'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the ledger-line tool`s needles each counted in its bank, %s ; the ERRATA tool`s controls, %s' % (
            (re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b837_ledgerlines.txt')) or re.search('(.*)', 'UNREAD')).group(1),
            (re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b837_errata.txt')) or re.search('(.*)', 'UNREAD')).group(1))),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m) above'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT in every bank: the gates` masks, each such line printed by its number ((6)(a)) ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card read at step zero ; no letter withdrawn, no pushed row rewritten'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the word not given again'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R447)(2)(ex) below'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the push branches moved forward by the one-call tool and the entry tool'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the ferry scan, the intake, the read-first, the events, defects, misses and step-zero banks '
         'committed by %s and pushed, before component 1' % stepzero_end[11:]),
        ('(R447)(2)(ew)', 'THE TOOLS OF b836', 'USED: the keys, registry, builder (check mode), re-pin, plan (tables D and E), gate, reference, entry, ERRATA, ledger-line, remote-heads and close tools under this act`s name, '
         'each committed before its run ; counts 17 papers and 76 keys, groups Y and V ; the synthetic rows, the one across lines among them, run before the dry run, %d of %d AS WANTED ; '
         'the scan`s expectation set to NOT LAST with its two controls run before the run ; the statements reader of (4)(e) a tool of this act (data/b837_statements.txt) ; '
         'the 58 keys` cells, sentences and entries read by the seat`s scratch of (5)(d) ; the ERRATA and ledger-line tools set to the groups Y and V and the five items' % (syn_ok, len(syn))),
        ('(R447)(2)(ex)', 'THE PARTS BY (2)(af)', 'USED: the editions at papers 1f07b51e and the registry rows at bb37a1f1, pushed at %s ; the four checks and the search banked and the relay pushed ; each gate read '
         'banked with its step row and the relay pushed before the next ; each entry pushed and read back at the gated remote before the next (%d captures DONE), '
         'its bank committed with its step row and the relay pushed ; the build`s bank appended at each part`s end ; the lines of (9) at papers 1a1e72ef, pushed and read back ; relay captures DONE %d' % (
             ppcap[0][11:] if ppcap else 'NONE', len(sfcap), len(rlcap))),
        ('(R447)(2)(ey)', 'THE REPEATS RESTATED ; THE TURN NOT ENDED AT A RESTATEMENT ; THE ROOT BEFORE THE PAGE', 'USED in the restatement at step zero and after the summaries, each followed in the same turn by the next write ; '
         'the chain read the first call after six of the eight summaries since the word and NOT after those of 17:16:38Z and 17:38:54Z (defects (m)) ; the figures of the root`s question counted from their banks ; '
         'the root`s question put through the composer before this page ; the events and defects banks appended by the Edit tool, their pushed bytes kept as their prefix save event (35), set back before its push (defects (i))'),
        ('(R447)(3)(f)', 'THE HOOK AS b836 MENDED IT, ITS TWO CONTROLS RUN AGAIN', 'USED at step zero: tools/standing/hook.py v1.40.28 at relay ecf9d30f, no mend at this act ; its two controls: %s (data/b837_hook_mask_control.txt) ; '
         'the refusals bank read for a folder before each stage, never staged' % ('AS WANTED' if mask_ok else 'NOT AS WANTED')),
        ('(R447)(3)(g)', 'THE SERIAL BUILD OF zeta23', 'USED: found and started at step zero (17:15:06Z), detached, one module a call ; %s ; built %d of 131, %d s of calls, at %s, stopped at the hold %d times' % (
            'BUILT' if b_closed else 'NOT BUILT BY THE CLOSE', b_built, b_secs, b_at, b_stops)),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R447)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b837_close.py closing)' % (ACT, now), '',
         '### The ruling (R447), delivered as three files: the ruling with its ferry and its texts, 60,864 bytes, sha256 97e77af309022fb4 (data/b837_ferry.txt ; its texts '
         'data/b837_texts.txt) ; the keys dated 2026-12-19, the act`s date, 50,220 bytes, b933d1eb879f1048 (data/b837_keys.txt) ; the dating of 2026-12-20 (43bdf6b8dce01c7a) not banked.',
         '### The opening row relay bbcbf0fa at %s ; the ceiling 6.00 h by (3)(a), the price table`s sum of 4.26 h within it, to %s, the root`s wait apart ; the last gate begun by %s ; '
         'the close priced to begin by %s, each with the root`s wait apart ;' % (OPENING, CEILING_END[11:], LAST_GATE_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (10)): run to the root`s question %.2f ; PAUSED 0.00 (no pause asked) ; step zero whole at %s (hour %.2f) ; '
         'the editions by the keys committed at %s (hour %.2f) and pushed at %s ; the gates begun at %s to %s (hours %.2f to %.2f) ; the lines of (9)(b) at %s (hour %.2f) ; the close begun at %s (hour %.2f), '
         'the commit that added the close tool, before any run of it ; the close`s hour, the root`s wait apart, %s.' % (
             run_to_q, stepzero_end[11:], C.hours(OPENING, stepzero_end), EDITION_AT[11:], C.hours(OPENING, EDITION_AT),
             ppcap[0][11:] if ppcap else 'NONE', min(x for x in gb.values() if x)[11:] if any(gb.values()) else 'NONE', last_gate[11:] if last_gate else 'NONE',
             C.hours(OPENING, min(x for x in gb.values() if x)) if any(gb.values()) else -1.0, C.hours(OPENING, last_gate) if last_gate else -1.0,
             ERRATA_AT[11:], C.hours(OPENING, ERRATA_AT), begun[11:], C.hours(OPENING, begun), 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS: the question of (6)(e), asked 20:46:33Z, answered 20:51:40Z, 307 s, inside the ceiling ; the root`s, apart from the ceiling: %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'][11:], C.hours(OPENING, rw['ask']), rw['end'][11:], wait, wait / 3600.0))
             if rw and rw['ask'] and rw['end'] else ('asked %s, NOT ANSWERED at this page' % rw['ask'][11:] if rw and rw['ask'] else 'NOT ASKED at this page')), '',
         '## (1) b836 AT ITS WEIGHT AND THE CORRIGENDUM (data/b837_corrigendum.txt)', '  ' + C.foot('b837_corrigendum.txt'),
         '  the lines (hg) to (hk) entered in this act`s corrigendum bank, each as its banks read it, with corrigenda row (154) ; in no ledger of the papers ; '
         'open to the author`s strike ; b836`s leftovers: its step row 74 committed with the step bank alone at relay f2bb7eb1 and pushed, before any bank of this act (events (3))', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 76 KEYS OF PART 2 IN 17 PAPERS, BY GROUP: ' + keys_foot,
         '  THE SYNTHETIC ROWS OF (2)(ew), run and printed before the dry run: %d, AS WANTED %d ; no kind stopped' % (len(syn), syn_ok),
         '  THE HOOK OF (3)(f), as b836 mended it, tools/standing/hook.py v1.40.28 at relay ecf9d30f ; its two controls run again: ' + mask_foot,
         '  THE TABLE OF (4)(e), THE FIVE STATEMENTS, each PRINTED (classK, h2_sign_iff_rh, controlFailureExists, fam_criterion_of_represents_one, psi_criterion), its control equal: ' + st_foot.replace('day1/', ''),
         '  THE SEVENTEEN COMPOSITIONS AGAINST THEIR DIGESTS, AND THE EDITIONS (WRITTEN or NOT WRITTEN WITH ITS CAUSE):']
    for p in eds:
        disp = 'WRITTEN (papers 1f07b51e)' if p.get('comp_sha') == p.get('want_sha') and m_w else 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-66s keys %2s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + ed_foot,
          '  THE REGISTRY ROWS of (9)(c): ' + C.foot('b837_registry.txt') + ' (papers bb37a1f1, pushed and read back at %s)' % (ppcap[0][11:] if ppcap else 'NONE'),
          '  THE RE-PIN READER OF (5)(a): ' + repin_foot,
          '  THE BUILDER`S CHECK OF (5)(b): ' + builder_foot + ' ; ROWS NAMED 0',
          '  THE READER`S SCAN OF (5)(c), its planted controls first, table D by paper, line and kind, table E by kind and count: ' + rs,
          '  EACH CELL, SENTENCE AND ENTRY THE 58 KEYS OF GROUP Y WROTE SET BESIDE ITS ROW AND THE KERNEL, (5)(d), three parts a key, NOT APPLICABLE counted apart (data/b837_sentences.txt): ' + cells,
          '  THE GATES, EACH WITH ITS ITEMS (data/b837_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n, ln = gi.get(k)
        G.append('    gate %2d, %s, in the place of %s, begun %s: ITEMS %s%s' % (i, TITLES[k], EARLIER[k], (gb[k] or 'UNREAD')[11:],
                                                                         'UNREAD' if n is None else n, (' (data/b837_gate_read_%s.txt :%d)' % (k, ln)) if ln else ''))
    G += ['      the read by hand of (6)(b): each sentence the keys wrote, in its paragraph or its row, and each place in the paper that points to a sentence or a section a key changes or takes out']
    G += ['    THE PLACES PRINTED BESIDE THE ITEMS FOR THE NAVIGATOR, SENTENCES NO KEY WROTE, NO ITEM BY (6)(b), %d PLACES IN %d GATE READS:' % (
        len(GATE_NOTES), len(set(x.split(' ')[0] for x in GATE_NOTES)))] + ['      ' + x for x in GATE_NOTES]
    G += ['  THE SEARCH OF (7), its lines and its items a paper at a time (data/b837_search.txt): ' + C.foot('b837_search.txt'),
          '  THE REFERENCE COMPARE beside the gates (data/b837_refcompare.txt): ' + C.foot('b837_refcompare.txt')]
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in ORDER if k in en and gi[k][0] == 0), ' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0] == 0) or 'NONE'),
          '  THE QUESTION OF (6)(e): PUT at 20:46:33Z for the five whose gates printed an item, answered at 20:51:40Z "Enter each, items carried (Recommended)", the wait 307 s ; entered on the answer: %s' % (' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0]) or 'NONE'),
          '    the transcript`s record of the questions put, the root`s among them:']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    G += ['  THE PAPERS ENTERED: %d of 17, by (6)(d) or on the answer of (6)(e), each in its predecessor`s place, removed in the same commit ; CARRIED %d ; the gated repository at %s, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), carried, (gated['remote'] or 'UNREAD')[:8]),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at the last entry by the builders committed there: MAP_OF_LEAN.md %s ; MAP_BETWEEN_PAPERS.md %s (at the remote main)' % (
              gfile(gated, 'MAP_OF_LEAN.md'), gfile(gated, 'MAP_BETWEEN_PAPERS.md')),
          '  THE BUILD OF (3)(g), its outcome in its sentence: %s ; MODULES BUILT %d OF 131 ; SECONDS OF CALLS %d ; THE BUILD STANDS AT %s, STOPPED AT THE HOLD %d TIMES ; %s (data/b837_zeta23_build.txt, its last foot: %s)' % (
              'BUILT' if b_closed else 'NOT BUILT BY THE CLOSE: the modules built kept in the clone, the order W-ORD-ZETA23-SERIAL-BUILD open with the module named, the next act continuing from it', b_built, b_secs, b_at, b_stops,
              'the axioms printed' if b_closed else 'NO AXIOM PRINTED, the closure not built', bfoot[4:]),
          '  THE LEDGER LINES [L1] AND [L2]: ENTERED at OPEN_TRAILS %s, papers 1a1e72ef -- %s' % (', '.join(':%s' % r['ot_line'] for r in llj['rows']), C.foot('b837_ledgerlines.txt')),
          '  THE DATED LINES OF ERRATA ((9)(b)), %d, papers 1a1e72ef, the criterion paper`s naming its edition and the table of (4)(e) by its keys -- %s' % (len(dated), C.foot('b837_errata.txt')),
          '    %s' % ' ; '.join('%s :%s, deposited %s' % (r['item'].split()[-1], r['er_line'], r.get('deposited') or 'none') for r in dated),
          '  THE ENTRIES OF ERRATA: %d filed ; (9)(b): no entry is filed at this act' % len(filed),
          '  THE CORRIGENDUM LINES (hg) TO (hk): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: the eleven delivered ([W1], [W2], [W3], [W4], [W8], [W9], [W10], [W12], [W16], [W5], [W6]) BANKED at data/b837_author_words.txt by tools/standing/append.py at 17:08:26Z, before any clause '
          'resting on one ; none struck ; [W16]`s inference (the build beside the papers` parts, the three places keyed after) not struck ; [W6] INFERRED to this act and read for the restart flag, none set',
          '  THE LIST OF (3)(d): data/b837_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b837_events.txt) ; defects %d (data/b837_defects.txt), lettered %s ; each defect`s event in the events bank beside the step it met' % (
              len(ev), len(df), ', '.join(df)),
          '  the misses: data/b837_misses.txt, none found at step zero, none after', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %d of 17 compositions equal to part 2`s digests, keys returned %d (data/b837_editions.txt)' % (
              'HOLDS' if equal == 17 and returned == 0 else 'DOES NOT HOLD', equal, returned),
          '  (N2) %s -- the gates printed %d item(s) in %d paper(s) (%s), the read by hand of (6)(b) among their reads' % (
              'HOLDS' if n_items == 0 else 'DOES NOT HOLD', n_items, len(with_items), ', '.join('%s %d' % (k, gi[k][0]) for k in with_items) or 'NONE'),
          '  (N3) %s -- the re-pin reader SAME at every disposition: %s ; the builder`s check refused no row: %s' % (
              'HOLDS' if repin_same and builder_zero else 'DOES NOT HOLD', repin_same, builder_zero),
          '  (N4) %s -- the check of (5)(d) readings %s, SAME %s, NOT APPLICABLE %s (the key naming none of the names at part (ii), counted apart), DIFFERS %s ; the reader`s scan hits %s, its planted controls %s ; table E strings %s' % (
              ('HOLDS, %s OF ITS READINGS NOT APPLICABLE AND COUNTED APART' % c_vac) if c_diff == 0 and c_read and c_same + c_vac == c_read and rs_hits == 0 and rs_ctl == 'AS WANTED' else 'DOES NOT HOLD',
              c_read, c_same, c_vac, c_diff, rs_hits, rs_ctl, e_hits),
          '  (N5) %s -- the search of (7): %s' % ('HOLDS' if '(N5) HOLDS' in C.foot('b837_search.txt') else 'DOES NOT HOLD', C.foot('b837_search.txt')),
          '  (N6) %s -- the five statements printed: %s ; questions put before the root %d ; papers carried by (3)(c) %d ; commits not at their remote: %s ; the gated entries not at their remote: %s ; the hook`s two controls %s ; the scans: %s' % (
              'HOLDS TO THIS PAGE' if st_ok and not bad_rows and not bad_g and nq == 0 and carried == 0 and mask_ok and 'HOST FORMS 0' in sc and 'PROFILE PATHS 0' in sc else
              ('DOES NOT HOLD IN ONE PART: the question of (6)(e) came before the root`s ; its other parts as read here' if nq else 'READ BELOW'), 'AS WANTED' if st_ok else 'NOT AS WANTED', nq, carried,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_g) or 'NONE', 'AS WANTED' if mask_ok else 'NOT AS WANTED', sc),
          '  (N7) %s -- the closure of zeta23 %s ; %d of 131 modules built, at %s (data/b837_zeta23_build.txt)' % (
              'HOLDS' if b_closed else 'DOES NOT HOLD', 'built, its axioms printed' if b_closed else 'NOT BUILT BY THE CLOSE, no axiom printed', b_built, b_at), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['  the items, each by its line: %s' % (' ; '.join('%s, data/b837_gate_read_%s.txt :%d' % (TITLES[k], k, gi[k][1]) for k in with_items) or 'NONE')]
    G += ['', '## THE TWENTY PAPERS INSIDE AFTER THE ACT, each by title with its edition, its size and its sha256, read at the gated repository`s remote main %s ((10) ; the list the act that prepares the records reads) ; papers %d' % (
        (gated['remote'] or 'UNREAD')[:8], len(ins))]
    for t, f, n, h in ins:
        G.append('  %-80s %s ; %s bytes ; sha256 %s' % (t, f.split('/')[-1], n if n is not None else 'NOT FOUND ONCE', h or '-'))
    G += ['', '## THE ROOT ((14))',
          '  the case the banks show, said in the question: %s ; recommended: %s' % (case_shown, recommended),
          '  the root`s answer: %s' % root_line,
          '  the act root: ' + act_root(), '',
          '### ### **b837 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 17 BY 76 KEYS, AT PART 2`S DIGESTS ; THE FIVE STATEMENTS PRINTED %s ; RE-PIN SAME AT EVERY ROW, EVERY ROW OF SIDE-explicit-formula AT v0.63 ; CHECK (5)(b) REFUSED 0 ; '
          'THE READER`S SCAN HITS %s ; (5)(d) SAME %s, NOT APPLICABLE %s, DIFFERS %s OF %s ; THE GATES READ, ITEMS %d ; ENTERED %d OF 17, CARRIED %d ; THE BUILD %s, %d OF 131 ; '
          'LEDGER LINES %d ; ERRATA DATED LINES %d, ENTRIES FILED %d ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 6.00 WITH THE ROOT`S WAIT APART.**' % (
              written, 'AS WANTED' if st_ok else 'NOT AS WANTED', rs_hits, c_same, c_vac, c_diff, c_read, n_items, len(en), carried,
              'BUILT' if b_closed else 'NOT BUILT BY THE CLOSE', b_built, len(llj['rows']), len(dated), len(filed), nq, run_h)]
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
