# -*- coding: utf-8 -*-
"""standing/replayenv.py -- A REPLAY OF A STEP OF AN ACT'S CLOSE, IN A SNAPSHOT, AS ITS INPUTS STOOD AT ITS CLOCK ((R382)(4) [S3]'s control
and (5), tools/standing/ v1.39.10, b772). Written by the Write tool; committed before it runs ((R382) N2).

A suite part reads more than the relay's tree at a commit: the papers' repository, the session's transcript, each repository's remote refs,
the clock, and code naming the relay and the papers by their drive paths (697 and 875 tracked code files, scratch hardpaths772.py,
05:06:14Z). The replay sets each as it stood at the step's banked clock, inside folders it makes and removes, and runs the step there:

  THE RELAY      a clone sharing the relay's objects (`git clone --shared --no-checkout`), on the data volume beside the relay and outside
                 every repository, its tree checked out at the commit asked; then THE TREE AT THE CLOCK: each path the live relay holds
                 changed against that commit (untracked, modified, or changed by a later commit), under data/ and tools/, copied in where its
                 bytes were last written at or before the clock (its modification time), and left at the commit where written after
  THE PAPERS     a clone of the papers' repository the same way, at the last commit of its main at or before the clock
  THE CODE       in every code file of the snapshot (tools/, .py and .tpl), the relay's drive path set to the snapshot's and the papers' to the
                 clone's, each changed tracked file marked skip-worktree in the snapshot so its git reads the commit's blob
  THE OVERLAY    the files named copied from the live relay (the slice's tools), skip-worktree where tracked, excluded where new
  THE CHILD      every python of the step started with a module of this tool on its path (sitecustomize): the clock running from the stamp;
                 each session transcript read as it stood at the stamp (its lines to the first written after); `git ls-remote` answered from
                 the repository's own remote-tracking refs and tags; any fetch, push, pull, network clone, gh, curl or socket refused (N1)
  N4             the relay's and the papers' full state (HEAD, refs, index, every status line with the bytes' sha256) read at `make` and at
                 `close`, printed equal or refused; nothing is written in either

The folders are named by role in what is printed, never by path; the papers' path is never printed.

  python -X utf8 -u tools/standing/replayenv.py make <name> <rev> <stamp> [--overlay <path>,...]
  python -X utf8 -u tools/standing/replayenv.py run <name> <stamp> [--cache off] -- <tool argv in the snapshot>
  python -X utf8 -u tools/standing/replayenv.py verdicts <name> <act> <mode> <bank rev>   the part banks' arm rows against the act's own
  python -X utf8 -u tools/standing/replayenv.py close <name>
"""
import calendar
import hashlib
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import time

S = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(S)
RELAY = os.path.dirname(T)
NL = '\n'
VOLUME = os.path.splitdrive(RELAY)[0] + os.sep
PREFIX = 'relay_replay_'
META = 'replay.json'
sys.path.insert(0, T)
# ### one folder a replay: <volume>/relay_replay_<name>_<epoch>/ holding relay/ (the snapshot), pp/ (the papers' clone) and site/ (the module,
# ### its logs, the transcripts at the clock, the child's temporary folder with the run and state caches, and replay.json); nothing outside it


class Refused(Exception):
    pass


def _git(repo, *a, check=True, raw=False):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    if check and r.returncode != 0:
        raise Refused('git %s: exit %d: %s' % (a[0], r.returncode, r.stderr.decode('utf-8', 'replace').strip()[:200]))
    return r.stdout if raw else r.stdout.decode('utf-8', 'replace')


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _pp():
    import standing.orders as OR   # the papers' place as the handoff page reads it; never printed
    return OR.PP


def full_state(repo):
    """HEAD, the refs' digest, the index's digest, and every status line (untracked included) with the sha256 of the path's bytes."""
    idx = os.path.join(repo, '.git', 'index')
    rows = []
    for l in _git(repo, 'status', '--porcelain', '--untracked-files=all').split(NL):
        if len(l) > 3:
            p = l[3:].split(' -> ')[-1].strip().strip('"')
            fp = os.path.join(repo, *p.split('/'))
            rows.append(l[:2] + ' ' + p + ' ' + (_sha(open(fp, 'rb').read()) if os.path.isfile(fp) else '-'))
    return dict(head=_git(repo, 'rev-parse', 'HEAD').strip(), refs=_sha(_git(repo, 'for-each-ref', '--format=%(refname) %(objectname)', raw=True)),
                index=_sha(open(idx, 'rb').read()) if os.path.exists(idx) else '-', status=_sha(NL.join(sorted(rows)).encode('utf-8')), lines=len(rows))


def _top_of(name):
    """the replay's own folder, found by its name on the volume, its replay.json read; None where none stands."""
    tops = [os.path.join(VOLUME, n) for n in sorted(os.listdir(VOLUME)) if n.startswith(PREFIX + name + '_') and _mine(os.path.join(VOLUME, n))
            and os.path.isfile(os.path.join(VOLUME, n, 'site', META))]
    if len(tops) > 1:
        raise Refused('%d replays named %s stand' % (len(tops), name))
    return tops[0] if tops else None


def _meta(name):
    top = _top_of(name)
    if not top:
        raise Refused('no replay named %s' % name)
    j = json.load(io.open(os.path.join(top, 'site', META), encoding='utf-8'))
    j.update(top=top, root=os.path.join(top, 'relay'), pp=os.path.join(top, 'pp'), site=os.path.join(top, 'site'))
    return j


def _meta_put(top, j):
    p = os.path.join(top, 'site', META)
    with open(p + '.tmp', 'w', encoding='utf-8') as fh:
        json.dump(dict((k, v) for k, v in j.items() if k not in ('top', 'root', 'pp', 'site')), fh, indent=1)
    os.replace(p + '.tmp', p)


def _epoch(stamp):
    return calendar.timegm(time.strptime(stamp, '%Y-%m-%dT%H:%M:%SZ'))


def _mine(path):
    ap = os.path.abspath(path)
    return os.path.dirname(ap) == os.path.abspath(VOLUME) and os.path.basename(ap).startswith(PREFIX) and os.path.isdir(ap)


def _rm(path):
    if not _mine(path):
        raise Refused('a folder this tool did not make -- nothing removed')

    def onerr(fn, p, _e):
        os.chmod(p, stat.S_IWRITE)
        fn(p)
    shutil.rmtree(path, onerror=onerr)


def _forms(p):
    p = p.rstrip('/\\')
    f = {p, p.replace('\\', '/'), p.replace('/', '\\')}
    f |= {x.replace('\\', '\\\\') for x in list(f)}
    if len(p) > 2 and p[1] == ':':
        rest = p[2:].replace('\\', '/')
        f |= {'/' + p[0].lower() + rest, p[0].lower() + p[1:], p[0].lower() + p[1:].replace('\\', '/'), p[0].upper() + p[1:].replace('\\', '/')}
    return sorted(f, key=len, reverse=True)


def _to(form, target):
    """the target in the spelling of the form it replaces."""
    t = target.rstrip('/\\').replace('\\', '/')
    if form.startswith('/') and len(t) > 2 and t[1] == ':':
        return '/' + t[0].lower() + t[2:]
    if '\\\\' in form:
        return t.replace('/', '\\\\')
    if '\\' in form:
        return t.replace('/', '\\')
    return t


SITE = r'''# -*- coding: utf-8 -*-
# the startup module of a replay (tools/standing/replayenv.py): the clock, the transcripts at the clock, no network
import builtins, calendar, datetime as _dt, hashlib, io, os, socket, subprocess, sys, time as _t
_STAMP = os.environ.get('RELAY_REPLAY_CLOCK')
_LOG = os.environ.get('RELAY_REPLAY_LOG')
def _log(s):
    if _LOG:
        with builtins.open(_LOG, 'a', encoding='utf-8') as fh:
            fh.write(s.replace('\n', ' ')[:300] + '\n')
if _STAMP:
    _rt, _rg, _rl, _rs = _t.time, _t.gmtime, _t.localtime, _t.strftime
    _OFF = calendar.timegm(_t.strptime(_STAMP, '%Y-%m-%dT%H:%M:%SZ')) - _rt()
    def _now():
        return _rt() + _OFF
    _t.time = _now
    _t.time_ns = lambda: int(_now() * 1e9)
    _t.gmtime = lambda s=None: _rg(_now() if s is None else s)
    _t.localtime = lambda s=None: _rl(_now() if s is None else s)
    _t.ctime = lambda s=None: _t.asctime(_rl(_now() if s is None else s))
    _t.strftime = lambda f, st=None: _rs(f, st if st is not None else _rl(_now()))
    class _DT(_dt.datetime):
        @classmethod
        def now(cls, tz=None):
            return cls.fromtimestamp(_now(), tz)
        @classmethod
        def utcnow(cls):
            return cls.utcfromtimestamp(_now())
        @classmethod
        def today(cls):
            return cls.fromtimestamp(_now())
    _dt.datetime = _DT
    _CUT = _STAMP[:19].encode('ascii')
    _ropen, _rio = builtins.open, io.open
    _SEEN = {}
    def _at_clock(path):
        k = os.path.abspath(path)
        if k not in _SEEN:
            with _ropen(k, 'rb') as fh:
                data = fh.read()
            keep = []
            for ln in data.split(b'\n'):
                i = ln.find(b'"timestamp":"')
                if i >= 0 and ln[i + 13:i + 32] > _CUT:
                    break
                keep.append(ln)
            out = os.path.join(os.environ['RELAY_REPLAY_DIR'], 'transcript_%d_%s.jsonl' % (os.getpid(), hashlib.sha256(k.encode('utf-8')).hexdigest()[:10]))
            with _ropen(out, 'wb') as fh:
                fh.write(b'\n'.join(keep))
            _SEEN[k] = out
            _log('TRANSCRIPT at the clock: lines %d of %d' % (len(keep), data.count(b'\n') + 1))
        return _SEEN[k]
    def _is_transcript(f, mode):
        try:
            p = os.path.abspath(os.fspath(f)).replace('\\', '/').lower()
        except TypeError:
            return False
        return p.endswith('.jsonl') and '/.claude/projects/' in p and not any(c in mode for c in 'wax+')
    def _open(file, mode='r', *a, **k):
        if not isinstance(file, int) and _is_transcript(file, mode):
            file = _at_clock(file)
        return _ropen(file, mode, *a, **k)
    builtins.open = _open
    io.open = _open
_RP = subprocess.Popen
def _lsremote(repo, rest):
    fmt = '%(objectname) %(refname) %(*objectname)'
    r = _RP(['git', '-C', repo, 'for-each-ref', '--format=' + fmt, 'refs/remotes/origin', 'refs/tags'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out, _e = r.communicate()
    rows = []
    for l in out.decode('utf-8', 'replace').splitlines():
        p = l.split(' ')
        if len(p) < 2:
            continue
        if p[1].startswith('refs/remotes/origin/'):
            b = p[1][len('refs/remotes/origin/'):]
            if b == 'HEAD':
                continue
            rows.append((p[0], 'refs/heads/' + b))
        elif p[1].startswith('refs/tags/'):
            rows.append((p[0], p[1]))
            if len(p) > 2 and p[2]:
                rows.append((p[2], p[1] + '^{}'))
    heads = '--heads' in rest or '-h' in rest
    tags = '--tags' in rest or '-t' in rest
    pats = [x for x in rest if not x.startswith('-')][1:]
    sel = []
    for sha, ref in rows:
        if heads and not ref.startswith('refs/heads/') and not tags:
            continue
        if tags and not ref.startswith('refs/tags/') and not heads:
            continue
        if pats and not any(ref == q or ref.endswith('/' + q) for q in pats):
            continue
        sel.append('%s\t%s' % (sha, ref))
    code = 2 if ('--exit-code' in rest and not sel) else 0
    return '\n'.join(sel) + ('\n' if sel else ''), code
def _rewrite(args, cwd):
    if isinstance(args, (str, bytes)):
        s = args.decode('utf-8', 'replace') if isinstance(args, bytes) else args
        if any(w in s for w in ('ls-remote', ' fetch', ' push', ' pull', 'gh ', 'curl ')):
            _log('REFUSED a shell command naming the network: ' + s)
            return [sys.executable, '-c', 'import sys;sys.stderr.write("REPLAY: NO NETWORK\\n");sys.exit(2)']
        return args
    a = [os.fspath(x) if not isinstance(x, str) else x for x in args]
    if not a:
        return args
    exe = os.path.basename(a[0]).lower()
    if exe in ('gh', 'gh.exe', 'curl', 'curl.exe', 'wget', 'wget.exe'):
        _log('REFUSED ' + ' '.join(a[:3]))
        return [sys.executable, '-c', 'import sys;sys.stderr.write("REPLAY: NO NETWORK\\n");sys.exit(2)']
    if exe not in ('git', 'git.exe'):
        return args
    repo, i = cwd or os.getcwd(), 1
    while i < len(a) and a[i].startswith('-'):
        if a[i] == '-C' and i + 1 < len(a):
            repo = os.path.join(repo, a[i + 1]) if not os.path.isabs(a[i + 1]) else a[i + 1]
            i += 2
        elif a[i] == '-c' and i + 1 < len(a):
            i += 2
        else:
            i += 1
    sub = a[i] if i < len(a) else ''
    if sub == 'ls-remote':
        text, code = _lsremote(repo, a[i + 1:])
        _log('LS-REMOTE served from the clone`s own refs: %d refs' % text.count('\n'))
        return [sys.executable, '-c', 'import sys;sys.stdout.write(%r);sys.exit(%d)' % (text, code)]
    if sub in ('fetch', 'push', 'pull') or (sub == 'remote' and 'update' in a) or (sub == 'clone' and any(x.startswith(('http', 'git@', 'ssh:')) for x in a)):
        _log('REFUSED git ' + sub)
        return [sys.executable, '-c', 'import sys;sys.stderr.write("REPLAY: NO NETWORK\\n");sys.exit(2)']
    return args
class _Popen(_RP):
    def __init__(self, args, *a, **k):
        super().__init__(_rewrite(args, k.get('cwd')), *a, **k)
subprocess.Popen = _Popen
_rconnect = socket.socket.connect
def _connect(self, addr):
    host = addr[0] if isinstance(addr, tuple) else addr
    if host not in ('127.0.0.1', 'localhost', '::1'):
        _log('REFUSED a socket to the network')
        raise OSError('REPLAY: NO NETWORK')
    return _rconnect(self, addr)
socket.socket.connect = _connect
'''


def _code_files(root):
    out = []
    for dp, dn, fn in os.walk(os.path.join(root, 'tools')):
        dn[:] = [d for d in dn if d != '__pycache__']
        out += [os.path.join(dp, f) for f in fn if f.endswith(('.py', '.tpl'))]
    return out


def make(name, rev, stamp, overlay=()):
    if not re.match(r'^[A-Za-z0-9]+$', name):
        raise Refused('a replay`s name is letters and digits')
    if _top_of(name):
        raise Refused('a replay named %s stands -- close it first' % name)
    pp = _pp()
    before = dict(relay=full_state(RELAY), pp=full_state(pp))
    if _git(VOLUME, 'rev-parse', '--show-toplevel', check=False).strip():
        raise Refused('the data volume`s root lies inside a repository -- nothing made')
    top = os.path.join(VOLUME, '%s%s_%d' % (PREFIX, name, int(time.time())))
    root, ppc, site = os.path.join(top, 'relay'), os.path.join(top, 'pp'), os.path.join(top, 'site')
    os.makedirs(os.path.join(site, 'tmp'))
    meta = dict(name=name, rev=rev, stamp=stamp, made=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), before=before)
    _meta_put(top, meta)
    rows = []
    _git(VOLUME, 'clone', '--quiet', '--shared', '--no-checkout', RELAY, root)
    full = _git(RELAY, 'rev-parse', '--verify', rev + '^{commit}').strip()
    _git(root, 'checkout', '--quiet', '--force', '--detach', full)
    rows.append(('THE RELAY: the snapshot`s tree and HEAD at', full[:12]))
    ep = _epoch(stamp)
    pprev = _git(pp, 'rev-list', '-1', '--before=%d' % ep, '--first-parent', 'main').strip()
    _git(VOLUME, 'clone', '--quiet', '--shared', '--no-checkout', pp, ppc)
    _git(ppc, 'checkout', '--quiet', '--force', '--detach', pprev)
    rows.append(('THE PAPERS: the clone`s tree and HEAD at the last commit of main at or before %s' % stamp, pprev[:12]))
    # THE TREE AT THE CLOCK
    cand = set(x for x in _git(RELAY, 'diff', '--name-only', full, '--', 'data', 'tools').split(NL) if x.strip())
    cand |= set(x for x in _git(RELAY, 'ls-files', '--others', '--exclude-standard', '--', 'data', 'tools').split(NL) if x.strip())
    cand -= set(overlay)
    copied, later, gone = [], [], []
    for rel in sorted(cand):
        src = os.path.join(RELAY, *rel.split('/'))
        if not os.path.isfile(src):
            gone.append(rel)
            continue
        if os.path.getmtime(src) <= ep:
            dst = os.path.join(root, *rel.split('/'))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            copied.append(rel)
        else:
            later.append(rel)
    rows.append(('THE TREE AT THE CLOCK: paths changed against the commit or untracked, under data/ and tools/', len(cand)))
    rows.append(('  copied in, last written at or before the clock', len(copied)))
    rows.append(('  left at the commit, last written after the clock', len(later)))
    rows.append(('  absent from the live relay', len(gone)))
    # THE OVERLAY
    tracked_at = set(x for x in _git(root, 'ls-files').split(NL) if x.strip())
    for rel in overlay:
        dst = os.path.join(root, *rel.split('/'))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(os.path.join(RELAY, *rel.split('/')), dst)
    rows.append(('THE OVERLAY: the slice`s files from the live relay', ', '.join(overlay) or 'NONE'))
    # THE CODE: the two drive paths
    rf, pf = _forms(RELAY), _forms(pp)
    changed = []
    for f in _code_files(root):
        b = open(f, 'rb').read()
        t = b.decode('utf-8', 'surrogateescape')
        t2 = t
        for form in pf:
            t2 = t2.replace(form, _to(form, ppc))
        for form in rf:
            t2 = re.sub(re.escape(form) + r'(?![A-Za-z0-9_])', _to(form, root).replace('\\', '\\\\'), t2)
        if t2 != t:
            open(f, 'wb').write(t2.encode('utf-8', 'surrogateescape'))
            changed.append(os.path.relpath(f, root).replace(os.sep, '/'))
    left_pp = sum(1 for f in _code_files(root) if any(x.lower() in open(f, encoding='utf-8', errors='replace').read().lower() for x in pf))
    rows.append(('THE CODE: files whose drive paths were set to the snapshot`s and the clone`s', len(changed)))
    rows.append(('  code files naming the papers` own folder after it', left_pp))
    sw = sorted(set(changed + list(overlay)) & tracked_at)
    for i in range(0, len(sw), 200):
        _git(root, 'update-index', '--skip-worktree', '--', *sw[i:i + 200])
    new = sorted(set(overlay) - tracked_at)
    with open(os.path.join(root, '.git', 'info', 'exclude'), 'a', encoding='utf-8') as fh:
        fh.write(NL.join('/' + x for x in new) + NL)
    rows.append(('  marked skip-worktree in the snapshot ; new overlay files excluded', '%d ; %d' % (len(sw), len(new))))
    with open(os.path.join(site, 'sitecustomize.py'), 'w', encoding='utf-8') as fh:
        fh.write(SITE)
    after = dict(relay=full_state(RELAY), pp=full_state(pp))
    rows.append(('N4 AT MAKE: the relay`s and the papers` full state unmoved', before == after))
    meta.update(pprev=pprev, copied=copied, later=later, changed=len(changed))
    _meta_put(top, meta)
    if before != after:
        raise Refused('THE RELAY`S OR THE PAPERS` STATE MOVED WHILE THE REPLAY WAS MADE')
    return rows


def run(name, stamp, argv, cache=True, timeout=3000):
    j = _meta(name)
    env = dict(os.environ)
    env['PYTHONPATH'] = j['site']
    env['RELAY_REPLAY_CLOCK'] = stamp
    env['RELAY_REPLAY_DIR'] = j['site']
    for k in ('TEMP', 'TMP', 'TMPDIR'):   # the run cache and the state cache inside the replay's folder
        env[k] = os.path.join(j['site'], 'tmp')
    env['RELAY_REPLAY_LOG'] = os.path.join(j['site'], 'log_%s.txt' % re.sub(r'[^A-Za-z0-9]', '_', '_'.join(argv[-3:]))[:60])
    env['PYTHONIOENCODING'] = 'utf-8'
    if not cache:
        env['RELAY_STATE_CACHE'] = 'off'
    if os.path.exists(env['RELAY_REPLAY_LOG']):
        os.remove(env['RELAY_REPLAY_LOG'])
    t0 = time.time()
    r = subprocess.run([sys.executable, '-X', 'utf8', '-u'] + argv, cwd=j['root'], env=env, capture_output=True, timeout=timeout)
    out = r.stdout.decode('utf-8', 'replace').replace('\r', '')
    err = r.stderr.decode('utf-8', 'replace').replace('\r', '')
    for k, role in ((j['root'], 'the snapshot'), (j['pp'], 'the papers` clone'), (j['site'], 'the replay`s module'), (j['top'], 'the replay`s folder')):
        for f in _forms(k):
            out, err = out.replace(f, '<%s>' % role), err.replace(f, '<%s>' % role)
    log = io.open(env['RELAY_REPLAY_LOG'], encoding='utf-8').read().split(NL) if os.path.exists(env['RELAY_REPLAY_LOG']) else []
    kinds = {}
    for l in log:
        if l.strip():
            kk = l.split(':')[0]
            kinds[kk] = kinds.get(kk, 0) + 1
    return r.returncode, int(time.time() - t0), out, err, kinds


ARM_ROW = re.compile(r'^  (G-[A-Z0-9-]+)\s+(PASS|FAIL)\s+(PASS|FAIL)\s+(PASS|FAIL)\s+[0-9.]+\s+(.*)$')


def _rows(text):
    return dict((m.group(1), (m.group(2), m.group(3), m.group(4), m.group(5).strip())) for m in (ARM_ROW.match(l) for l in text.split(NL)) if m)


def verdicts(name, act, mode, bank_rev, parts):
    j = _meta(name)
    rows, eq, diff, missing = [], 0, [], []
    for p in parts:
        bank = 'data/%s_%s_%s.txt' % (act, mode, p)
        want = _rows(_git(RELAY, 'show', '%s:%s' % (bank_rev, bank)))
        gp = os.path.join(j['root'], *bank.split('/'))
        got = _rows(io.open(gp, encoding='utf-8', errors='replace').read().replace('\r', '')) if os.path.exists(gp) else None
        if got is None:
            missing.append(p)
            rows.append((p, len(want), 'NOT WRITTEN'))
            continue
        for arm in sorted(set(want) | set(got)):
            w, g = want.get(arm), got.get(arm)
            if w and g and w[:3] == g[:3] and w[3].split(' ')[0] == g[3].split(' ')[0]:
                eq += 1
            else:
                diff.append((p, arm, w, g))
        rows.append((p, len(want), len(got)))
    return rows, eq, diff, missing


def close(name):
    j = _meta(name)
    _rm(j['top'])
    gone = not os.path.exists(j['top'])
    after = dict(relay=full_state(RELAY), pp=full_state(_pp()))
    return gone, after == j['before'], j['before'], after


def main(argv):
    if argv[:1] == ['make'] and len(argv) >= 4:
        ov = argv[argv.index('--overlay') + 1].split(',') if '--overlay' in argv else []
        for k, v in make(argv[1], argv[2], argv[3], ov):
            print('  %-96s %s' % (k, v))
        return 0
    if argv[:1] == ['run'] and '--' in argv:
        i = argv.index('--')
        rc, secs, out, err, kinds = run(argv[1], argv[2], argv[i + 1:], cache='off' not in argv[3:i])
        print(out[-6000:])
        if err.strip():
            print('### STDERR, the last lines:' + NL + NL.join(err.strip().split(NL)[-12:]))
        print('### ### **THE REPLAY`S RUN: EXIT %d ; %d s ; THE MODULE`S LOG %s.**' % (rc, secs, ', '.join('%s %d' % kv for kv in sorted(kinds.items())) or 'EMPTY'))
        return 0
    if argv[:1] == ['verdicts'] and len(argv) >= 5:
        parts = argv[5].split(',') if len(argv) > 5 else ['standing-a1', 'standing-a2', 'standing-c', 'standing-b1', 'standing-b2a', 'standing-b2b',
                                                          'standing-b2c', 'standing-b2d', 'standing-b3', 'act']
        rows, eq, diff, missing = verdicts(argv[1], argv[2], argv[3], argv[4], parts)
        for p, w, g in rows:
            print('  %-14s the act`s arms %3d ; the replay`s %s' % (p, w, g))
        for p, arm, w, g in diff:
            print('  DIFFERS %-12s %-34s the act`s %s ; the replay`s %s' % (p, arm, w and ' '.join(w[:3]) + ' ' + w[3][:80], g and ' '.join(g[:3]) + ' ' + g[3][:80]))
        print('### ### **THE VERDICTS: EQUAL %d ; DIFFERING %d ; PARTS NOT WRITTEN %s.**' % (eq, len(diff), ', '.join(missing) or 'NONE'))
        return 0
    if argv[:1] == ['close'] and len(argv) == 2:
        gone, same, b, a = close(argv[1])
        print('  the snapshot, the papers` clone and the module`s folder removed: %s' % gone)
        print('  N4 AT CLOSE: the relay`s full state at make and now: HEAD %s / %s ; status lines %d / %d ; EQUAL %s' % (
            b['relay']['head'][:12], a['relay']['head'][:12], b['relay']['lines'], a['relay']['lines'], b['relay'] == a['relay']))
        print('  N4 AT CLOSE: the papers` full state at make and now: HEAD %s / %s ; status lines %d / %d ; EQUAL %s' % (
            b['pp']['head'][:12], a['pp']['head'][:12], b['pp']['lines'], a['pp']['lines'], b['pp'] == a['pp']))
        return 0 if gone and same else 1
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
