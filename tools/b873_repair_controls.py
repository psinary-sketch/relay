# -*- coding: utf-8 -*-
"""b873, (R483)(2)(ja), (4), (5)(f), (15): THE PLANTED CONTROL OF THE KERNEL ROUTE FOR b873 (key ROUTE), in the frame of
tools/b810_repair_controls.py (its frame carried whole: git, snapshot, probe, version_of, two_revisions, main), carried from b872's and set
at b873 step zero: its ROUTE probe of commit.py's pure tables and refusals set to b873, its branch push-b873-line and the one kernel
SIDE-explicit-formula; the kernels of commit.py's KERNELS as v1.40.30 left them (eight) and the step route's kernels of
tools/standing/fold/record.tpl read equal; the openings b810, b832, b841, b855 and b872 made read unmoved; the `tag` write (TAG_ACTS)
refused for b873 at every kernel, the one tag v0.67 being cut with main's forward move by tools/push_gated.sh as b832 cut v0.63; an act
not opened (b869, and b874 the act after) read refused. Set again at b873 step zero before its first run (events): the version the route's
commit takes v1.40.34, the act read as not opened b874 in the place of b873, and the tag v0.67. The control is committed before its first run. It reads the fault at the commit before the repair
and reads clean at the repair's commit, both printed. Read-only over the relay: each revision's files are taken by `git show <rev>:<path>`
into a scratch folder of the system's temporary directory (removed after), and each revision is probed in its own interpreter
(`python -I`); the probe executes the standing tool's pure tables and functions apart, runs no git command and prints one JSON line. AFTER
may be the word WORKTREE: the working tree's copies are read, for the reading before the repair's commit; that reading is never banked.
--bank appends the reading to data/b873_repair_controls.txt beneath a head naming the key and both commits. The repair's commit must have
the commit before it as its first parent, read and printed.

  python -X utf8 -u tools/b873_repair_controls.py ROUTE <before> <after|WORKTREE> [--bank]
"""
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
ACT = 'b873'
BANK = os.path.join(D, 'b873_repair_controls.txt')
WORKTREE = 'WORKTREE'


def git(*a):
    r = subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True)
    return r.returncode, r.stdout


def snapshot(rev, paths, dest):
    out = []
    for p in paths:
        if rev == WORKTREE:
            src = os.path.join(ROOT, *p.split('/'))
            ok = os.path.isfile(src)
            b = open(src, 'rb').read() if ok else b''
            rc = 0 if ok else 1
        else:
            rc, b = git('show', '%s:%s' % (rev, p))
        out.append((p, rc == 0))
        if rc == 0:
            q = os.path.join(dest, *p.split('/'))
            os.makedirs(os.path.dirname(q), exist_ok=True)
            with open(q, 'wb') as fh:
                fh.write(b)
    return out


def probe(code, snap, *args):
    r = subprocess.run([sys.executable, '-X', 'utf8', '-I', '-c', code, snap] + list(args), capture_output=True, text=True, encoding='utf-8',
                       errors='replace')
    lines = [l for l in r.stdout.split(NL) if l.startswith('{')]
    if r.returncode != 0 or not lines:
        return dict(error='exit %d: %s' % (r.returncode, (r.stderr or r.stdout).strip()[-400:]))
    return json.loads(lines[-1])


def version_of(tmp):
    vp = os.path.join(tmp, 'tools', 'standing', 'VERSION')
    return io.open(vp, encoding='utf-8').read().strip() if os.path.exists(vp) else None


def two_revisions(paths, before, after, code, prefix):
    out = []
    for name, rev in (('BEFORE', before), ('AFTER', after)):
        tmp = tempfile.mkdtemp(prefix=prefix)
        try:
            got = snapshot(rev, paths, tmp)
            j = probe(code, tmp)
            ver = version_of(tmp)
        finally:
            if os.path.isabs(tmp) and os.path.basename(tmp).startswith(prefix):
                shutil.rmtree(tmp, ignore_errors=True)
        out.append((name, rev, got, j, ver))
    return out


# ================================================================================ [ROUTE] THE KERNEL ROUTE FOR b873
ROUTE_PATHS = ('tools/standing/commit.py', 'tools/standing/fold/record.tpl', 'tools/standing/VERSION')
ROUTE_VERSION = 'v1.40.34'   # ### set at b873 step zero: the version the route's commit takes (VERSION reads v1.40.33 before it)
ROUTE_PROBE = r'''
import ast, json, os, re, sys
snap = sys.argv[1]
src = open(os.path.join(snap, 'tools', 'standing', 'commit.py'), encoding='utf-8').read()
want = ('KERNELS', 'KERNEL_ACTS', 'NAMED_CONFLICTS', 'FF_ACTS', 'PUSHTO_ACTS', 'TAG_ACTS', 'RDELETE_ACTS', 'FORCED_DELETES', 'NOCOMMIT_ACTS',
        'CONTINUED_BRANCHES', 'repo_refusal', 'push_branch_ok', 'kernel_branch_refusal', 'merge_branch_refusal', 'conflict_refusal', 'ff_refusal',
        'pushto_refusal', 'pushto_name_refusal', 'tag_refusal', 'rdelete_refusal', 'nocommit_refusal')
tree = ast.parse(src)
nodes = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in want) or (isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') in want)]
ns = dict(re=re)
exec(compile(ast.Module(body=nodes, type_ignores=[]), 'commit_route', 'exec'), ns)
tpl = open(os.path.join(snap, 'tools', 'standing', 'fold', 'record.tpl'), encoding='utf-8').read()
m = re.search(r'(?m)^STEP_REPOS = dict\(relay=ROOT, pp=PP, \*\*(\{[^}]*\})\)', tpl)
step = sorted(ast.literal_eval(m.group(1))) if m else None
K = sorted(ns['KERNELS'])
EF = 'SIDE-explicit-formula'
OTHERS = [k for k in K if k != EF]
none = lambda v: v is None
PLANT = 'SIDE-planted-b873'
planted = dict(ns['KERNELS'], **{PLANT: 'X:/' + PLANT})
def with_kernels(k, f):
    old = ns['KERNELS']
    ns['KERNELS'] = k
    try:
        return f()
    finally:
        ns['KERNELS'] = old
nc = ns['nocommit_refusal']
tr = ns.get('tag_refusal')
out = dict(
    open_ef=[none(ns['repo_refusal'](EF, 'b873')), none(ns['ff_refusal'](EF, 'b873'))],
    others=[none(ns['repo_refusal'](k, 'b873')) for k in OTHERS] + [none(ns['ff_refusal'](k, 'b873')) for k in OTHERS],
    pushto=[none(ns['pushto_refusal'](k, 'b873')) for k in K],
    tag=None if tr is None else [none(tr(k, 'b873', ['v0.67', 'deadbeef'])) for k in K] + [none(tr(EF, 'b873', ['v0.64', '80f6d356']))],
    nocommit=[none(nc(EF, 'b873', v)) for v in ('add', 'restore', 'merge', 'commit')],
    planted=[none(with_kernels(planted, lambda: ns['repo_refusal'](PLANT, 'b873'))), none(with_kernels(planted, lambda: ns['ff_refusal'](PLANT, 'b873'))),
             none(ns['repo_refusal'](PLANT, 'b873'))],
    b810=[none(ns['repo_refusal'](EF, 'b810')), none(ns['ff_refusal'](EF, 'b810'))],
    b832=[none(ns['repo_refusal'](EF, 'b832')), none(ns['ff_refusal'](EF, 'b832'))],
    b841=[none(ns['repo_refusal']('SIDE-lv-conservation', 'b841')), none(ns['ff_refusal']('SIDE-lv-conservation', 'b841'))],
    b855=[none(ns['repo_refusal'](k, 'b855')) for k in ('SIDE-kernel', 'SIDE-cosmo', 'SIDE-trivium', 'SIDE-grh-transfer')]
         + [none(ns['ff_refusal'](k, 'b855')) for k in ('SIDE-kernel', 'SIDE-grh-transfer')]
         + ([] if tr is None else [none(tr('SIDE-cosmo', 'b855', ['v0.3.2', 'x'])), none(tr('SIDE-trivium', 'b855', ['v0.1.3', 'x']))]),
    other=[none(ns['repo_refusal'](EF, a)) for a in ('b869', 'b874')] + [none(ns['ff_refusal'](EF, a)) for a in ('b869', 'b874')],
    b872=[none(ns['repo_refusal'](EF, 'b872')), none(ns['ff_refusal'](EF, 'b872'))],
    branch=[none(ns['kernel_branch_refusal']('b873', 'push-b873-line')), none(ns['merge_branch_refusal']('b873', 'push-b873-line')),
            none(ns['kernel_branch_refusal']('b873', 'main')), none(ns['merge_branch_refusal']('b873', 'main')),
            none(ns['merge_branch_refusal']('b873', 'push-b829-psi')), none(ns['kernel_branch_refusal']('b873', 'push-b832-source'))],
    named=[none(ns['conflict_refusal']('b873', EF, ['print_targets.txt']))],
    holds=[none(ns['rdelete_refusal'](EF, 'b873', n, kept=())) for n in ('push-b873-line', 'push-b829-psi', 'push-b810-source')],
    rows=dict((t, sorted(ns.get(t, {}))) for t in ('KERNEL_ACTS', 'FF_ACTS', 'PUSHTO_ACTS', 'TAG_ACTS', 'RDELETE_ACTS', 'NAMED_CONFLICTS', 'FORCED_DELETES', 'NOCOMMIT_ACTS', 'CONTINUED_BRANCHES')),
    b873_rows=dict((t, sorted(ns.get(t, {}).get('b873', ()))) for t in ('KERNEL_ACTS', 'FF_ACTS', 'PUSHTO_ACTS', 'TAG_ACTS', 'NOCOMMIT_ACTS', 'CONTINUED_BRANCHES', 'RDELETE_ACTS', 'FORCED_DELETES')),
    kernels=K, step=step)
print(json.dumps(out))
'''
ROUTE_ONE = ['SIDE-explicit-formula']
ROUTE_KERNELS = ['SIDE-cosmo', 'SIDE-dirichlet-mod-24', 'SIDE-explicit-formula', 'SIDE-fano-darkness', 'SIDE-grh-transfer', 'SIDE-kernel',
                 'SIDE-lv-conservation', 'SIDE-trivium']


def control_route(before, after):
    """(R483)(15) the kernel route for b873, read in each revision by commit.py's pure refusals. FAULT: repo_refusal refuses
    SIDE-explicit-formula for b873 (no act's row), so the branch, the commits of (4) and the move of (5)(f) are refused before anything is
    read. CLEAN: SIDE-explicit-formula opened for b873 in KERNEL_ACTS and FF_ACTS and every other kernel refused there; the push to a named
    branch refused at every kernel; a tag refused for b873 at every kernel; the add, the restore, the merge and the commit not refused by
    nocommit_refusal; a planted kernel refused; b810's, b832's, b841's, b855's and b872's openings unmoved; b869 and b874 refused;
    push-b873-line admitted as the act's branch and as HEAD, main, push-b829-psi and push-b832-source refused; no conflicted merge named; the
    removal at a remote refused for the act's branch, push-b829-psi and push-b810-source; the only rows added b873's, in KERNEL_ACTS and FF_ACTS
    (the tag v0.67 cut with main's forward move by tools/push_gated.sh, as b832 cut v0.63, so TAG_ACTS takes no row); the kernels eight and
    the step route's the same eight; VERSION v1.40.34. Set at b873 step zero."""
    L, res = [], {}
    for name, rev, got, j, ver in two_revisions(ROUTE_PATHS, before, after, ROUTE_PROBE, 'b873route_'):
        if 'error' in j:
            L.append('  %s (%s): THE PROBE FAILED: %s' % (name, rev[:8], j['error']))
            res[name] = None
            continue
        nn = lambda v: 'None' if v else 'REFUSED'   # noqa: E731
        sq = lambda xs: ' '.join(nn(v) for v in xs)   # noqa: E731
        L.append('  %s (relay %s, VERSION %s): the files %s' % (name, rev[:8], ver, ', '.join('%s %s' % (p, 'present' if ok else 'ABSENT') for p, ok in got)))
        L.append('    (open)     SIDE-explicit-formula for b873: repo %s, ff %s ; the other %d kernels, repo then ff: %s' % (
            nn(j['open_ef'][0]), nn(j['open_ef'][1]), len(j['kernels']) - 1, sq(j['others'])))
        L.append('    (pushto)   at every kernel: %s ; (tag) at every kernel, then v0.64 at SIDE-explicit-formula: %s' % (
            sq(j['pushto']), 'tag_refusal ABSENT' if j['tag'] is None else sq(j['tag'])))
        L.append('    (nocommit) SIDE-explicit-formula for b873, add restore merge commit: %s ; (planted) a planted kernel: repo %s, ff %s, without the plant %s' % (
            (sq(j['nocommit']),) + tuple(nn(v) for v in j['planted'])))
        L.append('    (earlier)  b810 %s ; b832 %s ; b841 %s ; b855 %s ; b872 %s ; (other) b869 and b874, repo then ff: %s' % (
            sq(j['b810']), sq(j['b832']), sq(j['b841']), sq(j['b855']), sq(j['b872']), sq(j['other'])))
        L.append('    (branch)   push-b873-line as branch %s, as HEAD %s ; main as branch %s, as HEAD %s ; push-b829-psi as HEAD %s ; push-b832-source as branch %s' % tuple(nn(v) for v in j['branch']))
        L.append('    (named)    print_targets.txt in a conflicted merge: %s ; (holds) rdelete push-b873-line %s, push-b829-psi %s, push-b810-source %s' % (
            (sq(j['named']),) + tuple(nn(v) for v in j['holds'])))
        L.append('    (rows)     %s' % ' ; '.join('%s %d rows%s' % (t, len(v), ' (b873 among them)' if 'b873' in v else '') for t, v in sorted(j['rows'].items())))
        L.append('    (b873)     %s' % ' ; '.join('%s %s' % (t, ', '.join(v) or 'none') for t, v in sorted(j['b873_rows'].items())))
        L.append('    (kernels)  commit.py %s ; record.tpl STEP_REPOS %s ; equal %s' % (', '.join(j['kernels']), ', '.join(j['step'] or ['NOT READ']),
                                                                                    j['kernels'] == j['step']))
        fault = not j['open_ef'][0]
        b873_want = {'KERNEL_ACTS': ROUTE_ONE, 'FF_ACTS': ROUTE_ONE, 'PUSHTO_ACTS': [], 'TAG_ACTS': [], 'NOCOMMIT_ACTS': [], 'CONTINUED_BRANCHES': [],
                     'RDELETE_ACTS': [], 'FORCED_DELETES': []}
        clean = (j['open_ef'] == [True, True] and not any(j['others']) and not any(j['pushto'])
                 and j['tag'] is not None and not any(j['tag']) and all(j['nocommit']) and not any(j['planted'])
                 and all(j['b810']) and all(j['b832']) and all(j['b841']) and all(j['b855']) and len(j['b855']) == 8 and all(j['b872']) and not any(j['other'])
                 and j['branch'] == [True, True, False, False, False, False] and not any(j['named']) and not any(j['holds'])
                 and j['b873_rows'] == b873_want
                 and all('b873' not in v for t, v in j['rows'].items() if t not in ('KERNEL_ACTS', 'FF_ACTS'))
                 and j['kernels'] == ROUTE_KERNELS and j['step'] == ROUTE_KERNELS and ver == ROUTE_VERSION)
        L.append('    %s: %s' % (name, 'THE FAULT READ' if fault else ('CLEAN' if clean else 'NEITHER: NOT CLEAN AND NO FAULT READ')))
        res[name] = 'FAULT' if fault else ('CLEAN' if clean else 'NEITHER')
    return L, res.get('BEFORE') == 'FAULT' and res.get('AFTER') == 'CLEAN'


CONTROLS = {'ROUTE': control_route}


def main(argv):
    if len(argv) < 3 or argv[0] not in CONTROLS:
        sys.exit(__doc__ + '\nkeys: %s' % ', '.join(sorted(CONTROLS)))
    key, before, after = argv[0], argv[1], argv[2]
    wt = after == WORKTREE
    if wt and '--bank' in argv:
        sys.exit('### THE WORKTREE READING IS NEVER BANKED -- NOTHING READ')
    rc, b = git('rev-parse', before)
    rc2, a = (0, WORKTREE.encode()) if wt else git('rev-parse', after)
    rc3, p = (0, b) if wt else git('rev-parse', '%s^1' % after)
    if rc or rc2 or rc3:
        sys.exit('### A REVISION DOES NOT RESOLVE -- NOTHING READ')
    b, a, p = b.decode().strip(), a.decode().strip(), p.decode().strip()
    head = ['## [%s] THE PLANTED CONTROL (%s): BEFORE relay %s, THE REPAIR`S COMMIT %s, its first parent %s -- %s' % (
        key, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), b[:8], 'THE WORKING TREE' if wt else 'relay ' + a[:8], 'not read' if wt else p[:8],
        'THE WORKING TREE, READ BEFORE THE REPAIR`S COMMIT, NOT BANKED' if wt else ('THE COMMIT BEFORE' if p == b else 'NOT THE COMMIT BEFORE'))]
    L, ok = CONTROLS[key](b, WORKTREE if wt else a)
    ok = ok and p == b
    L = head + L + ['### ### **[%s] THE CONTROL %s: THE FAULT READ BEFORE AND CLEAN AFTER: %s.**' % (key, 'AS WANTED' if ok else 'NOT AS WANTED', ok), '']
    print(NL.join(L))
    if '--bank' in argv:
        prior = io.open(BANK, encoding='utf-8').read() if os.path.exists(BANK) else (
            'b873 -- THE PLANTED CONTROL OF THE KERNEL ROUTE, (R483)(15), appended by tools/b873_repair_controls.py --bank' + NL + NL)
        with open(BANK + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(prior.rstrip(NL) + NL + NL + NL.join(L))
        os.replace(BANK + '.tmp', BANK)
        print('appended to data/b873_repair_controls.txt')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main(sys.argv[1:])
