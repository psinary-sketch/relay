# -*- coding: utf-8 -*-
"""standing/statecache.py -- THE SUITE'S STATE READ ONE TIME ((R382)(4) [S3], tools/standing/ v1.39.8, b772). Written by the Write tool;
committed before it runs ((R382) N2).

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
  in_force()         the cache read and written (RELAY_STATE_CACHE=off in the environment turns both off: the uncached run of a control)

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


def in_force():
    return os.environ.get('RELAY_STATE_CACHE', '').lower() != 'off'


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
        return None, 'OFF (RELAY_STATE_CACHE=off)'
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
        return False, [], 'OFF (RELAY_STATE_CACHE=off)'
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
    finally:
        globals()['DIR'] = old_dir
        _rm(base)
    out.append(('U9 the temporary repository and its cache removed', not os.path.exists(base), 'removed' if not os.path.exists(base) else 'STANDS'))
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
