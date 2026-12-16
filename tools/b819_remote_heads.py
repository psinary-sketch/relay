# -*- coding: utf-8 -*-
"""tools/b819_remote_heads.py -- (R429)(2), (10), (R396)(2)(a) as (R429)(2) carries it: one read of each remote's head standing in the
post-push suite's place; b818's reader under this act's name ((R429)(2)(cu), "the remote-heads reader"), b775's reference kept (each pushed
repository read against the commit its last push read back), set for b819's repositories.

THE REPOSITORIES, each by its role, one `git ls-remote --heads --tags origin` each:
  the relay and the papers: main against the read-back of this act's last push capture of the repository;
  the gated repository: no push at this act ((R429)(15)); main against the read-back of b817's last push of it and the clone's HEAD;
  SIDE-grh-transfer, the one kernel of (R429): no commit, no tag and no branch at this act ((R429)(5)(f), (15)); its cited tag v0.5.1 peeled
    at the commit the list cites (the local clone's peel beside it); main at the remote against the clone's tracking ref of main, as last
    fetched, and against the head of (4)'s read before the run (6e149db3, data/b819_axiom_prints.txt); every tag at the remote against the
    clone's own (the same names, each at the same commit); no branch push-b819-* at the remote ((10): "its head and its tags equal to their
    read before").
A read that is refused is printed UNREAD and not tried again. b786's planted controls, unchanged, with the eighth for a ref wanted absent. No
path, remote address or account is printed or written: each repository is named by its role or the kernel's name.

Run at the close after the record's pushes. The bank is written once: `read --bank` refuses where data/b819_remote_heads.txt stands.
The kernels are read from b818's list (data/b818_print_list.json), SIDE-grh-transfer alone kept; FB_BRANCH stands unused, carried.

Usage: python -X utf8 -u tools/b819_remote_heads.py read           (prints; writes nothing)
       python -X utf8 -u tools/b819_remote_heads.py read --bank    (writes data/b819_remote_heads.txt, LF, no BOM)
       python -X utf8 -u tools/b819_remote_heads.py control        (the planted controls alone; no remote read)
Committed before its first run."""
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
import b819_worklist as K  # noqa: E402

ACT = 'b819'
HEAD_BEFORE = '6e149db3'   # ### (R429)(4): main at the remote, read before the run (data/b819_axiom_prints.txt, the head)
D = os.path.join(ROOT, 'data')
BANK = os.path.join(D, '%s_remote_heads.txt' % ACT)
NL = chr(10)
GATED_DIR = 'D:/Leveled-Foundations-Safe'
FB_BRANCH, FB_AT = 'rebuild-b721', 'b4ef3958'
READBACK = re.compile(r'^push_gated: main read back at the remote: ([0-9a-f]{7,40})\s*$', re.M)
CAPTURE = re.compile(r'^push_gated: capture on -> .*\((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)\s*$', re.M)
NOPROMPT = dict(os.environ, GIT_TERMINAL_PROMPT='0', GCM_INTERACTIVE='never')


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace',
                       env=NOPROMPT if a[:1] == ('ls-remote',) else None)
    return r.returncode, (r.stdout or '').strip()


def sha_or_none(repo, ref):
    if not repo:
        return ''
    rc, out = g(repo, 'rev-parse', '--verify', '--quiet', ref)
    return out if rc == 0 and re.match(r'^[0-9a-f]{40}$', out) else ''


def readback(text):
    m = READBACK.findall(text or '')
    return m[-1] if m else ''


def latest(text):
    t = CAPTURE.findall(text or '')
    return max(t) if t else ''


def last_capture(act, repo_name, dd=D):
    """(capture's file name, read-back) of the act's last push capture of the repository holding a main read-back."""
    best = ('', '', '')
    for p in glob.glob(os.path.join(dd, '%s_%s_push-*_push_out.txt' % (act, repo_name))):
        t = io.open(p, encoding='utf-8', errors='replace').read()
        rb, at = readback(t), latest(t)
        if rb and at >= best[0]:
            best = (at, os.path.basename(p), rb)
    return best[1], best[2]


def last_row(act, repo_key, dd=D):
    try:
        rows = json.load(io.open(os.path.join(dd, '%s_steps.json' % act), encoding='utf-8')).get('rows') or []
    except Exception:
        return ''
    c = [r.get('commit') or '' for r in rows if r.get('repo') == repo_key]
    return c[-1] if c else ''


def kernels():
    """[(kernel, tag, commit)] from the list of (4), one a kernel, in the list's order"""
    J = json.load(io.open(os.path.join(D, 'b818_print_list.json'), encoding='utf-8'))
    out, seen = [], set()
    for n in J['names']:
        p = n['places'][0]
        if n['kernel'] not in seen:
            seen.add(n['kernel'])
            out.append((n['kernel'], p['tag'], p['commit']))
    return out


def wanted():
    out = []
    for role, path, name in (('relay', ROOT, 'relay'), ('papers', K.PP, 'PLACE-papers')):
        cap, rb = last_capture(ACT, name)
        out.append((role, path, [('refs/heads/main', 'commit', rb, sha_or_none(path, 'refs/heads/main'), 'the read-back of %s' % (cap or 'NO CAPTURE'))]))
    gd = GATED_DIR if os.path.isdir(GATED_DIR) else None
    gcap, grb = last_capture('b817', 'Leveled-Foundations-Safe')
    out.append(('the gated repository', gd, [('refs/heads/main', 'commit', grb, sha_or_none(gd, 'HEAD'),
                                              'the read-back of %s (b817`s last entry), no push at b819 ; local: the clone`s HEAD' % (gcap or 'NO CAPTURE'))]))
    for kn, tag, commit in kernels():
        if kn != 'SIDE-grh-transfer':
            continue   # ### (R429)(15): the one kernel of this act
        kp = 'D:/%s' % kn
        kp = kp if os.path.isdir(kp) else None
        om = sha_or_none(kp, 'refs/remotes/origin/main') or sha_or_none(kp, 'refs/heads/main')
        refs = [('refs/heads/main', 'commit', om, om if om.startswith(HEAD_BEFORE) else '', 'the clone`s tracking ref of main as last fetched and the head '
                 'of (4)`s read %s, no commit at b819' % HEAD_BEFORE),
                ('refs/tags/%s' % tag, 'commit', commit, sha_or_none(kp, '%s^{commit}' % tag), 'the cited tag at the commit the list cites, unmoved'),
                ('refs/heads/push-%s-' % ACT, 'prefix', '', '', 'no branch of this act at the remote')]
        rc, tl = g(kp, 'tag', '--list') if kp else (1, '')
        for t in sorted(x for x in tl.split(NL) if x.strip() and x.strip() != tag):
            refs.append(('refs/tags/%s' % t.strip(), 'commit', sha_or_none(kp, '%s^{commit}' % t.strip()), sha_or_none(kp, '%s^{commit}' % t.strip()),
                         'a tag of the clone, its commit unmoved at the remote'))
        refs.append(('refs/tags/', 'tagset', '', ' '.join(sorted('refs/tags/' + x.strip() for x in tl.split(NL) if x.strip())),
                     'the tags at the remote the clone`s own, none added'))
        out.append((kn, kp, refs))
    return out


def remote(path):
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
    if d is None:
        return '', 'UNREAD'
    if kind == 'prefix':
        hit = sorted(r for r in d if r.startswith(ref))
        return (hit[0], 'NOT EQUAL') if hit else ('', 'EQUAL')
    if kind == 'tagset':   # ### b819: the remote's tag names (peeled lines aside) equal to the clone's
        rt = ' '.join(sorted(r for r in d if r.startswith(ref) and not r.endswith('^{}')))
        return ('%d tags' % len(rt.split()) if rt else ''), ('EQUAL' if rt == local else 'NOT EQUAL')
    if kind == 'absent':
        rv = d.get(ref)
        return (rv or '', 'NOT EQUAL') if rv else ('', 'EQUAL')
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
    two = ('push_gated: capture on -> x (2026-01-01T00:00:00Z)\npush_gated: main read back at the remote: %s\n'
           'push_gated: capture on -> x (2026-01-01T01:00:00Z)\npush_gated: main read back at the remote: %s\n' % (a, b))
    cases.append(('a capture file of two captures read by the later', '%s ; %s' % (latest(two), readback(two)[:8]), '2026-01-01T01:00:00Z ; bbbbbbbb'))
    cases.append(('a tag object moved, its peeled commit the same', '%s ; %s' % (
        compare({'refs/tags/v9': c, 'refs/tags/v9^{}': a}, 'refs/tags/v9', a, a, 'commit')[1],
        compare({'refs/tags/v9': c, 'refs/tags/v9^{}': a}, 'refs/tags/v9', b, b, 'object')[1]), 'EQUAL ; NOT EQUAL'))
    cases.append(('a branch of the act wanted absent, then planted at the remote', '%s ; %s' % (
        compare({'refs/heads/main': a}, 'refs/heads/push-b819-', '', '', 'prefix')[1],
        compare({'refs/heads/push-b819-preroot': a}, 'refs/heads/push-b819-', '', '', 'prefix')[1]), 'EQUAL ; NOT EQUAL'))
    cases.append(('the tag set: equal, then a tag added at the remote', '%s ; %s' % (
        compare({'refs/tags/v1': a, 'refs/tags/v1^{}': b}, 'refs/tags/', '', 'refs/tags/v1', 'tagset')[1],
        compare({'refs/tags/v1': a, 'refs/tags/v2': c}, 'refs/tags/', '', 'refs/tags/v1', 'tagset')[1]), 'EQUAL ; NOT EQUAL'))
    return [(w, gt, want, gt == want) for w, gt, want in cases]


def read():
    at = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    L = ['%s -- THE REMOTE HEADS AFTER THE PUSHES, IN THE POST-PUSH SUITE`S PLACE ((R396)(2)(a) as (R429)(2) carries it; b775`s '
         'reference) (read at %s; one `git ls-remote --heads --tags origin` per repository; each repository by its role or its kernel`s name)' % (ACT, at), '']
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
            L.append('  %s%s: remote %s ; wanted %s (%s) ; local %s ; %s' % (ref + ('*' if kind == 'prefix' else ''), ' (absent)' if kind == 'prefix' else '',
                                                                          rv[:8] or 'NONE', (want or '')[:8] or 'NONE', by, (local or '')[:8] or 'NONE', v))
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
        with io.open(BANK, 'x', encoding='utf-8', newline=NL) as f:
            f.write(text)
        print('  WRITTEN data/%s_remote_heads.txt (%d lines)' % (ACT, text.count(NL)))
    else:
        print('  DRY: NOTHING WRITTEN')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
