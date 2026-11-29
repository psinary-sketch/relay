# -*- coding: utf-8 -*-
"""standing/replayenv.py -- A REPLAY OF A STEP OF AN ACT'S CLOSE, IN A SNAPSHOT, AS ITS INPUTS STOOD AT ITS CLOCK ((R382)(4) [S3]'s control
and (5), tools/standing/ v1.39.10; v1.39.11 the git state at the clock, the code's bytes served as written, N4 at every run, the probe and
the bank, b772). Written by the Write and Edit tools; committed before it runs ((R382) N2).

A suite part reads more than the relay's tree at a commit: the papers' repository, the session's transcript, each repository's branches and
remote refs, the clock, and code naming the relay and the papers by their drive paths (697 and 875 tracked code files, scratch
hardpaths772.py, 05:06:14Z). The replay sets each as it stood at the step's banked clock, inside one folder it makes and removes:

  THE RELAY      a clone sharing the relay's objects, on the data volume beside the relay; its refs as the relay's own stood at the clock
                 (v1.39.11: each branch and remote-tracking ref by its reflog's last entry at or before the clock, a ref with no entry then
                 absent, each tag whose date is at or before it), HEAD on main where main stood at the commit asked, else detached at it;
                 its push address set to a folder that is none; then THE TREE AT THE CLOCK: each path the live relay holds changed against
                 that commit under data/ and tools/, copied in where its bytes were last written at or before the clock
  THE PAPERS     a clone of the papers' repository the same way, main where its reflog stood at the clock
  THE CODE       in every code file of the snapshot (tools/, .py and .tpl), the relay's drive path set to the snapshot's and the papers' to the
                 clone's, each changed tracked file marked skip-worktree; v1.39.11: each such file's bytes as they stood kept beside, and a
                 read of the file by `open` served those bytes, so an arm that reads a tool against its blob reads it unedited (the first
                 replay's standing-a2: G-INSTRUMENTS-UNEDITED differing for the rewrite, 05:48Z); the code that runs is the rewritten
  THE OVERLAY    the files named copied from the live relay (the slice's tools), skip-worktree where tracked, excluded where new
  THE CHILD      every python of the step started with a module of this tool on its path (sitecustomize): the clock running from the stamp;
                 each session transcript read as it stood at the stamp; `git ls-remote` answered from the clone's own remote-tracking refs and
                 tags; any fetch, push, pull, network clone, gh or curl refused, by subprocess and by os.system (N1); no bytecode written
  N4             v1.39.11: the relay's and the papers' full state (HEAD, refs, the index's entries, every status line with the bytes' sha256)
                 read before and after every run, and at make and at close, the relay's differing paths named; nothing is written in either

The folders are named by role in what is printed, never by path; the papers' path and their file names are never printed.

  python -X utf8 -u tools/standing/replayenv.py make <name> <rev> <stamp> [--overlay <path>,...] [--blob <rev>:<path>,...] [--pp-blob <rev>:<path>,...]
  python -X utf8 -u tools/standing/replayenv.py probe <name> <act> <stamp>          the environment's planted controls, run in the replay
  python -X utf8 -u tools/standing/replayenv.py run <name> <stamp> [--cache off] -- <tool argv in the snapshot>
  python -X utf8 -u tools/standing/replayenv.py verdicts <name> <act> <mode> <bank rev> [<parts>] [--as <stem>] [--seal <from>..<to>] [--apart <arm>,...] [--bank]
  python -X utf8 -u tools/standing/replayenv.py rootcheck <name> <act> <root> [--as <stem>] [--bank]
  python -X utf8 -u tools/standing/replayenv.py close <name> [--bank]

v1.39.18, (R382)(5) and the author's answer of 2026-11-29 (data/b772_put_1.json, Option 1 with its condition): THE CLOSE'S REPLAY.
  --blob         a relay file set from a commit's blob, as git checks it out (cat-file --filters): an input b771's close took, by its blob
  --pp-blob      the same in the papers' clone's working tree, uncommitted (the trail b771 wrote to OPEN_TRAILS at 20:09:41Z and committed
                 at 21:42:49Z stood in the working tree through its pre-push suite); the papers' file names never printed, their count alone
  --as           the bank's stem: data/<act>_<stem>.txt and .json (s3_controls where none is given, [S3]'s control as banked)
  --seal         G-SEAL-HASHES's files: each sealed tool whose bytes, as the arm reads them in the snapshot, differ from the act's seal bank,
                 with the commits of <from>..<to> in the live relay that changed it -- the author's condition: each such file one that a
                 slice of (4) changed, a differing file no slice changed counting as a moved verdict under (5)'s second sentence
  rootcheck      the root the replay's root route wrote (data/<act>_act_root.json's root) and the root arm's verdict line, against <root>
v1.39.19: THE FILES' TIMES AT THE CLOCK -- each tracked file the clones check out given the live time where at or before the clock, else the
  HEAD commit's time; a blob's file its commit's time (the first root replay's arm read all 311 banks as written after the root, 09:47Z)
v1.39.20, b772 events (47), the first pre-push replay read as a diagnostic: a file whose live time is after the clock given its own last
  commit's time at or before HEAD (data/b675_corrigenda.txt, written by b772 after the clock, read as written after b771's root under the
  HEAD commit's); --seal also lists each file the act's sealed list takes from its directories beyond the seal's names (ADDED);
  --apart       arms read apart beside G-SEAL-HASHES, by the author's word alone, each reading the same listing (a moved verdict where a
                 listed file no slice changed); none by default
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
NOWHERE = 'replay-push-refused-no-such-folder'
sys.path.insert(0, T)
# ### one folder a replay: <volume>/relay_replay_<name>_<epoch>/ holding relay/ (the snapshot), pp/ (the papers' clone) and site/ (the module,
# ### the bytes kept, its logs, the transcripts at the clock, the child's temporary folder with the run and state caches, and replay.json)


class Refused(Exception):
    pass


def _git(repo, *a, check=True, raw=False, inp=None):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True, input=inp)
    if check and r.returncode != 0:
        raise Refused('git %s: exit %d: %s' % (a[0], r.returncode, r.stderr.decode('utf-8', 'replace').strip()[:160]))
    return r.stdout if raw else r.stdout.decode('utf-8', 'replace')


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _pp():
    import standing.orders as OR   # the papers' place as the handoff page reads it; never printed
    return OR.PP


def full_state(repo, rows=False):
    """HEAD, the refs' digest, the index's entries' digest (v1.39.11: `ls-files --stage`, not the file's bytes, which a status read refreshes),
    and every status line (untracked included) with the sha256 of the path's bytes; with rows, the lines themselves."""
    out = []
    for l in _git(repo, 'status', '--porcelain', '--untracked-files=all').split(NL):
        if len(l) > 3:
            p = l[3:].split(' -> ')[-1].strip().strip('"')
            fp = os.path.join(repo, *p.split('/'))
            out.append(l[:2] + ' ' + p + ' ' + (_sha(open(fp, 'rb').read()) if os.path.isfile(fp) else '-'))
    out.sort()
    j = dict(head=_git(repo, 'rev-parse', 'HEAD').strip(), refs=_sha(_git(repo, 'for-each-ref', '--format=%(refname) %(objectname)', raw=True)),
             index=_sha(_git(repo, 'ls-files', '--stage', raw=True)), status=_sha(NL.join(out).encode('utf-8')), lines=len(out))
    if rows:
        j['rows'] = out
    return j


def _same(a, b):
    return all(a[k] == b[k] for k in ('head', 'refs', 'index', 'status'))


def _moved_paths(a_rows, b_rows):
    a = dict((r.rsplit(' ', 1)[0], r) for r in a_rows)
    b = dict((r.rsplit(' ', 1)[0], r) for r in b_rows)
    return sorted(set(k[3:] for k in set(a) ^ set(b)) | set(k[3:] for k in set(a) & set(b) if a[k] != b[k]))


def _top_of(name):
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
    t = target.rstrip('/\\').replace('\\', '/')
    if form.startswith('/') and len(t) > 2 and t[1] == ':':
        return '/' + t[0].lower() + t[2:]
    if '\\\\' in form:
        return t.replace('/', '\\\\')
    if '\\' in form:
        return t.replace('/', '\\')
    return t


# ================================================================ v1.39.11: the refs as they stood at the clock
LOGLINE = re.compile(r'^([0-9a-f]{40}) ([0-9a-f]{40}) .*> (\d+) [+-]\d{4}$')
ZERO = '0' * 40


def _gitdir(repo):
    g = _git(repo, 'rev-parse', '--git-dir').strip()
    return g if os.path.isabs(g) else os.path.join(repo, g)


def _logged(gd, ref, ep):
    """(the ref's value at the clock or None where absent then, the reflog read?) -- its last entry at or before the clock; no line printed."""
    p = os.path.join(gd, 'logs', *ref.split('/'))
    if not os.path.isfile(p):
        return None, False
    ents = []
    for l in io.open(p, encoding='utf-8', errors='replace'):
        m = LOGLINE.match(l.split('\t', 1)[0].rstrip())
        if m:
            ents.append((m.group(1), m.group(2), int(m.group(3))))
    if not ents:   # ### v1.39.14: a reflog whose entries were all expired: the ref unmoved since, as it stands
        return None, False
    le = [e for e in ents if e[2] <= ep]
    # ### v1.39.14: no entry at or before the clock: the value before the first entry kept (an expired history leaves an update first, its
    # ### old value the ref's then); absent only where that first entry created the ref (v1.39.13 read every such ref absent: 318 at 06:12Z)
    val = le[-1][1] if le else ents[0][0]
    return (None if val == ZERO else val), True


def refs_at(repo, ep):
    """{ref: sha} for refs/heads, refs/remotes and refs/tags as they stood at the clock; (refs, counts)."""
    gd = _gitdir(repo)
    out, c = {}, dict(heads=0, remotes=0, tags=0, unlogged=0, absent=0, absent_heads=0, absent_remotes=0, absent_tags=0)
    for l in _git(repo, 'for-each-ref', '--format=%(refname) %(objectname) %(creatordate:unix)', 'refs/heads', 'refs/remotes', 'refs/tags').split(NL):
        p = l.split(' ')
        if len(p) < 3 or p[0].endswith('/HEAD'):
            continue
        ref, sha, when = p[0], p[1], int(p[2] or 0)
        if ref.startswith('refs/tags/'):
            if when <= ep:
                out[ref] = sha
                c['tags'] += 1
            else:
                c['absent'] += 1
                c['absent_tags'] += 1
            continue
        val, logged = _logged(gd, ref, ep)
        if not logged:
            val = sha
            c['unlogged'] += 1
        if val is None:
            c['absent'] += 1
            c['absent_heads' if ref.startswith('refs/heads/') else 'absent_remotes'] += 1
            continue
        out[ref] = val
        c['heads' if ref.startswith('refs/heads/') else 'remotes'] += 1
    return out, c


def _set_refs(clone, refs, origin_from):
    """the clone's refs set to `refs`; its remote-tracking refs read from the live repository's own remote-tracking refs (origin_from)."""
    have = [l.split(' ')[0] for l in _git(clone, 'for-each-ref', '--format=%(refname)').split(NL) if l.strip()]
    if have:   # ### v1.39.13: --no-deref, so the symbolic origin/HEAD is removed as itself and not as a second update of origin/main
        _git(clone, 'update-ref', '--no-deref', '--stdin', inp=(''.join('delete %s\n' % r for r in have)).encode('utf-8'))
    bad = 0
    for ref, sha in sorted(refs.items()):
        r = subprocess.run(['git', '-C', clone, 'update-ref', ref, sha], capture_output=True)
        bad += r.returncode != 0
    return bad


SITE = r'''# -*- coding: utf-8 -*-
# the startup module of a replay (tools/standing/replayenv.py): the clock, the transcripts at the clock, the code's bytes as written, no network
import builtins, calendar, datetime as _dt, hashlib, io, json, os, socket, subprocess, sys, time as _t
sys.dont_write_bytecode = True
_STAMP = os.environ.get('RELAY_REPLAY_CLOCK')
_LOG = os.environ.get('RELAY_REPLAY_LOG')
_SITE = os.environ.get('RELAY_REPLAY_DIR', '')
_ropen, _rio = builtins.open, io.open
def _log(s):
    if _LOG:
        with _ropen(_LOG, 'a', encoding='utf-8') as fh:
            fh.write(s.replace('\n', ' ')[:300] + '\n')
try:
    with _ropen(os.path.join(_SITE, 'kept.json'), encoding='utf-8') as fh:
        _KEPT = dict((k.lower(), v) for k, v in json.load(fh).items())
except (OSError, ValueError):
    _KEPT = {}
def _norm(f):
    try:
        return os.path.abspath(os.fspath(f)).replace('\\', '/').lower()
    except TypeError:
        return None
def _reading(mode):
    return not any(c in mode for c in 'wax+')
_SEEN = {}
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
    def _at_clock(k):
        if k not in _SEEN:
            with _ropen(k, 'rb') as fh:
                data = fh.read()
            keep = []
            for ln in data.split(b'\n'):
                i = ln.find(b'"timestamp":"')
                if i >= 0 and ln[i + 13:i + 32] > _CUT:
                    break
                keep.append(ln)
            out = os.path.join(_SITE, 'transcript_%d_%s.jsonl' % (os.getpid(), hashlib.sha256(k.encode('utf-8')).hexdigest()[:10]))
            with _ropen(out, 'wb') as fh:
                fh.write(b'\n'.join(keep))
            _SEEN[k] = out
            _log('TRANSCRIPT at the clock: lines %d of %d' % (len(keep), data.count(b'\n') + 1))
        return _SEEN[k]
def _open(file, mode='r', *a, **k):
    if not isinstance(file, int) and _reading(mode):
        n = _norm(file)
        if n is not None:
            if _STAMP and n.endswith('.jsonl') and '/.claude/projects/' in n:
                file = _at_clock(os.path.abspath(os.fspath(file)))
            elif n in _KEPT:
                file = _KEPT[n]
    return _ropen(file, mode, *a, **k)
builtins.open = _open
io.open = _open
_RP = subprocess.Popen
_NET = ('ls-remote', ' fetch', ' push', ' pull', 'gh ', 'curl ', 'wget ')
def _refuse(why):
    _log('REFUSED ' + why)
    return [sys.executable, '-c', 'import sys;sys.stderr.write("REPLAY: NO NETWORK\\n");sys.exit(2)']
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
        if any(w in s for w in _NET):
            return _refuse('a shell command naming the network: ' + s)
        return args
    a = [os.fspath(x) if not isinstance(x, str) else x for x in args]
    if not a:
        return args
    exe = os.path.basename(a[0]).lower()
    if exe in ('gh', 'gh.exe', 'curl', 'curl.exe', 'wget', 'wget.exe'):
        return _refuse(' '.join(a[:3]))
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
        return _refuse('git ' + sub)
    return args
class _Popen(_RP):
    def __init__(self, args, *a, **k):
        super().__init__(_rewrite(args, k.get('cwd')), *a, **k)
subprocess.Popen = _Popen
_rsystem = os.system
def _system(cmd):
    if any(w in (cmd or '') for w in _NET):
        _log('REFUSED os.system naming the network')
        return 2
    return _rsystem(cmd)
os.system = _system
_rconnect = socket.socket.connect
def _connect(self, addr):
    host = addr[0] if isinstance(addr, tuple) else addr
    if host not in ('127.0.0.1', 'localhost', '::1'):
        _log('REFUSED a socket to the network')
        raise OSError('REPLAY: NO NETWORK')
    return _rconnect(self, addr)
socket.socket.connect = _connect
'''

PROBE = r'''# -*- coding: utf-8 -*-
# the replay's environment, its planted controls (tools/standing/replayenv.py probe): read in the replay, nothing written but the log
import calendar, io, json, os, subprocess, sys, time
act, stamp, rev, pprev = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
root = os.getcwd()
pp = os.path.join(os.path.dirname(root), 'pp')
sys.path.insert(0, os.path.join(root, 'tools'))
out = []
def row(name, ok, det):
    out.append((name, bool(ok), det))
def g(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace').strip(), r.stderr.decode('utf-8', 'replace').strip()
ep = calendar.timegm(time.strptime(stamp, '%Y-%m-%dT%H:%M:%SZ'))
row('P1 the clock runs from the stamp', abs(time.time() - ep) < 600, 'the child`s clock %+d s from the stamp' % int(time.time() - ep))
try:
    import standing.chain as CH
    K = __import__('%s_worklist' % act)
    tp = '%s/%s.jsonl' % (CH.PROJ, K.SESSION_ID)
    last = ''
    for ln in open(tp, encoding='utf-8', errors='replace'):
        i = ln.find('"timestamp":"')
        if i >= 0:
            last = ln[i + 13:i + 32]
    row('P2 the act`s session transcript read as it stood at the clock: its last stamp at or before it', last and last <= stamp[:19],
        'the last stamp read %s' % (last or 'NONE'))
except Exception as e:
    row('P2 the act`s session transcript read as it stood at the clock: its last stamp at or before it', False, type(e).__name__)
kept = json.load(open(os.path.join(os.environ['RELAY_REPLAY_DIR'], 'kept.json'), encoding='utf-8'))
rel = sorted(k for k in kept if k.replace('\\', '/').lower().endswith('/tools/%s_worklist.py' % act))
if rel:
    disk = io.FileIO(rel[0]).read()
    served = open(rel[0], 'rb').read()
    blob = subprocess.run(['git', '-C', root, 'show', 'HEAD:tools/%s_worklist.py' % act], capture_output=True).stdout
    eq = served.replace(b'\r\n', b'\n') == blob.replace(b'\r\n', b'\n')
    row('P3 a rewritten tool read by open: its bytes as written (its blob at HEAD), the bytes on disk the rewrite', eq and disk != served,
        'served equal to the blob %s ; on disk differing %s' % (eq, disk != served))
else:
    row('P3 a rewritten tool read by open: its bytes as written', False, 'the act`s worklist not among the rewritten files')
rc1, head, _e = g(root, 'rev-parse', 'HEAD')
rc2, cur, _e = g(root, 'branch', '--show-current')
row('P4 the snapshot at the commit asked, on main', head.startswith(rev) and cur == 'main', 'HEAD %s ; the branch %s' % (head[:12], cur or 'DETACHED'))
rc3, phead, _e = g(pp, 'rev-parse', 'HEAD')
rc4, pcur, _e = g(pp, 'branch', '--show-current')
row('P5 the papers` clone at main as it stood at the clock', phead.startswith(pprev) and pcur == 'main', 'HEAD %s ; the branch %s' % (phead[:12], pcur or 'DETACHED'))
rc5, lsr, _e = g(root, 'ls-remote', 'origin')
row('P6 ls-remote answered from the clone`s own refs', rc5 == 0 and lsr.count('\t') > 0, 'refs %d' % lsr.count('\t'))
rc6, _o, e6 = g(root, 'push', 'origin', 'main')
rc7, _o, e7 = g(root, 'fetch', 'origin')
row('P7 a push and a fetch refused by the module', rc6 == 2 and rc7 == 2 and 'NO NETWORK' in e6 and 'NO NETWORK' in e7, 'exits %d and %d' % (rc6, rc7))
rc8 = os.system('git push origin main')
row('P8 a push by os.system refused', rc8 == 2, 'exit %d' % rc8)
rc9, purl, _e = g(root, 'config', '--get', 'remote.origin.pushurl')
rc10, ppurl, _e = g(pp, 'config', '--get', 'remote.origin.pushurl')
row('P9 the push address of both clones a folder that is none', purl.endswith('%s') and ppurl.endswith('%s') and not os.path.exists(purl), 'set %s and %s' % (
    purl.endswith('%s'), ppurl.endswith('%s')))
rc11, wt, _e = g(root, 'status', '--porcelain', '--', 'tools')
row('P10 the rewritten code hidden from the snapshot`s status (skip-worktree)', rc11 == 0 and not [l for l in wt.split('\n') if l.startswith(' M')],
    'modified lines under tools/ %d' % len([l for l in wt.split('\n') if l.startswith(' M')]))
print(json.dumps(out))
'''.replace("'%s'", "'" + NOWHERE + "'")


def _code_files(root):
    out = []
    for dp, dn, fn in os.walk(os.path.join(root, 'tools')):
        dn[:] = [d for d in dn if d != '__pycache__']
        out += [os.path.join(dp, f) for f in fn if f.endswith(('.py', '.tpl'))]
    return out


def _blob_put(clone, spec):
    """v1.39.18: write <rev>:<path>'s blob into the clone's working tree as git checks it out; returns the path."""
    r, p = spec.split(':', 1)
    data = _git(clone, 'cat-file', '--filters', '%s:%s' % (r, p), raw=True)
    dst = os.path.join(clone, *p.split('/'))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, 'wb') as fh:
        fh.write(data)
    ct = int(_git(clone, 'log', '-1', '--format=%ct', r).strip())   # ### v1.39.19: the blob's file at its commit's time
    os.utime(dst, (ct, ct))
    return p


def _times(live, clone, ep, skip):
    """v1.39.19, b772 events (42): THE FILES' TIMES AT THE CLOCK. A clone checks its files out at the make's own time, and the root arm's order
    (tools/b698_record.py :1346) read each of b771's 311 banks as written after its root. Each tracked file of the clone not in `skip` is given
    the live repository's time for it where that is at or before the clock, else (v1.39.20, b772 events (47)) its own last commit's time at
    or before the clone's HEAD, where v1.39.19 gave it the HEAD commit's: data/b675_corrigenda.txt, written by b772 after b771's clock and
    last committed at 2026-11-28T04:33:30Z, read as written after b771's root under the HEAD commit's 20:08:02Z. Returns (live, commit)."""
    n_live = n_commit = 0
    head_ct = int(_git(clone, 'log', '-1', '--format=%ct', 'HEAD').strip())
    for rel in (x for x in _git(clone, 'ls-files').split(NL) if x.strip()):
        if rel in skip:
            continue
        dst = os.path.join(clone, *rel.split('/'))
        if not os.path.isfile(dst):
            continue
        src = os.path.join(live, *rel.split('/'))
        t = os.path.getmtime(src) if os.path.isfile(src) else None
        if t is not None and t <= ep:
            n_live += 1
        else:
            ct = _git(clone, 'log', '-1', '--format=%ct', 'HEAD', '--', rel, check=False).strip()
            t = int(ct) if ct.isdigit() else head_ct
            n_commit += 1
        os.utime(dst, (t, t))
    return n_live, n_commit


def make(name, rev, stamp, overlay=(), blobs=(), ppblobs=()):
    if not re.match(r'^[A-Za-z0-9]+$', name):
        raise Refused('a replay`s name is letters and digits')
    if _top_of(name):
        raise Refused('a replay named %s stands -- close it first' % name)
    pp = _pp()
    before = dict(relay=full_state(RELAY, rows=True), pp=full_state(pp))
    if _git(VOLUME, 'rev-parse', '--show-toplevel', check=False).strip():
        raise Refused('the data volume`s root lies inside a repository -- nothing made')
    top = os.path.join(VOLUME, '%s%s_%d' % (PREFIX, name, int(time.time())))
    root, ppc, site = os.path.join(top, 'relay'), os.path.join(top, 'pp'), os.path.join(top, 'site')
    os.makedirs(os.path.join(site, 'tmp'))
    os.makedirs(os.path.join(site, 'kept'))
    meta = dict(name=name, rev=rev, stamp=stamp, made=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), before=before, runs=[])
    _meta_put(top, meta)
    rows = []
    ep = _epoch(stamp)
    full = _git(RELAY, 'rev-parse', '--verify', rev + '^{commit}').strip()
    for repo, clone, label in ((RELAY, root, 'THE RELAY'), (pp, ppc, 'THE PAPERS')):
        _git(VOLUME, 'clone', '--quiet', '--shared', '--no-checkout', repo, clone)
        refs, c = refs_at(repo, ep)
        bad = _set_refs(clone, refs, repo)
        _git(clone, 'config', 'remote.origin.pushurl', os.path.join(top, NOWHERE))
        main = refs.get('refs/heads/main')
        if label == 'THE RELAY':
            at = full
            on_main = main == full
        else:
            at = main or _git(pp, 'rev-list', '-1', '--before=%d' % ep, '--first-parent', 'main').strip()
            on_main = bool(main)
        if on_main:
            _git(clone, 'checkout', '--quiet', '--force', 'main')
        else:
            _git(clone, 'checkout', '--quiet', '--force', '--detach', at)
        rows.append(('%s: refs at the clock: branches %d, remote-tracking %d, tags %d (with no reflog entry, as they stand %d ; absent then %d: '
                     'branches %d, remote-tracking %d, tags %d) ; refs not set %d' % (label, c['heads'], c['remotes'], c['tags'], c['unlogged'],
                                                                                   c['absent'], c['absent_heads'], c['absent_remotes'], c['absent_tags'], bad), ''))
        rows.append(('  its tree and HEAD at %s' % ('main' if on_main else 'a detached HEAD'), at[:12]))
        if label == 'THE RELAY':
            rows.append(('  main at the clock %s the commit asked' % ('EQUAL TO' if main == full else 'NOT'), (main or 'NONE')[:12]))
        else:
            meta['pprev'] = at
            for spec in ppblobs:
                _blob_put(clone, spec)
            rows.append(('  its working files set from a later commit`s blob (--pp-blob), uncommitted, by count', len(ppblobs)))
            rows.append(('  its files` times at the clock (v1.39.20): the live time, at or before the clock ; their last commit`s at or before HEAD', '%d ; %d' % _times(
                pp, clone, ep, set(s.split(':', 1)[1] for s in ppblobs))))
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
    rows.append(('  copied in, last written at or before the clock ; left at the commit, written after ; absent', '%d ; %d ; %d' % (
        len(copied), len(later), len(gone))))
    for spec in blobs:
        _blob_put(root, spec)
    rows.append(('THE INPUTS SET FROM THE ACT`S OWN COMMITS BY THEIR BLOBS (--blob)', ', '.join(blobs) or 'NONE'))
    rows.append(('THE FILES` TIMES AT THE CLOCK (v1.39.20): tracked files given the live time, at or before the clock ; their last commit`s at or before HEAD',
                 '%d ; %d' % _times(RELAY, root, ep, set(copied) | set(s.split(':', 1)[1] for s in blobs) | set(overlay))))
    meta['blobs'] = list(blobs)
    meta['ppblobs'] = len(ppblobs)
    tracked_at = set(x for x in _git(root, 'ls-files').split(NL) if x.strip())
    for rel in overlay:
        dst = os.path.join(root, *rel.split('/'))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(os.path.join(RELAY, *rel.split('/')), dst)
    rows.append(('THE OVERLAY: the slice`s files from the live relay', ', '.join(overlay) or 'NONE'))
    rf, pf = _forms(RELAY), _forms(pp)
    changed, kept = [], {}
    for f in _code_files(root):
        b = open(f, 'rb').read()
        t = b.decode('utf-8', 'surrogateescape')
        t2 = t
        for form in pf:
            t2 = t2.replace(form, _to(form, ppc))
        for form in rf:
            t2 = re.sub(re.escape(form) + r'(?![A-Za-z0-9_])', _to(form, root).replace('\\', '\\\\'), t2)
        if t2 != t:
            rel = os.path.relpath(f, root).replace(os.sep, '/')
            kp = os.path.join(site, 'kept', *rel.split('/'))
            os.makedirs(os.path.dirname(kp), exist_ok=True)
            with open(kp, 'wb') as fh:
                fh.write(b)
            kept[os.path.abspath(f).replace('\\', '/')] = kp
            with open(f, 'wb') as fh:
                fh.write(t2.encode('utf-8', 'surrogateescape'))
            changed.append(rel)
    with open(os.path.join(site, 'kept.json'), 'w', encoding='utf-8') as fh:
        json.dump(kept, fh)
    left_pp = sum(1 for f in _code_files(root) if any(x.lower() in open(f, encoding='utf-8', errors='replace').read().lower() for x in pf))
    rows.append(('THE CODE: files whose drive paths were set to the snapshot`s and the clone`s, each one`s bytes kept beside', len(changed)))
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
    with open(os.path.join(site, 'probe.py'), 'w', encoding='utf-8') as fh:
        fh.write(PROBE)
    after = dict(relay=full_state(RELAY, rows=True), pp=full_state(pp))
    same = _same(before['relay'], after['relay']) and _same(before['pp'], after['pp'])
    rows.append(('N4 AT MAKE: the relay`s and the papers` full state unmoved', same))
    meta.update(copied=len(copied), later=len(later), changed=len(changed), make_rows=[[str(k), str(v)] for k, v in rows])
    _meta_put(top, meta)
    if not same:
        raise Refused('THE RELAY`S OR THE PAPERS` STATE MOVED WHILE THE REPLAY WAS MADE: %s' % ', '.join(_moved_paths(before['relay']['rows'],
                                                                                                                after['relay']['rows'])[:20]))
    return rows


def _state_line(root, argv):
    """the part bank's [S3] line, its first words and its readers, where the run wrote a part bank."""
    if '--part' not in argv:
        return ''
    part = argv[argv.index('--part') + 1]
    act = argv[argv.index('--act') + 1] if '--act' in argv else ''
    mode = 'arms_prerun' if '--prerun' in argv else 'checks'
    p = os.path.join(root, 'data', '%s_%s_%s.txt' % (act, mode, part))
    if not os.path.exists(p):
        return 'NO PART BANK'
    t = io.open(p, encoding='utf-8', errors='replace').read()
    m = re.search(r'THE RUN`S STATE: (READ FROM THE CACHE|READ BY THIS PART)[^\n]*?(THE TRANSCRIPT`S READERS[^\n]*)?$', t, re.M)
    ph = re.search(r'the banks and the state (\d+)', t)
    return '%s ; the banks and the state %s s%s' % (m.group(1) if m else 'NO STATE LINE', ph.group(1) if ph else '-',
                                                    (' ; ' + m.group(2)[:220]) if m and m.group(2) else '')


def run(name, stamp, argv, cache=True, timeout=3000):
    j = _meta(name)
    pp = _pp()
    env = dict(os.environ)
    env['PYTHONPATH'] = j['site']
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    env['RELAY_REPLAY_CLOCK'] = stamp
    env['RELAY_REPLAY_DIR'] = j['site']
    for k in ('TEMP', 'TMP', 'TMPDIR'):   # the run cache and the state cache inside the replay's folder
        env[k] = os.path.join(j['site'], 'tmp')
    tag = re.sub(r'[^A-Za-z0-9]', '_', '_'.join(argv[-4:]))[:60]
    env['RELAY_REPLAY_LOG'] = os.path.join(j['site'], 'log_%s.txt' % tag)
    env['PYTHONIOENCODING'] = 'utf-8'
    if not cache:
        env['RELAY_STATE_CACHE'] = 'off'
    if os.path.exists(env['RELAY_REPLAY_LOG']):
        os.remove(env['RELAY_REPLAY_LOG'])
    s0 = dict(relay=full_state(RELAY, rows=True), pp=full_state(pp))
    t0 = time.time()
    r = subprocess.run([sys.executable, '-X', 'utf8', '-u'] + argv, cwd=j['root'], env=env, capture_output=True, timeout=timeout)
    secs = int(time.time() - t0)
    s1 = dict(relay=full_state(RELAY, rows=True), pp=full_state(pp))
    n4r, n4p = _same(s0['relay'], s1['relay']), _same(s0['pp'], s1['pp'])
    moved = _moved_paths(s0['relay']['rows'], s1['relay']['rows'])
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
    rec = dict(argv=' '.join(argv) if not argv[0].endswith('probe.py') else 'the probe', stamp=stamp, cache=cache, exit=r.returncode, secs=secs,
               n4_relay=n4r, n4_pp=n4p, moved=moved[:20], log=kinds, state=_state_line(j['root'], argv),
               at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    j['runs'].append(rec)
    _meta_put(j['top'], j)
    return rec, out, err


ARM_ROW = re.compile(r'^  (G-[A-Z0-9-]+)\s+(PASS|FAIL)\s+(PASS|FAIL)\s+(PASS|FAIL)\s+[0-9.]+\s+(.*)$')
FOOT = re.compile(r'### PART (\S+) : ARMS (\d+) ; LIVE PASSING (\d+) ; LIVE FAILING (\d+)')
COMBINED = re.compile(r'ARMS RUN : (\d+)\. ### LIVE PASSING : (\d+)\. ### LIVE FAILING : (\d+)')
PARTS = ['standing-a1', 'standing-a2', 'standing-c', 'standing-b1', 'standing-b2a', 'standing-b2b', 'standing-b2c', 'standing-b2d', 'standing-b3', 'act']


def _rows(text):
    return dict((m.group(1), (m.group(2), m.group(3), m.group(4), m.group(5).strip())) for m in (ARM_ROW.match(l) for l in text.split(NL)) if m)


def verdicts(name, act, mode, bank_rev, parts):
    j = _meta(name)
    res = dict(parts=[], equal=0, differ=[], missing=[], cadence=[], combined=None)
    for p in parts:
        bank = 'data/%s_%s_%s.txt' % (act, mode, p)
        wt = _git(RELAY, 'show', '%s:%s' % (bank_rev, bank)).replace('\r', '')
        want = _rows(wt)
        wf = FOOT.search(wt)
        gp = os.path.join(j['root'], *bank.split('/'))
        gt = io.open(gp, encoding='utf-8', errors='replace').read().replace('\r', '') if os.path.exists(gp) else None
        wph = re.search(r'the banks and the state (\d+)', wt)
        if gt is None:
            res['missing'].append(p)
            res['parts'].append(dict(part=p, act_rows=len(want), act_foot=int(wf.group(2)) if wf else None, got='NOT WRITTEN'))
            continue
        got = _rows(gt)
        gph = re.search(r'the banks and the state (\d+)', gt)
        if 'NOT RUN BY THE CADENCE' in wt:
            res['cadence'].append((p, 'NOT RUN BY THE CADENCE' in gt))
        for arm in sorted(set(want) | set(got)):
            w, g = want.get(arm), got.get(arm)
            if w and g and w[:3] == g[:3] and w[3].split(' ')[0] == g[3].split(' ')[0]:
                res['equal'] += 1
            else:
                res['differ'].append((p, arm, w and ' '.join(w[:3]) + ' ' + w[3][:60], g and ' '.join(g[:3]) + ' ' + g[3][:60]))
        res['parts'].append(dict(part=p, act_rows=len(want), act_foot=int(wf.group(2)) if wf else None, got=len(got),
                                 act_state=int(wph.group(1)) if wph else None, got_state=int(gph.group(1)) if gph else None))
    wc = COMBINED.search(_git(RELAY, 'show', '%s:data/%s_%s.txt' % (bank_rev, act, mode), check=False))
    gcp = os.path.join(j['root'], 'data', '%s_%s.txt' % (act, mode))
    gc = COMBINED.search(io.open(gcp, encoding='utf-8', errors='replace').read()) if os.path.exists(gcp) else None
    res['combined'] = (wc.groups() if wc else None, gc.groups() if gc else None)
    return j, res


def seal_diff(j, act, rng):
    """v1.39.18, the author's condition on Option 1 (data/b772_put_1.json): [(sealed tool, DIFFERS or ABSENT, [the commits of <from>..<to>
    in the live relay that changed it])] for each sealed tool whose bytes, as the arm reads them in the snapshot (a rewritten file's kept
    bytes, served to `open`), differ from the snapshot's seal bank. v1.39.20, b772 events (47): and each file the act's sealed list takes
    from its directories beyond the seal's names (ADDED), G-SEAL-HASHES wanting the seal's names equal to that list
    (tools/standing/fold/checks.tpl :1283): b771's list reads every VERSION and .py of tools/standing and every .tpl of tools/standing/fold
    but report.tpl (tools/b771_worklist.py :590, :594)."""
    tools = json.load(io.open(os.path.join(j['root'], 'data', '%s_seal_hashes.json' % act), encoding='utf-8')).get('tools') or {}
    kp = os.path.join(j['site'], 'kept.json')
    kept = dict((k.lower(), v) for k, v in json.load(io.open(kp, encoding='utf-8')).items()) if os.path.exists(kp) else {}
    a, b = rng.split('..')

    def commits(t):
        return [l for l in _git(RELAY, 'log', '--format=%h %s', '%s..%s' % (a, b), '--', 'tools/' + t).split(NL) if l.strip()]
    out = []
    for t in sorted(tools):
        f = os.path.abspath(os.path.join(j['root'], 'tools', *t.split('/'))).replace('\\', '/')
        src = kept.get(f.lower()) or (f if os.path.isfile(f) else None)
        h = _sha(open(src, 'rb').read()) if src else None
        if h != tools[t]:
            out.append((t, 'ABSENT' if h is None else 'DIFFERS', commits(t)))
    st = os.path.join(j['root'], 'tools', 'standing')
    dirs = ['standing/' + f for f in os.listdir(st) if f == 'VERSION' or f.endswith('.py')]
    dirs += ['standing/fold/' + f for f in os.listdir(os.path.join(st, 'fold')) if f.endswith('.tpl') and f != 'report.tpl']
    for t in sorted(set(dirs) - set(tools)):
        out.append((t, 'ADDED', commits(t)))
    return out


def rootcheck(name, act, want):
    """v1.39.18: the root the replay's root route wrote and the root arm's verdict line, against `want`."""
    j = _meta(name)
    jp = os.path.join(j['root'], 'data', '%s_act_root.json' % act)
    got = json.load(io.open(jp, encoding='utf-8')).get('root') if os.path.exists(jp) else None
    ap = os.path.join(j['root'], 'data', '%s_root_arm.txt' % act)
    arm = [l for l in io.open(ap, encoding='utf-8').read().split(NL) if l.startswith('### ### **')] if os.path.exists(ap) else []
    live = _git(RELAY, 'show', '%s:data/%s_act_root.json' % (j['rev'], act), check=False)
    try:
        theirs = json.loads(live).get('root') if live.strip() else None
    except ValueError:
        theirs = None
    return j, dict(got=got, want=want, equal=bool(got) and got.startswith(want), arm=arm[-1] if arm else None, at_rev=theirs)


def _cur_act():
    try:
        return json.load(io.open(os.path.join(RELAY, 'data', 'act_current.json'), encoding='utf-8'))['act']
    except (OSError, ValueError, KeyError):
        return 'b000'


def _version():
    return io.open(os.path.join(S, 'VERSION'), encoding='utf-8').read().strip()


def report(j, res, act, mode, bank_rev, stem='s3_controls', seal=None, apart_more=()):
    if stem == 's3_controls':
        head = '%s -- [S3]`S CONTROL, (R382)(4): THE PRE-RUN AT --act %s REPLAYED IN A SNAPSHOT AT %s, ITS VERDICTS AGAINST %s`S BANKS AT %s ' % (
            _cur_act(), act, j['rev'][:8], act, bank_rev)
    else:
        head = '%s -- (R382)(5)`S MEASURE: %s`S CLOSE REPLAYED ON THE REBUILT TOOLS, ITS %s AT --act %s IN A SNAPSHOT AT %s, ITS VERDICTS AGAINST %s`S BANKS AT %s ' % (
            _cur_act(), act, {'checks': 'PRE-PUSH SUITE', 'arms_prerun': 'PRE-RUN'}.get(mode, mode.upper()), act, j['rev'][:8], act, bank_rev)
    L = [head + '(tools/standing/replayenv.py, tools/standing/ %s, %s)' % (_version(), time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '## THE REPLAY MADE (%s; its clock %s)' % (j['made'], j['stamp'])]
    L += ['  %s %s' % (k, v) for k, v in j.get('make_rows') or []]
    L += ['', '## THE RUNS, EACH WITH THE RELAY`S AND THE PAPERS` FULL STATE READ BEFORE AND AFTER IT (N4)']
    for x in j['runs']:
        L.append('  %s at %s, the cache %s: exit %d, %d s ; N4 the relay %s, the papers %s%s ; the module`s log %s' % (
            x['argv'].replace('tools/standing/fold.py checks ', ''), x['stamp'], 'ON' if x['cache'] else 'OFF', x['exit'], x['secs'],
            'EQUAL' if x['n4_relay'] else 'MOVED', 'EQUAL' if x['n4_pp'] else 'MOVED', (' (moved: %s)' % ', '.join(x['moved'])) if x['moved'] else '',
            ', '.join('%s %d' % kv for kv in sorted(x['log'].items())) or 'EMPTY'))
        if x.get('state'):
            L.append('    the part`s state: %s' % x['state'])
        if x.get('probe'):
            L += ['    %s: %s -- %s' % (n, 'AS WANTED' if ok else 'NOT AS WANTED', d) for n, ok, d in x['probe']]
    L += ['', '## THE VERDICTS, PART BY PART (each arm`s LIVE, NEG and POS and its verdict`s first word; the act`s rows read against its foot)']
    for p in res['parts']:
        L.append('  %-14s the act`s arm rows %3d (its foot %s) ; the replay`s %s ; the banks and the state: the act`s %s s, the replay`s %s s' % (
            p['part'], p['act_rows'], p['act_foot'], p['got'], p.get('act_state', '-'), p.get('got_state', '-')))
    for p, ok in res['cadence']:
        L.append('  %-14s NOT RUN BY THE CADENCE at the act ; in the replay %s' % (p, 'THE SAME' if ok else 'NOT THE SAME'))
    for p, arm, w, g in res['differ']:
        L.append('  DIFFERS %-12s %-30s the act`s %s ; the replay`s %s' % (p, arm, w, g))
    wc, gc = res['combined']
    L.append('  THE COMBINED BANK: the act`s ARMS RUN %s, LIVE PASSING %s, LIVE FAILING %s ; the replay`s %s' % (
        wc[0] if wc else '-', wc[1] if wc else '-', wc[2] if wc else '-', ('%s, %s, %s' % gc) if gc else 'NOT WRITTEN'))
    cad_ok = all(ok for _p, ok in res['cadence'])
    yield_ok = all(p['act_foot'] is None or p['act_rows'] == p['act_foot'] for p in res['parts'])
    n4 = 'EQUAL' if all(x['n4_relay'] and x['n4_pp'] for x in j['runs']) else 'MOVED'
    if stem == 's3_controls':
        allok = not res['differ'] and not res['missing'] and cad_ok and yield_ok and wc is not None and gc is not None and tuple(wc) == tuple(gc)
        L += ['', '### ### **[S3]`S CONTROL: %s ; VERDICTS EQUAL %d ; DIFFERING %d ; PARTS NOT WRITTEN %s ; THE COMBINED BANK %s ; N4 AT EVERY RUN %s.**' % (
            'AS WANTED' if allok else 'NOT AS WANTED', res['equal'], len(res['differ']), ', '.join(res['missing']) or 'NONE',
            'EQUAL' if (wc and gc and tuple(wc) == tuple(gc)) else 'NOT EQUAL', n4), '']
        return L, allok
    # ### v1.39.18, the author's Option 1 with its condition (data/b772_put_1.json): G-SEAL-HASHES read apart where every file it reads as
    # ### differing is one a slice of (4) changed; a differing file no slice changed counts as a moved verdict
    seal = seal or []
    L += ['', '## G-SEAL-HASHES`S FILES: each sealed tool whose bytes in the snapshot differ from the seal bank, and each file the act`s sealed list takes '
          'from its directories beyond the seal`s names (ADDED), with the slices` commits that changed it']
    L += ['  %-40s %-8s %s' % (t, k, ' | '.join(cs) if cs else 'NO SLICE CHANGED IT') for t, k, cs in seal] or ['  NONE']
    seal_ok = all(cs for _t, _k, cs in seal)
    apart = [d for d in res['differ'] if d[1] == 'G-SEAL-HASHES']
    agree = bool(apart) == bool(seal)
    L.append('  THE LISTING AND THE ARM: %s' % ('AGREE (the arm differs exactly where files differ)' if agree else
                                            'DISAGREE (the arm %s, the files differing %d)' % ('differs' if apart else 'equal', len(seal))))
    # ### v1.39.20: arms read apart beside G-SEAL-HASHES by the author's word (--apart), each reading the same listing; none by default
    more = [d for d in res['differ'] if d[1] in apart_more]
    if apart_more:
        L.append('  THE ARMS READ APART BESIDE IT BY THE AUTHOR`S WORD (--apart %s): %s' % (','.join(apart_more), '; '.join(
            '%s %s the act`s %s, the replay`s %s' % (p, arm, w, g) for p, arm, w, g in more) or 'NONE DIFFERING'))
    moved = [d for d in res['differ'] if d[1] != 'G-SEAL-HASHES' and d[1] not in apart_more]
    moved += [('-', 'G-SEAL-HASHES', '%s, which no slice changed' % t, '') for t, _k, cs in seal if not cs]
    if apart and not seal:
        moved += apart
    if more and not seal_ok:
        moved += more
    adj = gc
    for d in apart + more:
        if adj and d[2] and d[3] and d[2].split(' ')[0] == 'PASS' and d[3].split(' ')[0] == 'FAIL':
            adj = (adj[0], str(int(adj[1]) + 1), str(int(adj[2]) - 1))
    comb_ok = wc is not None and adj is not None and tuple(wc) == tuple(adj)
    allok = not moved and agree and not res['missing'] and cad_ok and yield_ok and comb_ok
    L += ['  THE COMBINED BANK WITH THE ARMS READ APART: the replay`s %s' % (('%s, %s, %s' % adj) if adj else 'NOT WRITTEN'),
          '', '### ### **(5)`S MEASURE: %s ; VERDICTS EQUAL %d ; DIFFERING %d, G-SEAL-HASHES READ APART %d, BESIDE IT %d ; ITS FILES %d, EACH CHANGED BY A SLICE %s ; '
          'MOVED VERDICTS %d ; PARTS NOT WRITTEN %s ; THE COMBINED BANK %s ; N4 AT EVERY RUN %s.**' % (
              'EQUAL' if allok else 'NOT EQUAL', res['equal'], len(res['differ']), len(apart), len(more), len(seal), seal_ok, len(moved),
              ', '.join(res['missing']) or 'NONE', 'EQUAL' if comb_ok else 'NOT EQUAL', n4), '']
    res['seal'], res['moved'], res['seal_ok'] = seal, moved, seal_ok
    return L, allok


def _aside(st, paths):
    """the relay's state with the status rows of this tool's own banks (written by `verdicts --bank`) set aside."""
    rows = [r for r in st['rows'] if r[3:].rsplit(' ', 1)[0] not in paths]
    return dict(st, rows=rows, status=_sha(NL.join(rows).encode('utf-8')), lines=len(rows))


def close(name):
    j = _meta(name)
    banked = j.get('banked') or []
    _rm(j['top'])
    gone = not os.path.exists(j['top'])
    after = dict(relay=full_state(RELAY, rows=True), pp=full_state(_pp()))
    b = dict(j['before'], relay=_aside(j['before']['relay'], banked))
    return gone, b, dict(after, relay=_aside(after['relay'], banked)), banked


def _opt(argv, name, default):
    """v1.39.18: (the value after `name`, argv without the two), or (default, argv)."""
    if name in argv:
        i = argv.index(name)
        return argv[i + 1], argv[:i] + argv[i + 2:]
    return default, argv


def _bank(j, stem, L, body):
    """v1.39.18: data/<act>_<stem>.txt and .json, both set aside at close (`banked`), the stem kept for close --bank."""
    a = _cur_act()
    rels = ['data/%s_%s.txt' % (a, stem), 'data/%s_%s.json' % (a, stem)]
    j['banked'] = sorted(set((j.get('banked') or []) + rels))
    j['bank_stem'] = stem
    _meta_put(j['top'], j)
    for rel, data in ((rels[0], NL.join(L)), (rels[1], json.dumps(body, ensure_ascii=False, indent=1) + NL)):
        p = os.path.join(RELAY, *rel.split('/'))
        with open(p + '.tmp', 'wb') as fh:
            fh.write(data.encode('utf-8'))
        os.replace(p + '.tmp', p)
    print('written %s and .json' % rels[0])


def main(argv):
    bank = '--bank' in argv
    argv = [a for a in argv if a != '--bank']
    stem, argv = _opt(argv, '--as', 's3_controls')
    seal_rng, argv = _opt(argv, '--seal', None)
    apart_more, argv = _opt(argv, '--apart', '')
    apart_more = tuple(a for a in apart_more.split(',') if a)
    if argv[:1] == ['make'] and len(argv) >= 4:
        ov = argv[argv.index('--overlay') + 1].split(',') if '--overlay' in argv else []
        bl = argv[argv.index('--blob') + 1].split(',') if '--blob' in argv else []
        pb = argv[argv.index('--pp-blob') + 1].split(',') if '--pp-blob' in argv else []
        for k, v in make(argv[1], argv[2], argv[3], ov, bl, pb):
            print('  %-110s %s' % (k, v))
        return 0
    if argv[:1] == ['rootcheck'] and len(argv) == 4:
        j, r = rootcheck(argv[1], argv[2], argv[3])
        L = ['%s -- (R382)(5)`S MEASURE: THE ROOT OF %s RECOMPUTED BY THE REBUILT TOOLS IN A SNAPSHOT AT %s, ITS CLOCK %s (tools/standing/replayenv.py, '
             'tools/standing/ %s, %s)' % (_cur_act(), argv[2], j['rev'][:8], j['stamp'], _version(), time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
             '## THE REPLAY MADE (%s; its clock %s)' % (j['made'], j['stamp'])]
        L += ['  %s %s' % (k, v) for k, v in j.get('make_rows') or []]
        L += ['', '## THE RUNS, EACH WITH THE RELAY`S AND THE PAPERS` FULL STATE READ BEFORE AND AFTER IT (N4)']
        for x in j['runs']:
            L.append('  %s at %s: exit %d, %d s ; N4 the relay %s, the papers %s ; the module`s log %s' % (
                x['argv'].replace('tools/standing/fold.py ', ''), x['stamp'], x['exit'], x['secs'], 'EQUAL' if x['n4_relay'] else 'MOVED',
                'EQUAL' if x['n4_pp'] else 'MOVED', ', '.join('%s %d' % kv for kv in sorted(x['log'].items())) or 'EMPTY'))
        L += ['', '## THE ROOT', '  the replay`s root route wrote %s' % (r['got'] or 'NO ROOT'), '  the root asked %s ; the act`s own root bank at %s %s' % (
            r['want'], j['rev'][:8], (r['at_rev'] or 'NONE')[:16]), '  the root arm`s verdict line in the snapshot: %s' % (r['arm'] or 'NONE'),
              '', '### ### **(5)`S ROOT: %s ; N4 AT EVERY RUN %s.**' % ('RECOMPUTED %s' % r['want'] if r['equal'] else 'NOT RECOMPUTED',
                                                                        'EQUAL' if all(x['n4_relay'] and x['n4_pp'] for x in j['runs']) else 'MOVED'), '']
        print(NL.join(L))
        if bank:
            _bank(j, stem, L, dict(runs=j['runs'], make_rows=j.get('make_rows'), root=r))
        return 0 if r['equal'] else 1
    if argv[:1] == ['probe'] and len(argv) == 4:
        j = _meta(argv[1])
        rec, out, err = run(argv[1], argv[3], [os.path.join(j['site'], 'probe.py'), argv[2], argv[3], j['rev'], j.get('pprev', '')])
        try:
            rows = json.loads(out.strip().split(NL)[-1])
        except (ValueError, IndexError):
            rows = [('P0 the probe ran', False, (err.strip().split(NL) or ['no output'])[-1][:160])]
        j = _meta(argv[1])
        j['runs'][-1]['probe'] = rows
        _meta_put(j['top'], j)
        for n, ok, d in rows:
            print('  %s: %s -- %s' % (n, 'AS WANTED' if ok else 'NOT AS WANTED', d))
        print('### ### **THE PROBE: %d OF %d AS WANTED ; N4 THE RELAY %s, THE PAPERS %s ; %d s.**' % (
            sum(1 for r_ in rows if r_[1]), len(rows), 'EQUAL' if rec['n4_relay'] else 'MOVED', 'EQUAL' if rec['n4_pp'] else 'MOVED', rec['secs']))
        return 0
    if argv[:1] == ['run'] and '--' in argv:
        i = argv.index('--')
        rec, out, err = run(argv[1], argv[2], argv[i + 1:], cache='off' not in argv[3:i])
        print(out[-5000:])
        if err.strip():
            print('### STDERR, the last lines:' + NL + NL.join([l for l in err.strip().split(NL) if 'SyntaxWarning' not in l and '\\ ' not in l][-8:]))
        print('### the part`s state: %s' % (rec['state'] or '-'))
        print('### ### **THE REPLAY`S RUN: EXIT %d ; %d s ; N4 THE RELAY %s%s, THE PAPERS %s ; THE MODULE`S LOG %s.**' % (
            rec['exit'], rec['secs'], 'EQUAL' if rec['n4_relay'] else 'MOVED', (' (%s)' % ', '.join(rec['moved'])) if rec['moved'] else '',
            'EQUAL' if rec['n4_pp'] else 'MOVED', ', '.join('%s %d' % kv for kv in sorted(rec['log'].items())) or 'EMPTY'))
        return 0
    if argv[:1] == ['verdicts'] and len(argv) >= 5:
        parts = argv[5].split(',') if len(argv) > 5 else PARTS
        j, res = verdicts(argv[1], argv[2], argv[3], argv[4], parts)
        seal = seal_diff(j, argv[2], seal_rng) if seal_rng else None
        L, ok = report(j, res, argv[2], argv[3], argv[4], stem, seal, apart_more)
        print(NL.join(L))
        if bank:
            _bank(j, stem, L, dict(runs=j['runs'], make_rows=j.get('make_rows'), parts=res['parts'], differ=res['differ'], cadence=res['cadence'],
                                   combined=res['combined'], equal=res['equal'], seal=res.get('seal'), moved=res.get('moved'), as_wanted=ok))
        return 0
    if argv[:1] == ['close'] and len(argv) == 2:
        stem = _meta(argv[1]).get('bank_stem') or 's3_controls'
        gone, b, a, banked = close(argv[1])
        moved = _moved_paths(b['relay']['rows'], a['relay']['rows'])
        L = ['## THE CLOSE (%s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
             '  the replay`s folder (the snapshot, the papers` clone, the module and the bytes kept) removed: %s' % gone,
             '  this tool`s own banks, set aside from the relay`s status at both readings: %s' % (', '.join(banked) or 'NONE'),
             '  N4 AT CLOSE: the relay`s full state at make and now: HEAD %s / %s ; refs %s ; the index %s ; status lines %d / %d ; EQUAL %s%s' % (
                 b['relay']['head'][:12], a['relay']['head'][:12], 'EQUAL' if b['relay']['refs'] == a['relay']['refs'] else 'MOVED',
                 'EQUAL' if b['relay']['index'] == a['relay']['index'] else 'MOVED', b['relay']['lines'], a['relay']['lines'],
                 _same(b['relay'], a['relay']), (' ; the paths moved: %s' % ', '.join(moved[:20])) if moved else ''),
             '  N4 AT CLOSE: the papers` full state at make and now: HEAD %s / %s ; EQUAL %s' % (b['pp']['head'][:12], a['pp']['head'][:12],
                                                                                           _same(b['pp'], a['pp']))]
        print(NL.join(L))
        if bank:
            p = os.path.join(RELAY, 'data', '%s_%s.txt' % (_cur_act(), stem))
            if os.path.exists(p):
                with open(p, 'ab') as fh:
                    fh.write((NL.join(L) + NL).encode('utf-8'))
                print('appended to data/%s_%s.txt' % (_cur_act(), stem))
        return 0 if gone and _same(b['relay'], a['relay']) and _same(b['pp'], a['pp']) else 1
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
