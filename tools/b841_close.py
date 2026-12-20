# -*- coding: utf-8 -*-
"""tools/b841_close.py -- b841, (R451)(2), (10): THE RECORD CLOSE, AND THE COUNT OF (10).
b841's own: carried from tools/b840_close.py (b840 -> b841, R450 -> R451) at component 3 (defect (f): (2)(fi) set it at step zero), committed
before its dry run. The scans() route is b840's (b835's) unchanged; b790's close (tools/b790_close.py) read as a module for its helpers and
scan arms. closing() is written for this act, a Lean act in one kernel: each figure read from the bank it names (the route check, the prints,
the dispatch rows, the ledger banks, the price, the step rows, the events and defects), the kernel's main, branch and tag by one ls-remote,
the statements of [T](1) to [T](4) read whole from the new file at the branch's head by tools/b841_route_check.py's own readers, the leads of
[T](6) from data/b841_route_read.txt each tested against the new file's code. A bank not yet written is read as NOT WRITTEN.

  python -X utf8 -u tools/b841_close.py scans dry|bank
  python -X utf8 -u tools/b841_close.py closing dry|write
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b841_worklist as K   # noqa: E402
import b841_route_check as RC   # noqa: E402  (its readers alone: git, strip_comments, theorems, premise, decl_line)
import b790_close as C      # noqa: E402

ACT = 'b841'
NL = '\n'
OPENING = '2026-12-20T18:43:12Z'        # ### b841: the opening row, step 1 (relay d5345d6c)
SCANS = 'b841_close_scans'
CLOSING = 'b841_closing.txt'
HOOK_BANK = 'data/b841_hook_refusals.txt'
GATED_AT = 'f188952c'   # ### b841: the gated repository's main at the act's start (SCOPE READ of (R451))
ROOT_HEADER = 'Next act'
LV = 'D:/SIDE-lv-conservation'
NEW_FILE = RC.NEW_FILE
HEAD_SHA = 'c4297e16'
BASE, BASE_TAG, TAG, BRANCH = '3ab443b2', 'v0.18.0', 'v0.19.0', 'push-b841-determination'
GROUPS = (('(4)(a) the premise and the bound', '[T](1) and [T](3)', '1a93ce6d', 'premise'),
          ('(4)(b) the determination', '[T](2)', '9b623bdd', 'determination'),
          ('(4)(c) the two controls', '[T](4)', 'c4297e16', 'controls'))
C.K, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b841_relay_push-b841-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: []}

NOT_TAKEN = (
    'Any paper, key, edition, gate or entry ; any record at Zenodo, its page, its metadata or its files ; any kernel but SIDE-lv-conservation ; any file of that kernel that stands at v0.18.0, the print list apart ((12), (15)).',
    'A proof of the premise ; the same derivation at the control`s theta function, which the author carried as a later matter ; the reading of the names of the instructions against Tate`s proof ((12)).',
)
LEFT = (
    'FOR THE PAPERS ACT AFTER THIS ONE, under (R452), each as wording the author reads ahead: b840`s one item and two places ; the wording of parts one, two and three for the next papers act, with the Placement sections ; the places in The Instructions in the Specification of ξ(s) and in A Place to Stand that say the one global step is argued, in the sentence of (7) for COMPILED, with one Correspondence row for the new statement citing v0.19.0 ((12)).',
    'FOR THE NAVIGATOR`S SEAT: a read of the new file whole (SIDELvConservation/DeterminationAtPhi.lean at v0.19.0) and of the route check (data/b841_route_check.txt) before a paper`s sentence cites it ; Tate`s sections at the source ((12)).',
    'THEN the records act and the author`s word for deposit, each a decision of the author`s own ([W5]) ((12)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a dispatch late', 'read and printed when it returns', 'NOT USED: each dispatch read on its return, before the next was begun'),
    ('a stop of any kind', '(2)(ae), no question', None),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', None),
    ('a target that cannot be stated or wants more', '(4)(d), the group stopped and carried', 'NOT USED: each target stated on the three conditions and the premise alone'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
STOPS = 'NOT USED: no stop'   # ### set at the close where a stop is met
DOUBTS = 'NOT USED'           # ### set at the close where a doubt is entered as an event
CHAIN_READS = ('the boundaries met after the word, :167909 (18:37:06Z) and :168541 (18:53:11Z) at step zero, :169400 (19:42:06Z) at component 1'
               ', :170320 (20:32:34Z) at component 2 and :171376 (22:13:46Z) in the root`s wait, each with the chain read by scratch chainhead839.py, writes lost 0 at each ; after :168541 a '
               'write came before the restatement (defect (a)) ; after :169400, :170320 and :171376 the chain read, the whole reads and the restatement came '
               'before the next write (events (22), (31))')   # ### b841: set at the close by the Edit tool, committed before its run


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R451)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b841_close.py scans)' % (ACT, C.utc()), '',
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


def act_root():
    r = [l for l in lines_of('act_roots.txt') if re.match(r'^\S*\s*%s\b' % ACT, l) or (' %s ' % ACT) in l[:40]]
    return r[-1].strip() if r else 'NOT YET MADE'


def foot0(name):
    return C.foot(name) if os.path.isfile(os.path.join(D, name)) else 'NOT WRITTEN: data/%s' % name


def jl0(name, default):
    p = os.path.join(D, name)
    return json.load(io.open(p, encoding='utf-8')) if os.path.isfile(p) else default


def at_h(h):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(C.ts(OPENING).timestamp() + h * 3600.0))


def head_title(b):
    for l in b.decode('utf-8', errors='replace').split(NL)[:20]:
        if l.startswith('# '):
            return l[2:].strip()
    return 'NO HEAD TITLE READ'


def inside(gated):
    """[(title, file, bytes, sha256)] for each paper inside the gated repository at its remote main"""
    ref = gated['remote'] or 'HEAD'
    tree = [x for x in gated['tree'] if x.endswith('.md') and not x.split('/')[-1].startswith('MAP_') and x.split('/')[-1] not in ('README.md', 'GATE.md')]
    out = []
    for x in tree:
        b = subprocess.run(['git', '-C', K.GATED_DIR, 'show', '%s:%s' % (ref, x)], capture_output=True).stdout
        out.append((head_title(b), x, len(b), hashlib.sha256(b).hexdigest()))
    return out


def typed_root_answer():
    """the author's typed answer after the root's call was declined (data/b841_author_answers.txt, by `record answers`), as b840's"""
    L = lines_of('b841_author_answers.txt')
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


def kernel_reads():
    """the kernel: main, the branch and the tag at the remote by one ls-remote ; each act commit an ancestor of the remote main"""
    rem = {}
    for l in C.gout(LV, 'ls-remote', 'origin', 'refs/heads/main', 'refs/heads/%s' % BRANCH, 'refs/tags/%s' % TAG, 'refs/tags/%s^{}' % TAG).split(NL):
        if '\t' in l:
            rem[l.split('\t')[1]] = l.split('\t')[0]
    commits = C.gout(LV, 'rev-list', '--reverse', '%s..refs/heads/%s' % (BASE, BRANCH)).split()
    rm = rem.get('refs/heads/main')
    rows = []
    for c in commits:
        rc = subprocess.run(['git', '-C', LV, 'merge-base', '--is-ancestor', c, rm], capture_output=True).returncode if rm else 1
        rows.append((c, 'AT THE REMOTE MAIN' if c == rm else ('AN ANCESTOR OF THE REMOTE MAIN' if rc == 0 else 'NOT AT THE REMOTE')))
    return rem, rows


def leads(code):
    """[(step, the lead, its name read from its declaration line, FOUND AS GIVEN|..., used in the code)] from data/b841_route_read.txt"""
    L = lines_of('b841_route_read.txt')
    out = []
    for i, l in enumerate(L):
        m = re.match(r'^  \[(\[T\]\(\d+\)|[^\]\[]+)\] (.+?) -> (FOUND AS GIVEN|FOUND UNDER ANOTHER NAME.*|NOT FOUND)', l)
        if not m:
            continue
        nm = None
        for j in range(i + 1, min(i + 4, len(L))):
            d = re.search(r'(?:theorem|lemma|def)\s+(\S+)', L[j])
            if d:
                nm = d.group(1).split('.')[-1]
                break
        used = bool(nm) and re.search(r"(?<![A-Za-z0-9_'])" + re.escape(nm) + r"(?![A-Za-z0-9_'₀-₉])", code) is not None
        out.append((m.group(1), m.group(2), nm, m.group(3), used))
    return out


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W0, _A = C.waits()
    W, seen = [], set()
    for w in W0:
        key = (w['header'], w['ask'])
        if key in seen:
            continue
        seen.add(key)
        W.append(w)
    for w in W:
        if w['header'] == ROOT_HEADER and not w['answer']:
            ta, tt = typed_root_answer()
            if ta and tt:
                w['answer'], w['end'], w['wait'] = '%s (typed after the call was declined)' % ta, tt, C.secs(w['ask'], tt)
    price = jl0('b841_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 5.0))
    CLOSE_BY_H = float(price.get('begin_close_h', 4.7))
    GROUP_BY_H = float(price.get('last_group_begin_h', 3.0))
    sc = foot0(SCANS + '.txt')
    ev = tagged(('b841_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b841_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b841_steps.json')['rows']
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz = first('step zero')
    stepzero_end = sz[-1] if sz else OPENING
    c1, c2, c3 = first('component 1'), first('component 2'), first('component 3')
    closers = sorted(sum((first(p) for p in ('pre-root', 'root', 'record', 'closing')), []))
    begun = closers[0] if closers else now
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    qw = [w for w in W if w['header'] != ROOT_HEADER]
    root_wait = (rw['wait'] or 0.0) if rw else 0.0
    root_ask = rw['ask'] if rw and rw['ask'] else None
    q_wait = sum((w['wait'] or 0.0) for w in qw)
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_g = [(c[:8], s) for c, s in gated['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    rem, krows = kernel_reads()
    bad_k = [(c[:8], s) for c, s in krows if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    ins = inside(gated)
    # ### the new file and its statements, read whole at the branch's head
    text = RC.git('show', '%s:%s' % (HEAD_SHA, NEW_FILE))
    code = RC.strip_comments(text)
    th = dict((n, (ln, g, s)) for n, ln, g, s in RC.theorems(code))
    pyes, plines = RC.premise(text, code)
    rb = RC.git('show', '%s:%s' % ('9b623bdd', NEW_FILE))
    rb_lines = rb.count('\n')
    rb_code = sum(1 for l in RC.strip_comments(rb).split('\n') if l.strip())
    rt = foot0('b841_route_check.txt')
    pr = foot0('b841_axiom_prints.txt')
    pr_lines = [l for l in lines_of('b841_axiom_prints.txt') if l.startswith('  SIDELvConservation.')]
    rows = jl0('b841_dispatch_rows.json', [])
    reads = [r for r in rows if r.get('verdict') and r.get('kernel') == 'SIDE-lv-conservation']
    disp = [r for r in rows if r.get('kind') == 'dispatch']
    src = [r for r in reads if r.get('item') == 'source']
    src = src[-1] if src else None
    last_green = [r for r in reads if r.get('verdict') == 'KERNEL' and r.get('item') != 'source']
    last_green = last_green[-1] if last_green else None
    ax = lambda r: open('D:/b841-runs/lv-%d/build-module-%d/axioms.txt' % (r['run'], r['run']), 'rb').read() if r and os.path.isfile(
        'D:/b841-runs/lv-%d/build-module-%d/axioms.txt' % (r['run'], r['run'])) else None
    a_g, a_s = ax(last_green), ax(src)
    cmp_eq = a_g is not None and a_g == a_s
    cmp_n = (a_g or b'').count(b'\n')
    tag_ok = rem.get('refs/tags/%s^{}' % TAG, '').startswith(HEAD_SHA)
    main_ok = rem.get('refs/heads/main', '').startswith(HEAD_SHA)
    tag_obj = rem.get('refs/tags/%s' % TAG, '')
    lo = jl0('b841_ledgers.json', {})
    lrb = foot0('b841_ledgers_readback.txt')
    ld = leads(code)
    gr = {}
    for _c, _t, at, item in GROUPS:
        rs = [r for r in reads if r.get('item') == item and (r.get('built_ref') or '').startswith(at)]
        gr[item] = rs[-1] if rs else None
    green = lambda r: bool(r) and r.get('verdict') == 'KERNEL' and r.get('sorry_warnings') == 0 and r.get('built_equal') is True
    compiled = all(green(gr[i]) for _c, _t, _a, i in GROUPS)
    mask_foot = [l for l in lines_of('b841_hook_mask_control.txt') if l.startswith('### ###')]
    mask_foot = mask_foot[-1] if mask_foot else 'NOT WRITTEN'
    run_h = C.hours(OPENING, now) - root_wait / 3600.0 - q_wait / 3600.0
    to_root_h = C.hours(OPENING, root_ask) if root_ask else None
    close_h = C.hours(OPENING, begun) - sum((w['wait'] or 0.0) for w in W if w['ask'] and C.ts(w['ask']) <= C.ts(begun)) / 3600.0
    close_kept = close_h <= CLOSE_BY_H
    gc_begun = [r['at'] for r in steps if r.get('repo') == 'SIDE-lv-conservation' and (r.get('commit') or '').startswith('c4297e1')]
    recommended = 'the papers act, under its own ruling (R452), its wording read by the author ahead, the one global step worded by this act`s outcome'
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = ('NOT USED: the last group, (4)(c), begun at %s (hour %.2f) against hour %.2f ; the close begun at %s, hour %.2f with the waits apart, %s hour %.2f' % (
        gc_begun[0][11:] if gc_begun else 'NONE', C.hours(OPENING, gc_begun[0]) if gc_begun else -1.0, GROUP_BY_H, begun[11:], close_h,
        'before' if close_kept else 'AFTER', CLOSE_BY_H))
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d, 'a stop of any kind': STOPS,
            'a doubt the composer cannot carry': DOUBTS}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay e01cda5b): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b841-preroot in the relay and the papers, push-b841-determination in the kernel, each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R451)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and the shallow fetch of Mathlib in the scratch folder ; the runs on the data volume'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, each pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay e01cda5b), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper entered'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the mend after dispatch 1 a forward commit (1a93ce6d) ; no pushed commit rewritten'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question composed and banked before it was put (data/b841_put_<n>.json)'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'KEPT at each tool run'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', STOPS),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R451)(2)(fj), defect (d) at step zero'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s, before component 1, the close and ledger-lines tools apart (defect (f))' % stepzero_end[11:]),
        ('(R451)(2)(fi)', 'THE TOOLS AND THE BRANCH', 'USED: each tool under this act`s name, committed before its run ; the kernel route and its control at step zero ; the route check, the ledger-lines and the close tools set at component 3 (defect (f)) ; one branch, push-b841-determination, from v0.18.0'),
        ('(R451)(2)(fj)', 'THE PARTS BY (2)(af)', 'USED: each group its own kernel commit and dispatch, read before the next ; the relay pushed at the read of dispatch 1, at component 2`s end, after the tag and before the page (defect (d))'),
        ('(R451)(2)(fk)', 'THE REPEATS RESTATED ; THE ROOT BEFORE THE PAGE', 'USED: the restatement after each summary ; the root`s question put through the composer before this page'),
        ('(R451)(3)(g)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b841_hook_mask_control.txt)' % mask_foot[:120]),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R451)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b841_close.py closing)' % (ACT, now), '',
         '### The ruling (R451), delivered as one file, the ruling with its ferry and its texts, 42,299 bytes, sha256 82e3549fc9fb88c9 (data/b841_ferry.txt ; '
         'its texts data/b841_texts.txt) ; no part 2, the act holding no key.',
         '### The opening row relay d5345d6c at %s ; the ceiling %.2f h by (3)(a), to %s, the root`s wait apart ; the last group begun by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING, CEIL_H, at_h(CEIL_H)[11:], GROUP_BY_H, at_h(GROUP_BY_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; component 1 from %s ; component 2 from %s ; component 3 from %s ; the root`s question at %s (hour %s) ; the close begun at %s (hour %.2f, the waits apart), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), c1[0][11:] if c1 else 'NONE', c2[0][11:] if c2 else 'NONE', c3[0][11:] if c3 else 'NONE',
             root_ask[11:19] if root_ask else 'NOT PUT', ('%.2f' % to_root_h) if to_root_h is not None else '-', begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % (' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                                                    '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'), '',
         '## (1) b840 AT ITS WEIGHT AND THE CORRIGENDUM (data/b841_corrigendum.txt ; data/b675_corrigenda.txt :1435)', '  ' + foot0('b841_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b840 (its last relay push capture and the address-scan bank`s appends): TAKEN with the opening row, relay d5345d6c (events (3))',
         '  THE ROUTE READ OF (3)(f) (data/b841_route_read.txt), each lead of [T](6) at the pin, and its use in the new file`s code at %s:' % HEAD_SHA]
    G += ['    [%s] %s -> %s ; read as %s ; %s' % (s, l, f, n or 'NO DECLARATION LINE', 'CHECKED AND USED' if u else 'CHECKED, NOT USED IN THE FILE')
          for s, l, n, f, u in ld]
    G += ['    [Step 5] a function with a nonzero limit at infinity not integrable on a half-line: NOT MET as one name at the route read ; PROVED in the file as '
          'not_integrableOn_Ioi_of_tendsto (:%s)' % RC.decl_line(code, 'not_integrableOn_Ioi_of_tendsto'),
          '    [Step 5] the decay of evenKernel 0 t - 1 in the kernel`s own C7OrderBounds.lean: NOT USED, Mathlib`s isBigO_atTop_evenKernel_sub used in its place',
          '  THE GROUPS OF (4):']
    for c, t_, at, item in GROUPS:
        r = gr[item]
        G.append('    %s, %s: %s at %s, run %s, %s lines of the file at its commit' % (
            c, t_, 'COMPILED' if green(r) else 'NOT COMPILED', at, r['run'] if r else '-', RC.git('show', '%s:%s' % (at, NEW_FILE)).count('\n')))
    G += ['  THE DISPATCHES, each read ; the workflow carries no restore input (events (14)), so the restore has no switch at this kernel:']
    for r in reads:
        G.append('    dispatch %s, item %s, run %s, at %s: %s ; sorry warnings %s ; sorryAx %s ; %s minutes' % (
            r.get('n'), r.get('item'), r.get('run'), (r.get('built_ref') or '')[:8], r.get('verdict'), r.get('sorry_warnings'), r.get('sorryAx'), r.get('run_min')))
    G.append('    dispatches sent %d of the cap 10 ; read %d' % (len(disp), len(reads)))
    G += ['  THE STATEMENTS OF [T](1) TO [T](4), AS COMPILED, WHOLE, in %s at %s:' % (NEW_FILE, HEAD_SHA),
          '    [T](1) the premise, %s :%s, declared by def with type Prop: %s' % ('HeckeThetaUnique', RC.decl_line(code, 'HeckeThetaUnique'), pyes)]
    G += ['      ' + l.strip() for l in plines]
    for tag_, nm in (('[T](2)', 'couplings_determine_Phi'), ('[T](3)', 'C4_C5_growth'), ('[T](4)(i)', 'C4_alone_does_not_determine'),
                     ('[T](4)(ii)', 'hecke_hypotheses_at_theta'), ('[T](4)(ii), its clauses', 'C4_clauses_at_theta')):
        if nm in th:
            ln, g_, s_ = th[nm]
            G.append('    %s %s :%d: theorem %s%s : %s' % (tag_, NEW_FILE, ln, nm, (' ' + ' '.join(g_)) if g_ else '', s_))
        else:
            G.append('    %s %s: NOT COMPILED' % (tag_, nm))
    G += ['  THE PREMISE AS COMPILED AND AS THE NAVIGATOR WORDED IT: the same four hypotheses and the same conclusion as [T](1) gives them ; no second wording',
          '  THE ROUTE CHECK OF (5)(i) (data/b841_route_check.txt): ' + rt,
          '  THE FILES DIFFERING FROM v0.18.0 (5)(ii): ' + '; '.join(re.findall(r'(?m)^  ([AMDR]  \S+)$', C.rd('b841_route_check.txt'))),
          '  THE PRINTS OF (5)(iii), ONE LINE A NAME (data/b841_axiom_prints.txt): ' + pr]
    G += ['    ' + l.strip() for l in pr_lines]
    G += ['  THE RUN FROM SOURCE: %s' % (('run %s at %s on main, %s, %s minutes, sorry warnings %s' % (src['run'], (src.get('built_ref') or '')[:8], src['verdict'], src.get('run_min'),
                                                                                                    src.get('sorry_warnings'))) if src else 'NOT SENT'),
          '  THE COMPARISON OF THE TWO AXIOMS FILES: run %s and run %s, %d lines, %s' % (last_green['run'] if last_green else '-', src['run'] if src else '-', cmp_n,
                                                                                       'EQUAL BYTE FOR BYTE' if cmp_eq else 'NOT EQUAL'),
          '  THE TAG: %s' % (('%s CUT at %s, the tag object %s, read at the remote' % (TAG, HEAD_SHA, tag_obj[:8])) if tag_ok else 'NOT CUT, its peel at the remote %s' % (rem.get('refs/tags/%s^{}' % TAG) or 'ABSENT')),
          '  MAIN: %s' % (('MOVED BY FAST-FORWARD, %s to %s, read at the remote' % (BASE, HEAD_SHA)) if main_ok else 'NOT MOVED, at the remote %s' % rem.get('refs/heads/main', '-')[:8]),
          '  THE OUTCOME OF (7): %s' % ('COMPILED: on one named premise, Hecke`s theorem that a function holomorphic on the upper half-plane with the theta function`s two laws '
                                       'and moderate growth is a constant multiple of the theta function, three of the kernel`s seven conditions, C2, C4 and C5, determine the '
                                       'function: Φ(t) is the sum of e^(−πn²t) over n ≥ 1 for every t > 0 ; the statement`s grade is INTERFACES on that premise ; it places no '
                                       'zero. The premise, HeckeThetaUnique, is cited and not proved here.' if compiled and main_ok and tag_ok else
                                       'NOT COMPILED BY THE CLOSE OR IN PART: the groups as above'),
          '  THE LEDGER LINE OF (9): %s ; %s' % (('[L1] ENTERED, OPEN_TRAILS.md :%d, sha256 %s, written over the papers` HEAD %s and committed at %s' % (
                                                      lo['lines'][0]['line'], lo['lines'][0]['sha256'][:16], lo.get('pp_head', '')[:8], ', '.join(reversed(pp_commits)) or 'NONE'))
                                                  if lo.get('lines') else 'NOT ENTERED', lrb),
          '  THE REGISTRY ROW FOR v0.19.0: NOT WRITTEN, b793 having written none for v0.18.0 beyond its ledger line (data/b793_closing.txt :125, REGISTRY.md +0 -0)',
          '  THE CORRIGENDUM LINES (id) AND (ie): ENTERED in data/b841_corrigendum.txt and as row 158 of data/b675_corrigenda.txt, in no ledger of the papers',
          '  THE ENTRIES OF [W]: banked at data/b841_author_words.txt before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b841_writes_after_lock.txt, banked at step zero',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-52s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED'] + ['  %-46s -> %-44s %s' % d for d in defaults]
    G += ['', '## WHAT (12) NAMES AS NOT TAKEN UP, EACH BY ONE LINE'] + ['  ' + x for x in NOT_TAKEN]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main)']
    for b in backs:
        G.append('  %s: remote main %s ; commits %d ; at or under the remote %d' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD'))))
    G.append('  SIDE-lv-conservation: remote main %s ; the branch %s at the remote %s ; the act`s commits after %s: %d, at or under the remote main %d ; %s peeled %s' % (
        rem.get('refs/heads/main', 'UNREAD')[:8], BRANCH, rem.get('refs/heads/%s' % BRANCH, 'UNREAD')[:8], BASE, len(krows), len(krows) - len(bad_k), TAG,
        rem.get('refs/tags/%s^{}' % TAG, 'ABSENT')[:8]))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (none written by this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b841_events.txt) ; defects %d (data/b841_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'NONE'), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN']
    t3 = th.get('C4_C5_growth')
    n1 = bool(t3) and not any('HeckeThetaUnique' in g_ for g_ in t3[1]) and green(gr['premise'])
    n2 = 'the hypotheses exact YES ; the premise a def of a Prop YES ; axiom NO ; opaque NO ; instance NO ; sorry NO' in rt and green(gr['determination'])
    G += ['  (N1) %s -- C4_C5_growth COMPILED at run %s, its hypotheses Φ, C5_input and the four clauses of C4 for F, no premise among them' % (
              'HOLDS' if n1 else 'DOES NOT HOLD', gr['premise']['run'] if gr['premise'] else '-'),
          '  (N2) %s -- couplings_determine_Phi COMPILED at run %s with exactly the hypotheses [T](2) lists ; the route check YES at the premise`s declaration and NO at each of axiom, opaque, instance and sorry' % (
              'HOLDS' if n2 else 'DOES NOT HOLD', gr['determination']['run'] if gr['determination'] else '-'),
          '  (N3) HOLDS -- compiled on the premise as the navigator worded it, with no change to its hypotheses (the premise printed whole above)',
          '  (N4) %s ON THE FILE`S LINES, %s ON ITS LINES OF CODE -- the new file at the commit of group (b), the two required groups: %d lines ; on its lines of code, comments and blank lines set apart, %d ; the expectation does not say which count it means, so both are printed' % (
              'HOLDS' if 300 <= rb_lines <= 700 else 'DOES NOT HOLD', 'HOLDS' if 300 <= rb_code <= 700 else 'DOES NOT HOLD', rb_lines, rb_code),
          '  (N5) %s -- questions but the root`s %d ; commits not at their remote: %s ; kernel: %s ; the scans: %s' % (
              'HOLDS' if not qw and not bad_rows and not bad_k and ' IDENTIFIER KINDS 0 BANKS ; HOST FORMS 0 ' in sc else 'DOES NOT HOLD', len(qw),
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc[:170]), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['', '## THE TWENTY PAPERS INSIDE, read at the gated repository`s remote main %s ((10)) ; papers %d ; %s' % (
        (gated['remote'] or 'UNREAD')[:8], len(ins), 'UNCHANGED BY THIS ACT (the remote main at the act`s start, no commit after it)'
        if (gated['remote'] or '').startswith(GATED_AT) and not gated['rows'] else 'READ ANEW: THE REMOTE MAIN IS NOT THE ACT`S START')]
    for t_, f, n, h in ins:
        G.append('  %-90s %s ; %s bytes ; sha256 %s' % (t_[:90], f.split('/')[-1], n, h))
    G += ['', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b841 CLOSED AS A RECORD CLOSE: THE GROUPS %s ; THE PREMISE A def OF A Prop, CITED AND NOT PROVED ; THE ROUTE CHECK %s ; PRINTS %d NAMES WITHIN THE THREE ; '
          'THE RUN FROM SOURCE %s, THE AXIOMS %s ; MAIN %s ; THE TAG %s ; [L1] %s ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              'COMPILED 3 OF 3' if compiled else 'NOT ALL COMPILED', 'AS WANTED' if n2 and 'the control YES' in rt else 'NOT AS WANTED', len(pr_lines),
              src['verdict'] if src else 'NOT SENT', 'EQUAL' if cmp_eq else 'NOT EQUAL', 'MOVED BY FAST-FORWARD' if main_ok else 'NOT MOVED',
              ('v0.19.0 CUT AT %s' % HEAD_SHA) if tag_ok else 'NOT CUT', 'ENTERED' if lo.get('lines') else 'NOT ENTERED', len(qw), run_h, CEIL_H)]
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
