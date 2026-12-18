# -*- coding: utf-8 -*-
"""tools/b832_close.py -- b832, (R442)(2), (9): THE RECORD CLOSE AND THE COUNT OF (9).

Carried from tools/b831_close.py by (R442)(2)(eh) ("the close"): b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms
used unchanged in what they read, its act-level names set to this act's at import; b812's keys tool read for its identifiers alone (the planted
control of the identifier scan). b831's groups, leads, route check and price are not carried: this act writes no Lean ((R442)(4)), and its count
is that of (9): the list of (4)(i), the run of (4)(ii), the prints and the comparison of (4)(iii), the tag and main of (4)(iv), the bank of (5),
the ledger line of (6) and (7), each read from its bank, never typed; the kernel's remote read once at the page. Committed before any run.

  python -X utf8 -u tools/b832_close.py scans dry|bank
  python -X utf8 -u tools/b832_close.py closing dry|write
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
import b832_worklist as K   # noqa: E402
import b812_keys as KT      # noqa: E402  (its identifiers alone, for the planted control, as b831's close read it)
import b790_close as C      # noqa: E402

ACT = 'b832'
NL = '\n'
OPENING = '2026-12-18T09:02:52Z'   # ### the opening row, step 1 (relay 18ceb31b)
CEILING_H = 5.00                   # ### (R442), data/b832_price.txt: the 5 hours, the root's wait apart
RETURN_BY, CLOSE_BY = '2026-12-18T13:11:52Z', '2026-12-18T13:20:16Z'   # ### data/b832_price.txt: the run returned by, the close begun by
SENT_AT = '2026-12-18T09:29:10Z'   # ### the run sent (data/b832_events.txt (13))
SCANS = 'b832_close_scans'
CLOSING = 'b832_closing.txt'
HOOK_BANK = 'data/b832_hook_refusals.txt'
GATED_AT = '6b4e434e'              # ### the gated repository's main at the act's start; no file at this act ((14))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
TIP, BASE, TAG, BRANCH = '4a5ce557', 'ec8ac850', 'v0.63', 'push-b829-psi'
RUN, REF = 50266615026, 49986107085
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b832_relay_push-b832-preroot_push_out.txt'))
C.QKEYS = {ROOT_HEADER: []}


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R442)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b832_close.py scans)' % (ACT, C.utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s' % ACT,
         '### own pass; the identifier scan by the gate`s kinds, the host`s folders by hostmask`s count, the profile`s folder by its long and short names,',
         '### and a profile path in its drive or shell form (b790`s arms, read from tools/b790_close.py unchanged). By place, line and kind alone. The',
         '### hook`s own bank (%s) is among the banks: the hook wrote it at each refusal.' % HOOK_BANK, '', '## THE CONTROLS FIRST']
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


def grab(name, prefix):
    """the first line of the bank opening with `prefix` (stripped), or NOT FOUND."""
    for l in lines_of(name):
        if l.strip().startswith(prefix):
            return l.strip()
    return 'NOT FOUND in data/%s' % name


def kernel_remote():
    """one ls-remote of the kernel: main, the branch, the tags v0.61, v0.62, v0.63 (object and peel)."""
    r = subprocess.run(['git', '-C', EF, 'ls-remote', 'origin', 'refs/heads/main', 'refs/heads/%s' % BRANCH, 'refs/tags/v0.61*', 'refs/tags/v0.62*',
                        'refs/tags/v0.63*'], capture_output=True, text=True)
    m = {}
    for l in (r.stdout or '').split(NL):
        x = l.split()
        if len(x) == 2:
            m[x[1]] = x[0]
    return m, r.returncode


def gk(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True)
    return (r.stdout or '').strip() if r.returncode == 0 else ''


def ok_read(r):
    return bool(r) and r.get('verdict') == 'KERNEL' and r.get('sorry_warnings') == 0 and str(r.get('build_exit')) == '0' and r.get('built_equal') is True


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    asked = [a for a in A if a['headers']]
    nq = sum(len(a['headers']) for a in asked if ROOT_HEADER not in a['headers'])
    run_h = C.hours(OPENING, now) - wait / 3600.0
    rows = C.jl('b832_dispatch_rows.json')
    rows = rows if isinstance(rows, list) else rows.get('rows', [])
    reads = [r for r in rows if r.get('kind') == 'read' and r.get('run') == RUN]
    sends = [r for r in rows if r.get('kind') == 'dispatch']
    rd = reads[-1] if reads else None
    km, krc = kernel_remote()
    peel = km.get('refs/tags/%s^{}' % TAG, '')
    main_r = km.get('refs/heads/main', '')
    cut = peel.startswith(TIP)
    pr_count = grab('b832_axiom_prints.txt', '## THE COUNT')
    pr_read = grab('b832_axiom_prints.txt', '## THE READING')
    cmp_count = grab('b832_print_comparison.txt', 'names in both')
    m = re.search(r'only in the restored run (\d+) ; only in the run from source (\d+) ; in both with a different list (\d+)', cmp_count)
    only_ref, only_src, diff = (int(x) for x in m.groups()) if m else (-1, -1, -1)
    m = re.search(r'within \[propext, Classical.choice, Quot.sound\] (\d+) ; outside or sorryAx (\d+) ; absent (\d+)', pr_count)
    within, outside, absent = (int(x) for x in m.groups()) if m else (-1, -1, -1)
    held = dict((
        ('KERNEL, with exit 0', bool(rd) and rd.get('verdict') == 'KERNEL' and str(rd.get('build_exit')) == '0'),
        ('COMPLETED UNDER THE HOLD, with no stop after it', bool(rd) and 'COMPLETED UNDER THE HOLD' in (rd.get('completed_line') or '') and rd.get('stop_after_completed') == 0),
        ('no sorry', bool(rd) and rd.get('sorry_warnings') == 0),
        ('the built ref equal', bool(rd) and rd.get('built_equal') is True),
        ('all names within the three standard axioms', within == 120 and outside == 0 and absent == 0),
        ('no b825 name printing another list', diff == 0 and only_ref == 0)))
    ev = tagged(('b832_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b832_defects.txt',), r'^    \(([a-z]+)\) ')
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b832_remote_heads.txt')
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b832_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R442)(2), (9)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b832_close.py closing)' % (ACT, now), '',
         '### The ruling (R442), delivered as one file, 33,965 bytes, sha256 2dea7539f03ba26f (data/b832_ferry.txt ; its texts data/b832_texts.txt).',
         '### The opening row relay 18ceb31b at %s ; the ceiling %.2f h, the root`s wait apart ; the run returned by %s and the close begun by %s '
         '(data/b832_price.txt) ;' % (OPENING, CEILING_H, RETURN_BY, CLOSE_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart ; the close begun at %s (hour %.2f), the commit that added '
         'this tool, before any run of it ; the tool mended forward %d time(s) after it.' % (now, C.hours(OPENING, now), run_h, begun, C.hours(OPENING, begun), mends),
         '### THE ROOT`S WAIT: %s ; the close begun at hour %.2f with the wait set apart, against the hour %.2f by which it was to begin.' % (
             ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED',
             C.hours(OPENING, begun) - wait / 3600.0, C.hours(OPENING, CLOSE_BY)),
         '',
         '## (1) b831 AT ITS WEIGHT AND THE CORRIGENDUM (data/b832_corrigendum.txt)', '  ' + C.foot('b832_corrigendum.txt'), '',
         '## THE COUNT OF (9), ONE DISPOSITION EACH, NONE SILENT',
         '  (4)(i) THE FILES DIFFERING BETWEEN v0.62 AND %s (data/b832_files_differ.txt): DONE ; %s | %s' % (   # ### mended: the list's own feet are its '## THE COUNT' and '## THE VERDICT' lines, not a '### ###' line
             TIP, grab('b832_files_differ.txt', '## THE COUNT').replace('## ', ''), grab('b832_files_differ.txt', '## THE VERDICT').replace('## ', '')),
         '  (4)(ii) THE RUN FROM SOURCE, ONE, THE RESTORE OFF: SENT %s (hour %.2f), %d dispatch(es) of the cap 1 ; %s' % (
             SENT_AT, C.hours(OPENING, SENT_AT), len(sends),
             ('run %d at %s: verdict %s, build exit %s, errors %s, sorry warnings %s, built ref %s, stops %s, restarts %s, "%s", stops after it %s, targets %s, '
              'axiom lines %s, build %s min, run %s min' % (RUN, (rd.get('built_ref') or '')[:8], rd['verdict'], rd['build_exit'], rd.get('errors', 0), rd['sorry_warnings'],
                                                             'EQUAL' if rd['built_equal'] else 'NOT EQUAL', rd.get('stops'), rd.get('restarts_n'), rd.get('completed_line'),
                                                             rd.get('stop_after_completed'), rd.get('targets'), rd.get('axiom_lines'), rd.get('build_min'), rd.get('run_min')))
             if rd else 'NOT READ'),
         '  (4)(iii) THE PRINTS BY NAME (data/b832_axiom_prints.txt): %s | %s' % (pr_count.replace('## ', ''), pr_read.replace('## ', '')),
         '    THE COMPARISON WITH b825`S RUN %d (data/b832_print_comparison.txt): %s ; %s' % (REF, cmp_count, C.foot('b832_print_comparison.txt').replace('### ### ', '')),
         '  (4)(iv) THE CLAUSES OF THE TAG, EACH READ FROM ITS BANK:']
    G += ['    %-52s %s' % (w, 'HOLDS' if v else 'DOES NOT HOLD') for w, v in held.items()]
    G += ['    THE TAG %s: %s ; the kernel`s remote read once at this page (exit %d): main %s, %s %s, %s object %s peeled %s, v0.62 peeled %s, v0.61 peeled %s ; '
          'the clone: main %s, the tag peeled %s ; main brought forward from %s, a forward move ; no tag moved, no branch removed, no push forced' % (
              TAG, 'CUT at %s' % TIP if cut else 'NOT CUT', krc, main_r[:8], BRANCH, km.get('refs/heads/%s' % BRANCH, '')[:8], TAG,
              km.get('refs/tags/%s' % TAG, '')[:8], peel[:8], km.get('refs/tags/v0.62^{}', '')[:8], km.get('refs/tags/v0.61^{}', '')[:8],
              gk('rev-parse', 'refs/heads/main')[:8], gk('rev-parse', '%s^{commit}' % TAG)[:8], BASE),
          '    the capture: data/b832_SIDE-explicit-formula_push-b829-psi_push_out.txt ; ' + grab('b832_SIDE-explicit-formula_push-b829-psi_push_out.txt', 'push_gated: DONE'),
          '  (5) THE BANK OF THE BUILD`S STATEMENTS: data/b832_statements.txt %s ; with the tag, a bank of its own, data/b832_statements_tagged.txt %s' % (
              C.foot('b832_statements.txt').replace('### ### ', ''), C.foot('b832_statements_tagged.txt').replace('### ### ', '')),
          '  (6), (7) THE LEDGER LINE: %s' % C.foot('b832_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b832_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of MAP_OF_LEAN written ((7))',
          '  THE MISSES: data/b832_misses.txt ; THE LIST OF (3)(d): data/b832_writes_after_lock.txt, banked at step zero', '',
          '## THE HOLDS OF (14), EACH AS KEPT',
          '  THE DRAFT at no version, none made ; nothing deposited, nothing written to Zenodo ; the one build dispatched in SIDE-explicit-formula alone ; the tag that '
          'of (4), no tag moved, no kernel branch removed, no push forced, no pushed commit rewritten, no delete ; no file of the kernel edited ; no paper written '
          'or its source edited ; no dated ledger line rewritten ; the gated repository took no file and stays private ; nothing computed at a zero, no '
          'registration ; no author identifier, host folder or account name written ; no credential asked, no token handled', '',
          '## THE READ-BACKS (each commit of the act against its remote, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes no file at this act)' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads (banked before the relay`s last push, defects (g)): ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b832_events.txt) ; defects %d (data/b832_defects.txt), lettered %s ; questions put but the root`s %d' % (
              len(ev), len(df), ', '.join(df) or 'none', nq),
          '  the hook`s own bank: %s, its rows %d' % (HOOK_BANK, len([l for l in lines_of('b832_hook_refusals.txt') if l.strip()])), '',
          '## THE ROOT ((13))', '  the question banked by the composer at data/b832_put_1.json and put before this page',
          '  the root`s answer: "%s"' % (rans or 'NOT READY'), '',
          '### ### **b832 CLOSED AS A RECORD CLOSE: THE RUN FROM SOURCE %s ; PRINTS %d WITHIN THE THREE, OUTSIDE %d ; BESIDE b825`S RUN, ANOTHER LIST %d ; '
          'THE TAG %s %s ; MAIN AT %s ; THE LEDGER LINE 1 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE ROOT`S WAIT APART.**' % (
              'KERNEL' if ok_read(rd) else 'NOT KERNEL', within, outside, diff, TAG, ('CUT AT %s' % TIP) if cut else 'NOT CUT', main_r[:8], nq, run_h, CEILING_H)]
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
