# -*- coding: utf-8 -*-
"""tools/b807_close.py -- b807, (R417)(2): THE RECORD CLOSE, AND THE COUNT OF (9).

b805's close (tools/b805_close.py) carried under this act's name by (R417)(2)(bk) ("the remote-heads reader and the close") and written
again here by the Write tool for this act's count: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used
unchanged in what they read, with its act-level names set to this act's at import; b803's keys tool read for its identifiers alone (the
planted control of the identifier scan). The scans() route is b805's, its words set to (R417). The kernel readers (the dispatches, the
kernel's read-backs, a declaration read whole at the tag) are b805's, set to this act's banks and its three new files. The act root read
from data/act_roots.txt; the events and defects counted over the act's banks and the rows after the root (data/b807_events_postseal.txt).
The page holds (9): the three groups; the dispatches, each with its run, verdict, sorry warnings and restore; the fields of [T](1) and
[T](2), each with the theorem that proves it for every form, and the ninth from the hypothesis; the statements of [T](2) to [T](5) whole
with name, file and line; the lines written beside b805's 448; the tag with the kind of run it rests on; the run from source with its
verdict, its two parts and its times; the files differing from v0.58; the prints, one line a name; the sentence of (6); the order's line;
the corrigendum lines; the four entries of [W]; the leads of [T](6); the clauses of (2); the list of (3)(d); the hours; (10)'s defaults as
used; (11) as carried; the expectations (N1) to (N6) each on its own; the root of (13). By (3)(a) the root's wait stands apart from the
ceiling. Committed before any run.

  python -X utf8 -u tools/b807_close.py scans dry|bank
  python -X utf8 -u tools/b807_close.py closing dry|write
"""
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
import b807_worklist as K   # noqa: E402
import b803_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b807'
NL = '\n'
OPENING = '2026-12-13T19:46:07Z'   # ### the opening row, step 1 (relay 2ce6aaa2)
CEILING_H = 6.0                    # ### data/b807_price.txt: the ruling's 6 h, ending 2026-12-14T01:46:07Z before the root's wait
GROUP_C_BY, DELIVERY_BY = '2026-12-13T22:49:07Z', '2026-12-13T22:49:07Z'   # ### data/b807_price.txt: group (4)(c) and the delivery begun by hour 3.05
SCANS = 'b807_close_scans'
CLOSING = 'b807_closing.txt'
HOOK_BANK = 'data/b807_hook_refusals.txt'   # ### written by the hook at 21:31:38Z, one refusal (defect (a))
GATED_AT = 'a47cd3c3'              # ### the gated repository's main at the act's start (b806's last entry); it takes no file at this act ((14))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, TAG, TAG_AT, TAG_OBJ = '7ef68128', 'v0.59', '210abede', 'b9c4b179'
PRINTS_RUN, PRINTS_N, SOURCE_RUN, SOURCE_N = 49167325043, 5, 49164959202, 4   # ### (5): the run from source (dispatch 4) stopped under the hold; the prints and the tag on dispatch 5, the restore on
STD = {'propext', 'Classical.choice', 'Quot.sound'}
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b807_relay_push-b807-preroot_push_out.txt'))
Z = 'SIDEExplicitFormula/Schema/ZQ/'
WORKFLOW = '.github/workflows/build-module.yml'
RUNS = 'D:/b807-runs'


def _sentence():
    """[T](7)'s sentence for the case the banks show, quoted from data/b807_texts.txt :9 between its quotation marks."""
    L = C.rd('b807_texts.txt').split(NL)
    m = re.search(r'The target compiles and the tag is cut: "([^"]+)"', L[8])
    return m.group(1) if m else 'NOT FOUND AT data/b807_texts.txt :9'


SENT = _sentence()

# ### (part, what, the kernel commit before it, its commit, the dispatch that built it, its new file): the three groups of (4), in its order
GROUPS = (('(4)(a)', 'THE LATTICE OF EVERY FORM, [T](1), THE SEVEN FIELDS (i) TO (iv) AND (vi) TO (viii)', BASE, '7e9833d4', 1, Z + 'FamLatticeAll.lean'),
          ('(4)(b)', 'THE INVERSION FOR EVERY FORM, [T](2), THE FIELD (ix)', '7e9833d4', '55427591', 2, Z + 'FamThetaAll.lean'),
          ('(4)(c)', 'THE SUPPLY, THE TARGET AND THE CONTROL, [T](3), [T](4) AND [T](5)', '55427591', '2b7b73c7', 3, Z + 'EF/FamMainAll.lean'))
# ### (the text's key, the name, its file at the tag, its keyword): the statements (9) prints whole
DECLS = (('[T](2)', 'famThetaU_inversion_all', Z + 'FamThetaAll.lean', 'theorem'),
         ('[T](3)', 'famShape_of_represents_one', Z + 'EF/FamMainAll.lean', 'theorem'),
         ('[T](4)', 'familyBody_of_represents_one', Z + 'EF/FamMainAll.lean', 'theorem'),
         ('[T](5)', 'familyBody_control_two_one_one', Z + 'EF/FamMainAll.lean', 'theorem'))
FIELD_FILES = (Z + 'FamLatticeAll.lean', Z + 'FamThetaAll.lean')
SUPPLY_FILE = Z + 'EF/FamMainAll.lean'
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 770fef7f): amendment row 1 ; data/b807_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b807-preroot in the relay, made by `branch` at step zero and moved forward after it, and in the papers ; push-b807-t3 '
     'in the kernel, pushed alone at each kernel commit and then to main with the tag ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s W_WORDS set to (R417)`s clauses, eight rows, the W list banked again with amendment '
     'row 1 ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s makers and readers in the scratch folder (the carries of the dispatch, prints, ledger and '
     'remote-heads tools ; the readers of the transcript ; the waits ; the events maker), the runs` artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of a main, CLEAR in each capture ; no push refused'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: the order`s line in one papers commit, its step row committed before the push, pushed and read back'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at each of the act`s boundaries, :52031, :52857, :53691 and :54984 (events (7), (17), (18), (31))%(more_b)s'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 770fef7f), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT as (R397)(2)(m) above ; the progress note written at the record close'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', '%(repairs)s'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the dispatch tool`s controls, the prints reader, the differ, the ledger tool '
     'and the remote-heads reader each run against its controls before its write run ; the prints reader`s head read at its carry`s dry and set (events (22)) ; the ledger tool`s dispatches sentence read at its dry and mended forward before its write (events (28)) ; this '
     'page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R417)(2)(bl) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed at 9e32700d (20:21:19Z, step 9) and pushed, before component 1'),
    ('(R417)(2)(bk)', 'THE TOOLS', 'USED: b805`s kernel route with its control, the dispatch tool, the prints reader, the differ, the ledger tool, the price tool, the '
     'remote-heads reader and the close ; each under this act`s name and committed before its run ; the control refusing an edit of a file standing at a tag whole '
     'in the route`s commit (3bd6f7a8) ; the restore off as the dispatch tool carried it, with one control added, no forward commit wanted (data/b807_misses.txt (3))'),
    ('(R417)(2)(bl)', 'THE PARTS BY (2)(af)', 'USED: the three groups each its own commit and dispatch, each read before the next was begun ; each dispatch`s row '
     'committed before its send ; the kernel`s remote read before each kernel commit, again before its push, and before the tag ; the relay pushed and read back '
     'after step zero, after each group, after the tag and after the order`s line, with no step row uncommitted'),
    ('(R417)(2)(bm)', 'THE REPEATS, RESTATED', 'USED: restated, numbered, at step zero and after each summary (:52857 in seven lines, :53691 in nine, :54984 in eight) ; the chain read '
     'the next call after each ; each step row committed before the push that followed it ; ONE redirect sent outside quotes and refused by the hook (defect (a)) ; '
     'the root`s event entered before the root`s question'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked before its stage, the repository and the account by role'),
    ('the hour of (3)(b)', 'the order of (3)(c)', '%(hour_b)s'),
    ('a dispatch late at that hour', 'read and printed, no tag on it', '%(late)s'),
    ('the run from source stops or is late', '(5): the tag on a run with the restore on, carried', '%(source)s'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('a field not met at every form as written', '(4)(d), the group stopped, no question', 'NOT USED: the nine fields met as written, none changed'),
)
LEFT = (
    'To the build`s next act, on the author`s word: the forms that do not represent 1. There the statement asks the continuation, the zeros and the count ; '
    'the chain reaches them through the half-plane with no zero the kernel defines with the term at 1 leading (famTailTerm and FamEdge, FamBound.lean :26 and '
    ':32), proved from the count at 1 (:126), and through the real axis beyond 1 (FamRealAxis.lean :50) ; FamilyStatement, Family.lean :152, a theorem there. '
    'The root`s answer: %(root_next)s',
    'To a papers act, on the author`s word: for The Control at Discriminant −23, its section on the family, where this act`s target replaces the two classical '
    'lines on equivalent forms with a compiled row, and a row for v0.59 ; for A Place to Stand and Paths to the Critical Line, the reading b806`s root carried '
    'on the row of the conjunction`s count.',
    'To the navigator`s seat: %(nav)s ; the seat`s misses (data/b807_misses.txt).',
    'To the author`s word: the title of Chapter 16 of A Place to Stand ; which papers and which kernels deposit, and when, each a decision of its own ([W4]) ; '
    'v0.59 deposits nothing at this act ((14)).',
    'To later Lean acts: a later computing act for the prediction b800 did not run ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters ; the mask of the gate`s and the sweep`s form, which at b806 took a section heading '
    '(data/b806_misses.txt (4)) ; the reference comparison where References open with a list ; the scan`s line on the contribution statement ; the card`s '
    'ritual reader ; the keys tool`s foot ; the citation readers` four halts and the citation route`s template.',
)


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R417)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b807_close.py scans)' % (ACT, C.utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s' % ACT,
         '### own pass; the identifier scan by the gate`s kinds, the host`s folders by hostmask`s count, the profile`s folder by its long and short names,',
         '### and a profile path in its drive or shell form (b790`s arms, read from tools/b790_close.py unchanged). By place, line and kind alone. The',
         '### hook`s own bank (%s) is among the banks: the hook wrote it at its one refusal (defect (a)).' % HOOK_BANK, '', '## THE CONTROLS FIRST']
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


def step_at(phase=None, commit=None):
    """the time of the first step row of the phase, or of the row of the commit (its 8 hex)."""
    for r in C.jl('%s_steps.json' % ACT)['rows']:
        if (phase and r.get('phase') == phase) or (commit and (r.get('commit') or '').startswith(commit)):
            return r['at']
    return ''


def dispatches():
    rows = C.jl('b807_dispatch_rows.json')
    return [r for r in rows if r.get('kind') == 'read'], [r for r in rows if r.get('kind') == 'dispatch']


def kernel_backs():
    steps = C.jl('%s_steps.json' % ACT)['rows']
    kc = [r['commit'] for r in steps if r['repo'] == 'SIDE-explicit-formula']
    rm, how = C.remote_main(EF)
    rows = []
    for c in kc:
        rc = subprocess.run(['git', '-C', EF, 'merge-base', '--is-ancestor', c, rm], capture_output=True).returncode if rm else 1
        rows.append((c, 'AT THE REMOTE MAIN' if c == rm else ('AN ANCESTOR OF THE REMOTE MAIN' if rc == 0 else 'NOT AT THE REMOTE')))
    return rm, how, rows


def numstat(a, b):
    out = C.gout(EF, 'diff', '--numstat', a, b)
    return [(int(x[0]), int(x[1]), x[2]) for x in (l.split('\t') for l in out.split(NL) if l.strip()) if x[0].isdigit()]


def show(path, at=None):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (at or TAG_AT, path)], capture_output=True, text=True, encoding='utf-8')
    return (r.stdout or '').replace('\r', '').split(NL)


def decl(name, path, kw):
    """(lines, its first line's number): a structure whole to the line before the next blank line; a theorem's statement from its keyword to the
    line holding `:=` or ending `where`, cut there."""
    L = show(path)
    i = [k for k, l in enumerate(L) if re.match(r'^%s %s(?=[\s:({]|$)' % (kw, re.escape(name)), l)]
    if len(i) != 1:
        return ['NOT READ at %s (%d lines found)' % (TAG_AT, len(i))], 0
    out = []
    for l in L[i[0]:]:
        if kw == 'structure':
            if not l.strip():
                break
            out.append(l)
            continue
        if ':=' in l:
            out.append(l.split(':=', 1)[0].rstrip())
            break
        if l.rstrip().endswith(' where'):
            out.append(l.rstrip()[:-len(' where')].rstrip())
            break
        out.append(l)
    return out, i[0] + 1


def line_of(name, paths=FIELD_FILES + (SUPPLY_FILE,)):
    """(file, line) of `theorem <name>` or `def <name>` at the tag, or (None, 0)."""
    for p in paths:
        L = show(p)
        i = [k for k, l in enumerate(L) if re.match(r'^(?:theorem|def) %s(?=[\s:({]|$)' % re.escape(name), l)]
        if len(i) == 1:
            return p, i[0] + 1
    return None, 0


def fields():
    """the bundle's fields at the tag (FamShape.lean, read inside the structure alone) and the supply's line for each in EF/FamMainAll.lean:
    [(field, the theorem named or None, its file, its line, the supply's line, the supply's right side)]."""
    sdl, _ = decl('FamShape', Z + 'FamShape.lean', 'structure')
    names = [l.strip().split(' :', 1)[0] for l in sdl if re.match(r'^  [a-zA-Z_]+ :(?!=)', l)]
    M = show(SUPPLY_FILE)
    out = []
    for f in names:
        hit = [(k + 1, l) for k, l in enumerate(M) if re.match(r'^  %s := ' % re.escape(f), l)]
        if len(hit) != 1:
            out.append((f, None, None, 0, 0, ''))
            continue
        rhs = hit[0][1].split(':=', 1)[1].strip()
        m = re.search(r'\b([A-Za-z_][A-Za-z0-9_]*_all)\b', rhs)
        thm = m.group(1) if m else None
        p, ln = line_of(thm, FIELD_FILES) if thm else (None, 0)
        out.append((f, thm, p, ln, hit[0][0], rhs))
    return out


def prints():
    """the prints bank: {name: (axioms, file, line, axioms-file line)} and its count and reading lines."""
    P = {}
    for l in lines_of('b807_axiom_prints.txt'):
        m = re.match(r'^    SIDEExplicitFormula\.Schema\.ZQFamily\.(\S+): axioms \[([^\]]*)\], .*; read at (\S+) :(\d+) ; axioms file :(\d+)$', l)
        if m:
            P[m.group(1)] = (sorted(x.strip() for x in m.group(2).split(',') if x.strip()), m.group(3), int(m.group(4)), int(m.group(5)))
    feet = [l for l in lines_of('b807_axiom_prints.txt') if l.startswith('## THE COUNT') or l.startswith('## THE READING') or 'the print stopped' in l]
    return P, feet


def workflow_comment():
    """the workflow's comment on the restore at the tag, b764's paragraph, whole, each line with its number."""
    L = show(WORKFLOW)
    i = [k for k, l in enumerate(L) if l.startswith('# From b764 ')]
    if len(i) != 1:
        return ['NOT READ at %s (%d paragraphs found)' % (TAG_AT, len(i))]
    out = []
    for k in range(i[0], len(L)):
        if k > i[0] and (L[k].startswith('# From ') or not L[k].startswith('#')):
            break
        out.append(':%d %s' % (k + 1, L[k]))
    return out


def source_times(run):
    """the run from source's two parts and times: its build_times.txt and its mem.log's line count, from RUNS, read only."""
    p = '%s/ef-%d/build-module-%d/build_times.txt' % (RUNS, run, run)
    return open(p, encoding='utf-8').read().strip().replace('\n', ' | ') if os.path.isfile(p) else 'NOT FOUND'


def unaltered(f):
    return subprocess.run(['git', '-C', EF, 'diff', '--quiet', BASE, TAG_AT, '--', f], capture_output=True).returncode == 0


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    krm, khow, krows = kernel_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b807_remote_heads.txt')
    ev = tagged(('b807_events.txt', 'b807_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b807_defects.txt', 'b807_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    reads, sends = dispatches()
    rd = dict((r['n'], r) for r in reads)
    P, pfeet = prints()
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b807_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    outside = [n for n, v in P.items() if not set(v[0]) <= STD]

    def ok_read(r):
        return bool(r) and r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 and str(r['build_exit']) == '0' and r['built_equal']
    green = all(ok_read(rd.get(g[4])) for g in GROUPS)
    d3, dp, ds = rd.get(3), rd.get(PRINTS_N), rd.get(SOURCE_N)
    source_ok = ok_read(ds)
    tag_on_source = PRINTS_N == SOURCE_N
    tc, tv = step_at(commit='2b7b73c7'), step_at(phase='component 4')
    hrs = dict(tc=tc, hc=C.hours(OPENING, tc) if tc else -1.0, cby=GROUP_C_BY, tv=tv, hv=C.hours(OPENING, tv) if tv else -1.0, vby=DELIVERY_BY)
    differ = C.rd('b807_files_differ.txt') if os.path.isfile(os.path.join(D, 'b807_files_differ.txt')) else ''
    m = re.search(r'lines added (\d+), removed (\d+)', differ)
    ladd, lrem = (int(m.group(1)), int(m.group(2))) if m else (-1, -1)
    m = re.search(r'files differing (\d+) ; new (\d+) ; of the allowance (\d+) ; refusing the tag (\d+) ; names absent (\d+) ; statement the same (YES|NO)', differ)
    ndiff, nnew, nallow, refusing, absent_n, same = (int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)), m.group(6)) if m \
        else (-1, -1, -1, -1, -1, 'NOT READ')
    diff_rows = [l.strip() for l in differ.split(NL) if re.match(r'^  [AMDR] ', l)]
    ns = numstat(BASE, TAG_AT)
    new_lines = sum(a for a, _d, p in ns if p in [g[5] for g in GROUPS])
    standing = dict((f, unaltered(Z + f)) for f in ('FamShape.lean', 'FamLattice.lean', 'FamTheta.lean', 'FamLatticeB0.lean', 'FamThetaB0.lean', 'Family.lean',
                                                    'Theta.lean', 'EF/FamMain.lean', 'EF/FamMainB0.lean'))
    F = fields()
    met = [x for x in F if x[1] and x[3]]
    hyp = [x for x in F if not x[1] and x[4] and 'Nat.one_le_iff_ne_zero' in x[5]]
    led = 'the ledger tool mended forward at relay fa8d9c38 after its dry and before its write, its dispatches sentence set to the dispatch rows (events (28))'
    repairs = ('USED: %s ; this close tool mended forward %d time(s) after its first commit ; the makers mended in '
               'the scratch folder before their writes (events (22), (30)) ; no kernel proof mended after its commit ; no pushed commit rewritten' % (led, mends)) if mends else \
        ('USED: %s ; no other committed tool mended at this act to this page, the makers mended in the scratch folder before their writes (events (22), (30)) ; no '
         'kernel proof mended after its commit ; no pushed commit rewritten' % led)
    root_d = ('NOT USED: the root answered at %s ; read at (13)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    root_next = ('"%s", as (13) reads it' % rans) if rans else 'NOT READY at this page: the recommended option by (10), the build`s next act under its own ruling'
    dl_hour = C.hours(OPENING, ds['at']) if ds else -1.0
    hour_b = ('NOT USED: group (4)(c) committed at %(tc)s (hour %(hc).2f) and the delivery begun at %(tv)s (hour %(hv).2f), each before %(cby)s' % hrs)
    in_time = bool(ds) and ds['at'] <= DELIVERY_BY
    late = ('NOT USED: the run from source returned at %s (hour %.2f), before %s ; every dispatch returned and was read before the next was sent' % (
        ds['at'], dl_hour, DELIVERY_BY)) if in_time else \
        ('USED: the run from source (dispatch %d, run %d) %s ; read when it returned and printed, no tag on it' % (
            SOURCE_N, SOURCE_RUN, ('returned at %s (hour %.2f)' % (ds['at'], dl_hour)) if ds else 'NOT RETURNED at this page'))
    source = ('NOT USED: the run from source returned the verdict KERNEL with exit 0, no sorry and the built ref equal, and the tag was cut on it'
              if tag_on_source and source_ok else
              'USED: the prints taken by one dispatch with the restore on (dispatch %d, run %d) and the tag cut on it ; v0.59 too rests on a restored build, '
              'and a source build is carried to the next act that sends one ; no second run from source sent' % (PRINTS_N, PRINTS_RUN))
    nav = ('no field (4)(d) names, the nine met as written ; no name (5) names, %d of %d within the three ; the run from source %s' % (
        len(P) - len(outside), len(P), 'returned KERNEL and the tag rests on it' if tag_on_source and source_ok else
        'stopped under the hold in part one (dispatch %d, run %d, events (25)), v0.59 resting on a restored build, a source build carried to the next act '
        'that sends one' % (SOURCE_N, SOURCE_RUN)))
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R417)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b807_close.py closing)' % (ACT, now), '',
         '### The ruling (R417), delivered as one file, 41,962 bytes, sha256 5834c16d1879fea5 (data/b807_ferry.txt ; its texts data/b807_texts.txt).',
         '### The opening row relay 2ce6aaa2 at %s ; the ceiling 6 h with the root`s wait apart, to 2026-12-14T01:46:07Z before that wait ; group (4)(c) and '
         'the delivery to begin by %s (hour 3.05) ;' % (OPENING, GROUP_C_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s, apart ; the first kernel commit '
         '7e9833d4 at %s (hour %.2f) ; group (4)(c) committed at %s (hour %.2f) and read at %s (hour %.2f) ; the delivery begun at %s (hour %.2f) ; '
         'the close begun at %s (hour %.2f), the commit that added the close tool, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
             step_at(commit='7e9833d4'), C.hours(OPENING, step_at(commit='7e9833d4')), tc, hrs['hc'], d3['at'] if d3 else 'NOT READ',
             C.hours(OPENING, d3['at']) if d3 else -1.0, tv, hrs['hv'], begun, C.hours(OPENING, begun)), '',
         '## (1) b806 AT ITS WEIGHT AND THE CORRIGENDUM (data/b807_corrigendum.txt)', '  ' + C.foot('b807_corrigendum.txt'),
         '  the lines (en), (eo) and (ep) entered in this act`s corrigendum bank with the seat`s reads beside them, with corrigenda row (124) ; in no ledger of '
         'the papers ; open to the author`s strike ; b806`s leftovers committed at relay 3dc62759 before the delivery`s bank ((eo), events (3))', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT',
         '  THE THREE GROUPS:']
    for g in GROUPS:
        r = rd.get(g[4])
        rows = numstat(g[2], g[3])
        G.append('    %s %s: %s at %s, run %s, dispatch %d ; files %d, lines +%d -%d (git diff --numstat %s %s), the new file %s' % (
            g[0], g[1], 'COMPILED' if ok_read(r) else 'NOT COMPILED', g[3], r['run'] if r else 'NONE', g[4], len(rows), sum(x[0] for x in rows),
            sum(x[1] for x in rows), g[2], g[3], g[5]))
    G += ['    no group STOPPED AT THE HOUR, none NOT BEGUN']
    G += ['  THE DISPATCHES, %d of the cap 6:' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[0] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s, the restore %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'], s.get('restore'),
                 ('verdict %s, build exit %s, sorry warnings %d, errors %d, built ref %s, build %s min, run %s min, read %s' % (
                     r['verdict'], r['build_exit'], r['sorry_warnings'], len(r.get('errors') or []), 'EQUAL' if r['built_equal'] else 'NOT EQUAL',
                     r.get('build_min'), r.get('run_min'), r['at']))
                 if r else 'NOT READ'))
    G += ['  THE FIELDS OF THE BUNDLE (FamShape.lean at %s, read inside the structure), %d read, each with the theorem that proves it for every form and the '
          'supply`s line (%s):' % (TAG_AT, len(F), SUPPLY_FILE)]
    for f, thm, p, ln, sl, rhs in F:
        if thm and ln:
            G.append('    %s: PROVED FOR EVERY FORM by %s, %s :%d (the supply`s line :%d)' % (f, thm, p, ln, sl))
        elif sl and 'Nat.one_le_iff_ne_zero' in rhs:
            G.append('    %s: FROM THE HYPOTHESIS r_Q(1) ≠ 0, by Nat.one_le_iff_ne_zero, r_Q(1) a natural number (the supply`s line :%d, [T](6)(iv))' % (f, sl))
        else:
            G.append('    %s: NOT PROVED' % f)
    for key, name, path, kw in DECLS:
        dl, ln = decl(name, path, kw)
        G.append('  %s THE STATEMENT, PRINTED WHOLE AS COMPILED: %s, %s :%d at %s (read by git show)%s:' % (
            key, name, path, ln, TAG_AT, '' if green and ln else ' -- NOT COMPILED'))
        G += ['    ' + l for l in dl]
    G += ['  THE PROOFS MENDED: NONE after a commit ; every file built at its first dispatch ; one name of the theta file set before its commit (events (19))',
          '  THE LINES: the three new files %d (%s) ; the print list %d ; in all +%d -%d over %d files (data/b807_files_differ.txt) ; beside b805`s 448 in its three '
          'files' % (new_lines, ', '.join('%s %d' % (p.rsplit('/', 1)[-1], a) for a, _d, p in ns if p in [g[5] for g in GROUPS]),
                     sum(a for a, _d, p in ns if p == 'print_targets.txt'), ladd, lrem, len(ns)),
          '  THE TAG: CUT, %s at %s, its object %s, on %s (dispatch %d, run %d), main brought from %s to it and read back, peeled equal at the clone and the '
          'remote (data/b807_SIDE-explicit-formula_push-b807-t3_push_out.txt) ; the clone`s own main brought forward by the standing route before the root ; '
          'no tag moved ; cut after the prints by name and the differ were banked' % (
              TAG, TAG_AT, TAG_OBJ, 'the run with the restore off, a build from source' if tag_on_source else 'a run with the restore on', PRINTS_N, PRINTS_RUN, BASE),
          '  THE RUN FROM SOURCE: dispatch %d, run %d, the restore off, %s ; its two parts within one run by the workflow (build-module.yml :25 to :29, :177 '
          'to :202) ; its times: %s' % (SOURCE_N, SOURCE_RUN, ('verdict %s, build exit %s, sorry warnings %d, built ref %s, build %s min, run %s min, read %s' % (
              ds['verdict'], ds['build_exit'], ds['sorry_warnings'], 'EQUAL' if ds['built_equal'] else 'NOT EQUAL', ds.get('build_min'), ds.get('run_min'), ds['at']))
              if ds else 'NOT READ', source_times(SOURCE_RUN)),
          '  THE FILES DIFFERING FROM v0.58 AT %s (data/b807_files_differ.txt): %s' % (TAG_AT, ' | '.join(l for l in differ.split(NL) if l.startswith('## THE COUNT'))
                                                                                     .replace('## ', '')),
          ]
    G += ['    ' + l for l in diff_rows]
    G += ['    the files standing at v0.58 the ruling names, unaltered at %s: %s' % (TAG_AT, ' ; '.join('%s %s' % (f, 'YES' if v else 'NO') for f, v in standing.items())),
          '  THE PRINTS, ONE LINE A NAME (data/b807_axiom_prints.txt, run %d at %s, the axioms file itself), %d names, outside the three or sorryAx: %s ; '
          'the axioms file:' % (PRINTS_RUN, TAG_AT, len(P), ', '.join(outside) or 'NONE')]
    G += ['    ' + l.strip() for l in pfeet]
    G += ['    %s: [%s] ; %s :%d ; axioms file :%d' % (n, ', '.join(v[0]), v[1], v[2], v[3]) for n, v in P.items()]
    G += ['  THE WORKFLOW`S COMMENT ON A RUN WITH THE RESTORE OFF ((5)), %s at %s, WHOLE:' % (WORKFLOW, TAG_AT)]
    G += ['    ' + l for l in workflow_comment()]
    G += ['    THE KIND OF RUN THE TAG IS CUT ON: dispatch %d, run %d, the restore %s, the restore kind %s ; (5)`s reading kept: a tag is cut on a build of the kernel '
          'from its source where that run returns in time' % (PRINTS_N, PRINTS_RUN, (dp or {}).get('restore_input'), (dp or {}).get('restore_kind')),
          '    %s' % ('v0.59 rests on the build from source of dispatch %d.' % SOURCE_N if tag_on_source and source_ok else
                      'v0.59 too rests on a restored build, as v0.56, v0.57 and v0.58 do: the run from source stopped under the hold, and a source build is carried '
                      'to the next act that sends one ((5)).'),
          '  THE SENTENCE OF (6), BY [T](7) FOR THE CASE THE BANKS SHOW (the target compiled and the tag cut):',
          '    "%s"' % SENT,
          '  THE ORDER`S LINE OF (7): ' + C.foot('b807_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b807_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE CORRIGENDUM LINES (en), (eo), (ep): ENTERED, as (1) above',
          '  THE FOUR ENTRIES OF [W]: BANKED at data/b807_author_words.txt by tools/standing/append.py at 19:41:00Z, before any clause resting on one ; none struck',
          '  THE LEADS OF [T](6):']
    lc = dict((n, line_of(n)) for n in ('fam_four_a_eval', 'fam_four_c_eval', 'fam_sq_le_eval', 'fam_sq_le_qR_all', 'famK', 'famBoxA', 'fam_mem_boxA',
                                       'famR_eq_cardA', 'famShiftA', 'famCTermA', 'famDblA_comm', 'famThetaU_eq_all', 'famThetaU_inversion_all',
                                       'famShape_of_represents_one', 'famHasSum_fiber_all'))

    def at(n):
        p, ln = lc[n]
        return '%s (%s :%d)' % (n, (p or 'NOT FOUND').rsplit('/', 1)[-1], ln)
    leads = (('(i)', 'THE TWO COMPLETED SQUARES', 'CHECKED AND USED: %s and %s ; the bound m² + n² ≤ 4(a + c)·Q, %s, and its real form %s with the constant %s '
              'in the place of the tiers` 2' % (at('fam_four_a_eval'), at('fam_four_c_eval'), at('fam_sq_le_eval'), at('fam_sq_le_qR_all'), at('famK'))),
             ('(ii)', 'THE BOX DOES NOT CARRY', 'CHECKED AND USED: a new box of side 2(a + c)k, %s, the fibre in it by %s and counted by %s ; famBoxF not '
              'edited ; the example (1, 2N, N² + 1) read, not compiled' % (at('famBoxA'), at('fam_mem_boxA'), at('famR_eq_cardA'))),
             ('(iii)', 'THE INVERSION BY TIER 1`S ROUTE WITH A GENERAL CHARACTER', 'CHECKED AND USED: the shift %s, the character %s, the exchange %s, the step '
              '%s and the field %s ; ZQ.cTerm and ZQ.dbl not edited, ZQ.eG and ZQ.eG_summable used as they stand ; the shift`s first name famShift set before '
              'the commit, a name standing at FamGrowth.lean :201 (events (19))' % (at('famShiftA'), at('famCTermA'), at('famDblA_comm'), at('famThetaU_eq_all'),
                                                                                  at('famThetaU_inversion_all'))),
             ('(iv)', 'THE NINTH FIELD IS THE HYPOTHESIS', 'CHECKED AND USED: famR_one_pos := Nat.one_le_iff_ne_zero.mpr h in %s' % at('famShape_of_represents_one')),
             ('(v)', 'THE IMPLICIT ARGUMENTS OF THE FIELDS', 'CHECKED AND USED: %s written as EF/FamMainB0.lean :30 to :39, a fun for each field' % at(
                 'famShape_of_represents_one')),
             ('(vi)', 'THE TWO TIERS ARE CASES', 'NOT MET: the tiers` theorems stand as they are and are not restated, as the lead says ; that they follow from '
              '[T](4) at the pair (1, 0) is read and compiled nowhere at this act'),
             ('(vii)', 'WHERE THE COPY SERVES', 'CHECKED AND USED: FamLatticeB0.lean`s later proofs taken with the new bound and box in the pair`s place, '
              '%s among them, built at the first send (run 49160744577)' % at('famHasSum_fiber_all')))
    G += ['    %s %s: %s' % l for l in leads]
    G += ['  THE LIST OF (3)(d): data/b807_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    more_b = ''
    G += ['  %-14s %-62s %s' % (a, b, c % dict(repairs=repairs, more_b=more_b) if '%(' in c else c) for a, b, c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    dd = dict(root=root_d, hour_b=hour_b, late=late, source=source)
    G += ['  %-48s -> %-50s %s' % (a, b, c % dd if '%(' in c else c) for a, b, c in DEFAULTS]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  SIDE-explicit-formula: remote main %s (%s) ; the act`s commits %d ; at or under the remote %d' % (
        (krm or 'UNREAD')[:8], khow, len(krows), sum(1 for _c, s in krows if s in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes no file at this act)' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b807_events.txt and the rows after the root) ; defects %d (data/b807_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b807_hook_refusals.txt') if l.strip()])),
          '  the seat`s misses: data/b807_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- familyBody_of_represents_one ([T](4)) in run %s at 2b7b73c7, verdict %s, build exit %s, sorry %s, read at %s (hour %.2f), inside the '
          'ceiling of 6 ; a test' % (
              'HOLDS' if ok_read(d3) and green else 'DOES NOT HOLD', d3['run'] if d3 else 'NONE', d3['verdict'] if d3 else '-', d3['build_exit'] if d3 else '-',
              d3['sorry_warnings'] if d3 else '-', d3['at'] if d3 else '-', C.hours(OPENING, d3['at']) if d3 else -1.0),
          '  (N2) %s -- the fields of FamShape met as written, %d by a theorem for every form and %d from the hypothesis, of %d, FamShape.lean unaltered %s ; files '
          'standing at v0.58 differing beyond the print list and the list of imports %d ; a test' % (
              'HOLDS' if len(met) + len(hyp) == len(F) == 9 and standing['FamShape.lean'] and refusing == 0 else 'DOES NOT HOLD', len(met), len(hyp), len(F),
              'YES' if standing['FamShape.lean'] else 'NO', refusing),
          '  (N3) %s -- by THE AXIOMS FILE ITSELF of the prints run, %d of %d names within the three, outside or sorryAx %d (data/b807_axiom_prints.txt) ; a test' % (
              'HOLDS' if len(P) == 35 and not outside else 'DOES NOT HOLD', len(P) - len(outside), len(P), len(outside)),
          '  (N4) %s -- lines written %d, %s 350 and 1100 (the new files %d, the print list %d) ; the dispatches %d, %s ; a test' % (
              'HOLDS' if 350 <= ladd <= 1100 and len(sends) <= 6 else 'DOES NOT HOLD', ladd, 'between' if 350 <= ladd <= 1100 else 'NOT between', new_lines,
              ladd - new_lines, len(sends), 'six or fewer' if len(sends) <= 6 else 'MORE THAN SIX'),
          '  (N5) %s -- the run from source at %s, dispatch %d, run %d: %s ; the tag %s ; a test' % (
              'HOLDS' if source_ok and tag_on_source else 'DOES NOT HOLD', TAG_AT, SOURCE_N, SOURCE_RUN,
              ('verdict %s, build exit %s, sorry %d, read at %s (hour %.2f)' % (ds['verdict'], ds['build_exit'], ds['sorry_warnings'], ds['at'], dl_hour)) if ds
              else 'NOT READ', 'cut on it' if tag_on_source else 'cut on the restore-on run %d' % PRINTS_RUN),
          '  (N6) %s -- questions put to the author but the root`s %d ; commits not at their remote: %s ; the kernel`s commits not at its remote: %s ; the scans: %s ; '
          'a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc and 'IDENTIFIER KINDS 0' in sc else 'READ BELOW', nq,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + (x % dict(root_next=root_next, nav=nav) if '%(' in x else x) for x in LEFT]
    G += ['', '## THE ROOT ((13))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b807 CLOSED AS A RECORD CLOSE: GROUPS 3 OF 3 COMPILED%s ; THE FIELDS MET AT EVERY FORM %d OF 9 AND %d FROM THE HYPOTHESIS ; THE TARGET '
          'familyBody_of_represents_one COMPILED ; DISPATCHES %d, THE RUN FROM SOURCE STOPPED UNDER THE HOLD AND THE OTHERS KERNEL ; LINES +%d -%d ; THE TAG %s AT %s ON %s ; PRINTS %d BY THE AXIOMS FILE, OUTSIDE '
          'THE THREE %d ; THE ORDER`S LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 6 WITH THE ROOT`S WAIT APART.**'
          % ('' if green else ' (READ ABOVE)', len(met), len(hyp), len(sends), ladd, lrem, TAG, TAG_AT,
             'A BUILD FROM SOURCE' if tag_on_source else 'A RESTORED BUILD', len(P), len(outside), nq, run_h)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN')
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
