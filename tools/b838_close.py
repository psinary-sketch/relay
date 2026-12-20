# -*- coding: utf-8 -*-
"""tools/b838_close.py -- b838, (R448)(2) and (10): THE RECORD CLOSE'S PAGE, data/b838_closing.txt, THE COUNT OF (10).
b837's close (tools/b837_close.py) is b790's close module read with b837's papers, keys, gates and entries; none of these stands at this
act ((15): no paper, key, gate or entry), so the close is written in its place in b837's page's order, each disposition of (10) read
from this act's committed banks and none typed where a bank holds it: the build's calls from data/b838_zeta23_build.txt, the seat's
lines of (5)(c) from its seat events, the axioms from data/b838_zeta23_axioms.txt, the ledger line from data/b838_ledgerlines.txt, the
root's answer from data/b838_author_answers.txt, the remote heads from data/b838_remote_heads.txt, the hours from the step bank and
data/b838_price.txt, the twenty papers inside from the gated clone's tree at its HEAD (read, not written). Committed before any run.

  python -X utf8 -I -u tools/b838_close.py dry|write     write: data/b838_closing.txt, mode x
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
import b838_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OPENING = '2026-12-19T23:32:06Z'
CEILING_END = '2026-12-20T05:19:30Z'
CLOSE_BY = '2026-12-20T04:07:30Z'
AXIOMS_BY = '2026-12-20T03:32:06Z'
GATED_AT = '494fbfdc'


def rd(n):
    return io.open(os.path.join(D, n), encoding='utf-8').read()


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.returncode, r.stdout


def ts(s):
    return time.mktime(time.strptime(s, '%Y-%m-%dT%H:%M:%SZ'))


def calls():
    out = []
    for l in rd('b838_zeta23_build.txt').split(NL):
        if l.startswith('CALL | '):
            c = [x.strip() for x in l.split(' | ')]
            out.append(dict(at=c[1], module=c[2], secs=int(c[3].split()[0]), least=int(c[5].split()[2]), floor=int(c[6].split()[1]),
                            outcome=c[7], start=int(c[9].split()[3])))
    return out


def gated_inside():
    rc, out = git(K.GATED_DIR, 'ls-tree', '-l', 'HEAD')
    rows = []
    for l in out.decode('utf-8').split(NL):
        p = l.split(None, 4)
        if len(p) == 5 and p[1] == 'blob' and p[4].lower().endswith('.md') and re.search(r'_v\d+(_\d+)*\.md$', p[4]):   # a paper: its edition in its name (GATE.md and the maps are not papers)
            b = git(K.GATED_DIR, 'cat-file', 'blob', p[2])[1]
            rows.append((p[4], int(p[3]), hashlib.sha256(b).hexdigest()))
    head = git(K.GATED_DIR, 'rev-parse', 'HEAD')[1].decode().strip()
    return head, rows


def page():
    C = calls()
    built = [c for c in C if c['outcome'] == 'BUILT']
    stops = [c for c in C if c['outcome'] == 'STOPPED AT THE FLOOR']
    low = [c for c in built if c['floor'] == 1024]
    secs = sum(c['secs'] for c in C)
    ax = rd('b838_zeta23_axioms.txt')
    led = rd('b838_ledgerlines.txt')
    ans = rd('b838_author_answers.txt')
    heads = rd('b838_remote_heads.txt')
    steps = json.load(io.open(os.path.join(D, 'b838_steps.json'), encoding='utf-8'))['rows']
    defects = re.findall(r'^    \(([a-z])\) ', rd('b838_defects.txt'), re.M)
    events = re.findall(r'^    \((\d+)\) ', rd('b838_events.txt'), re.M)
    hf = [l for l in heads.split(NL) if l.startswith('### ### **THE REMOTE HEADS')]
    lf = [l for l in led.split(NL) if l.startswith('### ### **LEDGER LINES')]
    av = [l for l in ax.split(NL) if l.startswith('### THE AXIOMS OF')]
    chosen = re.findall(r'Your questions have been answered: .*?"=\s*"([^"]+)"', ans)
    gh, inside = gated_inside()
    now = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    run_h = (ts(now) - ts(OPENING)) / 3600.0
    L = ['b838 -- THE RECORD CLOSE OF (R448): THE SHORT BUILD ACT. THE CLOSURE OF Zeta23.FinalMult BUILT, 112 MODULES AT THIS ACT AND 131 OF 131 '
         'SINCE b628; THE READ OF THE AXIOMS STOPPED AT THE FLOOR, NOT READ; ONE LEDGER LINE; THE ROOT ANSWERED "%s".' % (chosen[-1] if chosen else 'NONE READ'),
         '',
         '## THE HOURS ((3))',
         '  the opening row %s ; this page composed %s ; hours run %.2f of the ceiling 5.79 (to %s) ; the axioms by %s and the close by %s by the '
         'price table (data/b838_price.txt) ; the waits of (5)(c) 46, each ended at its first reading (0.00 h waited) ; the root`s wait apart ; paused 0.00 h'
         % (OPENING, now, run_h, CEILING_END, AXIOMS_BY, CLOSE_BY),
         '  the axioms` read begun at 03:57:35Z, after the hour (3)(c) set for it, the closure not having been built by that hour (events (27)) ; the '
         'close begun with the ledger line at 04:02:41Z (the tool`s commit c37a8da8), before %s' % CLOSE_BY,
         '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH',
         '  b837`s leftovers: TAKEN, each: its step row 69 (6db4321a), its capture and scan appends (cac67809), their row (12ac3aa1), pushed and read '
         'back before any bank of this act (events (4))',
         '  b837`s driver: FOUND RUNNING AND STOPPED, process 18428, no call in hand, by its own process id at 23:21:31Z (events (3))',
         '  the driver`s code read against (4), (5) and [W18]: data/b838_driver_reading.txt, R1 to R9 at their clauses ; its two controls AS WANTED (events (13), (18))',
         '  the hook`s two controls: AS WANTED, 8 of 8 masked and a refused command read back word for word (data/b838_hook_mask_control.txt ; events (15))',
         '  the calls of the build: %d, in %d seconds ; each below with its module, seconds, least free memory and floor' % (len(C), secs),
         '  the stops: %d, each at the floor of 2,560 MB at a module`s first call ; at the lowered floor 0' % len(stops),
         '  the line of (5)(c): printed %d times, each naming its module, each wait ended at its first reading of 5,000 MB free or more (seat events)' % len(low),
         '  the question of (5)(c): NOT PUT, no wait reaching 30 minutes',
         '  the modules built: %d at this act (%d at 2,560 MB, %d at 1,024 MB) ; 131 of 131 since b628 (19 at b837) ; 135 of 135 in the closure' % (
             len(built), len(built) - len(low), len(low)),
         '  the outcome: THE CLOSURE BUILT, ITS AXIOMS NOT READ: no sentence of (7) names it; neither BUILT sentence given, each naming the axioms '
         'as read; the order stays open with the read of the axioms named (events (27), (28))',
         '  the axioms: %s ; the recorded run AUDIT.md :80 at 3635e748 [propext, Classical.choice, Quot.sound] ; the comparison name by name: NONE, '
         'no line printed (data/b838_zeta23_axioms.txt)' % (av[0][4:] if av else 'NO VERDICT LINE'),
         '  the ledger line: %s (PLACE-papers 2d2e1e34, read back at its remote)' % (lf[0] if lf else 'NO FOOT'),
         '  the corrigendum lines: (hl) to (ho), entered at data/b838_corrigendum.txt and corrigenda row (155), in no ledger of the papers',
         '  the entries of [W]: [W1], [W3], [W17], [W5], [W6] as delivered, [W18] typed at 23:36:17Z ; each banked before any clause resting on it '
         '(data/b838_author_words.txt) ; none struck',
         '  the root`s question of (14): put once at 04:15:22Z before this page, answered "%s" (data/b838_author_answers.txt ; data/b838_put_1.json)'
         % (chosen[-1] if chosen else 'NONE READ'),
         '',
         '## THE CLAUSES OF (2), EACH WITH ITS USE',
         '  (R396)(2)(a): USED, amendment row 1 (step 2) ; the remote heads in the post-push suite`s place (data/b838_remote_heads.txt) ; the mirror '
         'moves to the deposit act, the standing rule to mirror after the last push taking this exception',
         '  (R396)(2)(b) to (2)(h), (R397)(2)(l), (2)(m), (R399)(2)(r), (2)(s), (R400)(2)(v), (R401)(2)(w) to (2)(aa), (R402)(2)(ac): read as '
         'written at step zero; the record close`s words USED at this page; (2)(g) NOT USED, no refusal of the close',
         '  (R399)(2)(p): USED, the hold`s one form printed at step zero ; the restart flag read at every commit, none set',
         '  (R403)(2)(ae): NOT USED, no stop of the act ; (R403)(2)(af): USED, the parts step zero, the build, the axioms and the line, each '
         'committed, its step row written and pushed and read back',
         '  (R404)(2)(t): NOT USED, no delete ; (R405)(2)(ah): USED, step zero whole before the build`s opening call',
         '  (R448)(2)(ez): USED, the driver, the price tool, the ledger-lines tool, the remote-heads reader and this close, each under this act`s '
         'name and committed before its run ; (2)(fa): USED, the driver`s rules from (4), (5) and [W18], its reading banked and its two controls '
         'run before its opening call ; (2)(fb): USED, the bank pushed after each ten modules and each stop',
         '',
         '## (12) NOT TAKEN UP, AND LEFT, EACH CARRIED',
         '  NOT TAKEN UP: any paper, key, edition, gate or entry ; any record at Zenodo ; any kernel, tag or print of this programme`s own ; '
         'the outside project`s source, built as it stands at 3635e748 and not edited',
         '  FOR THE PAPERS ACT AFTER THIS ONE, under (R449): each thing (12) names, the two thirds worded by this act`s outcome: built here from '
         'source, the axioms of this build not printed',
         '  LEFT: to a later act under the author`s word, the one read of the axioms of Zeta23.thmB0_mult in this build, at a floor or on a machine '
         'the author names ; to the act that opens the records, by the author`s word alone ; to the navigator`s seat, (7)`s want of a sentence '
         'for a closure built with its axioms not read ; to the author`s word, each deposit ([W5])',
         '',
         '## THE LIST OF (3)(d): data/b838_writes_after_lock.txt, as banked at step zero',
         '',
         '## THE EXPECTATIONS',
         '  (N1) HOLDS: Zeta23.Taper.Norms built at its one attempt at 1,024 MB, least free 2186 MB, above 1,024 MB',
         '  (N2) DOES NOT HOLD: 45 modules after it were stopped at the floor of 2,560 MB',
         '  (N3) DOES NOT HOLD: the closure was built inside the ceiling, and the axioms of this build were not read',
         '  (N4) HOLDS IN PART: the act put no question but the root`s (that of (5)(c) never due) ; each commit read back equal at the one-call '
         'tool and each push at its remote ; no bank holds a folder of the host (each staged set scanned, 0) ; defects (d) to (h) are the seat`s',
         '',
         '## THE DEFECTS AND THE EVENTS',
         '  defects %s (data/b838_defects.txt) ; events %d, (1) to (%s) (data/b838_events.txt)' % (', '.join('(%s)' % d for d in defects), len(events),
                                                                                                    events[-1] if events else '0'),
         '',
         '## THE REMOTE HEADS',
         '  %s' % (hf[0] if hf else 'NO FOOT'),
         '',
         '## THE TWENTY PAPERS INSIDE THE GATED REPOSITORY, READ AND UNCHANGED BY THIS ACT (its HEAD %s; the act`s start %s)' % (gh[:8], GATED_AT),
         ] + ['  %s ; %d bytes ; sha256 %s' % r for r in inside] + [
         '  %d files read ; the HEAD %s the start' % (len(inside), 'EQUAL TO' if gh.startswith(GATED_AT) else 'NOT EQUAL TO'),
         '',
         '## EACH CALL OF THE BUILD (data/b838_zeta23_build.txt)',
         ] + ['  %s | %s | %d s | least free %d MB | floor %d MB | %s | free at start %d MB' % (c['at'], c['module'], c['secs'], c['least'], c['floor'],
                                                                                         c['outcome'], c['start']) for c in C] + [
         '',
         '### ### **THE RECORD CLOSE: BUILT %d OF 112 AT THIS ACT, 131 OF 131 SINCE b628 ; STOPS %d, AT THE LOWERED FLOOR 0 ; THE AXIOMS NOT READ ; '
         'LEDGER LINES 1 ; THE ROOT "%s" ; PAPERS INSIDE %d, UNCHANGED ; STEP ROWS %d.**' % (
             len(built), len(stops), chosen[-1] if chosen else 'NONE READ', len(inside), len(steps)),
         ]
    return NL.join(L) + NL, dict(built=len(built), stops=len(stops), inside=len(inside), gh=gh, chosen=chosen, heads=hf, led=lf, av=av)


def run(mode):
    text, f = page()
    ctl = [
        (f['built'] == 112, 'built 112 by the bank (read %d)' % f['built']),
        (f['stops'] == 46, 'stops 46 (read %d)' % f['stops']),
        (len(f['inside']) if False else f['inside'] == 20, 'twenty papers inside (read %d)' % f['inside']),
        (f['gh'].startswith(GATED_AT), 'the gated HEAD at the act`s start %s' % GATED_AT),
        (bool(f['chosen']), 'the root`s answer read from the answers bank'),
        (bool(f['heads']) and 'EACH REMOTE AT THE COMMITS WANTED' in f['heads'][0], 'the remote heads` foot: each remote at the commits wanted'),
        (bool(f['led']) and 'READ BACK EQUAL' in f['led'][0], 'the ledger line`s foot: read back EQUAL'),
        (bool(f['av']) and 'NOT READ' in f['av'][0], 'the axioms` verdict line read: NOT READ'),
        (HM.count(text) == 0 and os.path.expanduser('~').replace('\\', '/').lower() not in text.replace('\\', '/').lower(), 'no host form in the page'),
        (HM.count(os.path.join(HM.paths()[0], 'x')) > 0, 'PLANTED: the mask counts the papers` repository`s path (the check can fire)'),
    ]
    print(text if mode != 'write' else text[:1500])
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    if not all(ok for ok, _w in ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode == 'write':
        with io.open(os.path.join(D, 'b838_closing.txt'), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
        print('WRITTEN data/b838_closing.txt (%d lines)' % text.count(NL))
    return 0


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
