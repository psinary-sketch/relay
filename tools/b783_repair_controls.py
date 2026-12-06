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
  python -X utf8 -u tools/b783_repair_controls.py PUSH <before> <after|WORKTREE> [--bank]
  python -X utf8 -u tools/b783_repair_controls.py PUSH7 <before> <after|WORKTREE> [--bank]

(R393) names no repair key; the key is the row's name in the price table ((2) route). b783, Component 5 (the Edit tool, 2026-12-06): key PUSH,
the second repair, v1.40.6, on the author's answers of 2026-12-06T19:55:19Z and 20:04:17Z (data/b783_amendments.json row 2; defects (u), (v)):
tools/standing/pushcheck.py reading the act's own face apart before its lock, and tools/standing/standingdry.py appending its reading and its
check reading the last reading, each probed in its own interpreter over fixtures alone (no git command, no bank read).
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


# ================================================================================ [PUSH] THE PUSHED-BANK RULE AND THE STANDING DRY, v1.40.6
PUSH_PATHS = ('tools/standing/pushcheck.py', 'tools/standing/standingdry.py', 'tools/standing/VERSION')
PUSH_VERSION = 'v1.40.6'
PUSH_PROBE = r'''
import ast, json, os, sys
snap = sys.argv[1]
S = os.path.join(snap, 'tools', 'standing')
def load(name):
    p = os.path.join(S, name)
    src = open(p, encoding='utf-8').read()
    ns = dict(__file__=p, __name__='probe_' + name[:-3])
    exec(compile(src, p, 'exec'), ns)
    return ns, ast.parse(src)
class R(object):
    def __init__(s, rc=0, out=''):
        s.returncode, s.stdout = rc, out
FIX = {}
def fake_git(repo, *a):
    if a and a[0] == 'rev-parse':
        return R(0, 'x')
    if a and a[0] == 'diff':
        return R(0, '\n'.join('%s\t%s' % sp for sp in FIX['status']))
    return R(1, '')
class FakeSP(object):
    @staticmethod
    def run(cmd, **k):
        rev, path = cmd[4].split(':', 1)
        return R(0, FIX['blobs'].get((rev, path), b''))
pc, _pt = load('pushcheck.py')
pc['_git'] = fake_git
pc['subprocess'] = FakeSP
F = 'data/b783_registration_2026-12-05.txt'
LOCK = b'\n=====\n### THE REGISTRATION LOCK (emitted by tools/reg_seal.py; do not retype).\n### bytes locked : 1\n=====\n'
P1, P2 = b'the face as pushed\nrow\n', b'the face written again\nrow\n'
E = 'data/b783_events.txt'
CASES = [('face_rewritten_unlocked', 'b783', [('M', F)], {('B', F): P1, ('H', F): P2}),
         ('face_locked_appended', 'b783', [('M', F)], {('B', F): P2, ('H', F): P2 + LOCK}),
         ('face_locked_rewritten', 'b783', [('M', F)], {('B', F): P1, ('H', F): P2 + LOCK}),
         ('face_pushed_locked_unlocked_now', 'b783', [('M', F)], {('B', F): P1 + LOCK, ('H', F): P2}),
         ('face_deleted', 'b783', [('D', F)], {('B', F): P1}),
         ('suffixed_face_rewritten', 'b783', [('M', 'data/b783_registration_2026-12-05_2.txt')], {('B', 'data/b783_registration_2026-12-05_2.txt'): P1, ('H', 'data/b783_registration_2026-12-05_2.txt'): P2}),
         ('another_acts_face', 'b784', [('M', F)], {('B', F): P1, ('H', F): P2}),
         ('bank_rewritten', 'b783', [('M', E)], {('B', E): P1, ('H', E): P2}),
         ('bank_appended', 'b783', [('M', E)], {('B', E): P1, ('H', E): P1 + b'one more row\n'})]
push = {}
for name, act, st, blobs in CASES:
    FIX['status'], FIX['blobs'] = st, blobs
    got = pc['rewritten']('R', act, 'B', 'H')
    push[name] = st[0][1] in got
sd, st_tree = load('standingdry.py')
H = lambda t: 'b783 -- (R358)(3)(viii): THE RECORD`S DRY COMPOSITION RUN OVER THE STANDING REPAIR (%s)\n' % t
def rd(t, rows, foot):
    return (H(t) + '\n## THE STANDING FILES THE DRY RAN OVER (differing from HEAD or new), sha256 of the LF bytes\n' + ''.join('  %s sha256 %s\n' % r for r in rows)
            + '\n### ### **THE STANDING DRY: %s ; FILES %d ; COMPOSITIONS 2 (the compile of every render among them).**\n' % (foot, len(rows)))
X, Y, A, B, C = 'tools/standing/x.py', 'tools/standing/y.py', 'a' * 64, 'b' * 64, 'c' * 64
DRY = 'data/b783_standing_dry.txt'
SD_CASES = [('last_not_clean_under_clean', [X, DRY], rd('t1', [(X, A)], 'CLEAN') + '\n' + rd('t2', [(X, B)], 'NOT CLEAN'), {X: B}),
            ('last_pending_at_staged', [X, DRY], rd('t1', [(X, A)], 'CLEAN') + '\n' + rd('t2', [(X, B)], 'PENDING'), {X: B}),
            ('staged_sha_in_first_alone', [X, DRY], rd('t1', [(X, B)], 'CLEAN') + '\n' + rd('t2', [(X, C)], 'CLEAN'), {X: B}),
            ('file_in_first_alone', [X, Y, DRY], rd('t1', [(X, A), (Y, A)], 'CLEAN') + '\n' + rd('t2', [(X, B)], 'CLEAN'), {X: B, Y: A}),
            ('one_reading_clean', [X, DRY], rd('t1', [(X, B)], 'CLEAN'), {X: B}),
            ('no_dry_staged', [X], '', {X: B})]
dry = dict((n, sd['check'](names, txt, sha) is not None) for n, names, txt, sha in SD_CASES)
ap = sd.get('appended')
app = None if ap is None else [ap(b'', b'N\n') == b'N\n', ap(b'P\n', b'N\n') == b'P\n\nN\n', ap(b'P', b'N\n').startswith(b'P'), ap(b'P\n', b'N\n').startswith(b'P\n')]
run_calls = any(isinstance(c, ast.Call) and getattr(c.func, 'id', '') == 'appended' for n in st_tree.body if isinstance(n, ast.FunctionDef) and n.name == 'run' for c in ast.walk(n))
print(json.dumps(dict(push=push, dry=dry, appended=app, run_calls=run_calls, face_apart='face_apart' in pc, last_reading='last_reading' in sd)))
'''
PUSH_WANT = dict(face_rewritten_unlocked=False, face_locked_appended=False, face_locked_rewritten=True, face_pushed_locked_unlocked_now=True,
                 face_deleted=True, suffixed_face_rewritten=True, another_acts_face=True, bank_rewritten=True, bank_appended=False)
DRY_WANT = dict(last_not_clean_under_clean=True, last_pending_at_staged=False, staged_sha_in_first_alone=True, file_in_first_alone=True,
                one_reading_clean=False, no_dry_staged=True)


def control_push(before, after):
    """v1.40.6, the author's answers of 2026-12-06 (data/b783_amendments.json row 2): tools/standing/pushcheck.py's rewritten() over nine fixture
    cases, its git calls served by the probe's fixtures (a face rewritten while unlocked; a locked face appended to its pushed form; a locked
    face over another pushed form; a pushed locked face now unlocked; the face removed; a suffixed face rewritten; another act's face; an act
    bank rewritten; an act bank appended), and tools/standing/standingdry.py's check() over six fixture banks with appended() and run()'s call
    of it read. FAULT: the face rewritten while unlocked refused, and a dry bank whose last reading is NOT CLEAN beneath a CLEAN one read
    passing, no appended(). CLEAN: the face rewritten while unlocked and the locked face appended read apart, the five others refused and the
    bank appended passing (PUSH_WANT); the dry's six as DRY_WANT, appended() leaving the bank a prefix, run() calling it; VERSION v1.40.6."""
    L, res = [], {}
    for name, rev, got, j, ver in two_revisions(PUSH_PATHS, before, after, PUSH_PROBE, 'b783push_'):
        if 'error' in j:
            L.append('  %s (%s): THE PROBE FAILED: %s' % (name, rev[:8], j['error']))
            res[name] = None
            continue
        rr = lambda v: 'REFUSED' if v else 'CLEAR'
        L.append('  %s (relay %s, VERSION %s): the files %s' % (name, rev[:8], ver, ', '.join('%s %s' % (p, 'present' if ok else 'ABSENT') for p, ok in got)))
        L.append('    (push)     pushcheck.rewritten: %s ; face_apart %s' % (' ; '.join('%s %s' % (k, rr(j['push'].get(k))) for k in PUSH_WANT), j['face_apart']))
        L.append('    (dry)      standingdry.check: %s ; last_reading %s' % (' ; '.join('%s %s' % (k, rr(j['dry'].get(k))) for k in DRY_WANT), j['last_reading']))
        L.append('    (append)   appended(): %s ; run() calls it %s' % ('ABSENT' if j['appended'] is None else j['appended'], j['run_calls']))
        fault = j['push'].get('face_rewritten_unlocked') is True and j['dry'].get('last_not_clean_under_clean') is False and j['appended'] is None
        clean = (j['push'] == PUSH_WANT and j['dry'] == DRY_WANT and j['appended'] == [True, True, True, True] and j['run_calls']
                 and j['face_apart'] and j['last_reading'] and ver == PUSH_VERSION)
        L.append('    %s: %s' % (name, 'THE FAULT READ' if fault else ('CLEAN' if clean else 'NEITHER: NOT CLEAN AND NO FAULT READ')))
        res[name] = 'FAULT' if fault else ('CLEAN' if clean else 'NEITHER')
    return L, res.get('BEFORE') == 'FAULT' and res.get('AFTER') == 'CLEAN'


# ================================================================================ [PUSH7] THE BANKS WRITTEN WHOLE BEFORE THE LOCK, v1.40.7
# ### b783, Component 5 (the Edit tool, 2026-12-06): the third repair, on the author's answer of 2026-12-06T21:30:23.648Z (data/b783_amendments.json
# ### row 3, condition one): pushcheck reads apart, while the act's face carries no lock block, the banks data/b783_whole_banks.json lists (written
# ### by tools/b783_wholebanks.py from the tools' routes); events, defects and author answers stay under the rule, a planted rewrite of each shown
# ### refused. Committed before the repair is written.
PUSH7_PATHS = ('tools/standing/pushcheck.py', 'tools/standing/VERSION')
PUSH7_VERSION = 'v1.40.7'
PUSH7_PROBE = r'''
import json, os, sys
snap = sys.argv[1]
S = os.path.join(snap, 'tools', 'standing')
p = os.path.join(S, 'pushcheck.py')
pc = dict(__file__=p, __name__='probe_pushcheck')
exec(compile(open(p, encoding='utf-8').read(), p, 'exec'), pc)
class R(object):
    def __init__(s, rc=0, out=''):
        s.returncode, s.stdout = rc, out
FIX = {}
def fake_git(repo, *a):
    if a and a[0] == 'rev-parse':
        return R(0, 'x')
    if a and a[0] == 'diff':
        return R(0, '\n'.join('%s\t%s' % sp for sp in FIX['status']))
    if a and a[0] == 'ls-tree':
        rev = [x for x in a[1:] if not x.startswith('-') and x != 'data/'][0]
        return R(0, '\n'.join(sorted(q for r_, q in FIX['blobs'] if r_ == rev)))
    return R(1, '')
class FakeSP(object):
    @staticmethod
    def run(cmd, **k):
        rev, path = cmd[4].split(':', 1)
        b = FIX['blobs'].get((rev, path))
        return R(0 if b is not None else 128, b if b is not None else b'')
pc['_git'] = fake_git
pc['subprocess'] = FakeSP
F = 'data/b783_registration_2026-12-05.txt'
J = 'data/b783_whole_banks.json'
W, U = 'data/b783_reg_gate.txt', 'data/b783_second_cut.txt'
E, DF, AA = 'data/b783_events.txt', 'data/b783_defects.txt', 'data/b783_author_answers.txt'
LOCK = b'\n=====\n### THE REGISTRATION LOCK (emitted by tools/reg_seal.py; do not retype).\n### bytes locked : 1\n=====\n'
P1, P2 = b'the bank as pushed\nrow\n', b'the bank written again\nrow\n'
LIST = json.dumps(dict(whole=[W, E, DF, AA, 'data/b784_reg_gate.txt', 'data/b783_x/y.txt'])).encode('utf-8')   # ### the three planted in the list
def fx(st, extra, fb=P1, fh=P2, lst=LIST):
    b = {('B', F): fb, ('H', F): fh}
    if lst is not None:
        b[('H', J)] = lst
    b.update(extra)
    return st, b
CASES = [('listed_rewritten_unlocked', 'b783', fx([('M', W)], {('B', W): P1, ('H', W): P2})),
         ('listed_appended_unlocked', 'b783', fx([('M', W)], {('B', W): P1, ('H', W): P1 + b'more\n'})),
         ('listed_rewritten_head_locked', 'b783', fx([('M', W)], {('B', W): P1, ('H', W): P2}, fh=P2 + LOCK)),
         ('listed_rewritten_base_locked', 'b783', fx([('M', W)], {('B', W): P1, ('H', W): P2}, fb=P1 + LOCK, fh=P1 + LOCK)),
         ('listed_deleted', 'b783', fx([('D', W)], {('B', W): P1})),
         ('listed_no_list_at_head', 'b783', fx([('M', W)], {('B', W): P1, ('H', W): P2}, lst=None)),
         ('unlisted_rewritten', 'b783', fx([('M', U)], {('B', U): P1, ('H', U): P2})),
         ('events_planted_rewritten', 'b783', fx([('M', E)], {('B', E): P1, ('H', E): P2})),
         ('defects_planted_rewritten', 'b783', fx([('M', DF)], {('B', DF): P1, ('H', DF): P2})),
         ('answers_planted_rewritten', 'b783', fx([('M', AA)], {('B', AA): P1, ('H', AA): P2})),
         ('events_appended', 'b783', fx([('M', E)], {('B', E): P1, ('H', E): P1 + b'one more row\n'})),
         ('another_acts_bank', 'b784', fx([('M', 'data/b784_reg_gate.txt')], {('B', 'data/b784_reg_gate.txt'): P1, ('H', 'data/b784_reg_gate.txt'): P2}))]
push = {}
for name, act, (st, blobs) in CASES:
    FIX['status'], FIX['blobs'] = st, blobs
    push[name] = st[0][1] in pc['rewritten']('R', act, 'B', 'H')
OF = {('B', F): P1, ('H', F): P2}
OLD = [('face_rewritten_unlocked', [('M', F)], {('B', F): P1, ('H', F): P2}),
       ('face_locked_rewritten', [('M', F)], {('B', F): P1, ('H', F): P2 + LOCK}),
       ('bank_rewritten', [('M', E)], {('B', E): P1, ('H', E): P2})]
old = {}
for name, st, blobs in OLD:
    FIX['status'], FIX['blobs'] = st, blobs
    old[name] = st[0][1] in pc['rewritten']('R', 'b783', 'B', 'H')
print(json.dumps(dict(push=push, old=old, whole_listed='whole_listed' in pc, face_locked='face_locked' in pc, never_apart='never_apart' in pc)))
'''
PUSH7_WANT = dict(listed_rewritten_unlocked=False, listed_appended_unlocked=False, listed_rewritten_head_locked=True, listed_rewritten_base_locked=True,
                  listed_deleted=True, listed_no_list_at_head=True, unlisted_rewritten=True, events_planted_rewritten=True, defects_planted_rewritten=True,
                  answers_planted_rewritten=True, events_appended=False, another_acts_bank=True)
PUSH7_OLD_WANT = dict(face_rewritten_unlocked=False, face_locked_rewritten=True, bank_rewritten=True)


def control_push7(before, after):
    """v1.40.7, the author's answer of 2026-12-06T21:30:23.648Z (data/b783_amendments.json row 3): tools/standing/pushcheck.py's rewritten() over
    twelve fixture cases, its git calls served by the probe's fixtures, the act's list at the head holding a listed bank, the three banks under the
    rule planted in it, another act's bank and a path outside data/<act>_*.txt: a listed bank rewritten while the face is unlocked, appended, rewritten
    with the face locked at the head, with it locked at the base, removed, rewritten with no list at the head; an unlisted bank rewritten; the events,
    the defects and the author answers each rewritten though planted in the list; the events appended; another act's bank. Beside them three of
    v1.40.6's cases (the face rewritten while unlocked, the face locked over another pushed form, a bank rewritten). FAULT: the listed bank rewritten
    while the face is unlocked refused. CLEAN: that bank and the appends read apart or passing, the ten others refused (PUSH7_WANT), v1.40.6's three as
    they were (PUSH7_OLD_WANT), whole_listed, face_locked and never_apart present; VERSION v1.40.7."""
    L, res = [], {}
    for name, rev, got, j, ver in two_revisions(PUSH7_PATHS, before, after, PUSH7_PROBE, 'b783push7_'):
        if 'error' in j:
            L.append('  %s (%s): THE PROBE FAILED: %s' % (name, rev[:8], j['error']))
            res[name] = None
            continue
        rr = lambda v: 'REFUSED' if v else 'CLEAR'
        L.append('  %s (relay %s, VERSION %s): the files %s' % (name, rev[:8], ver, ', '.join('%s %s' % (p, 'present' if ok else 'ABSENT') for p, ok in got)))
        L.append('    (push7)    pushcheck.rewritten: %s' % ' ; '.join('%s %s' % (k, rr(j['push'].get(k))) for k in PUSH7_WANT))
        L.append('    (v1.40.6)  %s ; whole_listed %s, face_locked %s, never_apart %s' % (
            ' ; '.join('%s %s' % (k, rr(j['old'].get(k))) for k in PUSH7_OLD_WANT), j['whole_listed'], j['face_locked'], j['never_apart']))
        fault = j['push'].get('listed_rewritten_unlocked') is True
        clean = (j['push'] == PUSH7_WANT and j['old'] == PUSH7_OLD_WANT and j['whole_listed'] and j['face_locked'] and j['never_apart']
                 and ver == PUSH7_VERSION)
        L.append('    %s: %s' % (name, 'THE FAULT READ' if fault else ('CLEAN' if clean else 'NEITHER: NOT CLEAN AND NO FAULT READ')))
        res[name] = 'FAULT' if fault else ('CLEAN' if clean else 'NEITHER')
    return L, res.get('BEFORE') == 'FAULT' and res.get('AFTER') == 'CLEAN'


CONTROLS = dict(ROUTE=control_route, PUSH=control_push, PUSH7=control_push7)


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
