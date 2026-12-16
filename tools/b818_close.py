# -*- coding: utf-8 -*-
"""tools/b818_close.py -- b818, (R428)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b817's close (tools/b817_close.py) under this act's name ((R428)(2)(cr), "the close is b817's"), written whole for this act by the Write tool:
b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, its act-level names set to
this act's at import; b817's keys tool read for its identifiers alone (the planted control of the identifier scan). The scans() route is
b817's unchanged, its words (R428). The act root read from data/act_roots.txt; the events and defects counted over the act's banks.

CHANGED FROM b817's: no edition, gate, entry, plan or ERRATA line at this act; the count of (R428)(10) in their place: the list of (4) and its
three differences, read from data/b818_print_list.txt's foot; the controls of (2)(cr) from their banks' feet; for each kernel of (5) its tag
and commit, the names cited, the course by its letter, the dispatch and the run read from data/b818_dispatch_rows.json (the run, the commit
built, the build's exit, the print step) or the build at the seat (data/b818_meta_prints.txt) or the banked run read (the section of (5)(d)),
and its lines by profile, each counted from the prints bank; the names outside the three standard axioms and the names NOT PRINTED, each by
name with its cause; the seven lines of (6)(a) and the two rows of (6)(b); the table of (7) by disposition with its WAITS and DIFFERS rows;
the dispatches sent and the runs sent again; the remote heads; the ledger line; the corrigendum; [W]; the clauses of (2); (12); (3)(d); the
hours. The expectations (N1) to (N5) of (R428). The push checks counted from the two captures; the root's question, answer and wait read from
the transcript and the composer's bank (C.waits()), no root word typed into the tool. Committed before any run.

  python -X utf8 -u tools/b818_close.py scans dry|bank
  python -X utf8 -u tools/b818_close.py closing dry|write
"""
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
import b818_worklist as K   # noqa: E402
import b817_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b818'
NL = '\n'
OPENING = '2026-12-16T03:52:35Z'        # ### the opening row, step 1 (relay 0d1f7c56)
CEILING_END = '2026-12-16T07:52:35Z'    # ### 4 h by (3)(a), the root's wait apart (data/b818_price.txt)
LAST_KERNEL_BY, TABLE_BY, CLOSE_BY = '2026-12-16T05:52:35Z', '2026-12-16T07:12:23Z', '2026-12-16T07:27:23Z'   # ### data/b818_price.txt: hours 2.00, 3.33, 3.58
STEPZERO_END = '2026-12-16T04:07:05Z'   # ### step zero's last banks, relay e04c80e6 (step 4)
LIST_BY = '2026-12-16T04:37:05Z'        # ### half an hour after it ((3)(c))
LIST_AT = '2026-12-16T04:12:53Z'        # ### the list banked and committed, relay b1db8f7d (step 6)
LAST_KERNEL_AT = '2026-12-16T04:57:55Z' # ### SIDE-frobenius's tag and branch read at the remote, the section's dry (events (23)); the tenth dispatch row 04:50:23Z
TABLE_AT = '2026-12-16T05:02:35Z'       # ### the table's dry run after the push read back at this time (events (24))
SCANS = 'b818_close_scans'
CLOSING = 'b818_closing.txt'
HOOK_BANK = 'data/b818_hook_refusals.txt'
GATED_AT = '3f7b6a00'   # ### the gated repository's main at the act's start (b817's last entry); no entry at this act
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b818_relay_push-b818-preroot_push_out.txt'
PP_CAP = 'b818_PLACE-papers_push-b818-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP))

ORDER = ('SIDE-dirichlet-mod-24', 'SIDE-archimedean', 'SIDE-bijection', 'SIDE-class-number-anomaly', 'SIDE-cosmo', 'SIDE-grh-transfer',
         'SIDE-li-map', 'SIDE-rcurve', 'SIDE-spinor', 'SIDE-trivium', 'SIDE-meta', 'SIDE-frobenius')
STANDING = ('SIDE-fano-darkness', 'SIDE-compression', 'SIDE-simplicity')
STD = ('propext', 'Classical.choice', 'Quot.sound')
COURSE = {'SIDE-dirichlet-mod-24': '(5)(a), one run with the four names as an input of the dispatch', 'SIDE-meta': '(5)(c), built at the seat',
          'SIDE-frobenius': '(5)(d), b723`s banked run over the tag`s sources read'}
CAUSE = {'SIDEGRHTransfer.grh_structural_exhaustiveness_proved':
         'run 49720932264 built every module, exit 0, and its print step failed: "object file of module SIDEGRHTransfer does not exist" '
         '(the library has no root module and the workflow`s print file imports the target as one ; defect (e)) ; not sent again by (5)(e)'}
NOT_TAKEN = (
    'Any edition of a paper, the rows of (7) among them ((12)).',
    'A build of SIDE-explicit-formula, SIDE-kernel or SIDE-lv-conservation ((12)).',
    'A build of SIDE-frobenius: (5)(d)`s course stood, no strike ((12)).',
    'A new tag, a list of names or a workflow file in any kernel ((12)).',
    'A record of any kernel at Zenodo, which the plan`s matters hold ; the other matters of the plan, each waiting on the author`s answer to the navigator ((12)).',
)
LEFT = (
    'To the navigator`s seat: the table of (7) (data/b818_print_rows.txt) ; each name outside the three standard axioms: NONE ; each name NOT PRINTED with its cause: '
    'SIDEGRHTransfer.grh_structural_exhaustiveness_proved, as above ; each difference of (4)(b): NONE ; the three notes b817`s gate reads carried (data/b817_closing.txt) ; '
    'the two cells of the table that speak of another name than their row`s (Third Identity I4 and I2) ; the four uncited names of SIDE-trivium`s list that its print '
    'at v0.1.2 did not find (data/b818_dispatch_rows.json, the read of run 49721455023), none cited.',
    'To the act that writes the last editions of the deposit, under its own ruling: the Status cells of the rows the table marks, with the lines of the plan`s table D '
    'and what the author`s answers on the matters settle, and nothing of content ([W3]).',
    'To the author`s word: what (R427)(12) leaves to it, each as it says there.',
    'To later Lean acts and to the next act that edits tools: what b817`s closing leaves to each, as it says there ; and from this act: a target is read against the '
    'workflow`s use of it before a dispatch row is written (defect (e)) ; a mend is made before the controls that bank it run (defect (f)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: each push capture read masked straight after its push, before it was staged'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a dispatch refused or held past its hour', 'NOT PRINTED with that cause', 'NOT USED: the ten dispatches each accepted and sent once, the last at 04:50:23Z'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop at this act'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED at step zero: events (18), the ritual`s count'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR naming [U3] alone'),
    ('the host`s restart flag', 'an event, the act going on ([W4])', 'NOT USED: the flag read at each commit, none set'),
)


def done_captures(name):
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
    L = ['%s -- (R428)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b818_close.py scans)' % (ACT, C.utc()), '',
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


def prints():
    """{kernel: dict(tag, commit, names=[(name, verdict, profile, line)])} from the list and the prints bank, each name by its first line"""
    J = json.load(io.open(os.path.join(D, 'b818_print_list.json'), encoding='utf-8'))
    first = {}
    for i, l in enumerate(lines_of('b818_axiom_prints.txt'), 1):
        m = re.match(r'^    (\S+): (.*)$', l)
        if m and m.group(1) not in first:
            first[m.group(1)] = (i, m.group(2))
    out = {}
    for n in J['names']:
        p = n['places'][0]
        k = out.setdefault(n['kernel'], dict(tag=p['tag'], commit=p['commit'], names=[]))
        i, text = first.get(n['name'], (0, ''))
        m = re.match(r'^axioms (none|\[[^\]]*\])', text)
        prof = m.group(1) if m else None
        if text.startswith('NOT PRINTED'):
            v = 'NOT PRINTED'
        elif not prof:
            v = 'UNREAD'
        elif 'PRINTED OVER THE TAG`S SOURCES' in text:
            v = 'PRINTED OVER THE TAG`S SOURCES'
        elif n['kernel'] in STANDING:
            v = 'STANDS'
        else:
            v = 'PRINTED'
        k['names'].append((n['name'], v, prof, i))
    return out


def outside(prof):
    return bool(prof) and prof != 'none' and any(a.strip() not in STD for a in prof.strip('[]').split(','))


def runs():
    rows = json.load(io.open(os.path.join(D, 'b818_dispatch_rows.json'), encoding='utf-8'))
    disp = [r for r in rows if r.get('kind') == 'dispatch']
    reads = dict((r['kernel'], r) for r in rows if r.get('kind') == 'read')
    return disp, reads


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b818_remote_heads.txt')
    ev = tagged(('b818_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b818_defects.txt',), r'^    \(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    nq = sum(len(a['headers']) for a in qasked)
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    led = [(f,) + deletions(f) for f in ('REGISTRY.md', 'OPEN_TRAILS.md', 'BIBLIOGRAPHY.md', 'FINDINGS.md', 'ERRATA.md')]
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b818_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    ppcap, rlcap = done_captures(PP_CAP), done_captures(RELAY_CAP)
    llj = json.load(io.open(os.path.join(D, 'b818_ledgerlines.json'), encoding='utf-8'))
    amend = json.load(io.open(os.path.join(D, 'b818_amendments.json'), encoding='utf-8'))
    n_amend = len(amend.get('rows') or []) if isinstance(amend, dict) else len(amend)
    pcr = dict((n, pushchecks(f)) for n, f in (('relay', RELAY_CAP), ('papers', PP_CAP)))
    pp_commits = [c[:8] for b in backs if b['repo'] == 'PLACE-papers' for c, _s in b['rows']]
    P = prints()
    disp, reads = runs()
    sent = {}
    for r in disp:
        sent[r['kernel']] = sent.get(r['kernel'], 0) + 1
    again = sum(v - 1 for v in sent.values() if v > 1)
    failed = [k for k, r in reads.items() if str(r.get('axioms_print', '')).startswith('FAILED')]
    twelve = [(n, v, p, i) for k in ORDER for n, v, p, i in P.get(k, dict(names=[]))['names']]
    by = lambda v: [x for x in twelve if x[1] == v]   # noqa: E731
    out_names = [x for x in twelve if outside(x[2])]
    profs = {}
    for _n, v, p, _i in twelve:
        if p:
            profs[p] = profs.get(p, 0) + 1
    rows_foot = (feet('b818_print_rows.txt') or ['NO VERDICT LINE'])[-1]
    waits_rows = [l.strip() for l in lines_of('b818_print_rows.txt') if l.startswith('  WAITS:') or l.startswith('  DIFFERS:')]
    other_cells = [l for l in lines_of('b818_print_rows.txt') if 'NOT OF ITS ROW`S OWN NAME' in l]
    list_foot = (feet('b818_print_list.txt') or ['NO VERDICT LINE'])[-1]
    run_h = C.hours(OPENING, now) - wait / 3600.0
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    np_ = len(by('NOT PRINTED'))
    case_shown = ('the list 25 names in twelve kernels ; PRINTED %d ; PRINTED OVER THE TAG`S SOURCES %d ; NOT PRINTED %d (%s) ; outside the three standard axioms %d' % (
        len(by('PRINTED')), len(by('PRINTED OVER THE TAG`S SOURCES')), np_, ', '.join(x[0] for x in by('NOT PRINTED')) or 'none', len(out_names)))
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s ; read at (14)' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11)'
    over_d = ('NOT USED: step zero whole at %s, the list at %s (by %s), the last kernel begun at %s (by %s), the table begun at %s (by %s), the close begun at %s '
              '(hour %.2f), before %s' % (STEPZERO_END[11:], LIST_AT[11:], LIST_BY[11:], LAST_KERNEL_AT[11:], LAST_KERNEL_BY[11:], TABLE_AT[11:], TABLE_BY[11:],
                                         begun[11:], C.hours(OPENING, begun), CLOSE_BY[11:]))
    defaults = [(a, b, c if c is not None else (root_d if a.startswith('the root') else over_d)) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 27dc928f): amendment rows %d ; data/b818_remote_heads.txt read in the post-push suite`s place ; no mirror built at this act' % n_amend),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b818-preroot in the relay and the papers, each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R428)`s words'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the run folders and SIDE-meta`s build outside every tracked tree ; the seat`s readers in the scratch folder'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: ' + ' ; '.join('%s CLEAR %d, REFUSED %d, DONE %d' % (n, a, b, c) for n, (a, b, c) in pcr.items())
         + ' ; the refused push of 04:36:30Z sent again after the step rows were committed'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: read by the one-call tool, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, pushed and read back ; the step rows committed before the push' % ', '.join(pp_commits)),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at each summary (events (16) and after), writes lost 0 ; the restatement out of its form twice (defects (a), (c)) ; a stage across a summary (defect (h))'),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 27dc928f), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'as (R397)(2)(m) above'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper entered'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the dispatch tool`s mend at 81ac9059 (defect (f)) ; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten' % mends),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question put as banked ; no other question'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the ledger-line tool`s figures counted from the prints bank and held to its foot ; ' + C.foot('b818_ledgerlines.txt')),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m) above'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop at this act'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R428)(2)(cs) below'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: step zero`s banks committed by e04c80e6 (step 4) and pushed, before component 1'),
        ('(R428)(2)(cr)', 'THE TOOLS', 'USED: the print tool in b793`s form, the dispatch tool from b793`s, the list and table read by the builder`s row reader at the gated HEAD, the '
         'ledger-line tool, the remote-heads reader and this close from b817`s, each committed before its run ; the print tool`s three controls %s before any run resting on them ; '
         'the keys, registry, gate, entry, ERRATA and plan tools not run' % (C.foot('b818_prints_control.txt'))),
        ('(R428)(2)(cs)', 'THE PARTS BY (2)(af)', 'USED: each part`s bank committed, its step row and the relay pushed and read back before the next (DONE captures of the relay: %s) ; '
         'each dispatch row committed and pushed before its send ; the papers pushed at %s' % (', '.join(x[11:] for x in rlcap) or 'NONE', ', '.join(x[11:] for x in ppcap) or 'NONE')),
        ('(R428)(2)(ct)', 'THE REPEATS RESTATED', 'USED in the restatement at step zero and after each summary ; met again in kind: defects (a) to (i)'),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R428)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b818_close.py closing)' % (ACT, now), '',
         '### The ruling (R428), delivered as one file: the ruling with its ferry and its texts, 39,015 bytes, sha256 fd5dd95b503a38b8 (data/b818_ferry.txt ; its texts data/b818_texts.txt).',
         '### The opening row relay 0d1f7c56 at %s ; the ceiling 4 h by (3)(a), to %s, the root`s wait apart ; the list by %s ; the last kernel begun by %s ; the table begun by %s ; '
         'the close priced to begin by %s ;' % (OPENING, CEILING_END, LIST_BY[11:], LAST_KERNEL_BY[11:], TABLE_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3), (10)): run to the root`s question %.2f ; PAUSED 0.00 (no pause asked) ; step zero whole at %s (hour %.2f) ; the list at %s (hour %.2f) ; the last kernel '
         'begun at %s (hour %.2f) ; the table begun at %s (hour %.2f) ; the close begun at %s (hour %.2f), the commit that added the close tool ; the close`s hour %s.' % (
             run_to_q, STEPZERO_END[11:], C.hours(OPENING, STEPZERO_END), LIST_AT[11:], C.hours(OPENING, LIST_AT), LAST_KERNEL_AT[11:], C.hours(OPENING, LAST_KERNEL_AT),
             TABLE_AT[11:], C.hours(OPENING, TABLE_AT), begun[11:], C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE ROOT`S WAIT, apart from the ceiling by (3)(a): %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'][11:], C.hours(OPENING, rw['ask']), rw['end'][11:], wait, wait / 3600.0))
             if rw and rw['ask'] and rw['end'] else ('asked %s, NOT ANSWERED at this page' % rw['ask'][11:] if rw and rw['ask'] else 'NOT ASKED at this page')), '',
         '## (1) b817 AT ITS WEIGHT AND THE CORRIGENDUM (data/b818_corrigendum.txt)', '  ' + C.foot('b818_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LIST OF (4), BY KERNEL, WITH THE THREE DIFFERENCES OF (4)(b): ' + list_foot,
         '    ' + ' ; '.join('%s %d' % (k, len(P[k]['names'])) for k in ORDER + STANDING if k in P),
         '  THE CONTROLS OF (2)(cr): the print tool ' + C.foot('b818_prints_control.txt') + ' ; the dispatch tool ' + C.foot('b818_controls_control.txt'),
         '  EACH KERNEL OF (5): the tag and its commit ; the names cited ; the course ; the run or the build ; the lines by profile']
    for k in ORDER:
        x = P.get(k)
        if not x:
            G.append('    %s: NOT IN THE LIST' % k)
            continue
        r = reads.get(k)
        if r:
            how = 'run %s sent once, built %s (%s the tag`s commit), build exit %s, the print step %s' % (
                r['run'], r['built_ref'][:8], 'EQUAL TO' if r.get('built_equal') else 'NOT', r.get('build_exit'),
                'RAN' if r.get('axioms_print') == 'RAN' else ('RAN WITH ERRORS ON UNCITED NAMES' if str(r.get('axioms_print', '')).startswith('RAN WITH') else 'FAILED'))
        elif k == 'SIDE-meta':
            how = 'built at the seat at %s, ' % x['commit'][:8] + next((l.strip() for l in lines_of('b818_meta_prints.txt') if 'VERDICT' in l), 'NO VERDICT LINE')
        else:
            how = 'b723`s run 40885967139 at b4ef3958, the branch differing from the tag by the two files of (5)(d)'
        pr = {}
        for _n, v, p, _i in x['names']:
            pr[p or v] = pr.get(p or v, 0) + 1
        G.append('    %s %s at %s ; cited %d ; %s ; %s ; %s' % (k, x['tag'], x['commit'][:8], len(x['names']), COURSE.get(k, '(5)(b), one run, the list at the tag'),
                                                       how, ', '.join('%s %d' % kv for kv in sorted(pr.items()))))
    G += ['  THE NAMES BY PROFILE, THE TWELVE: ' + ' ; '.join('%s %d' % kv for kv in sorted(profs.items())),
          '  THE NAMES OUTSIDE THE THREE STANDARD AXIOMS: %s' % (', '.join('%s %s' % (n, p) for n, _v, p, _i in out_names) or 'NONE'),
          '  THE NAMES NOT PRINTED: %s' % (' ; '.join('%s: %s' % (n, CAUSE.get(n, 'its cause as the bank gives it')) for n, _v, _p, _i in by('NOT PRINTED')) or 'NONE'),
          '  THE SEVEN LINES OF (6)(a): ' + ' ; '.join('%s %s at %s, %d %s' % (k, P[k]['tag'], P[k]['commit'][:8], len(P[k]['names']),
                                                                             'STANDING' if all(v == 'STANDS' for _n, v, _p, _i in P[k]['names']) else 'NOT ALL STANDING')
                                                    for k in STANDING if k in P),
          '  THE TWO ROWS OF (6)(b): ' + ' ; '.join(l.strip() for l in lines_of('b818_axiom_prints.txt') if 'IN THE LIST AT v0.61' in l) + ' ; true as worded',
          '  THE ROWS OF (7): ' + rows_foot] + ['    ' + l for l in waits_rows] + \
         ['    THE CELLS SPEAKING OF ANOTHER NAME THAN THEIR ROW`S: %d' % len(other_cells),
          '  THE DISPATCHES SENT: %d, one a kernel (%s) ; RUNS SENT AGAIN %d ; THE CAP 10' % (len(disp), ', '.join('%s %d' % (r['kernel'], r['run']) for r in disp), again),
          '  THE KERNELS` REMOTES AFTER THE ACT: ' + rh,
          '  THE LEDGER LINE [L1]: ENTERED at OPEN_TRAILS %s, papers %s -- %s' % (', '.join(':%s' % r['ot_line'] for r in llj['rows']), ', '.join(pp_commits) or 'NONE',
                                                                              C.foot('b818_ledgerlines.txt')),
          '  THE CORRIGENDUM LINES (fq) AND (fr): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: the four delivered ([W1] to [W4]) banked at data/b818_author_words.txt before any clause resting on one ; none struck ; [W4] read for the restart flag, none set',
          '  THE LIST OF (3)(d): data/b818_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '    the transcript`s record of the questions put, the root`s among them:']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    G += ['', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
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
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (no entry at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the papers` ledgers, lines added and deleted since %s: %s' % (K.PRE_PP[:8], ' ; '.join('%s +%d -%d' % x for x in led)),
          '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b818_events.txt) ; defects %d (data/b818_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df)),
          '  the misses: data/b818_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %s' % ('HOLDS' if '(i) NONE (ii) NONE (iii) NONE' in list_foot and len(twelve) == 25 else 'DOES NOT HOLD', list_foot),
          '  (N2) %s -- dispatch rows of the nine %d, each written only after the dispatch tool`s names check found every cited name in the list at the tag`s commit '
          '(it refuses the row otherwise) ; names printed NOT IN THE LIST AT THE TAG %d' % (
              'HOLDS' if sum(1 for r in disp if r['kernel'] != 'SIDE-dirichlet-mod-24') == 9 and not any('NOT IN THE LIST' in l for l in lines_of('b818_axiom_prints.txt')) else 'DOES NOT HOLD',
              sum(1 for r in disp if r['kernel'] != 'SIDE-dirichlet-mod-24'), sum(1 for l in lines_of('b818_axiom_prints.txt') if 'NOT IN THE LIST' in l)),
          '  (N3) %s -- runs read %d ; built at the tag`s commit %d ; print step failed %d (%s) ; names outside the three %d' % (
              'HOLDS' if all(r.get('built_equal') for r in reads.values()) and not failed and np_ == 0 and not out_names else 'DOES NOT HOLD',
              len(reads), sum(1 for r in reads.values() if r.get('built_equal')), len(failed), ', '.join(failed) or 'none', len(out_names)),
          '  (N4) %s -- SIDE-meta %s ; SIDE-frobenius %s' % (
              'HOLDS' if all(v != 'NOT PRINTED' for _n, v, _p, _i in P['SIDE-meta']['names']) and all(v == 'PRINTED OVER THE TAG`S SOURCES' for _n, v, _p, _i in P['SIDE-frobenius']['names']) else 'DOES NOT HOLD',
              ', '.join(v for _n, v, _p, _i in P['SIDE-meta']['names']), 'the two files and no other, 5 PRINTED OVER THE TAG`S SOURCES'),
          '  (N5) %s -- questions put before the root %d ; runs sent again %d ; commits not at their remote: %s ; the remote heads: %s ; the scans: %s' % (
              'HOLDS TO THIS PAGE' if not bad_rows and nq == 0 and again == 0 and 'EACH REMOTE AT THE COMMITS WANTED' in rh and 'HOST FORMS 0' in sc else 'READ BELOW',
              nq, again, ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', rh, sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))',
          '  the case the banks show, said in the question: %s' % case_shown,
          '  the root`s answer: %s' % root_line,
          '  the act root: ' + act_root(), '',
          '### ### **b818 CLOSED AS A RECORD CLOSE: THE LIST 25 NAMES IN TWELVE KERNELS ; PRINTED %d ; PRINTED OVER THE TAG`S SOURCES %d ; NOT PRINTED %d ; OUTSIDE THE THREE %d ; '
          'STANDING 7 ; DISPATCHES %d, SENT AGAIN %d ; THE TABLE %s ; LEDGER LINES %d ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 4 WITH THE ROOT`S WAIT APART.**' % (
              len(by('PRINTED')), len(by('PRINTED OVER THE TAG`S SOURCES')), np_, len(out_names), len(disp), again,
              re.sub(r'^.*ROWS', 'ROWS', rows_foot).rstrip('.*'), len(llj['rows']), nq, run_h)]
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
