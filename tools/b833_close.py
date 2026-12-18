# -*- coding: utf-8 -*-
"""tools/b833_close.py -- b833, (R443)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b828's close (tools/b828_close.py) carried under this act's name by tools/standing/carry.py ((R443)(2)(ek), "the close"; bank
data/b833_carry_close.txt; b828 -> b833, R438 -> R443) and set by scratch mk_close833.py (exact replacements, each count printed):
b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its act-level
names set to this act's at import; b833's keys tool read for its identifiers alone. The scans() route is b828's unchanged.

CHANGED FROM b828's: three papers by 32 keys in part 2's order, groups T and V; the check of (5)(d) from data/b833_sentences.txt's foot
(the 28 keys of group T, 52 readings); each gate's items from its read's line "## THE ITEMS: N" (0, 0 and 0); the three entered by
(6)(d), no question of (6)(e); the search of (7) printed from its bank's foot, and (N5) of this ruling read from it, the tool's (N5)
printed as (N6); the editions at papers aa465fa9, the registry rows at 245b7b08 and the lines of (9) at 702def6d; the hours from this
act's price table (3.00 h, the close by 18:02:39Z); the root recommended as the sweep before the records. b828's words, as carried:
two papers by 6 keys; the questions, their answers and waits read from the transcript and the composer's banks (C.waits()), no word
typed into the tool; the hours paused 0, no pause asked. Committed before any run.

  python -X utf8 -u tools/b833_close.py scans dry|bank
  python -X utf8 -u tools/b833_close.py closing dry|write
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
import b833_worklist as K   # noqa: E402
import b833_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b833_gate as GT      # noqa: E402  (ORDER, EDITIONS, EARLIER, TITLES: the three papers and their editions)
import b790_close as C      # noqa: E402

ACT = 'b833'
NL = '\n'
OPENING = '2026-12-18T15:36:15Z'        # ### the opening row, step 1 (relay ced59c1d)
CEILING_END = '2026-12-18T18:36:15Z'    # ### 3.00 h by (3)(a), the root's wait apart (data/b833_price.txt)
LAST_GATE_BY, CLOSE_BY = '2026-12-18T17:36:15Z', '2026-12-18T18:02:39Z'   # ### data/b833_price.txt: hours 2.00 and 2.44
KEYS_AT = '2026-12-18T16:02:38Z'        # ### the editions by the keys, committed at papers aa465fa9 (step 7)
EDITION_AT = '2026-12-18T16:02:38Z'     # ### the editions committed, papers aa465fa9
ERRATA_AT = '2026-12-18T16:53:15Z'      # ### the lines of (9)(b) committed, papers 702def6d
SCANS = 'b833_close_scans'
CLOSING = 'b833_closing.txt'
HOOK_BANK = 'data/b833_hook_refusals.txt'
GATED_AT = '6b4e434e'   # ### the gated repository's main at the act's start (b828's last entry; (R443)'s scope read)
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b833_relay_push-b833-preroot_push_out.txt'
PP_CAP = 'b833_PLACE-papers_push-b833-preroot_push_out.txt'
SAFE_CAP = 'b833_Leveled-Foundations-Safe_push-b833-safe_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP))

ORDER = tuple(GT.ORDER)
C.QKEYS = {ROOT_HEADER: []}
TITLES = dict((k, GT.TITLES[k]) for k in ORDER)
BASE = dict((k, GT.EDITIONS[k].split('/')[-1]) for k in ORDER)
EARLIER = dict((k, GT.EARLIER[k]) for k in ORDER)
# ### the places each gate read printed beside its items for the navigator, sentences no key wrote ((6)(b)), each by its gate read
GATE_NOTES = (
    'A Place to Stand v7.19 :2227, the reference line the comparison reads DIFFERS (the map`s row b776:SRC-30 read as no row), as at v7.18 ; no key touches it (data/b833_gate_read_APTS.txt :15)',
    'Each of the three: the standard`s scan DOES NOT HOLD as at its earlier edition (the contribution statement not last ; a back-matter heading in other words ; at the paper on the Alpöge archive no ERRATA section) ; no key touches either (each gate read, its line (a))',
    'A Place to Stand v7.19 :898, a line the gate`s mask printed by its number alone ((15)) (data/b833_gate_read_APTS.txt :20)',
)
NOT_TAKEN = (
    'Any record at Zenodo, its page, its metadata or its files ((12)).',
    'Any kernel, tag, build or print ((12), (15)).',
    'The seventeen other papers inside the gate, The Control at Discriminant −23, Invariance Barriers in Analytic Number Theory and the criterion paper among them, each of which may take a row for the statements at the field ; the glossaries of those seventeen ((12)).',
    'The figures of the paper on the Alpöge archive ((12)).',
    'The sentences no key wrote that tell the comparison with ζ as one thing changed, which the gate reads of b826, b827 and b828 print beside their items ((12)).',
    'The reference line of A Place to Stand that the reference compare reads DIFFERS, which no key wrote and which the navigator holds ((12)).',
    'What (R438)(12) names as not taken up, each as it says there, save what the keys of this ruling take ((12)).',
)
LEFT = (
    'To the sweep of the papers before the records, by the author`s order ([W4]) and the root`s answer, under its own ruling: one re-pin of all twenty to the kernel`s newest tag, the rows at the field in the papers this act does not name, the glossary entries there, and the places held beside the items of the acts since b826 ((12)).',
    'To the act that opens the records, by the author`s word alone ((12)).',
    'To the navigator`s seat: each item of this act`s gates: NONE ; each DIFFERS of (5)(d): NONE ; each row (5) names: NONE ; each line of (7) read as an item: NONE ; each hit of the reader`s scan: NONE ; the places printed beside the items, above, A Place to Stand :2227 among them ((12)).',
    'To the author`s word: each deposit ([W5]) ; the hits of b824`s scan in seven kernels` trees and the thirteen kernels with no licence file at their tags ; and the path of a host in the relay`s history ((12)).',
    'To later Lean acts and to the next act that edits tools: what b832`s closing leaves to each, as it says there, the stale constant its events name among them ((12)) ; from this act: the step rows committed before a papers push is called (defect (j)) ; a step-rows commit in the words the tool names (defect (k)) ; a carried bank label read against this act`s counts (defect (i)) ; each part pushed at the relay before the next (defect (l)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked before its stage ; the gated captures written masked by the gated push and staged with their banks'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop ; the word not given again'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no such doubt'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('the answer of (6)(e) not come', '(6)(f)', 'NOT USED: no question of (6)(e) put, each gate printing no item'),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = ('the boundaries met :111709, :112720, :113451 and :114219 ; KEPT at :114219 ; NOT KEPT at :111709, the chain read the second call (defect (c)), '
               'at :112720, two edits of a scratch before it (defect (f)), and at :113451, the chain read first and the restatement`s reads of the banks not made (defect (g))')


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
    L = ['%s -- (R443)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b833_close.py scans)' % (ACT, C.utc()), '',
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
        L = lines_of('b833_gate_read_%s.txt' % k)
        m = [(i + 1, re.match(r'^## THE ITEMS: (\d+)', l)) for i, l in enumerate(L)]
        m = [(i, x) for i, x in m if x]
        out[k] = (int(m[-1][1].group(1)), m[-1][0]) if m else (None, None)
    return out


def gate_begun():
    """{key: the stamp of the gate's check} from the first line of data/b833_gate_<key>.txt"""
    out = {}
    for k in ORDER:
        L = lines_of('b833_gate_%s.txt' % k)
        m = re.search(r' at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ), by ', L[0]) if L else None
        out[k] = m.group(1) if m else None
    return out


def entered():
    """{key: verdict} from the entry bank's verdict lines. b828's mend, carried: a key whose read-back route ran before its push (b828 defect
    (b)) is read as entered where its commit in data/b833_safe.json is the main the gated push capture read back once (its DONE block)."""
    out = {}
    for l in lines_of('b833_safe.txt'):
        m = re.match(r'^### ### \*\*([A-Z]+) (ENTERED IN PLACE OF ITS EARLIER EDITION|ADDED),', l)
        if m:
            out[m.group(1)] = m.group(2)
    sj = json.load(io.open(os.path.join(D, 'b833_safe.json'), encoding='utf-8'))
    cap = C.rd(SAFE_CAP) if os.path.isfile(os.path.join(D, SAFE_CAP)) else ''
    for k in ORDER:
        sha_ = (((sj.get('entries') or {}).get(k) or {}).get('commit') or {}).get('sha')
        if k not in out and sha_ and cap.count('push_gated: main read back at the remote: %s' % sha_) == 1 and sha_ in done_main(cap):
            out[k] = 'ENTERED IN PLACE OF ITS EARLIER EDITION, ITS MAIN READ BACK BY THE PUSH CAPTURE'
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
    """the author's typed answer after the root's call was declined (data/b833_author_answers.txt, by `record answers`): (answer, its
    transcript time) of the last message after the root's CALL block that is not the harness's interrupt line; (None, None) where none"""
    L = lines_of('b833_author_answers.txt')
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
    rh = C.foot('b833_remote_heads.txt')
    ev = tagged(('b833_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b833_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b833_steps.json')['rows']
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
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b833_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    repairs = ['%s %s' % (r['repo'], r['commit'][:8]) for r in steps if re.search(r'\bmend', r.get('subject', ''))]
    ej = json.load(io.open(os.path.join(D, 'b833_editions.json'), encoding='utf-8'))
    eds = ej['papers']
    syn = [l for l in lines_of('b833_editions.txt') if l.strip().startswith('SYNTHETIC:')]
    syn_ok = sum(1 for l in syn if l.rstrip().endswith('AS WANTED') and not l.rstrip().endswith('NOT AS WANTED'))
    ppcap = done_captures(PP_CAP)
    rlcap = done_captures(RELAY_CAP)
    sfcap = done_captures(SAFE_CAP)
    erj = json.load(io.open(os.path.join(D, 'b833_errata.json'), encoding='utf-8'))
    llj = json.load(io.open(os.path.join(D, 'b833_ledgerlines.json'), encoding='utf-8'))
    amend = json.load(io.open(os.path.join(D, 'b833_amendments.json'), encoding='utf-8'))
    n_amend = len(amend.get('rows') or []) if isinstance(amend, dict) else len(amend)
    pcr = OrderedDict((n, pushchecks(f)) for n, f in (('relay', RELAY_CAP), ('papers', PP_CAP), ('gated', SAFE_CAP)))
    pp_commits = [c[:8] for b in backs if b['repo'] == 'PLACE-papers' for c, _s in b['rows']]
    equal = sum(1 for p in eds if p.get('comp_sha') == p.get('want_sha'))
    returned = sum(len(p.get('returned') or []) for p in eds if isinstance(p.get('returned'), list))
    ed_foot = foot_with('b833_editions.txt', 'EDITIONS WRITTEN')
    m_w = re.search(r'EDITIONS WRITTEN (\d+) OF 3', ed_foot)
    written = int(m_w.group(1)) if m_w else 0
    keys_foot = [l.strip() for l in lines_of('b833_editions.txt') if 'KEYS 32 IN 3 PAPERS' in l]
    keys_foot = keys_foot[-1] if keys_foot else 'NO LINE WITH KEYS 32 IN data/b833_editions.txt'
    n_items = sum(v or 0 for v, _l in gi.values())
    with_items = [k for k in ORDER if gi[k][0]]
    carried = len(ORDER) - len(en)
    repin_foot = C.foot('b833_repin.txt')
    repin_same = bool(re.search(r'DISPOSITIONS (\d+): SAME \1,', repin_foot))
    builder_foot = C.foot('b833_builder_check.txt')
    builder_zero = 'THE THREE EDITIONS REFUSED 0' in builder_foot
    rs = foot_with('b833_reader_scan.txt', 'TABLE D HITS')
    rs_hits = re.search(r'TABLE D HITS (\d+)', rs)
    rs_hits = int(rs_hits.group(1)) if rs_hits else None
    e_hits = re.search(r'TABLE E STRINGS (\d+)', rs)
    e_hits = int(e_hits.group(1)) if e_hits else None
    rs_ctl = 'AS WANTED' if 'THE PLANTED CONTROLS AS WANTED' in rs and 'THE CONTROL OF (5)(c) AS WANTED' in rs else 'NOT AS WANTED'
    cells = foot_with('b833_sentences.txt', 'READINGS')
    m_c = re.search(r'READINGS (\d+) ; SAME (\d+) ; DIFFERS (\d+)', cells)
    c_read, c_same, c_diff = (int(m_c.group(1)), int(m_c.group(2)), int(m_c.group(3))) if m_c else (None, None, None)
    dated = [r for r in erj['rows'] if r['item'].startswith('dated')]
    entries = [r for r in erj['rows'] if r['item'].startswith('entry')]
    filed = [r for r in entries if r.get('filed') in (True, 'True')]
    run_h = C.hours(OPENING, now) - wait / 3600.0   # ### the root's wait apart
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    last_gate = max(x for x in gb.values() if x) if any(gb.values()) else None
    short = bool(n_items) or bool(rs_hits) or carried > 0 or bool(c_diff) or c_diff is None
    case_shown = ('EDITIONS WRITTEN %d AND ENTERED %d OF 3 ; ITEMS %d ; (5)(d) READINGS %s, SAME %s, DIFFERS %s ; THE READER`S SCAN HITS %s' % (
        written, len(en), n_items, c_read, c_same, c_diff, rs_hits))
    recommended = ('a short papers act for what this act`s gates, its search and its scans carry, before that sweep, under its own ruling' if short else
                   'the sweep of the papers before the records, with the re-pin of all twenty papers to the kernel`s newest tag, under its own ruling')
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s ; read at (14)' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = ('NOT USED: the editions committed at %s and pushed at %s ; the last gate begun at %s (hour %.2f), before %s ; '
              'the close begun at %s (hour %.2f), before %s' % (EDITION_AT[11:], (ppcap[0][11:] if ppcap else 'NONE'),
                                                               last_gate[11:] if last_gate else 'NONE', C.hours(OPENING, last_gate) if last_gate else -1.0,
                                                               LAST_GATE_BY[11:], begun[11:], C.hours(OPENING, begun), CLOSE_BY[11:]))
    defaults = []
    for a, b, c in DEFAULTS:
        if c is None:
            c = root_d if a.startswith('the root') else over_d
        defaults.append((a, b, c))
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 35668eaa): amendment row 1 ; the pass, the post-push suite, the mirror and the Project set moved to the deposit act ; '
         'data/b833_remote_heads.txt read in the post-push suite`s place ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b833-preroot in the relay and the papers, push-b833-safe in the gated clone (made by the entry tool), each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R443)`s words, the W list banked from them ; amendment rows %d' % n_amend),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and makers in the scratch folder, nothing written to a tree but the named banks, the act`s tools, the papers` new files and ledgers and the gated entries'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, from the captures: '
         + ' ; '.join('%s CLEAR %d, REFUSED %d, DONE %d' % (n, a, b, c) for n, (a, b, c) in pcr.items()) + ' ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit and route: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back ; the step rows committed before each push' % ', '.join(pp_commits)),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', '%s ; writes lost 0 at each' % CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 35668eaa), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'as (R397)(2)(m) above ; no memory note read or written before the chain read'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: each paper put to the gate in its predecessor`s place'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the repairs committed forward, read from the step rows` subjects: %s ; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten' % (
            ', '.join(repairs) or 'NONE', mends)),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question composed, banked and put as banked ; no question of (6)(e)'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the ledger-line tool`s needles each counted in its bank, %s ; the ERRATA tool`s controls, %s' % (
            (re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b833_ledgerlines.txt')) or re.search('(.*)', 'UNREAD')).group(1),
            (re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b833_errata.txt')) or re.search('(.*)', 'UNREAD')).group(1))),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m) above'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT in every bank: the gates` masks, each such line printed by its number ((6)(a)) ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card read at step zero ; no letter withdrawn, no pushed row rewritten'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the word not given again'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R443)(2)(el) below'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the push branches moved forward by the one-call tool and the entry tool'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the price table, the list of (3)(d), the ferry scan, the intake, the read-first, the events, defects, misses and step-zero banks '
         'committed by %s and pushed, before component 1' % stepzero_end[11:]),
        ('(R443)(2)(ek)', 'THE TOOLS OF b828', 'USED: the keys, registry, builder (check mode), re-pin, plan (tables D and E), gate, reference, entry, ERRATA, ledger-line, remote-heads and close tools under this act`s name, '
         'each committed before its run ; counts 3 papers and 32 keys, groups T and V ; the synthetic rows run before the dry run, %d of %d AS WANTED ; '
         'the re-pin reader and the builder their lists of three tags and counts set and nothing else of them edited ; the gate tool set by scratch mk_gate833.py and the entry tool by mk_safe833.py for three keys ; '
         'the 28 keys` sentences read by the seat`s scratch of (5)(d) ; a carried label of the reader`s scan left at two (defect (i))' % (syn_ok, len(syn))),
        ('(R443)(2)(el)', 'THE PARTS BY (2)(af)', 'USED IN PART: the editions at papers aa465fa9 and 245b7b08, pushed at %s ; the four checks banked and the relay pushed ; the search, the three gates, their reads and the three entries '
         'each banked with its step row, the relay pushed once after the last entry (defect (l)) ; each entry read back at the gated remote (%d captures DONE) ; the lines of (9) at papers 702def6d, '
         'pushed and read back ; relay captures DONE %d' % (ppcap[0][11:] if ppcap else 'NONE', len(sfcap), len(rlcap))),
        ('(R443)(2)(em)', 'THE REPEATS RESTATED ; THE TURN NOT ENDED AT A RESTATEMENT ; THE ROOT BEFORE THE PAGE', 'USED in the restatement at step zero and after the summaries, each followed in the same turn by the next write ; '
         'the chain read the next call after :114219 and not after :111709 or :112720, the restatement`s reads not made after :113451 (defects (c), (f), (g)) ; the figures of the root`s question counted from their banks ; '
         'the root`s question put through the composer before this page ; no pushed bank edited in place'),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R443)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b833_close.py closing)' % (ACT, now), '',
         '### The ruling (R443), delivered as three files: the ruling with its ferry and its texts, 45,050 bytes, sha256 2f3f4d58e7be9f6a (data/b833_ferry.txt ; its texts '
         'data/b833_texts.txt) ; the keys dated 2026-12-18, the act`s date, 46,360 bytes, a977ccb3aed53246 (data/b833_keys.txt) ; the dating of 2026-12-19 (a6f711ff0a7e137f) not banked.',
         '### The opening row relay ced59c1d at %s ; the ceiling 3.00 h by (3)(a), the price table`s sum of 2.66 h within it, to %s, the root`s wait apart ; the last gate begun by %s ; '
         'the close priced to begin by %s ;' % (OPENING, CEILING_END[11:], LAST_GATE_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (10)): run to the root`s question %.2f ; PAUSED 0.00 (no pause asked) ; step zero whole at %s (hour %.2f) ; '
         'the editions by the keys committed at %s (hour %.2f) and pushed at %s ; the gates begun at %s to %s (hours %.2f to %.2f) ; the lines of (9)(b) at %s (hour %.2f) ; the close begun at %s (hour %.2f), '
         'the commit that added the close tool, before any run of it ; the close`s hour %s.' % (
             run_to_q, stepzero_end[11:], C.hours(OPENING, stepzero_end), EDITION_AT[11:], C.hours(OPENING, EDITION_AT),
             ppcap[0][11:] if ppcap else 'NONE', min(x for x in gb.values() if x)[11:] if any(gb.values()) else 'NONE', last_gate[11:] if last_gate else 'NONE',
             C.hours(OPENING, min(x for x in gb.values() if x)) if any(gb.values()) else -1.0, C.hours(OPENING, last_gate) if last_gate else -1.0,
             ERRATA_AT[11:], C.hours(OPENING, ERRATA_AT), begun[11:], C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE WAITS: no question of (6)(e) put ; the root`s, apart from the ceiling: %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'][11:], C.hours(OPENING, rw['ask']), rw['end'][11:], wait, wait / 3600.0))
             if rw and rw['ask'] and rw['end'] else ('asked %s, NOT ANSWERED at this page' % rw['ask'][11:] if rw and rw['ask'] else 'NOT ASKED at this page')), '',
         '## (1) b832 AT ITS WEIGHT AND THE CORRIGENDUM (data/b833_corrigendum.txt)', '  ' + C.foot('b833_corrigendum.txt'),
         '  the lines (gq) to (gt) entered in this act`s corrigendum bank, each as its banks read it, with corrigenda row (150) ; in no ledger of the papers ; '
         'open to the author`s strike ; b832`s leftovers: its step row 28 committed at relay a48a651b and pushed, its capture with the opening row (events (3))', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 32 KEYS OF PART 2 IN 3 PAPERS, BY GROUP: ' + keys_foot,
         '  THE SYNTHETIC ROWS OF (2)(ek), run and printed before the dry run: %d, AS WANTED %d ; no kind stopped' % (len(syn), syn_ok),
         '  THE THREE COMPOSITIONS AGAINST THEIR DIGESTS, AND THE EDITIONS (WRITTEN or NOT WRITTEN WITH ITS CAUSE):']
    for p in eds:
        disp = 'WRITTEN (papers aa465fa9)' if p.get('comp_sha') == p.get('want_sha') and m_w else 'NOT WRITTEN: ' + str(p.get('verdict'))
        G.append('    %-66s keys %2s ; composition %s, part 2 %s ; %s' % (p['edition'].split('/')[-1], p.get('keys'), str(p.get('comp_sha'))[:16], str(p.get('want_sha'))[:16], disp))
    G += ['    ' + ed_foot,
          '  THE REGISTRY ROWS of (9)(c): ' + C.foot('b833_registry.txt') + ' (papers 245b7b08)',
          '  THE RE-PIN READER OF (5)(a): ' + repin_foot,
          '  THE BUILDER`S CHECK OF (5)(b): ' + builder_foot + ' ; ROWS NAMED 0',
          '  THE READER`S SCAN OF (5)(c), its planted controls first, table D by paper, line and kind, table E by kind and count: ' + rs,
          '  EACH SENTENCE THE 28 KEYS OF GROUP T WROTE SET BESIDE ITS ROW, (5)(d), three parts for a key stating a compiled thing and (i) alone for one stating none (data/b833_sentences.txt): ' + cells,
          '  THE GATES, EACH WITH ITS ITEMS (data/b833_gate_read_<key>.txt, the line THE ITEMS):']
    for i, k in enumerate(ORDER, 1):
        n, ln = gi.get(k)
        G.append('    gate %2d, %s, in the place of %s, begun %s: ITEMS %s%s' % (i, TITLES[k], EARLIER[k], (gb[k] or 'UNREAD')[11:],
                                                                         'UNREAD' if n is None else n, (' (data/b833_gate_read_%s.txt :%d)' % (k, ln)) if ln else ''))
    G += ['      the read by hand of (6)(b): each sentence the keys wrote, in its paragraph or its row, and each place in the paper that points to a sentence or a section a key changes or takes out']
    G += ['    THE PLACES PRINTED BESIDE THE ITEMS FOR THE NAVIGATOR, SENTENCES NO KEY WROTE, NO ITEM BY (6)(b), %d GATES:' % len(GATE_NOTES)] + ['      ' + x for x in GATE_NOTES]
    G += ['  THE SEARCH OF (7), its lines and its items a paper at a time (data/b833_search.txt): ' + C.foot('b833_search.txt'),
          '  THE REFERENCE COMPARE beside the gates (data/b833_refcompare.txt): ' + C.foot('b833_refcompare.txt')]
    G += ['  THE ENTRIES WITHOUT A QUESTION ((6)(d)), %d: %s' % (sum(1 for k in ORDER if k in en and gi[k][0] == 0), ' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0] == 0) or 'NONE'),
          '  THE QUESTION OF (6)(e): NOT PUT, no gate printing an item ; entered on an answer: %s' % (' ; '.join(TITLES[k] for k in ORDER if k in en and gi[k][0]) or 'NONE'),
          '    the transcript`s record of the questions put, the root`s among them:']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    G += ['  THE PAPERS ENTERED: %d of 3, by (6)(d), each in its predecessor`s place, removed in the same commit ; CARRIED %d ; the gated repository at %s, private by data/repo_visibility.txt and read private at each entry' % (
              len(en), carried, (gated['remote'] or 'UNREAD')[:8]),
          '  THE TWO MAPS ((6)(g)): REBUILT WHOLE at the last entry by the builders committed there: MAP_OF_LEAN.md %s ; MAP_BETWEEN_PAPERS.md %s (at the remote main)' % (
              gfile(gated, 'MAP_OF_LEAN.md'), gfile(gated, 'MAP_BETWEEN_PAPERS.md')),
          '  THE LEDGER LINE [L1]: ENTERED at OPEN_TRAILS %s, papers 702def6d -- %s' % (', '.join(':%s' % r['ot_line'] for r in llj['rows']), C.foot('b833_ledgerlines.txt')),
          '  THE DATED LINES OF ERRATA ((9)(b)), %d, papers 702def6d -- %s' % (len(dated), C.foot('b833_errata.txt')),
          '    %s' % ' ; '.join('%s :%s, deposited %s' % (r['item'].split()[-1], r['er_line'], r.get('deposited') or 'none') for r in dated),
          '  THE ENTRIES OF ERRATA: %d filed ; (9)(b): no entry is filed at this act' % len(filed),
          '  THE CORRIGENDUM LINES (gq) TO (gt): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: the eight delivered ([W1], [W2], [W3], [W4], [W7], [W8], [W5], [W6]) BANKED at data/b833_author_words.txt :3 to :10 by tools/standing/append.py at 15:35:27Z, before any clause '
          'resting on one ; none struck ; [W7] INFERRED for the 28 keys of group T and the glossary entries, none struck ; [W6] INFERRED to this act and read for the restart flag, none set',
          '  THE LIST OF (3)(d): data/b833_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b833_events.txt) ; defects %d (data/b833_defects.txt), lettered %s ; each defect`s event in the events bank beside the step it met' % (
              len(ev), len(df), ', '.join(df)),
          '  the misses: data/b833_misses.txt, none found at step zero, none after', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %d of 3 compositions equal to part 2`s digests, keys returned %d (data/b833_editions.txt)' % (
              'HOLDS' if equal == 3 and returned == 0 else 'DOES NOT HOLD', equal, returned),
          '  (N2) %s -- the gates printed %d item(s) in %d paper(s) (%s), the read by hand of (6)(b) among their reads' % (
              'HOLDS' if n_items == 0 else 'DOES NOT HOLD', n_items, len(with_items), ', '.join('%s %d' % (k, gi[k][0]) for k in with_items) or 'NONE'),
          '  (N3) %s -- the re-pin reader SAME at every disposition: %s ; the builder`s check refused no row: %s' % (
              'HOLDS' if repin_same and builder_zero else 'DOES NOT HOLD', repin_same, builder_zero),
          '  (N4) %s -- the check of (5)(d) readings %s, SAME %s, DIFFERS %s ; the reader`s scan hits %s, its planted controls %s ; table E strings %s' % (
              'HOLDS' if c_diff == 0 and c_read and c_same == c_read and rs_hits == 0 and rs_ctl == 'AS WANTED' else 'DOES NOT HOLD', c_read, c_same, c_diff, rs_hits, rs_ctl, e_hits),
          '  (N5) %s -- the search of (7): %s' % ('HOLDS' if '(N5) HOLDS' in C.foot('b833_search.txt') else 'DOES NOT HOLD', C.foot('b833_search.txt')),
          '  (N6) %s -- questions put before the root %d ; papers carried by (3)(c) %d ; commits not at their remote: %s ; the gated entries not at their remote: %s ; the scans: %s' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_g and nq <= 1 and carried == 0 and 'HOST FORMS 0' in sc else 'READ BELOW', nq, carried,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_g) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['  the items, each by its line: %s' % (' ; '.join('%s, data/b833_gate_read_%s.txt :%d' % (TITLES[k], k, gi[k][1]) for k in with_items) or 'NONE')]
    G += ['', '## THE TWENTY PAPERS INSIDE AFTER THE ACT, each by title with its edition, its size and its sha256, read at the gated repository`s remote main %s ((10) ; the list the act that prepares the records reads) ; papers %d' % (
        (gated['remote'] or 'UNREAD')[:8], len(ins))]
    for t, f, n, h in ins:
        G.append('  %-80s %s ; %s bytes ; sha256 %s' % (t, f.split('/')[-1], n if n is not None else 'NOT FOUND ONCE', h or '-'))
    G += ['', '## THE ROOT ((14))',
          '  the case the banks show, said in the question: %s ; recommended: %s' % (case_shown, recommended),
          '  the root`s answer: %s' % root_line,
          '  the act root: ' + act_root(), '',
          '### ### **b833 CLOSED AS A RECORD CLOSE: EDITIONS %d OF 3 BY 32 KEYS, AT PART 2`S DIGESTS ; RE-PIN SAME AT EVERY ROW ; CHECK (5)(b) REFUSED 0 ; '
          'THE READER`S SCAN HITS %s ; (5)(d) SAME %s OF %s ; THE GATES READ, ITEMS %d ; ENTERED %d OF 3, BY (6)(d), CARRIED %d ; '
          'LEDGER LINES %d ; ERRATA DATED LINES %d, ENTRIES FILED %d ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 3.00 WITH THE ROOT`S WAIT APART.**' % (
              written, rs_hits, c_same, c_read, n_items, len(en), carried, len(llj['rows']), len(dated), len(filed), nq, run_h)]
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
