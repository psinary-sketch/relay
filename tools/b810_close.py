# -*- coding: utf-8 -*-
"""tools/b810_close.py -- b810, (R420)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b808's close (tools/b808_close.py) carried under this act's name by (R420)(2)(bt) ("the remote-heads reader and the close") and written
again here by the Write tool for this act's count: b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used
unchanged in what they read, with its act-level names set to this act's at import; b803's keys tool read for its identifiers alone (the
planted control of the identifier scan). The scans() route is b808's, its words set to (R420). The page holds (10), one disposition for
each, none silent: the read of (3)(e) in its figures; the routes stated under (4)(b), each with its premise and its control; each
requirement of [T](1), MET with the line of the artifact that shows it or NOT MET, read in the artifact of the run that completed (else of
the last run from source read) and of the control; the dispatches, each with its run, the restore's value, its verdict, the job it
reached, its low, its parts and each stop and restart, read from its artifact; the workflow's difference from b969d759, its lines added and
removed and the lines its comment gained, whole; the list of files differing before the merge; the merge, MADE with its commit or NOT MADE
WITH ITS CAUSE; the comparison of (5) in its count, with each name that differs; the sentence of (6); the two ledger lines; the
corrigendum lines; the entries of [W]; the leads of [T](3); the clauses of (2); the list of (3)(d); the hours, each apart. Then (11)'s
defaults as used, the read-backs, the events and defects, the expectations (N1) to (N5) each on its own, (12) as carried, the root of
(14). By (3)(a) the root's wait stands apart from the ceiling. Committed before any run.

  python -X utf8 -u tools/b810_close.py scans dry|bank
  python -X utf8 -u tools/b810_close.py closing dry|write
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
import b810_worklist as K   # noqa: E402
import b803_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b810'
NL = '\n'
OPENING = '2026-12-14T06:26:22Z'   # ### the opening row, step 1 (relay e0299ffa)
SCANS = 'b810_close_scans'
CLOSING = 'b810_closing.txt'
HOOK_BANK = 'data/b810_hook_refusals.txt'   # ### written by the hook at each refusal; committed once at 56d96f99 (defects (h), (i)), not staged again
GATED_AT = '47586653'              # ### the gated repository's main at the act's start (b809's entry); it takes no file at this act ((15))
ROOT_HEADER = 'Next act'
EF = 'D:/SIDE-explicit-formula'
BASE = 'b969d75992918fa9d243051f7f22d823e7976253'
BRANCH = 'push-b810-source'
WORKFLOW = '.github/workflows/build-module.yml'
RUNS = 'D:/b810-runs'
CMP_RUN = 49186723588              # ### (5): the restored run at b969d759 on which b808 read its prints
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
C.push_captures = lambda: re.findall(CAP_RX, C.rd('b810_relay_push-b810-preroot_push_out.txt'))
RP = json.load(open(os.path.join(D, 'b810_reprice.json'), encoding='utf-8'))
CEIL_H, CEIL_END, CLOSE_BY = RP['ceiling_taken_h'], RP['ceiling_end_at'], RP['begin_close_at']
ROUTES = {1: ('[T](2)(ii), THE PART RUN AGAIN AFTER A STOP WITHIN THE RUN, THE CAP 6', '36284676', 'relay 0fa3c8fb, the bank`s section THE ROUTE STATED'),
          2: ('[T](2)(i) BESIDE (ii), THE CLOSURE OF THE TARGET IN TOPOLOGICAL ORDER FOUR MODULES AT A TIME, A STOPPED CHUNK RUN AGAIN ONE MODULE AT A '
              'TIME, THE CAP 6', '0101b09b', 'relay 58d35e8b, the bank`s section THE ROUTE OF THE SECOND TRIAL')}


def _sentences():
    L = C.rd('b810_ferry.txt').split(NL)
    return dict(re.findall(r'\(([abc])\) [^"]*?: "([^"]+)"', L[20]))


S6 = _sentences()

CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 19f99a92): amendment row 1 ; data/b810_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b810-preroot in the relay, moved forward before each push ; push-b810-source in the kernel, pushed alone at each '
     'kernel commit%(merge_b)s ; nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist set to (R420) at stage one, the W list banked ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s makers, simulations and readers in the scratch folder (wfsim810.py, wfsim810b.py, '
     'order810.py, the waits), the runs` artifacts under RUNS on the data volume'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push of the relay ; ONE relay push REFUSED at the '
     'tool (07:12:35Z: a step row not committed and a pushed bank rewritten, defects (f), (g)), nothing pushed, mended forward'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no refusal of the close met to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, clear at each'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', '%(papers)s'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', '%(chain)s'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 19f99a92), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'AS (R397)(2)(m) above, kept and not kept at the boundaries it names ; the progress note written at the record close'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', '%(repairs)s'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED at the root alone, put as banked ; no question before it'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the dispatch tool`s controls 33 of 33 at each mend, the reader`s 12 of 12, '
     'the comparison tool`s 9 of 9, the remote-heads reader`s 7 of 7 ; the workflow`s build step run with lake stubbed in seven and in eight planted scenarios '
     'before each kernel commit ; the ledger tool`s dry HELD on its own control (a backtick in the papers` line) and mended forward before its write ; this page '
     'dry before written'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'AS (R397)(2)(m) above, kept and not kept at the boundaries it names'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: nothing computed at a zero ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop of the act ; the summaries met were no stop, each continued by the chain read'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED as (R420)(2)(bu) below'),
    ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the act`s kernel branch stands'),
    ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: the step-zero banks committed and the relay pushed and read back at f12a41f8, before component 1'),
    ('(R420)(2)(bt)', 'THE TOOLS', 'USED: b808`s kernel route with its control set to the one file (4e63656c), the dispatch tool (baa9397d, mended at 81ca399a and '
     '29e8b77d), b767`s reader carried (609f9d1d, its route command 864b1777 and its trial2 command e4b38fb2), the price tool (d33914e9) and the re-price beside '
     'it (29e8b77d), the comparison tool (0808c772), the ledger tool (91e602b1, mended 4230eed5), the remote-heads reader (6fbd5634) and this close ; each '
     'under this act`s name and committed before its run ; the control refusing an edit of a file standing at a tag set to the one file of (4)(d) in the '
     'route`s commit (4e63656c)'),
    ('(R420)(2)(bu)', 'THE PARTS BY (2)(af)', 'USED: the read of (3)(e), each route`s statement, each dispatch with its read and %(cmp_part)s, each banked, its step '
     'row written and the relay pushed and read back before the next ; each dispatch`s row committed before its send ; the kernel`s remote read before each '
     'kernel commit and again before its push'),
    ('(R420)(2)(bv)', 'THE REPEATS, RESTATED', 'USED: restated, numbered, at step zero and after each summary ; the chain read the next call after each but the first '
     'and :68155 (defects (a), (j)) ; %(hook_kinds)s sent and refused by the hook ; the tool committed before every run of it ; each wait on '
     'a run sent to the background from its start, no second run beside it'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', '%(root)s'),
    ('the papers` captures', 'staged after a masked read', '%(pcap)s'),
    ('the hour of (3)(b)', 'the order of (3)(c)', '%(hour_b)s'),
    ('a dispatch late at that hour', 'read and printed, nothing merged on it', '%(late)s'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop of the act'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED: none met to this page'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none met to this page'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED: no doubt entered as an event'),
    ('a route needing a second file, a larger runner or a setting', 'not taken, said in one line, carried to the root',
     '%(route_more)s'),
)
LEADS = (
    ('(i)', 'THE SIX OF b766`S STOPS AT b807`S STOP', 'CHECKED AND STRUCK: 0 of the six building or ready at run 49164959202`s stop, each with an import not '
     'built ; (N1) REFUTED (data/b810_source_build.txt ; misses (2))'),
    ('(ii)', 'A RUN FROM A BRANCH BUILDS THE COMMIT ITS REF NAMES', 'CHECKED AND USED: each run`s workflow read at push-b810-source`s tip (36284676, then '
     '0101b09b) and its built ref b969d759, EQUAL in every read row ; no commit on main for the trial'),
    ('(iii)', 'THE RESTART AFTER THE LOGGER`S SAMPLE ABOVE THE HOLD', 'CHECKED AND USED, its place moved: the wait reads the logger`s own samples in out/mem.log, '
     'no lake or lean left and the last sample after the STOP at or above the hold, inside the part`s loop (run_part) and not the logger`s, so that the logger '
     'stays as it was ; each RESTART line carries the sample it waited for'),
    ('(iv)', 'EACH ATTEMPT`S LOG UNDER ITS OWN NAME', 'CHECKED AND USED: build_part_one.attempt1.log to .attempt7.log in run 49237776631, each read for the job it '
     'reached ; in the second route each chunk`s attempts under out/part_one/ by the chunk`s name'),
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
    L = ['%s -- (R420)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b810_close.py scans)' % (ACT, C.utc()), '',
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


def act_root():
    r = [l for l in lines_of('act_roots.txt') if re.match(r'^\S*\s*%s\b' % ACT, l) or (' %s ' % ACT) in l[:40]]
    return r[-1].strip() if r else 'NOT YET MADE'


def step_at(phase=None, commit=None):
    for r in C.jl('%s_steps.json' % ACT)['rows']:
        if (phase and r.get('phase') == phase) or (commit and (r.get('commit') or '').startswith(commit)):
            return r['at']
    return ''


def kg(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return (r.stdout or '').replace('\r', '')


def dispatches():
    rows = C.jl('b810_dispatch_rows.json')
    return dict((r['n'], r) for r in rows if r.get('kind') == 'read'), dict((r['n'], r) for r in rows if r.get('kind') == 'dispatch')


def art(run):
    return '%s/ef-%d/build-module-%d' % (RUNS, run, run)


def af(run, name):
    p = os.path.join(art(run), *name.split('/'))
    return open(p, encoding='utf-8', errors='replace').read().replace('\r', '') if os.path.isfile(p) else None


def kernel_backs():
    steps = C.jl('%s_steps.json' % ACT)['rows']
    kc = [r['commit'] for r in steps if r['repo'] == 'SIDE-explicit-formula']
    r = subprocess.run(['git', '-C', EF, 'ls-remote', 'origin', 'refs/heads/main', 'refs/heads/%s' % BRANCH], capture_output=True, text=True)
    rem = dict((l.split()[1], l.split()[0]) for l in (r.stdout or '').split(NL) if len(l.split()) == 2)
    rm, rb = rem.get('refs/heads/main'), rem.get('refs/heads/%s' % BRANCH)
    rows = []
    for c in kc:
        at = [n for n, x in (('main', rm), (BRANCH, rb)) if x and subprocess.run(['git', '-C', EF, 'merge-base', '--is-ancestor', c, x],
                                                                                  capture_output=True).returncode == 0]
        rows.append((c, ('UNDER THE REMOTE ' + ' AND '.join(at)) if at else 'NOT AT THE REMOTE'))
    return rm, rb, ('read' if r.returncode == 0 else 'FAILED exit %d' % r.returncode), rows


def run_lines(run):
    """the lines of a run's build that the count prints: its parts, its chunks counted, each stop and restart, its end."""
    bt = (af(run, 'build_times.txt') or '').split(NL)
    keep = [l for l in bt if re.match(r'^(build start|build end|part one start|part one end|part two start|part two end|part whole|RESTART|END STOPPED|COMPLETED)', l)
            and not re.match(r'^part whole attempt \d+ start', l)]
    chunks = len([l for l in bt if re.match(r'^part one\.c\d{3} attempt 1 start', l)])
    return keep, chunks


def requirements(src, ctl):
    """[T](1) (i) to (viii): (verdict, the lines of the artifact that show it). src the run from source read (completed, else the last read);
    ctl the control's run or None."""
    out = []
    if not src:
        return [(k, 'NOT MET', 'no run from source read') for k in ('(i)', '(ii)', '(iii)', '(iv)', '(v)', '(vi)', '(vii)', '(viii)')]
    ck = (af(src, 'cache_kernel.txt') or '').split(NL)
    pick = lambda L, *ks: [l for l in L if any(l.startswith(k) for k in ks)]
    c_i = pick(ck, 'restore input:', 'restore hit:', 'restored key:', 'files under .lake/build before the build:')
    met_i = c_i == ['restore input: off', 'restore hit: none', 'restored key: none', 'files under .lake/build before the build: 0']
    out.append(('(i) NOTHING RESTORED', 'MET' if met_i else 'NOT MET', 'cache_kernel.txt: ' + ' | '.join(c_i)))
    mem = (af(src, 'mem.log') or '').split(NL)
    bt = (af(src, 'build_times.txt') or '').split(NL)
    att_mem = [l for l in mem if l.startswith('ATTEMPT ')]
    att_bt = [l for l in bt if re.search(r' attempt \d+ start ', l)]
    samples = [l for l in mem if re.match(r'^\d{4}-\d\d-\d\dT\S+ avail_mb=\d+$', l)]
    out.append(('(ii) THE HOLD KEPT, THE LOGGER BESIDE EVERY BUILD COMMAND', 'MET' if att_mem and len(att_mem) == len(att_bt) and samples else 'NOT MET',
                'mem.log: %d ATTEMPT marks against build_times.txt`s %d attempt starts ; samples %d ; LOW %s' % (
                    len(att_mem), len(att_bt), len(samples), ' '.join(l[4:] for l in mem if l.startswith('LOW ')) or '-')))
    starts = [l for l in bt if l.startswith('build start')]
    files0 = [l for l in ck if l.startswith('files under .lake/build before the build:')]
    out.append(('(iii) ONE RUN, ONE BUILD DIRECTORY THAT BEGINS EMPTY', 'MET' if len(starts) == 1 and files0 == ['files under .lake/build before the build: 0'] else 'NOT MET',
                'build_times.txt: %s ; %s ; the run %d, one artifact' % (' | '.join(starts), ' | '.join(files0), src)))
    ex = (af(src, 'build_exit.txt') or '').strip()
    comp = [i for i, l in enumerate(mem) if l.startswith('COMPLETED UNDER THE HOLD ')]
    stop_after = [l for i, l in enumerate(mem) if l.startswith('STOP ') and comp and i > comp[-1]]
    last = [l for l in bt if re.match(r'^part (two|whole) attempt \d+ end ', l)]
    met_iv = ex == '0' and comp and not stop_after and last and re.search(r'exit 0 stops 0', last[-1])
    out.append(('(iv) THE WHOLE TARGET, THE LAST PASS UNSTOPPED', 'MET' if met_iv else 'NOT MET',
                'build_exit.txt %s ; %s ; %s ; STOP lines after it %d' % (ex or '-', last[-1] if last else 'no pass of the whole target',
                                                                       mem[comp[-1]] if comp else 'no COMPLETED UNDER THE HOLD line', len(stop_after))))
    rs = (af(src, 'restarts.txt') or '').strip()
    stops = [l for l in mem if l.startswith('STOP ')]
    rst_m = [l for l in mem if l.startswith('RESTART ')]
    rst_b = [l for l in bt if l.startswith('RESTART ')]
    m = re.match(r'stops (\d+) ; restarts (\d+) of cap (\d+)', rs)
    met_v = bool(m) and int(m.group(1)) == len(stops) and int(m.group(2)) == len(rst_m) == len(rst_b)
    out.append(('(v) EVERY STOP SHOWN', 'MET' if met_v else 'NOT MET',
                'restarts.txt "%s" ; mem.log STOP %d, RESTART %d ; build_times.txt RESTART %d ; each RESTART line with its time, the sample and the job' % (
                    rs, len(stops), len(rst_m), len(rst_b))))
    out.append(('(vi) A CAP', 'MET' if m and int(m.group(2)) <= int(m.group(3)) == 6 else 'NOT MET', 'restarts.txt "%s" ; RESTART_CAP "6" in the job`s env' % rs))
    if ctl:
        cb = (af(ctl, 'build_times.txt') or '').split(NL)
        cr = (af(ctl, 'restarts.txt') or '').strip()
        parts = [l for l in cb if re.match(r'^part \S+ attempt \d+ start', l)]
        met_vii = parts == [x for x in parts if x.startswith('part whole attempt 1 start')] and len(parts) == 1 and cr.startswith('stops 0 ; restarts 0 of cap 0')
        out.append(('(vii) THE RESTORE ON UNCHANGED', 'MET' if met_vii else 'NOT MET', 'run %d build_times.txt: %s ; restarts.txt "%s"' % (ctl, ' | '.join(parts), cr)))
    else:
        out.append(('(vii) THE RESTORE ON UNCHANGED', 'NOT MET', 'no control run read'))
    ax = (af(src, 'axioms.txt') or '').split(NL)
    cl = (af(src, 'closure_log.txt') or '').split(NL)
    met_viii = bool(comp) and len(ax) > 2 and not ax[0].startswith('NOT RUN') and not cl[0].startswith('NOT RUN')
    out.append(('(viii) THE PRINTS AFTER', 'MET' if met_viii else 'NOT MET', 'axioms.txt %d lines, its first "%s" ; closure_log.txt its first "%s"' % (
        len([x for x in ax if x.strip()]), ax[0][:90], cl[0][:90])))
    return out


def workflow_diff(tip):
    ns = [l.split('\t') for l in kg('diff', '--numstat', BASE, tip).split(NL) if l.strip()]
    L = kg('show', '%s:%s' % (tip, WORKFLOW)).split(NL)
    blocks, i = [], 0
    while i < len(L):
        if L[i].startswith('# From b810'):
            j = i
            while j < len(L) and L[j].startswith('#') and (j == i or not L[j].startswith('# From ')):
                blocks.append(':%d %s' % (j + 1, L[j]))
                j += 1
            i = j
        else:
            i += 1
    tests = [':%d %s' % (k + 1, l.strip()) for k, l in enumerate(L) if 'COMPLETED UNDER THE HOLD' in l and 'awk' in l or "grep -q '^END STOPPED '" in l]
    base_c = [l for l in kg('show', '%s:%s' % (BASE, WORKFLOW)).split(NL) if l.startswith('#')]
    tip_c = [l for l in L if l.startswith('#')]
    kept = all(x in tip_c for x in base_c)
    return ns, blocks, tests, kept


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    krm, krb, khow, krows = kernel_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b810_remote_heads.txt')
    ev = tagged(('b810_events.txt', 'b810_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b810_defects.txt', 'b810_events_postseal.txt'), r'^    (?:DEFECT )?\(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    qasked = [a for a in A if a['headers'] and ROOT_HEADER not in a['headers']]
    nq = sum(len(a['headers']) for a in qasked)
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    run_h = C.hours(OPENING, now) - wait / 3600.0
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b810_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    bad_k = [(c[:8], s) for c, s in krows if s == 'NOT AT THE REMOTE']
    reads, sends = dispatches()
    src_n = [n for n in sorted(reads) if sends[n]['item'] == 'source']
    ctl_n = [n for n in sorted(reads) if sends[n]['item'] == 'control']
    done = [n for n in src_n if reads[n]['verdict'] == 'KERNEL']
    unread = sorted(set(sends) - set(reads))
    src_run = reads[done[0]]['run'] if done else (reads[src_n[-1]]['run'] if src_n else None)
    ctl_run = reads[ctl_n[-1]]['run'] if ctl_n else None
    ctl_kernel = bool(ctl_n) and reads[ctl_n[-1]]['verdict'] == 'KERNEL'
    led = json.load(open(os.path.join(D, 'b810_ledgers.json'), encoding='utf-8')) if os.path.isfile(os.path.join(D, 'b810_ledgers.json')) else {}
    key = led.get('outcome') or ('a' if done else 'c')
    cmp_foot = C.foot('b810_print_comparison.txt')
    cmp_names = []
    if os.path.isfile(os.path.join(D, 'b810_print_comparison.txt')):
        t = C.rd('b810_print_comparison.txt')
        sec = t.split('## EACH NAME THAT DIFFERS', 1)[1] if '## EACH NAME THAT DIFFERS' in t else ''
        cmp_names = re.findall(r'^  [A-Z][A-Z ]+: (\S+)$', sec, re.M)
    differ = C.rd('b810_files_differ.txt') if os.path.isfile(os.path.join(D, 'b810_files_differ.txt')) else ''
    main_local = kg('rev-parse', 'main').strip()
    tip = kg('rev-parse', BRANCH).strip()
    merged = bool(krm) and krm != BASE
    if merged:
        merge_line = 'MADE: the kernel`s main moved from b969d759 to %s by the standing route, read back at the remote ; no tag cut and none moved' % krm[:8]
    else:
        cause = ('no run from source completed inside the cap' if not done else 'the control with the restore on not read KERNEL' if not ctl_kernel
                 else 'the prints differ at a name' if cmp_names or 'AGREE ON EVERY NAME' not in cmp_foot else 'a second file differs' if differ and 'files differing 1 ' not in differ
                 else 'the hour of (3)(b) reached first')
        merge_line = 'NOT MADE, ITS CAUSE: %s ; main stays at b969d759 ; the branch %s stands at %s' % (cause, BRANCH, tip[:8])
    ns, blocks, tests, kept = workflow_diff(tip)
    reqs = requirements(src_run, ctl_run)
    rh_ok = 'EACH REMOTE AT THE COMMITS WANTED' in rh
    caps_pp = [f for f in os.listdir(D) if f.startswith('b810_PLACE-papers_') and f.endswith('_push_out.txt')]
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R420)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b810_close.py closing)' % (ACT, now), '',
         '### The ruling (R420), delivered as one file, 37,943 bytes, sha256 1c89bd73f8d3cc34 (data/b810_ferry.txt ; its texts data/b810_texts.txt).',
         '### The opening row relay e0299ffa at %s ; the ceiling 5 h, the seat`s table set again on the trial`s read to %.2f h ((3)(a), data/b810_price.txt, its '
         'second section), ending %s before the root`s wait ; the close begun by %s ;' % (OPENING, CEIL_H, CEIL_END, CLOSE_BY),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (10)), EACH APART: run to the root`s question %.2f ; paused 0.00 (no pause asked) ; the root`s wait %s ; the close begun at %s '
         '(hour %.2f), the commit that added this tool, before any run of it.' % (
             run_to_q, ('%.0f s (%.2f h), asked %s, answered %s' % (wait, wait / 3600.0, rw['ask'], rw['end'])) if rw and rw['end'] else 'NOT ANSWERED AT THIS PAGE',
             begun, C.hours(OPENING, begun)),
         '### THE WAITS ON THE RUNS, each from its send to its read row: ' + ' ; '.join(
             'dispatch %d %s to %s, %.2f h' % (n, sends[n]['at'][11:19], reads[n]['at'][11:19] if n in reads else 'NOT READ',
                                               C.hours(sends[n]['at'], reads[n]['at']) if n in reads else -1.0) for n in sorted(sends)), '',
         '## (1) b809 AT ITS WEIGHT AND THE CORRIGENDUM (data/b810_corrigendum.txt)', '  ' + C.foot('b810_corrigendum.txt'),
         '  the lines (ev), (ew) and (ex) entered in this act`s corrigendum bank with the seat`s reads beside them, with corrigenda row (127) ; in no ledger of '
         'the papers ; open to the author`s strike ; b809`s leftovers committed at relay 642dcc84 before the delivery`s bank (events (2))', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE READ OF (3)(e) (data/b810_source_build.txt), in its figures, each foot as banked:']
    G += ['    ' + l.replace('### ### ', '') for l in lines_of('b810_source_build.txt') if l.startswith('### ### **')]
    G += ['    run 49164959202 (b807`s, v0.59, the restore off) STOPPED at part one`s job 8931 of 9219, LOW 2519 MB, 226 modules built of 527 ; run 45236921224 '
          '(b767`s, completed) beside it, 113.1 min, LOW 2692 MB, no STOP (events (13))',
          '  THE ROUTES STATED UNDER (4)(b), each before its trial, with its premise and its control:']
    for n in sorted(ROUTES):
        r = reads.get(n)
        G.append('    %s, for dispatch %d (%s): its trial %s' % (ROUTES[n][0], n, ROUTES[n][2], ('%s, run %d' % (r['verdict'], r['run'])) if r else 'NOT SENT' if n not in sends else 'NOT READ'))
    G += ['    the first`s premise (a), that a second attempt meets fewer heavy modules ready at once, REFUTED by its own control: six restarts, each stopped '
          'with the same heavy set at the frontier ; the second`s premise, that the number ready together and not any one module stops the build, '
          + ('HELD by its control: the run completed by [T](1)' if 2 in done else 'NOT HELD by its control: the run did not complete' if 2 in reads else 'NOT TESTED'),
          '  EACH REQUIREMENT OF [T](1), read in run %s%s and the control run %s:' % (src_run or 'NONE', ' (completed)' if done else ' (the last run from source read, not completed)',
                                                                                    ctl_run or 'NONE')]
    G += ['    %-58s %-8s %s' % r for r in reqs]
    G += ['    the test after the edit, as it stands at %s (%s), whole:' % (tip[:8], WORKFLOW)] + ['      ' + x for x in tests]
    G += ['  THE DISPATCHES, %d of the cap 5 (4 from source at most, 1 with the restore on):' % len(sends)]
    for n in sorted(sends):
        s, r = sends[n], reads.get(n)
        if not r:
            G.append('    dispatch %d, %s, sent %s, the restore %s: NOT READ AT THIS PAGE' % (n, s['item'], s['at'], s['restore']))
            continue
        keep, chunks = run_lines(r['run'])
        ran = [w for w in ('one', 'two', 'whole') if any(l.startswith('part %s' % w) for l in (af(r['run'], 'build_times.txt') or '').split(NL))]
        end = re.search(r'job (\[\d+/\d+\])', (r.get('ended_stopped') or [''])[0])
        G.append('    dispatch %d, %s, run %d, sent %s, the restore %s, the workflow at %s: %s ; build exit %s ; the job it reached %s ; LOW %s MB ; build %s min, run %s min ; '
                 'stops %d, restarts %d ; parts: %s%s' % (
                     n, s['item'], r['run'], s['at'], s['restore'], (r.get('workflow_sha') or '')[:8], r['verdict'], r['build_exit'],
                     end.group(1) if end else ('the whole target, exit 0' if r['verdict'] == 'KERNEL' else '-'), r.get('runner_low_mb'), r.get('build_min'),
                     r.get('run_min'), r.get('stops', 0), r.get('restarts_n', 0),
                     ('the parts run: %s' % ', '.join(ran) or 'NONE') + (' (part one in %d chunks of 4)' % chunks if chunks else ''),
                     '' if r['verdict'] != 'KERNEL' else ' ; axioms file %s lines' % r.get('axioms_file_lines')))
        G += ['      ' + l for l in keep]
    G += ['  THE WORKFLOW`S DIFFERENCE FROM b969d759 at %s: %s ; no line of the comment before it rewritten: %s ; the lines its comment gained, whole:' % (
        tip[:8], ' ; '.join('%s +%s -%s' % (p, a, b) for a, b, p in ns) or 'NONE', 'YES' if kept else 'NO')]
    G += ['    ' + x for x in blocks]
    G += ['  THE LIST OF FILES DIFFERING BEFORE THE MERGE (data/b810_files_differ.txt): %s' % (
        (' | '.join(l[3:].strip() for l in differ.split(NL) if l.startswith(('## THE COUNT', '## THE VERDICT'))) or 'NO COUNT OR VERDICT LINE')
        if differ else 'NOT READ: no merge reached, by the merge`s cause below')]   # ### mended b810: the bank`s foot is its COUNT and VERDICT lines
    G += ['    ' + l.strip() for l in differ.split(NL) if re.match(r'^  [AMDR] ', l)]
    G += ['  THE MERGE ((4)(f)): ' + merge_line,
          '  THE COMPARISON OF (5) (data/b810_print_comparison.txt, beside run %d): %s' % (CMP_RUN, cmp_foot.replace('### ### ', '') if cmp_foot != 'ABSENT'
                                                                                            else 'NOT RUN: no run from source completed'),
          '    the names that differ: %s' % (', '.join(cmp_names) or 'NONE'),
          '  THE SENTENCE OF (6)(%s): "%s"' % (key, S6.get(key, 'NOT READ')),
          '  THE LEDGER LINES OF (7): ' + C.foot('b810_ledgers.txt').replace('### ### ', ''),
          '    read back: ' + C.foot('b810_ledgers_readback.txt').replace('### ### ', ''),
          '    no registry row, no source row and no line of a paper written ((7))',
          '  THE CORRIGENDUM LINES (ev), (ew), (ex): ENTERED, as (1) above',
          '  THE ENTRIES OF [W], [W1] TO [W3]: BANKED at data/b810_author_words.txt by tools/standing/append.py at 06:20:30Z, before any clause resting on one ; none struck',
          '  THE LEADS OF [T](3):']
    G += ['    %s %s: %s' % l for l in LEADS]
    G += ['  THE LIST OF (3)(d): data/b810_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    chain = ('KEPT at :65481, :66206 and :67393 (events (12), (19), (29)) ; NOT KEPT at :64668 (events (4), defect (a)) and at :68155, where the seat`s '
             'progress note was written in its memory folder outside the relay before the chain read (events (31), defect (j))')
    hk = [l.split(' | ')[1].strip() for l in lines_of('b810_hook_refusals.txt') if l.count(' | ') >= 2]
    num = {1: 'ONE', 2: 'TWO', 3: 'THREE', 4: 'FOUR'}
    hook_kinds = ', '.join('%s %s' % (num.get(hk.count(k), str(hk.count(k))), k) for k in sorted(set(hk), key=hk.index)) + \
        ' (the hook`s bank, %d rows, by kind)' % len(hk)   # ### mended b810: counted from the bank, not written ahead
    repairs = ('USED: the reader`s route command after a refused push (864b1777, defect (f)) ; the dispatch tool`s commit check mended for one commit a trial '
               '(81ca399a) and its hour read from the table set again (29e8b77d) ; the ledger tool mended after its dry (4230eed5) ; the workflow`s order file written '
               'with LF before its commit (events (27)) ; this close tool mended forward %d time(s) after its first commit ; no pushed commit rewritten' % mends)
    papers = ('USED: the two ledger lines in one papers commit, its step row committed before the push, pushed and read back (%s)' % ', '.join(caps_pp)
              if caps_pp else 'NOT USED to this page: no papers commit')
    dd = dict(merge_b=', then to main by the standing route' if merged else ' ; main not moved', chain=chain, repairs=repairs, papers=papers, hook_kinds=hook_kinds,
              cmp_part='the comparison of (5)' if cmp_foot != 'ABSENT' else 'no comparison (no run from source completed)')
    G += ['  %-14s %-62s %s' % (a, b, c % dd if '%(' in c else c) for a, b, c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED']
    root_d = ('NOT USED: the root answered at %s ; read at (14)' % rw['end']) if rw and rw['end'] and rans else 'USED: the root not answered at this page'
    late = ('USED: %s returned after the close`s hour, read and printed, nothing merged on it' % ', '.join('dispatch %d' % n for n in sorted(sends)
                                                                                                         if n in reads and reads[n]['at'] > CLOSE_BY)
            if any(n in reads and reads[n]['at'] > CLOSE_BY for n in sends) else
            ('USED: %s not read at this page' % ', '.join('dispatch %d' % n for n in unread)) if unread else 'NOT USED: every dispatch read before the close`s hour')
    hour_b = ('USED: no run sent at or after %s ; the close begun at %s' % (CLOSE_BY, begun) if begun >= CLOSE_BY else
              'NOT REACHED: the close begun at %s, before %s ; no run sent after the close began' % (begun, CLOSE_BY))
    route_more = ('USED: another runner not taken ((6)(c)), carried to the root' if not done else 'NOT USED: the one file sufficed')
    pcap = ('USED: the papers` push capture read masked before its stage' if caps_pp else 'NOT USED: no papers capture to this page')
    G += ['  %-58s -> %-50s %s' % (a, b, c % dict(root=root_d, hour_b=hour_b, late=late, route_more=route_more, pcap=pcap) if '%(' in c else c) for a, b, c in DEFAULTS]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  SIDE-explicit-formula: remote main %s, %s %s (%s) ; the act`s commits %d ; under a remote head %d ; main local %s' % (
        (krm or 'UNREAD')[:8], BRANCH, (krb or 'UNREAD')[:8], khow, len(krows), sum(1 for _c, s in krows if s != 'NOT AT THE REMOTE'), main_local[:8]))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes no file at this act)' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b810_events.txt and the rows after the root) ; defects %d (data/b810_defects.txt and the rows after the root), lettered %s' % (
              len(ev), len(df), ', '.join(df) or 'none'),
          '  the hook`s own bank: %s, its rows %d ; committed once at relay 56d96f99 and pushed (defects (h), (i)), not staged again ; its line names a path under the '
          'relay`s folder' % (HOOK_BANK, len([l for l in lines_of('b810_hook_refusals.txt') if l.strip()])),
          '  the seat`s misses: data/b810_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) DOES NOT HOLD -- 0 of the six of b766`s stops building or ready at run 49164959202`s stop (data/b810_source_build.txt) ; a test',
          '  (N2) %s -- runs from source read %d of the cap 4, completed %s ; a test' % (
              'HOLDS' if done and all(r[1] == 'MET' for r in reqs) else 'DOES NOT HOLD', len(src_n), ', '.join('dispatch %d' % n for n in done) or 'NONE'),
          '  (N3) %s -- %s%s ; a test' % (
              ('HOLDS IN THE SAME NAMES AND THE SAME AXIOMS AT EVERY NAME' if 'AGREE ON EVERY NAME' in cmp_foot else 'DOES NOT HOLD') if cmp_foot != 'ABSENT' else 'NOT TESTED',
              cmp_foot.replace('### ### ', '') if cmp_foot != 'ABSENT' else 'no run from source completed, no axioms file to set beside run %d`s' % CMP_RUN,
              ''.join(' ; its figure: ' + l.strip()[len('(N3)`s figure: '):] for l in (C.rd('b810_print_comparison.txt').split(NL) if cmp_foot != 'ABSENT' else [])
                      if l.strip().startswith('(N3)`s figure: '))),   # ### mended b810: (N3) names 2640, the entries read 2646, printed beside the verdict
          '  (N4) %s -- the control %s ; the workflow`s difference from b969d759 at %s: %s ; a test' % (
              ('HOLDS' if ctl_kernel and [p for _a, _b, p in ns] == [WORKFLOW] and any(r[0].startswith('(vii)') and r[1] == 'MET' for r in reqs) else 'DOES NOT HOLD')
              if ctl_n else 'NOT TESTED',
              ('run %d %s' % (reads[ctl_n[-1]]['run'], reads[ctl_n[-1]]['verdict'])) if ctl_n else 'NOT SENT', tip[:8], ', '.join(p for _a, _b, p in ns) or 'NONE'),
          '  (N5) %s -- questions put to the author but the root`s %d ; commits not at their remote: %s ; the kernel`s commits not under a remote head: %s ; the '
          'remote heads %s ; the scans: %s ; a host`s path in the hook`s bank committed at 56d96f99 (defect (i)) ; a test' % (
              'DOES NOT HOLD', nq,   # ### mended b810: defect (i), a host`s path in a committed bank, is a breach of (N5) itself
              ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', ', '.join('%s %s' % x for x in bad_k) or 'NONE', 'EQUAL' if rh_ok else 'READ BELOW', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  To the next act of a build that cuts a tag: %s' % ('the tag is cut on a run from source by this act`s route, dispatch %d`s ((6)(%s))' % (done[0], key)
                                                            if done else 'no run from source completed here ; the tags rest on restored builds as before'),
          '  To the navigator`s seat: %s ; the seat`s misses (data/b810_misses.txt) ; whether the deposited edition of A Place to Stand states the conjunction`s '
          'count as the claim ; %s' % ('the names (5) names: ' + ', '.join(cmp_names) if cmp_names else 'no name (5) names',
                                       'whether a papers act should say in the pins of the papers that cite SIDE-explicit-formula that the build at v0.60 was made '
                                       'from source in this act`s run, and at which editions' if done else 'no pin to change, no run from source completed'),
          '  To each paper`s next edition: its waiting items ; for Which Structure Confines the Zeros? and the criterion paper, the family`s statement as a theorem',
          '  To the author`s word: %sthe title of Chapter 16 of A Place to Stand ; which papers and which kernels deposit, and when, each a decision of its own ([W3]) ; '
          'the marks on the read of "independent" ; the six matters of the deposit map' % ('another runner ((6)(c)) ; ' if not done else ''),
          '  To later Lean acts: what the explicit formula would read at a form that does not represent 1 ; a later computing act for the prediction b800 did not run ; '
          'the prints of W-ORD-PRINTS-TWELVE-KERNELS ; W-ORD-DETECTION-DUAL',
          '  To the next act that edits the relay`s tools: the citation route`s template ; the mask of the gate`s and the sweep`s form ; [U3] and the eight letters ; '
          'the reference comparison ; the scan`s line on the contribution statement ; the card`s ritual reader ; the keys tool`s foot ; the citation readers` four '
          'halts ; the order of the tag and the prints by name ; the reader of a wrapped entry of the axioms file made the prints reader`s own ; an unstage route in '
          'the one-call tool (defect (h))',
          '', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b810 CLOSED AS A RECORD CLOSE: THE OUTCOME (6)(%s) ; DISPATCHES %d (FROM SOURCE %d, COMPLETED %d ; THE CONTROL %s) ; [T](1) MET %d OF 8 ; THE MERGE %s ; '
          'THE COMPARISON %s ; NO TAG CUT, NONE MOVED ; THE LEDGER LINES 2 ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE ROOT`S WAIT APART.**'
          % (key, len(sends), len([n for n in sends if sends[n]['item'] == 'source']), len(done),
             ('%s' % reads[ctl_n[-1]]['verdict']) if ctl_n else 'NOT SENT', sum(1 for r in reqs if r[1] == 'MET'),
             ('MADE AT %s' % krm[:8]) if merged else 'NOT MADE', ('AGREE ON EVERY NAME' if 'AGREE ON EVERY NAME' in cmp_foot else 'DIFFER' if cmp_foot != 'ABSENT' else 'NOT RUN'),
             nq, run_h, CEIL_H)]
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
