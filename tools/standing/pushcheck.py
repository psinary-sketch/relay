# -*- coding: utf-8 -*-
"""standing/pushcheck.py -- v1.23.0, (R353)(3)(iii), b742 events (4): THE PUSH TOOL REFUSES AT ITSELF WHEN ITS BRANCH OR ITS STEP ROW IS ABSENT.

b742 sent `tools/push_gated.sh /d/relay push-b742-preroot` at 22:01:12Z before the step rows' commit and before the branch was made; the script
went on to `git rev-parse refs/heads/push-b742-preroot` and git refused ("ambiguous argument"), exit 128 at the ref -- a refusal by accident of the
order of its lines, with the step rows still uncommitted. tools/push_gated.sh now calls this check after its push-*|repair-* test and before it
reads any ref; a refusal exits 13 with nothing checked out and nothing pushed:
  - the branch must stand in the repository (refs/heads/<branch>);
  - the relay's step bank for the act (data/<act>_steps.json) must be tracked and carry no change against the relay's HEAD (the row committed
    before the push, b741's order: the steps committed, the branch made, then the push).

  python -X utf8 tools/standing/pushcheck.py <repo> <branch> [act]     exit 0 CLEAR, 13 REFUSED (one line naming each fault)

v1.40.6, (R393) as the author's answers of 2026-12-06 amend it (relay data/b783_amendments.json row 2), b783 defects (u), (v): THE ACT'S
OWN FACE BEFORE ITS LOCK. b783's face was pushed at 9ae9b00a before its lock and written again whole by its tool, and rewritten() refused the
push (19:39:57Z). A face is written whole by its tool until the lock, and the lock appends its block (tools/reg_seal.py LOCKMARK); face_apart
reads the act's own face (data/<act>_registration_<date>.txt) apart while neither its pushed form nor its new form carries the lock block. A
locked face, a face whose pushed form was locked, a removed face, a suffixed face and every other bank are read as before.

v1.40.7, (R393) as the author's answer of 2026-12-06T21:30:23.648Z amends it (relay data/b783_amendments.json row 3), b783 defects (x), (y):
THE BANKS THE ACT'S OWN TOOLS WRITE WHOLE BEFORE THE LOCK. Seven of b783's gate banks, pushed at 96c09d22 before the lock, were written again
whole by the gate's next run, and rewritten() refused the push (21:24:28Z). whole_listed reads the act's list of those banks, data/<act>_whole_banks.json
at the head (its `whole`, taken from the tools' routes by the act's tool), each a data/<act>_*.txt; rewritten() reads a listed bank apart where it is
modified and neither the base's nor the head's registration face carries the lock block (face_locked). The three append-only banks (events,
defects, author answers) are never read apart, listed or not (never_apart). A removed bank, an unlisted bank, a listed bank once a face is locked,
and every bank where the head holds no list are read as before.

v1.40.9, (R395) as the author's answers of 2026-12-08T02:27:51.440Z and 02:36:50.738Z amend it (relay data/b785_amendments.json row 2),
b785 defects (s), (u): THE REMOVAL OF A PROBE PATH FROM THE INDEX. b785 committed its ten probe banks and pushed five, where standing/probes.py
keeps every probe output untracked and the lock gate refuses one tracked ((R344) N4); their removal from the index (62f0b451) was refused by
rewritten(), which refuses every removal of a pushed bank. probe_path reads a removed path apart where it is a probe output of the act
(probes.is_probe) in data/ itself, a probe being no bank of the close. A probe rewritten, a probe of another act, of no part or in a
subfolder, and every other removal and rewrite are read as before.
"""
import os
import subprocess
import sys

S = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(os.path.dirname(S))
ACT_REPOS = tuple(os.path.normcase(os.path.abspath(p)) for p in (RELAY, 'D:/MY-DOwnloads/PLACE-papers'))


def _git(repo, *a):
    return subprocess.run(['git', '-C', repo] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')


def faults(repo, branch, act, relay=RELAY):
    out = []
    if _git(repo, 'rev-parse', '-q', '--verify', 'refs/heads/%s' % branch).returncode != 0:
        out.append('THE BRANCH %s IS NOT IN %s (make it after the step rows are committed)' % (branch, repo))
    steps = 'data/%s_steps.json' % act
    top = os.path.normcase(os.path.abspath(_git(repo, 'rev-parse', '--show-toplevel').stdout.strip() or repo))
    if top not in ACT_REPOS:
        return out   # a fixture repository (tools/test_push_gated.sh's temporary clones): the branch read, no act's step bank stands for it
    if _git(relay, 'ls-files', '--error-unmatch', steps).returncode != 0:
        out.append('THE STEP BANK %s IS NOT TRACKED IN THE RELAY' % steps)
    elif _git(relay, 'diff', '--quiet', 'HEAD', '--', steps).returncode != 0:
        out.append('THE STEP BANK %s CARRIES AN UNCOMMITTED ROW (commit the step rows before the push)' % steps)
    if top == os.path.normcase(os.path.abspath(relay)):   # ### v1.24.0, (R354)(2)(iv)
        for p in rewritten(relay, act, 'refs/remotes/origin/main', 'refs/heads/%s' % branch):
            out.append('A PUSHED BANK REWRITTEN: %s differs from its pushed form other than by an append (write the corrected form to a new bank at a '
                       'suffixed path, data/%s_2.txt, with a dated note naming the pushed one)' % (p, p[5:-4]))
    return out


LOCKMARK = b'### THE REGISTRATION LOCK (emitted by tools/reg_seal.py; do not retype).'   # ### v1.40.6: tools/reg_seal.py :52, as bytes


def face_apart(act, path, old, new):
    """v1.40.6, (R393) as amended by data/b783_amendments.json row 2: True where `path` is the act's own registration face and neither its
    pushed form `old` nor its new form `new` (bytes) carries the lock block -- the face its tool writes whole until the lock. Pure."""
    import re
    return (bool(act) and re.match(r'^data/%s_registration_\d{4}-\d\d-\d\d\.txt$' % re.escape(act), path or '') is not None
            and LOCKMARK not in (old or b'') and LOCKMARK not in (new or b''))


NEVER_APART = ('events', 'defects', 'author_answers')   # ### v1.40.7: the append-only banks the author's word keeps under the rule


def never_apart(act, path):
    """v1.40.7: True where `path` is the act's events, defects or author answers bank. Pure."""
    return path in tuple('data/%s_%s.txt' % (act, n) for n in NEVER_APART)


def whole_listed(repo, act, rev):
    """v1.40.7: the banks data/<act>_whole_banks.json at `rev` lists under `whole`, each a data/<act>_*.txt in data/ itself and none of the three
    never read apart; an absent or unreadable list reads none."""
    import json
    import re
    r = subprocess.run(['git', '-C', repo, 'show', '%s:data/%s_whole_banks.json' % (rev, act)], capture_output=True)
    if r.returncode != 0:
        return set()
    try:
        w = json.loads(r.stdout.decode('utf-8')).get('whole') or []
    except (ValueError, AttributeError, UnicodeDecodeError):
        return set()
    rx = re.compile(r'^data/%s_[^/]+\.txt$' % re.escape(act))
    return set(p for p in w if isinstance(p, str) and rx.match(p) and not never_apart(act, p))


def probe_path(act, path):
    """v1.40.9: True where `path` is a probe output of the act (standing/probes.py is_probe) in data/ itself; read for a removal alone."""
    import re
    if not act or re.match(r'^data/[^/]+$', path or '') is None:
        return False
    try:
        if S not in sys.path:
            sys.path.insert(0, S)
        import probes as PB
        return bool(PB.is_probe(act, path))
    except Exception:  # noqa: BLE001
        return False


def face_locked(repo, act, rev):
    """v1.40.7: True where a registration face of the act (data/<act>_registration_<date>*.txt) at `rev` carries the lock block."""
    import re
    rx = re.compile(r'^data/%s_registration_\d{4}-\d\d-\d\d[^/]*\.txt$' % re.escape(act))
    for n in _git(repo, 'ls-tree', '-r', '--name-only', rev, '--', 'data/').stdout.split('\n'):
        if rx.match(n.strip()):
            b = subprocess.run(['git', '-C', repo, 'show', '%s:%s' % (rev, n.strip())], capture_output=True).stdout
            if LOCKMARK in (b or b''):
                return True
    return False


def rewritten(repo, act, base, head):
    """v1.24.0, (R354)(2)(iv), b743 events (15): the act's text banks (data/<act>_*.txt) present at `base` (the remote's main as last pushed) whose
    form at `head` is not the pushed form with lines appended -- a pushed bank is never rewritten. The banks appended by design after the lock
    (standing.act.post_lock_appended) are read apart. A base or head that does not resolve reads nothing."""
    if _git(repo, 'rev-parse', '-q', '--verify', base).returncode != 0 or _git(repo, 'rev-parse', '-q', '--verify', head).returncode != 0:
        return []
    try:
        if S not in sys.path:
            sys.path.insert(0, S)
        import act as A
        apart = set(A.post_lock_appended(act))
    except Exception:  # noqa: BLE001
        apart = set()
    out = []
    whole = whole_listed(repo, act, head) if act else set()   # ### v1.40.7
    locked = None
    for l in _git(repo, 'diff', '--name-status', base, head, '--', 'data/%s_*.txt' % act).stdout.split('\n'):
        x = l.split('\t')
        if len(x) < 2 or x[0][:1] not in ('M', 'D') or x[1] in apart:
            continue
        if x[0][:1] == 'D' and probe_path(act, x[1]):   # ### v1.40.9: a probe output's removal from the index, read apart
            continue
        old = subprocess.run(['git', '-C', repo, 'show', '%s:%s' % (base, x[1])], capture_output=True).stdout.replace(b'\r', b'')
        new = subprocess.run(['git', '-C', repo, 'show', '%s:%s' % (head, x[1])], capture_output=True).stdout.replace(b'\r', b'')
        if x[0][:1] == 'M' and face_apart(act, x[1], old, new):   # ### v1.40.6: the act's own face before its lock, read apart
            continue
        if x[0][:1] == 'M' and x[1] in whole and not never_apart(act, x[1]):   # ### v1.40.7: a listed bank before the lock, read apart
            if locked is None:
                locked = face_locked(repo, act, base) or face_locked(repo, act, head)
            if not locked:
                continue
        if x[0][:1] == 'D' or not new.startswith(old):
            out.append(x[1])
    return out


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    act = argv[2] if len(argv) > 2 else None
    if not act:
        sys.path.insert(0, S)
        import act as A
        act = A.current()['act']
    bad = faults(argv[0], argv[1], act)
    if bad:
        for b in bad:
            print('push_gated: REFUSED AT THE TOOL -- %s. NOTHING IS PUSHED' % b, file=sys.stderr)
        sys.exit(13)
    print('push_gated: pushcheck CLEAR -- branch %s stands; %s committed' % (argv[1], 'data/%s_steps.json' % act))


if __name__ == '__main__':
    main(sys.argv[1:])
