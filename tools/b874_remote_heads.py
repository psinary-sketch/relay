# -*- coding: utf-8 -*-
"""tools/b874_remote_heads.py -- (R484)(2), (R396)(2)(a) as (R484)(2) carries it: one read of each remote's head standing in the
post-push suite's place; b832's reader (itself b830's, b829's and b825's) under this act's name ((R484)(2)(eh), scratch mk_rh832.py), b775's reference kept (each pushed
repository read against the commit its last push read back), with the kernel's part set for b874: main and the tag v0.63 of (4)(iv).

THE REPOSITORIES, each by its role, one `git ls-remote --heads --tags origin` each:
  the relay and the papers: main against the read-back of this act's last push capture of the repository, and no branch push-b874-* there;
  the gated repository: no file at this act ((R484)(14)); main against the clone's HEAD, and no branch push-b874-* there;
  SIDE-explicit-formula: main against the read-back of this act's push capture of the kernel where (4)(iv) moved it, else at ec8ac850; the
    branch push-b829-psi, not pushed at this act, against the clone's (the branch kept, (14)); the tag v0.63 at 4a5ce557 by its peeled commit
    and the clone's object where the clone holds it, absent where it does not ((4)(v), (vi)); v0.62 unmoved at its commit and its object;
    the remote's tag set equal to the clone's;
  SIDE-kernel and SIDE-lv-conservation: no commit and no tag at this act ((R484)(14)); main against the clone's main, the remote's tag set
    equal to the clone's.
A read that is refused is printed UNREAD and not tried again. b824's planted controls, their act's name set to b874. No path, remote address
or account is printed or written: each repository is named by its role.

CHANGED FROM b832's: the act's name, and the kernel's main and v0.63 as above. compare(), remote(), controls() and read() as b824's.
SET AT b874's CLOSE (defects (e)): the words "SET AT b874 COMPONENT 4" stood here carried from b873, with b873's v0.67, v0.66 and 244b880b beneath them,
unset at this act before its dry read. Now: the tag v0.68 at 0f648568 where it is cut (absent where not), v0.67 unmoved at e3c0ed39 with
its object, main against the read-back of this act's push of it (else e3c0ed39, as b873 left it), and the branch push-b874-line against
the read-back of its last push; the lines above that name v0.63, 4a5ce557, ec8ac850 and push-b829-psi are b832's as carried.

Run at the close after the record's pushes. The bank is written once: `read --bank` refuses where data/b874_remote_heads.txt stands.

Usage: python -X utf8 -u tools/b874_remote_heads.py read           (prints; writes nothing)
       python -X utf8 -u tools/b874_remote_heads.py read --bank    (writes data/b874_remote_heads.txt, LF, no BOM)
       python -X utf8 -u tools/b874_remote_heads.py control        (the planted controls alone; no remote read)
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
import b874_worklist as K  # noqa: E402

ACT = 'b874'
D = os.path.join(ROOT, 'data')
BANK = os.path.join(D, '%s_remote_heads.txt' % ACT)
NL = chr(10)
GATED_DIR = K.GATED_DIR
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


EF, EF_PATH = 'SIDE-explicit-formula', 'D:/SIDE-explicit-formula'
NEW_TAG = 'v0.68'          # ### SET AT b874's close, (R484)(5)(f): the tag at TIP where all read as asked; wanted at the remote as the clone holds it, ABSENT where the clone holds none
TIP = '0f648568'  # ### the commit to be tagged, the head of push-b874-line (groups (a) to (d)), by its prefix
PREV_TAG, PREV_AT, PREV_OBJ = 'v0.67', 'e3c0ed392506b5e1ae1212a1f6770fcfefc7e51e', '40c97bd3790aab717315bfe1737604ac1fb1256c'   # ### v0.67 unmoved (read at the remote at b874 06:31Z)
MAIN_BEFORE = 'e3c0ed39'   # ### the kernel's main at this act's opening, as b873 left it (v0.67)
BRANCH = 'push-b874-line'   # ### the act's branch of the kernel, the branch of the build
BRANCH_RB = re.compile(r'^push_gated: branch push-b874-line read back at the remote: ([0-9a-f]{7,40})\s*$', re.M)
OTHERS = (('SIDE-kernel', 'D:/SIDE-kernel'), ('SIDE-lv-conservation', 'D:/SIDE-lv-conservation'))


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


def tagset(path):
    if not path:
        return ''
    rc, out = g(path, 'tag', '--list')
    return ' '.join(sorted('refs/tags/' + x.strip() for x in out.split(NL) if x.strip())) if rc == 0 else ''


def wanted():
    out = []
    gd = GATED_DIR if os.path.isdir(GATED_DIR) else None
    for role, path, name, local in (('relay', ROOT, 'relay', 'refs/heads/main'), ('papers', K.PP, 'PLACE-papers', 'refs/heads/main'),
                                    ('the gated repository', gd, 'Leveled-Foundations-Safe', 'HEAD')):
        cap, rb = last_capture(ACT, name)
        if not cap and local == 'HEAD' and path:
            # ### b874 ((R484)(14)), as b832: the gated repository takes no file at this act and has no capture of it; its reference is the
            # ### clone's HEAD, which the act left as it entered it
            rb = sha_or_none(path, local)
            cap = 'NO PUSH AT THIS ACT ((14)): the clone`s HEAD'
        out.append((role, path, [('refs/heads/main', 'commit', rb, sha_or_none(path, local), 'the read-back of %s%s' % (
            cap or 'NO CAPTURE', ' ; local: the clone`s HEAD' if local == 'HEAD' else '')),
                                 ('refs/heads/push-%s-' % ACT, 'prefix', '', '', 'no branch of this act at the remote')]))
    path = EF_PATH if os.path.isdir(EF_PATH) else None
    mcap, mrb = last_capture(ACT, EF)
    bcap, brb = last_branch(ACT, EF)
    refs = [('refs/heads/main', 'commit', mrb or sha_or_none(EF_PATH, MAIN_BEFORE), sha_or_none(EF_PATH, 'refs/heads/main'),
             ('the read-back of %s' % mcap) if mrb else 'e3c0ed39, main as b873 left it: no push of main at this act'),
            ('refs/heads/%s' % BRANCH, 'commit', brb or sha_or_none(EF_PATH, 'refs/heads/%s' % BRANCH), sha_or_none(EF_PATH, 'refs/heads/%s' % BRANCH),
             ('the read-back of %s, the branch kept' % bcap) if brb else 'the clone`s, not pushed at this act, the branch kept')]
    tobj = sha_or_none(EF_PATH, 'refs/tags/%s' % NEW_TAG)
    tpeel = sha_or_none(EF_PATH, '%s^{commit}' % NEW_TAG)
    if tobj:
        refs += [('refs/tags/%s' % NEW_TAG, 'commit', tpeel if tpeel.startswith(TIP) else TIP, tpeel, 'the tag of (5)(f), its commit, at %s' % TIP),
                 ('refs/tags/%s' % NEW_TAG, 'object', tobj, tobj, 'the tag of (5)(f), its object as the clone holds it')]
    else:
        refs += [('refs/tags/%s' % NEW_TAG, 'absent', '', '', 'NO TAG CUT AT THIS ACT ((5)(g)): the clone holds none, and the remote is wanted without one')]
    refs += [('refs/tags/%s' % PREV_TAG, 'commit', PREV_AT, sha_or_none(EF_PATH, '%s^{commit}' % PREV_TAG), 'the tag before, its commit, unmoved'),
             ('refs/tags/%s' % PREV_TAG, 'object', PREV_OBJ, sha_or_none(EF_PATH, 'refs/tags/%s' % PREV_TAG), 'the tag before, its object, unmoved'),
             ('refs/tags/', 'tagset', '', tagset(path), 'the remote`s tag names equal to the clone`s')]
    out.append((EF, path, refs))
    for kn, kpath in OTHERS:
        kp = kpath if os.path.isdir(kpath) else None
        m = sha_or_none(kp, 'refs/heads/main')
        out.append((kn, kp, [('refs/heads/main', 'commit', m, m, 'the clone`s main, no commit at b874 ((R484)(14))'),
                             ('refs/tags/', 'tagset', '', tagset(kp), 'the remote`s tag names equal to the clone`s, no tag at b874')]))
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
        compare({'refs/heads/main': a}, 'refs/heads/push-b874-', '', '', 'prefix')[1],
        compare({'refs/heads/push-b874-preroot': a}, 'refs/heads/push-b874-', '', '', 'prefix')[1]), 'EQUAL ; NOT EQUAL'))
    cases.append(('the tag set: equal, then a tag added at the remote', '%s ; %s' % (
        compare({'refs/tags/v1': a, 'refs/tags/v1^{}': b}, 'refs/tags/', '', 'refs/tags/v1', 'tagset')[1],
        compare({'refs/tags/v1': a, 'refs/tags/v2': c}, 'refs/tags/', '', 'refs/tags/v1', 'tagset')[1]), 'EQUAL ; NOT EQUAL'))
    return [(w, gt, want, gt == want) for w, gt, want in cases]


def read():
    at = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    L = ['%s -- THE REMOTE HEADS AFTER THE PUSHES, IN THE POST-PUSH SUITE`S PLACE ((R396)(2)(a) as (R484)(2) carries it; b775`s '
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
