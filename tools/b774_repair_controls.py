# -*- coding: utf-8 -*-
"""b774, (R384)(5)(a), (4), (6), (8), N5: THE PLANTED CONTROL OF THE KERNEL ROUTE FOR b774 (key ROUTE), in the form of
tools/b770_repair_controls.py (its frame carried: git, snapshot, probe, version_of, two_revisions, main; its [K31] probe of commit.py's pure
tables carried, set to b774 and three kernels, with the step route's kernels of tools/standing/fold/record.tpl read beside them). The
control is committed before its first run. It reads the fault at the commit before the repair and reads clean at the repair's commit,
both printed. Read-only over the relay: each revision's files are taken by `git show <rev>:<path>` into a scratch folder of the system's
temporary directory (removed after), and each revision is probed in its own interpreter (`python -I`), so no module of one revision is
read by the other; the probe executes the standing tool's pure tables and functions apart, runs no git command and prints one JSON line;
it writes nothing outside its own snapshot folder. AFTER may be the word WORKTREE: the working tree's copies are read in place of a
commit's, for the reading before the repair's commit; that reading is printed and never banked. --bank appends the reading to
data/b774_repair_controls.txt beneath a head naming the key and both commits; nothing else is written. The repair's commit must have
the commit before it as its first parent, read and printed.

  python -X utf8 -u tools/b774_repair_controls.py ROUTE <before> <after|WORKTREE> [--bank]

(R384) names no repair key; [K34] and [K35] are b771's (data/b774_defects.txt (f)), so the key is the row's name in the price table.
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
ACT = 'b774'
BANK = os.path.join(D, 'b774_repair_controls.txt')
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


# ================================================================================ [ROUTE] THE KERNEL ROUTE FOR b774
ROUTE_PATHS = ('tools/standing/commit.py', 'tools/standing/fold/record.tpl', 'tools/standing/VERSION')
ROUTE_VERSION = 'v1.40.1'
ROUTE_PROBE = r'''
import ast, json, os, re, sys
snap = sys.argv[1]
src = open(os.path.join(snap, 'tools', 'standing', 'commit.py'), encoding='utf-8').read()
want = ('KERNELS', 'KERNEL_ACTS', 'NAMED_CONFLICTS', 'FF_ACTS', 'PUSHTO_ACTS', 'RDELETE_ACTS', 'FORCED_DELETES', 'repo_refusal', 'push_branch_ok',
        'kernel_branch_refusal', 'merge_branch_refusal', 'conflict_refusal', 'ff_refusal', 'pushto_refusal', 'pushto_name_refusal', 'rdelete_refusal',
        'forced_name', 'kernel_delete_args')
tree = ast.parse(src)
nodes = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in want) or (isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') in want)]
ns = dict(re=re)
exec(compile(ast.Module(body=nodes, type_ignores=[]), 'commit_route', 'exec'), ns)
tpl = open(os.path.join(snap, 'tools', 'standing', 'fold', 'record.tpl'), encoding='utf-8').read()
m = re.search(r'(?m)^STEP_REPOS = dict\(relay=ROOT, pp=PP, \*\*(\{[^}]*\})\)', tpl)
step = sorted(ast.literal_eval(m.group(1))) if m else None
EF, SK, LV, M24, PLANT = 'SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation', 'SIDE-dirichlet-mod-24', 'SIDE-frobenius'
THREE = (EF, SK, LV)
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
da = ns['kernel_delete_args']
out = dict(
    open=[none(ns['repo_refusal'](k, 'b774')) for k in THREE],
    ff=[none(ns['ff_refusal'](k, 'b774')) for k in THREE],
    pushto=[none(ns['pushto_refusal'](k, 'b774')) for k in THREE],
    closed_m24=[none(ns['repo_refusal'](M24, 'b774')), none(ns['ff_refusal'](M24, 'b774')), none(ns['pushto_refusal'](M24, 'b774'))],
    planted=[none(with_kernels(planted, lambda: ns['repo_refusal'](PLANT, 'b774'))), none(with_kernels(planted, lambda: ns['ff_refusal'](PLANT, 'b774'))),
             none(with_kernels(planted, lambda: ns['pushto_refusal'](PLANT, 'b774'))), none(ns['repo_refusal'](PLANT, 'b774'))],
    b770=[none(ns['repo_refusal'](EF, 'b770')), none(ns['ff_refusal'](EF, 'b770')), none(ns['repo_refusal'](SK, 'b770')), none(ns['repo_refusal'](LV, 'b770'))],
    other=[none(ns['repo_refusal'](k, a)) for a in ('b773', 'b775') for k in THREE] + [none(ns['ff_refusal'](k, a)) for a in ('b773', 'b775') for k in THREE],
    branch=[none(ns['kernel_branch_refusal']('b774', 'push-b774-row6')), none(ns['merge_branch_refusal']('b774', 'push-b774-row6')),
            none(ns['kernel_branch_refusal']('b774', 'push-b770-proof')), none(ns['kernel_branch_refusal']('b774', 'main')),
            none(ns['merge_branch_refusal']('b774', 'main')), none(ns['merge_branch_refusal']('b774', 'derivative-engine')),
            none(ns['pushto_name_refusal']('phase-1.5')), none(ns['pushto_name_refusal']('main'))],
    named=[none(ns['conflict_refusal']('b774', k, ['print_targets.txt'])) for k in THREE],
    holds=[none(ns['rdelete_refusal'](EF, 'b774', 'push-b770-proof', kept=())), none(ns['rdelete_refusal'](SK, 'b774', 'derivative-engine', kept=())),
           none(ns['rdelete_refusal'](SK, 'b774', 'phase-1.5', kept=())), none(ns['rdelete_refusal'](LV, 'b774', 'push-b774-tag', kept=()))],
    forced=[ns['forced_name'](k, 'b774', n) for k, n in ((EF, 'push-b770-proof'), (SK, 'derivative-engine'), (SK, 'phase-1.5'))],
    deletes=[da(EF, 'b774', 'push-b770-proof', True)[0] is not None, da(SK, 'b774', 'derivative-engine', True)[0] is not None,
             da(EF, 'b774', 'push-b774-row6', False)[1]],
    rows=dict((t, sorted(ns[t])) for t in ('KERNEL_ACTS', 'FF_ACTS', 'PUSHTO_ACTS', 'RDELETE_ACTS', 'NAMED_CONFLICTS', 'FORCED_DELETES')),
    b774_rows=dict((t, sorted(ns[t].get('b774', ()))) for t in ('KERNEL_ACTS', 'FF_ACTS', 'PUSHTO_ACTS')),
    kernels=sorted(ns['KERNELS']), step=step)
print(json.dumps(out))
'''
ROUTE_ROWS_BEFORE = ['b757', 'b758', 'b759', 'b763', 'b764', 'b765', 'b766', 'b767', 'b768', 'b770']
ROUTE_FF_BEFORE = ['b758', 'b759', 'b763', 'b764', 'b765', 'b766', 'b767', 'b768', 'b770']
ROUTE_THREE = ['SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation']
ROUTE_KERNELS = ['SIDE-dirichlet-mod-24', 'SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation']


def control_route(before, after):
    """(R384) the kernel route for b774, read in each revision by commit.py's pure refusals (its tables and refusal functions executed apart,
    nothing written, no git command run) and by record.tpl's STEP_REPOS. FAULT: repo_refusal refuses SIDE-kernel and SIDE-lv-conservation
    for b774 (no repository the tool writes) and SIDE-explicit-formula for b774 (no act's row), so row 6, row 1, (4)(e), (5)(d), (6),
    (5)(e) and the prints of (8) are refused before anything is read. CLEAN: the three kernels opened for b774 in KERNEL_ACTS and FF_ACTS;
    the push to a named branch opened for b774 at SIDE-kernel alone ((4)(e)'s README line on phase-1.5), refused at the other two;
    THE PLANTED KERNEL: SIDE-dirichlet-mod-24 refused for b774 in the three tables, and a planted kernel's name (SIDE-frobenius, added to
    the kernels in the probe alone) refused for b774 in the three and refused as no repository without the plant; b770's opening unmoved
    (SIDE-explicit-formula open, the two new kernels refused for b770); b773 and b775 refused at the three; push-b774-row6 admitted as the
    act's branch and as HEAD for a commit, push-b770-proof, main and derivative-engine refused; phase-1.5 a non-main name and main
    refused as one; no conflicted merge named; the removal at a remote refused for push-b770-proof, derivative-engine, phase-1.5 and the
    act's own push-b774-tag ((13): "No kernel branch is removed"), none forced; the local delete of push-b770-proof and of
    derivative-engine refused and of push-b774-row6 taken by -d; the only rows added b774's; the kernels four and the step route's
    kernels the same four; VERSION v1.40.1."""
    L, res = [], {}
    for name, rev, got, j, ver in two_revisions(ROUTE_PATHS, before, after, ROUTE_PROBE, 'b774route_'):
        if 'error' in j:
            L.append('  %s (%s): THE PROBE FAILED: %s' % (name, rev[:8], j['error']))
            res[name] = None
            continue
        nn = lambda v: 'None' if v else 'REFUSED'
        L.append('  %s (relay %s, VERSION %s): the files %s' % (name, rev[:8], ver, ', '.join('%s %s' % (p, 'present' if ok else 'ABSENT') for p, ok in got)))
        L.append('    (open)    repo_refusal for b774: SIDE-explicit-formula %s, SIDE-kernel %s, SIDE-lv-conservation %s' % tuple(nn(v) for v in j['open']))
        L.append('    (ff)      ff_refusal for b774: %s, %s, %s ; (pushto) pushto_refusal for b774: %s, %s, %s' % tuple(nn(v) for v in j['ff'] + j['pushto']))
        L.append('    (closed)  SIDE-dirichlet-mod-24 for b774: repo %s, ff %s, pushto %s' % tuple(nn(v) for v in j['closed_m24']))
        L.append('    (planted) THE PLANTED KERNEL SIDE-frobenius for b774, added to the kernels in the probe: repo %s, ff %s, pushto %s ; without '
                 'the plant: %s' % tuple(nn(v) for v in j['planted']))
        L.append('    (b770)    SIDE-explicit-formula repo %s, ff %s ; SIDE-kernel repo %s ; SIDE-lv-conservation repo %s' % tuple(nn(v) for v in j['b770']))
        L.append('    (other)   b773 and b775 at the three, repo then ff: %s' % ' '.join(nn(v) for v in j['other']))
        L.append('    (branch)  push-b774-row6 as branch %s, as HEAD %s ; push-b770-proof %s ; main as branch %s, as HEAD %s ; derivative-engine as HEAD '
                 '%s ; phase-1.5 as a non-main name %s ; main as one %s' % tuple(nn(v) for v in j['branch']))
        L.append('    (named)   print_targets.txt in a conflicted merge for b774 at the three: %s ; (holds) rdelete push-b770-proof %s, derivative-engine '
                 '%s, phase-1.5 %s, push-b774-tag %s' % ((' '.join(nn(v) for v in j['named']),) + tuple(nn(v) for v in j['holds'])))
        L.append('    (deletes) forced %s ; the local delete of push-b770-proof refused %s, of derivative-engine refused %s ; of push-b774-row6 %s' % (
            j['forced'], j['deletes'][0], j['deletes'][1], ' '.join(j['deletes'][2] or ['REFUSED'])))
        L.append('    (rows)    %s ; b774: %s' % (' ; '.join('%s %s' % (t, ', '.join(v) or 'none') for t, v in sorted(j['rows'].items())),
                                                 ' ; '.join('%s %s' % (t, ', '.join(v) or 'none') for t, v in sorted(j['b774_rows'].items()))))
        L.append('    (kernels) commit.py %s ; record.tpl STEP_REPOS %s ; equal %s' % (', '.join(j['kernels']), ', '.join(j['step'] or ['NOT READ']),
                                                                                   j['kernels'] == j['step']))
        fault = not j['open'][1] and not j['open'][2] and not j['open'][0]
        clean = (all(j['open']) and all(j['ff']) and j['pushto'] == [False, True, False] and not any(j['closed_m24']) and not any(j['planted'])
                 and j['b770'] == [True, True, False, False] and not any(j['other'])
                 and j['branch'] == [True, True, False, False, False, False, True, False] and not any(j['named']) and not any(j['holds'])
                 and not any(j['forced']) and j['deletes'] == [True, True, ['branch', '-d', 'push-b774-row6']]
                 and j['b774_rows'] == {'KERNEL_ACTS': ROUTE_THREE, 'FF_ACTS': ROUTE_THREE, 'PUSHTO_ACTS': ['SIDE-kernel']}
                 and j['rows']['KERNEL_ACTS'] == ROUTE_ROWS_BEFORE + ['b774'] and j['rows']['FF_ACTS'] == ROUTE_FF_BEFORE + ['b774']
                 and j['rows']['PUSHTO_ACTS'] == ['b774'] and 'b774' not in j['rows']['RDELETE_ACTS']
                 and 'b774' not in j['rows']['NAMED_CONFLICTS'] and 'b774' not in j['rows']['FORCED_DELETES']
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
            'b774 -- THE PLANTED CONTROL OF THE KERNEL ROUTE, (R384), appended by tools/b774_repair_controls.py --bank' + NL + NL)
        with open(BANK + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(prior.rstrip(NL) + NL + NL + NL.join(L))
        os.replace(BANK + '.tmp', BANK)
        print('appended to data/b774_repair_controls.txt')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main(sys.argv[1:])
