# -*- coding: utf-8 -*-
"""b874_source_build.py -- SET AT b874 STEP ZERO FOR (R484)(5)(c), (d): the `source` mode reads the run of (5)(c) at push-b874-line, the
item `run`, the restore off and the save off, against KERNEL, exit 0, COMPLETED UNDER THE HOLD with no stop after it, no sorry, the built ref
equal, nothing restored and no save made, b873's run from source 53186145517 at e3c0ed39 beside it (set at b874 component 5 before its
first run; the carried copy held b872's run 53085742108 at 244b880b, the carry's shift). The text below is as carried.
AT b874 (R484)(5)(c) AND (5)(e):THE READ OF THE ACT'S RUN FROM SOURCE AT MAIN THAT SAVES, b832'S RUN BESIDE IT,
AND THE RESTORED READ APPENDED (set at b874 component 3, before its run):
  python -X utf8 -u tools/b874_source_build.py source dry|write <run>               data/b874_source_build.txt (x)
  python -X utf8 -u tools/b874_source_build.py restored dry|write <run> <source run>  the restored read appended to it
The text below is b810's as carried ((R484)(2)(ir)); its modes read b810's runs and are not run at b874.

b810: (R420)(3)(e) AND (4)(b): THE READ OF THE STOPPED RUN 49164959202 AND OF b767'S COMPLETED RUN FROM SOURCE BESIDE
IT, NO DISPATCH; THE ROUTE STATED BEFORE ITS TRIAL.

Carried from tools/b767_source_build.py by (R484)(2)(bt) ("from b767 ... its reader of a run's artifact (tools/b767_source_build.py),
carried under this act's name with what the seat mends in it for a kernel of this size"): its readers of the build log's job lines, the
memory log, the kernel's import graph by predicate through `git cat-file --batch` (no line of a kernel file printed), the frontier within the
closure of the run's own target, and its planted control, carried whole; the runs set to (3)(e)'s. THE MENDS: (a) the stopped run's job
lines are read from out/build_part_one.log, where it stopped (its out/build.log holds the line NOT RUN alone), and each run's two parts are
read apart; (b) the target is each run's own dispatch row's (b807's dispatch 4 in data/b807_dispatch_rows.json, b767's dispatch 17 in
data/b767_dispatch_rows.json), and part one's modules are read from the artifact's out/part_one_modules.txt beside it; (c) b767's route's
premise (no module outside SIDEExplicitFormula/Window/ reaching a Window module) is read at the commit built, not assumed; (d) (N1): the
six modules of b766's stops are read from data/b767_source_build.txt :18 by a needle whose yield is printed, and each is placed: building or
ready at this stop, built before it, or outside the run's closure; (e) the descent of free memory in the minutes before the stop; (f) what
grew between the two commits: the kernel's modules, the closure of each run's target and lake's job count.

Reads as text and nothing else (no file of a run is run, imported or written) the downloaded artifacts:
  49164959202 (b807's dispatch 4, the prints at 210abede, the commit of v0.59, the restore off): STOPPED UNDER THE HOLD in part one
  45236921224 (b767's dispatch 17, the closing build at 89fd5b54 by route (i), the restore off): exit 0, KERNEL
THE ROUTE ((R484)(4)(b)): the seat's statement, in ROUTE below, written after the read and before the trial, committed before its write;
`write` banks the read with the route PENDING where ROUTE is empty (step zero), and again whole with it (Component 1).

  python -X utf8 -I -u tools/b874_source_build.py dry      the read and the controls printed; nothing written
  python -X utf8 -I -u tools/b874_source_build.py write    data/b874_source_build.txt (whole, by a scratch name moved over it)
Refuses where this file differs from its blob at the relay's HEAD (committed before its run, N2). Written by the Write tool.
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NL = chr(10)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SELF = 'tools/b874_source_build.py'
BANK = 'data/b874_source_build.txt'
EF = 'D:/SIDE-explicit-formula'
HOLD = 2560
V060 = 'b969d759'          # ### (R484)(4)(c): the commit of v0.60, the trial's ref
STOPPED = 49164959202
DONE = 45236921224
RUNSET = ((STOPPED, 'D:/b807-runs', '210abede', 'data/b807_dispatch_rows.json',
           'b807`s dispatch 4, the prints at 210abede (v0.59), the restore off'),
          (DONE, 'D:/b767-runs', '89fd5b54', 'data/b767_dispatch_rows.json',
           'b767`s dispatch 17, the closing build at 89fd5b54 by route (i), the restore off'))
B767 = 'data/b767_source_build.txt'
B767_LINE = 18             # ### the frontier line of run 45047352154 (b766's dispatch 15); :28 the same for its repeat
PREFIXES = ('SIDEExplicitFormula', 'Zeta23', 'Lc', 'Hadamard', 'FunctionsOfOneComplexVariable')
SRC = (('SIDEExplicitFormula/', ''), ('Zeta23/', ''), ('Vendored/Bulka/', 'Vendored/Bulka/'))   # ### lakefile.toml, carried from b767
WINDOW = 'SIDEExplicitFormula.Window.'
SEF = 'SIDEExplicitFormula.'
ROUTE = (   # ### (R484)(4)(b): set at Component 1 (07:07Z), after the read of step zero (06:55:20Z), committed before the write that banks it
    'THE ROUTE CHOSEN, [T](2)(ii): THE PART RUN AGAIN AFTER A STOP, WITHIN ONE RUN, THE RESTORE OFF. The workflow keeps b767`s two parts (part one',
    'the target`s modules outside SIDEExplicitFormula/Window/ by name, part two the target as now), under the same hold of 2,560 MB and the same',
    'memory logger beside every build command; where the logger stops lake inside a part, that part`s command is run again in the same build',
    'directory once the logger`s next sample reads free memory at or above the hold and no lake or lean process stands, until it exits with no',
    'stop or the run`s restarts reach RESTART_CAP, 6; each attempt`s log is kept under its own name, each restart is a line RESTART of the memory',
    'log and of the build`s times, a stop at the cap a line END STOPPED, and the last pass, lake build of the whole target, exiting 0 with no stop',
    'writes the line COMPLETED UNDER THE HOLD, which the four tests of a completed build read with no STOP line after it; a lock file lake leaves',
    'under the build directory when it is stopped is removed before the restart and the removal printed. With the restore on, one part and no',
    'restart, as before. The workflow`s file alone changes, on push-b874-source cut from b969d759 ((R484)(4)(c), (d)).',
    'ITS PREMISE: (a) a second attempt has fewer modules ready at once, since those the stopped attempt finished are not built again (at b807`s',
    'stop 226 modules of part one`s closure of 527 were built and 10 stood ready, above); (b) a module stopped while compiling leaves nothing',
    'lake takes for built. THE CONTROL OF THE PREMISE: [T](1)(iv), the last pass of all lake`s build of the whole target, exit 0, with no STOP',
    'line after its start, and the axioms step after it, which imports every module of the target; and (5), the axioms file set beside the',
    'restored run`s 2,640 names.',
    'WHY: the read shows b767`s cut by name no longer parting the kernel: four of part one`s modules reach the Window folder at 210abede and',
    'part one built 34 Window modules before the stop, so route (i) needs a new cut, made again as the kernel grows; route (ii) needs no list',
    'of heavy modules. b807`s stop fell with ten modules ready, KFast among them (416 s at b767`s completed run) beside C2Field.M232 and lighter',
    'modules, free memory falling from 4,545 to 2,519 MB in the last minute: a load of several modules at once, which a second attempt meets',
    'with fewer beside it.',
    'NOT CHOSEN: (i) more parts by name, the cut of b767 failing at 210abede and to be made again as the kernel grows; (iii) fewer jobs at',
    'once: lake at the pin (v4.34.0-rc1) is not on this host and nothing is fetched from the web, so its help and source are not read and no',
    'line rests on a job limit; (iv) another runner: not taken at this act ((11), (15)), carried to the root where no route completes.',
    'THE RISK, named: a part whose heaviest modules stand ready together at every attempt stops each time and reaches the cap, ending stopped;',
    'each attempt`s highest job and low say which, and (6)(c) is then the outcome. THE PRICE: a completed run from source took 113.1 and 116.8',
    'min of build at b767 and 125.4 at b768 with 442 modules or fewer; at v0.60, with 542, more, each restart`s wait beside it (misses (1)).')


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def _git(repo, *a, **kw):
    return subprocess.run(['git', '-C', repo] + list(a), capture_output=True, **kw)


def committed():
    here = open(os.path.join(ROOT, *SELF.split('/')), 'rb').read().replace(b'\r', b'')
    r = _git(ROOT, 'show', 'HEAD:' + SELF)
    if r.returncode != 0 or r.stdout.replace(b'\r', b'') != here:
        sys.exit('### %s DIFFERS FROM ITS BLOB AT THE RELAY`S HEAD, OR IS NOT COMMITTED -- NOTHING RUN' % SELF)
    return _git(ROOT, 'rev-parse', '--short=8', 'HEAD').stdout.decode().strip(), hashlib.sha256(here).hexdigest()


def art(run, runs):
    return '%s/ef-%d/build-module-%d' % (runs, run, run)


def text(run, runs, name):
    p = os.path.join(art(run, runs), name)
    if not os.path.exists(p):
        return None
    return open(p, 'rb').read().decode('utf-8', 'replace').replace('\r', '')


def secs(s):
    s = s.strip()
    m = re.fullmatch(r'([\d.]+)ms', s)
    if m:
        return float(m.group(1)) / 1000
    m = re.fullmatch(r'([\d.]+)s', s)
    if m:
        return float(m.group(1))
    m = re.fullmatch(r'(?:(\d+)m)?\s*(?:([\d.]+)s)?', s)
    if m and (m.group(1) or m.group(2)):
        return float(m.group(1) or 0) * 60 + float(m.group(2) or 0)
    return None


JOB = re.compile(r'^\S+ \[(\d+)/(\d+)\] (Built|Replayed|Building|Ran|Fetched|Compiled|Configured)\s+(\S+)(?:\s+\(([^)]*)\))?\s*$')


def read_log(t):
    """a build log's job lines: [(n, N, verb, module, seconds)] (b767's reader, carried)."""
    out = []
    for l in (t or '').split(NL):
        m = JOB.match(l)
        if m:
            out.append((int(m.group(1)), int(m.group(2)), m.group(3), m.group(4), secs(m.group(5)) if m.group(5) else None))
    return out


def read_mem(t):
    t = t or ''
    samples = [(m.group(1), int(m.group(2))) for m in re.finditer(r'^(\S+Z) avail_mb=(\d+)\s*$', t, re.M)]
    stop = [l for l in t.split(NL) if l.startswith('STOP ')]
    marks = [l for l in t.split(NL) if l.startswith('PART ')]
    return samples, stop, marks


def graph(commit):
    """the kernel's modules at commit: {module: [kernel imports]}, by each file's import lines read by predicate (none printed)."""
    r = _git(EF, 'ls-tree', '-r', '--name-only', commit)
    paths = [p for p in r.stdout.decode('utf-8', 'replace').split() if p.endswith('.lean')]
    mods = {}
    for p in paths:
        for pre, strip in SRC:
            if p.startswith(pre):
                name = p[len(strip):-5].replace('/', '.')
                if name.split('.')[0] in PREFIXES:
                    mods[name] = p
    req = ''.join('%s:%s%s' % (commit, mods[m], NL) for m in sorted(mods)).encode('utf-8')
    r = subprocess.run(['git', '-C', EF, 'cat-file', '--batch'], input=req, capture_output=True)
    data, i, imports = r.stdout, 0, {}
    for m in sorted(mods):
        j = data.index(b'\n', i)
        head = data[i:j].split()
        size = int(head[2])
        body = data[j + 1:j + 1 + size].decode('utf-8', 'replace').replace('\r', '')
        i = j + 1 + size + 1
        imps = []
        for l in body.split(NL):
            mm = re.match(r'^(?:public\s+|private\s+)?(?:meta\s+)?import\s+(?:all\s+)?(.*)$', l)
            if mm:
                for tok in mm.group(1).split('--')[0].split():
                    if tok.split('.')[0] in PREFIXES:
                        imps.append(tok)
        imports[m] = imps
    return imports


def frontier(imports, built):
    return sorted(m for m, imps in imports.items() if m not in built and all(x in built for x in imps))


def reach(imports, roots):
    seen, todo = set(), list(roots)
    while todo:
        m = todo.pop()
        if m in seen or m not in imports:
            continue
        seen.add(m)
        todo.extend(imports[m])
    return seen


def target_of(rows_path, run, commit):
    with open(os.path.join(ROOT, *rows_path.split('/')), encoding='utf-8') as f:
        R = json.load(f)
    reads = [r for r in R if r.get('kind') == 'read' and str(r.get('run')) == str(run)]
    n = reads[0].get('n') if reads else None
    ds = [r for r in R if r.get('kind') == 'dispatch' and r.get('n') == n and str(r.get('sha', '')).startswith(commit)]
    return (ds[0].get('target') or '').split() if ds else [], n


def short(m):
    return m.replace(SEF, '')


def six_of_b767():
    """(N1): the six modules outside the Window folder at b766's stops, from data/b767_source_build.txt :18; the needle's yield printed."""
    L = open(os.path.join(ROOT, *B767.split('/')), encoding='utf-8').read().split(NL)
    l = L[B767_LINE - 1]
    m = re.search(r'outside it \((\d+)\) (.*)$', l)
    if not m:
        return [], 0, l[:120]
    names = [SEF + x.strip() for x in m.group(2).split(',') if x.strip()]
    return names, int(m.group(1)), l[:120]


def run_read():
    rows, ctl = {}, []
    graphs = {}
    for run, runs, commit, rows_path, role in RUNSET:
        if commit not in graphs:
            graphs[commit] = graph(commit)
        imports = graphs[commit]
        ref = (text(run, runs, 'ref.txt') or '').split()
        ex = (text(run, runs, 'build_exit.txt') or '').strip()
        ex1 = (text(run, runs, 'build_part_one_exit.txt') or '').strip()
        bt = text(run, runs, 'build_times.txt') or ''
        ck = text(run, runs, 'cache_kernel.txt') or ''
        log1 = read_log(text(run, runs, 'build_part_one.log'))
        log2 = read_log(text(run, runs, 'build.log'))
        samples, stop, marks = read_mem(text(run, runs, 'mem.log'))
        low = min(samples, key=lambda s: s[1]) if samples else None
        built = set(m for _n, _N, v, m, _s in log1 + log2 if v in ('Built', 'Replayed', 'Compiled'))
        kb = [(m, s) for _n, _N, v, m, s in log1 + log2 if v == 'Built' and m.split('.')[0] in PREFIXES]
        kern_named = sorted(set(m for _n, _N, _v, m, _s in log1 + log2 if m.split('.')[0] in PREFIXES))
        unresolved = [m for m in kern_named if m not in imports]
        tg, n = target_of(rows_path, run, commit)
        p1 = [x for x in (text(run, runs, 'part_one_modules.txt') or '').split() if x]
        tclos = reach(imports, tg)
        p1clos = reach(imports, p1)
        fr = frontier(dict((m, imports[m]) for m in p1clos), built) if run == STOPPED else []
        win_in_p1 = sorted(m for m in p1clos if m.startswith(WINDOW))
        win_built_p1 = [(m, s) for _n, _N, v, m, s in log1 if v == 'Built' and m.startswith(WINDOW)]
        out_reach = sorted(m for m in p1 if any(x.startswith(WINDOW) for x in reach(imports, imports.get(m, []))))
        t1 = [s for s in samples]
        descent = []
        if run == STOPPED and samples:
            t_end = time.mktime(time.strptime(samples[-1][0], '%Y-%m-%dT%H:%M:%SZ'))
            for k in (600, 300, 120, 60):
                w = [v for ts, v in samples if t_end - time.mktime(time.strptime(ts, '%Y-%m-%dT%H:%M:%SZ')) <= k]
                descent.append((k, min(w) if w else None, max(w) if w else None, len(w)))
        rows[run] = dict(role=role, runs=runs, commit=commit, ref=ref, ex=ex, ex1=ex1, bt=bt, ck=ck, log1=log1, log2=log2, samples=t1, stop=stop,
                         marks=marks, low=low, built=built, kb=kb, unresolved=unresolved, kern_named=kern_named, tg=tg, n=n, p1=p1,
                         tclos=tclos, p1clos=p1clos, fr=fr, win_in_p1=win_in_p1, win_built_p1=win_built_p1, out_reach=out_reach,
                         descent=descent, mods=len(imports))
        ctl.append(('run %d: the commit built is %s, its dispatch row`s (n %s)' % (run, commit, n), ref[0][:8] if ref else 'none',
                    bool(ref) and ref[0].startswith(commit)))
        ctl.append(('run %d: its target read from its own dispatch row, each module a module of the kernel at %s' % (run, commit),
                    'modules %d, not of the kernel %d' % (len(tg), len([m for m in tg if m not in imports])), bool(tg) and all(m in imports for m in tg)))
        ctl.append(('run %d: part one`s modules (out/part_one_modules.txt) are the target`s modules outside the Window folder, in order' % run,
                    'part one %d ; the target outside the folder %d' % (len(p1), len([m for m in tg if not m.startswith(WINDOW)])),
                    p1 == [m for m in tg if not m.startswith(WINDOW)]))
        ctl.append(('run %d: each kernel module its logs name resolves to a file at %s, and lies in the closure of its target' % (run, commit),
                    'named %d, unresolved %d, outside the closure %d' % (len(kern_named), len(unresolved), len([m for m in kern_named if m not in tclos])),
                    not unresolved and all(m in tclos for m in kern_named)))
        if run == STOPPED:
            ctl.append(('run %d: the memory log carries a STOP line beneath the hold %d, part one`s exit not 0, part two not run' % (run, HOLD),
                        '%s ; part one exit %s ; the build log %s' % (stop[0] if stop else 'no STOP', ex1 or 'none', 'NOT RUN' if not log2 else 'has job lines'),
                        bool(stop) and 'beneath the hold %d' % HOLD in stop[0] and ex1 not in ('', '0') and not log2))
        else:
            ctl.append(('run %d: exit 0, part one exit 0, no STOP line, the cache`s record from source' % run,
                        'exit %s ; part one %s ; STOP %d ; %s' % (ex, ex1, len(stop), 'files before the build 0' if 'files under .lake/build before the build: 0' in ck else 'NOT FROM SOURCE'),
                        ex == '0' and ex1 == '0' and not stop and 'files under .lake/build before the build: 0' in ck and 'restored key: none' in ck))
    r = rows[STOPPED]
    imports = graphs[r['commit']]
    p1c = dict((m, imports[m]) for m in r['p1clos'])
    if r['fr']:
        f0 = r['fr'][0]
        planted = frontier(p1c, r['built'] | {f0})
        gained = sorted(set(planted) - set(r['fr']))
        ctl.append(('PLANTED: %s taken as built in run %d`s set: it leaves the frontier, and the frontier gains only modules importing it' % (short(f0), STOPPED),
                    'in it %s ; gained %s' % (f0 in planted, ', '.join(short(x) for x in gained) or 'none'),
                    f0 not in planted and all(f0 in imports[g] for g in gained)))
    else:
        ctl.append(('PLANTED: the frontier is not empty', 'empty', False))
    six, n6, head6 = six_of_b767()
    ctl.append(('(N1)`s NEEDLE: the six of b766`s stops read from %s :%d (the yield printed)' % (B767, B767_LINE),
                'yield %d of the line`s count %d: %s' % (len(six), n6, ', '.join(short(x) for x in six)), len(six) == 6 and n6 == 6))
    return rows, ctl, graphs, six


def lines(rows, ctl, graphs, six, commit, sha):
    L = ['b874 -- THE BUILD FROM SOURCE: THE READ OF THE STOPPED RUN %d AND OF b767`S COMPLETED RUN %d BESIDE IT, (R484)(3)(e); THE ROUTE, (4)(b); '
         'no dispatch (%s)' % (STOPPED, DONE, utc()), '',
         '### the tool %s, sha256 %s, committed at relay %s before its run; the artifacts read as text under the data volume`s run folders of' % (SELF, sha[:16], commit),
         '### b807 and b767, nothing of them run; the kernel`s import graph at each commit built read by predicate through git cat-file, no line of a',
         '### kernel file printed; the hold %d MB (the workflow`s HOLD_MB, .github/workflows/build-module.yml :66 at %s)' % (HOLD, V060), '']
    for run, _runs, c, _rp, role in RUNSET:
        r = rows[run]
        b0 = re.search(r'build start (\S+)', r['bt'])
        b1 = re.search(r'build end (\S+)', r['bt'])
        mins = None
        if b0 and b1:
            mins = (time.mktime(time.strptime(b1.group(1), '%Y-%m-%dT%H:%M:%SZ')) - time.mktime(time.strptime(b0.group(1), '%Y-%m-%dT%H:%M:%SZ'))) / 60
        top1 = max((n for n, _N, _v, _m, _s in r['log1']), default=0)
        tot1 = max((N for _n, N, _v, _m, _s in r['log1']), default=0)
        top2 = max((n for n, _N, _v, _m, _s in r['log2']), default=0)
        tot2 = max((N for _n, N, _v, _m, _s in r['log2']), default=0)
        heavy = sorted(((s or 0, m) for m, s in r['kb']), reverse=True)[:12]
        ksum = sum(s or 0 for _m, s in r['kb'])
        L += ['## RUN %d -- %s' % (run, role),
              '  built %s at %s ; the exit file %s, part one`s %s ; %s ; the build %s min' % (
                  r['ref'][0][:8] if r['ref'] else 'none', r['ref'][-1] if len(r['ref']) > 1 else 'none', r['ex'] or 'none', r['ex1'] or 'none',
                  ' | '.join(x for x in r['bt'].split(NL) if x), '%.1f' % mins if mins is not None else '-'),
              '  THE CACHE`S RECORD: %s' % ' | '.join(x for x in r['ck'].split(NL) if x),
              '  THE MEMORY LOG: %d samples, the first %s MB at %s ; THE LOW %s MB at %s ; %s ; marks %s' % (
                  len(r['samples']), r['samples'][0][1] if r['samples'] else '-', r['samples'][0][0] if r['samples'] else '-',
                  r['low'][1] if r['low'] else '-', r['low'][0] if r['low'] else '-', r['stop'][0] if r['stop'] else 'no STOP line',
                  ' | '.join(r['marks']) or 'none'),
              '  THE BUILD LOGS: part one the highest job %d of %d ; part two %s ; modules built or replayed %d ; kernel modules named %d ; '
              'the seconds of the kernel`s modules built, summed %.0f s (%.1f min of compiling, run %s at once)' % (
                  top1, tot1, ('the highest job %d of %d' % (top2, tot2)) if r['log2'] else 'NOT RUN', len(r['built']), len(r['kern_named']), ksum, ksum / 60,
                  'several'),
              '  THE TARGET: %d modules (dispatch row %s), its closure %d of the kernel`s %d ; part one %d by name, its closure %d, the Window '
              'modules in it %d, built in part one %d' % (len(r['tg']), r['n'], len(r['tclos']), r['mods'], len(r['p1']), len(r['p1clos']),
                                                           len(r['win_in_p1']), len(r['win_built_p1'])),
              '  b767`S ROUTE`S PREMISE AT %s (no module of part one reaching a Window module by its imports): %s' % (
                  c, 'HOLDS' if not r['out_reach'] else 'DOES NOT HOLD, %d of part one`s modules reach the folder: %s' % (
                      len(r['out_reach']), ', '.join(short(x) for x in r['out_reach'][:12]) + (' ...' if len(r['out_reach']) > 12 else ''))),
              '  the heaviest kernel modules built, by their seconds: %s' % ', '.join('%s %.0fs' % (short(m), s) for s, m in heavy)]
        if run == STOPPED:
            win = [m for m in r['fr'] if m.startswith(WINDOW)]
            out = [m for m in r['fr'] if not m.startswith(WINDOW)]
            last = [x for x in r['log1'] if x[2] == 'Built'][-8:]
            L += ['  THE LAST JOBS BEFORE THE STOP: %s' % ' ; '.join('[%d/%d] %s %s' % (n, N, short(m), '%.0fs' % s if s is not None else '') for n, N, _v, m, s in last),
                  '  THE DESCENT OF FREE MEMORY before the last sample, by window: %s' % ' ; '.join(
                      'the last %d s: low %s, high %s, %d samples' % (k, a, b, c_) for k, a, b, c_ in r['descent']),
                  '  THE MODULES BUILDING, OR READY, AT THE STOP, within the closure of part one`s modules (%d) (%d): in the Window folder (%d) %s ; '
                  'outside it (%d) %s' % (len(r['p1clos']), len(r['fr']), len(win), ', '.join(m.replace(WINDOW, '') for m in win) or 'none', len(out),
                                         ', '.join(short(m) for m in out) or 'none')]
            place = []
            for m in six:
                if m in r['fr']:
                    w = 'BUILDING OR READY AT THIS STOP'
                elif m in r['built']:
                    w = 'BUILT BEFORE THE STOP'
                elif m not in graphs[c]:
                    w = 'NOT A MODULE AT %s' % c
                elif m not in r['p1clos']:
                    w = 'OUTSIDE PART ONE`S CLOSURE'
                else:
                    w = 'NOT READY (an import not built)'
                place.append((m, w))
            k = sum(1 for _m, w in place if w.startswith('BUILDING'))
            L += ['  (N1) THE SIX OF b766`S STOPS AT THIS STOP: %s' % ' ; '.join('%s %s' % (short(m), w) for m, w in place),
                  '  (N1) %s: %d of the six building or ready at the stop, against at least 4' % ('HOLDS' if k >= 4 else 'REFUTED', k)]
        L.append('')
    gs, gd = graphs[rows[STOPPED]['commit']], graphs[rows[DONE]['commit']]
    g6 = graph(V060)
    rs, rd = rows[STOPPED], rows[DONE]
    tot_s = max((N for _n, N, _v, _m, _s in rs['log1']), default=0)
    tot_d = max((N for _n, N, _v, _m, _s in rd['log2'] or rd['log1']), default=0)
    dl = _git(EF, 'diff', '--name-only', rs['commit'], V060).stdout.decode('utf-8', 'replace').split()
    L += ['## WHAT GREW BETWEEN THE TWO COMMITS, AND THE TRIAL`S COMMIT',
          '  the kernel`s modules in the libraries` folders: %d at %s, %d at %s, %d at %s (v0.60) ; the closure of the run`s target: %d at %s, %d at %s ;'
          ' lake`s job count %d at %s (part two`s), %d at %s (part one`s)' % (len(gd), rd['commit'], len(gs), rs['commit'], len(g6), V060,
                                                                             len(rd['tclos']), rd['commit'], len(rs['tclos']), rs['commit'],
                                                                             tot_d, rd['commit'], tot_s, rs['commit']),
          '  the files differing between %s and %s: %d, of them .lean %d, the workflow`s file %s' % (
              rs['commit'], V060, len(dl), len([p for p in dl if p.endswith('.lean')]), 'AMONG THEM' if '.github/workflows/build-module.yml' in dl else 'NOT AMONG THEM'),
          '']
    L += ['## THE CONTROLS']
    L += ['  %s: %s -- %s' % (w, got, 'AS WANTED' if ok else 'NOT AS WANTED') for w, got, ok in ctl]
    L += ['', '## THE ROUTE ((R484)(4)(b))']
    L += ['  ' + x for x in ROUTE] if ROUTE else ['  PENDING: stated at Component 1, after this read and before the trial, in this same bank written again whole']
    ok = sum(1 for _w, _g, o in ctl if o)
    L += ['', '### ### **THE READ: run %d stopped at part one`s job %d of %d, LOW %s MB ; run %d completed, %d jobs ; CONTROLS %d OF %d AS WANTED ; '
          'THE ROUTE %s.**' % (STOPPED, max((n for n, _N, _v, _m, _s in rs['log1']), default=0), tot_s, rs['low'][1] if rs['low'] else '-', DONE, tot_d,
                               ok, len(ctl), 'STATED' if ROUTE else 'PENDING')]
    return L, ok == len(ctl)


def route_append(pushed, at, commit, sha, pushed_at):
    """b874 Component 1 (push refused 07:12:35Z, 'A PUSHED BANK REWRITTEN'): the bank was pushed at step zero with the route PENDING; the
    route is APPENDED to that pushed text, every pushed line kept as it stands, the PENDING line read as superseded by the section below it.
    Refuses where the pushed text does not end on the PENDING foot or where ROUTE is empty. Pure in its arguments."""
    t = pushed.replace('\r', '')
    body = [l for l in t.split(NL) if l.strip()]
    if not ROUTE:
        return None, 'ROUTE is empty'
    if not body or 'THE ROUTE PENDING.**' not in body[-1] or not any(l.strip().startswith('PENDING: stated at Component 1') for l in body):
        return None, 'the pushed bank does not end on its PENDING foot'
    L = ['', '## THE ROUTE ((R484)(4)(b)), STATED AT COMPONENT 1 (%s), APPENDED to this bank as pushed at relay %s with the route PENDING; the' % (at, pushed_at),
         '## PENDING line above stands as pushed and is superseded by this section; the read above is unchanged. By tools/b874_source_build.py,',
         '## sha256 %s, committed at relay %s before its run.' % (sha[:16], commit)]
    L += ['  ' + x for x in ROUTE]
    L += ['', '### ### **THE ROUTE STATED ((R484)(4)(b)): [T](2)(ii), THE PART RUN AGAIN AFTER A STOP, CAP 6, BEFORE THE TRIAL.**']
    return t.rstrip(NL) + NL + NL.join(L) + NL, None


def main_route(a):
    commit, sha = committed()
    pushed_at = _git(ROOT, 'rev-parse', '--short=8', 'origin/main').stdout.decode().strip()
    pushed = _git(ROOT, 'show', 'origin/main:' + BANK).stdout.decode('utf-8')
    t, why = route_append(pushed, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), commit, sha, pushed_at)
    # ### the controls of the append: a pushed text with no PENDING foot refused; the clean case keeps every pushed line as its head
    _t2, w2 = route_append('## X' + NL + '### ### **THE READ ... THE ROUTE STATED.**' + NL, 'T', commit, sha, pushed_at)
    print('  CONTROL: a pushed bank with no PENDING foot refused: %s -- %s' % (w2, 'AS WANTED' if w2 else 'NOT AS WANTED'))
    if why or not w2:
        sys.exit('### NOTHING WRITTEN: %s' % (why or 'the control not as wanted'))
    keeps = t.startswith(pushed.replace('\r', '').rstrip(NL) + NL)
    print('  CONTROL: the pushed text at origin/main (%s) is the head of the new text, an append: %s -- %s' % (pushed_at, keeps, 'AS WANTED' if keeps else 'NOT AS WANTED'))
    if not keeps:
        sys.exit('### NOTHING WRITTEN: not an append')
    print(t[len(pushed.replace('\r', '').rstrip(NL)):])
    if a == ['route', 'write']:
        p = os.path.join(ROOT, *BANK.split('/'))
        with open(p + '.part', 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        os.replace(p + '.part', p)
        print('WROTE', BANK, 'the pushed text and the route appended')
    else:
        print('DRY, NOTHING WRITTEN')


TRIAL1 = 49237776631   # ### b874 dispatch 1, the first trial (route (ii)), read STOPPED UNDER THE HOLD at the cap
ROUTE2 = (   # ### (R484)(4)(b): the route of the second trial, stated after the read of the first and before the second is sent
    'THE ROUTE OF THE SECOND TRIAL, [T](2)(i) BESIDE (ii), AS (4)(b) NAMES IT WHERE THE READ SHOWS A PART THAT CANNOT FINISH ALONE. Part one',
    'builds the closure of the target, read in the workflow from the import lines of the source at the ref (the reader`s own rule), in its',
    'topological order, PART_SIZE = 4 modules at a time: no more than four modules are ready to lake at once. A chunk the logger stops is run',
    'again one module at a time, each a restart within the same cap of 6, and a module stopped alone is run again alone. Part two, lake build',
    'of the whole target, and the restore on stand as in the first trial; COMPLETED UNDER THE HOLD and the tests as before. The cut is',
    'computed from the source at each run, so it holds as the kernel grows (the cost of (i) that b767`s cut by name carried).',
    'ITS PREMISE: what stopped the first trial is the number of heavy modules ready together, not any one of them; at every one of its seven',
    'stops the frontier held the same eighteen (KFast, C2Field.M235 and the sixteen Band and Far data modules of the Window folder, new since',
    'b767), and lake started each of them at once; with four at most, and one at a time after a stop, the peak is that of the heaviest four,',
    'then of the heaviest one. THE CONTROL OF THE PREMISE: the run`s own lines, each chunk`s attempts with its exit, stops and job, the',
    'restarts against the cap, and [T](1)(iv) and (5) as for the first trial. The order checked before the commit against this reader`s',
    'graph at b969d759: 530 modules, the closure of the 260 targets, equal as a set, no module before one of its imports; 133 chunks, the',
    'heavy set in c039, c053 and c067 to c071 (three or four of it in each of c067 to c070).',
    'THE RISK, named: one data module alone above the hold, which the cap ends stopped; or more than six chunks stopped. THE PRICE: 133',
    'invocations of lake, each with its own start, beside a build of 530 modules at four at most.')


def trial_read(run, runs):
    """the read of a run of this act's route: each attempt's job, the kernel modules it built, and the frontier left at each stop within the
    run's closure, with b767's seconds; from the artifact as text (the attempt logs under their own names) and the graph at the commit."""
    ref = text(run, runs, 'ref.txt').split()
    imports = graph(ref[0])
    tg = [l.strip() for l in (text(run, runs, 'order.txt') or text(run, runs, 'part_one_modules.txt')).split(NL) if l.strip()]
    clo = reach(imports, tg)
    b767 = {}
    for f in ('build_part_one.log', 'build.log'):
        for n, N, v, m, s in read_log(text(DONE, 'D:/b767-runs', f)):
            if v == 'Built' and s:
                b767[m] = s
    base = art(run, runs)
    logs = sorted((os.path.getmtime(os.path.join(base, f)), f) for f in os.listdir(base) if re.match(r'build_part_one\.attempt\d+\.log$', f))
    L, built = [], set()
    for _t, f in sorted(logs, key=lambda x: int(re.search(r'attempt(\d+)', x[1]).group(1))):
        jl = read_log(io.open(os.path.join(base, f), encoding='utf-8', errors='replace').read())
        new = 0
        for n, N, v, m, s in jl:
            if v in ('Built', 'Replayed') and m in imports:
                if v == 'Built' and m not in built:
                    new += 1
                built.add(m)
        fr = frontier(dict((m, [x for x in imports[m] if x in clo]) for m in clo), built)
        L.append('  %s: the highest job %s ; kernel modules built in it %d ; built so far %d of the closure %d ; the frontier at its end %d: %s' % (
            f, max((n for n, _N, _v, _m, _s in jl), default=0), new, len(built & clo), len(clo), len(fr),
            ', '.join('%s %s' % (short(m), int(b767[m]) if m in b767 else '-') for m in sorted(fr, key=lambda x: -b767.get(x, 0)))))
    return L


def main_trial2(a):
    commit, sha = committed()
    body = text(TRIAL1, 'D:/b874-runs', 'build_times.txt')
    rl = trial_read(TRIAL1, 'D:/b874-runs')
    L = ['', '## THE FIRST TRIAL READ, AND THE ROUTE OF THE SECOND ((R484)(4)(b), (e)), APPENDED (%s) by tools/b874_source_build.py, sha256 %s, committed at' % (
        time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), sha[:16]),
         '## relay %s before its run; the lines above stand as pushed.' % commit,
         '  RUN %d (dispatch 1, b969d759, the restore off, route (ii)): its build`s times, whole:' % TRIAL1]
    L += ['    ' + x for x in body.replace('\r', '').split(NL) if x.strip()]
    L += ['  ITS ATTEMPTS AGAINST THE GRAPH (each the seconds of a frontier module at b767`s completed run where it built there):'] + ['  ' + x for x in rl]
    L += ['  THE FIRST ROUTE`S PREMISE (a) REFUTED: a second attempt does not meet fewer heavy modules ready at once; the six restarts built 16, 1,',
          '  24, 1, 6 and 1 kernel modules, each stopped within 1.5 to 3 minutes with the same heavy set at the frontier. Premise (b) is not',
          '  tested by a stop; the restarts replayed what the attempts before had built, no module was built twice.', '']
    L += ['  ' + x for x in ROUTE2]
    L += ['', '### ### **THE FIRST TRIAL STOPPED UNDER THE HOLD AT THE CAP ; THE ROUTE OF THE SECOND STATED ((R484)(4)(b)): [T](2)(i) BESIDE (ii), FOUR AT A TIME.**']
    p = os.path.join(ROOT, *BANK.split('/'))
    old = io.open(p, encoding='utf-8').read().replace('\r', '')
    pushed = _git(ROOT, 'show', 'origin/main:' + BANK).stdout.decode('utf-8').replace('\r', '')
    if old != pushed:
        sys.exit('### THE WORKING BANK IS NOT ITS PUSHED FORM -- NOTHING WRITTEN')
    if 'THE ROUTE OF THE SECOND TRIAL' in old:
        sys.exit('### THE SECOND ROUTE STANDS IN THE BANK ALREADY -- NOTHING WRITTEN')
    t = old.rstrip(NL) + NL + NL.join(L) + NL
    print(NL.join(L))
    if a == ['trial2', 'write']:
        with open(p + '.part', 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        os.replace(p + '.part', p)
        print('WROTE', BANK, 'the pushed text and the second route appended')
    else:
        print('DRY, NOTHING WRITTEN')


# ================================================================================ b874 component 3: (R484)(5)(c) and (5)(e)
# ### Set at b874 component 3, before its run: the read of this act's run from source at main and of the restored read after it, each from
# ### its downloaded artifact as text and its read row in data/b874_dispatch_rows.json, b832's run from source 50266615026 at 4a5ce557 beside
# ### the first ((4)(f): its parts, restarts and prints). The modes above read b810's runs and are not run at b874.
B832_RUN, B832_DIR, B832_ROWS = 53186145517, 'D:/b873-runs', 'data/b873_dispatch_rows.json'   # ### SET AT b874 component 5 ((R484)(5)(d), (e)): b873's run from source at e3c0ed39 (data/b873_closing.txt :71), the reference (the carried copy held b872's 53085742108 at 244b880b, the carry's shift); the name B832_RUN kept as carried
ACT_DIR, ACT_ROWS = 'D:/b874-runs', 'data/b874_dispatch_rows.json'
ACT_ITEM, ACT_REF = 'run', 'push-b874-line'   # ### (R484)(5)(c): the run at the commit to be tagged, the head of the act's branch, the restore off and the save off


def _read_row(rows_path, run):
    R = json.load(io.open(os.path.join(ROOT, *rows_path.split('/')), encoding='utf-8'))
    rd = [r for r in R if r.get('kind') == 'read' and str(r.get('run')) == str(run)]
    ds = [r for r in R if r.get('kind') == 'dispatch' and str(r.get('run')) == str(run)]
    return (rd[-1] if rd else {}), (ds[-1] if ds else {})


def run_facts(run, runs):
    """the facts of a run's artifact (pure in the files read): the times whole, the parts, the chunks, the stops, the restarts, the low."""
    bt = (text(run, runs, 'build_times.txt') or '').rstrip(NL)
    mem = text(run, runs, 'mem.log') or ''
    ml = mem.split(NL)
    b0 = re.search(r'build start (\S+)', bt)
    b1 = re.search(r'build end (\S+)', bt)
    mins = None
    if b0 and b1:
        mins = (time.mktime(time.strptime(b1.group(1), '%Y-%m-%dT%H:%M:%SZ')) - time.mktime(time.strptime(b0.group(1), '%Y-%m-%dT%H:%M:%SZ'))) / 60
    samples = [int(x) for x in re.findall(r'avail_mb=(\d+)', mem)]
    return dict(bt=bt, mins=mins, parts=[l for l in bt.split(NL) if re.match(r'part (one|two) (start|end)', l)],
                chunks=len([l for l in (text(run, runs, 'chunks.txt') or '').split(NL) if l.strip()]),
                attempts=len([l for l in bt.split(NL) if ' attempt ' in l and ' start ' in l]),
                stops=[l for l in ml if l.startswith('STOP ')], restarts=[l for l in ml if l.startswith('RESTART ')],
                ended=[l for l in ml if l.startswith('END STOPPED')], completed=[l for l in ml if l.startswith('COMPLETED UNDER THE HOLD')],
                low=min(samples) if samples else None, samples=len(samples), rs=(text(run, runs, 'restarts.txt') or '').strip(),
                ck=(text(run, runs, 'cache_kernel.txt') or '').rstrip(NL), ex=(text(run, runs, 'build_exit.txt') or '').strip(),
                ref=(text(run, runs, 'ref.txt') or '').split())


def source_lines(run, commit, sha):
    rd, dp = _read_row(ACT_ROWS, run)
    f, g = run_facts(run, ACT_DIR), run_facts(B832_RUN, B832_DIR)
    c = rd.get('cache') or {}
    ctl = [('the read row of run %d stands, dispatch %s, the item %s' % (run, rd.get('n'), ACT_ITEM), bool(rd) and dp.get('item') == ACT_ITEM),
           ('the dispatch at %s, the restore off, the save off' % ACT_REF, dp.get('at_ref') == ACT_REF and dp.get('restore') == 'off' and dp.get('save') == 'off'),
           ('the commit built the dispatch`s', bool(f['ref']) and f['ref'][0] == dp.get('sha'))]
    want = [('KERNEL', rd.get('verdict') == 'KERNEL', rd.get('verdict')),
            ('the build`s exit 0', f['ex'] == '0', f['ex']),
            ('COMPLETED UNDER THE HOLD, no stop after it', bool(f['completed']) and rd.get('stop_after_completed') == 0, (f['completed'] or ['none'])[-1]),
            ('no sorry', rd.get('sorry_warnings') == 0 and not rd.get('sorryAx'), '%s, %s' % (rd.get('sorry_warnings'), rd.get('sorryAx'))),
            ('the built ref equal', rd.get('built_equal') is True, rd.get('built_equal')),
            ('nothing restored (the build from source, no key restored)', bool(c.get('from_source')) and not c.get('restored'), '%s, %s, %s' % (c.get('matched'), c.get('files_before'), c.get('restored'))),
            ('no save made', c.get('save') != 'success' and not c.get('saved'), '%s, %s' % (c.get('save'), c.get('saved'))),
            ('the save input off in the record', c.get('save_input') == 'off', c.get('save_input')),
            ('the print step`s self-test as wanted', rd.get('selftest') == 'AS WANTED', rd.get('selftest'))]
    L = ['b874 -- (R484)(5)(c), (d): THE RUN FROM SOURCE AT THE COMMIT TO BE TAGGED, RUN %d (dispatch %s), READ; b873`S RUN %d BESIDE IT (%s)' % (
        run, rd.get('n'), B832_RUN, utc()), '',
         '### by %s, sha256 %s, committed at relay %s before its run; the artifacts read as text, nothing of them run; the read row' % (SELF, sha[:16], commit),
         '### of data/b874_dispatch_rows.json written by tools/b874_controls.py read beside them', '',
         '## THE VERDICT %s ; the build`s exit %s ; the commit built %s at %s ; the run %s min, the build %s min ; the workflow at %s' % (
             rd.get('verdict'), f['ex'], (f['ref'] or ['none'])[0][:8], (f['ref'] or ['', 'none'])[-1], rd.get('run_min'),
             '%.1f' % f['mins'] if f['mins'] is not None else '-', rd.get('workflow_branch')),
         '## THE LINE: %s' % ((f['completed'] or ['NONE'])[-1]),
         '## THE STOPS %d%s' % (len(f['stops']), ''.join(NL + '    ' + x for x in f['stops'])),
         '## THE RESTARTS %d%s' % (len(f['restarts']), ''.join(NL + '    ' + x for x in f['restarts'])),
         '## ENDED STOPPED %d ; restarts.txt: %s ; the memory log %d samples, the low %s MB' % (len(f['ended']), f['rs'], f['samples'], f['low']),
         '## THE PARTS: %s ; chunks %d, attempts %d' % (' | '.join(f['parts']), f['chunks'], f['attempts']),
         '## THE CACHE`S RECORD, WHOLE (out/cache_kernel.txt)'] + ['    ' + x for x in f['ck'].split(NL)] + [
         '## THE BUILD`S TIMES, WHOLE (out/build_times.txt)'] + ['    ' + x for x in f['bt'].split(NL)] + ['',
         '## b873`S RUN %d AT %s BESIDE IT: the build %s min ; the parts %s ; chunks %d, attempts %d ; stops %d ; restarts %d ; ended stopped %d ;' % (
             B832_RUN, (g['ref'] or ['none'])[0][:8], '%.1f' % g['mins'] if g['mins'] is not None else '-', ' | '.join(g['parts']), g['chunks'], g['attempts'],
             len(g['stops']), len(g['restarts']), len(g['ended'])),
         '    restarts.txt: %s ; its line: %s' % (g['rs'], (g['completed'] or ['NONE (its memory log not in its artifact)'])[-1]),
         '    its cache`s record: %s' % ' | '.join(g['ck'].split(NL)), '',
         '## THE CONTROLS OF THE READ'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for w, ok in ctl] + ['',
         '## AGAINST (5)(c)'] + ['  %s %s -- %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w, v) for w, ok, v in want]
    good = all(ok for _w, ok in ctl) and all(ok for _w, ok, _v in want)
    L += ['', '### ### **RUN %d: %s ; %s.**' % (run, rd.get('verdict'), 'AS (5)(d) WANTS: KERNEL, EXIT 0, COMPLETED UNDER THE HOLD, NOTHING RESTORED AND NO SAVE MADE' if good else 'NOT AS (5)(d) WANTS, (5)(g)'), '']
    return L, all(ok for _w, ok in ctl)


def restored_lines(run, src_run):
    rd, dp = _read_row(ACT_ROWS, run)
    sd, sp = _read_row(ACT_ROWS, src_run)
    f = run_facts(run, ACT_DIR)
    c, sc = rd.get('cache') or {}, sd.get('cache') or {}
    logs = (text(run, ACT_DIR, 'build.log') or '') + NL + (text(run, ACT_DIR, 'build_part_one.log') or '')
    nb, nr = len(re.findall(r'\] Built ', logs)), len(re.findall(r'\] Replayed ', logs))
    want = [('the dispatch at main, the same ref and target as run %d, the restore on' % src_run,
             dp.get('at_ref') == 'main' and dp.get('sha') == sp.get('sha') and dp.get('target') == sp.get('target') and dp.get('restore') == 'on', dp.get('sha', '')[:8]),
            ('the restore hit true', c.get('hit') == 'true', c.get('hit')),
            ('the restored key the key of (b)', bool(c.get('matched')) and c.get('matched') == sc.get('key'), c.get('matched')),
            ('the files before the build other than none', str(c.get('files_before')) not in ('0', 'none', '', 'None'), c.get('files_before')),
            ('nothing built (no job line Built in the build`s logs, its modules Replayed)', nb == 0 and nr > 0, 'Built %d, Replayed %d' % (nb, nr)),
            ('KERNEL', rd.get('verdict') == 'KERNEL', rd.get('verdict')),
            ('the key held before the save and no save made', c.get('present_before') == 'true' and c.get('save') != 'success', '%s, %s' % (c.get('present_before'), c.get('save'))),
            ('the axioms file equal to that of (b) at every name', rd.get('axioms_sha256') == sd.get('axioms_sha256') and bool(rd.get('axioms_sha256')),
             '%s against %s' % (str(rd.get('axioms_sha256'))[:16], str(sd.get('axioms_sha256'))[:16]))]
    good = all(ok for _w, ok, _v in want)
    L = ['', '## (R484)(5)(e): THE RESTORED READ, RUN %d (dispatch %s), APPENDED (%s)' % (run, rd.get('n'), utc()),
         '  the verdict %s ; the run %s min, the build %s min ; the cache`s record whole:' % (rd.get('verdict'), rd.get('run_min'), '%.1f' % f['mins'] if f['mins'] is not None else '-')]
    L += ['    ' + x for x in f['ck'].split(NL)]
    L += ['  %s %s -- %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w, v) for w, ok, v in want]
    L += ['', '### ### **THE RESTORED READ: %s.**' % ('AS (5)(e) WANTS, THE SAVE ON MAIN RESTORED' if good else 'NOT AS (5)(e) WANTS'), '']
    return L


def main_source(a):
    commit, sha = committed()
    p = os.path.join(ROOT, *BANK.split('/'))
    if a[0] == 'source':
        L, ok = source_lines(int(a[2]), commit, sha)
        t = NL.join(L)
        print(t)
        if not ok:
            sys.exit('### A CONTROL OF THE READ NOT AS WANTED -- NOTHING WRITTEN')
        if a[1] == 'write':
            with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
                fh.write(t)
            print('WROTE', BANK)
        return
    L = restored_lines(int(a[2]), int(a[3]))
    print(NL.join(L))
    if a[1] == 'write':
        old = io.open(p, encoding='utf-8').read().replace('\r', '')
        if '(R484)(5)(e): THE RESTORED READ' in old:
            sys.exit('### THE RESTORED READ STANDS IN THE BANK ALREADY -- NOTHING WRITTEN')
        with open(p + '.part', 'w', encoding='utf-8', newline='') as fh:
            fh.write(old.rstrip(NL) + NL + NL.join(L) + NL)
        os.replace(p + '.part', p)
        print('APPENDED to', BANK)


def main():
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == 'source' and a[1] in ('dry', 'write') or len(a) == 4 and a[0] == 'restored' and a[1] in ('dry', 'write'):
        return main_source(a)
    if a in (['route', 'dry'], ['route', 'write']):
        return main_route(a)
    if a in (['trial2', 'dry'], ['trial2', 'write']):
        return main_trial2(a)
    if a not in (['dry'], ['write']):
        sys.exit(__doc__)
    commit, sha = committed()
    rows, ctl, graphs, six = run_read()
    L, ok = lines(rows, ctl, graphs, six, commit, sha)
    t = NL.join(L) + NL
    print(t)
    if not ok:
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if a == ['write']:
        p = os.path.join(ROOT, *BANK.split('/'))
        with open(p + '.part', 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        os.replace(p + '.part', p)
        print('WROTE', BANK, len(L), 'lines')
    else:
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main()
