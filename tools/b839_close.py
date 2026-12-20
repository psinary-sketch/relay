# -*- coding: utf-8 -*-
"""tools/b839_close.py -- b839, (R449)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b839's own: carried from tools/b837_close.py (data/b839_carry_close.txt) and set by scratch splice_close839.py at the close: the constants
to b839's opening row, ceiling and hours (data/b839_price.txt) ; the texts of (11) and (12) for (R449) ; closing() written for this act on the
carried helpers, each figure read from its bank: 17 papers by 266 keys, groups Z and V, [S], (3)(g) read equal, 17 entered, the lines of (9) carried.
the clauses (2)(ew), (ex), (ey) and (3)(g); (12) as (R449) names it. The words below are b836's as carried.

b835's close (tools/b835_close.py) carried under this act's name by tools/standing/carry.py ((R449)(2)(et), "the close"; b835 -> b839,
R445 -> R449, --shifted) and set by hand (Edit): b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used
unchanged in what they read, with its act-level names set to this act's at import; b839's keys tool read for its identifiers alone. The
scans() route is b835's unchanged. Its history before b839 stands in tools/b835_close.py's docstring.

CHANGED AT b839 FROM b835's (carried by tools/standing/carry.py --shifted, data/b839_carry_close.txt; set by the Edit tool): twenty papers
by 439 keys in part 2's order, groups X, S, R and V (22, 34, 362 and 21); the check of (5)(d) from data/b839_sentences.txt's foot (the 22
keys of group X, 66 readings, NOT APPLICABLE read apart); each gate's items from its read's line "## THE ITEMS: N" (0 at each); each
entered by (6)(d), no question of (6)(e) put; the editions at papers d201d15d, the registry rows at dec20483 and the lines of (9) at
a55db3ad and 2b61965a; the hook's mend of (3)(f) with its two controls; the hours from this act's price table (8.00 h, the close by hour
7.38, 11:24:01Z, the root's wait apart); the clauses of (2) as (R449)(2) names them, (et), (eu) and (ev). Committed before any run.

  python -X utf8 -u tools/b839_close.py scans dry|bank
  python -X utf8 -u tools/b839_close.py closing dry|write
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
import b839_worklist as K   # noqa: E402
import b839_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b839_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER, TITLES: the twenty papers and their editions)
import b790_close as C      # noqa: E402

ACT = 'b839'
NL = '\n'
OPENING = '2026-12-20T05:20:51Z'        # ### b839: the opening row, step 1 (relay 0eeafa76)
CEILING_END = '2026-12-20T14:55:39Z'    # ### 9.58 h by (3)(b), the price table's sum, the root's wait apart (data/b839_price.txt)
LAST_GATE_BY, CLOSE_BY = '2026-12-20T11:20:51Z', '2026-12-20T13:55:03Z'   # ### data/b839_price.txt: hours 6.00 and 8.57, the root's wait apart
KEYS_AT = '2026-12-20T06:33:44Z'        # ### the editions by the keys, committed at papers 434aa661 (step 12)
EDITION_AT = '2026-12-20T06:33:44Z'     # ### the editions committed, papers 434aa661
ERRATA_AT = None                        # ### b839: the lines of (9) NOT MADE, carried by the closing (the ceiling)
SCANS = 'b839_close_scans'
CLOSING = 'b839_closing.txt'
HOOK_BANK = 'data/b839_hook_refusals.txt'
GATED_AT = '494fbfdc'   # ### b839: the gated repository's main at the act's start ((R449)'s scope read)
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b839_relay_push-b839-preroot_push_out.txt'
PP_CAP = 'b839_PLACE-papers_push-b839-preroot_push_out.txt'
SAFE_CAP = 'b839_Leveled-Foundations-Safe_push-b839-safe_push_out.txt'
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
        L = io.open(os.path.join(D, 'b839_gate_read_%s.txt' % k), encoding='utf-8').read().split('\n')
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
            out.append('%s (data/b839_gate_read_%s.txt :%d) %s' % (k, k, i + 1, l[5:].strip()[:260]))
    return out


GATE_NOTES = tuple(gate_notes())
NOT_TAKEN = (
    'Any record at Zenodo, its page, its metadata or its files ; any kernel, tag or print of this programme`s own ; any build of a module ((12), (15)).',
    'WORDED BY THE NAVIGATOR PAST THE AUTHOR`S READ AND KEYED HERE, strikeable: the eight things (4)(c) names, and the five keys of the two thirds ((12), (4)(c)).',
    'LEFT WITH THEIR REASON: the two citations with no reference line (Index Arity at the Critical Line, of Connes and Consani ; Paths to the Critical Line, of a computation of 2015), each source unread ; the inputs of the order at OPEN_TRAILS :18885 this act does not enter (the cubic field of least discriminant and the form of weight one as two database pages give them ; the identity through a Hauptmodul) ; the corroboration at the primes to 3000, cited by no key ; the clause on the print of the build at v0.61, left as it stands ; the ten places of b837 that are no prose of the navigator`s and that no wording part worded ((12)).',
    'FOR THE NEXT ACT THAT EDITS TOOLS: the two readings of the reference compare that are the tool`s own ((R446)(12)) ; the mask of the gate that matched a word of a heading of A Place to Stand at b833 ((12)).',
)
LEFT = (
    'THE LINES OF (9), NOT MADE AT THIS ACT, the ceiling their cause: the wait of the question of (6)(e), 3.67 h inside the ceiling ((3)(a)), left 0.34 h to the hour the close must begin, and the author`s word at 13:46Z ("go on") took the close before them: (9)(a) [L1] to OPEN_TRAILS ; (9)(b) the dated lines of ERRATA for the seventeen editions, those of A Place to Stand, The Instructions, The Pair and The Third Identity Element saying the earlier editions gave the law under the whole modular group ; (9)(d) [L2] to W-ORD-EPSTEIN-CLASSICAL ; (9)(e) [L3] to W-ORD-ZETA23-SERIAL-BUILD, in the sentence READ, THE AXIOMS EQUAL (data/b839_zeta23_axioms.txt :28) -- each to the next act, by the texts of data/b839_texts.txt as delivered. The registry rows of (9)(c) were MADE at component 1 (papers 0a39e263).',
    'FOR THE NAVIGATOR`S SEAT, BEFORE THE RECORDS: a whole read of each of the twenty at the editions this act leaves inside ; each item of this act`s gates, five, by its line below, each carried by its line ((6)(e), the answer "Enter each, items carried") ; each DIFFERS of (5)(d), 4 (data/b839_sentences.txt) ; each line of (7) printed (data/b839_search.txt) ; each hit of the reader`s scan: NONE ; the places printed beside the gates` items, each by its gate read and line under THE GATES above ((12)).',
    'FOR A LEAN ACT AFTER THE PAPERS, by the author`s word of 21:20Z: the written derivation that three of the kernel`s conditions on the theta kernel determine it, on one named premise, after a second reader has read the page ; the same derivation tried at the control`s theta function ; the open order on the transformation stage (OPEN_TRAILS :20617) ((12)).',
    'TO THE ACT THAT PREPARES THE RECORDS, by the author`s word alone: the refresh of the deposit`s banks and the entries of ERRATA owed on the deposited monograph ; the relay`s history standing by the author`s answer of 20:49Z, option (1) ((12)).',
    'TO THE AUTHOR`S WORD: each deposit ([W5]) ; the hits of b824`s scan in seven kernels` trees and the thirteen kernels with no licence file at their tags ((12)).',
    'FROM THIS ACT`S DEFECTS, to the next act: the chain read and the restatement first after a summary (defects (b) and its repeats) ; a figure in a question counted from its bank before the composer runs (defects, the miscount of put 1) ; fold.py run without -I, its self-import refusing under -I.',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push captures read masked before their stage ; the gated captures written masked by the gated push and staged with their banks'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED: the lines of (9) and the hour of the close, the author`s word at 13:46Z taking the close ; an event'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: the question of (6)(e) put at 09:45:38Z and answered at 13:25:48Z, before the hour of the close'),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = ('the boundaries met after the word, each with the chain read by scratch chainhead839.py ; the chain read and the restatement NOT the first calls after the summaries of 05:17:57Z and 09:04:33Z (defects (b) and its repeat), writes lost 0 at each')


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
    L = ['%s -- (R449)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b839_close.py scans)' % (ACT, C.utc()), '',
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
        L = lines_of('b839_gate_read_%s.txt' % k)
        m = [(i + 1, re.match(r'^## THE ITEMS: (\d+)', l)) for i, l in enumerate(L)]
        m = [(i, x) for i, x in m if x]
        out[k] = (int(m[-1][1].group(1)), m[-1][0]) if m else (None, None)
    return out


def gate_begun():
    """{key: the stamp of the gate's check} from the first line of data/b839_gate_<key>.txt"""
    out = {}
    for k in ORDER:
        L = lines_of('b839_gate_%s.txt' % k)
        m = re.search(r' at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ), by ', L[0]) if L else None
        out[k] = m.group(1) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines. b828's mend, carried: a key whose read-back route ran before its push (b828 defect
    (b)) is read as entered where its commit in data/b839_safe.json is the main the gated push capture read back once (its DONE block)."""
    out = {}
    for l in lines_of('b839_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    sj = json.load(io.open(os.path.join(D, 'b839_safe.json'), encoding='utf-8'))
    cap = C.rd(SAFE_CAP) if os.path.isfile(os.path.join(D, SAFE_CAP)) else ''
    for k in ORDER:
        sha_ = (((sj.get('entries') or {}).get(k) or {}).get('commit') or {}).get('sha')
        if k not in out and sha_ and cap.count('push_gated: main read back at the remote: %s' % sha_) == 1 and sha_ in done_main(cap):
            out[k] = 'ENTERED IN PLACE OF ITS EARLIER EDITION, ITS MAIN READ BACK BY THE PUSH CAPTURE'
        elif k not in out and sha_ and any(re.search(r'\b%s\.\.[0-9a-f]{7}\s+push-b839-safe -> main' % sha_[:7], blk)
                                           for blk in cap.split('push_gated: capture on -> ')[1:] if 'push_gated: DONE' in blk):
            # ### b839's mend: its own read-back met an empty remote; a DONE push moved the gated main from its commit (EPS, defect (e))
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
    """the author's typed answer after the root's call was declined (data/b839_author_answers.txt, by `record answers`): (answer, its
    transcript time) of the last message after the root's CALL block that is not the harness's interrupt line; (None, None) where none"""
    L = lines_of('b839_author_answers.txt')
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
    """b839's page, written for this act on the carried helpers: each figure read from the bank it names; the lines of (9) carried."""
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    for w in W:   # ### the root's call declined and answered in the author's own words
        if w['header'] == ROOT_HEADER and not w['answer']:
            ta, tt = typed_root_answer()
            if ta and tt:
                w['answer'], w['end'], w['wait'] = '%s (typed after the call was declined)' % ta, tt, C.secs(w['ask'], tt)
    sc = C.foot(SCANS + '.txt') if os.path.isfile(os.path.join(D, SCANS + '.txt')) else 'NOT RUN'
    ev = tagged(('b839_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b839_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b839_steps.json')['rows']
    sz = [r['at'] for r in steps if r.get('phase') == 'step zero']
    stepzero_end = sz[-1] if sz else OPENING
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    qw = [w for w in W if w['header'] != ROOT_HEADER]
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_g = [(c[:8], s) for c, s in gated['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    gi = gate_items()
    gb = gate_begun()
    en = entered()
    ins = inside(gated)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b839_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    eds = json.load(io.open(os.path.join(D, 'b839_editions.json'), encoding='utf-8'))['papers']
    equal = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha'))
    returned = sum(1 for p in eds if str(p.get('returned')) not in ('[]', 'None', ''))
    keys_foot = foot_with('b839_editions.txt', 'KEYS 266 IN 17 PAPERS')
    ed_foot = foot_with('b839_editions.txt', 'EDITIONS WRITTEN')
    written = int(re.search(r'EDITIONS WRITTEN (\d+) OF 17', ed_foot).group(1)) if 'EDITIONS WRITTEN' in ed_foot else 0
    ax = [l.strip() for l in lines_of('b839_zeta23_axioms.txt') if l.strip().startswith('READ, THE AXIOMS') or l.strip().startswith('NOT READ')]
    ax = ax[-1] if ax else 'NO OUTCOME LINE IN data/b839_zeta23_axioms.txt'
    ax_lists = [l.strip() for l in lines_of('b839_zeta23_axioms.txt') if 'depends on axioms' in l]
    mask_foot = foot_with('b839_hook_mask_control.txt', 'THE TWO CONTROLS')
    mask_ok = 'AS WANTED' in mask_foot and 'NOT AS WANTED' not in mask_foot
    n_items = sum(v or 0 for v, _l in gi.values())
    with_items = [k for k in ORDER if gi[k][0]]
    carried = len(ORDER) - len(en)
    repin_foot = C.foot('b839_repin.txt')
    repin_same = bool(re.search(r'DISPOSITIONS (\d+): SAME \1,', repin_foot))
    builder_foot = C.foot('b839_builder_check.txt')
    builder_zero = 'THE SEVENTEEN EDITIONS REFUSED 0' in builder_foot
    rs = foot_with('b839_reader_scan.txt', 'TABLE D HITS')
    rs_hits = int(re.search(r'TABLE D HITS (\d+)', rs).group(1)) if 'TABLE D HITS' in rs else None
    cells = foot_with('b839_sentences.txt', 'READINGS')
    m_c = re.search(r'READINGS (\d+) \(FOUR PARTS A KEY\) ; SAME (\d+) ; DIFFERS (\d+) ; NOT APPLICABLE (\d+)', cells)
    c_read, c_same, c_diff, c_vac = (int(m_c.group(1)), int(m_c.group(2)), int(m_c.group(3)), int(m_c.group(4))) if m_c else (None, None, None, None)
    src_foot = C.foot('b839_sources.txt')
    srb = C.foot('b839_sources_readback.txt')
    search_foot = C.foot('b839_search.txt')
    run_h = C.hours(OPENING, now) - wait / 3600.0
    close_h = C.hours(OPENING, begun) - (wait / 3600.0 if ask and C.ts(ask) <= C.ts(begun) else 0.0)
    close_kept = close_h <= C.hours(OPENING, CLOSE_BY)
    last_gate = max(x for x in gb.values() if x) if any(gb.values()) else None
    recommended = 'a short papers act for what this act`s gates carry, its wording read by the author ahead, with the lines of (9) carried here' if n_items else \
        'the act that prepares the records, after the navigator`s whole read of the twenty'
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = ('%s: the last gate begun at %s (hour %.2f), before %s ; the close begun at %s, hour %.2f with the root`s wait apart, %s hour %.2f ; no paper carried by (3)(c)' % (
        'NOT USED' if close_kept else 'PASSED', last_gate[11:] if last_gate else 'NONE', C.hours(OPENING, last_gate) if last_gate else -1.0, LAST_GATE_BY[11:],
        begun[11:], close_h, 'before' if close_kept else 'AFTER', C.hours(OPENING, CLOSE_BY)))
    defaults = [(a, b, c if c is not None else (root_d if a.startswith('the root') else over_d)) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay cf57848f): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b839-preroot in the relay and the papers, push-b839-safe in the gated clone, each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R449)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers f664f227, 434aa661 and 0a39e263, each pushed and read back'),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay cf57848f), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each paper in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: no pushed commit rewritten'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the question of (6)(e) (data/b839_put_2.json ; put 1 banked with a miscount and never put) and the root`s, each composed and banked before it was put'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'KEPT at the tools run ; the ERRATA and ledger-line tools NOT RUN'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: the gates` masks ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R449)(2)(fd)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s, before component 1' % stepzero_end[11:]),
        ('(R449)(2)(fc)', 'THE TOOLS OF b837', 'USED: the keys, registry, builder (check mode), re-pin, plan, gate, reference, entry and close tools under this act`s name, each committed before its run ; the ERRATA, ledger-line and remote-heads tools NOT RUN, (9) carried'),
        ('(R449)(2)(fd)', 'THE PARTS BY (2)(af)', 'USED: each gate read and each entry banked with its step row and the relay pushed before the next ; the three entries on the answer each committed with the open step row, the relay pushed after the third'),
        ('(R449)(2)(fe)', 'THE REPEATS RESTATED ; THE ROOT BEFORE THE PAGE', 'USED in the restatements at step zero and after the summaries ; the root`s question put through the composer before this page'),
        ('(R449)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b839_hook_mask_control.txt)' % ('AS WANTED' if mask_ok else 'NOT AS WANTED')),
        ('(R449)(3)(g)', 'THE READ OF THE AXIOMS', 'USED at step zero (relay b788ed7b): ' + ax),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R449)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b839_close.py closing)' % (ACT, now), '',
         '### The ruling (R449), delivered as three files: the ruling with its ferry and its texts, 76,964 bytes, sha256 3dd5f3a0bcee0257 (data/b839_ferry.txt ; its texts data/b839_texts.txt) ; '
         'the keys dated 2026-12-20, the act`s date, 133,424 bytes, c43e9f5d43e65e2c (data/b839_keys.txt) ; the dating of 2026-12-21 (97cd6c43d798c21b) not banked.',
         '### The opening row relay 0eeafa76 at %s ; the ceiling 9.58 h by (3)(b), to %s, the root`s wait apart ; the last gate begun by %s ; the close priced to begin by %s.' % (
             OPENING, CEILING_END[11:], LAST_GATE_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; the editions committed at %s (hour %.2f) ; the gates begun %s to %s ; the close begun at %s (hour %.2f, the root`s wait apart), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), EDITION_AT[11:], C.hours(OPENING, EDITION_AT),
             min(x for x in gb.values() if x)[11:] if any(gb.values()) else 'NONE', last_gate[11:] if last_gate else 'NONE', begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS: %s' % ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                                            '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W), '',
         '## (1) b837 AND b838 AT THEIR WEIGHT AND THE CORRIGENDUM (data/b839_corrigendum.txt)', '  ' + C.foot('b839_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 266 KEYS OF PART 2 IN 17 PAPERS: ' + keys_foot,
         '  THE ROWS OF [S] ((4)(e)), entered and read back before the keys: ' + src_foot + ' ; ' + srb + ' (papers f664f227)',
         '  THE COMPOSITIONS AGAINST THEIR DIGESTS, AND THE EDITIONS:']
    for p in eds:
        disp = 'WRITTEN (papers 434aa661)' if p.get('comp_sha') == p.get('want_sha') else 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-66s keys %3s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + ed_foot,
          '  THE SYNTHETIC ROWS OF (2)(fc) AND THE SCAN`S TWO CONTROLS: as data/b839_editions.txt and each gate bank`s line 3 print them, each AS WANTED',
          '  THE HOOK`S TWO CONTROLS ((3)(f)): ' + mask_foot,
          '  THE READ OF THE AXIOMS ((3)(g)): ' + ax + ' ; the lists: ' + ' | '.join(ax_lists[:2]),
          '  THE REGISTRY ROWS of (9)(c): ' + C.foot('b839_registry.txt') + ' (papers 0a39e263)',
          '  THE RE-PIN READER OF (5)(a), the two added rows among its rows: ' + repin_foot,
          '  THE BUILDER`S CHECK OF (5)(b): ' + builder_foot + ' ; ROWS NAMED 0',
          '  THE READER`S SCAN OF (5)(c), table D and table E: ' + rs + ' ; the contribution statement NOT LAST in each of the twenty (each gate bank)',
          '  THE CHECK OF (5)(d), each sentence of each key with its readings (data/b839_sentences.txt): ' + cells,
          '  THE SEARCH OF (7) (data/b839_search.txt): ' + search_foot,
          '  THE GATES, EACH WITH ITS ITEMS (data/b839_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n, ln = gi.get(k)
        G.append('    gate %2d, %s, in the place of %s, begun %s: ITEMS %s%s' % (i, TITLES[k], EARLIER[k], (gb[k] or 'UNREAD')[11:],
                                                                         'UNREAD' if n is None else n, (' (:%d)' % ln) if ln else ''))
    G += ['    THE PLACES PRINTED BESIDE THE ITEMS FOR THE NAVIGATOR, NO ITEM BY (6)(b), %d:' % len(GATE_NOTES)] + ['      ' + x for x in GATE_NOTES]
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in ORDER if k in en and gi[k][0] == 0), ' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0] == 0) or 'NONE'),
          '  THE QUESTION OF (6)(e) AND ITS ANSWER WITH ITS WAIT: %s ; entered on the answer: %s' % (
              ' ; '.join('"%s", asked %s, answered %s, %.2f h' % (w['answer'], (w['ask'] or '')[11:], (w['end'] or '')[11:], (w['wait'] or 0) / 3600.0) for w in qw) or 'NONE',
              ' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0]) or 'NONE'),
          '  THE PAPERS ENTERED: %d of 17 ; CARRIED %d ; the gated repository at %s, private' % (len(en), carried, (gated['remote'] or 'UNREAD')[:8]),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at the last entry: MAP_OF_LEAN.md %s ; MAP_BETWEEN_PAPERS.md %s' % (gfile(gated, 'MAP_OF_LEAN.md'), gfile(gated, 'MAP_BETWEEN_PAPERS.md')),
          '  THE THREE LEDGER LINES [L1], [L2], [L3]: NOT ENTERED, the ceiling its cause (below, what (12) leaves)',
          '  THE DATED LINES OF ERRATA ((9)(b)): NOT ENTERED, the ceiling its cause ; no entry filed',
          '  THE CORRIGENDUM LINES (hp) TO (hu): ENTERED in data/b839_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b839_author_words.txt before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b839_writes_after_lock.txt, banked at step zero',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-52s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED'] + ['  %-44s -> %-44s %s' % d for d in defaults]
    G += ['', '## WHAT (12) NAMES AS NOT TAKEN UP, EACH BY ONE LINE'] + ['  ' + x for x in NOT_TAKEN]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main)']
    for b in backs:
        G.append('  %s: remote main %s ; commits %d ; at or under the remote %d' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d, at or under the remote %d' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows']), sum(1 for _c, s in gated['rows'] if s in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN'))))
    G += ['  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b839_events.txt) ; defects %d (data/b839_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df)),
          '  the misses: data/b839_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %d of 17 compositions equal to part 2`s digests, keys returned %d' % ('HOLDS' if equal == 17 and returned == 0 else 'DOES NOT HOLD', equal, returned),
          '  (N2) %s -- the gates printed %d item(s) in %d paper(s) (%s)' % ('HOLDS' if n_items == 0 else 'DOES NOT HOLD', n_items, len(with_items), ', '.join('%s %d' % (k, gi[k][0]) for k in with_items) or 'NONE'),
          '  (N3) %s -- the re-pin reader SAME at every disposition: %s ; the builder`s check refused no row: %s' % ('HOLDS' if repin_same and builder_zero else 'DOES NOT HOLD', repin_same, builder_zero),
          '  (N4) %s -- the check of (5)(d) readings %s, SAME %s, NOT APPLICABLE %s, DIFFERS %s ; the reader`s scan hits %s' % (
              'HOLDS' if c_diff == 0 and rs_hits == 0 else 'DOES NOT HOLD', c_read, c_same, c_vac, c_diff, rs_hits),
          '  (N5) %s -- %s' % ('HOLDS' if '(N5) HOLDS' in search_foot else 'READ AT THE SEARCH`S FOOT', search_foot[:300]),
          '  (N6) %s -- each row of [S] entered and read back before a key: %s ; questions before the root %d ; papers carried by (3)(c) 0 ; commits not at their remote: %s ; gated: %s' % (
              'DOES NOT HOLD IN ONE PART: the question of (6)(e) came before the root`s' if qw else 'HOLDS TO THIS PAGE', 'EQUAL' in srb, len(qw),
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_g) or 'NONE'),
          '  (N7) %s -- %s' % ('HOLDS' if ax.startswith('READ, THE AXIOMS EQUAL') else 'DOES NOT HOLD', ax), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['  the items, each by its line: %s' % (' ; '.join('%s, data/b839_gate_read_%s.txt :%d' % (TITLES[k], k, gi[k][1]) for k in with_items) or 'NONE')]
    G += ['', '## THE TWENTY PAPERS INSIDE AFTER THE ACT, read at the gated repository`s remote main %s ((10)) ; papers %d' % ((gated['remote'] or 'UNREAD')[:8], len(ins))]
    for t, f, n, h in ins:
        G.append('  %-80s %s ; %s bytes ; sha256 %s' % (t, f.split('/')[-1], n if n is not None else 'NOT FOUND ONCE', h or '-'))
    G += ['', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b839 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 17 BY 266 KEYS AT PART 2`S DIGESTS ; [S] ENTERED AND READ BACK ; THE AXIOMS %s ; RE-PIN SAME %s ; CHECK (5)(b) REFUSED 0 %s ; '
          'THE READER`S SCAN HITS %s ; (5)(d) DIFFERS %s OF %s ; ITEMS %d ; ENTERED %d OF 17, CARRIED %d ; THE LINES OF (9)(a), (b), (d), (e) CARRIED ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 9.58 WITH THE ROOT`S WAIT APART.**' % (
              written, 'READ EQUAL' if ax.startswith('READ, THE AXIOMS EQUAL') else 'NOT READ EQUAL', repin_same, builder_zero, rs_hits, c_diff, c_read, n_items, len(en), carried, len(qw), run_h)]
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
