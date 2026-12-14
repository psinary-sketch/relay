# -*- coding: utf-8 -*-
"""tools/b810_controls.py -- (R420)(2), (4)(e), (15): THE DISPATCHES OF b810 IN SIDE-explicit-formula ALONE, AND THEIR READS.
Carried from tools/b808_controls.py by (R420)(2)(bt) ("the dispatch tool that writes its row before the send"), b808's with its mends; its
own: the two items of (4)(e), the runs from source (restore off, at most four) and the control with the restore on (at most one), each
with the line of its clause in the committed ferry data/b810_ferry.txt; the cap of the worklist (MAX_DISPATCHES 5); the hour by which each
item is first sent (data/b810_price.txt: the trial begun by hour 2, 08:26:22Z; the control by the close's hour 4.40, 10:50:22Z); the base
v0.60 at b969d759 (data/b810_kernel_bases.json). THE REF ((4)(e)): every dispatch builds b969d759, sent from the act's branch, whose remote
tip is a child of b969d759 differing from it in the one file of (4)(d) alone; the workflow that runs is that branch's ([T](3)(ii)). THE
READ: a build completed under the hold is read by the workflow's own word after the edit, a line COMPLETED UNDER THE HOLD in the memory log
with no STOP line after it ([T](1)(v)); each RESTART and END STOPPED line is counted. No kernel beyond SIDE-explicit-formula ((15)).

THE KERNEL: EF SIDE-explicit-formula, by tools/standing/commit.py KERNELS; the workflow build-module.yml (the input restore stands in it);
one new empty folder a run under RUNS on the data volume.
THE ITEMS, each with its clause's line in data/b810_ferry.txt (the licence: the earliest relay commit whose bank carries it,
tools/standing/dispatchrows.py):
  source EF (4)(e), the restore off, at most four ; control EF (4)(e), the restore on, at most one, after a run from source is read
THE CAP ((R420)(4)(e), the worklist's MAX_DISPATCHES 5): the dispatches numbered 1, 2, ... across the act.
THE LANE: one run read before the next is sent ((4)(e): "Each is read before the next is sent").
THE HOUR ((R420)(3)(c)): an item's first dispatch no later than its hour in LAST_BEGUN; an item begun before it goes on.
THE COMMIT: b969d759, the commit of v0.60; the branch named by --at read by one ls-remote, its tip a child of it differing in the one file.
No lean process runs on this host for a dispatch; each run is read by its run id from its downloaded artifact, the exit file governing. The
kernel's remote is read from its own git config at each call and its account printed masked; no account name is written by this tool.

  control [--bank]                                    the tool's planted controls, printed (data/b810_controls_control.txt with --bank)
  targets EF <rev> [<Module> ...]                     the target modules at rev, each a module of the tree; with none named, from its
                                                      print_targets.txt by tools/b770_controls.py targets_of; written to
                                                      data/b810_targets_ef_<sha8>.json for --targets-json
  pre EF <sha> <n> <item> --at <branch> --targets-json <file> --restore on|off
                                                      the dispatch's row before the send, written to data/b810_dispatch_pre.json,
                                                      committed before the send ((R420)(2)(bu); carried from tools/b793_controls.py)
  dispatch EF <sha> <n> <item> --at <branch> --targets-json <file> --restore on|off
                                                      the holds, the cap, the series, the lane, the hour, the licences, the commit
                                                      b969d759 under the branch's one-file tip, the targets; then gh workflow run; the row; the run id
  status EF <run> | download EF <run> | errors EF <run> | axioms EF <run>
  read EF <n> <run>                                   the run's read row: exit, stop, errors, axioms, the act's names against the base
  compare EF <run_a> <run_b>                          two runs' axioms files line for line
"""
import datetime as DT
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
for p_ in (T, os.path.join(T, 'standing')):
    if p_ not in sys.path:
        sys.path.insert(0, p_)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b810_worklist as K        # noqa: E402
import dispatchrows as DR        # noqa: E402
import commit as CT              # noqa: E402  (KERNELS: the kernels' keys and folders, the one source)
import b770_controls as B        # noqa: E402  (its pure readers, unchanged)

NL = '\n'
ACT = 'b810'
ROWS = os.path.join(D, 'b810_dispatch_rows.json')
CONTROL_BANK = os.path.join(D, 'b810_controls_control.txt')
PRE = os.path.join(D, 'b810_dispatch_pre.json')   # ### (R420)(2)(bu): the rows before the send, carried from tools/b793_controls.py
RUNS = 'D:/b810-runs'      # ### the artifacts' folder on the data volume, outside every repository; one new empty folder a run
RUNS_ROLE = 'RUNS'         # ### the name a row gives that folder
FLOOR = 5000
STANDARD = ('propext', 'Classical.choice', 'Quot.sound')
KEYS = {'EF': 'SIDE-explicit-formula'}
WORKFLOW = 'build-module.yml'
WF = '.github/workflows/build-module.yml'
RESTORE_KERNELS = ('EF',)  # ### the input restore stands in SIDE-explicit-formula's workflow alone
OPENING = '2026-12-14T06:26:22Z'       # ### the opening row, relay e0299ffa (step 1)
LAST_BEGUN = {'source': '2026-12-14T08:26:22Z',    # ### (R420)(3)(c): the trial begun by hour 2 (data/b810_price.txt)
              'control': '2026-12-14T10:50:22Z'}   # ### (R420)(3)(b), (c): at the close's hour no further run is sent
# ### (R420)(3)(a): the table set again on the trial's read (tools/b810_reprice.py) moves the close's hour; the control is begun by it
_RP = os.path.join(D, 'b810_reprice.json')
if os.path.exists(_RP):
    LAST_BEGUN['control'] = json.load(open(_RP, encoding='utf-8'))['control_by_at']
FERRY = 'data/b810_ferry.txt'
ITEMS = {'source': ('EF', FERRY, "Each run from source is dispatched from the act's branch with the ref b969d759, the commit of v0.60"),
         'control': ('EF', FERRY, 'One run with the restore on, from the same branch at the same ref, after the edit')}
ITEM_RESTORE = {'source': 'off', 'control': 'on'}   # ### (R420)(4)(e)
ITEM_CAP = {'source': 4, 'control': 1}             # ### (R420)(4)(e): "at most four of these" ; "at most one"
BASE = 'b969d759'                                  # ### (R420)(4)(c), (e): the commit of v0.60, every dispatch's ref
COMPLETED = 'COMPLETED UNDER THE HOLD '            # ### the workflow's word after the edit ([T](1)(v)), its tests' needle
STOPPED = B.STOPPED
PRINT_LINE = re.compile(r'^\s*#print\s+axioms\s+(\S+)\s*$', re.M)


def git(repo, *a):
    return B.git(repo, *a)


def _now():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def _rows():
    return json.load(io.open(ROWS, encoding='utf-8')) if os.path.exists(ROWS) else []


def kpath(k):
    if k not in KEYS:
        sys.exit('### NOT A KERNEL OF THIS ACT: %r (%s)' % (k, ' | '.join(sorted(KEYS))))
    return CT.KERNELS[KEYS[k]]


def remote(k):
    """(owner/name, owner) from the kernel's own origin; the owner used only to mask prints and to call gh, never written."""
    u = git(kpath(k), 'remote', 'get-url', 'origin').strip()
    m = re.search(r'github\.com[:/]([^/\s]+)/([^/\s]+?)(?:\.git)?/?$', u)
    if not m or m.group(2) != KEYS[k]:
        sys.exit('### THE REMOTE OF %s NOT READ AS ITS OWN GITHUB REPOSITORY -- nothing done' % KEYS[k])
    return '%s/%s' % (m.group(1), m.group(2)), m.group(1)


def heads_now(k):
    """[(sha, ref)] from one ls-remote of the kernel's heads."""
    return [tuple(l.split('\t')) for l in subprocess.run(['git', '-C', kpath(k), 'ls-remote', '--heads', 'origin'], capture_output=True, text=True,
                                                         encoding='utf-8', errors='replace').stdout.split(NL) if '\t' in l]


def bases():
    return json.load(io.open(os.path.join(RELAY, K.KERNEL_BASES), encoding='utf-8'))


# ================================================================================ the refusals, pure
def _parts(item):
    """the parts of an item, joined by '+' (one part where none is joined)."""
    return [x for x in str(item or '').split('+') if x]


def dispatch_refusal(k, item, n, rows, read, dk, now=None, restore=None):
    """why a dispatch is refused before anything is sent, or None. Pure in its arguments."""
    now = now or _now()
    parts = _parts(item)
    if not parts or any(p not in ITEMS for p in parts):
        return 'an item (R420) does not order: %r (%s)' % (item, ' | '.join(sorted(ITEMS)))
    if len(set(parts)) != len(parts):
        return 'a joined item naming a part twice: %r' % (item,)
    other = [p for p in parts if ITEMS[p][0] != k]
    if other:
        return 'the item %s is %s`s, not %s`s' % (other[0], KEYS[ITEMS[other[0]][0]], KEYS.get(k, k))
    if (k in RESTORE_KERNELS) != (restore in ('on', 'off')):
        return 'the input restore %r where %s`s workflow %s it' % (restore, KEYS[k], 'carries' if k in RESTORE_KERNELS else 'does not carry')
    bad = [p for p in parts if ITEM_RESTORE[p] != restore]
    if bad:
        return 'the restore %r for the item %s, whose restore is %s ((R420)(4)(e))' % (restore, bad[0], ITEM_RESTORE[bad[0]])
    if len(parts) != 1:
        return 'a joined item %r: each dispatch of (4)(e) is one item' % (item,)
    if read[0] < DR.HOLD:
        return 'free %d MB under the hold %d' % (read[0], DR.HOLD)
    low = sorted(v for v, mb in dk.items() if mb < FLOOR)
    if low:
        return 'the volume %s under the floor %d MB' % (', '.join(low), FLOOR)
    if not 1 <= n <= K.MAX_DISPATCHES:
        return 'dispatch %d past the act`s %d ((R420)(4)(e))' % (n, K.MAX_DISPATCHES)
    disp = [r for r in rows if r.get('kind') == 'dispatch']
    for p in parts:
        if sum(1 for r in disp if r.get('item') == p) >= ITEM_CAP[p]:
            return 'the item %s at its cap of %d ((R420)(4)(e))' % (p, ITEM_CAP[p])
    if 'control' in parts and not any(r.get('kind') == 'read' and r.get('item') == 'source' for r in rows):
        return 'the control before any run from source is read ((R420)(4)(e): "after the edit", each read before the next is sent)'
    if any(r.get('n') == n for r in disp):
        return 'dispatch %d rowed already' % n
    if n != 1 + len(disp):
        return 'dispatch %d is not the next in the series (%d rowed)' % (n, len(disp))
    reads = set(int(r['run']) for r in rows if r.get('kind') == 'read' and r.get('run'))
    mine = [r for r in disp if r.get('kernel') == KEYS[k]]
    if mine and int(mine[-1]['run']) not in reads:
        return 'dispatch %d (run %s) in %s not yet read: one run read before the next is sent in a kernel' % (mine[-1]['n'], mine[-1]['run'], KEYS[k])
    begun = set(p for r in disp for p in _parts(r.get('item')))
    new = [p for p in parts if p not in begun]
    late = [p for p in new if now > LAST_BEGUN[p]]
    if late:
        return 'the first dispatch of %s at %s, past the hour %s by which that item is begun ((R420)(3)(c))' % ('+'.join(late), now, LAST_BEGUN[late[0]])
    return None


def tip_refusal_810(full, heads, branch, parent_of, files_between):
    """why the send is refused at its commit, or None (R420)(4)(c), (e): full is b969d759; the branch stands at the remote; its tip is a child
    of full (its first parent) and differs from it in the one file of (4)(d) alone. parent_of(tip) and files_between(a, b) are the readers,
    passed in so that the rule stays pure. Pure in its arguments."""
    if not full.startswith(BASE):
        return 'the ref %s is not %s, the commit of v0.60 ((R420)(4)(e))' % (full[:8], BASE)
    tips = [s for s, ref in heads if ref == 'refs/heads/' + branch]
    if len(tips) != 1:
        return 'the branch %s does not stand at the remote (%d heads of that name)' % (branch, len(tips))
    tip = tips[0]
    if tip == full:
        return 'the branch %s stands at %s itself: the workflow`s edit is not on it' % (branch, full[:8])
    if parent_of(tip) != full:
        return 'the branch %s`s tip %s is not a descendant of %s' % (branch, tip[:8], full[:8])
    fs = files_between(full, tip)
    if fs != [WF]:
        return 'the branch %s`s tip %s differs from %s in %s, not in the one file %s alone ((R420)(4)(d))' % (branch, tip[:8], full[:8], fs, WF)
    return None


def _is_ancestor(repo, a, b):
    return subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', a, b], capture_output=True).returncode == 0


def _parent(repo, tip):
    return git(repo, 'rev-parse', tip + '^1').strip()


def _files(repo, a, b):
    return sorted(x for x in git(repo, 'diff', '--name-only', a, b).replace('\r', '').split(NL) if x.strip())


def act_names(names, base_names):
    """the names printed at the run that the kernel's base did not print, in their order."""
    b = set(base_names)
    return [x for x in names if x not in b]


def names_at(k, rev):
    """the names a kernel's print step prints at rev: print_targets.txt's lines where it stands, and each #print axioms line of the workflow."""
    pt = git(kpath(k), 'show', '%s:print_targets.txt' % rev)
    out = [l.strip() for l in pt.replace('\r', '').split(NL) if l.strip() and not l.strip().startswith('#')]
    out += [m.group(1) for m in PRINT_LINE.finditer(git(kpath(k), 'show', '%s:%s' % (rev, WF)))]
    seen, res = set(), []
    for x in out:
        if x not in seen:
            seen.add(x)
            res.append(x)
    return res


# ================================================================================ targets, dispatch
def _tj(path_):
    p = os.path.join(RELAY, path_) if not os.path.isabs(path_) else path_
    if not os.path.basename(p).startswith('b810_targets_') or not os.path.exists(p):
        sys.exit('### NOT A TARGETS FILE THIS TOOL WROTE: %r' % path_)
    return json.load(io.open(p, encoding='utf-8'))


LIB_LINE = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?lean_lib\s+[«]?([A-Za-z_][A-Za-z0-9_]*)[»]?', re.M)


def lean_libs(repo, rev):
    """the lake libraries the kernel's lakefile.lean declares at rev (b774, (P)(b): SIDE-kernel's target Kernel Bridge MetaKernel names two
    libraries with no root file); a target name that is one of them is a lake target, read here and printed, not a module."""
    return sorted(set(LIB_LINE.findall(git(repo, 'show', '%s:lakefile.lean' % rev))))


def _not_libs(names, libs):
    return [x for x in names if x not in libs]


def targets_out(d, k, full):
    """b785 defect (m): a targets file is never written over; a second file at one commit takes the next free suffix _2, _3, ..."""
    base = os.path.join(d, 'b810_targets_%s_%s' % (k.lower(), full[:8]))
    out, i = base + '.json', 1
    while os.path.exists(out):
        i += 1
        out = '%s_%d.json' % (base, i)
    return out


def cmd_targets(k, rev, *mods):
    repo = kpath(k)
    full = git(repo, 'rev-parse', rev).strip()
    if mods:
        ms, bad, n, reader = list(dict.fromkeys(mods)), [], None, 'the modules or libraries named at the call'
    elif k == 'EF':
        full, ms, bad, n = B.targets_of(full)
        reader = 'tools/b770_controls.py targets_of (tools/b757_join.py targets_at through tools/b758_presend.py), unchanged'
    else:
        sys.exit('### %s: the target modules are named at the call' % KEYS[k])
    libs = lean_libs(repo, full)
    print('  the libraries of lakefile.lean at %s: %s ; named as targets: %s' % (full[:8], libs, [x for x in ms if x in libs]))
    nt = DR.targets_refused(' '.join(_not_libs(ms, libs)), B.module_files(repo, full))
    print('  %s at %s: names %s ; modules %d ; resolved to no one module %d %s ; modules not of the tree %d %s' % (
        KEYS[k], full[:8], n, len(ms), len(bad), bad[:4], len(nt or []), (nt or [])[:4]))
    if bad or nt or not ms:
        sys.exit('### THE TARGETS REFUSED -- nothing written')
    out = targets_out(D, k, full)
    with io.open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(kernel=KEYS[k], rev=full, names=n, modules=ms, refused=bad, at=_now(), reader=reader), indent=1) + NL)
    print('written data/%s: %d modules at %s' % (os.path.basename(out), len(ms), full[:8]))


def _opt(rest, name):
    return rest[rest.index(name) + 1] if name in rest and rest.index(name) + 1 < len(rest) else None


def cmd_dispatch(k, sha, n, item, *rest):
    rest = list(rest)
    branch, tjp, restore = _opt(rest, '--at'), _opt(rest, '--targets-json'), _opt(rest, '--restore')
    if not branch or not tjp:
        sys.exit('### usage: dispatch <EF|SK|LV> <sha> <n> <item> --at <branch> --targets-json <file> [--restore on|off]')
    repo = kpath(k)
    read, dk, rows = DR.free(), B.disk(), _rows()
    slug, owner = remote(k)
    full = git(repo, 'rev-parse', sha).strip()
    tj = _tj(tjp)
    if tj.get('kernel') != KEYS[k] or tj.get('rev') != full or tj.get('refused') or not tj.get('modules'):
        sys.exit('### NOT DISPATCHED: the targets file %r read %s at %s against %s at %s, refused %s, modules %d' % (
            tjp, tj.get('kernel'), str(tj.get('rev'))[:8], KEYS[k], full[:8], tj.get('refused'), len(tj.get('modules') or [])))
    why = dispatch_refusal(k, item, int(n), rows, read, dk, restore=restore)
    if why:
        sys.exit('### NOT DISPATCHED: %s' % why)
    heads = heads_now(k)
    subprocess.run(['git', '-C', repo, 'fetch', '--quiet', 'origin', branch], capture_output=True)
    # ### b810 second trial ((4)(c), "one commit for each trial"): the tip read as standing on b969d759 where b969d759 is its ancestor; the
    # ### files of b969d759..tip still the one file alone
    why = tip_refusal_810(full, heads, branch, lambda x: full if _is_ancestor(repo, full, x) else _parent(repo, x), lambda a, b: _files(repo, a, b))
    if why:
        sys.exit('### NOT DISPATCHED: %s' % why)
    target = ' '.join(tj['modules'])
    ph, same = _pre_head()
    why = pre_refusal(ph, k, n, item, full, branch, target) or (None if same else 'the row before the send not committed: the working data/b810_dispatch_pre.json differs from HEAD`s ((R420)(2)(bu))')
    if why:
        sys.exit('### NOT DISPATCHED: %s' % why)
    pe = [x for x in ph if x.get('n') == int(n)][0]
    already = _sent_since(k, branch, full, pe['at'])
    if already:
        sys.exit('### NOT DISPATCHED: a run of %s at %s on %s created since its row before the send: %s -- read it by rowsent, never sent again' % (
            WORKFLOW, full[:8], branch, already))
    tree = B.module_files(repo, full)
    nt = DR.targets_refused(' '.join(_not_libs(tj['modules'], lean_libs(repo, full))), tree)
    if nt:
        sys.exit('### NOT DISPATCHED: targets not modules of the tree at %s: %s' % (full[:8], nt))
    try:
        lics = [DR.licence(ITEMS[p][1], ITEMS[p][2], by=read[1]) for p in _parts(item)]
    except DR.Refused as e:
        sys.exit(str(e))
    lic = lics[0]
    print('  dispatch %s, %s in %s at %s on %s (restore %s) ; the targets %d modules from %s ; the licence %s %s :%d, committed %s ; free %d MB '
          'at %s, the hold %d ; volumes %s, the floor %d ; the hour %s' % (n, item, KEYS[k], full[:8], branch, restore or '-', len(tj['modules']), tjp,
                                                                            lic['bank'], lic['commit'][:8], lic['line'], lic['committed_at'], read[0],
                                                                            read[1], DR.HOLD, dk, FLOOR, dict((p, LAST_BEGUN[p]) for p in _parts(item))))
    at0 = _now()
    cmd = ['gh', 'workflow', 'run', WORKFLOW, '--repo', slug, '--ref', branch, '-f', 'ref=' + full, '-f', 'target=' + target]
    if k in RESTORE_KERNELS:
        cmd += ['-f', 'restore=' + restore]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(B.mask((r.stdout or '') + (r.stderr or ''), owner).strip())
    rows = _rows()
    if r.returncode != 0:
        rows.append(DR.row('dispatch_refused', read, kernel=KEYS[k], item=item, n=int(n), sha=full, target=target, at=at0, restore=restore,
                           at_ref=branch, error=B.mask(r.stderr or '', owner)[:300]))
    else:
        m = re.search(r'/runs/(\d+)', r.stdout + r.stderr)
        rid = m.group(1) if m else ''
        for _ in range(8):
            if rid:
                break
            time.sleep(5)
            lst = json.loads(subprocess.run(['gh', 'run', 'list', '--repo', slug, '--workflow', WORKFLOW, '--event', 'workflow_dispatch', '--branch', branch,
                                             '--limit', '5', '--json', 'databaseId,createdAt'], capture_output=True, text=True, encoding='utf-8').stdout or '[]')
            new = sorted((x['createdAt'], x['databaseId']) for x in lst if x['createdAt'] >= at0)
            rid = str(new[0][1]) if new else ''
        if not rid:
            sys.exit('### DISPATCHED, NO RUN ID READ BACK in 40 s -- no row written; read `gh run list` by hand and row it before any other dispatch')
        rows.append(DR.row('dispatch', read, kernel=KEYS[k], item=item, n=int(n), workflow=WORKFLOW, at_ref=branch, restore=restore, sha=full,
                           target=target, run=int(rid), at=at0, licence=lic, licences=lics, disk_mb=dk, branch_tip=full,
                           **_tree_or_libs(tj['modules'], lean_libs(repo, full), tree)))
    DR.write(ROWS, rows)
    print(dict((x, rows[-1].get(x)) for x in ('kind', 'kernel', 'item', 'n', 'restore', 'at_ref', 'sha', 'run', 'free_mb', 'at')))


LIBS_READ = 'the modules against the tree at the commit and the libraries against its lakefile.lean, by tools/b810_controls.py before the send'


def _tree_or_libs(names, libs, tree):
    """the row's fields for its targets' check: the tree, which the row writer reads each name against ((R353)(3)(v)), where every name is a
    module; where a name is one of the lakefile's libraries (SIDE-kernel's Kernel Bridge MetaKernel, (P)(b)), the libraries and the line saying
    the act tool read both before the send, the writer's module check having no file to find for a library with no root file."""
    if any(x in libs for x in names):
        return dict(libraries=libs, targets_read=LIBS_READ)
    return dict(tree=tree)


def cmd_rowsent(k, sha, n, item, run, *rest):
    """b774: the row of a dispatch sent whose row the writer refused after the send (dispatch 6, run 46701732874, sent 17:18:51Z, its library
    target refused by the writer's module check); written once, the run read back at the commit and as a dispatch, before any other dispatch."""
    rest = list(rest)
    branch, tjp, restore, at0 = _opt(rest, '--at'), _opt(rest, '--targets-json'), _opt(rest, '--restore'), _opt(rest, '--sent-at')
    if not branch or not tjp or not at0:
        sys.exit('### usage: rowsent <EF|SK|LV> <sha> <n> <item> <run> --at <branch> --targets-json <file> --sent-at <time> [--restore on|off]')
    repo = kpath(k)
    full = git(repo, 'rev-parse', sha).strip()
    tj = _tj(tjp)
    if tj.get('kernel') != KEYS[k] or tj.get('rev') != full or not tj.get('modules'):
        sys.exit('### NOT ROWED: the targets file %r does not read %s at %s' % (tjp, KEYS[k], full[:8]))
    if not _parts(item) or any(p not in ITEMS or ITEMS[p][0] != k for p in _parts(item)):
        sys.exit('### NOT ROWED: %r is no item of %s' % (item, KEYS[k]))
    rows = _rows()
    disp = [r for r in rows if r.get('kind') == 'dispatch']
    if any(str(r.get('run')) == str(run) for r in rows):
        sys.exit('### NOT ROWED: run %s rowed already' % run)
    if int(n) != 1 + len(disp):
        sys.exit('### NOT ROWED: dispatch %s is not the next in the series (%d rowed)' % (n, len(disp)))
    v, slug, owner = _view(k, run)
    print('  run %s read back: headSha %s ; event %s ; branch %s ; created %s' % (run, str(v.get('headSha'))[:8], v.get('event'),
                                                                                 v.get('headBranch'), v.get('createdAt')))
    if v.get('event') != 'workflow_dispatch' or v.get('headBranch') != branch:   # ### b810: headSha is the branch's tip; the ref built read from the artifact
        sys.exit('### NOT ROWED: the run is not the dispatch of %s at %s on %s' % (KEYS[k], full[:8], branch))
    libs = lean_libs(repo, full)
    nt = DR.targets_refused(' '.join(_not_libs(tj['modules'], libs)), B.module_files(repo, full))
    if nt:
        sys.exit('### NOT ROWED: targets not modules of the tree at %s: %s' % (full[:8], nt))
    read, dk = DR.free(), B.disk()
    try:
        lics = [DR.licence(ITEMS[p][1], ITEMS[p][2], by=at0) for p in _parts(item)]
    except DR.Refused as e:
        sys.exit(str(e))
    lic = lics[0]
    rows.append(DR.row('dispatch', read, kernel=KEYS[k], item=item, n=int(n), workflow=WORKFLOW, at_ref=branch, restore=restore, sha=full,
                       target=' '.join(tj['modules']), run=int(run), at=at0, licence=lic, licences=lics, disk_mb=dk, branch_tip=full,
                       rowed_after_send=_now(), **_tree_or_libs(tj['modules'], libs, B.module_files(repo, full))))
    DR.write(ROWS, rows)
    print(dict((x, rows[-1].get(x)) for x in ('kind', 'kernel', 'item', 'n', 'at_ref', 'sha', 'run', 'at', 'rowed_after_send', 'libraries')))


# ================================================================================ (R420)(2)(bu): the row before the send
def pre_refusal(entries, k, n, item, sha, branch, target):
    """why the send is refused for want of its row before the send, or None: the entry for dispatch n stands among `entries` (the bank at
    the relay's HEAD) naming the same kernel, item, commit, branch and targets. Pure."""
    e = [x for x in (entries or []) if isinstance(x, dict) and x.get('n') == int(n)]
    if len(e) != 1:
        return 'no row before the send for dispatch %s committed at the relay`s HEAD (%d rows of that number) ((R420)(2)(bu))' % (n, len(e))
    e = e[0]
    for key, want in (('kernel', KEYS.get(k, k)), ('item', item), ('sha', sha), ('at_ref', branch), ('target', target)):
        if e.get(key) != want:
            return 'the row before the send for dispatch %s names %s %r, the send %r ((R420)(2)(bu))' % (n, key, str(e.get(key))[:60], str(want)[:60])
    return None


def _pre_rows():
    return json.load(io.open(PRE, encoding='utf-8')) if os.path.exists(PRE) else []


def _pre_head():
    """(the bank at the relay's HEAD, the working file equal to it)."""
    r = subprocess.run(['git', '-C', RELAY, 'show', 'HEAD:data/b810_dispatch_pre.json'], capture_output=True)
    if r.returncode != 0:
        return [], False
    w = open(PRE, 'rb').read() if os.path.exists(PRE) else b''
    return json.loads(r.stdout.decode('utf-8') or '[]'), w.replace(b'\r', b'') == r.stdout.replace(b'\r', b'')


def cmd_pre(k, sha, n, item, *rest):
    rest = list(rest)
    branch, tjp, restore = _opt(rest, '--at'), _opt(rest, '--targets-json'), _opt(rest, '--restore')
    if not branch or not tjp:
        sys.exit('### usage: pre <EF> <sha> <n> <item> --at <branch> --targets-json <file> [--restore on|off]')
    repo = kpath(k)
    full = git(repo, 'rev-parse', sha).strip()
    tj = _tj(tjp)
    if tj.get('kernel') != KEYS[k] or tj.get('rev') != full or tj.get('refused') or not tj.get('modules'):
        sys.exit('### NO ROW: the targets file %r does not read %s at %s' % (tjp, KEYS[k], full[:8]))
    read, dk, rows = DR.free(), B.disk(), _rows()
    why = dispatch_refusal(k, item, int(n), rows, read, dk, restore=restore)
    if why:
        sys.exit('### NO ROW: %s' % why)
    pre = _pre_rows()
    if any(x.get('n') == int(n) for x in pre):
        sys.exit('### NO ROW: a row before the send for dispatch %s stands already' % n)
    pre.append(dict(n=int(n), kernel=KEYS[k], item=item, sha=full, at_ref=branch, restore=restore, target=' '.join(tj['modules']),
                    targets_json=tjp, at=_now(), free_mb=read[0], free_at=read[1], sent=None))
    with io.open(PRE + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(pre, indent=1, ensure_ascii=False) + NL)
    os.replace(PRE + '.tmp', PRE)
    print('  the row before the send, dispatch %s, %s in %s at %s on %s, %d modules, at %s -- written to data/b810_dispatch_pre.json; commit it before the send' % (
        n, item, KEYS[k], full[:8], branch, len(tj['modules']), pre[-1]['at']))


def _sent_since(k, branch, full, at0):
    """the runs of the workflow on the branch at the commit created at or after at0, by gh run list (the lane read before a send)."""
    slug, _owner = remote(k)
    lst = json.loads(subprocess.run(['gh', 'run', 'list', '--repo', slug, '--workflow', WORKFLOW, '--event', 'workflow_dispatch', '--branch', branch,
                                     '--limit', '20', '--json', 'databaseId,createdAt,headSha'], capture_output=True, text=True, encoding='utf-8').stdout or '[]')
    return sorted(x['databaseId'] for x in lst if x.get('createdAt', '') >= at0)   # ### b810: the run's headSha is the branch's tip; the ref built is read from its artifact


# ================================================================================ the reads
def _view(k, run):
    slug, owner = remote(k)
    v = subprocess.run(['gh', 'run', 'view', str(run), '--repo', slug, '--json', 'status,conclusion,createdAt,updatedAt,headSha,headBranch,event,jobs'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    if v.returncode != 0:
        sys.exit('### THE RUN NOT READ: %s' % B.mask(v.stderr, owner)[:300])
    return json.loads(v.stdout), slug, owner


def _art(k, run, runs=None):
    return os.path.join(runs or RUNS, '%s-%s' % (k.lower(), run), 'build-module-%s' % run)


def _f(art, name):
    return B._f(art, name)


def _printed(art):
    """the names the run's print step printed: its print_targets.txt where it stands, else its Axioms.lean's #print axioms lines."""
    pt = [l.strip() for l in _f(art, 'print_targets.txt').replace('\r', '').split(NL) if l.strip() and not l.strip().startswith('#')]
    return pt or [m.group(1) for m in PRINT_LINE.finditer(_f(art, 'Axioms.lean'))]


def cmd_status(k, run):
    v, _s, _o = _view(k, run)
    print('  %s run %s: %s, %s ; created %s ; updated %s ; event %s ; the workflow at %s %s ; minutes so far %s' % (
        KEYS[k], run, v['status'], v['conclusion'] or '-', v['createdAt'], v['updatedAt'], v['event'], v['headBranch'], v['headSha'][:8],
        B.run_minutes(v['createdAt'], v['updatedAt'] if v['status'] == 'completed' else _now())))


def cmd_download(k, run):
    v, slug, owner = _view(k, run)
    if v['status'] != 'completed':
        sys.exit('### THE RUN IS %s -- nothing downloaded (no waiting loop: read its status again later)' % v['status'])
    dst = os.path.join(RUNS, '%s-%s' % (k.lower(), run))
    if os.path.exists(dst):
        sys.exit('### THE RUN`S FOLDER STANDS ALREADY -- nothing downloaded (one new empty folder a run)')
    os.makedirs(dst)
    r = subprocess.run(['gh', 'run', 'download', str(run), '--repo', slug, '--dir', dst], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(B.mask((r.stdout or '') + (r.stderr or ''), owner).strip() or '(gh printed nothing)')
    for base, _dirs, files in os.walk(dst):
        for f in sorted(files):
            p = os.path.join(base, f)
            print('  %s %d bytes' % (os.path.relpath(p, dst).replace('\\', '/'), os.path.getsize(p)))
    if r.returncode != 0:
        sys.exit('### gh run download exit %d' % r.returncode)


HELD_MIN = 30   # ### b785 dispatch 13: a run queued this long with no job is read HELD, the lane freed; read again if it returns


def held_row(v, d, now):
    """b785 dispatch 13: a run GitHub's view holds queued with no job for HELD_MIN minutes or more (its cancel and force-cancel refused,
    HTTP 409), read HELD IN GITHUB'S QUEUE, NO JOB from its view and dispatch row alone; None for any other run. Pure."""
    if v.get('status') != 'queued' or v.get('jobs') or B.run_minutes(v.get('createdAt'), now) < HELD_MIN:
        return None
    return dict(kernel=d.get('kernel'), n=d.get('n'), run=d.get('run'), item=d.get('item'), restore_input=d.get('restore'), at_ref=d.get('at_ref'),
                status=v['status'], conclusion=v.get('conclusion') or None, workflow_branch=v.get('headBranch'), workflow_sha=v.get('headSha'),
                workflow_at_ref=v.get('headBranch') == d.get('at_ref'), built_ref=None, built_equal=False, build_exit=None,
                verdict='HELD IN GITHUB`S QUEUE, NO JOB', errors=[], sorry_warnings=0, targets=0, names=[], at=now)


def _read_already(rows, run):
    """a read row of run that is not a HELD one (a held run that returns is read once more, (R395)(12))."""
    return any(r.get('kind') == 'read' and int(r.get('run', 0)) == int(run) and not str(r.get('verdict', '')).startswith('HELD') for r in rows)


def startup_failure_row(v, d):
    """b785 dispatch 14: a run GitHub completed as startup_failure carries no artifact; its read row, NOT STARTED, from the run's view and its
    dispatch row alone, or None for any other run. b785 dispatch 13: a run held in GitHub's queue and cancelled, no artifact made, read
    CANCELLED, NO ARTIFACT the same way (the caller reads it only where the run's folder holds no build_exit.txt). Pure."""
    if v.get('status') != 'completed' or v.get('conclusion') not in ('startup_failure', 'cancelled'):
        return None
    if v.get('conclusion') == 'cancelled':
        return dict(kernel=d.get('kernel'), n=d.get('n'), run=d.get('run'), item=d.get('item'), restore_input=d.get('restore'), at_ref=d.get('at_ref'),
                    status=v['status'], conclusion=v['conclusion'], workflow_branch=v.get('headBranch'), workflow_sha=v.get('headSha'),
                    workflow_at_ref=v.get('headBranch') == d.get('at_ref'), built_ref=None, built_equal=False, build_exit=None,
                    verdict='CANCELLED, NO ARTIFACT', errors=[], sorry_warnings=0, targets=0, names=[], at=v.get('updatedAt'))
    return dict(kernel=d.get('kernel'), n=d.get('n'), run=d.get('run'), item=d.get('item'), restore_input=d.get('restore'), at_ref=d.get('at_ref'),
                status=v['status'], conclusion=v['conclusion'], workflow_branch=v.get('headBranch'), workflow_sha=v.get('headSha'),
                workflow_at_ref=v.get('headBranch') == d.get('at_ref'), built_ref=None, built_equal=False, build_exit=None, verdict='NOT STARTED',
                errors=[], sorry_warnings=0, targets=0, names=[], at=v.get('updatedAt'))


def cmd_read(k, n, run):
    art = _art(k, run)
    if not os.path.exists(os.path.join(art, 'build_exit.txt')):
        # ### b785 dispatch 14: a startup failure, no artifact made, read from the run's view alone; any other run still refused
        v, _slug, _owner = _view(k, run)
        rows = _rows()
        d = [r for r in rows if r.get('kind') == 'dispatch' and r.get('kernel') == KEYS[k] and r.get('n') == int(n)]
        if not d or int(d[0]['run']) != int(run):
            sys.exit('### DISPATCH %s IS NOT RUN %s IN %s BY ITS ROW -- nothing written' % (n, run, KEYS[k]))
        if any(r.get('kind') == 'read' and int(r.get('run', 0)) == int(run) for r in rows) and (
                v.get('status') != 'completed' or _read_already(rows, run)):
            sys.exit('### RUN %s READ ALREADY -- nothing written' % run)
        sf = startup_failure_row(v, d[0]) or held_row(v, d[0], _now())
        if sf is None:
            sys.exit('### NO build_exit.txt IN THE RUN`S FOLDER -- nothing written (download the run first)')
        rows.append(DR.row('read', DR.free(), **sf))
        DR.write(ROWS, rows)
        print('  RUN %s IN %s: %s, %s -- %s, no artifact, nothing built ; the read row written' % (run, KEYS[k], v['status'], v.get('conclusion') or '-', sf['verdict']))
        return
    v, _slug, _owner = _view(k, run)
    rows = _rows()
    d = [r for r in rows if r.get('kind') == 'dispatch' and r.get('kernel') == KEYS[k] and r.get('n') == int(n)]
    if not d or int(d[0]['run']) != int(run):
        sys.exit('### DISPATCH %s IS NOT RUN %s IN %s BY ITS ROW -- nothing written' % (n, run, KEYS[k]))
    if _read_already(rows, run):
        sys.exit('### RUN %s READ ALREADY -- nothing written' % run)
    ex = _f(art, 'build_exit.txt').strip()
    log = _f(art, 'build.log')
    mem = _f(art, 'mem.log')
    ref = _f(art, 'ref.txt').strip().split()
    errs = [l for l in log.split(NL) if l.startswith('error: ') or ': error' in l]
    warn_sorry = [l for l in log.split(NL) if 'declaration uses' in l and 'sorry' in l]
    stop = [l for l in mem.split(NL) if l.startswith('STOP ')]
    mlines = mem.replace('\r', '').split(NL)
    comp = [i for i, l in enumerate(mlines) if l.startswith(COMPLETED)]
    stop_after = [l for i, l in enumerate(mlines) if l.startswith('STOP ') and comp and i > comp[-1]]
    restarts = [l for l in mlines if l.startswith('RESTART ')]
    ended = [l for l in mlines if l.startswith('END STOPPED ')]
    completed = bool(comp) and not stop_after and ex == '0'
    axt = _f(art, 'axioms.txt')
    targets = _printed(art)
    ax = B.axioms_read(axt, targets)
    nums = [int(x) for x in re.findall(r'avail_mb=(\d+)', mem)]
    verdict = 'KERNEL' if completed else STOPPED if (stop or ex == '143' or ended) else 'BREAKS'   # ### b810: the workflow's word ([T](1)(v))
    axp = B.axioms_print(axt, ax)
    cr = B.cache_record(_f(art, 'cache_kernel.txt')) if k in RESTORE_KERNELS else {}
    base = bases().get(KEYS[k])
    mine = act_names(targets, names_at(k, base) if base else [])
    ns = B.names_state(axt, ex, mine)
    rows.append(DR.row('read', DR.free(), kernel=KEYS[k], n=int(n), run=int(run), item=d[0].get('item'), restore_input=d[0].get('restore'),
                       at_ref=d[0].get('at_ref'), status=v['status'], conclusion=v['conclusion'], workflow_branch=v['headBranch'],
                       workflow_sha=v['headSha'], workflow_at_ref=v['headBranch'] == d[0].get('at_ref'),
                       built_ref=ref[0] if ref else None, built_equal=bool(ref) and ref[0] == d[0]['sha'], toolchain=ref[-1] if len(ref) > 1 else None,
                       build_exit=ex, verdict=verdict, stop=stop[:8], stops=len(stop), restarts=restarts[:8], restarts_n=len(restarts),
                       ended_stopped=ended[:3], completed_line=mlines[comp[-1]] if comp else None, stop_after_completed=len(stop_after), errors=errs[:40], sorry_warnings=len(warn_sorry), targets=len(targets),
                       axiom_lines=ax['lines'], axiom_within=ax['within'], axiom_outside=dict((a, list(b)) for a, b in ax['outside'].items()),
                       axiom_missing=ax['missing'][:60], axiom_missing_n=len(ax['missing']), sorryAx=ax['sorryAx'], axioms_print=axp,
                       axioms_file_lines=len(axt.replace('\r', '').rstrip('\n').split(NL)) if axt.strip() else 0,
                       axioms_sha256=hashlib.sha256(axt.replace('\r', '').encode('utf-8')).hexdigest(),
                       cache=cr, restore_kind=B.restore_kind(cr) if cr else None, build_min=B.build_minutes(_f(art, 'build_times.txt')),
                       run_min=B.run_minutes(v['createdAt'], v['updatedAt']), runner_low_mb=min(nums) if nums else None, at=v['updatedAt'],
                       base=(base or '')[:8], names=[list(x) for x in ns], artifact='%s/%s-%s/build-module-%s' % (RUNS_ROLE, k.lower(), run, run)))
    DR.write(ROWS, rows)
    r = rows[-1]
    print(dict((x, r[x]) for x in ('kernel', 'n', 'run', 'item', 'restore_input', 'conclusion', 'workflow_at_ref', 'built_ref', 'built_equal', 'build_exit',
                                   'verdict', 'stops', 'restarts_n', 'ended_stopped', 'completed_line', 'stop_after_completed', 'sorry_warnings', 'targets', 'axiom_lines', 'axiom_within', 'axiom_missing_n', 'sorryAx', 'axioms_file_lines',
                                   'build_min', 'run_min', 'runner_low_mb', 'free_mb')), 'errors', len(errs))
    print('  THE AXIOMS PRINT: %s ; the file`s sha256 %s ; the restore`s kind %s' % (axp, r['axioms_sha256'][:16], r['restore_kind']))
    print('  THE ACT`S NAMES (printed at the run and not at the base %s): %d' % (r['base'], len(ns)))
    for nm, st, why in ns:
        print('    %-70s %s %s' % (nm, st, why))
    for nm, a in sorted(ax['outside'].items()):
        print('  OUTSIDE THE STANDARD THREE: %s [%s]' % (nm, ', '.join(a)))
    for nm in ax['missing'][:40]:
        print('  NO AXIOMS LINE: %s' % nm)
    for l in errs[:20]:
        print('  ERR', l[:300])


def cmd_errors(k, run):
    log = (_f(_art(k, run), 'build_part_one.log') + NL + _f(_art(k, run), 'build.log')).split(NL)
    out, keep = [], 0
    for l in log:
        if re.search(r'^(error|warning: .*sorry)', l) or ': error' in l:
            keep = 16
        if keep:
            out.append(l)
            keep -= 1
    print(NL.join(out[:300]))
    print('### LOG LINES %d ; ERROR HEADS %d' % (len(log), len([l for l in log if l.startswith('error') or ': error' in l])))


def cmd_axioms(k, run):
    art = _art(k, run)
    targets = _printed(art)
    ax = B.axioms_of(_f(art, 'axioms.txt'))
    for t in targets:
        a = ax.get(t)
        print('  %-80s %s' % (t, 'NO AXIOMS LINE' if a is None else '[%s]%s' % (', '.join(a), '' if set(a) <= set(STANDARD) else '  OUTSIDE')))
    s = B.axioms_read(_f(art, 'axioms.txt'), targets)
    print('### TARGETS %d ; AXIOM LINES %d ; WITHIN THE STANDARD THREE %d ; OUTSIDE %d ; MISSING %d ; sorryAx %s' % (
        len(targets), s['lines'], s['within'], len(s['outside']), len(s['missing']), s['sorryAx']))


def cmd_compare(k, run_a, run_b):
    c = B.axioms_compare(_f(_art(k, run_a), 'axioms.txt'), _f(_art(k, run_b), 'axioms.txt'))
    print('  the axioms files of runs %s and %s: lines %d and %d ; positions equal %d ; the first difference at line %s ; EQUAL LINE FOR LINE %s' % (
        run_a, run_b, c['lines_a'], c['lines_b'], c['equal_positions'], c['first_diff'], c['equal']))


# ================================================================================ the tool's own controls
def controls():
    """[(name, as wanted, detail)]: each refusal planted and read refused, and the clean case read clean."""
    out = []

    def put(name, ok, det):
        out.append((name, bool(ok), det))

    rd, dk = (4000, '2026-12-11T16:00:00Z'), {'C:/': 16000, 'D:/': 600000}
    early, mid = '2026-12-14T07:30:00Z', '2026-12-14T09:00:00Z'
    late = (DT.datetime.strptime(LAST_BEGUN['control'][:19], '%Y-%m-%dT%H:%M:%S') + DT.timedelta(minutes=10)).isoformat() + 'Z'   # ### past the close's hour as read
    d1 = dict(kind='dispatch', kernel=KEYS['EF'], item='source', n=1, run=101)
    r1 = dict(kind='read', kernel=KEYS['EF'], n=1, run=101, item='source')
    clean = dispatch_refusal('EF', 'source', 1, [], rd, dk, now=early, restore='off')
    put('clean: the first dispatch, a run from source in EF with the restore off', clean is None, clean)
    src4 = []
    for i in range(4):
        src4 += [dict(kind='dispatch', kernel=KEYS['EF'], item='source', n=i + 1, run=200 + i), dict(kind='read', kernel=KEYS['EF'], n=i + 1, run=200 + i, item='source')]
    for name, args in (('an item not ordered', ('EF', 'row99', 1, [], rd, dk, early, 'off')),
                       ('an item of b808 not ordered here', ('EF', 'lead', 1, [], rd, dk, early, 'on')),
                       ('a run from source with the restore on', ('EF', 'source', 1, [], rd, dk, early, 'on')),
                       ('the control with the restore off', ('EF', 'control', 2, [d1, r1], rd, dk, mid, 'off')),
                       ('the control before any run from source is read', ('EF', 'control', 1, [], rd, dk, early, 'on')),
                       ('a fifth run from source', ('EF', 'source', 5, src4, rd, dk, mid, 'off')),
                       ('a second control', ('EF', 'control', 3, [d1, r1, dict(kind='dispatch', kernel=KEYS['EF'], item='control', n=2, run=102),
                                                                  dict(kind='read', kernel=KEYS['EF'], n=2, run=102, item='control')], rd, dk, mid, 'on')),
                       ('a joined item', ('EF', 'source+control', 2, [d1, r1], rd, dk, early, 'off')),
                       ('a joined item naming a part twice', ('EF', 'source+source', 1, [], rd, dk, early, 'off')),
                       ('the restore missing in EF', ('EF', 'source', 1, [], rd, dk, early, None)),
                       ('free memory under the hold', ('EF', 'source', 1, [], (2000, early), dk, early, 'off')),
                       ('a volume under the floor', ('EF', 'source', 1, [], rd, {'C:/': 4000, 'D:/': 600000}, early, 'off')),
                       ('past the cap', ('EF', 'source', K.MAX_DISPATCHES + 1, [], rd, dk, early, 'off')),
                       ('a number rowed already', ('EF', 'source', 1, [d1, r1], rd, dk, early, 'off')),
                       ('not the next in the series', ('EF', 'source', 3, [d1, r1], rd, dk, early, 'off')),
                       ('the kernel`s last run unread', ('EF', 'source', 2, [d1], rd, dk, early, 'off')),
                       ('the first run from source past its hour 2', ('EF', 'source', 1, [], rd, dk, mid, 'off')),
                       ('the control first sent past the close`s hour', ('EF', 'control', 2, [d1, r1], rd, dk, late, 'on'))):
        w = dispatch_refusal(*args[:6], now=args[6], restore=args[7])
        put('refused: ' + name, w is not None, w)
    try:
        kpath('SK')
        put('refused: a kernel key not of the act (SK)', False, 'kpath read SK')
    except SystemExit as e:
        put('refused: a kernel key not of the act (SK)', 'NOT A KERNEL OF THIS ACT' in str(e), str(e)[:80])
    w = dispatch_refusal('EF', 'source', 2, [d1, r1], rd, dk, now=mid, restore='off')
    put('clean: a second run from source after the hour, the item begun', w is None, w)
    w = dispatch_refusal('EF', 'control', 2, [d1, r1], rd, dk, now=mid, restore='on')
    put('clean: the control after a run from source is read, before the close`s hour', w is None, w)
    tg = 'SIDEExplicitFormula.Schema.ZQ.FamLattice'
    pe = [dict(n=2, kernel=KEYS['EF'], item='source', sha='e' * 40, at_ref='push-b810-source', target=tg)]
    p0 = pre_refusal(pe, 'EF', 2, 'source', 'e' * 40, 'push-b810-source', tg)
    p1 = pre_refusal([], 'EF', 2, 'source', 'e' * 40, 'push-b810-source', tg)
    p2 = pre_refusal(pe, 'EF', 2, 'source', 'f' * 40, 'push-b810-source', tg)
    p3 = pre_refusal(pe, 'EF', 2, 'source', 'e' * 40, 'main', tg)
    p4 = pre_refusal(pe + pe, 'EF', 2, 'source', 'e' * 40, 'push-b810-source', tg)
    p5 = pre_refusal(pe, 'EF', 2, 'source', 'e' * 40, 'push-b810-source', tg + ' SIDEExplicitFormula.Schema.ZQ.FamTheta')
    p6 = pre_refusal(pe, 'EF', 2, 'control', 'e' * 40, 'push-b810-source', tg)
    put('the row before the send: read clean where it names the send', p0 is None, p0)
    put('the row before the send: refused where none stands, where the commit, the branch, the targets or the item differ, and where two stand',
        all(x is not None for x in (p1, p2, p3, p4, p5, p6)), [str(x)[:50] for x in (p1, p2, p3, p4, p5, p6)])
    base = BASE + 'a' * 32
    tip = 'c' * 40
    par = lambda x: base if x == tip else 'd' * 40        # noqa: E731
    one = lambda a, b: [WF]                               # noqa: E731
    two = lambda a, b: [WF, 'print_targets.txt']          # noqa: E731
    hb = [(tip, 'refs/heads/push-b810-source'), (base, 'refs/heads/main')]
    w1 = tip_refusal_810(base, hb, 'push-b810-source', par, one)
    w2 = [tip_refusal_810('e' * 40, hb, 'push-b810-source', par, one),
          tip_refusal_810(base, [(base, 'refs/heads/main')], 'push-b810-source', par, one),
          tip_refusal_810(base, [(base, 'refs/heads/push-b810-source')], 'push-b810-source', par, one),
          tip_refusal_810(base, hb, 'push-b810-source', lambda x: 'd' * 40, one),
          tip_refusal_810(base, hb, 'push-b810-source', par, two)]
    put('the commit: b969d759 under the branch`s one-file child read clean; refused for another ref, no branch, the branch at the base, a tip not its child, a second file',
        w1 is None and all(x is not None for x in w2), [str(x)[:40] for x in w2])
    an = act_names(['A.x', 'B.y', 'C.z'], ['B.y'])
    put('the act`s names: those printed and not at the base', an == ['A.x', 'C.z'], an)
    t = DR.targets_refused('SIDEExplicitFormula.Schema.ZQ.Family SIDEExplicitFormula.Nope', ['SIDEExplicitFormula/Schema/ZQ/Family.lean'])
    put('a target that is no module of the tree refused', len(t) == 1 and 'SIDEExplicitFormula.Nope' in t[0], t)
    lic = []
    for item, (k, bank, needle) in sorted(ITEMS.items()):
        try:
            lic.append((item, DR.licence(bank, needle)['line']))
        except DR.Refused as e:
            lic.append((item, 'REFUSED %s' % str(e)[:60]))
    put('each item`s clause line read in its committed bank', all(isinstance(x, int) for _i, x in lic), lic)
    dv = dict(kind='dispatch', kernel=KEYS['EF'], item='source', n=4, run=303, restore='off', at_ref='push-b810-source')
    sf = startup_failure_row(dict(status='completed', conclusion='startup_failure', headBranch='push-b785-theorema', headSha='c' * 40, updatedAt=early), dv)
    sn = [startup_failure_row(dict(status='completed', conclusion='success', headBranch='x', headSha='c' * 40, updatedAt=early), dv),
          startup_failure_row(dict(status='queued', conclusion=None, headBranch='x', headSha='c' * 40, updatedAt=early), dv)]
    put('a startup failure read NOT STARTED, and a run that succeeded or is queued not read so', bool(sf) and sf['verdict'] == 'NOT STARTED'
        and sf['run'] == 303 and sn == [None, None], (sf or {}).get('verdict'))
    sc = startup_failure_row(dict(status='completed', conclusion='cancelled', headBranch='push-b785-theorema', headSha='c' * 40, updatedAt=early), dv)
    sx = startup_failure_row(dict(status='completed', conclusion='failure', headBranch='push-b785-theorema', headSha='c' * 40, updatedAt=early), dv)
    put('a cancelled run with no artifact read CANCELLED, NO ARTIFACT, a failed one not', bool(sc) and sc['verdict'] == 'CANCELLED, NO ARTIFACT'
        and sx is None, (sc or {}).get('verdict'))
    hq = dict(status='queued', conclusion='', jobs=[], headBranch='push-b785-barrier', headSha='c' * 40, createdAt='2026-12-07T17:00:00Z')
    h1 = held_row(hq, dv, '2026-12-07T17:45:00Z')
    h2 = held_row(hq, dv, '2026-12-07T17:10:00Z')
    h3 = held_row(dict(hq, jobs=[{'name': 'build'}]), dv, '2026-12-07T17:45:00Z')
    put('a run queued 45 minutes with no job read HELD, one queued 10 minutes or holding a job not', bool(h1) and h1['verdict'].startswith('HELD')
        and h2 is None and h3 is None, (h1 or {}).get('verdict'))
    rr = [dict(kind='read', run=303, verdict='HELD IN GITHUB`S QUEUE, NO JOB')]
    put('a held read lets the run be read again, a plain read does not', not _read_already(rr, 303)
        and _read_already([dict(kind='read', run=303, verdict='KERNEL')], 303), None)
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        t1 = targets_out(td, 'EF', 'f' * 40)
        io.open(t1, 'x', encoding='utf-8').close()
        t2 = targets_out(td, 'EF', 'f' * 40)
        io.open(t2, 'x', encoding='utf-8').close()
        t3 = targets_out(td, 'EF', 'f' * 40)
        names = [os.path.basename(x) for x in (t1, t2, t3)]
    put('a targets file standing is not written over: the next takes _2, then _3', names == [
        'b810_targets_ef_ffffffff.json', 'b810_targets_ef_ffffffff_2.json', 'b810_targets_ef_ffffffff_3.json'], names)
    return out


def cmd_control(*a):
    out = controls()
    L = ['## THE CONTROLS OF tools/b810_controls.py (%s)' % _now()]
    L += ['  %s %s -- %s' % ('AS WANTED' if ok else 'NOT AS WANTED', nm, det) for nm, ok, det in out]
    good = sum(1 for _n, ok, _d in out if ok)
    L += ['### ### **THE CONTROLS: CASES %d ; AS WANTED %d.**' % (len(out), good)]
    print(NL.join(L))
    if '--bank' in a:
        prior = io.open(CONTROL_BANK, encoding='utf-8').read() if os.path.exists(CONTROL_BANK) else (
            'b810 -- THE CONTROLS OF tools/b810_controls.py, appended by its control --bank' + NL + NL)
        with open(CONTROL_BANK + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(prior.rstrip(NL) + NL + NL + NL.join(L) + NL)
        os.replace(CONTROL_BANK + '.tmp', CONTROL_BANK)
        print('appended to data/b810_controls_control.txt')
    sys.exit(0 if good == len(out) else 1)


def main(argv):
    if not argv:
        sys.exit(__doc__)
    c, a = argv[0], argv[1:]
    if c == 'control':
        cmd_control(*a)
    elif c == 'targets' and len(a) >= 2:
        cmd_targets(*a)
    elif c == 'pre' and len(a) >= 4:
        cmd_pre(*a)
    elif c == 'dispatch' and len(a) >= 4:
        cmd_dispatch(*a)
    elif c == 'rowsent' and len(a) >= 5:
        cmd_rowsent(*a)
    elif c in ('status', 'download', 'errors', 'axioms') and len(a) == 2:
        dict(status=cmd_status, download=cmd_download, errors=cmd_errors, axioms=cmd_axioms)[c](*a)
    elif c == 'read' and len(a) == 3:
        cmd_read(*a)
    elif c == 'compare' and len(a) == 3:
        cmd_compare(*a)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
