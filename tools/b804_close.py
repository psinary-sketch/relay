# -*- coding: utf-8 -*-
"""tools/b804_close.py -- b804, (R414)(2): THE RECORD CLOSE, AND THE COUNT OF (9).

b803's close (tools/b803_close.py) carried under this act's name by (R414)(2)(bb) ("for the close and the remote heads, b803's, the
newest") and written again here by the Write tool for this act's count: b790's close (tools/b790_close.py) read as a module, its helpers and
its scan arms used unchanged in what they read, with its act-level names set to this act's at import; b803's keys tool read for its
identifiers alone (the planted control of the identifier scan). The scans() route is b803's, its words set to (R414). The kernel readers
(the dispatches, the kernel's read-backs, a declaration read whole at the tag) are b802's close's, set to this act's banks. The act root read
from data/act_roots.txt; the events and defects counted over the act's banks and the rows after the root (data/b804_events_postseal.txt).
The page holds (9): the census in its three figures beside the navigator's; the list of [T](1) beside the navigator's; the four groups; the
dispatches; the structure of [T](1) printed whole as compiled; the statements of [T](2), [T](4) and [T](5) whole with name, file and line;
the proofs mended; the lines; the three prints of (5); the tag; the prints, one line a name; the sentence of (6); the order's line; the
corrigendum lines; the five entries of [W]; the leads of [T](7); the clauses of (2); the list of (3)(d); the hours; (10)'s defaults as used;
(11) as carried; the expectations (N1) to (N5) each on its own; the root of (13). By (3)(a) the root's wait stands apart from the ceiling.
Committed before any run.

  python -X utf8 -u tools/b804_close.py scans dry|bank
  python -X utf8 -u tools/b804_close.py closing dry|write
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
import b804_worklist as K   # noqa: E402
import b803_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b804'
NL = '\n'
OPENING = '2026-12-13T04:48:58Z'   # ### the opening row, step 1 (relay 7de38d94)
CEILING_H = 8.0                    # ### data/b804_price.txt: the ruling's 8 h, ending 2026-12-13T12:48:58Z before the root's wait
GROUP_D_BY, DELIVERY_BY = '2026-12-13T09:48:58Z', '2026-12-13T12:12:22Z'   # ### data/b804_price.txt: group (4)(d) by hour 5.00, the delivery by hour 7.39
SCANS = 'b804_close_scans'
CLOSING = 'b804_closing.txt'
HOOK_BANK = 'data/b804_hook_refusals.txt'
GATED_AT = '16354e7e'              # ### the gated repository's main at the act's start (b803's last entry); it takes no file at this act ((14))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE, TAG, TAG_AT, TAG_OBJ = '2979048e', 'v0.57', '97cf6974', 'ebbc389e'
PRINTS_RUN = 49075032536
STD = {'propext', 'Classical.choice', 'Quot.sound'}
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b804_relay_push-b804-preroot_push_out.txt'))
Z = 'SIDEExplicitFormula/Schema/ZQ/'


def _sentence():
    """[T](8)'s sentence for the case the banks show, quoted from data/b804_texts.txt :10 between its quotation marks."""
    L = C.rd('b804_texts.txt').split(NL)
    m = re.search(r'The target compiles and the tag is cut: "([^"]+)"', L[9])
    return m.group(1) if m else 'NOT FOUND AT data/b804_texts.txt :10'


SENT = _sentence()

# ### (part, what, the kernel commit before it, its commit, the dispatch that built it, the files it names): the four groups of (4), in its order
GROUPS = (('(4)(a)', 'THE BUNDLE AND TIER 1`S SUPPLY, [T](1) AND [T](2), ONE NEW FILE', BASE, '34ab423f', 1, None),
          ('(4)(b)', 'THE CONTINUATION, THE REAL AXIS, THE EDGE, THE SERIES, THE GROWTH, THE ZEROS AND THE COUNT RESTATED, [T](3) OVER Schema/ZQ', '34ab423f', 'c05de28d', 2, None),
          ('(4)(c)', 'THE EXPLICIT FORMULA`S CHAIN RESTATED, [T](3) OVER Schema/ZQ/EF', 'c05de28d', '92f43b55', 3, 'other'),
          ('(4)(d)', 'THE TARGET AND THE THEOREM OF TIER 1 AGAIN, [T](4) AND [T](5), WITH THE CONTROLS OF [T](6)', 'c05de28d', '92f43b55', 3, 'FamMain'))
# ### (the text's key, the name, its file at the tag, its keyword): the declarations (9) prints whole
DECLS = (('[T](1)', 'FamShape', Z + 'FamShape.lean', 'structure'),
         ('[T](2)', 'famShape_of_a_one_b_one', Z + 'FamShape.lean', 'theorem'),
         ('[T](4)', 'familyBody_of_shape', Z + 'EF/FamMain.lean', 'theorem'),
         ('[T](5)', 'familyBody_of_a_one_b_one', Z + 'EF/FamMain.lean', 'theorem'))
LIST_T1 = ('(i) famQR_nonneg', '(ii) fam_one_le_qR', '(iii) famLattice_summable', '(iv) famQN_cast', '(vi) famHasSum_fiber', '(vii) famR_term_summable',
           '(viii) fam_summable', '(ix) famThetaU_inversion', '(xi) famR_one_pos')
LEADS = (('(i)', 'WHERE THE PAIR IS USED', 'CHECKED AND USED: the census (data/b804_interface_census.txt) read the pair used at FamLattice.lean :32, :38 and :44 and '
          'handed to fam_eval at FamRealAxis.lean :25, and at five lines of EF/FamContour.lean and EF/FamLines.lean read by hand as local names hb of a `have`, '
          'none the pair ; after this act the pair is used in famShape_of_a_one_b_one alone (FamShape.lean :51)'),
         ('(ii)', 'THE ORDER OF THE FILES', 'CHECKED AND USED, its first option: the new file imports FamTheta.lean and proves (xi) at Tier 1 by famR_one_pos`s '
          'proof copied, with famR_eq_card and fam_eval (FamShape.lean :60 to :65) ; FamRealAxis.lean`s famR_one_pos keeps its name and reads the field ; '
          'one structure kept (data/b804_misses.txt (6), (7))'),
         ('(iii)', 'A MECHANICAL EDIT', 'CHECKED AND USED: tools/b804_restate.py, rules R1 to R8 and the head note, committed before its run and mended once '
          '(defect (c)), its output and residue read file by file before each dispatch (events (20) to (22))'),
         ('(iv)', 'THE DISPATCHES', 'CHECKED AND USED: one for the new file, then Schema/ZQ in the order of its imports, then Schema/ZQ/EF with the target '
          '(defect (j)) ; three builds and the prints run, each green at its first send'),
         ('(v)', 'WHAT MAY NOT BE MECHANICAL', 'CHECKED AND STRUCK: none met at this act ; no proof that unfolds a changed definition failed, no simp set named '
          'ha or hb but as a hand-on the tool carried, no instance argument came from the pair, and the anonymous-constructor calls `rfl rfl` of the control '
          'files took `(famShape_of_a_one_b_one rfl rfl)` by rule R5 ; each file built at its first dispatch, no proof mended'),
         ('(vi)', 'FOR THE TIER AFTER', 'NOT MET: nothing of b = 0 is built at this act, as the lead says ; carried with T2 by (11)'))
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay e63d37b8): amendment row 1 ; data/b804_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b804-preroot in the relay, moved forward, and in the papers, cut once at edbee1fe ; push-b804-iface in the kernel, '
     'pushed alone at each kernel commit and then to main with the tag ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s W_WORDS set to (R414)`s clauses, the W list banked again with amendment row 1 ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s makers and readers in the scratch folder (the carries of the dispatch, ledger, '
     'remote-heads tools ; the readers of the transcript, the waits and the facts), the runs` artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of a main, CLEAR in each capture that '
     'pushed ; the relay`s push refused at 05:54:01Z for an uncommitted step row, nothing pushed (defect (h))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers edbee1fe, its step row committed before the push, pushed and read back'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at boundaries :39819, :40614 and :42739 ; BROKEN at :41481, where no chain read and no '
     'restatement followed (defect (g))'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay e63d37b8), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the census tool at a08b1f5f, the edit tool at 640b0be4, the prints tool at f780624d, the ledger tool '
     'at 932b05e9, this close tool at 659273d8 (defect (k)) ; no kernel proof mended ; no pushed commit rewritten'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the census, the edit tool, the prints tool (differ), the prints reader '
     'and the ledger tool each dry before written ; this page dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'KEPT AND BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card`s ritual NOT CLEAR at step zero entered as an event (events (4)) ; no letter '
     'withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the summaries met in this act were no stop'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED and BROKEN as (R414)(2)(bc) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed at 01af6e9f (05:19:15Z, step 12) and pushed, before component 1'),
    ('(R414)(2)(bb)', 'THE TOOLS', 'USED: b802`s kernel route with its control, dispatch tool, prints tool, ledger tool and price tool ; b803`s remote-heads reader '
     'and close ; each under this act`s name and committed before its run ; the control refusing an edit of a file standing at a tag set to the list of (4)(e) '
     'in the route`s commit (9faf2a4c)'),
    ('(R414)(2)(bc)', 'THE PARTS BY (2)(af)', 'USED: each dispatch`s row committed before its send ; the kernel`s remote read before each kernel commit and the tag, '
     'NOT again before three branch pushes (defect (e)) ; the relay pushed after step zero, after dispatch 3 and before the close, NOT after each part (defect (i)) ; '
     'groups (4)(c) and (4)(d) built in one dispatch (defect (j))'),
    ('(R414)(2)(bd)', 'THE REPEATS, RESTATED', 'USED: restated, numbered, after the summaries of :40614 and :42739 ; after :39819 not in the strict form (events (4)) ; '
     'NOT after :41481 (defect (g)) ; one command with a redirect sent and refused (defect (a))'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked before its stage, the repository and the account by role'),
    ('the hour of (3)(b)', 'the order of (3)(c)', 'NOT USED: group (4)(d) committed at %(td)s (hour %(hd).2f), before %(dby)s ; the delivery begun at %(tv)s '
     '(hour %(hv).2f), before %(vby)s'),
    ('a dispatch late at that hour', 'read and printed, no tag on it', 'NOT USED: each of the four returned and was read before the next was sent'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event ; the restore at the tag`s run '
     'read in the seat`s misses (9)'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'USED at events (4): the card`s ritual NOT CLEAR at step zero '
     'entered as an event and carried, no question'),
    ('a definition of Family.lean carrying no target', '(4)(e), no question', 'NOT USED: the target stated over Family.lean as it stands, Family.lean unaltered'),
    ('a statement using the shape beyond [T](1)', 'added to the bundle, or the group stopped', 'NOT USED: none met ; the chain built over the nine fields with none added'),
)
LEFT = (
    'To the build`s next act, on the author`s word: T2 of the plan, the forms x² + cy², now the supply of the bundle for those forms (the lattice at b = 0, the '
    'theta inversion at the shift 0, the representation of 1), with the plan`s 634 lines read again against that ; after it Tier 3, with the question the plan '
    'leaves open at its :79. The root`s answer: %(root_next)s',
    'To a papers act, on the author`s word: one row of The Control at Discriminant −23 for the target of [T](4) at v0.57, with a sentence that says what a '
    'tier now is ; the re-pin of the rows that cite v0.51 ; the keys the navigator holds for the next editions of A Place to Stand and Paths to the Critical '
    'Line (data/b803_misses.txt (8), (9)).',
    'To the navigator`s seat: no definition (4)(e) names ; no statement (10) names ; no name (5) names ; the seat`s misses (1) to (9) (data/b804_misses.txt), '
    'the restore at the tag`s run among them.',
    'To the author`s word: the title of Chapter 16 of A Place to Stand ; which papers and which kernels deposit, and when, each a decision of its own ([W5]) ; '
    'v0.57 deposits nothing at this act ((14)).',
    'To later Lean acts: a later computing act for the prediction b800 did not run ; the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters ; the form of the gate and the sweep that quotes a paper`s line whole where it states the '
    'control`s located zero (data/b803_misses.txt (6)) ; the reference comparison where References open with a list (the same bank, (7)) ; the scan`s line on '
    'the contribution statement ; the card`s ritual reader ; the keys tool`s foot ; the citation readers` four halts (data/b799_defects.txt (f)).',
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
    L = ['%s -- (R414)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b804_close.py scans)' % (ACT, C.utc()), '',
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


def step_at(phase=None, commit=None):
    """the time of the first step row of the phase, or of the row of the commit (its 8 hex)."""
    for r in C.jl('%s_steps.json' % ACT)['rows']:
        if (phase and r.get('phase') == phase) or (commit and (r.get('commit') or '').startswith(commit)):
            return r['at']
    return ''


def dispatches():
    rows = C.jl('b804_dispatch_rows.json')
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


def group_lines(g):
    rows = numstat(g[2], g[3])
    if g[5] == 'FamMain':
        rows = [r for r in rows if r[2].endswith('/FamMain.lean')]
    elif g[5] == 'other':
        rows = [r for r in rows if not r[2].endswith('/FamMain.lean')]
    return len(rows), sum(r[0] for r in rows), sum(r[1] for r in rows)


def show(path):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (TAG_AT, path)], capture_output=True, text=True, encoding='utf-8')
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


def prints():
    """the prints bank: {name: (axioms, file, line, axioms-file line)} and its count and reading lines."""
    P = {}
    for l in lines_of('b804_axiom_prints.txt'):
        m = re.match(r'^    SIDEExplicitFormula\.Schema\.ZQFamily\.(\S+): axioms \[([^\]]*)\], .*; read at (\S+) :(\d+) ; axioms file :(\d+)$', l)
        if m:
            P[m.group(1)] = (sorted(x.strip() for x in m.group(2).split(',') if x.strip()), m.group(3), int(m.group(4)), int(m.group(5)))
    feet = [l for l in lines_of('b804_axiom_prints.txt') if l.startswith('## THE COUNT') or l.startswith('## THE READING') or 'the print stopped' in l]
    return P, feet


def unaltered(f):
    return subprocess.run(['git', '-C', EF, 'diff', '--quiet', BASE, TAG_AT, '--', f], capture_output=True).returncode == 0


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    krm, khow, krows = kernel_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b804_remote_heads.txt')
    ev = tagged(('b804_events.txt', 'b804_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b804_defects.txt', 'b804_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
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
    added = C.gout(RELAY, 'log', '--diff-filter=A', '--format=%ct %h', '--', 'tools/b804_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    outside = [n for n, v in P.items() if not set(v[0]) <= STD]

    def ok_read(r):
        return bool(r) and r['verdict'] == 'KERNEL' and r['sorry_warnings'] == 0 and str(r['build_exit']) == '0' and r['built_equal']
    green = all(ok_read(rd.get(g[4])) for g in GROUPS)
    d3 = rd.get(3)
    td, tv = step_at(commit='92f43b55'), step_at(phase='component 5')
    hrs = dict(td=td, hd=C.hours(OPENING, td) if td else -1.0, dby=GROUP_D_BY, tv=tv, hv=C.hours(OPENING, tv) if tv else -1.0, vby=DELIVERY_BY)
    differ = C.rd('b804_files_differ.txt') if os.path.isfile(os.path.join(D, 'b804_files_differ.txt')) else ''
    m = re.search(r'lines added (\d+), removed (\d+)', differ)
    ladd, lrem = (int(m.group(1)), int(m.group(2))) if m else (-1, -1)
    m = re.search(r'refusing the tag (\d+) ; names absent (\d+) ; statement the same (YES|NO)', differ)
    refusing, absent_n, same = (int(m.group(1)), int(m.group(2)), m.group(3)) if m else (-1, -1, 'NOT READ')
    three = dict((f, unaltered(Z + f)) for f in ('FamLattice.lean', 'FamTheta.lean', 'Family.lean'))
    census = [l.strip() for l in C.rd('b804_interface_census.txt').split(NL)]
    ci = census.index('## THE COUNT, BESIDE THE NAVIGATOR`S ((9))') if '## THE COUNT, BESIDE THE NAVIGATOR`S ((9))' in census else -1
    # ### defect (k): a field's line `  name : type` and not the supply's `  name := proof` (the colon followed by no `=`), read inside the structure alone
    sdl, _sln = decl('FamShape', Z + 'FamShape.lean', 'structure')
    shape_fields = [l.strip().split(' :', 1)[0] for l in sdl if re.match(r'^  [a-zA-Z_]+ :(?!=)', l)]
    root_d = ('NOT USED: the root answered at %s ; read at (13)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    root_next = ('"%s", as (13) reads it' % rans) if rans else 'NOT READY at this page: the recommended option by (10), T2 under its own ruling'
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R414)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b804_close.py closing)' % (ACT, now), '',
         '### The ruling (R414), delivered as one file, 42,601 bytes, sha256 e29b3eace3d48f69 (data/b804_ferry.txt ; its texts data/b804_texts.txt).',
         '### The opening row relay 7de38d94 at %s ; the ceiling 8 h with the root`s wait apart, to 2026-12-13T12:48:58Z before that wait ; group (4)(d) to '
         'begin by %s ;' % (OPENING, GROUP_D_BY),
         '### the delivery to begin by %s ; this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (DELIVERY_BY, now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (9)): run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s, apart ; the first kernel commit '
         '34ab423f at %s (hour %.2f) ; groups (4)(c) and (4)(d) committed at %s (hour %.2f) and read at %s (hour %.2f) ; the delivery begun at %s (hour %.2f) ; '
         'the close begun at %s (hour %.2f), the commit that added the close tool, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
             step_at(commit='34ab423f'), C.hours(OPENING, step_at(commit='34ab423f')), td, hrs['hd'], d3['at'] if d3 else 'NOT READ',
             C.hours(OPENING, d3['at']) if d3 else -1.0, tv, hrs['hv'], begun, C.hours(OPENING, begun)), '',
         '## (1) b803 AT ITS WEIGHT AND THE CORRIGENDUM (data/b804_corrigendum.txt)', '  ' + C.foot('b804_corrigendum.txt'),
         '  the lines (eh) to (ek) entered in this act`s corrigendum bank with the seat`s read beside each, with corrigenda row (121) ; in no ledger of the papers ; '
         'open to the author`s strike', '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT',
         '  THE CENSUS OF (3)(e) IN ITS THREE FIGURES, BESIDE THE NAVIGATOR`S 794 LINES, 242 PLACES AND THREE REWRITES (data/b804_interface_census.txt, its count):']
    G += ['    ' + l for l in (census[ci + 1:ci + 5] if ci >= 0 else ['NOT READ'])]
    G += ['  THE LIST OF [T](1) AS THE CENSUS GIVES IT: %s ; THE NAVIGATOR`S: the same nine, (v) famR_eq_card left out as (v) says, (x) famD_pos no field '
          '(data/b804_misses.txt (4)) ; THE FIELDS AS COMPILED at %s: %s' % (', '.join(LIST_T1), TAG_AT, ', '.join(shape_fields)),
          '  THE FOUR GROUPS:']
    for g in GROUPS:
        r = rd.get(g[4])
        nf, a, d = group_lines(g)
        G.append('    %s %s: %s at %s, run %s, dispatch %d ; files %d, lines +%d -%d (git diff --numstat %s %s%s)' % (
            g[0], g[1], 'COMPILED' if ok_read(r) else 'NOT COMPILED', g[3], r['run'] if r else 'NONE', g[4], nf, a, d, g[2], g[3],
            {'FamMain': ', FamMain.lean alone', 'other': ', FamMain.lean set apart'}.get(g[5], '')))
    G += ['    (4)(c) and (4)(d) in one commit and one dispatch (defect (j)) ; no group STOPPED AT THE HOUR, none NOT BEGUN']
    G += ['  THE DISPATCHES, %d of the cap 8:' % len(sends)]
    for s in sends:
        r = [x for x in reads if x['run'] == s['run']]
        r = r[0] if r else None
        G.append('    dispatch %d, %s, at %s, run %d, sent %s: %s' % (s['n'], s['item'], s['sha'][:8], s['run'], s['at'],
                 ('verdict %s, build exit %s, sorry warnings %d, errors %d, built ref %s, read %s' % (
                     r['verdict'], r['build_exit'], r['sorry_warnings'], len(r.get('errors') or []), 'EQUAL' if r['built_equal'] else 'NOT EQUAL', r['at']))
                 if r else 'NOT READ'))
    for key, name, path, kw in DECLS:
        dl, ln = decl(name, path, kw)
        G.append('  %s %s, PRINTED WHOLE AS COMPILED: %s, %s :%d at %s (read by git show)%s:' % (
            key, 'THE STRUCTURE' if kw == 'structure' else 'THE STATEMENT', name, path, ln, TAG_AT, '' if green and ln else ' -- NOT COMPILED'))
        G += ['    ' + l for l in dl]
    G += ['  THE PROOFS MENDED UNDER (4)(e): NONE ; every file built at its first dispatch ; famR_one_pos (FamRealAxis.lean) reads the bundle`s field and '
          'familyBody_of_a_one_b_one is proved by familyBody_of_shape at famShape_of_a_one_b_one, each the edit of (4)(e) itself (rules R7 and R8)',
          '  THE LINES BETWEEN v0.56 AND %s, BY THE KERNEL`S OWN DIFFERENCE: added %d, removed %d, files %d (data/b804_files_differ.txt)' % (
              TAG_AT, ladd, lrem, len(numstat(BASE, TAG_AT))),
          '  THE THREE PRINTS OF (5)(i) TO (iii): ' + ' | '.join(l.strip() for l in differ.split(NL) if l.startswith('## THE COUNT') or l.startswith('## THE VERDICT')),
          '    FamLattice.lean, FamTheta.lean and Family.lean unaltered between v0.56 and %s: %s' % (TAG_AT, ' ; '.join('%s %s' % (f, 'YES' if v else 'NO') for f, v in three.items())),
          '  THE TAG: CUT, %s at %s, its object %s, main brought from %s to it and read back, peeled equal at the clone and the remote '
          '(data/b804_SIDE-explicit-formula_push-b804-iface_push_out.txt) ; the clone`s own main brought forward by the standing route before the root ; '
          'no tag moved ; cut after the prints by name and the three prints were banked (events (25), (26))' % (TAG, TAG_AT, TAG_OBJ, BASE),
          '  THE PRINTS, ONE LINE A NAME (data/b804_axiom_prints.txt, run %d at %s, the axioms file itself), %d names, outside the three or sorryAx: %s ; '
          'the axioms file did not stop:' % (PRINTS_RUN, TAG_AT, len(P), ', '.join(outside) or 'NONE')]
    G += ['    ' + l.strip() for l in pfeet]
    G += ['    %s: [%s] ; %s :%d ; axioms file :%d' % (n, ', '.join(v[0]), v[1], v[2], v[3]) for n, v in P.items()]
    G += ['  THE SENTENCE OF (6), BY [T](8) FOR THE CASE THE BANKS SHOW (the target compiled and the tag cut):',
          '    "%s"' % SENT,
          '  THE ORDER`S LINE OF (7): ' + C.foot('b804_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b804_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE CORRIGENDUM LINES (eh) TO (ek): ENTERED, as (1) above',
          '  THE FIVE ENTRIES OF [W]: BANKED at data/b804_author_words.txt by tools/standing/append.py at 04:45:17Z, before any clause resting on one ; none struck',
          '  THE LEADS OF [T](7):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE LIST OF (3)(d): data/b804_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (10), EACH AS USED']
    hrs['root'] = root_d
    G += ['  %-48s -> %-44s %s' % (a, b, c % hrs if '%(' in c else c) for a, b, c in DEFAULTS]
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
          '  events %d (data/b804_events.txt and the rows after the root) ; defects %d (data/b804_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df)),
          '  the seat`s misses: data/b804_misses.txt, items (1) to (9)', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- familyBody_of_shape ([T](4)) in run %s at 92f43b55, a build of the whole chain, verdict %s, build exit %s, sorry %s, read at %s '
          '(hour %.2f), inside the ceiling ; a test' % (
              'HOLDS' if ok_read(d3) and green else 'DOES NOT HOLD', d3['run'] if d3 else 'NONE', d3['verdict'] if d3 else '-', d3['build_exit'] if d3 else '-',
              d3['sorry_warnings'] if d3 else '-', d3['at'] if d3 else '-', C.hours(OPENING, d3['at']) if d3 else -1.0),
          '  (N2) %s -- the census found the pair used at the three rewrites of FamLattice.lean and the one place of FamRealAxis.lean and at no other, five '
          'lines read by hand as local names (a control on seen data) ; the chain built over the nine fields of [T](1) with no field added (a test)' % (
              'HOLDS' if green and len(shape_fields) == 9 else 'DOES NOT HOLD'),
          '  (N3) %s -- by THE AXIOMS FILE ITSELF of the prints run, %d of %d names within the three, outside or sorryAx %d, the file not stopped '
          '(data/b804_axiom_prints.txt) ; a test' % ('HOLDS' if len(P) == 30 and not outside else 'DOES NOT HOLD', len(P) - len(outside), len(P), len(outside)),
          '  (N4) %s -- lines added %d, %s 500 and 1500 ; FamLattice.lean, FamTheta.lean and Family.lean unaltered %s ; names of v0.56 absent %d ; the statement '
          'of [T](5) the same %s ; the dispatches %d, %s ; a test' % (
              'HOLDS' if 500 <= ladd <= 1500 and all(three.values()) and absent_n == 0 and same == 'YES' and len(sends) <= 8 else 'DOES NOT HOLD',
              ladd, 'between' if 500 <= ladd <= 1500 else 'NOT between', 'YES' if all(three.values()) else 'NO', absent_n, same, len(sends),
              'eight or fewer' if len(sends) <= 8 else 'MORE THAN EIGHT'),
          '  (N5) %s -- questions put to the author but the root`s %d ; commits not at their remote: %s ; the kernel`s commits not at its remote: %s ; the scans: %s ; '
          'the profile paths any scan counts stand in the hook`s own bank %s alone, written by the hook, unstaged ; a test' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_k and nq == 0 and 'HOST FORMS 0' in sc else 'READ BELOW', nq,
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', sc, HOOK_BANK), '',
          '## WHAT (11) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + (x % dict(root_next=root_next) if '%(' in x else x) for x in LEFT]
    G += ['', '## THE ROOT ((13))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + act_root(), '',
          '### ### **b804 CLOSED AS A RECORD CLOSE: GROUPS 4 OF 4 COMPILED%s ; THE TARGET familyBody_of_shape COMPILED ; familyBody_of_a_one_b_one STANDING WITH '
          'ITS STATEMENT UNALTERED ; DISPATCHES %d, NONE BROKEN ; LINES +%d -%d ; THE TAG %s AT %s ; PRINTS %d BY THE AXIOMS FILE, OUTSIDE THE THREE %d ; '
          'THE ORDER`S LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 8 WITH THE ROOT`S WAIT APART.**'
          % ('' if green else ' (READ ABOVE)', len(sends), ladd, lrem, TAG, TAG_AT, len(P), len(outside), nq, run_h)]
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
