# -*- coding: utf-8 -*-
"""standing/statecache.py -- THE SUITE'S STATE READ ONE TIME ((R382)(4) [S3], tools/standing/ v1.39.8, b772; v1.39.11 the session's
transcript read by its new lines, below). Written by the Write tool; committed before it runs ((R382) N2).

Each part of the suite is its own process, and each read the banks and the state again before its arms (the suite's sources(), the phase
"the banks and the state": 405 s to 482 s a part at b771's pre-run, data/b771_arms_prerun.txt, four of its ten parts carrying no arm). The
repair, in the form of tools/standing/remotecache.py's run cache: the first part of a suite run reads the banks and the state and stores
them in a state cache outside data/ and tools/; every later part of the same run whose inputs are unchanged reads the cache in their place.

  key(rc_key, root, repos, parts, extra)   the cache's key: the suite run's key (remotecache.run_key: the act, the mode, each repository's
                                           HEAD and remote-tracking refs), the relay's folder, and the fingerprint of every input the state
                                           reads beside them -- for each repository named, its HEAD and each path `git status` lists with
                                           the sha256 of its bytes (the suite's own part banks set aside, PART_BANK), and the sha256 of each
                                           extra file (the settings the hook reads)
  load(key)          -> (state or None, the reason): None where no cache stands for the key, it is older than MAX_AGE, or it is unreadable
  store(key, state, restored)  -> (stored, the keys left out, the reason): each value pickled alone; a value that does not pickle is left
                                  out, and the store refused unless every key left out is one the caller restores itself (`restored`)
  in_force()         the cache read and written (RELAY_STATE_CACHE=off in the environment turns both off: the uncached run of a control);
                     v1.39.21, (R382)(5) and (8): and only where [S3] serves ACT, the act the suite sets (tools/standing/legacy.py
                     in_force('S3', ACT): from the act CARRIED names, or in a replay's child); ACT None for the unit controls
  off_reason()       the reason a part's line prints where the cache is not in force

The parts' own banks are written between parts and are no input of the state (the suite's per-part banks, the chain halves, the exercise
and run-cache banks, PART_BANK); every other change of a tracked or untracked file of a repository named moves the key, and the part reads
the banks again. A part's freshly captured commands are the caller's to set on a hit (the transcript grows between parts).

  python -X utf8 -u tools/standing/statecache.py controls [--bank]   the planted controls in a temporary repository; with --bank written
                                                                      to data/<act>_s3_controls_unit.txt and .json
"""
import hashlib
import io
import json
import os
import pickle
import re
import shutil
import subprocess
import sys
import tempfile
import time

DIR = os.path.join(tempfile.gettempdir(), 'relay_state_cache')
MAX_AGE = 4 * 3600
NL = '\n'
# ### the suite's own banks of a part (written by the part, read by no other part's state), the chain halves, the exercise and run-cache banks
PART_BANK = re.compile(r'(^|/)data/b\d+_(?:[a-z_]*?_)?(?:standing-[a-z0-9]+|act)\.(?:txt|json)$|(^|/)data/b\d+_chain_half_|(^|/)data/b\d+_[a-z_]*exercise|'
                       r'(^|/)data/b\d+_lsr_|(^|/)data/b\d+_arm_seconds_|__pycache__|\.pyc$')


ACT = None   # ### v1.39.21, (R382)(5) and (8): the act whose suite reads the cache, set by tools/standing/fold/checks.tpl; None for the controls


def _served(act):
    try:
        import legacy as LG
    except ImportError:
        from standing import legacy as LG
    return LG.in_force('S3', act)


def in_force():
    if os.environ.get('RELAY_STATE_CACHE', '').lower() == 'off':
        return False
    return ACT is None or _served(ACT)


def off_reason():
    if os.environ.get('RELAY_STATE_CACHE', '').lower() == 'off':
        return 'OFF (RELAY_STATE_CACHE=off)'
    try:
        import legacy as LG
    except ImportError:
        from standing import legacy as LG
    return 'OFF ([S3] serves from %s by tools/standing/legacy.py CARRIED; the act %s runs as carried, (R382)(8))' % (
        (getattr(LG, 'CARRIED', None) or {}).get('S3') or 'no act', ACT)


def _git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else ''


def _sha_file(p):
    h = hashlib.sha256()
    try:
        with open(p, 'rb') as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b''):
                h.update(chunk)
    except OSError:
        return 'UNREAD'
    return h.hexdigest()


def fingerprint(repos, extra=(), heads=()):
    """[(repo, HEAD, [(status line, sha256 of the path's bytes)])], [(extra file, sha256)] and [(repo, HEAD, refs digest)] -- the inputs the
    key reads; a repository of `heads` (a kernel the state reads by git alone) by its HEAD and the digest of its refs, no status walked."""
    hd = [(r.replace('\\', '/'), _git(r, 'rev-parse', 'HEAD').strip(),
           hashlib.sha256(_git(r, 'for-each-ref', '--format=%(refname) %(objectname)').encode('utf-8')).hexdigest()[:16]) if r and os.path.isdir(r)
          else (str(r), 'NO REPOSITORY', '') for r in heads]
    out = []
    for repo in repos:
        if not repo or not os.path.isdir(repo):
            out.append((str(repo), 'NO REPOSITORY', []))
            continue
        head = _git(repo, 'rev-parse', 'HEAD').strip()
        rows = []
        for l in _git(repo, 'status', '--porcelain', '--untracked-files=all').split(NL):
            if len(l) < 4:
                continue
            path = l[3:].split(' -> ')[-1].strip().strip('"')
            if PART_BANK.search(path):
                continue
            rows.append((l[:2] + ' ' + path, _sha_file(os.path.join(repo, *path.split('/')))))
        out.append((repo.replace('\\', '/'), head, sorted(rows)))
    ex = [(p.replace('\\', '/'), _sha_file(p)) for p in extra]
    return out, ex, hd


def key(rc_key, root, repos, extra=(), heads=()):
    fp = fingerprint(repos, extra, heads)
    blob = json.dumps([rc_key, os.path.abspath(root).replace('\\', '/'), fp], ensure_ascii=False, sort_keys=True)
    return '%s_%s' % (re.sub(r'[^A-Za-z0-9_]', '_', str(rc_key))[:48], hashlib.sha256(blob.encode('utf-8')).hexdigest()[:20]), fp


def _path(k):
    return os.path.join(DIR, k + '.pickle')


def load(k):
    if not in_force():
        return None, off_reason()
    p = _path(k)
    if not os.path.exists(p):
        return None, 'NONE FOR THIS KEY'
    age = time.time() - os.path.getmtime(p)
    if age > MAX_AGE:
        return None, 'OLDER THAN %d s (%d s)' % (MAX_AGE, age)
    try:
        with open(p, 'rb') as fh:
            j = pickle.load(fh)
    except Exception as e:   # noqa: BLE001 -- an unreadable cache is read as none
        return None, 'UNREADABLE (%s)' % type(e).__name__
    return j['state'], 'READ (stored %s by part %s, %d keys)' % (j.get('at'), j.get('part'), len(j['state']))


def store(k, state, restored=(), part=''):
    if not in_force():
        return False, [], off_reason()
    keep, left = {}, []
    for n, v in state.items():
        try:
            pickle.dumps(v, protocol=pickle.HIGHEST_PROTOCOL)
            keep[n] = v
        except Exception:   # noqa: BLE001 -- a module, a function, a lambda
            left.append(n)
    stray = sorted(set(left) - set(restored))
    if stray:
        return False, left, 'REFUSED: keys that do not pickle and that the caller does not restore: %s' % stray
    os.makedirs(DIR, exist_ok=True)
    p = _path(k)
    with open(p + '.tmp', 'wb') as fh:
        pickle.dump(dict(state=keep, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), part=part), fh, protocol=pickle.HIGHEST_PROTOCOL)
    os.replace(p + '.tmp', p)
    return True, left, 'STORED (%d keys, %d left out and restored by the caller: %s)' % (len(keep), len(left), sorted(left) or 'NONE')


# ================================================================ v1.39.11: THE SESSION'S TRANSCRIPT READ ONCE, BY ITS NEW LINES
# At the first replay of b771's pre-run (05:48Z) standing-a2 read its state from the cache and still spent 348 s in the phase "the banks and
# the state" against b771's 370 s: the part's commands are captured afresh (edit_route.capture, through the record's capture) and its
# background calls read (b698_record._bg_calls over _session_rows), each reading the whole session transcript in every part. Each reader's
# per-line result is kept here with the byte offset it read to; a later part reads only the bytes after it, and the whole file where the file
# is shorter than the offset or its opening or the 4096 bytes before the offset moved. A trailing line with no line end is read and not
# kept. Each reader is replaced only where its source is the one this copy was made from (SOURCES: the def's lines, CRLF set to LF,
# sha256's first 16), and left as it stands where it moved, the reason printed.
SOURCES = {('edit_route', 'capture'): '3b529a5feccda22c', ('b698_record', '_session_rows'): 'a1240e2729f1eac0',
           ('b698_record', '_bg_calls'): 'a625e5d569dd384a'}
INC_PREFIX = 'inc_'


def src_digest(path, name):
    import ast
    try:
        text = io.open(path, encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
    except OSError:
        return 'UNREAD'
    lines = text.split(NL)
    for node in ast.parse(text).body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return hashlib.sha256(NL.join(lines[node.lineno - 1:node.end_lineno]).encode('utf-8')).hexdigest()[:16]
    return 'ABSENT'


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def inc_read(path, tag, per_line, init):
    """(state, read) -- per_line(state, line) applied to every line of the file in order, reading only the bytes past the offset kept for
    (tag, path); read = (whole file?, bytes read). The file is opened by the builtin open, as the readers it serves open it."""
    import copy
    sk = os.path.join(DIR, INC_PREFIX + _sha(('%s|%s' % (tag, os.path.abspath(path).replace('\\', '/').lower())).encode('utf-8'))[:24] + '.pickle')
    st = None
    with open(path, 'rb') as fh:
        fh.seek(0, 2)
        size = fh.tell()
        if in_force() and os.path.exists(sk):
            try:
                with open(sk, 'rb') as sf:
                    st = pickle.load(sf)
            except Exception:   # noqa: BLE001 -- an unreadable state is read as none
                st = None
            if st is not None:
                off = st['offset']
                fh.seek(0)
                head = fh.read(min(4096, off))
                fh.seek(max(0, off - 4096))
                tail = fh.read(off - max(0, off - 4096))
                if off > size or _sha(head) != st['head'] or _sha(tail) != st['tail']:
                    st = None
        whole = st is None
        if st is None:
            st = dict(offset=0, head=_sha(b''), tail=_sha(b''), state=init())
        fh.seek(st['offset'])
        data = fh.read()
    cut = data.rfind(b'\n') + 1
    state = st['state']
    for ln in io.TextIOWrapper(io.BytesIO(data[:cut]), encoding='utf-8', errors='replace'):
        per_line(state, ln)
    st['offset'] += cut
    if in_force():
        with open(path, 'rb') as fh:
            head = fh.read(min(4096, st['offset']))
            fh.seek(max(0, st['offset'] - 4096))
            st['tail'] = _sha(fh.read(st['offset'] - max(0, st['offset'] - 4096)))
        st['head'] = _sha(head)
        os.makedirs(DIR, exist_ok=True)
        with open(sk + '.tmp', 'wb') as sf:
            pickle.dump(st, sf, protocol=pickle.HIGHEST_PROTOCOL)
        os.replace(sk + '.tmp', sk)
    if data[cut:]:
        state = copy.deepcopy(state)
        for ln in io.TextIOWrapper(io.BytesIO(data[cut:]), encoding='utf-8', errors='replace'):
            per_line(state, ln)
    return state, (whole, len(data))


READS = []   # ### (reader, whole file?, bytes read) of this process, for the part's line


def _take_line(since, label):
    def f(out, ln):
        try:
            j = json.loads(ln)
        except ValueError:
            return
        ts = j.get('timestamp') or ''
        if since is not None and ts < since:
            return
        msg = j.get('message') or {}
        for c in (msg.get('content') or []) if isinstance(msg.get('content'), list) else []:
            if isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('name') in ('Bash', 'PowerShell'):
                out.append({'tool': c['name'], 'ts': ts, 'src': label, 'cmd': (c.get('input') or {}).get('command', '')})
    return f


def capture(jsonl, anchor, subagent_dir=None):
    """edit_route.capture (its source at SOURCES), each file's lines read once by inc_read."""
    start = None
    for ln in io.open(jsonl, encoding='utf-8', errors='replace'):
        if anchor in ln:
            try:
                j = json.loads(ln)
            except ValueError:
                continue
            if j.get('type') == 'user' and not j.get('isCompactSummary'):
                start = j.get('timestamp')
                break
    if start is None:
        return []

    def take(path, label):
        out, rd_ = inc_read(path, 'capture|%s|%s' % (label, start), _take_line(start, label), list)
        READS.append(('capture ' + label.split(' ')[0], rd_[0], rd_[1]))
        return [dict(r) for r in out]
    rows = take(jsonl, 'seat')
    if subagent_dir and os.path.isdir(subagent_dir):
        for f in sorted(os.listdir(subagent_dir)):
            if f.endswith('.jsonl'):
                rows += take(os.path.join(subagent_dir, f), 'subagent ' + f[:-6])
    rows.sort(key=lambda r: r['ts'])
    for i, r in enumerate(rows):
        r['n'] = i + 1
    return rows


def _bg_line(anc):
    def f(st, raw):
        st['i'] += 1
        try:
            o = json.loads(raw)
        except ValueError:
            return
        if st['start'] is None and anc in raw.replace('’', "'") and o.get('type') == 'user' and not o.get('isCompactSummary'):
            st['start'] = st['i']
        if st['start'] is None or o.get('type') != 'assistant':
            return
        for c in (o.get('message') or {}).get('content') or []:
            if isinstance(c, dict) and c.get('type') == 'tool_use' and (c.get('input') or {}).get('run_in_background'):
                st['bg'].append((o.get('timestamp'), (c.get('input') or {}).get('command')))
    return f


def bg_calls_of(K, proj):
    """b698_record._bg_calls over its _session_rows (their sources at SOURCES), each session's lines read once by inc_read."""
    out = set()
    for sid, anc in ((K.SESSION_ID, K.ANCHOR),) + tuple(K.SESSIONS_AFTER):
        st, rd_ = inc_read('%s/%s.jsonl' % (proj, sid), 'bg|%s' % anc, _bg_line(anc), lambda: dict(i=0, start=None, bg=[]))
        READS.append(('background calls', rd_[0], rd_[1]))
        if st['start'] is None and sid != K.SESSION_ID:
            sys.exit('### THE ANCHOR %r IS NOT A USER LINE OF SESSION %s -- NOTHING WRITTEN' % (anc, sid))
        out |= set(tuple(x) for x in st['bg'])
    return out


def patch_readers(er, r):
    """edit_route.capture and b698_record._bg_calls replaced by the readers above where in force and where each source is SOURCES'; the
    reason returned for the part's line."""
    if not in_force():
        return 'THE TRANSCRIPT`S READERS AS THEY STAND: %s' % off_reason()
    moved = ['%s.%s' % (m, n) for (m, n), d in SOURCES.items()
             if src_digest((er if m == 'edit_route' else r).__file__, n) != d]
    if moved:
        return 'THE TRANSCRIPT`S READERS AS THEY STAND: the source moved for %s' % ', '.join(moved)
    er.capture = capture
    r._bg_calls = lambda: bg_calls_of(r.K, r.PROJ)
    return 'THE TRANSCRIPT`S READERS BY THEIR NEW LINES (edit_route.capture, b698_record._bg_calls)'


def reads_line():
    return ', '.join('%s %s %d bytes' % (n, 'WHOLE' if w else 'NEW', b) for n, w, b in READS) or 'NONE READ'


# ================================================================ the planted controls, in a temporary repository
CTL_PREFIX = 'statecache_ctl_'


def _rm(path):
    """v1.39.9 (U9 NOT AS WANTED at 05:02:37Z): a tree removed with git's read-only object files made writable first, snapshot.py's _rm,
    where shutil.rmtree(ignore_errors=True) left them standing."""
    import stat

    def onerr(fn, p, _e):
        os.chmod(p, stat.S_IWRITE)
        fn(p)
    shutil.rmtree(path, onerror=onerr)


def _stale_ctl():
    """the control folders an earlier run left: each under the temporary directory, named with the prefix, holding `repo` and `cache` alone."""
    t = tempfile.gettempdir()
    return [os.path.join(t, n) for n in sorted(os.listdir(t)) if n.startswith(CTL_PREFIX) and os.path.isdir(os.path.join(t, n))
            and set(os.listdir(os.path.join(t, n))) <= {'repo', 'cache'} and os.path.isdir(os.path.join(t, n, 'repo', '.git'))]


def controls():
    out = []
    stale = _stale_ctl()
    for p in stale:
        _rm(p)
    out.append(('U0 the control folders an earlier run left, each verified as this tool`s, removed', not any(os.path.exists(p) for p in stale),
                'found %d, standing after %d' % (len(stale), sum(1 for p in stale if os.path.exists(p)))))
    base = tempfile.mkdtemp(prefix=CTL_PREFIX)
    old_dir = globals()['DIR']
    globals()['DIR'] = os.path.join(base, 'cache')
    try:
        repo = os.path.join(base, 'repo')
        os.makedirs(os.path.join(repo, 'data'))
        subprocess.run(['git', 'init', '-q', repo], check=True)
        for rel, txt in (('data/b900_face.txt', 'face\n'), ('data/b900_bank.txt', 'bank\n')):
            with open(os.path.join(repo, *rel.split('/')), 'w', encoding='utf-8') as fh:
                fh.write(txt)
        subprocess.run(['git', '-C', repo, '-c', 'user.name=ctl', '-c', 'user.email=ctl@invalid', 'add', '.'], check=True)
        subprocess.run(['git', '-C', repo, '-c', 'user.name=ctl', '-c', 'user.email=ctl@invalid', 'commit', '-q', '-m', 'ctl'], check=True)
        S = dict(face='face\n', n=7, rows=[1, 2, (3, 'x')], nested={'a': {'b': [None, True]}}, REC=json, tracked=lambda p: p)
        k1, _fp = key('b900_prerun_x', repo, (repo,))
        ok, left, why = store(k1, S, restored=('REC', 'tracked'), part='standing-a1')
        got, why2 = load(k1)
        same = got is not None and all(got[n] == S[n] for n in S if n not in ('REC', 'tracked')) and set(got) == set(S) - {'REC', 'tracked'}
        out.append(('U1 the state stored and read back at an unchanged key: every pickled key equal, the two restored keys left out', ok and same,
                    '%s ; %s' % (why, why2)))
        with open(os.path.join(repo, 'data', 'b900_standing-a1.txt'), 'w', encoding='utf-8') as fh:
            fh.write('a part bank\n')
        with open(os.path.join(repo, 'data', 'b900_exercise_standing-a1.json'), 'w', encoding='utf-8') as fh:
            fh.write('{}\n')
        k2, _fp = key('b900_prerun_x', repo, (repo,))
        out.append(('U2 a part`s own banks written between parts: the key unmoved, the cache read', k2 == k1 and load(k2)[0] is not None, 'key %s' % (
            'EQUAL' if k2 == k1 else 'MOVED')))
        with open(os.path.join(repo, 'data', 'b900_bank.txt'), 'a', encoding='utf-8') as fh:
            fh.write('a line\n')
        k3, _fp = key('b900_prerun_x', repo, (repo,))
        out.append(('U3 a tracked bank altered: the key moved, no cache for it', k3 != k1 and load(k3)[0] is None, '%s' % load(k3)[1]))
        with open(os.path.join(repo, 'data', 'b900_new.txt'), 'w', encoding='utf-8') as fh:
            fh.write('new\n')
        k4, _fp = key('b900_prerun_x', repo, (repo,))
        out.append(('U4 an untracked bank written: the key moved', k4 not in (k1, k3), 'key MOVED' if k4 not in (k1, k3) else 'key UNMOVED'))
        k5, _fp = key('b900_prerun_y', repo, (repo,))
        out.append(('U5 another run`s key (a commit or a push moves the run key): no cache for it', k5 != k4 and load(k5)[0] is None, load(k5)[1]))
        ok6, left6, why6 = store(k4, dict(S, gen=(x for x in ())), restored=('REC', 'tracked'))
        out.append(('U6 a value that does not pickle and is not restored by the caller: the store refused, nothing written', not ok6 and
                    not os.path.exists(_path(k4)), why6))
        os.environ['RELAY_STATE_CACHE'] = 'off'
        try:
            g7, w7 = load(k1)
        finally:
            del os.environ['RELAY_STATE_CACHE']
        out.append(('U7 the cache turned off: nothing read', g7 is None and w7.startswith('OFF'), w7))
        os.utime(_path(k1), (time.time() - MAX_AGE - 60,) * 2)
        g8, w8 = load(k1)
        out.append(('U8 a cache older than MAX_AGE: not read', g8 is None and w8.startswith('OLDER'), w8))
        out += _transcript_controls(base)
    finally:
        globals()['DIR'] = old_dir
        _rm(base)
    out.append(('U9 the temporary repository and its cache removed', not os.path.exists(base), 'removed' if not os.path.exists(base) else 'STANDS'))
    return out


def _jl(**o):
    return json.dumps(o, ensure_ascii=False) + NL


def _tool(ts, name, cmd, bg=False):
    inp = dict(command=cmd, run_in_background=True) if bg else dict(command=cmd)
    return _jl(type='assistant', timestamp=ts, uuid='u' + ts[-3:-1], message=dict(content=[dict(type='tool_use', name=name, input=inp)]))


def _original(rel, names, ctl_dir):
    """the named functions of a tracked tool, executed from their own source lines, the one string constant naming the session folder's
    transcript (it ends '/%s.jsonl') pointed at the control's folder; nothing of the tool imported."""
    import ast
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # ### v1.39.12: the relay's folder (v1.39.11 read tools/tools/)
    text = io.open(os.path.join(root, *rel.split('/')), encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
    lines = text.split(NL)
    src = []
    for node in ast.parse(text).body:
        if isinstance(node, ast.FunctionDef) and node.name in names:
            src.append(NL.join(lines[node.lineno - 1:node.end_lineno]))
    mod = ast.parse(NL.join(src))
    hits = []
    for n in ast.walk(mod):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and n.value.endswith('/%s.jsonl'):
            n.value = ctl_dir.replace('\\', '/') + '/%s.jsonl'
            hits.append(1)
    return compile(mod, '<%s>' % rel, 'exec'), len(hits)


def _transcript_controls(base):
    """U10-U14, v1.39.11: the transcript's readers against the tracked tools' own functions over a planted session."""
    import types
    out = []
    tdir = os.path.join(base, 'cache', 'projects')
    os.makedirs(tdir, exist_ok=True)
    sid = 'ctl00000-0000-0000-0000-000000000000'
    path = os.path.join(tdir, sid + '.jsonl')
    anc = 'RULING (X900) BEGIN'
    first = (_jl(type='user', timestamp='2026-01-01T00:00:00Z', uuid='u0', message=dict(content='before the ruling')) +
             _jl(type='user', timestamp='2026-01-01T00:00:01Z', uuid='u1', message=dict(content=anc + ' the ruling')) +
             _tool('2026-01-01T00:00:02Z', 'Bash', 'ls') + 'not a json line\n' +
             _tool('2026-01-01T00:00:03Z', 'PowerShell', 'Get-Date', bg=True) + _tool('2026-01-01T00:00:04Z', 'Read', 'x'))
    more = _tool('2026-01-01T00:00:05Z', 'Bash', 'git status') + _tool('2026-01-01T00:00:06Z', 'Bash', 'sleep 1', bg=True)
    partial = _tool('2026-01-01T00:00:07Z', 'Bash', 'pwd').rstrip(NL)
    with open(path, 'wb') as fh:
        fh.write(first.encode('utf-8'))
    T_ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if T_ not in sys.path:
        sys.path.insert(0, T_)
    import edit_route as ER_
    orig_capture = ER_.capture
    a1, b1 = orig_capture(path, anc), capture(path, anc)
    r1 = list(READS)
    with open(path, 'ab') as fh:
        fh.write(more.encode('utf-8'))
    a2, b2 = orig_capture(path, anc), capture(path, anc)
    r2 = READS[len(r1):]
    out.append(('U10 the commands captured by their new lines equal edit_route.capture`s own, at the first read and after two lines appended (read NEW)',
                a1 == b1 and a2 == b2 and len(a1) == 2 and len(a2) == 4 and r2 and not r2[-1][1] and r2[-1][2] == len(more.encode('utf-8')),
                'rows %d and %d, equal %s and %s ; the second read %s' % (len(a1), len(a2), a1 == b1, a2 == b2, reads_line())))
    with open(path, 'ab') as fh:
        fh.write(partial.encode('utf-8'))
    a3, b3 = orig_capture(path, anc), capture(path, anc)
    with open(path, 'ab') as fh:
        fh.write(NL.encode('utf-8'))
    a4, b4 = orig_capture(path, anc), capture(path, anc)
    out.append(('U11 a last line with no line end: read and not kept; equal before and after its line end is written', a3 == b3 and a4 == b4 and len(a3) == 5,
                'rows %d and %d, equal %s and %s' % (len(a3), len(a4), a3 == b3, a4 == b4)))
    with open(path, 'rb') as fh:
        body = fh.read()
    with open(path, 'wb') as fh:
        fh.write(body.replace(b'before the ruling', b'BEFORE THE RULING', 1))
    n0 = len(READS)
    a5, b5 = orig_capture(path, anc), capture(path, anc)
    out.append(('U12 the transcript`s opening altered: the whole file read again, equal', a5 == b5 and READS[n0][1],
                'equal %s ; the read %s' % (a5 == b5, 'WHOLE' if READS[n0][1] else 'NEW')))
    code, hits = _original('tools/b698_record.py', ('_session_rows', '_bg_calls'), tdir)
    K_ = types.SimpleNamespace(SESSION_ID=sid, ANCHOR=anc, SESSIONS_AFTER=())
    ns = dict(io=io, json=json, sys=sys, K=K_)
    exec(code, ns)
    o1, n1 = ns['_bg_calls'](), bg_calls_of(K_, tdir)
    with open(path, 'ab') as fh:
        fh.write(_tool('2026-01-01T00:00:08Z', 'Bash', 'sleep 2', bg=True).encode('utf-8'))
    o2, n2 = ns['_bg_calls'](), bg_calls_of(K_, tdir)
    out.append(('U13 the background calls by their new lines equal b698_record`s own _bg_calls over _session_rows (their source lines run on the '
                'planted session), before and after a line appended', hits == 1 and o1 == n1 and o2 == n2 and len(o2) == 3,
                'the session folder`s constant pointed %d ; calls %d and %d, equal %s and %s' % (hits, len(o1), len(o2), o1 == n1, o2 == n2)))
    fake = os.path.join(base, 'cache', 'edit_route.py')
    with open(fake, 'w', encoding='utf-8') as fh:
        fh.write('def capture(jsonl, anchor, subagent_dir=None):\n    return []\n')
    er_ = types.SimpleNamespace(__file__=fake, capture='the module`s own')
    r_ = types.SimpleNamespace(__file__=os.path.join(T_, 'b698_record.py'), _bg_calls='the module`s own', K=K_, PROJ=tdir)
    why = patch_readers(er_, r_)
    out.append(('U14 a reader whose source moved: nothing replaced, the reason named', er_.capture == 'the module`s own' and
                r_._bg_calls == 'the module`s own' and 'moved' in why, why))
    return out


def _act():
    try:
        return json.load(io.open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'data', 'act_current.json'),
                                 encoding='utf-8'))['act']
    except (OSError, ValueError, KeyError):
        return '?'


def _version():
    try:
        return io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'VERSION'), encoding='utf-8').read().strip()
    except OSError:
        return '?'


def main(argv):
    if argv[:1] == ['controls'] and argv[1:] in ([], ['--bank']):
        out = controls()
        n = sum(1 for o in out if o[1])
        L = ['%s -- THE UNIT CONTROLS OF THE STATE CACHE, (R382)(4) [S3] (tools/standing/statecache.py, tools/standing/ %s, %s)' % (
            _act(), _version(), time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
            '### planted in a temporary repository and a temporary cache folder, both removed; the ruling`s control (the pre-run at --act b771',
            '### giving b771`s 116 verdicts) is the replay`s, banked apart.', '']
        for name, ok, det in out:
            L += ['## %s: %s' % (name, 'AS WANTED' if ok else 'NOT AS WANTED'), '  ' + det, '']
        L += ['### ### **THE STATE CACHE`S UNIT CONTROLS : %d OF %d AS WANTED.**' % (n, len(out)), '']
        txt = NL.join(L)
        print(txt)
        if argv[1:] == ['--bank']:
            root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            a = _act()
            for rel, body in (('data/%s_s3_controls_unit.txt' % a, txt),
                              ('data/%s_s3_controls_unit.json' % a, json.dumps([{'name': n_, 'as_wanted': o_, 'detail': d_} for n_, o_, d_ in out],
                                                                                ensure_ascii=False, indent=1) + NL)):
                p = os.path.join(root, *rel.split('/'))
                with open(p + '.tmp', 'wb') as fh:
                    fh.write(body.encode('utf-8'))
                os.replace(p + '.tmp', p)
            print('written data/%s_s3_controls_unit.txt and .json' % a)
        return 0 if n == len(out) else 1
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
