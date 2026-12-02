# -*- coding: utf-8 -*-
"""tools/b775_remote_heads.py -- (R385)(8)(d): "one read of each remote's head after the pushes standing in the post-push suite's
place"; carried from tools/b774_remote_heads.py with the repair (R385)(1)(g) orders for b774's defect (d').

THE REPAIR ((1)(g), b774 defect (d')): b774's tool read the relay and the papers against the repository's last row in the step bank. A
gated push of the relay stands on a step-rows commit, whose row names the commit before it, so the relay read NOT EQUAL after every push
(data/b774_remote_heads.txt). Here each pushed repository is read against the commit its push read back: the line `push_gated: main read
back at the remote: <sha>` of the act's last push capture of that repository (data/<act>_<repository>_push-<branch>_push_out.txt, the last
by the capture time on its first line).

Run at the close's step [20]: after [19]'s record commit and its pushes, before any later commit. One `git ls-remote --heads --tags
origin` per repository, each compared with the commit wanted there and the local one beside:
  the relay and the papers: main against the read-back of the act's last push capture of the repository;
  the gated repository of keystones ((R385)(5)): main against the read-back of its last push capture, its clone at the worklist's
    GATED_DIR (set when the repository is created; UNREAD and named so until then);
  SIDE-explicit-formula, SIDE-kernel, SIDE-lv-conservation: main and the step-zero tag (v0.47, v1.9, v0.15.0, peeled) against the
    step-zero head (the worklist's LEAN_TREES), no kernel taking a commit and no tag moving at this act ((11), N4).
Five planted controls: the four of b774's tool over the comparison, and (d') over the reference -- on b774's banks, the read-back of
b774's record capture (data/b774_relay_push-b774-record_push_out.txt) equals the remote b774's read printed for the relay
(data/b774_remote_heads.txt), where b774's last step row of the relay does not. No path, remote address or account is printed or written:
each repository is named by its role.

The bank is written once ("one read"): `read --bank` refuses where data/b775_remote_heads.txt stands.

Usage: python -X utf8 -u tools/b775_remote_heads.py read           (prints; writes nothing)
       python -X utf8 -u tools/b775_remote_heads.py read --bank    (writes data/b775_remote_heads.txt, LF, no BOM)
       python -X utf8 -u tools/b775_remote_heads.py control        (the five planted controls alone; no remote read)
Written by the Write tool at b775's step zero, 2026-12-02, and committed before its first run ((R385) N2)."""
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
import b775_worklist as K  # noqa: E402

ACT = 'b775'
D = os.path.join(ROOT, 'data')
BANK = os.path.join(D, '%s_remote_heads.txt' % ACT)
NL = chr(10)
TAGS = {'SIDE-explicit-formula': 'v0.47', 'SIDE-kernel': 'v1.9', 'SIDE-lv-conservation': 'v0.15.0'}
READBACK = re.compile(r'^push_gated: main read back at the remote: ([0-9a-f]{7,40})\s*$', re.M)
CAPTIME = re.compile(r'\((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)\s*$')


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.returncode, (r.stdout or '').strip()


def readback(text):
    """the commit a push capture read back at the remote (its last such line), '' where none."""
    m = READBACK.findall(text or '')
    return m[-1] if m else ''


def last_capture(act, repo_name, dd=D):
    """(capture's file name, read-back): the act's last push capture of the repository by the capture time on its first line; ('', '')."""
    best = ('', '', '')
    for p in glob.glob(os.path.join(dd, '%s_%s_push-*_push_out.txt' % (act, repo_name))):
        t = io.open(p, encoding='utf-8', errors='replace').read()
        m = CAPTIME.search(t.split(NL, 1)[0])
        at = m.group(1) if m else ''
        if at >= best[0]:
            best = (at, os.path.basename(p), readback(t))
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
    """[(role, path or None, [(ref, wanted, local, by)])]; a tag's wanted and local commits are its peeled commits."""
    out = []
    for role, path, name in (('relay', ROOT, 'relay'), ('papers', K.PP, 'PLACE-papers')):
        cap, rb = last_capture(ACT, name)
        out.append((role, path, [('refs/heads/main', rb, g(path, 'rev-parse', 'refs/heads/main')[1], 'the read-back of %s' % (cap or 'NO CAPTURE'))]))
    gd = getattr(K, 'GATED_DIR', None)
    cap, rb = last_capture(ACT, 'Leveled-Foundations-Safe')
    out.append(('the gated repository', gd if gd and os.path.isdir(gd) else None,
                [('refs/heads/main', rb, g(gd, 'rev-parse', 'refs/heads/main')[1] if gd and os.path.isdir(gd) else '', 'the read-back of %s' % (cap or 'NO CAPTURE'))]))
    for path, head in K.LEAN_TREES:
        kn = os.path.basename(path.rstrip('/'))
        t = TAGS[kn]
        out.append((kn, path, [('refs/heads/main', head, g(path, 'rev-parse', 'refs/heads/main')[1], 'the step-zero head'),
                               ('refs/tags/%s' % t, head, g(path, 'rev-parse', '%s^{commit}' % t)[1], 'the step-zero head')]))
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


def compare(d, ref, pushed, local):
    """(remote object, verdict): UNREAD where the remote was not read; ABSENT where the ref is not at the remote; EQUAL where the remote's
    commit (a tag's peeled commit) equals the wanted commit and the local one; NOT EQUAL otherwise."""
    if d is None:
        return '', 'UNREAD'
    rv = (d.get(ref + '^{}') or d.get(ref)) if ref.startswith('refs/tags/') else d.get(ref)
    if not rv:
        return '', 'ABSENT'
    return rv, ('EQUAL' if _eq(rv, pushed) and _eq(rv, local) else 'NOT EQUAL')


def controls():
    a, b, c = 'a' * 40, 'b' * 40, 'c' * 40
    cases = [('an equal head', compare({'refs/heads/main': a}, 'refs/heads/main', a, a)[1], 'EQUAL'),
             ('a moved head', compare({'refs/heads/main': b}, 'refs/heads/main', a, a)[1], 'NOT EQUAL'),
             ('a head absent at the remote', compare({}, 'refs/heads/main', a, a)[1], 'ABSENT'),
             ('a tag read by its peeled commit', compare({'refs/tags/v9': c, 'refs/tags/v9^{}': a}, 'refs/tags/v9', a, a)[1], 'EQUAL')]
    # ### (d'): b774's banks -- the read-back of its record capture against the remote its tool printed for the relay, and its last step row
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
    return [(w, gt, want, gt == want) for w, gt, want in cases]


def read():
    at = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    L = ['%s -- THE REMOTE HEADS AFTER THE PUSHES, IN THE POST-PUSH SUITE`S PLACE ((R385)(8)(d); the reference repaired by (R385)(1)(g), b774 '
         'defect (d`)) (read at %s; one `git ls-remote --heads --tags origin` per repository; each repository by its role)' % (ACT, at), '']
    n = dict(repos=0, read=0, refs=0, EQUAL=0, ABSENT=0, UNREAD=0)
    n['NOT EQUAL'] = 0
    for role, path, refs in wanted():
        d = remote(path)
        n['repos'] += 1
        n['read'] += int(d is not None)
        L.append('## %s: %s' % (role, ('the remote read, %d refs' % len(d)) if d is not None else '### THE REMOTE NOT READ%s' % ('' if path else ' (NO CLONE NAMED)')))
        for ref, want, local, by in refs:
            rv, v = compare(d, ref, want, local)
            n['refs'] += 1
            n[v] += 1
            L.append('  %s: remote %s ; wanted %s (%s) ; local %s ; %s' % (ref, rv[:8] or 'NONE', (want or '')[:8] or 'NONE', by, (local or '')[:8] or 'NONE', v))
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
