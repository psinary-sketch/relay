# -*- coding: utf-8 -*-
"""standing/snapshot.py -- A SNAPSHOT OF THE RELAY AT A COMMIT, OUTSIDE EVERY REPOSITORY ((R382)(4) [S1] and (5), v1.39.0, b772). Written
by the Write tool; committed before it runs ((R382) N2).

A snapshot is a clone of the relay sharing its object store (`git clone --shared --no-checkout`), made in a new folder outside every
repository the roster names, its working tree checked out at the commit asked (detached), and, where asked, its HEAD set back to the
commit's parent with the index and the tree left at the commit (the state a tool saw before the one-call tool committed what it staged).
Every git write this tool makes is a write to the snapshot's own repository; the relay is read, never written. Each call reads the relay's
state before and after -- its HEAD, its refs, its index file's digest and its `status --porcelain` digest -- and prints the two equal or
refuses (N4: the relay's tree outside the snapshot as it was found). The snapshot is named by its role in what it prints, never by its path.

  make(rev, parent_head=False) -> the snapshot's root (a new folder under the system's temporary directory; v1.39.2: named make, the
                                  name open having shadowed the builtin its own state read calls)
  move(root, rev, parent_head=False)   the snapshot's tree checked out at another commit
  close(root)                          the snapshot removed, its path verified as one this tool made
  relay_state()                        (HEAD, refs digest, index digest, status digest) of the relay
"""
import hashlib
import os
import shutil
import stat
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(os.path.dirname(HERE))
PREFIX = 'relay_snapshot_'
MADE = []


class Refused(Exception):
    pass


def _relay_autocrlf():
    r = subprocess.run(['git', '-C', RELAY, 'config', '--get', 'core.autocrlf'], capture_output=True, encoding='utf-8', errors='replace')
    return (r.stdout or '').strip() or 'false'


# ### v1.39.4 (v1390 O3, 04:11:34Z: the face's sha256 6fdd7535 in the snapshot against b771's a8d2317b): every git call here under the
# ### relay's own core.autocrlf, so the snapshot's working files are the bytes the relay's tools read at the commit (CRLF where the relay
# ### checks out CRLF), where core.autocrlf=false had checked out LF
AUTOCRLF = _relay_autocrlf()


def _git(repo, *a, check=True):
    r = subprocess.run(['git', '-c', 'core.autocrlf=%s' % AUTOCRLF, '-C', repo] + list(a), capture_output=True, encoding='utf-8', errors='replace')
    if check and r.returncode != 0:
        raise Refused('git %s in the %s: exit %d: %s' % (a[0], 'relay' if repo == RELAY else 'snapshot', r.returncode, (r.stderr or '').strip()[:200]))
    return r.stdout


def _sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def relay_state():
    idx = os.path.join(RELAY, '.git', 'index')
    return (_git(RELAY, 'rev-parse', 'HEAD').strip(),
            _sha(_git(RELAY, 'for-each-ref', '--format=%(refname) %(objectname)')),
            _sha(open(idx, 'rb').read()) if os.path.exists(idx) else 'NO INDEX',
            _sha(_git(RELAY, 'status', '--porcelain', '--untracked-files=no')))


def _inside_a_repo(path):
    r = subprocess.run(['git', '-C', path, 'rev-parse', '--show-toplevel'], capture_output=True, encoding='utf-8', errors='replace')
    return r.returncode == 0


def make(rev, parent_head=False):
    before = relay_state()
    base = tempfile.gettempdir()
    if _inside_a_repo(base):
        raise Refused('the temporary directory lies inside a repository -- no snapshot made')
    root = tempfile.mkdtemp(prefix=PREFIX)
    MADE.append(os.path.abspath(root))
    _git(base, 'clone', '--quiet', '--shared', '--no-checkout', RELAY, root)
    move(root, rev, parent_head)
    after = relay_state()
    if before != after:
        raise Refused('THE RELAY`S STATE MOVED WHILE THE SNAPSHOT WAS MADE: %s -> %s' % (before, after))
    return root


def move(root, rev, parent_head=False):
    if os.path.abspath(root) not in MADE:
        raise Refused('not a snapshot this tool made in this run')
    full = _git(RELAY, 'rev-parse', '--verify', rev + '^{commit}').strip()
    _git(root, 'checkout', '--quiet', '--force', '--detach', full)
    if parent_head:
        _git(root, 'reset', '--quiet', '--soft', full + '^')
    return _git(root, 'rev-parse', 'HEAD').strip()


def stage(root, paths):
    """the paths staged in the snapshot's own index (an overlay a tool must not read as untracked)."""
    if os.path.abspath(root) not in MADE:
        raise Refused('not a snapshot this tool made in this run')
    _git(root, 'add', '--', *paths)


def _rm(path):
    def onerr(fn, p, _e):
        os.chmod(p, stat.S_IWRITE)
        fn(p)
    shutil.rmtree(path, onerror=onerr)


def close(root):
    ap = os.path.abspath(root)
    if ap not in MADE or not os.path.basename(ap).startswith(PREFIX) or os.path.dirname(ap) != os.path.abspath(tempfile.gettempdir()):
        raise Refused('the path is not a snapshot this tool made -- nothing removed')
    _rm(ap)
    MADE.remove(ap)
    return not os.path.exists(ap)


if __name__ == '__main__':
    print(__doc__)
    sys.exit(2)
