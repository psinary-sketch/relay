# -*- coding: utf-8 -*-
"""tools/b819_close.py -- b819, (R429)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b818's close (tools/b818_close.py) under this act's name ((R429)(2)(cu), "the close"), written whole for this act by the Write tool from its
byte copy: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, its act-level
names set to this act's at import; b817's keys tool read for its identifiers alone (the planted control of the identifier scan). The scans()
route is b818's unchanged, its words (R429). The act root read from data/act_roots.txt; the events and defects counted over the act's banks.

CHANGED FROM b818's: the count of (R429)(10) in the place of (R428)(10): the reads of (4) from the head of data/b819_axiom_prints.txt; the
controls of (2)(cu) from their banks' feet; the dispatch and the run read from data/b819_dispatch_rows.json (the run, the commit built, its
target, the line banked with its profile, or NOT PRINTED with its cause); the second course of (5)(d), USED with its run or NOT USED; the lines
printing a name as unknown, by count; the row of (7) and the table's foot; the runs sent, two at most; the kernel's remote after the act
(data/b819_remote_heads.txt); the ledger line; the corrigendum line; [W]; the clauses of (2); (12); (3)(d); the hours. The expectations (N1) to
(N3) of (R429). The push checks counted from the captures; the root's question, answer and wait read from the transcript and the composer's
bank (C.waits()), no root word typed into the tool. Committed before any run.

  python -X utf8 -u tools/b819_close.py scans dry|bank
  python -X utf8 -u tools/b819_close.py closing dry|write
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
import b819_worklist as K   # noqa: E402
import b817_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b819'
NL = '\n'
OPENING = '2026-12-16T06:01:31Z'        # ### the opening row, step 1 (relay 74c0d1a5)
CEILING_END = '2026-12-16T08:01:31Z'    # ### 2 h by (3)(a), the root's wait apart (data/b819_price.txt)
DISPATCH_BY, CLOSE_BY = '2026-12-16T07:01:31Z', '2026-12-16T07:36:19Z'   # ### data/b819_price.txt: hours 1.00 and 1.58
STEPZERO_END = '2026-12-16T06:17:14Z'   # ### step zero's last banks, relay 104106ab (step 4)
DISPATCH_AT = '2026-12-16T06:33:59Z'    # ### the dispatch row committed, relay 5e243d55 (step 8): "the dispatch being begun when its row is committed"
SENT_AT = '2026-12-16T06:36:34Z'        # ### the send, run 49736347808 (data/b819_dispatch_rows.json)
SCANS = 'b819_close_scans'
CLOSING = 'b819_closing.txt'
HOOK_BANK = 'data/b819_hook_refusals.txt'
GATED_AT = '3f7b6a00'   # ### the gated repository's main at the act's start (b817's last entry); no entry at this act
ROOT_HEADER = 'Next act'
NAME = 'SIDEGRHTransfer.grh_structural_exhaustiveness_proved'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b819_relay_push-b819-preroot_push_out.txt'
PP_CAP = 'b819_PLACE-papers_push-b819-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP))

STD = ('propext', 'Classical.choice', 'Quot.sound')
NOT_TAKEN = (
    'Any edition of a paper, the row of (7) among them ((12)).',
    'Any other kernel ((12)).',
    'A build at the seat of SIDE-grh-transfer, which needs Mathlib ((12)).',
    'A new tag, a list of names or a workflow file in any kernel ((12)).',
    'Any record at Zenodo ((12), (15)).',
)
LEFT = (
    'To the navigator`s seat: the row of (7) (data/b819_print_rows.txt) with b818`s table (data/b818_print_rows.txt), and what b818`s closing leaves to it, as it says there.',
    'To the act that writes the last editions of the deposit, under its own ruling: the Status cells of the rows the two tables mark, the lines of the plan`s table D, '
    'and what the author`s answers on the plan`s matters settle, each answered on 16 December 2026 as the navigator recommended ([W2]), and nothing of content.',
    'To the author`s word: what (R427)(12) leaves to it, each as it says there.',
    'To later Lean acts and to the next act that edits tools: what b818`s closing leaves to each, as it says there ; and for the act that next writes in '
    'SIDE-grh-transfer: its library has no root module, so a target for its workflow is a module`s name (data/b819_axiom_prints.txt, the head of (4)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: each push capture read masked straight after its push, before it was staged'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a dispatch refused or held past its hour', 'NOT PRINTED with that cause', 'NOT USED: dispatch 1 accepted and sent once at 06:36:34Z, its row committed at 06:33:59Z'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop at this act'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED at step zero: events (6), the card`s ritual'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR naming [U3] alone'),
    ('the host`s restart flag', 'an event, the act going on ([W3])', 'NOT USED: the flag read at each commit, none set'),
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
    L = ['%s -- (R429)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b819_close.py scans)' % (ACT, C.utc()), '',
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


def outside(prof):
    return bool(prof) and prof != 'none' and any(a.strip() not in STD for a in prof.strip('[]').split(','))


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b819_remote_heads.txt')
    ev = tagged(('b819_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b819_defects.txt',), r'^    \(([a-z]+)\) ')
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
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b819_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    ppcap, rlcap = done_captures(PP_CAP), done_captures(RELAY_CAP)
    llj = json.load(io.open(os.path.join(D, 'b819_ledgerlines.json'), encoding='utf-8'))
    amend = json.load(io.open(os.path.join(D, 'b819_amendments.json'), encoding='utf-8'))
    n_amend = len(amend.get('rows') or []) if isinstance(amend, dict) else len(amend)
    pcr = dict((n, pushchecks(f)) for n, f in (('relay', RELAY_CAP), ('papers', PP_CAP)))
    pp_commits = [c[:8] for b in backs if b['repo'] == 'PLACE-papers' for c, _s in b['rows']]
    rows = json.load(io.open(os.path.join(D, 'b819_dispatch_rows.json'), encoding='utf-8'))
    disp = [r for r in rows if r.get('kind') == 'dispatch']
    refused = [r for r in rows if r.get('kind') == 'dispatch_refused']
    reads = [r for r in rows if r.get('kind') == 'read']
    used2 = any(r.get('item') == 'printsGT2' for r in disp + refused)
    pb = lines_of('b819_axiom_prints.txt')
    # ### b819 mend: every line of the head ending in its verdict, "b818`S RUN" among them (the dry read 4 of the 5)
    head = [l.strip() for l in pb if l.startswith('  ') and re.search(r' -- (NOT )?AS \(4\) SAYS$', l.rstrip())]
    nline = [l.strip() for l in pb if l.startswith('    %s: ' % NAME)]
    unk = [l.strip() for l in pb if l.startswith('  THE LINES PRINTING A NAME AS UNKNOWN')]
    tgt = [l.strip() for l in pb if l.startswith('  THE TARGET SENT: ')]
    m = re.match(r'^\S+: axioms (none|\[[^\]]*\])', nline[0]) if nline else None
    prof = m.group(1) if m else None
    printed = bool(prof) and 'run ' in nline[0]
    out_ = printed and outside(prof)
    pf = (feet('b819_axiom_prints.txt') or ['NO VERDICT LINE'])[-1]
    rows_foot = (feet('b819_print_rows.txt') or ['NO VERDICT LINE'])[-1]
    row_line = [l.strip() for l in lines_of('b819_print_rows.txt') if l.startswith('## THIS ROW: ')]
    run_h = C.hours(OPENING, now) - wait / 3600.0
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    case_shown = ('%s' % nline[0]) if printed else ('NOT PRINTED: %s' % (nline[0] if nline else 'no line in the bank'))
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s ; read at (14)' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11)'
    over_d = ('NOT USED: step zero whole at %s, the dispatch begun at %s (by %s), the close begun at %s (hour %.2f), before %s' % (
        STEPZERO_END[11:], DISPATCH_AT[11:], DISPATCH_BY[11:], begun[11:], C.hours(OPENING, begun), CLOSE_BY[11:]))
    defaults = [(a, b, c if c is not None else (root_d if a.startswith('the root') else over_d)) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 40e70091): amendment rows %d ; data/b819_remote_heads.txt read in the post-push suite`s place ; no mirror built at this act' % n_amend),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b819-preroot in the relay and the papers, each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R429)`s words'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the run`s folder outside every tracked tree ; the seat`s readers in the scratch folder'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: ' + ' ; '.join('%s CLEAR %d, REFUSED %d, DONE %d' % (n, a, b, c) for n, (a, b, c) in pcr.items())
         + ' ; the refused push of the papers at 06:51:14Z sent again after the step rows were committed'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: read by the one-call tool, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, pushed and read back ; the step rows committed before the push' % ', '.join(pp_commits)),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'KEPT at the summaries of 06:28:46Z and after (events (22)), writes lost 0 ; not kept at step zero`s two (defects (a), (d))'),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 40e70091), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'as (R397)(2)(m) above'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper entered'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the dispatch tool`s mend at 4164e0bd and the print tool`s at 32f6b47d (defect (e)) ; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten' % mends),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question put as banked ; no other question'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the ledger-line tool`s figures counted from the two prints banks and held to their feet ; ' + C.foot('b819_ledgerlines.txt')),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m) above'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop at this act'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R429)(2)(cv) below'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: step zero`s banks committed by 104106ab (step 4) and pushed, before component 1'),
        ('(R429)(2)(cu)', 'THE TOOLS', 'USED: the print tool, the dispatch tool, the table`s tool, the ledger-line tool, the remote-heads reader and this close from b818`s, each committed '
         'before its run, each searched for b818`s names and words and each hit read ; the print tool`s four controls %s ; the dispatch tool`s %s' % (
             C.foot('b819_prints_control.txt'), C.foot('b819_controls_control.txt'))),
        ('(R429)(2)(cv)', 'THE PARTS BY (2)(af)', 'USED: the print, the row and the line, each part`s bank committed, its step row and the relay pushed and read back before the next '
         '(DONE captures of the relay: %s) ; the dispatch row committed and pushed before the send ; the papers pushed at %s' % (', '.join(x[11:] for x in rlcap) or 'NONE', ', '.join(x[11:] for x in ppcap) or 'NONE')),
        ('(R429)(2)(cw)', 'THE REPEATS RESTATED', 'USED in the restatement at step zero and after each summary ; met again in kind: defects %s' % ', '.join(df)),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R429)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b819_close.py closing)' % (ACT, now), '',
         '### The ruling (R429), delivered as one file: the ruling with its ferry and its texts, 25,776 bytes, sha256 a781b993214c833c (data/b819_ferry.txt ; its texts data/b819_texts.txt).',
         '### The opening row relay 74c0d1a5 at %s ; the ceiling 2 h by (3)(a), to %s, the root`s wait apart ; the dispatch begun by %s ; the close priced to begin by %s ;' % (
             OPENING, CEILING_END, DISPATCH_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3), (10)): run to the root`s question %.2f ; PAUSED 0.00 (no pause asked) ; step zero whole at %s (hour %.2f) ; the dispatch begun at %s (hour %.2f), '
         'sent at %s ; the close begun at %s (hour %.2f), the commit that added the close tool ; the close`s hour %s.' % (
             run_to_q, STEPZERO_END[11:], C.hours(OPENING, STEPZERO_END), DISPATCH_AT[11:], C.hours(OPENING, DISPATCH_AT), SENT_AT[11:],
             begun[11:], C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE ROOT`S WAIT, apart from the ceiling by (3)(a): %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'][11:], C.hours(OPENING, rw['ask']), rw['end'][11:], wait, wait / 3600.0))
             if rw and rw['ask'] and rw['end'] else ('asked %s, NOT ANSWERED at this page' % rw['ask'][11:] if rw and rw['ask'] else 'NOT ASKED at this page')), '',
         '## (1) b818 AT ITS WEIGHT AND THE CORRIGENDUM (data/b819_corrigendum.txt)', '  ' + C.foot('b819_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE READS OF (4) (data/b819_axiom_prints.txt, the head): %d, AS (4) SAYS %d' % (len(head), sum(1 for l in head if l.endswith('-- AS (4) SAYS')))]
    G += ['    ' + re.sub(r' -- (AS|NOT AS) \(4\) SAYS$', r' -- \1 (4) SAYS', l)[:260] for l in head]
    G += ['  THE CONTROLS OF (2)(cu): the print tool ' + C.foot('b819_prints_control.txt') + ' ; the dispatch tool ' + C.foot('b819_controls_control.txt')]
    for r in disp:
        rd = [x for x in reads if str(x.get('run')) == str(r.get('run'))]
        rd = rd[-1] if rd else {}
        G.append('  THE DISPATCH %d (%s): SIDE-grh-transfer at %s through the workflow at %s, sent %s, run %s ; the run read: %s, the commit built %s (%s the tag`s commit), build exit %s, '
                 'axiom lines %s of targets %s, sorryAx %s' % (
                     r['n'], r['item'], r['sha'][:8], r.get('at_ref'), r['at'][11:], r['run'], rd.get('conclusion', 'NOT READ'), (rd.get('built_ref') or 'NONE')[:8],
                     'EQUAL TO' if rd.get('built_equal') else 'NOT', rd.get('build_exit'), rd.get('axiom_lines'), rd.get('targets'), 'PRESENT' if rd.get('sorryAx') else 'ABSENT'))
    G += ['    ' + x for x in tgt]
    G += ['  THE LINE BANKED: %s' % (nline[0] if nline else 'NONE') + (' -- PRINTED, (5)(c)`s first case, within the three standard axioms' if printed and not out_ else
                                                                   ' -- OUTSIDE THE THREE STANDARD AXIOMS: to the navigator' if out_ else ' -- NOT PRINTED'),
          '  THE SECOND COURSE OF (5)(d): %s' % ('USED, run %s' % ', '.join(str(r['run']) for r in disp if r.get('item') == 'printsGT2') if used2 else 'NOT USED: (5)(c)`s last case not met'),
          '  THE LINES PRINTING A NAME AS UNKNOWN, BY COUNT: %s' % ('; '.join(x.split(': ')[-1] for x in unk) or 'NONE READ'),
          '  THE PRINT BANK`S FOOT: ' + pf,
          '  THE ROW OF (7): ' + (row_line[0][len('## THIS ROW: '):] if row_line else 'NOT FOUND') + ' ; THE TABLE`S FOOT: ' + rows_foot,
          '  THE RUNS SENT: %d of two at most ; dispatches refused %d ; runs sent again 0' % (len(disp), len(refused)),
          '  THE KERNEL`S REMOTE AFTER THE ACT, ITS HEAD AND ITS TAGS AGAINST THEIR READ BEFORE: ' + rh,
          '  THE LEDGER LINE [L1]: ENTERED at OPEN_TRAILS %s, papers %s -- %s' % (', '.join(':%s' % r['ot_line'] for r in llj['rows']), ', '.join(pp_commits) or 'NONE',
                                                                          C.foot('b819_ledgerlines.txt')),
          '  THE CORRIGENDUM LINE (fs): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: the three delivered ([W1] to [W3]) banked at data/b819_author_words.txt before any clause resting on one ; none struck ; [W3] read for the restart flag, none set',
          '  THE LIST OF (3)(d): data/b819_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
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
          '  events %d (data/b819_events.txt) ; defects %d (data/b819_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df)),
          '  the misses: data/b819_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- the run with the modules as its target built at the tag`s commit %s and %s the name`s line ; the second course %s' % (
              'HOLDS' if printed and disp and all(x.get('built_equal') for x in reads) and not used2 else 'DOES NOT HOLD',
              'EQUAL' if all(x.get('built_equal') for x in reads) else 'NOT EQUAL', 'printed' if printed else 'did not print', 'USED' if used2 else 'NOT USED'),
          '  (N2) %s -- the profile %s' % ('HOLDS' if printed and not out_ else 'DOES NOT HOLD', prof or 'NONE'),
          '  (N3) %s -- questions put but the root`s %d ; runs sent %d ; commits not at their remote: %s ; the remote heads: %s ; the scans: %s' % (
              'HOLDS TO THIS PAGE' if not bad_rows and nq == 0 and len(disp) <= 2 and 'EACH REMOTE AT THE COMMITS WANTED' in rh and 'HOST FORMS 0' in sc else 'READ BELOW',
              nq, len(disp), ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', rh, sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))',
          '  the case the banks show, said in the question: %s' % case_shown,
          '  the root`s answer: %s' % root_line,
          '  the act root: ' + act_root(), '',
          '### ### **b819 CLOSED AS A RECORD CLOSE: %s %s%s ; RUNS SENT %d OF 2 ; THE SECOND COURSE %s ; UNKNOWN LINES %s ; THE TABLE %s ; LEDGER LINES %d ; QUESTIONS BUT THE ROOT`S %d ; '
          'THE PAGE AT HOUR %.2f OF 2 WITH THE ROOT`S WAIT APART.**' % (
              NAME, 'PRINTED' if printed else 'NOT PRINTED', (' ' + prof) if printed else '', len(disp), 'USED' if used2 else 'NOT USED',
              '; '.join(x.split(': ')[-1] for x in unk) or '-', re.sub(r'^.*ROWS', 'ROWS', rows_foot).rstrip('.*'), len(llj['rows']), nq, run_h)]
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
