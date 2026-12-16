# -*- coding: utf-8 -*-
"""tools/b818_controls.py -- (R428)(2)(cr), (cs), (5)(a), (5)(b), (5)(e), (15): THE PRINT DISPATCHES OF b818 AND THEIR READS, in the ten
kernels of (5)(a) and (5)(b) alone ((15): "Runs are dispatched in the ten kernels of (5)(a) and (5)(b), one a kernel at most, each at the
commit its cited tag names, and in no other kernel"). Carried from tools/b793_controls.py by (R428)(2)(cr) ("the dispatch rows, the dispatch
rate and the run reader of the standing tools as b793 used them"), whose pure readers in tools/b770_controls.py it imports unchanged; its
own: the ten kernels and their cited tags; the items, each with the line of its clause in the committed ferry data/b818_ferry.txt; the cap of
the worklist (MAX_DISPATCHES 10, data/b818_price.txt); ONE RUN A KERNEL ((15), (5)(e): "A run is sent once"), in the place of b793's lane;
the hour by which the last kernel is begun ((R428)(3)(c), data/b818_price.txt: hour 2.00, 2026-12-16T05:52:35Z); THE TAG IN THE PLACE OF
THE BRANCH'S TIP: the run builds the commit its cited tag names ((5): "one run is dispatched with the tag's commit as the ref to build"),
through the workflow at the head of the branch named by --at, so the send is refused unless one ls-remote of the kernel's origin reads the
cited tag peeled to that commit and the branch standing; the input names of SIDE-dirichlet-mod-24's workflow ((5)(a)), given by --names and
refused in the nine. (R428)(2)(cs)'S ROW BEFORE THE SEND: `pre` writes the dispatch's row before the send to data/b818_dispatch_pre.json;
`dispatch` sends only where that row stands committed at the relay's HEAD and equal in the working file, and only where no run of the
workflow was created on the branch since the row (a run found so is read by `rowsent`, never sent again).

THE KERNELS (KEY, kernel, cited tag): M24 SIDE-dirichlet-mod-24 v0.2.0 ; AR SIDE-archimedean v0.1.1 ; BJ SIDE-bijection v0.2.1 ;
CN SIDE-class-number-anomaly v0.2.1 ; CO SIDE-cosmo v0.3.1 ; GT SIDE-grh-transfer v0.5.1 ; LM SIDE-li-map v0.1.1 ; RC SIDE-rcurve v0.1.1 ;
SP SIDE-spinor v0.1.2 ; TV SIDE-trivium v0.1.2 ; each at its clone D:/<kernel>, read and dispatched, never written; the workflow
build-module.yml in each; one new empty folder a run under RUNS on the data volume.
THE ITEMS, each with its clause's line in data/b818_ferry.txt (the licence: the earliest relay commit whose bank carries it,
tools/standing/dispatchrows.py): printsM24 M24 (5)(a) ; printsAR, printsBJ, printsCN, printsCO, printsGT, printsLM, printsRC, printsSP,
printsTV, each its kernel, (5)(b)
THE CAP ((R428)(15), the worklist's MAX_DISPATCHES 10): the dispatches numbered 1, 2, ... across the act; one a kernel.
THE HOUR: a kernel's dispatch no later than LAST_BEGUN.
No lean process runs on this host for a dispatch; each run is read by its run id from its downloaded artifact, the exit file governing. The
kernel's remote is read from its own git config at each call and its account printed masked; no account name is written by this tool.

  control [--bank]                                    the tool's planted controls, printed (data/b818_controls_control.txt with --bank)
  targets <KEY> <rev> <Module or library> ...         the targets at rev, each a module of the tree or a library of its lakefile;
                                                      written to data/b818_targets_<key>_<sha8>.json
  pre <KEY> <sha> <n> <item> --at <branch> --targets-json <file> [--names <a,b,...>]
                                                      the dispatch's row before the send, written to data/b818_dispatch_pre.json
  dispatch <KEY> <sha> <n> <item> --at <branch> --targets-json <file> [--names <a,b,...>]
                                                      the holds, the cap, one a kernel, the series, the hour, the licences, the cited
                                                      tag peeled to the commit at the remote, the targets; then gh workflow run; the row
  rowsent <KEY> <sha> <n> <item> <run> --at <branch> --targets-json <file> --sent-at <time> [--names <a,b,...>]
  status <KEY> <run> | download <KEY> <run> | errors <KEY> <run> | axioms <KEY> <run>
  read <KEY> <n> <run>                                the run's read row: exit, stop, errors, axioms, the commit built against the tag's
  compare <KEY> <run_a> <run_b>                       two runs' axioms files line for line
"""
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
import b818_worklist as K        # noqa: E402
import dispatchrows as DR        # noqa: E402
import commit as CT              # noqa: E402  (KERNELS: the kernels' keys and folders, the one source)
import b770_controls as B        # noqa: E402  (its pure readers, unchanged)

NL = '\n'
ACT = 'b818'
ROWS = os.path.join(D, 'b818_dispatch_rows.json')
PRE = os.path.join(D, 'b818_dispatch_pre.json')   # ### (R428)(2)(cs): the rows before the send
CONTROL_BANK = os.path.join(D, 'b818_controls_control.txt')
RUNS = 'D:/b818-runs'      # ### the artifacts' folder on the data volume, outside every repository; one new empty folder a run
RUNS_ROLE = 'RUNS'         # ### the name a row gives that folder
FLOOR = 5000
STANDARD = ('propext', 'Classical.choice', 'Quot.sound')
KEYS = {'M24': 'SIDE-dirichlet-mod-24', 'AR': 'SIDE-archimedean', 'BJ': 'SIDE-bijection', 'CN': 'SIDE-class-number-anomaly', 'CO': 'SIDE-cosmo',
        'GT': 'SIDE-grh-transfer', 'LM': 'SIDE-li-map', 'RC': 'SIDE-rcurve', 'SP': 'SIDE-spinor', 'TV': 'SIDE-trivium'}
TAGS = {'M24': 'v0.2.0', 'AR': 'v0.1.1', 'BJ': 'v0.2.1', 'CN': 'v0.2.1', 'CO': 'v0.3.1', 'GT': 'v0.5.1', 'LM': 'v0.1.1', 'RC': 'v0.1.1',
        'SP': 'v0.1.2', 'TV': 'v0.1.2'}   # ### (R428)(5)(a), (b): the cited tags
PATHS = dict((v, 'D:/' + v) for v in KEYS.values())   # ### read and dispatched, never written ((R428)(5)(g))
NAMES_KERNELS = ('M24',)   # ### (R428)(5)(a): the input names stands in SIDE-dirichlet-mod-24's workflow alone
WORKFLOW = 'build-module.yml'
WF = '.github/workflows/build-module.yml'
RESTORE_KERNELS = ()       # ### no workflow of the ten carries the input restore
OPENING = '2026-12-16T03:52:35Z'       # ### the opening row, relay 0d1f7c56 (step 1)
LAST_BEGUN = '2026-12-16T05:52:35Z'    # ### (R428)(3)(c): the last kernel of (5) begun by hour 2.00 (data/b818_price.txt)
FERRY = 'data/b818_ferry.txt'
NEEDLE_A = '(a) SIDE-dirichlet-mod-24 at v0.2.0: its build workflow takes the names to print as an input of the dispatch'
NEEDLE_B = '(b) THE NINE KERNELS WHOSE WORKFLOW READS THE LIST OF NAMES AT THE KERNEL'
ITEMS = dict([('printsM24', ('M24', FERRY, NEEDLE_A))] + [('prints' + k, (k, FERRY, NEEDLE_B)) for k in KEYS if k != 'M24'])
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
    return PATHS[KEYS[k]]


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


def dispatch_refusal(k, item, n, rows, read, dk, now=None, restore=None, names=None):
    """why a dispatch is refused before anything is sent, or None. Pure in its arguments."""
    now = now or _now()
    parts = _parts(item)
    if not parts or any(p not in ITEMS for p in parts):
        return 'an item (R428) does not order: %r (%s)' % (item, ' | '.join(sorted(ITEMS)))
    if len(set(parts)) != len(parts):
        return 'a joined item naming a part twice: %r' % (item,)
    other = [p for p in parts if ITEMS[p][0] != k]
    if other:
        return 'the item %s is %s`s, not %s`s' % (other[0], KEYS[ITEMS[other[0]][0]], KEYS.get(k, k))
    if (k in RESTORE_KERNELS) != (restore in ('on', 'off')):
        return 'the input restore %r where %s`s workflow %s it' % (restore, KEYS[k], 'carries' if k in RESTORE_KERNELS else 'does not carry')
    if read[0] < DR.HOLD:
        return 'free %d MB under the hold %d' % (read[0], DR.HOLD)
    low = sorted(v for v, mb in dk.items() if mb < FLOOR)
    if low:
        return 'the volume %s under the floor %d MB' % (', '.join(low), FLOOR)
    if not 1 <= n <= K.MAX_DISPATCHES:
        return 'dispatch %d past the act`s %d ((R428)(15))' % (n, K.MAX_DISPATCHES)
    disp = [r for r in rows if r.get('kind') == 'dispatch']
    if any(r.get('n') == n for r in disp):
        return 'dispatch %d rowed already' % n
    if n != 1 + len(disp):
        return 'dispatch %d is not the next in the series (%d rowed)' % (n, len(disp))
    mine = [r for r in rows if r.get('kind') in ('dispatch', 'dispatch_refused') and r.get('kernel') == KEYS[k]]
    if mine:
        return 'a dispatch in %s rowed already (dispatch %s, run %s): one run a kernel at most, each sent once ((R428)(15), (5)(e))' % (
            KEYS[k], mine[0].get('n'), mine[0].get('run'))
    if (k in NAMES_KERNELS) != bool(names):
        return 'the input names %r where %s`s workflow %s it ((R428)(5)(a))' % (names, KEYS[k], 'takes' if k in NAMES_KERNELS else 'does not take')
    if now > LAST_BEGUN:
        return 'the dispatch of %s at %s, past the hour %s by which the last kernel is begun ((R428)(3)(c))' % (KEYS[k], now, LAST_BEGUN)
    return None


def tag_refusal(full, refs, tag, branch):
    """None where the cited tag reads at the remote peeled to `full` and the branch stands; `refs` {ref: sha} from one ls-remote. Pure."""
    if not re.match(r'^[0-9a-f]{40}$', full or ''):
        return 'no commit read: %r' % (full,)
    peeled = refs.get('refs/tags/%s^{}' % tag) or refs.get('refs/tags/' + tag)
    if peeled is None:
        return 'the tag %s does not stand at the remote' % tag
    if peeled != full:
        return 'THE TAG READS ANOTHER COMMIT: %s at the remote %s, the commit sent %s ((R428)(5))' % (tag, peeled[:8], full[:8])
    if 'refs/heads/' + branch not in refs:
        return 'the branch %s does not stand at the remote' % branch
    return None


def refs_now(k):
    """{ref: sha} from one ls-remote of the kernel's origin, its heads and tags."""
    r = subprocess.run(['git', '-C', kpath(k), 'ls-remote', 'origin'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return dict((l.split('\t')[1], l.split('\t')[0]) for l in r.stdout.split(NL) if '\t' in l)


def names_ok(names, cited):
    """the names input of (5)(a): the cited names, each once, comma-joined with no space, in the workflow's character set. Pure."""
    if not names:
        return None
    ns = names.split(',')
    if not re.match(r"^[A-Za-z0-9_.',]+$", names) or len(set(ns)) != len(ns) or sorted(ns) != sorted(cited):
        return 'the names %r are not the cited names %r, each once' % (names, sorted(cited))
    return None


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
    if not os.path.basename(p).startswith('b818_targets_') or not os.path.exists(p):
        sys.exit('### NOT A TARGETS FILE THIS TOOL WROTE: %r' % path_)
    return json.load(io.open(p, encoding='utf-8'))


LIB_LINE = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?lean_lib\s+[«]?([A-Za-z_][A-Za-z0-9_]*)[»]?', re.M)


def lean_libs(repo, rev):
    """the lake libraries the kernel's lakefile.lean declares at rev (b774, (P)(b): SIDE-kernel's target Kernel Bridge MetaKernel names two
    libraries with no root file); a target name that is one of them is a lake target, read here and printed, not a module."""
    toml = git(repo, 'show', '%s:lakefile.toml' % rev)
    return sorted(set(LIB_LINE.findall(git(repo, 'show', '%s:lakefile.lean' % rev))) |
                  set(re.findall(r'\[\[lean_lib\]\]\s*\n\s*name\s*=\s*"([^"]+)"', toml)))   # ### b818: SIDE-dirichlet-mod-24 and SIDE-class-number-anomaly carry lakefile.toml


def _not_libs(names, libs):
    return [x for x in names if x not in libs]


def targets_out(d, k, full):
    """b785 defect (m): a targets file is never written over; a second file at one commit takes the next free suffix _2, _3, ..."""
    base = os.path.join(d, 'b818_targets_%s_%s' % (k.lower(), full[:8]))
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
    branch, tjp, restore, names = _opt(rest, '--at'), _opt(rest, '--targets-json'), _opt(rest, '--restore'), _opt(rest, '--names')
    if not branch or not tjp:
        sys.exit('### usage: dispatch <KEY> <sha> <n> <item> --at <branch> --targets-json <file> [--names <a,b,...>]')
    repo = kpath(k)
    read, dk, rows = DR.free(), B.disk(), _rows()
    slug, owner = remote(k)
    full = git(repo, 'rev-parse', sha).strip()
    tj = _tj(tjp)
    if tj.get('kernel') != KEYS[k] or tj.get('rev') != full or tj.get('refused') or not tj.get('modules'):
        sys.exit('### NOT DISPATCHED: the targets file %r read %s at %s against %s at %s, refused %s, modules %d' % (
            tjp, tj.get('kernel'), str(tj.get('rev'))[:8], KEYS[k], full[:8], tj.get('refused'), len(tj.get('modules') or [])))
    why = dispatch_refusal(k, item, int(n), rows, read, dk, restore=restore, names=names) or names_ok(names, cited_names(k))
    if why:
        sys.exit('### NOT DISPATCHED: %s' % why)
    refs = refs_now(k)
    why = tag_refusal(full, refs, TAGS[k], branch)
    if why:
        sys.exit('### NOT DISPATCHED: %s' % why)
    target = ' '.join(tj['modules'])
    ph, same = _pre_head()
    why = pre_refusal(ph, k, n, item, full, branch, target, names) or (None if same else 'the row before the send not committed: the working data/b818_dispatch_pre.json differs from HEAD`s ((R428)(2)(cs))')
    if why:
        sys.exit('### NOT DISPATCHED: %s' % why)
    pe = [x for x in ph if x.get('n') == int(n)][0]
    already = _sent_since(k, branch, full, pe['at'])
    if already:
        sys.exit('### NOT DISPATCHED: a run of %s (for %s) on %s created since its row before the send: %s -- read it by rowsent, never sent again' % (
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
                                                                            read[1], DR.HOLD, dk, FLOOR, LAST_BEGUN))
    at0 = _now()
    cmd = ['gh', 'workflow', 'run', WORKFLOW, '--repo', slug, '--ref', branch, '-f', 'ref=' + full, '-f', 'target=' + target]
    if k in RESTORE_KERNELS:
        cmd += ['-f', 'restore=' + restore]
    if k in NAMES_KERNELS:
        cmd += ['-f', 'names=' + names]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(B.mask((r.stdout or '') + (r.stderr or ''), owner).strip())
    rows = _rows()
    if r.returncode != 0:
        rows.append(DR.row('dispatch_refused', read, kernel=KEYS[k], item=item, n=int(n), sha=full, target=target, at=at0, restore=restore,
                           at_ref=branch, names=names, tag=TAGS[k], error=B.mask(r.stderr or '', owner)[:300]))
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
                           target=target, run=int(rid), at=at0, licence=lic, licences=lics, disk_mb=dk, branch_tip=refs.get('refs/heads/' + branch),
                           tag=TAGS[k], names=names,
                           **_tree_or_libs(tj['modules'], lean_libs(repo, full), tree)))
    DR.write(ROWS, rows)
    print(dict((x, rows[-1].get(x)) for x in ('kind', 'kernel', 'item', 'n', 'tag', 'at_ref', 'sha', 'run', 'names', 'free_mb', 'at')))


def cited_names(k):
    """the names the list of (4) cites in kernel k (data/b818_print_list.json)."""
    return [x['name'] for x in json.load(io.open(os.path.join(D, 'b818_print_list.json'), encoding='utf-8'))['names'] if x['kernel'] == KEYS[k]]


# ================================================================================ (R428)(2)(cs): the row before the send
def pre_refusal(entries, k, n, item, sha, branch, target, names=None):
    """why the send is refused for want of its row before the send, or None: the entry for dispatch n stands among `entries` (the bank at
    the relay's HEAD) naming the same kernel, item, commit, branch and targets. Pure."""
    e = [x for x in (entries or []) if isinstance(x, dict) and x.get('n') == int(n)]
    if len(e) != 1:
        return 'no row before the send for dispatch %s committed at the relay`s HEAD (%d rows of that number) ((R428)(2)(cs))' % (n, len(e))
    e = e[0]
    for key, want in (('kernel', KEYS.get(k, k)), ('item', item), ('sha', sha), ('at_ref', branch), ('target', target), ('names', names)):
        if e.get(key) != want:
            return 'the row before the send for dispatch %s names %s %r, the send %r ((R428)(2)(cs))' % (n, key, str(e.get(key))[:60], str(want)[:60])
    return None


def _pre_rows():
    return json.load(io.open(PRE, encoding='utf-8')) if os.path.exists(PRE) else []


def _pre_head():
    """(the bank at the relay's HEAD, the working file equal to it)."""
    r = subprocess.run(['git', '-C', RELAY, 'show', 'HEAD:data/b818_dispatch_pre.json'], capture_output=True)
    if r.returncode != 0:
        return [], False
    w = open(PRE, 'rb').read() if os.path.exists(PRE) else b''
    return json.loads(r.stdout.decode('utf-8') or '[]'), w.replace(b'\r', b'') == r.stdout.replace(b'\r', b'')


def cmd_pre(k, sha, n, item, *rest):
    rest = list(rest)
    branch, tjp, restore, names = _opt(rest, '--at'), _opt(rest, '--targets-json'), _opt(rest, '--restore'), _opt(rest, '--names')
    if not branch or not tjp:
        sys.exit('### usage: pre <KEY> <sha> <n> <item> --at <branch> --targets-json <file> [--names <a,b,...>]')
    repo = kpath(k)
    full = git(repo, 'rev-parse', sha).strip()
    tj = _tj(tjp)
    if tj.get('kernel') != KEYS[k] or tj.get('rev') != full or tj.get('refused') or not tj.get('modules'):
        sys.exit('### NO ROW: the targets file %r does not read %s at %s' % (tjp, KEYS[k], full[:8]))
    read, dk, rows = DR.free(), B.disk(), _rows()
    # ### b818 mend ((R428)(2)(cs): "The dispatches of the ten kernels ... may stand out together, each sent after its own row"): the rows
    # ### before the send not yet sent count in the series and in one a kernel, so the ten rows are written, committed and pushed together
    sent = set(r.get('n') for r in rows if r.get('kind') in ('dispatch', 'dispatch_refused'))
    rows = rows + [dict(kind='dispatch', kernel=x.get('kernel'), n=x.get('n'), run=None, item=x.get('item')) for x in _pre_rows() if x.get('n') not in sent]
    why = dispatch_refusal(k, item, int(n), rows, read, dk, restore=restore, names=names) or names_ok(names, cited_names(k))
    if why:
        sys.exit('### NO ROW: %s' % why)
    why = tag_refusal(full, refs_now(k), TAGS[k], branch)
    if why:
        sys.exit('### NO ROW: %s' % why)
    pre = _pre_rows()
    if any(x.get('n') == int(n) for x in pre):
        sys.exit('### NO ROW: a row before the send for dispatch %s stands already' % n)
    pre.append(dict(n=int(n), kernel=KEYS[k], item=item, sha=full, at_ref=branch, restore=restore, target=' '.join(tj['modules']), tag=TAGS[k], names=names,
                    targets_json=tjp, at=_now(), free_mb=read[0], free_at=read[1], sent=None))
    with io.open(PRE + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(pre, indent=1, ensure_ascii=False) + NL)
    os.replace(PRE + '.tmp', PRE)
    print('  the row before the send, dispatch %s, %s in %s at %s on %s, %d modules, at %s -- written to data/b818_dispatch_pre.json; commit it before the send' % (
        n, item, KEYS[k], full[:8], branch, len(tj['modules']), pre[-1]['at']))


def _sent_since(k, branch, full, at0):
    """the runs of the workflow on the branch at the commit created at or after at0, by gh run list (the lane read before a send)."""
    slug, _owner = remote(k)
    lst = json.loads(subprocess.run(['gh', 'run', 'list', '--repo', slug, '--workflow', WORKFLOW, '--event', 'workflow_dispatch', '--branch', branch,
                                     '--limit', '20', '--json', 'databaseId,createdAt,headSha'], capture_output=True, text=True, encoding='utf-8').stdout or '[]')
    return sorted(x['databaseId'] for x in lst if x.get('createdAt', '') >= at0)   # ### b818: any run of the workflow on the branch since the row (headSha is the branch's, not the ref built)


LIBS_READ = 'the modules against the tree at the commit and the libraries against its lakefile, by tools/b818_controls.py before the send'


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
    branch, tjp, restore, at0, names = _opt(rest, '--at'), _opt(rest, '--targets-json'), _opt(rest, '--restore'), _opt(rest, '--sent-at'), _opt(rest, '--names')
    if not branch or not tjp or not at0:
        sys.exit('### usage: rowsent <KEY> <sha> <n> <item> <run> --at <branch> --targets-json <file> --sent-at <time> [--names <a,b,...>]')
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
    if v.get('event') != 'workflow_dispatch' or v.get('headBranch') != branch:
        sys.exit('### NOT ROWED: the run is not a dispatch of %s on %s' % (KEYS[k], branch))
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
                       target=' '.join(tj['modules']), run=int(run), at=at0, licence=lic, licences=lics, disk_mb=dk, branch_tip=v.get('headSha'), tag=TAGS[k], names=names,
                       rowed_after_send=_now(), **_tree_or_libs(tj['modules'], libs, B.module_files(repo, full))))
    DR.write(ROWS, rows)
    print(dict((x, rows[-1].get(x)) for x in ('kind', 'kernel', 'item', 'n', 'at_ref', 'sha', 'run', 'at', 'rowed_after_send', 'libraries')))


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
    axt = _f(art, 'axioms.txt')
    targets = _printed(art)
    ax = B.axioms_read(axt, targets)
    nums = [int(x) for x in re.findall(r'avail_mb=(\d+)', mem)]
    verdict = STOPPED if (stop or ex == '143') else 'KERNEL' if ex == '0' else 'BREAKS'
    axp = B.axioms_print(axt, ax)
    cr = B.cache_record(_f(art, 'cache_kernel.txt')) if k in RESTORE_KERNELS else {}
    base = d[0]['sha']   # ### b818: the names printed against the list at the tag's own commit (the commit sent)
    mine = act_names(targets, names_at(k, base) if base else [])
    ns = B.names_state(axt, ex, mine)
    rows.append(DR.row('read', DR.free(), kernel=KEYS[k], n=int(n), run=int(run), item=d[0].get('item'), restore_input=d[0].get('restore'),
                       at_ref=d[0].get('at_ref'), status=v['status'], conclusion=v['conclusion'], workflow_branch=v['headBranch'],
                       workflow_sha=v['headSha'], workflow_at_ref=v['headBranch'] == d[0].get('at_ref'),
                       built_ref=ref[0] if ref else None, built_equal=bool(ref) and ref[0] == d[0]['sha'], toolchain=ref[-1] if len(ref) > 1 else None,
                       build_exit=ex, verdict=verdict, stop=stop[:3], errors=errs[:40], sorry_warnings=len(warn_sorry), targets=len(targets),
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
                                   'verdict', 'sorry_warnings', 'targets', 'axiom_lines', 'axiom_within', 'axiom_missing_n', 'sorryAx', 'axioms_file_lines',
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

    rd, dk = (4000, '2026-12-16T04:00:00Z'), {'C:/': 16000, 'D:/': 600000}
    early, late = '2026-12-16T04:30:00Z', '2026-12-16T06:00:00Z'
    nm = 'SIDEDirichletMod24.a,SIDEDirichletMod24.b'
    d1 = dict(kind='dispatch', kernel=KEYS['M24'], item='printsM24', n=1, run=101)
    clean = dispatch_refusal('M24', 'printsM24', 1, [], rd, dk, now=early, names=nm)
    put('clean: the first dispatch, printsM24 in M24 with its names', clean is None, clean)
    c2 = dispatch_refusal('AR', 'printsAR', 2, [d1], rd, dk, now=early)
    put('clean: printsAR in AR with no names, after M24`s dispatch, its run unread', c2 is None, c2)
    for name, args in (('an item not ordered', ('AR', 'row99', 1, [], rd, dk, early, None)),
                       ('an item of b793 not ordered here', ('AR', 'printsEF', 1, [], rd, dk, early, None)),
                       ('a joined item naming a part twice', ('AR', 'printsAR+printsAR', 1, [], rd, dk, early, None)),
                       ('an item of another kernel', ('AR', 'printsBJ', 1, [], rd, dk, early, None)),
                       ('the names missing in M24', ('M24', 'printsM24', 1, [], rd, dk, early, None)),
                       ('names given in AR', ('AR', 'printsAR', 1, [], rd, dk, early, nm)),
                       ('free memory under the hold', ('AR', 'printsAR', 1, [], (2000, early), dk, early, None)),
                       ('a volume under the floor', ('AR', 'printsAR', 1, [], rd, {'C:/': 4000, 'D:/': 600000}, early, None)),
                       ('past the cap', ('AR', 'printsAR', K.MAX_DISPATCHES + 1, [], rd, dk, early, None)),
                       ('a number rowed already', ('AR', 'printsAR', 1, [d1], rd, dk, early, None)),
                       ('not the next in the series', ('AR', 'printsAR', 3, [d1], rd, dk, early, None)),
                       ('a second dispatch in a kernel (one a kernel, each sent once)', ('M24', 'printsM24', 2, [d1], rd, dk, early, nm)),
                       ('a second dispatch in a kernel after a refused send', ('AR', 'printsAR', 1, [dict(kind='dispatch_refused', kernel=KEYS['AR'], n=1)], rd, dk, early, None)),
                       ('a dispatch past the hour', ('AR', 'printsAR', 2, [d1], rd, dk, late, None))):
        w = dispatch_refusal(*args[:6], now=args[6], names=args[7])
        put('refused: ' + name, w is not None, w)
    for key in ('EF', 'FB', 'MT'):
        try:
            kpath(key)
            put('refused: a kernel key not of the act (%s)' % key, False, 'kpath read %s' % key)
        except SystemExit as e:
            put('refused: a kernel key not of the act (%s)' % key, 'NOT A KERNEL OF THIS ACT' in str(e), str(e)[:80])
    sha = 'a' * 40
    refs = {'refs/tags/v0.1.1': 'c' * 40, 'refs/tags/v0.1.1^{}': sha, 'refs/heads/main': 'b' * 40, 'refs/tags/v0.2.0': sha}
    t0 = tag_refusal(sha, refs, 'v0.1.1', 'main')
    t1 = tag_refusal(sha, refs, 'v0.2.0', 'main')
    t2 = tag_refusal('d' * 40, refs, 'v0.1.1', 'main')
    t3 = tag_refusal(sha, refs, 'v9.9.9', 'main')
    t4 = tag_refusal(sha, refs, 'v0.1.1', 'push-b818-preroot')
    put('the cited tag peeled to the commit: read clean annotated and lightweight, the branch`s tip another commit', t0 is None and t1 is None, (t0, t1))
    put('the cited tag: refused at another commit (THE TAG READS ANOTHER COMMIT), a tag absent and a branch absent',
        t2 is not None and 'ANOTHER COMMIT' in t2 and t3 is not None and t4 is not None, [str(x)[:50] for x in (t2, t3, t4)])
    pe = [dict(n=2, kernel=KEYS['AR'], item='printsAR', sha='e' * 40, at_ref='main', target='SIDEArchimedean', names=None)]
    p0 = pre_refusal(pe, 'AR', 2, 'printsAR', 'e' * 40, 'main', 'SIDEArchimedean')
    p1 = pre_refusal([], 'AR', 2, 'printsAR', 'e' * 40, 'main', 'SIDEArchimedean')
    p2 = pre_refusal(pe, 'AR', 2, 'printsAR', 'f' * 40, 'main', 'SIDEArchimedean')
    p3 = pre_refusal(pe, 'AR', 2, 'printsAR', 'e' * 40, 'push-b818-preroot', 'SIDEArchimedean')
    p4 = pre_refusal(pe + pe, 'AR', 2, 'printsAR', 'e' * 40, 'main', 'SIDEArchimedean')
    p5 = pre_refusal(pe, 'AR', 2, 'printsAR', 'e' * 40, 'main', 'SIDEArchimedean.Reflection')
    p6 = pre_refusal(pe, 'AR', 2, 'printsAR', 'e' * 40, 'main', 'SIDEArchimedean', 'X.y')
    put('the row before the send: read clean where it names the send', p0 is None, p0)
    put('the row before the send: refused where none stands, where the commit, the branch, the targets or the names differ, and where two stand',
        all(x is not None for x in (p1, p2, p3, p4, p5, p6)), [str(x)[:50] for x in (p1, p2, p3, p4, p5, p6)])
    cited = ['SIDEDirichletMod24.a', 'SIDEDirichletMod24.b']
    put('the names input: the cited names each once read clean, in any order', names_ok(nm, cited) is None and
        names_ok('SIDEDirichletMod24.b,SIDEDirichletMod24.a', cited) is None, None)
    bad = [names_ok(x, cited) for x in ('SIDEDirichletMod24.a', 'SIDEDirichletMod24.a,SIDEDirichletMod24.a', 'SIDEDirichletMod24.a, SIDEDirichletMod24.b',
                                         'SIDEDirichletMod24.a,SIDEDirichletMod24.b,SIDEDirichletMod24.c', 'SIDEDirichletMod24.a;rm,SIDEDirichletMod24.b')]
    put('the names input: one short, one twice, a space, one more and a character the workflow refuses, each refused', all(x is not None for x in bad),
        [str(x)[:40] for x in bad])
    an = act_names(['A.x', 'B.y', 'C.z'], ['B.y'])
    put('the act`s names: those printed and not in the list at the tag', an == ['A.x', 'C.z'], an)
    t = DR.targets_refused('SIDEArchimedean.Reflection SIDEArchimedean.Nope', ['SIDEArchimedean/Reflection.lean'])
    put('a target that is no module of the tree refused', len(t) == 1 and 'SIDEArchimedean.Nope' in t[0], t)
    lic = []
    for item, (k, bank, needle) in sorted(ITEMS.items()):
        try:
            lic.append((item, DR.licence(bank, needle)['line']))
        except DR.Refused as e:
            lic.append((item, 'REFUSED %s' % str(e)[:60]))
    put('each item`s clause line read in its committed bank (the ferry`s (5)(a) and (5)(b))', all(isinstance(x, int) for _i, x in lic) and len(lic) == 10, lic)
    dv = dict(kind='dispatch', kernel=KEYS['AR'], item='printsAR', n=4, run=303, restore=None, at_ref='main')
    sf = startup_failure_row(dict(status='completed', conclusion='startup_failure', headBranch='main', headSha='c' * 40, updatedAt=early), dv)
    sn = [startup_failure_row(dict(status='completed', conclusion='success', headBranch='x', headSha='c' * 40, updatedAt=early), dv),
          startup_failure_row(dict(status='queued', conclusion=None, headBranch='x', headSha='c' * 40, updatedAt=early), dv)]
    put('a startup failure read NOT STARTED, and a run that succeeded or is queued not read so', bool(sf) and sf['verdict'] == 'NOT STARTED'
        and sf['run'] == 303 and sn == [None, None], (sf or {}).get('verdict'))
    hq = dict(status='queued', conclusion='', jobs=[], headBranch='main', headSha='c' * 40, createdAt='2026-12-16T04:00:00Z')
    h1 = held_row(hq, dv, '2026-12-16T04:45:00Z')
    h2 = held_row(hq, dv, '2026-12-16T04:10:00Z')
    put('a run queued 45 minutes with no job read HELD, one queued 10 minutes not', bool(h1) and h1['verdict'].startswith('HELD') and h2 is None,
        (h1 or {}).get('verdict'))
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        t1 = targets_out(td, 'AR', 'f' * 40)
        io.open(t1, 'x', encoding='utf-8').close()
        t2 = targets_out(td, 'AR', 'f' * 40)
        names = [os.path.basename(x) for x in (t1, t2)]
    put('a targets file standing is not written over: the next takes _2', names == ['b818_targets_ar_ffffffff.json', 'b818_targets_ar_ffffffff_2.json'], names)
    return out


def cmd_control(*a):
    out = controls()
    L = ['## THE CONTROLS OF tools/b818_controls.py (%s)' % _now()]
    L += ['  %s %s -- %s' % ('AS WANTED' if ok else 'NOT AS WANTED', nm, det) for nm, ok, det in out]
    good = sum(1 for _n, ok, _d in out if ok)
    L += ['### ### **THE CONTROLS: CASES %d ; AS WANTED %d.**' % (len(out), good)]
    print(NL.join(L))
    if '--bank' in a:
        prior = io.open(CONTROL_BANK, encoding='utf-8').read() if os.path.exists(CONTROL_BANK) else (
            'b818 -- THE CONTROLS OF tools/b818_controls.py, appended by its control --bank' + NL + NL)
        with open(CONTROL_BANK + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(prior.rstrip(NL) + NL + NL + NL.join(L) + NL)
        os.replace(CONTROL_BANK + '.tmp', CONTROL_BANK)
        print('appended to data/b818_controls_control.txt')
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
