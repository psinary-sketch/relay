# -*- coding: utf-8 -*-
"""tools/b791_remote_heads.py -- (R401)'s amendment row 1 (data/b791_amendments.json, at step zero): "one read of each
remote's head after the pushes standing in the post-push suite's place"; carried from tools/b785_remote_heads.py, b775's reference kept (each
pushed repository read against the commit its last push read back), and set for b791's repositories by named replacements (scratch rh791.py, each counted).

THE REPOSITORIES, each by its role, one `git ls-remote --heads --tags origin` each:
  the relay and the papers: main against the read-back of the act's last push capture of the repository;
  the gated repository: main against the read-back of b790's last push capture of it, b791 pushing none ((R401)(14): "The gated repository
    takes no file at this act"), its clone at the worklist's GATED_DIR; a read that is refused is printed UNREAD and not tried again
    ((14): "a read that is refused is not tried by another route");
  SIDE-explicit-formula alone: main against the read-back of the act's last push
    capture of the kernel and against the commit its tag of (5) peels to (the worklist's ORDER_TAGS); the tag of (5) by its peeled commit
    and by its object; the tag entering the act (v0.49) by its peeled commit against the step-zero
    head (the worklist's LEAN_TREES), no tag moving ((14): "no tag is moved").
The act's last capture of a repository is read by the latest `capture on` line in any of its capture files, where b775 read each file's
first line alone (a file the gated push appends to holds several captures).
Seven planted controls: b775's five (the comparison and, on b774's banks, b775's reference against b774's), a capture file of two captures
read by its later one, and a tag object moved under the same peeled commit read NOT EQUAL. No path, remote address or account is printed
or written: each repository is named by its role.

Run at the close after the record's pushes and before any later commit, as b775's ran at its step [20]. The bank is written once ("one
read"): `read --bank` refuses where data/b791_remote_heads.txt stands.

Usage: python -X utf8 -u tools/b791_remote_heads.py read           (prints; writes nothing)
       python -X utf8 -u tools/b791_remote_heads.py read --bank    (writes data/b791_remote_heads.txt, LF, no BOM)
       python -X utf8 -u tools/b791_remote_heads.py control        (the seven planted controls alone; no remote read)
Written at b785's Component 5, 2026-12-07, from tools/b783_remote_heads.py by named replacements (scratch rh785.py, each counted), and
committed before its first run; carried to b791 at its Component 4, 2026-12-09, by scratch rh791.py, committed before its first run."""
import datetime
import glob
import io
import json
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import b791_worklist as K  # noqa: E402

ACT, PREV = 'b791', 'b790'
D = os.path.join(ROOT, 'data')
BANK = os.path.join(D, '%s_remote_heads.txt' % ACT)
NL = chr(10)
# ### the tag entering the act, at its kernel's step-zero head (data/b791_kernel_bases.json: v0.49 at 6bd94cbf)
TAGS_ENTERING = {'SIDE-explicit-formula': 'v0.49'}
READBACK = re.compile(r'^push_gated: main read back at the remote: ([0-9a-f]{7,40})\s*$', re.M)
CAPTURE = re.compile(r'^push_gated: capture on -> .*\((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)\s*$', re.M)


# ### (R401)(14): "No request is made for a credential": the remote reads run with git's terminal prompt and the credential manager's
# ### interactive prompt both off, so a read the stored setup does not allow fails and is printed UNREAD, not prompted for or tried again
NOPROMPT = dict(os.environ, GIT_TERMINAL_PROMPT='0', GCM_INTERACTIVE='never')


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace',
                       env=NOPROMPT if a[:1] == ('ls-remote',) else None)
    return r.returncode, (r.stdout or '').strip()


def readback(text):
    """the commit a push capture read back at the remote for main (its last such line), '' where none."""
    m = READBACK.findall(text or '')
    return m[-1] if m else ''


def latest(text):
    """the time of the latest capture in a capture file ('' where none)."""
    t = CAPTURE.findall(text or '')
    return max(t) if t else ''


def last_capture(act, repo_name, dd=D):
    """(capture's file name, read-back): the act's last push capture of the repository holding a main read-back, by the latest capture
    time in any line of its files; ('', '') where none."""
    best = ('', '', '')
    for p in glob.glob(os.path.join(dd, '%s_%s_push-*_push_out.txt' % (act, repo_name))):
        t = io.open(p, encoding='utf-8', errors='replace').read()
        rb, at = readback(t), latest(t)
        if rb and at >= best[0]:
            best = (at, os.path.basename(p), rb)
    return best[1], best[2]


def last_row(act, repo_key, dd=D):
    """b774's reference, kept for the control alone: the commit of the repository's last row in the act's step bank, '' where none."""
    try:
        rows = json.load(io.open(os.path.join(dd, '%s_steps.json' % act), encoding='utf-8')).get('rows') or []
    except Exception:
        return ''
    c = [r.get('commit') or '' for r in rows if r.get('repo') == repo_key]
    return c[-1] if c else ''


def wanted():
    """[(role, path or None, [(ref, kind, wanted, local, by)])]; kind 'commit' compares a head or a tag's peeled commit, 'object' a tag's
    object."""
    out = []
    for role, path, name in (('relay', ROOT, 'relay'), ('papers', K.PP, 'PLACE-papers')):
        cap, rb = last_capture(ACT, name)
        out.append((role, path, [('refs/heads/main', 'commit', rb, g(path, 'rev-parse', 'refs/heads/main')[1], 'the read-back of %s' % (cap or 'NO CAPTURE'))]))
    gd = getattr(K, 'GATED_DIR', None)
    gd = gd if gd and os.path.isdir(gd) else None
    cap, rb = last_capture(PREV, 'Leveled-Foundations-Safe')
    # ### b791, (R401)(2)(w), at its dry: the gated clone keeps no local main (its entries made on push-b790-safe, read by HEAD as
    # ### tools/b790_close.py reads it); rev-parse of the absent ref printed the ref's own name, read NOT EQUAL. The local column reads HEAD.
    out.append(('the gated repository', gd, [('refs/heads/main', 'commit', rb, g(gd, 'rev-parse', 'HEAD')[1] if gd else '',
                                              'the read-back of %s, b791 pushing none ; local the clone`s HEAD, no local main' % (cap or 'NO CAPTURE'))]))
    heads = dict((os.path.basename(p.rstrip('/')), h) for p, h in K.LEAN_TREES)
    paths = dict((os.path.basename(p.rstrip('/')), p) for p, _h in K.LEAN_TREES)
    for kn, tag, obj, peeled in K.ORDER_TAGS:
        path = paths.get(kn)
        cap, rb = last_capture(ACT, kn)
        refs = [('refs/heads/main', 'commit', rb, g(path, 'rev-parse', 'refs/heads/main')[1], 'the read-back of %s' % (cap or 'NO CAPTURE')),
                ('refs/heads/main', 'commit', peeled, g(path, 'rev-parse', 'refs/heads/main')[1], 'the commit %s peels to' % tag),
                ('refs/tags/%s' % tag, 'commit', peeled, g(path, 'rev-parse', '%s^{commit}' % tag)[1], 'its commit, (5)'),
                ('refs/tags/%s' % tag, 'object', obj, g(path, 'rev-parse', 'refs/tags/%s' % tag)[1], 'its object, (5)')]
        te = TAGS_ENTERING.get(kn)
        if te:
            refs.append(('refs/tags/%s' % te, 'commit', heads.get(kn, ''), g(path, 'rev-parse', '%s^{commit}' % te)[1], 'the step-zero head, unmoved'))
        out.append((kn, path, refs))
    return out


def remote(path):
    """the remote's heads and tags as {ref: object}, a peeled tag under ref^{}; None where the read fails or no origin stands."""
    if not path:
        return None
    rc, names = g(path, 'remote')
    if rc != 0 or 'origin' not in names.split():
        return None
    rc, out = g(path, 'ls-remote', '--heads', '--tags', 'origin')
    if rc != 0:
        return None
    d = {}
    for l in out.split(NL):
        p = l.split()
        if len(p) == 2:
            d[p[1]] = p[0]
    return d


def _eq(a, b):
    return bool(a) and bool(b) and len(a) >= 7 and len(b) >= 7 and (a.startswith(b) or b.startswith(a))


def compare(d, ref, pushed, local, kind='commit'):
    """(remote object, verdict): UNREAD where the remote was not read; ABSENT where the ref is not at the remote; EQUAL where the remote's
    commit (a tag's peeled commit; for kind 'object' the tag's own object) equals the wanted one and the local one; NOT EQUAL otherwise."""
    if d is None:
        return '', 'UNREAD'
    if ref.startswith('refs/tags/') and kind == 'commit':
        rv = d.get(ref + '^{}') or d.get(ref)
    else:
        rv = d.get(ref)
    if not rv:
        return '', 'ABSENT'
    return rv, ('EQUAL' if _eq(rv, pushed) and _eq(rv, local) else 'NOT EQUAL')


def controls():
    a, b, c = 'a' * 40, 'b' * 40, 'c' * 40
    cases = [('an equal head', compare({'refs/heads/main': a}, 'refs/heads/main', a, a)[1], 'EQUAL'),
             ('a moved head', compare({'refs/heads/main': b}, 'refs/heads/main', a, a)[1], 'NOT EQUAL'),
             ('a head absent at the remote', compare({}, 'refs/heads/main', a, a)[1], 'ABSENT'),
             ('a tag read by its peeled commit', compare({'refs/tags/v9': c, 'refs/tags/v9^{}': a}, 'refs/tags/v9', a, a)[1], 'EQUAL')]
    # ### (d'), b775's: b774's banks -- the read-back of its record capture against the remote its tool printed for the relay, and its last step row
    cap = os.path.join(D, 'b774_relay_push-b774-record_push_out.txt')
    rb = readback(io.open(cap, encoding='utf-8').read()) if os.path.isfile(cap) else ''
    bank = io.open(os.path.join(D, 'b774_remote_heads.txt'), encoding='utf-8').read() if os.path.isfile(os.path.join(D, 'b774_remote_heads.txt')) else ''
    m = re.search(r'^## relay:.*\n  refs/heads/main: remote ([0-9a-f]{8})', bank, re.M)
    rv = m.group(1) if m else ''
    row = last_row('b774', 'relay')
    got = '%s ; %s' % (compare({'refs/heads/main': rv}, 'refs/heads/main', rb, rv)[1] if rv else 'NO REMOTE IN THE BANK',
                       compare({'refs/heads/main': rv}, 'refs/heads/main', row, rv)[1] if rv else 'NO REMOTE IN THE BANK')
    cases.append(('(d`) b774`s relay: the read-back %s, the last step row %s, the remote read %s' % (rb[:8] or 'NONE', row[:8] or 'NONE', rv or 'NONE'),
                  got, 'EQUAL ; NOT EQUAL'))
    # ### a capture file of two captures read by its later one
    two = ('push_gated: capture on -> x (2026-01-01T00:00:00Z)\npush_gated: main read back at the remote: %s\n'
           'push_gated: capture on -> x (2026-01-01T01:00:00Z)\npush_gated: main read back at the remote: %s\n' % (a, b))
    cases.append(('a capture file of two captures read by the later', '%s ; %s' % (latest(two), readback(two)[:8]), '2026-01-01T01:00:00Z ; bbbbbbbb'))
    # ### a tag object moved under the same peeled commit
    cases.append(('a tag object moved, its peeled commit the same', '%s ; %s' % (
        compare({'refs/tags/v9': c, 'refs/tags/v9^{}': a}, 'refs/tags/v9', a, a, 'commit')[1],
        compare({'refs/tags/v9': c, 'refs/tags/v9^{}': a}, 'refs/tags/v9', b, b, 'object')[1]), 'EQUAL ; NOT EQUAL'))
    return [(w, gt, want, gt == want) for w, gt, want in cases]


def read():
    at = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    L = ['%s -- THE REMOTE HEADS AFTER THE PUSHES, IN THE POST-PUSH SUITE`S PLACE (amendment row 1 of (R401); b775`s reference)'
         ' (read at %s; one `git ls-remote --heads --tags origin` per repository; each repository by its role)' % (ACT, at), '']
    n = dict(repos=0, read=0, refs=0, EQUAL=0, ABSENT=0, UNREAD=0)
    n['NOT EQUAL'] = 0
    for role, path, refs in wanted():
        d = remote(path)
        n['repos'] += 1
        n['read'] += int(d is not None)
        L.append('## %s: %s' % (role, ('the remote read, %d refs' % len(d)) if d is not None else '### THE REMOTE NOT READ%s' % ('' if path else ' (NO CLONE NAMED)')))
        for ref, kind, want, local, by in refs:
            rv, v = compare(d, ref, want, local, kind)
            n['refs'] += 1
            n[v] += 1
            L.append('  %s%s: remote %s ; wanted %s (%s) ; local %s ; %s' % (ref, ' (object)' if kind == 'object' else '', rv[:8] or 'NONE',
                                                                          (want or '')[:8] or 'NONE', by, (local or '')[:8] or 'NONE', v))
    ctl = controls()
    L += ['', '## THE PLANTED CONTROLS (the comparison and the reference, in memory and on b774`s banks)']
    L += ['  %s: %s (wanted %s) %s' % (w, got, want, 'AS WANTED' if ok else '### NOT AS WANTED') for w, got, want, ok in ctl]
    nc = sum(1 for c in ctl if c[3])
    ok = n['refs'] > 0 and n['EQUAL'] == n['refs'] and n['read'] == n['repos'] and nc == len(ctl)
    L += ['', '### ### **THE REMOTE HEADS: REPOSITORIES %d, READ %d ; REFS %d ; EQUAL %d ; NOT EQUAL %d ; ABSENT %d ; UNREAD %d ; CONTROLS %d OF %d AS WANTED ; %s**' % (
        n['repos'], n['read'], n['refs'], n['EQUAL'], n['NOT EQUAL'], n['ABSENT'], n['UNREAD'], nc, len(ctl),
        'EACH REMOTE AT THE COMMITS WANTED' if ok else 'NOT EACH REMOTE AT THE COMMITS WANTED')]
    return NL.join(L) + NL, ok


def main(argv):
    if argv[:1] == ['control']:
        ctl = controls()
        for w, got, want, ok in ctl:
            print('  %s: %s (wanted %s) %s' % (w, got, want, 'AS WANTED' if ok else '### NOT AS WANTED'))
        print('### ### **CONTROLS %d OF %d AS WANTED**' % (sum(1 for c in ctl if c[3]), len(ctl)))
        return 0 if all(c[3] for c in ctl) else 1
    if argv[:1] != ['read']:
        print(__doc__)
        return 2
    bank = '--bank' in argv[1:]
    if bank and os.path.exists(BANK):
        print('### data/%s_remote_heads.txt STANDS: THE ONE READ IS WRITTEN ONCE -- NOTHING WRITTEN' % ACT)
        return 3
    text, ok = read()
    print(text, end='')
    if bank:
        with io.open(BANK, 'w', encoding='utf-8', newline=NL) as f:
            f.write(text)
        print('  WRITTEN data/%s_remote_heads.txt (%d lines)' % (ACT, text.count(NL)))
    else:
        print('  DRY: NOTHING WRITTEN')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
