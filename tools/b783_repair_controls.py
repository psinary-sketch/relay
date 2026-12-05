# -*- coding: utf-8 -*-
"""b783, (R393)(2), (4), (5), (15): THE PLANTED CONTROL OF THE KERNEL ROUTE FOR b783 (key ROUTE), in the form of
tools/b774_repair_controls.py (its frame carried whole: git, snapshot, probe, version_of, two_revisions, main; its probe of commit.py's pure
tables and refusals carried, set to b783 and four kernels, with nocommit_refusal and NOCOMMIT_ACTS read beside them, and the step route's
kernels of tools/standing/fold/record.tpl). The control is committed before its first run. It reads the fault at the commit before the
repair and reads clean at the repair's commit, both printed. Read-only over the relay: each revision's files are taken by `git show
<rev>:<path>` into a scratch folder of the system's temporary directory (removed after), and each revision is probed in its own interpreter
(`python -I`), so no module of one revision is read by the other; the probe executes the standing tool's pure tables and functions apart,
runs no git command and prints one JSON line; it writes nothing outside its own snapshot folder. AFTER may be the word WORKTREE: the working
tree's copies are read in place of a commit's, for the reading before the repair's commit; that reading is printed and never banked. --bank
appends the reading to data/b783_repair_controls.txt beneath a head naming the key and both commits; nothing else is written. The repair's
commit must have the commit before it as its first parent, read and printed.

  python -X utf8 -u tools/b783_repair_controls.py ROUTE <before> <after|WORKTREE> [--bank]

(R393) names no repair key; the key is the row's name in the price table ((2) route).
"""
import ast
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
ACT = 'b783'
BANK = os.path.join(D, 'b783_repair_controls.txt')
WORKTREE = 'WORKTREE'


def git(*a):
    r = subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True)
    return r.returncode, r.stdout


def snapshot(rev, paths, dest):
    """the files `paths` at `rev` (or the working tree's copies where rev is WORKTREE) under dest, at their relay paths; [(path, present)]."""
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
    """[(name, rev, files, probe's json, VERSION)] for BEFORE and AFTER, each snapshot removed after its probe."""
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


# ================================================================================ [ROUTE] THE KERNEL ROUTE FOR b783
ROUTE_PATHS = ('tools/standing/commit.py', 'tools/standing/fold/record.tpl', 'tools/standing/VERSION')
ROUTE_VERSION = 'v1.40.5'
ROUTE_PROBE = r'''
import ast, json, os, re, sys
snap = sys.argv[1]
src = open(os.path.join(snap, 'tools', 'standing', 'commit.py'), encoding='utf-8').read()
want = ('KERNELS', 'KERNEL_ACTS', 'NAMED_CONFLICTS', 'FF_ACTS', 'PUSHTO_ACTS', 'RDELETE_ACTS', 'FORCED_DELETES', 'NOCOMMIT_ACTS', 'repo_refusal',
        'push_branch_ok', 'kernel_branch_refusal', 'merge_branch_refusal', 'conflict_refusal', 'ff_refusal', 'pushto_refusal', 'pushto_name_refusal',
        'rdelete_refusal', 'forced_name', 'kernel_delete_args', 'nocommit_refusal')
tree = ast.parse(src)
nodes = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in want) or (isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') in want)]
ns = dict(re=re)
exec(compile(ast.Module(body=nodes, type_ignores=[]), 'commit_route', 'exec'), ns)
calls = {}
for n in tree.body:
    if isinstance(n, ast.FunctionDef) and n.name in ('write_route', 'run'):
        calls[n.name] = any(isinstance(c, ast.Call) and getattr(c.func, 'id', '') == 'nocommit_refusal' for c in ast.walk(n))
tpl = open(os.path.join(snap, 'tools', 'standing', 'fold', 'record.tpl'), encoding='utf-8').read()
m = re.search(r'(?m)^STEP_REPOS = dict\(relay=ROOT, pp=PP, \*\*(\{[^}]*\})\)', tpl)
step = sorted(ast.literal_eval(m.group(1))) if m else None
EF, SK, LV, FD, M24, PLANT = 'SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation', 'SIDE-fano-darkness', 'SIDE-dirichlet-mod-24', 'SIDE-cosmo'
THREE = (EF, SK, LV)
FOUR = (EF, SK, LV, FD)
none = lambda v: v is None
ns['KERNELS'] = dict(ns['KERNELS'])
planted = dict(ns['KERNELS'], **{PLANT: 'X:/' + PLANT})
def with_kernels(k, f):
    old = ns['KERNELS']
    ns['KERNELS'] = k
    try:
        return f()
    finally:
        ns['KERNELS'] = old
nc = ns.get('nocommit_refusal')
da = ns['kernel_delete_args']
out = dict(
    open=[none(ns['repo_refusal'](k, 'b783')) for k in FOUR],
    ff=[none(ns['ff_refusal'](k, 'b783')) for k in FOUR],
    pushto=[none(ns['pushto_refusal'](k, 'b783')) for k in FOUR],
    nocommit=None if nc is None else dict(fd=[none(nc(FD, 'b783', v)) for v in ('add', 'restore', 'merge', 'commit', 'branch', 'switch', 'delete')],
                                          three=[none(nc(k, 'b783', v)) for k in THREE for v in ('add', 'commit')],
                                          fd_b774=none(nc(FD, 'b774', 'commit'))),
    calls=calls,
    closed_m24=[none(ns['repo_refusal'](M24, 'b783')), none(ns['ff_refusal'](M24, 'b783')), none(ns['pushto_refusal'](M24, 'b783'))],
    planted=[none(with_kernels(planted, lambda: ns['repo_refusal'](PLANT, 'b783'))), none(with_kernels(planted, lambda: ns['ff_refusal'](PLANT, 'b783'))),
             none(with_kernels(planted, lambda: ns['pushto_refusal'](PLANT, 'b783'))), none(ns['repo_refusal'](PLANT, 'b783'))],
    b774=[none(ns['repo_refusal'](k, 'b774')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b774')) for k in THREE] + [none(ns['pushto_refusal'](SK, 'b774'))],
    other=[none(ns['repo_refusal'](k, a)) for a in ('b782', 'b784') for k in FOUR] + [none(ns['ff_refusal'](k, a)) for a in ('b782', 'b784') for k in FOUR],
    branch=[none(ns['kernel_branch_refusal']('b783', 'push-b783-tag')), none(ns['merge_branch_refusal']('b783', 'push-b783-rows')),
            none(ns['kernel_branch_refusal']('b783', 'push-b770-proof')), none(ns['kernel_branch_refusal']('b783', 'main')),
            none(ns['merge_branch_refusal']('b783', 'main')), none(ns['merge_branch_refusal']('b783', 'derivative-engine')),
            none(ns['kernel_branch_refusal']('b783', 'push-b774-rows'))],
    named=[none(ns['conflict_refusal']('b783', k, ['print_targets.txt'])) for k in THREE],
    holds=[none(ns['rdelete_refusal'](EF, 'b783', 'push-b770-proof', kept=())), none(ns['rdelete_refusal'](SK, 'b783', 'derivative-engine', kept=())),
           none(ns['rdelete_refusal'](SK, 'b783', 'phase-1.5', kept=())), none(ns['rdelete_refusal'](FD, 'b783', 'push-b783-tag', kept=()))],
    forced=[ns['forced_name'](k, 'b783', n) for k, n in ((EF, 'push-b770-proof'), (SK, 'derivative-engine'), (SK, 'phase-1.5'), (FD, 'main'))],
    deletes=[da(EF, 'b783', 'push-b770-proof', True)[0] is not None, da(SK, 'b783', 'derivative-engine', True)[0] is not None,
             da(EF, 'b783', 'push-b783-rows', False)[1]],
    rows=dict((t, sorted(ns.get(t, {}))) for t in ('KERNEL_ACTS', 'FF_ACTS', 'PUSHTO_ACTS', 'RDELETE_ACTS', 'NAMED_CONFLICTS', 'FORCED_DELETES', 'NOCOMMIT_ACTS')),
    b783_rows=dict((t, sorted(ns.get(t, {}).get('b783', ()))) for t in ('KERNEL_ACTS', 'FF_ACTS', 'PUSHTO_ACTS', 'NOCOMMIT_ACTS')),
    kernels=sorted(ns['KERNELS']), step=step)
print(json.dumps(out))
'''
ROUTE_ROWS_BEFORE = ['b757', 'b758', 'b759', 'b763', 'b764', 'b765', 'b766', 'b767', 'b768', 'b770', 'b774']
ROUTE_FF_BEFORE = ['b758', 'b759', 'b763', 'b764', 'b765', 'b766', 'b767', 'b768', 'b770', 'b774']
ROUTE_THREE = ['SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation']
ROUTE_FOUR = ['SIDE-explicit-formula', 'SIDE-fano-darkness', 'SIDE-kernel', 'SIDE-lv-conservation']
ROUTE_KERNELS = ['SIDE-dirichlet-mod-24', 'SIDE-explicit-formula', 'SIDE-fano-darkness', 'SIDE-kernel', 'SIDE-lv-conservation']


def control_route(before, after):
    """(R393) the kernel route for b783, read in each revision by commit.py's pure refusals (its tables and refusal functions executed apart,
    nothing written, no git command run), by an AST read of write_route and run for their call of nocommit_refusal, and by record.tpl's
    STEP_REPOS. FAULT: repo_refusal refuses SIDE-explicit-formula, SIDE-kernel and SIDE-lv-conservation for b783 (no act's row) and
    SIDE-fano-darkness for b783 (no repository the tool writes), so each row of (4) and (4)(k)'s branch are refused before anything is read.
    CLEAN: the four kernels opened for b783 in KERNEL_ACTS, the three in FF_ACTS and SIDE-fano-darkness refused there; the push to a named
    branch refused at the four; SIDE-fano-darkness refused the add, the restore, the merge and the commit and admitted to the branch, the
    switch and the delete, the three refused none of these, and write_route and run each calling the refusal; THE PLANTED KERNEL:
    SIDE-dirichlet-mod-24 refused for b783 in the three tables, and a planted kernel's name (SIDE-cosmo, added to the kernels in the probe
    alone) refused for b783 in the three and refused as no repository without the plant; b774's opening unmoved (the three open, SIDE-kernel
    alone for a push to a named branch, SIDE-fano-darkness refused for b774); b782 and b784 refused at the four; push-b783-tag admitted as the
    act's branch and push-b783-rows as HEAD for a commit, push-b770-proof, main, derivative-engine and push-b774-rows refused; no conflicted
    merge named; the removal at a remote refused for push-b770-proof, derivative-engine, phase-1.5 and push-b783-tag ((15): "no kernel branch
    is removed"), none forced; the local delete of push-b770-proof and of derivative-engine refused and of push-b783-rows taken by -d; the
    only rows added b783's; the kernels five and the step route's kernels the same five; VERSION v1.40.5."""
    L, res = [], {}
    for name, rev, got, j, ver in two_revisions(ROUTE_PATHS, before, after, ROUTE_PROBE, 'b783route_'):
        if 'error' in j:
            L.append('  %s (%s): THE PROBE FAILED: %s' % (name, rev[:8], j['error']))
            res[name] = None
            continue
        nn = lambda v: 'None' if v else 'REFUSED'
        L.append('  %s (relay %s, VERSION %s): the files %s' % (name, rev[:8], ver, ', '.join('%s %s' % (p, 'present' if ok else 'ABSENT') for p, ok in got)))
        L.append('    (open)     repo_refusal for b783: SIDE-explicit-formula %s, SIDE-kernel %s, SIDE-lv-conservation %s, SIDE-fano-darkness %s' % tuple(nn(v) for v in j['open']))
        L.append('    (ff)       ff_refusal for b783 at the four: %s ; (pushto) pushto_refusal for b783 at the four: %s' % (
            ' '.join(nn(v) for v in j['ff']), ' '.join(nn(v) for v in j['pushto'])))
        nc = j['nocommit']
        L.append('    (nocommit) %s ; write_route calls it %s, run calls it %s' % (
            'nocommit_refusal ABSENT' if nc is None else 'SIDE-fano-darkness for b783: add %s, restore %s, merge %s, commit %s ; branch %s, switch %s, delete %s ; the three for b783, add then commit: %s ; SIDE-fano-darkness for b774, commit %s' % (
                tuple(nn(v) for v in nc['fd']) + (' '.join(nn(v) for v in nc['three']), nn(nc['fd_b774']))),
            j['calls'].get('write_route', False), j['calls'].get('run', False)))
        L.append('    (closed)   SIDE-dirichlet-mod-24 for b783: repo %s, ff %s, pushto %s' % tuple(nn(v) for v in j['closed_m24']))
        L.append('    (planted)  THE PLANTED KERNEL SIDE-cosmo for b783, added to the kernels in the probe: repo %s, ff %s, pushto %s ; without '
                 'the plant: %s' % tuple(nn(v) for v in j['planted']))
        L.append('    (b774)     repo at the four %s ; ff at the three %s ; pushto at SIDE-kernel %s' % (
            ' '.join(nn(v) for v in j['b774'][:4]), ' '.join(nn(v) for v in j['b774'][4:7]), nn(j['b774'][7])))
        L.append('    (other)    b782 and b784 at the four, repo then ff: %s' % ' '.join(nn(v) for v in j['other']))
        L.append('    (branch)   push-b783-tag as branch %s ; push-b783-rows as HEAD %s ; push-b770-proof %s ; main as branch %s, as HEAD %s ; '
                 'derivative-engine as HEAD %s ; push-b774-rows %s' % tuple(nn(v) for v in j['branch']))
        L.append('    (named)    print_targets.txt in a conflicted merge for b783 at the three: %s ; (holds) rdelete push-b770-proof %s, derivative-engine '
                 '%s, phase-1.5 %s, push-b783-tag %s' % ((' '.join(nn(v) for v in j['named']),) + tuple(nn(v) for v in j['holds'])))
        L.append('    (deletes)  forced %s ; the local delete of push-b770-proof refused %s, of derivative-engine refused %s ; of push-b783-rows %s' % (
            j['forced'], j['deletes'][0], j['deletes'][1], ' '.join(j['deletes'][2] or ['REFUSED'])))
        L.append('    (rows)     %s ; b783: %s' % (' ; '.join('%s %s' % (t, ', '.join(v) or 'none') for t, v in sorted(j['rows'].items())),
                                                  ' ; '.join('%s %s' % (t, ', '.join(v) or 'none') for t, v in sorted(j['b783_rows'].items()))))
        L.append('    (kernels)  commit.py %s ; record.tpl STEP_REPOS %s ; equal %s' % (', '.join(j['kernels']), ', '.join(j['step'] or ['NOT READ']),
                                                                                    j['kernels'] == j['step']))
        fault = not any(j['open']) and 'SIDE-fano-darkness' not in j['kernels']
        clean = (all(j['open']) and j['ff'] == [True, True, True, False] and not any(j['pushto'])
                 and nc is not None and nc['fd'] == [False, False, False, False, True, True, True] and all(nc['three']) and nc['fd_b774']
                 and j['calls'].get('write_route') and j['calls'].get('run')
                 and not any(j['closed_m24']) and not any(j['planted'])
                 and j['b774'] == [True, True, True, False, True, True, True, True] and not any(j['other'])
                 and j['branch'] == [True, True, False, False, False, False, False] and not any(j['named']) and not any(j['holds'])
                 and not any(j['forced']) and j['deletes'] == [True, True, ['branch', '-d', 'push-b783-rows']]
                 and j['b783_rows'] == {'KERNEL_ACTS': ROUTE_FOUR, 'FF_ACTS': ROUTE_THREE, 'PUSHTO_ACTS': [], 'NOCOMMIT_ACTS': ['SIDE-fano-darkness']}
                 and j['rows']['KERNEL_ACTS'] == ROUTE_ROWS_BEFORE + ['b783'] and j['rows']['FF_ACTS'] == ROUTE_FF_BEFORE + ['b783']
                 and j['rows']['PUSHTO_ACTS'] == ['b774'] and 'b783' not in j['rows']['RDELETE_ACTS']
                 and 'b783' not in j['rows']['NAMED_CONFLICTS'] and 'b783' not in j['rows']['FORCED_DELETES'] and j['rows']['NOCOMMIT_ACTS'] == ['b783']
                 and j['kernels'] == ROUTE_KERNELS and j['step'] == ROUTE_KERNELS and ver == ROUTE_VERSION)
        L.append('    %s: %s' % (name, 'THE FAULT READ' if fault else ('CLEAN' if clean else 'NEITHER: NOT CLEAN AND NO FAULT READ')))
        res[name] = 'FAULT' if fault else ('CLEAN' if clean else 'NEITHER')
    return L, res.get('BEFORE') == 'FAULT' and res.get('AFTER') == 'CLEAN'


CONTROLS = dict(ROUTE=control_route)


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
            'b783 -- THE PLANTED CONTROL OF THE KERNEL ROUTE, (R393)(2), appended by tools/b783_repair_controls.py --bank' + NL + NL)
        with open(BANK + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(prior.rstrip(NL) + NL + NL + NL.join(L))
        os.replace(BANK + '.tmp', BANK)
        print('appended to data/b783_repair_controls.txt')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main(sys.argv[1:])
