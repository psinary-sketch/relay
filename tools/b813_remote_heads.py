# -*- coding: utf-8 -*-
"""tools/b813_remote_heads.py -- (R423)(2), (R396)(2)(a) as (R423)(2) carries it, amendment row 1 (data/b813_amendments.json): one read of
each remote's head standing in the post-push suite's place; b812's reader under this act's name ((R423)(2)(cc), "the remote-heads reader"),
b775's reference kept (each pushed repository read against the commit its last push read back), set for b813's repositories.

THE REPOSITORIES, each by its role, one `git ls-remote --heads --tags origin` each:
  the relay and the papers: main against the read-back of this act's last push capture of the repository;
  the gated repository: no file at this act ((R423)(14)); main against the read-back of b812's last push capture of it and the clone's HEAD;
  SIDE-explicit-formula: main against the read-back of this act's last push of the kernel's main where one stands (the tag's merge by the
    standing route), else b810's merge 0101b09b; the act's branch push-b813-criterion against the read-back of its last push; the tag v0.61
    where the clone holds it, at 9644ae03, its object as the clone holds it, and where the clone holds none the remote's v0.61 ABSENT is
    wanted; v0.60 unmoved at its commit and its object;
  SIDE-kernel and SIDE-lv-conservation: no commit and no tag at this act ((R423)(14)); main at the commit of its latest tag (b793's),
    that tag and the tag before it, each unmoved.
A read that is refused is printed UNREAD and not tried again. b786's seven planted controls, unchanged, and an eighth set with them for a
tag wanted absent (the case where no tag is cut). No path, remote address or account
is printed or written: each repository is named by its role.

Run at the close after the record's pushes. The bank is written once: `read --bank` refuses where data/b813_remote_heads.txt stands.

Usage: python -X utf8 -u tools/b813_remote_heads.py read           (prints; writes nothing)
       python -X utf8 -u tools/b813_remote_heads.py read --bank    (writes data/b813_remote_heads.txt, LF, no BOM)
       python -X utf8 -u tools/b813_remote_heads.py control        (the seven planted controls alone; no remote read)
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
import b813_worklist as K  # noqa: E402

ACT = 'b813'
D = os.path.join(ROOT, 'data')
BANK = os.path.join(D, '%s_remote_heads.txt' % ACT)
NL = chr(10)
EF, EF_PATH = 'SIDE-explicit-formula', 'D:/SIDE-explicit-formula'
NEW_TAG, NEW_AT = 'v0.61', '9644ae03b890f46a8bc8e8ca2a0e05c6e2dc4abf'
PREV_TAG, PREV_AT, PREV_OBJ = 'v0.60', 'b969d759', 'a40ebf9e'
MAIN_BEFORE = '0101b09b'   # ### b810's merge ((R420)(4)(f)), the kernel's main at this act's opening
# ### (kernel, clone, the tag, its commit, its object, the tag before, its commit, its object): the two kernels this act leaves alone
OTHERS = (('SIDE-kernel', 'D:/SIDE-kernel', 'v1.12', 'a635255e', '1ab8a8d8', 'v1.11', '49a3193f', 'ae0e7be7'),
          ('SIDE-lv-conservation', 'D:/SIDE-lv-conservation', 'v0.18.0', '3ab443b2', '9f3ae161', 'v0.17.0', '385d1fbc', '1671bc54'))
READBACK = re.compile(r'^push_gated: main read back at the remote: ([0-9a-f]{7,40})\s*$', re.M)
BRANCH = 'push-b813-criterion'   # ### the act's branch of the kernel
BRANCH_RB = re.compile(r'^push_gated: branch push-b813-criterion read back at the remote: ([0-9a-f]{7,40})\s*$', re.M)
CAPTURE = re.compile(r'^push_gated: capture on -> .*\((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)\s*$', re.M)
NOPROMPT = dict(os.environ, GIT_TERMINAL_PROMPT='0', GCM_INTERACTIVE='never')


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace',
                       env=NOPROMPT if a[:1] == ('ls-remote',) else None)
    return r.returncode, (r.stdout or '').strip()


def sha_or_none(repo, ref):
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


def last_branch(act, repo_name, dd=D):
    """(capture's file name, read-back) of the act's last push capture of the kernel's branch, by its branch read-back line."""
    best = ('', '', '')
    for p in glob.glob(os.path.join(dd, '%s_%s_%s_push_out.txt' % (act, repo_name, BRANCH))):
        tx = io.open(p, encoding='utf-8', errors='replace').read()
        m = BRANCH_RB.findall(tx)
        at = latest(tx)
        if m and at >= best[0]:
            best = (at, os.path.basename(p), m[-1])
    return best[1], best[2]


def last_row(act, repo_key, dd=D):
    try:
        rows = json.load(io.open(os.path.join(dd, '%s_steps.json' % act), encoding='utf-8')).get('rows') or []
    except Exception:
        return ''
    c = [r.get('commit') or '' for r in rows if r.get('repo') == repo_key]
    return c[-1] if c else ''


def wanted():
    out = []
    for role, path, name in (('relay', ROOT, 'relay'), ('papers', K.PP, 'PLACE-papers')):
        cap, rb = last_capture(ACT, name)
        out.append((role, path, [('refs/heads/main', 'commit', rb, sha_or_none(path, 'refs/heads/main'), 'the read-back of %s' % (cap or 'NO CAPTURE'))]))
    gd = K.GATED_DIR if os.path.isdir(K.GATED_DIR) else None
    gcap, grb = last_capture('b812', 'Leveled-Foundations-Safe')   # ### b812's last read-back of the gated repository: no file at this act
    br = g(gd, 'rev-parse', '--abbrev-ref', 'HEAD')[1] if gd else ''
    out.append(('the gated repository', gd, [('refs/heads/main', 'commit', grb, sha_or_none(gd, 'HEAD') if gd else '',
                                              'the read-back of %s, b812`s last entry, no file at b813 ; local: the clone`s HEAD on %s' % (gcap or 'NO CAPTURE', br or '?'))]))
    path = EF_PATH if os.path.isdir(EF_PATH) else None
    mcap, mrb = last_capture(ACT, EF)
    bcap, brb = last_branch(ACT, EF)
    refs = [('refs/heads/main', 'commit', mrb or sha_or_none(EF_PATH, MAIN_BEFORE), sha_or_none(EF_PATH, 'refs/heads/main'),
             ('the read-back of %s, the tag`s merge by the standing route' % mcap) if mrb else '0101b09b, b810`s merge: no push of main at this act'),
            ('refs/heads/%s' % BRANCH, 'commit', brb, sha_or_none(EF_PATH, 'refs/heads/%s' % BRANCH), 'the read-back of %s' % (bcap or 'NO CAPTURE'))]
    if sha_or_none(EF_PATH, 'refs/tags/%s' % NEW_TAG):
        refs += [('refs/tags/%s' % NEW_TAG, 'commit', NEW_AT, sha_or_none(EF_PATH, '%s^{commit}' % NEW_TAG), 'the tag of (R423)(5), at the commit of group (c)'),
                 ('refs/tags/%s' % NEW_TAG, 'object', sha_or_none(EF_PATH, 'refs/tags/%s' % NEW_TAG), sha_or_none(EF_PATH, 'refs/tags/%s' % NEW_TAG),
                  'its object as the clone holds it')]
    else:
        refs += [('refs/tags/%s' % NEW_TAG, 'absent', '', '', 'NOT CUT: the clone holds no tag v0.61, and the remote is wanted without one')]
    refs += [('refs/tags/%s' % PREV_TAG, 'commit', PREV_AT, sha_or_none(EF_PATH, '%s^{commit}' % PREV_TAG), 'the tag before, its commit, unmoved'),
             ('refs/tags/%s' % PREV_TAG, 'object', PREV_OBJ, sha_or_none(EF_PATH, 'refs/tags/%s' % PREV_TAG), 'the tag before, its object, unmoved')]
    out.append((EF, path, refs))
    for kn, kpath, tag, head, obj, ptag, phead, pobj in OTHERS:
        refs = [('refs/heads/main', 'commit', head, sha_or_none(kpath, 'refs/heads/main'), 'the tag`s commit, no commit at b813 ((R423)(14))'),
                ('refs/tags/%s' % tag, 'commit', head, sha_or_none(kpath, '%s^{commit}' % tag), 'the tag at that commit, unmoved at b813'),
                ('refs/tags/%s' % tag, 'object', obj, sha_or_none(kpath, 'refs/tags/%s' % tag), 'its object, as its push made it, unmoved'),
                ('refs/tags/%s' % ptag, 'commit', phead, sha_or_none(kpath, '%s^{commit}' % ptag), 'the tag before, its commit, unmoved'),
                ('refs/tags/%s' % ptag, 'object', pobj, sha_or_none(kpath, 'refs/tags/%s' % ptag), 'the tag before, its object, unmoved')]
        out.append((kn, kpath if os.path.isdir(kpath) else None, refs))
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
    cases.append(('a tag wanted absent, then planted at the remote', '%s ; %s' % (
        compare({}, 'refs/tags/v9', '', '', 'absent')[1], compare({'refs/tags/v9': a}, 'refs/tags/v9', '', '', 'absent')[1]), 'EQUAL ; NOT EQUAL'))
    return [(w, gt, want, gt == want) for w, gt, want in cases]


def read():
    at = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    L = ['%s -- THE REMOTE HEADS AFTER THE PUSHES, IN THE POST-PUSH SUITE`S PLACE ((R396)(2)(a) as (R423)(2) carries it, amendment row 1; b775`s '
         'reference) (read at %s; one `git ls-remote --heads --tags origin` per repository; each repository by its role)' % (ACT, at), '']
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
            L.append('  %s%s: remote %s ; wanted %s (%s) ; local %s ; %s' % (ref, ' (object)' if kind == 'object' else (' (absent)' if kind == 'absent' else ''),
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
