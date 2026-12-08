# -*- coding: utf-8 -*-
"""b785, (R395)(2), (4), (5), (15): THE PLANTED CONTROL OF THE KERNEL ROUTE FOR b785 (key ROUTE), in the form of
tools/b783_repair_controls.py (its frame carried whole: git, snapshot, probe, version_of, two_revisions, main; its ROUTE probe of commit.py's
pure tables and refusals carried, set to b785 and three kernels, with nocommit_refusal and NOCOMMIT_ACTS read beside them as b783 left them,
and the step route's kernels of tools/standing/fold/record.tpl; b783's keys PUSH and PUSH7, its own repairs, not carried). The control is
committed before its first run. It reads the fault at the commit before the repair and reads clean at the repair's commit, both printed.
Read-only over the relay: each revision's files are taken by `git show <rev>:<path>` into a scratch folder of the system's temporary
directory (removed after), and each revision is probed in its own interpreter (`python -I`), so no module of one revision is read by the
other; the probe executes the standing tool's pure tables and functions apart, runs no git command and prints one JSON line; it writes
nothing outside its own snapshot folder. AFTER may be the word WORKTREE: the working tree's copies are read in place of a commit's, for the
reading before the repair's commit; that reading is printed and never banked. --bank appends the reading to data/b785_repair_controls.txt
beneath a head naming the key and both commits; nothing else is written. The repair's commit must have the commit before it as its first
parent, read and printed.

  python -X utf8 -u tools/b785_repair_controls.py ROUTE <before> <after|WORKTREE> [--bank]
  python -X utf8 -u tools/b785_repair_controls.py PUSH9 <before> <after|WORKTREE> [--bank]   (v1.40.9, amendment row 2: the removal of a probe path)

(R395) names no repair key; the key is the row's name in the price table ((2) route).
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
ACT = 'b785'
BANK = os.path.join(D, 'b785_repair_controls.txt')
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


# ================================================================================ [ROUTE] THE KERNEL ROUTE FOR b785
ROUTE_PATHS = ('tools/standing/commit.py', 'tools/standing/fold/record.tpl', 'tools/standing/VERSION')
ROUTE_VERSION = 'v1.40.8'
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
    open=[none(ns['repo_refusal'](k, 'b785')) for k in FOUR],
    ff=[none(ns['ff_refusal'](k, 'b785')) for k in FOUR],
    pushto=[none(ns['pushto_refusal'](k, 'b785')) for k in FOUR],
    nocommit=None if nc is None else dict(three=[none(nc(k, 'b785', v)) for k in THREE for v in ('add', 'restore', 'merge', 'commit')],
                                          fd_b783=none(nc(FD, 'b783', 'commit'))),
    calls=calls,
    closed_m24=[none(ns['repo_refusal'](M24, 'b785')), none(ns['ff_refusal'](M24, 'b785')), none(ns['pushto_refusal'](M24, 'b785'))],
    planted=[none(with_kernels(planted, lambda: ns['repo_refusal'](PLANT, 'b785'))), none(with_kernels(planted, lambda: ns['ff_refusal'](PLANT, 'b785'))),
             none(with_kernels(planted, lambda: ns['pushto_refusal'](PLANT, 'b785'))), none(ns['repo_refusal'](PLANT, 'b785'))],
    b783=[none(ns['repo_refusal'](k, 'b783')) for k in FOUR] + [none(ns['ff_refusal'](k, 'b783')) for k in THREE],
    other=[none(ns['repo_refusal'](k, a)) for a in ('b784', 'b786') for k in FOUR] + [none(ns['ff_refusal'](k, a)) for a in ('b784', 'b786') for k in FOUR],
    branch=[none(ns['kernel_branch_refusal']('b785', 'push-b785-tag')), none(ns['merge_branch_refusal']('b785', 'push-b785-rows')),
            none(ns['kernel_branch_refusal']('b785', 'push-b770-proof')), none(ns['kernel_branch_refusal']('b785', 'main')),
            none(ns['merge_branch_refusal']('b785', 'main')), none(ns['merge_branch_refusal']('b785', 'derivative-engine')),
            none(ns['kernel_branch_refusal']('b785', 'push-b783-rows'))],
    named=[none(ns['conflict_refusal']('b785', k, ['print_targets.txt'])) for k in THREE],
    holds=[none(ns['rdelete_refusal'](EF, 'b785', 'push-b770-proof', kept=())), none(ns['rdelete_refusal'](SK, 'b785', 'derivative-engine', kept=())),
           none(ns['rdelete_refusal'](SK, 'b785', 'phase-1.5', kept=())), none(ns['rdelete_refusal'](LV, 'b785', 'push-b785-tag', kept=()))],
    forced=[ns['forced_name'](k, 'b785', n) for k, n in ((EF, 'push-b770-proof'), (SK, 'derivative-engine'), (SK, 'phase-1.5'), (LV, 'main'))],
    deletes=[da(EF, 'b785', 'push-b770-proof', True)[0] is not None, da(SK, 'b785', 'derivative-engine', True)[0] is not None,
             da(EF, 'b785', 'push-b785-rows', False)[1]],
    rows=dict((t, sorted(ns.get(t, {}))) for t in ('KERNEL_ACTS', 'FF_ACTS', 'PUSHTO_ACTS', 'RDELETE_ACTS', 'NAMED_CONFLICTS', 'FORCED_DELETES', 'NOCOMMIT_ACTS')),
    b785_rows=dict((t, sorted(ns.get(t, {}).get('b785', ()))) for t in ('KERNEL_ACTS', 'FF_ACTS', 'PUSHTO_ACTS', 'NOCOMMIT_ACTS')),
    kernels=sorted(ns['KERNELS']), step=step)
print(json.dumps(out))
'''
ROUTE_ROWS_BEFORE = ['b757', 'b758', 'b759', 'b763', 'b764', 'b765', 'b766', 'b767', 'b768', 'b770', 'b774', 'b783']
ROUTE_FF_BEFORE = ['b758', 'b759', 'b763', 'b764', 'b765', 'b766', 'b767', 'b768', 'b770', 'b774', 'b783']
ROUTE_THREE = ['SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation']
ROUTE_KERNELS = ['SIDE-dirichlet-mod-24', 'SIDE-explicit-formula', 'SIDE-fano-darkness', 'SIDE-kernel', 'SIDE-lv-conservation']


def control_route(before, after):
    """(R395) the kernel route for b785, read in each revision by commit.py's pure refusals (its tables and refusal functions executed apart,
    nothing written, no git command run), by an AST read of write_route and run for their call of nocommit_refusal, and by record.tpl's
    STEP_REPOS. FAULT: repo_refusal refuses SIDE-explicit-formula, SIDE-kernel and SIDE-lv-conservation for b785 (no act's row), so each
    part of (4) is refused before anything is read. CLEAN: the three kernels opened for b785 in KERNEL_ACTS and FF_ACTS, SIDE-fano-darkness
    refused there ((2) "no kernel beyond SIDE-explicit-formula, SIDE-kernel and SIDE-lv-conservation"); the push to a named branch refused at
    the four; the three refused none of the add, the restore, the merge and the commit for b785, SIDE-fano-darkness still refused a commit for
    b783, write_route and run each calling the refusal; THE PLANTED KERNEL: SIDE-dirichlet-mod-24 refused for b785 in the three tables, and a
    planted kernel's name (SIDE-cosmo, added to the kernels in the probe alone) refused for b785 in the three and refused as no repository
    without the plant; b783's opening unmoved (the four open, the three for ff); b784 and b786 refused at the four; push-b785-tag admitted as
    the act's branch and push-b785-rows as HEAD for a commit, push-b770-proof, main, derivative-engine and push-b783-rows refused; no
    conflicted merge named; the removal at a remote refused for push-b770-proof, derivative-engine, phase-1.5 and push-b785-tag ((15): "no
    kernel branch is removed"), none forced; the local delete of push-b770-proof and of derivative-engine refused and of push-b785-rows taken
    by -d; the only rows added b785's; the kernels five and the step route's kernels the same five; VERSION v1.40.8."""
    L, res = [], {}
    for name, rev, got, j, ver in two_revisions(ROUTE_PATHS, before, after, ROUTE_PROBE, 'b785route_'):
        if 'error' in j:
            L.append('  %s (%s): THE PROBE FAILED: %s' % (name, rev[:8], j['error']))
            res[name] = None
            continue
        nn = lambda v: 'None' if v else 'REFUSED'   # noqa: E731
        L.append('  %s (relay %s, VERSION %s): the files %s' % (name, rev[:8], ver, ', '.join('%s %s' % (p, 'present' if ok else 'ABSENT') for p, ok in got)))
        L.append('    (open)     repo_refusal for b785: SIDE-explicit-formula %s, SIDE-kernel %s, SIDE-lv-conservation %s, SIDE-fano-darkness %s' % tuple(nn(v) for v in j['open']))
        L.append('    (ff)       ff_refusal for b785 at the four: %s ; (pushto) pushto_refusal for b785 at the four: %s' % (
            ' '.join(nn(v) for v in j['ff']), ' '.join(nn(v) for v in j['pushto'])))
        nc = j['nocommit']
        L.append('    (nocommit) %s ; write_route calls it %s, run calls it %s' % (
            'nocommit_refusal ABSENT' if nc is None else 'the three for b785, add restore merge commit each: %s ; SIDE-fano-darkness for b783, commit %s' % (
                ' '.join(nn(v) for v in nc['three']), nn(nc['fd_b783'])),
            j['calls'].get('write_route', False), j['calls'].get('run', False)))
        L.append('    (closed)   SIDE-dirichlet-mod-24 for b785: repo %s, ff %s, pushto %s' % tuple(nn(v) for v in j['closed_m24']))
        L.append('    (planted)  THE PLANTED KERNEL SIDE-cosmo for b785, added to the kernels in the probe: repo %s, ff %s, pushto %s ; without '
                 'the plant: %s' % tuple(nn(v) for v in j['planted']))
        L.append('    (b783)     repo at the four %s ; ff at the three %s' % (' '.join(nn(v) for v in j['b783'][:4]), ' '.join(nn(v) for v in j['b783'][4:7])))
        L.append('    (other)    b784 and b786 at the four, repo then ff: %s' % ' '.join(nn(v) for v in j['other']))
        L.append('    (branch)   push-b785-tag as branch %s ; push-b785-rows as HEAD %s ; push-b770-proof %s ; main as branch %s, as HEAD %s ; '
                 'derivative-engine as HEAD %s ; push-b783-rows %s' % tuple(nn(v) for v in j['branch']))
        L.append('    (named)    print_targets.txt in a conflicted merge for b785 at the three: %s ; (holds) rdelete push-b770-proof %s, derivative-engine '
                 '%s, phase-1.5 %s, push-b785-tag %s' % ((' '.join(nn(v) for v in j['named']),) + tuple(nn(v) for v in j['holds'])))
        L.append('    (deletes)  forced %s ; the local delete of push-b770-proof refused %s, of derivative-engine refused %s ; of push-b785-rows %s' % (
            j['forced'], j['deletes'][0], j['deletes'][1], ' '.join(j['deletes'][2] or ['REFUSED'])))
        L.append('    (rows)     %s ; b785: %s' % (' ; '.join('%s %s' % (t, ', '.join(v) or 'none') for t, v in sorted(j['rows'].items())),
                                                  ' ; '.join('%s %s' % (t, ', '.join(v) or 'none') for t, v in sorted(j['b785_rows'].items()))))
        L.append('    (kernels)  commit.py %s ; record.tpl STEP_REPOS %s ; equal %s' % (', '.join(j['kernels']), ', '.join(j['step'] or ['NOT READ']),
                                                                                    j['kernels'] == j['step']))
        fault = not any(j['open'][:3])
        clean = (j['open'] == [True, True, True, False] and j['ff'] == [True, True, True, False] and not any(j['pushto'])
                 and nc is not None and all(nc['three']) and nc['fd_b783'] is False
                 and j['calls'].get('write_route') and j['calls'].get('run')
                 and not any(j['closed_m24']) and not any(j['planted'])
                 and j['b783'] == [True, True, True, True, True, True, True] and not any(j['other'])
                 and j['branch'] == [True, True, False, False, False, False, False] and not any(j['named']) and not any(j['holds'])
                 and not any(j['forced']) and j['deletes'] == [True, True, ['branch', '-d', 'push-b785-rows']]
                 and j['b785_rows'] == {'KERNEL_ACTS': ROUTE_THREE, 'FF_ACTS': ROUTE_THREE, 'PUSHTO_ACTS': [], 'NOCOMMIT_ACTS': []}
                 and j['rows']['KERNEL_ACTS'] == ROUTE_ROWS_BEFORE + ['b785'] and j['rows']['FF_ACTS'] == ROUTE_FF_BEFORE + ['b785']
                 and j['rows']['PUSHTO_ACTS'] == ['b774'] and 'b785' not in j['rows']['RDELETE_ACTS']
                 and 'b785' not in j['rows']['NAMED_CONFLICTS'] and 'b785' not in j['rows']['FORCED_DELETES'] and j['rows']['NOCOMMIT_ACTS'] == ['b783']
                 and j['kernels'] == ROUTE_KERNELS and j['step'] == ROUTE_KERNELS and ver == ROUTE_VERSION)
        L.append('    %s: %s' % (name, 'THE FAULT READ' if fault else ('CLEAN' if clean else 'NEITHER: NOT CLEAN AND NO FAULT READ')))
        res[name] = 'FAULT' if fault else ('CLEAN' if clean else 'NEITHER')
    return L, res.get('BEFORE') == 'FAULT' and res.get('AFTER') == 'CLEAN'


# ================================================================================ [PUSH9] THE REMOVAL OF A PROBE PATH FROM THE INDEX, v1.40.9
# ### b785, Component 5 (the Edit tool, 2026-12-08): the repair on the author's answers of 2026-12-08T02:27:51.440Z and 02:36:50.738Z
# ### (data/b785_amendments.json row 2; defect (s)): pushcheck reads apart the removal of a probe path of the act (standing/probes.py is_probe),
# ### a probe being no bank of the close and kept untracked by the lock gate ((R344) N4); every other removal, a probe rewritten, and every
# ### rewrite of a pushed bank read as before, each planted. PUSH7's frame (tools/b783_repair_controls.py :340-:405) carried, its fixtures set to
# ### removals. Committed before the repair is written.
PUSH9_PATHS = ('tools/standing/pushcheck.py', 'tools/standing/probes.py', 'tools/standing/VERSION', 'data/act_current.json')
PUSH9_VERSION = 'v1.40.9'
PUSH9_PROBE = r'''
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
F = 'data/b785_registration_2026-12-07.txt'
J = 'data/b785_whole_banks.json'
PA, PB2, PL = 'data/b785_probe_act.txt', 'data/b785_probe_standing-b2a.txt', 'data/b785_probe_planted-part.txt'
G, E = 'data/b785_reg_gate.txt', 'data/b785_events.txt'
P1, P2 = b'the bank as pushed\nrow\n', b'the bank written again\nrow\n'
CASES = [('probe_removed', [('D', PA)], {('B', PA): P1}),
         ('probe_of_a_current_part_removed', [('D', PB2)], {('B', PB2): P1}),
         ('probe_rewritten', [('M', PA)], {('B', PA): P1, ('H', PA): P2}),
         ('bank_removed', [('D', G)], {('B', G): P1}),
         ('another_acts_probe_removed', [('D', 'data/b784_probe_act.txt')], {('B', 'data/b784_probe_act.txt'): P1}),
         ('probe_name_in_a_subfolder_removed', [('D', 'data/x/b785_probe_act.txt')], {('B', 'data/x/b785_probe_act.txt'): P1}),
         ('probe_of_no_part_removed', [('D', PL)], {('B', PL): P1}),
         ('events_removed', [('D', E)], {('B', E): P1}),
         ('events_rewritten', [('M', E)], {('B', E): P1, ('H', E): P2}),
         ('events_appended', [('M', E)], {('B', E): P1, ('H', E): P1 + b'one more row\n'}),
         ('face_rewritten_unlocked', [('M', F)], {('B', F): P1, ('H', F): P2}),
         ('listed_rewritten_unlocked', [('M', G)], {('B', G): P1, ('H', G): P2, ('B', F): P1, ('H', F): P1, ('H', J): json.dumps(dict(whole=[G])).encode('utf-8')})]
push = {}
for name, st, blobs in CASES:
    FIX['status'], FIX['blobs'] = st, blobs
    push[name] = st[0][1] in pc['rewritten']('R', 'b785', 'B', 'H')
print(json.dumps(dict(push=push, probe_path='probe_path' in pc)))
'''
PUSH9_WANT = dict(probe_removed=False, probe_of_a_current_part_removed=False, probe_rewritten=True, bank_removed=True, another_acts_probe_removed=True,
                  probe_name_in_a_subfolder_removed=True, probe_of_no_part_removed=True, events_removed=True, events_rewritten=True,
                  events_appended=False, face_rewritten_unlocked=False, listed_rewritten_unlocked=False)


def control_push9(before, after):
    """v1.40.9, the author's answers of 2026-12-08 (data/b785_amendments.json row 2): tools/standing/pushcheck.py's rewritten() over twelve fixture
    cases, its git calls served by the probe's fixtures (no git command run): a probe path of the act removed (act and a part of data/act_current.json's
    list), a probe rewritten, a bank removed, another act's probe removed, a probe's name in a subfolder removed, a probe of no part removed, the
    events removed, rewritten and appended, the face rewritten while unlocked (v1.40.6), a listed bank rewritten while unlocked (v1.40.7). FAULT: the
    act's probe removed refused. CLEAN: the two probe removals and the three earlier readings apart or passing, the seven others refused
    (PUSH9_WANT), probe_path present; VERSION v1.40.9."""
    L, res = [], {}
    for name, rev, got, j, ver in two_revisions(PUSH9_PATHS, before, after, PUSH9_PROBE, 'b785push9_'):
        if 'error' in j:
            L.append('  %s (%s): THE PROBE FAILED: %s' % (name, rev[:8], j['error']))
            res[name] = None
            continue
        rr = lambda v: 'REFUSED' if v else 'CLEAR'   # noqa: E731
        L.append('  %s (relay %s, VERSION %s): the files %s' % (name, rev[:8], ver, ', '.join('%s %s' % (p, 'present' if ok else 'ABSENT') for p, ok in got)))
        L.append('    (push9)    pushcheck.rewritten: %s ; probe_path %s' % (' ; '.join('%s %s' % (k, rr(j['push'].get(k))) for k in PUSH9_WANT), j['probe_path']))
        fault = j['push'].get('probe_removed') is True
        clean = j['push'] == PUSH9_WANT and j['probe_path'] and ver == PUSH9_VERSION
        L.append('    %s: %s' % (name, 'THE FAULT READ' if fault else ('CLEAN' if clean else 'NEITHER: NOT CLEAN AND NO FAULT READ')))
        res[name] = 'FAULT' if fault else ('CLEAN' if clean else 'NEITHER')
    return L, res.get('BEFORE') == 'FAULT' and res.get('AFTER') == 'CLEAN'


CONTROLS = dict(ROUTE=control_route, PUSH9=control_push9)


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
            'b785 -- THE PLANTED CONTROL OF THE KERNEL ROUTE, (R395)(2), appended by tools/b785_repair_controls.py --bank' + NL + NL)
        with open(BANK + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(prior.rstrip(NL) + NL + NL + NL.join(L))
        os.replace(BANK + '.tmp', BANK)
        print('appended to data/b785_repair_controls.txt')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main(sys.argv[1:])
