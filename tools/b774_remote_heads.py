# -*- coding: utf-8 -*-
"""tools/b774_remote_heads.py -- (R384) as the author's word of 2026-12-01 amends it, (2): "One read of each remote's head after the
pushes, compared with the pushed commits, stands in the post-push suite's place" (data/b774_amendments.json row 1, its stands_in
postpush data/b774_remote_heads.txt; tools/act_close.py close_refuses reads that bank as step [20]'s evidence).

Run at the close's step [20]: after [19]'s record commit and its pushes, before any later commit. One `git ls-remote --heads --tags
origin` per repository -- the relay, the papers' repository and the act's three kernels -- each compared with the commits the act
pushed there:
  the relay and the papers: the remote's main against the repository's last row in data/b774_steps.json, the local main beside;
  SIDE-explicit-formula: main and v0.47 (peeled) against the worklist's EF_MAIN and WEIL_TAG;
  SIDE-kernel: main and v1.9 (peeled) against ORDER_TAGS, and phase-1.5 against KERNEL_COMMITS' row on that branch;
  SIDE-lv-conservation: main and v0.15.0 (peeled) against ORDER_TAGS;
each local ref read beside (phase-1.5 by its remote-tracking ref, the clone holding no branch of that name). Four planted controls
over the comparison itself: an equal head reads EQUAL; a moved head NOT EQUAL; a head absent at the remote ABSENT; a tag read by its
peeled commit EQUAL. No path, remote address or account is printed or written: each repository is named by its role.

The bank is written once ("one read"): `read --bank` refuses where data/b774_remote_heads.txt stands.

Usage: python -X utf8 -u tools/b774_remote_heads.py read           (prints; writes nothing)
       python -X utf8 -u tools/b774_remote_heads.py read --bank    (writes data/b774_remote_heads.txt, LF, no BOM)
       python -X utf8 -u tools/b774_remote_heads.py control        (the four planted controls alone)
Written by the Write tool at b774's Component 4, 2026-12-01, and committed before its first run (N2)."""
import datetime
import io
import json
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import b774_worklist as K  # noqa: E402

ACT = 'b774'
BANK = os.path.join(ROOT, 'data', '%s_remote_heads.txt' % ACT)
NL = chr(10)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.returncode, (r.stdout or '').strip()


def last_row(repo_key):
    """the commit of the repository's last row in the act's step bank, '' where none."""
    try:
        rows = json.load(io.open(os.path.join(ROOT, 'data', '%s_steps.json' % ACT), encoding='utf-8')).get('rows') or []
    except Exception:
        return ''
    c = [r.get('commit') or '' for r in rows if r.get('repo') == repo_key]
    return c[-1] if c else ''


def wanted():
    """[(role, path, [(ref, pushed, local)])]; a tag's pushed and local commits are its peeled commits."""
    sk_phase = [c for _k, kn, c, b in K.KERNEL_COMMITS if kn == 'SIDE-kernel' and b == 'phase-1.5']
    ot = dict((k, (t, c)) for k, t, _o, c in K.ORDER_TAGS)
    out = []
    for role, path, key in (('relay', ROOT, 'relay'), ('papers', K.PP, 'pp')):
        out.append((role, path, [('refs/heads/main', last_row(key), g(path, 'rev-parse', 'refs/heads/main')[1])]))
    ef = K.EF_DIR
    out.append(('SIDE-explicit-formula', ef, [('refs/heads/main', K.EF_MAIN, g(ef, 'rev-parse', 'refs/heads/main')[1]),
                                               ('refs/tags/%s' % K.WEIL_TAG[0], K.WEIL_TAG[2], g(ef, 'rev-parse', '%s^{commit}' % K.WEIL_TAG[0])[1])]))
    for kn in ('SIDE-kernel', 'SIDE-lv-conservation'):
        p = 'D:/' + kn
        t, c = ot[kn]
        refs = [('refs/heads/main', c, g(p, 'rev-parse', 'refs/heads/main')[1]),
                ('refs/tags/%s' % t, c, g(p, 'rev-parse', '%s^{commit}' % t)[1])]
        if kn == 'SIDE-kernel' and sk_phase:
            refs.append(('refs/heads/phase-1.5', sk_phase[-1], g(p, 'rev-parse', 'refs/remotes/origin/phase-1.5')[1]))
        out.append((kn, p, refs))
    return out


def remote(path):
    """the remote's heads and tags as {ref: object}, a peeled tag under ref^{}; None where the read fails or no origin stands."""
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
    commit (a tag's peeled commit) equals the pushed commit and the local one; NOT EQUAL otherwise."""
    if d is None:
        return '', 'UNREAD'
    rv = (d.get(ref + '^{}') or d.get(ref)) if ref.startswith('refs/tags/') else d.get(ref)
    if not rv:
        return '', 'ABSENT'
    return rv, ('EQUAL' if _eq(rv, pushed) and _eq(rv, local) else 'NOT EQUAL')


def controls():
    a, b, c = 'a' * 40, 'b' * 40, 'c' * 40
    cases = (('an equal head', compare({'refs/heads/main': a}, 'refs/heads/main', a, a)[1], 'EQUAL'),
             ('a moved head', compare({'refs/heads/main': b}, 'refs/heads/main', a, a)[1], 'NOT EQUAL'),
             ('a head absent at the remote', compare({}, 'refs/heads/main', a, a)[1], 'ABSENT'),
             ('a tag read by its peeled commit', compare({'refs/tags/v9': c, 'refs/tags/v9^{}': a}, 'refs/tags/v9', a, a)[1], 'EQUAL'))
    return [(w, got, want, got == want) for w, got, want in cases]


def read():
    at = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    L = ['%s -- THE REMOTE HEADS AFTER THE PUSHES, IN THE POST-PUSH SUITE`S PLACE ((R384) as the author`s word of 2026-12-01 amends it, (2); '
         'data/%s_amendments.json row 1) (read at %s; one `git ls-remote --heads --tags origin` per repository; each repository by its role)' % (ACT, ACT, at), '']
    n = dict(repos=0, read=0, refs=0, EQUAL=0, ABSENT=0, UNREAD=0)
    n['NOT EQUAL'] = 0
    for role, path, refs in wanted():
        d = remote(path)
        n['repos'] += 1
        n['read'] += int(d is not None)
        L.append('## %s: %s' % (role, ('the remote read, %d refs' % len(d)) if d is not None else '### THE REMOTE NOT READ'))
        for ref, pushed, local in refs:
            rv, v = compare(d, ref, pushed, local)
            n['refs'] += 1
            n[v] += 1
            L.append('  %s: remote %s ; pushed %s ; local %s ; %s' % (ref, rv[:8] or 'NONE', (pushed or '')[:8] or 'NONE', (local or '')[:8] or 'NONE', v))
    ctl = controls()
    L += ['', '## THE PLANTED CONTROLS (the comparison itself, in memory)']
    L += ['  %s: %s (wanted %s) %s' % (w, got, want, 'AS WANTED' if ok else '### NOT AS WANTED') for w, got, want, ok in ctl]
    nc = sum(1 for c in ctl if c[3])
    ok = n['refs'] > 0 and n['EQUAL'] == n['refs'] and n['read'] == n['repos'] and nc == len(ctl)
    L += ['', '### ### **THE REMOTE HEADS: REPOSITORIES %d, READ %d ; REFS %d ; EQUAL %d ; NOT EQUAL %d ; ABSENT %d ; UNREAD %d ; CONTROLS %d OF %d AS WANTED ; %s**' % (
        n['repos'], n['read'], n['refs'], n['EQUAL'], n['NOT EQUAL'], n['ABSENT'], n['UNREAD'], nc, len(ctl),
        'EACH REMOTE AT THE COMMITS PUSHED' if ok else 'NOT EACH REMOTE AT THE COMMITS PUSHED')]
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
