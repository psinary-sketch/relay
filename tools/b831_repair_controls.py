# -*- coding: utf-8 -*-
"""b831, (R441)(2), (4), (5), (14): THE PLANTED CONTROL OF THE KERNEL ROUTE FOR b831 (key ROUTE), carried from
tools/b830_repair_controls.py (b830's tool as b830 left it, itself b829's, b825's, b813's, b810's and b808's carried with their openings added)
by (R441)(2)(ee) (b830's tools are this act's, under this act's name; scratch mk_rc831.py), b830's being the route in one kernel,
SIDE-explicit-formula, as this act's: its frame carried whole (git, snapshot, probe, version_of, two_revisions, main); its ROUTE probe of
commit.py's pure tables and refusals set to b831 and the one kernel, the branch of the build push-b829-psi continued (CONTINUED_BRANCHES,
v1.40.25, b831's row added at v1.40.26), with nocommit_refusal and NOCOMMIT_ACTS read
beside them as b783 left them, the step route's kernels of tools/standing/fold/record.tpl, and the openings b785, b791, b793, b797, b798, b799, b801, b802, b804, b805, b807, b808, b810, b813, b825, b829 and b830 made
read unmoved. The control is committed before its first run. It reads the fault at the commit before the repair and reads clean at
the repair's commit, both printed. Read-only over the relay: each revision's files are taken by `git show <rev>:<path>` into a scratch folder
of the system's temporary directory (removed after), and each revision is probed in its own interpreter (`python -I`), so no module of one
revision is read by the other; the probe executes the standing tool's pure tables and functions apart, runs no git command and prints one
JSON line; it writes nothing outside its own snapshot folder. AFTER may be the word WORKTREE: the working tree's copies are read in place of a
commit's, for the reading before the repair's commit; that reading is printed and never banked. --bank appends the reading to
data/b831_repair_controls.txt beneath a head naming the key and both commits; nothing else is written. The repair's commit must have the
commit before it as its first parent, read and printed.

  python -X utf8 -u tools/b831_repair_controls.py ROUTE <before> <after|WORKTREE> [--bank]

(R441) names no repair key; the key is the row's name in the price table ((2) route).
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
ACT = 'b831'
BANK = os.path.join(D, 'b831_repair_controls.txt')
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


# ================================================================================ [ROUTE] THE KERNEL ROUTE FOR b831
ROUTE_PATHS = ('tools/standing/commit.py', 'tools/standing/fold/record.tpl', 'tools/standing/VERSION')
ROUTE_VERSION = 'v1.40.26'
ROUTE_PROBE = r'''
import ast, json, os, re, sys
snap = sys.argv[1]
src = open(os.path.join(snap, 'tools', 'standing', 'commit.py'), encoding='utf-8').read()
want = ('KERNELS', 'KERNEL_ACTS', 'NAMED_CONFLICTS', 'FF_ACTS', 'PUSHTO_ACTS', 'RDELETE_ACTS', 'FORCED_DELETES', 'NOCOMMIT_ACTS', 'repo_refusal',
        'push_branch_ok', 'kernel_branch_refusal', 'merge_branch_refusal', 'conflict_refusal', 'ff_refusal', 'pushto_refusal', 'pushto_name_refusal',
        'rdelete_refusal', 'forced_name', 'kernel_delete_args', 'nocommit_refusal', 'CONTINUED_BRANCHES')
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
    open=[none(ns['repo_refusal'](k, 'b831')) for k in FOUR],
    ff=[none(ns['ff_refusal'](k, 'b831')) for k in FOUR],
    pushto=[none(ns['pushto_refusal'](k, 'b831')) for k in FOUR],
    nocommit=None if nc is None else dict(ef=[none(nc(EF, 'b831', v)) for v in ('add', 'restore', 'merge', 'commit')],
                                          fd_b783=none(nc(FD, 'b783', 'commit'))),
    calls=calls,
    closed_m24=[none(ns['repo_refusal'](M24, 'b831')), none(ns['ff_refusal'](M24, 'b831')), none(ns['pushto_refusal'](M24, 'b831'))],
    planted=[none(with_kernels(planted, lambda: ns['repo_refusal'](PLANT, 'b831'))), none(with_kernels(planted, lambda: ns['ff_refusal'](PLANT, 'b831'))),
             none(with_kernels(planted, lambda: ns['pushto_refusal'](PLANT, 'b831'))), none(ns['repo_refusal'](PLANT, 'b831'))],
    b785=[none(ns['repo_refusal'](k, 'b785')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b785')) for k in THREE],
    b791=[none(ns['repo_refusal'](k, 'b791')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b791')) for k in FOUR],
    b793=[none(ns['repo_refusal'](k, 'b793')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b793')) for k in FOUR],
    b797=[none(ns['repo_refusal'](k, 'b797')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b797')) for k in FOUR],
    b798=[none(ns['repo_refusal'](k, 'b798')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b798')) for k in FOUR],
    b799=[none(ns['repo_refusal'](k, 'b799')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b799')) for k in FOUR],
    b801=[none(ns['repo_refusal'](k, 'b801')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b801')) for k in FOUR],
    b802=[none(ns['repo_refusal'](k, 'b802')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b802')) for k in FOUR],
    b804=[none(ns['repo_refusal'](k, 'b804')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b804')) for k in FOUR],
    b805=[none(ns['repo_refusal'](k, 'b805')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b805')) for k in FOUR],
    b807=[none(ns['repo_refusal'](k, 'b807')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b807')) for k in FOUR],
    b808=[none(ns['repo_refusal'](k, 'b808')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b808')) for k in FOUR],
    b810=[none(ns['repo_refusal'](k, 'b810')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b810')) for k in FOUR],
    b813=[none(ns['repo_refusal'](k, 'b813')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b813')) for k in FOUR],
    b825=[none(ns['repo_refusal'](k, 'b825')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b825')) for k in FOUR],
    b829=[none(ns['repo_refusal'](k, 'b829')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b829')) for k in FOUR],
    b830=[none(ns['repo_refusal'](k, 'b830')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b830')) for k in FOUR],
    other=[none(ns['repo_refusal'](k, a)) for a in ('b828', 'b832') for k in FOUR] + [none(ns['ff_refusal'](k, a)) for a in ('b828', 'b832') for k in FOUR],
    branch=[none(ns['kernel_branch_refusal']('b831', 'push-b829-psi')), none(ns['merge_branch_refusal']('b831', 'push-b829-psi')),
            none(ns['kernel_branch_refusal']('b831', 'push-b770-proof')), none(ns['kernel_branch_refusal']('b831', 'main')),
            none(ns['merge_branch_refusal']('b831', 'main')), none(ns['merge_branch_refusal']('b831', 'derivative-engine')),
            none(ns['kernel_branch_refusal']('b831', 'push-b785-barrier')), none(ns['merge_branch_refusal']('b829', 'push-b829-psi')),
            none(ns['merge_branch_refusal']('b832', 'push-b829-psi')), none(ns['kernel_branch_refusal']('b831', 'push-b831-psi'))],
    continued=dict((a, list(v)) for a, v in sorted(ns.get('CONTINUED_BRANCHES', {}).items())),
    named=[none(ns['conflict_refusal']('b831', EF, ['print_targets.txt']))],
    holds=[none(ns['rdelete_refusal'](EF, 'b831', 'push-b770-proof', kept=())), none(ns['rdelete_refusal'](EF, 'b831', 'push-b785-barrier', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b829-psi', kept=())), none(ns['rdelete_refusal'](EF, 'b831', 'push-b797-tier1', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b798-tier1b', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b799-tier1c', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b801-tier1d', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b802-tier1e', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b804-iface', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b805-t2', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b807-t3', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b808-lead', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b810-source', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b813-criterion', kept=())),
           none(ns['rdelete_refusal'](EF, 'b831', 'push-b825-field', kept=()))],
    forced=[ns['forced_name'](k, 'b831', n) for k, n in ((EF, 'push-b770-proof'), (EF, 'push-b785-barrier'), (EF, 'main'))],
    deletes=[da(EF, 'b831', 'push-b770-proof', True)[0] is not None, da(EF, 'b831', 'push-b785-barrier', True)[0] is not None,
             da(EF, 'b831', 'push-b829-psi', False)[1]],
    rows=dict((t, sorted(ns.get(t, {}))) for t in ('KERNEL_ACTS', 'FF_ACTS', 'PUSHTO_ACTS', 'RDELETE_ACTS', 'NAMED_CONFLICTS', 'FORCED_DELETES', 'NOCOMMIT_ACTS')),
    b831_rows=dict((t, sorted(ns.get(t, {}).get('b831', ()))) for t in ('KERNEL_ACTS', 'FF_ACTS', 'PUSHTO_ACTS', 'NOCOMMIT_ACTS')),
    kernels=sorted(ns['KERNELS']), step=step)
print(json.dumps(out))
'''
ROUTE_ROWS_BEFORE = ['b757', 'b758', 'b759', 'b763', 'b764', 'b765', 'b766', 'b767', 'b768', 'b770', 'b774', 'b783', 'b785', 'b791', 'b793', 'b797', 'b798', 'b799', 'b801', 'b802', 'b804', 'b805', 'b807', 'b808', 'b810', 'b813', 'b825', 'b829', 'b830']
ROUTE_FF_BEFORE = ['b758', 'b759', 'b763', 'b764', 'b765', 'b766', 'b767', 'b768', 'b770', 'b774', 'b783', 'b785', 'b791', 'b793', 'b797', 'b798', 'b799', 'b801', 'b802', 'b804', 'b805', 'b807', 'b808', 'b810', 'b813', 'b825']
ROUTE_ONE = ['SIDE-explicit-formula']
ROUTE_KERNELS = ['SIDE-dirichlet-mod-24', 'SIDE-explicit-formula', 'SIDE-fano-darkness', 'SIDE-kernel', 'SIDE-lv-conservation']


def control_route(before, after):
    """(R441)(2) the kernel route for b831, read in each revision by commit.py's pure refusals (its tables and refusal functions executed
    apart, nothing written, no git command run), by an AST read of write_route and run for their call of nocommit_refusal, and by
    record.tpl's STEP_REPOS. FAULT: repo_refusal refuses SIDE-explicit-formula for b831 (no act's row), so each kernel write of (4) and (5)
    is refused before anything is read. CLEAN: SIDE-explicit-formula opened for b831 in KERNEL_ACTS alone, FF_ACTS naming no b831 and ff refused at the four
    ((R441)(2): "main is not written at this act and no tag is cut at it"), SIDE-kernel,
    SIDE-lv-conservation and SIDE-fano-darkness refused there ((2) "It writes, builds and prints in SIDE-explicit-formula and in no other
    kernel"); the push to a named branch refused at the four; SIDE-explicit-formula refused none of the add, the restore, the merge and the
    commit for b831, SIDE-fano-darkness still refused a commit for b783, write_route and run each calling the refusal; THE PLANTED KERNEL:
    SIDE-dirichlet-mod-24 refused for b831 in the three tables, and a planted kernel's name (SIDE-cosmo, added to the kernels in the probe
    alone) refused for b831 in the three and refused as no repository without the plant; b785's, b791's, b793's, b797's, b798's, b799's, b801's, b802's, b804's, b805's, b807's, b808's, b810's, b813's, b825's, b829's and b830's openings unmoved; b828
    and b832 refused at the four; push-b829-psi refused as a branch to cut and admitted as HEAD for a commit for b831 (CONTINUED_BRANCHES, b830's row beside it) and for b829, refused as HEAD for b832, push-b831-psi admitted as a branch to cut, push-b770-proof, main,
    derivative-engine and push-b785-barrier refused; no conflicted merge named; the removal at a remote refused for push-b770-proof,
    push-b785-barrier, push-b829-psi, push-b797-tier1, push-b798-tier1b, push-b799-tier1c, push-b801-tier1d, push-b802-tier1e, push-b804-iface, push-b805-t2, push-b807-t3, push-b808-lead, push-b810-source, push-b813-criterion and push-b825-field ((14): "no kernel branch is removed"), none forced; the local delete of push-b770-proof and of
    push-b785-barrier refused and of push-b829-psi refused, the continued branch never deleted; the only rows added b831's; the kernels five and the step route's kernels
    the same five; VERSION v1.40.26."""
    L, res = [], {}
    for name, rev, got, j, ver in two_revisions(ROUTE_PATHS, before, after, ROUTE_PROBE, 'b831route_'):
        if 'error' in j:
            L.append('  %s (%s): THE PROBE FAILED: %s' % (name, rev[:8], j['error']))
            res[name] = None
            continue
        nn = lambda v: 'None' if v else 'REFUSED'   # noqa: E731
        L.append('  %s (relay %s, VERSION %s): the files %s' % (name, rev[:8], ver, ', '.join('%s %s' % (p, 'present' if ok else 'ABSENT') for p, ok in got)))
        L.append('    (open)     repo_refusal for b831: SIDE-explicit-formula %s, SIDE-kernel %s, SIDE-lv-conservation %s, SIDE-fano-darkness %s' % tuple(nn(v) for v in j['open']))
        L.append('    (ff)       ff_refusal for b831 at the four: %s ; (pushto) pushto_refusal for b831 at the four: %s' % (
            ' '.join(nn(v) for v in j['ff']), ' '.join(nn(v) for v in j['pushto'])))
        nc = j['nocommit']
        L.append('    (nocommit) %s ; write_route calls it %s, run calls it %s' % (
            'nocommit_refusal ABSENT' if nc is None else 'SIDE-explicit-formula for b831, add restore merge commit: %s ; SIDE-fano-darkness for b783, commit %s' % (
                ' '.join(nn(v) for v in nc['ef']), nn(nc['fd_b783'])),
            j['calls'].get('write_route', False), j['calls'].get('run', False)))
        L.append('    (closed)   SIDE-dirichlet-mod-24 for b831: repo %s, ff %s, pushto %s' % tuple(nn(v) for v in j['closed_m24']))
        L.append('    (planted)  THE PLANTED KERNEL SIDE-cosmo for b831, added to the kernels in the probe: repo %s, ff %s, pushto %s ; without '
                 'the plant: %s' % tuple(nn(v) for v in j['planted']))
        L.append('    (b785)     repo at the four %s ; ff at the three %s' % (' '.join(nn(v) for v in j['b785'][:4]), ' '.join(nn(v) for v in j['b785'][4:7])))
        L.append('    (b791)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b791'][:4]), ' '.join(nn(v) for v in j['b791'][4:8])))
        L.append('    (b793)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b793'][:4]), ' '.join(nn(v) for v in j['b793'][4:8])))
        L.append('    (b797)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b797'][:4]), ' '.join(nn(v) for v in j['b797'][4:8])))
        L.append('    (b798)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b798'][:4]), ' '.join(nn(v) for v in j['b798'][4:8])))
        L.append('    (b799)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b799'][:4]), ' '.join(nn(v) for v in j['b799'][4:8])))
        L.append('    (b801)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b801'][:4]), ' '.join(nn(v) for v in j['b801'][4:8])))
        L.append('    (b802)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b802'][:4]), ' '.join(nn(v) for v in j['b802'][4:8])))
        L.append('    (b804)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b804'][:4]), ' '.join(nn(v) for v in j['b804'][4:8])))
        L.append('    (b805)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b805'][:4]), ' '.join(nn(v) for v in j['b805'][4:8])))
        L.append('    (b807)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b807'][:4]), ' '.join(nn(v) for v in j['b807'][4:8])))
        L.append('    (b808)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b808'][:4]), ' '.join(nn(v) for v in j['b808'][4:8])))
        L.append('    (b810)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b810'][:4]), ' '.join(nn(v) for v in j['b810'][4:8])))
        L.append('    (b813)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b813'][:4]), ' '.join(nn(v) for v in j['b813'][4:8])))
        L.append('    (b825)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b825'][:4]), ' '.join(nn(v) for v in j['b825'][4:8])))
        L.append('    (b829)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b829'][:4]), ' '.join(nn(v) for v in j['b829'][4:8])))
        L.append('    (b830)     repo at the four %s ; ff at the four %s' % (' '.join(nn(v) for v in j['b830'][:4]), ' '.join(nn(v) for v in j['b830'][4:8])))
        L.append('    (other)    b828 and b832 at the four, repo then ff: %s' % ' '.join(nn(v) for v in j['other']))
        L.append('    (branch)   push-b829-psi as branch %s, as HEAD %s ; push-b770-proof %s ; main as branch %s, as HEAD %s ; '
                 'derivative-engine as HEAD %s ; push-b785-barrier %s ; push-b829-psi as HEAD for b829 %s, for b832 %s ; push-b831-psi as branch %s' % tuple(nn(v) for v in j['branch']))
        L.append('    (continued) CONTINUED_BRANCHES %s' % (j.get('continued') or 'ABSENT'))
        L.append('    (named)    print_targets.txt in a conflicted merge for b831: %s ; (holds) rdelete push-b770-proof %s, push-b785-barrier %s, '
                 'push-b829-psi %s, push-b797-tier1 %s, push-b798-tier1b %s, push-b799-tier1c %s, push-b801-tier1d %s, push-b802-tier1e %s, push-b804-iface %s, push-b805-t2 %s, push-b807-t3 %s, push-b808-lead %s, push-b810-source %s, push-b813-criterion %s, push-b825-field %s' % ((' '.join(nn(v) for v in j['named']),) + tuple(nn(v) for v in j['holds'])))
        L.append('    (deletes)  forced %s ; the local delete of push-b770-proof refused %s, of push-b785-barrier refused %s ; of push-b829-psi %s' % (
            j['forced'], j['deletes'][0], j['deletes'][1], ' '.join(j['deletes'][2] or ['REFUSED'])))
        L.append('    (rows)     %s ; b831: %s' % (' ; '.join('%s %s' % (t, ', '.join(v) or 'none') for t, v in sorted(j['rows'].items())),
                                                  ' ; '.join('%s %s' % (t, ', '.join(v) or 'none') for t, v in sorted(j['b831_rows'].items()))))
        L.append('    (kernels)  commit.py %s ; record.tpl STEP_REPOS %s ; equal %s' % (', '.join(j['kernels']), ', '.join(j['step'] or ['NOT READ']),
                                                                                    j['kernels'] == j['step']))
        fault = not j['open'][0]
        clean = (j['open'] == [True, False, False, False] and j['ff'] == [False, False, False, False] and not any(j['pushto'])
                 and nc is not None and all(nc['ef']) and nc['fd_b783'] is False
                 and j['calls'].get('write_route') and j['calls'].get('run')
                 and not any(j['closed_m24']) and not any(j['planted'])
                 and j['b785'] == [True, True, True, False, True, True, True] and not any(j['other'])
                 and j['b791'] == [True, False, False, False, True, False, False, False]
                 and j['b793'] == [True, True, True, False, True, True, True, False]
                 and j['b797'] == [True, False, False, False, True, False, False, False]
                 and j['b798'] == [True, False, False, False, True, False, False, False]
                 and j['b799'] == [True, False, False, False, True, False, False, False]
                 and j['b801'] == [True, False, False, False, True, False, False, False]
                 and j['b802'] == [True, False, False, False, True, False, False, False]
                 and j['b804'] == [True, False, False, False, True, False, False, False]
                 and j['b805'] == [True, False, False, False, True, False, False, False]
                 and j['b807'] == [True, False, False, False, True, False, False, False]
                 and j['b808'] == [True, False, False, False, True, False, False, False]
                 and j['b810'] == [True, False, False, False, True, False, False, False]
                 and j['b813'] == [True, False, False, False, True, False, False, False]
                 and j['b825'] == [True, False, False, False, True, False, False, False]
                 and j['b829'] == [True, False, False, False, False, False, False, False]
                 and j['b830'] == [True, False, False, False, False, False, False, False]
                 and j['branch'] == [False, True, False, False, False, False, False, True, False, True] and j.get('continued') == {'b830': ['push-b829-psi'], 'b831': ['push-b829-psi']} and not any(j['named']) and not any(j['holds'])
                 and not any(j['forced']) and j['deletes'] == [True, True, None]
                 and j['b831_rows'] == {'KERNEL_ACTS': ROUTE_ONE, 'FF_ACTS': [], 'PUSHTO_ACTS': [], 'NOCOMMIT_ACTS': []}
                 and j['rows']['KERNEL_ACTS'] == ROUTE_ROWS_BEFORE + ['b831'] and j['rows']['FF_ACTS'] == ROUTE_FF_BEFORE
                 and j['rows']['PUSHTO_ACTS'] == ['b774'] and 'b831' not in j['rows']['RDELETE_ACTS']
                 and 'b831' not in j['rows']['NAMED_CONFLICTS'] and 'b831' not in j['rows']['FORCED_DELETES'] and j['rows']['NOCOMMIT_ACTS'] == ['b783']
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
            'b831 -- THE PLANTED CONTROL OF THE KERNEL ROUTE, (R441)(2), appended by tools/b831_repair_controls.py --bank' + NL + NL)
        with open(BANK + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(prior.rstrip(NL) + NL + NL + NL.join(L))
        os.replace(BANK + '.tmp', BANK)
        print('appended to data/b831_repair_controls.txt')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main(sys.argv[1:])

