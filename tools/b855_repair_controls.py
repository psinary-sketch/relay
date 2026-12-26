# -*- coding: utf-8 -*-
"""b855, (R465)(17)(a), as the author's answer of 2026-12-26T17:10:51Z amends it (data/b855_amendments.json row 2): THE PLANTED CONTROL
OF THE KERNEL ROUTE FOR b855 (key ROUTE), tools/standing/ v1.40.30. Its frame is carried from tools/b841_repair_controls.py (git, snapshot,
probe, version_of, two_revisions, main); its probe is new, since the repair adds a write, `tag`, that no earlier control read.

THE PROBE, at each revision, in its own interpreter (`python -I`), over that revision's commit.py and fold/record.tpl taken by `git show`:
  (open)     repo_refusal for b855 over SIDE-kernel, SIDE-cosmo, SIDE-trivium and SIDE-grh-transfer: each opened after, each refused before;
  (ff)       ff_refusal for b855: SIDE-kernel and SIDE-grh-transfer opened, SIDE-cosmo and SIDE-trivium refused;
  (pushto)   pushto_refusal for b855: SIDE-cosmo and SIDE-trivium opened, SIDE-kernel and SIDE-grh-transfer refused;
  (tag)      tag_refusal for b855: v0.3.2 in SIDE-cosmo and v0.1.3 in SIDE-trivium opened; v0.3.3 in SIDE-cosmo, v1.13 in SIDE-kernel (main mode
             tags it), a relay key and a call with one argument refused; `tag` among WRITES;
  (live)     tag_route over a planted clone and its bare remote in the system's temporary directory (removed after): the tag refused while
             the commit is the tip of no remote branch; made, annotated, after the branch is pushed, and peeling to the commit; refused again
             (the tag stands in the clone); refused for a name that stands at the remote though not in the clone; nothing pushed by the route;
  (others)   b841's openings read unmoved (KERNEL_ACTS and FF_ACTS SIDE-lv-conservation alone); RDELETE_ACTS, FORCED_DELETES and NOCOMMIT_ACTS
             name nothing for b855;
  (kernels)  commit.py's KERNELS and record.tpl's STEP_REPOS read equal, and VERSION v1.40.30.
It reads the fault at the commit before the repair (no b855 opening, no `tag`) and reads clean at the repair's commit, both printed.
Read-only over the relay and every kernel; it writes nothing outside its own temporary folders. AFTER may be the word WORKTREE (printed,
never banked). --bank appends the reading to data/b855_repair_controls.txt. The repair's commit must have the commit before it as its first
parent, read and printed.

  python -X utf8 -u tools/b855_repair_controls.py ROUTE <before> <after|WORKTREE> [--bank]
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
ACT = 'b855'
BANK = os.path.join(D, 'b855_repair_controls.txt')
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


# ================================================================================ [ROUTE] THE KERNEL ROUTE FOR b855
ROUTE_PATHS = ('tools/standing/commit.py', 'tools/standing/fold/record.tpl', 'tools/standing/VERSION')
ROUTE_VERSION = 'v1.40.30'
ROUTE_PROBE = r'''
import ast, json, os, re, shutil, stat, subprocess, sys, tempfile
snap = sys.argv[1]
src = open(os.path.join(snap, 'tools', 'standing', 'commit.py'), encoding='utf-8').read()
want = ('KERNELS', 'KERNEL_ACTS', 'FF_ACTS', 'PUSHTO_ACTS', 'RDELETE_ACTS', 'FORCED_DELETES', 'NOCOMMIT_ACTS', 'TAG_ACTS', 'WRITES', 'Refused',
        '_git', '_commit_of', 'repo_refusal', 'ff_refusal', 'pushto_refusal', 'tag_refusal', 'tag_plan', 'tag_route')
tree = ast.parse(src)
nodes = [n for n in tree.body if (isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in want) or (isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') in want)]
ns = dict(re=re, subprocess=subprocess, os=os)
exec(compile(ast.Module(body=nodes, type_ignores=[]), 'commit_route', 'exec'), ns)
tpl = open(os.path.join(snap, 'tools', 'standing', 'fold', 'record.tpl'), encoding='utf-8').read()
m = re.search(r'(?m)^STEP_REPOS = dict\(relay=ROOT, pp=PP, \*\*(\{[^}]*\})\)', tpl)
step = sorted(ast.literal_eval(m.group(1))) if m else None
SK, SC, ST, SG, LV = 'SIDE-kernel', 'SIDE-cosmo', 'SIDE-trivium', 'SIDE-grh-transfer', 'SIDE-lv-conservation'
FOUR = (SK, SC, ST, SG)
A = 'b855'
none = lambda v: v is None
def opened(f, *a):
    try:
        return none(f(*a))
    except Exception:
        return False
out = dict(open=[opened(ns['repo_refusal'], k, A) for k in FOUR],
           ff=[opened(ns['ff_refusal'], k, A) for k in FOUR],
           pushto=[opened(ns['pushto_refusal'], k, A) for k in FOUR],
           kernels=sorted(ns['KERNELS']), step=step, writes_tag='tag' in ns.get('WRITES', ()))
tr = ns.get('tag_refusal')
out['tag'] = None if tr is None else [none(tr(SC, A, ['v0.3.2', 'x'])), none(tr(ST, A, ['v0.1.3', 'x'])), none(tr(SC, A, ['v0.3.3', 'x'])),
                                      none(tr(SK, A, ['v1.13', 'x'])), none(tr('relay', A, ['v0.3.2', 'x'])), none(tr(SC, A, ['v0.3.2']))]
out['others'] = dict(b841_k=list(ns['KERNEL_ACTS'].get('b841', ())), b841_ff=list(ns['FF_ACTS'].get('b841', ())),
                     rdelete=A in ns['RDELETE_ACTS'], forced=A in ns['FORCED_DELETES'], nocommit=A in ns['NOCOMMIT_ACTS'])
live = None
if ns.get('tag_route'):
    tmp = tempfile.mkdtemp(prefix='b855rc_live_')
    e = dict(os.environ, GIT_AUTHOR_NAME='p', GIT_AUTHOR_EMAIL='p@example.invalid', GIT_COMMITTER_NAME='p', GIT_COMMITTER_EMAIL='p@example.invalid',
             GIT_TERMINAL_PROMPT='0')
    def g(repo, *a):
        return subprocess.run(['git', '-C', repo] + list(a), capture_output=True, text=True, env=e)
    def refused(f):
        try:
            f()
            return False
        except ns['Refused']:
            return True
    try:
        bare, cl = os.path.join(tmp, 'remote.git'), os.path.join(tmp, 'clone')
        subprocess.run(['git', 'init', '-q', '--bare', bare], capture_output=True, env=e)
        subprocess.run(['git', 'clone', '-q', bare, cl], capture_output=True, env=e)
        open(os.path.join(cl, 'README.md'), 'w', newline='\n').write('a\n')
        g(cl, 'add', '-A'); g(cl, 'commit', '-q', '-m', 'a'); g(cl, 'push', '-q', 'origin', 'HEAD:refs/heads/main')
        g(cl, 'checkout', '-q', '-b', 'push-b855-deposit')
        open(os.path.join(cl, 'README.md'), 'w', newline='\n').write('b\n')
        g(cl, 'add', '-A'); g(cl, 'commit', '-q', '-m', 'b')
        c = g(cl, 'rev-parse', 'HEAD').stdout.strip()
        r1 = refused(lambda: ns['tag_route'](SC, ['v0.3.2', c], A, cl))
        g(cl, 'push', '-q', 'origin', '%s:refs/heads/push-b855-deposit' % c)
        try:
            line = ns['tag_route'](SC, ['v0.3.2', c], A, cl)
        except ns['Refused'] as x:
            line = 'REFUSED ' + str(x)
        made = g(cl, 'rev-parse', 'v0.3.2^{commit}').stdout.strip() == c and g(cl, 'cat-file', '-t', 'v0.3.2').stdout.strip() == 'tag'
        pushed = bool(g(bare, 'tag', '-l', 'v0.3.2').stdout.strip())
        r2 = refused(lambda: ns['tag_route'](SC, ['v0.3.2', c], A, cl))
        g(cl, 'tag', 'v9.9', c); g(cl, 'push', '-q', 'origin', 'refs/tags/v9.9'); g(cl, 'tag', '-d', 'v9.9')
        r3 = refused(lambda: ns['tag_route'](SC, ['v9.9', c], A, cl))
        live = dict(before_push=r1, made=made, line=line.startswith('TAG MADE'), pushed_by_route=pushed, again=r2, at_remote=r3)
    finally:
        def onerr(f, q, _x):
            os.chmod(q, stat.S_IWRITE)
            f(q)
        if os.path.basename(tmp).startswith('b855rc_live_'):
            shutil.rmtree(tmp, onerror=onerr)
out['live'] = live
print(json.dumps(out))
'''


def control_route(before, after):
    L = ['  the files read at each revision: %s' % ', '.join(ROUTE_PATHS)]
    res = {}
    for name, rev, got, j, ver in two_revisions(ROUTE_PATHS, before, after, ROUTE_PROBE, 'b855rc_'):
        L.append('  %s (%s): files %s ; VERSION %s' % (name, rev[:8] if rev != WORKTREE else rev, ' '.join('%s %s' % (p.split('/')[-1], 'READ' if ok else 'ABSENT') for p, ok in got), ver))
        if 'error' in j:
            L.append('    THE PROBE FAILED: %s' % j['error'])
            res[name] = 'NEITHER'
            continue
        L.append('    (open)    b855 over SIDE-kernel, SIDE-cosmo, SIDE-trivium, SIDE-grh-transfer: %s' % j['open'])
        L.append('    (ff)      %s ; (pushto) %s ; `tag` among the writes %s' % (j['ff'], j['pushto'], j['writes_tag']))
        L.append('    (tag)     v0.3.2 cosmo, v0.1.3 trivium, v0.3.3 cosmo, v1.13 kernel, relay, one argument: %s' % (j['tag'] if j['tag'] is not None else 'NO tag_refusal'))
        L.append('    (live)    %s' % (j['live'] if j['live'] is not None else 'NO tag_route'))
        L.append('    (others)  %s' % j['others'])
        L.append('    (kernels) commit.py %s ; record.tpl STEP_REPOS %s ; equal %s' % (', '.join(j['kernels']), ', '.join(j['step'] or ['NOT READ']), j['kernels'] == j['step']))
        fault = not any(j['open']) and j['tag'] is None and not j['writes_tag']
        lv = j['live'] or {}
        clean = (j['open'] == [True, True, True, True] and j['ff'] == [True, False, False, True] and j['pushto'] == [False, True, True, False]
                 and j['writes_tag'] and j['tag'] == [True, True, False, False, False, False]
                 and lv == dict(before_push=True, made=True, line=True, pushed_by_route=False, again=True, at_remote=True)
                 and j['others'] == dict(b841_k=['SIDE-lv-conservation'], b841_ff=['SIDE-lv-conservation'], rdelete=False, forced=False, nocommit=False)
                 and j['kernels'] == j['step'] and ver == ROUTE_VERSION)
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
            'b855 -- THE PLANTED CONTROL OF THE KERNEL ROUTE, (R465)(17)(a), appended by tools/b855_repair_controls.py --bank' + NL + NL)
        with open(BANK + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(prior.rstrip(NL) + NL + NL + NL.join(L))
        os.replace(BANK + '.tmp', BANK)
        print('appended to data/b855_repair_controls.txt')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main(sys.argv[1:])
