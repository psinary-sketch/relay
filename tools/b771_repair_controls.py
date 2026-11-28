# -*- coding: utf-8 -*-
"""b771 -- THE PLANTED CONTROLS OF THE KEYS OF (R381)(4), each revision probed apart in its own interpreter.

[K34] THE GRADE CELL READER OF THE TERMINAL TABLE (tools/terminal_table.py, the tight matcher, WINDOW at :514, the pairing from :592).
  python -X utf8 -u tools/b771_repair_controls.py k34 <head|work> [--bank]
  head: tools/terminal_table.py as committed at relay HEAD (read by git show, compiled and run in this interpreter alone);
  work: the working file. Each revision's grade_cells() and build() are run with their prints swallowed; NOTHING IS WRITTEN except, with
  --bank, this run's lines appended to data/b771_repair_controls.txt (never a line rewritten).
  THE CONTROLS ((R381)(4) [K34], ITS PLANTED CONTROLS):
   C1 a planted line in [D1]'s form: it names one statement (`alpha_prior_sign`), and its next sentence grades the statements it speaks of
      in words ("Each statement binds its premises ...; its grade is INTERFACES"): the former's cell stands as it stood, no INTERFACES
      cell for it (head: the fault, the cell read; work: none);
   C2 a planted line naming one statement and grading a second by name: the grade is the second's, never the first's (both revisions);
   C3 a planted table row whose own grade cell is moved (DERIVES to INTERFACES) reads as moved by tools/table_gate.py's own comparison
      (both revisions);
   C4 the committed table's other cells: the table regenerated in memory against relay HEAD's data/terminal_table.json as the gate reads
      it, each moved row printed (head: the one fault, rh_imp_h2_sign DERIVES to CONFLICT; work: none);
   C5 the live [D1] cell: no INTERFACES cell for rh_imp_h2_sign read from OPEN_TRAILS (head: the cell; work: none); both yields printed.

[K35] THE PRE-ROOT PUSH AFTER A LATE ANSWER (tools/standing/commit.py, the route `forward`; rootparts.py :104-:105, :150; push_gated.sh :239).
  python -X utf8 -u tools/b771_repair_controls.py k35 <head|work> [--bank]
  In a scratch pair (a bare origin and a clone, removed after; no path printed): C1 a planted pre-root branch behind HEAD is moved to HEAD
  and pushed by tools/push_gated.sh with no branch deleted, the remote main read back equal to HEAD (head: the route absent, the remake
  by `branch` refused and the gated push sending the old tip -- the fault); C2 a branch no ancestor of HEAD is refused; C3 a branch not
  the act's own pre-root branch is refused; C4 a branch at HEAD writes nothing; C5 a branch whose name stands at the remote is refused.
"""
import contextlib
import io
import os
import subprocess
import sys
import time
import types

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
OUT = []


def say(s=''):
    OUT.append(s)
    print(s)


def load_tt(rev):
    path = os.path.join(ROOT, 'tools', 'terminal_table.py')
    if rev == 'head':
        r = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:tools/terminal_table.py'], capture_output=True)
        if r.returncode != 0:
            raise SystemExit('### k34: HEAD:tools/terminal_table.py does not read')
        src = r.stdout.decode('utf-8')
    else:
        with open(path, encoding='utf-8') as fh:
            src = fh.read()
    m = types.ModuleType('terminal_table_%s' % rev)
    m.__file__ = path
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(src, '%s@%s' % (path, rev), 'exec'), m.__dict__)
    return m


PLANT_D1 = ('PLANT [D9]: the composition `SIDEPlant.gamma_family_sign` and `SIDEPlant.gamma_of_premises` compiled; its half at zeta being '
            '`alpha_prior_sign`, compiled at an earlier act. Each statement binds its premises and nothing else; its grade is INTERFACES on '
            'those named premises.')
PLANT_NAMED = 'PLANT: `alpha_prior_sign` stands as compiled. `beta_next_sign` reads INTERFACES on its premise.'
PLANT_ROW_WAS = '| `delta_row_sign` DERIVES | PLANT |'
PLANT_ROW_NOW = '| `delta_row_sign` INTERFACES | PLANT |'


def planted_cells(m, text):
    keep_lf, keep_rd = m.ledger_files, m.read
    m.ledger_files = lambda: [('PLANT/LEDGER.md', '<plant>')]
    m.read = lambda p: text if p == '<plant>' else keep_rd(p)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return [(c['name'], c['grade']) for c in m.grade_cells()]
    finally:
        m.ledger_files, m.read = keep_lf, keep_rd


def k34(rev):
    import json
    import table_gate as TG
    t0 = time.time()
    m = load_tt(rev)
    fault = rev == 'head'
    say('### [K34] the planted controls at the %s revision of tools/terminal_table.py (%s)' % (
        rev.upper(), time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    ok = []
    c1 = planted_cells(m, PLANT_D1)
    hit = [c for c in c1 if c[0] == 'alpha_prior_sign']
    want = [('alpha_prior_sign', 'INTERFACES')] if fault else []
    ok.append(hit == want)
    say('  C1 the [D1] form, one statement named and the next sentence grading statements in words: cells %s ; the former`s %s ; want %s -> %s'
        % (c1, hit, want or 'none', 'AS WANTED' if ok[-1] else 'NOT AS WANTED'))
    c2 = planted_cells(m, PLANT_NAMED)
    ok.append(('beta_next_sign', 'INTERFACES') in c2 and not [c for c in c2 if c[0] == 'alpha_prior_sign'])
    say('  C2 one statement named and a second graded by name: cells %s ; want beta_next_sign INTERFACES and none for alpha_prior_sign -> %s'
        % (c2, 'AS WANTED' if ok[-1] else 'NOT AS WANTED'))
    was, now = planted_cells(m, PLANT_ROW_WAS), planted_cells(m, PLANT_ROW_NOW)
    mv3 = TG.moved([dict(repo='PLANT', name=n, grade=g) for n, g in was], [dict(repo='PLANT', name=n, grade=g) for n, g in now])[0]
    ok.append(mv3 == [('PLANT', 'delta_row_sign', 'DERIVES', 'INTERFACES')])
    say('  C3 a planted row whose own grade cell is moved: was %s ; now %s ; the gate`s comparison moved %s -> %s'
        % (was, now, mv3, 'AS WANTED' if ok[-1] else 'NOT AS WANTED'))
    r = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:data/terminal_table.json'], capture_output=True)
    prior = json.loads(r.stdout.decode('utf-8'))['rows']
    with contextlib.redirect_stdout(io.StringIO()):
        R = m.build()
        cells = m.grade_cells()
        try:
            v4 = m.grade_cells(sentences=False)
        except TypeError:   # ### a revision carrying v4 alone (HEAD, or the working file before the edit)
            v4 = cells
    mv, add, gone = TG.moved(prior, R['rows'])
    want4 = [('SIDE-explicit-formula', 'SIDEExplicitFormula.B321.rh_imp_h2_sign', 'DERIVES', 'CONFLICT')] if fault else []
    ok.append(mv == want4 and not add and not gone)
    say('  C4 the committed table`s other cells (relay HEAD data/terminal_table.json, %d rows) against the table regenerated in memory (%d rows): '
        'moved %d ; added %d ; gone %d ; want %s -> %s' % (len(prior), len(R['rows']), len(mv), len(add), len(gone),
                                                           want4 or 'none moved', 'AS WANTED' if ok[-1] else 'NOT AS WANTED'))
    for x in mv:
        say('     moved %s / %s : %s -> %s' % x)
    for x in add:
        say('     added %s / %s' % x)
    for x in gone:
        say('     gone %s / %s' % x)
    d1 = [(c['ledger'], c['line']) for c in cells if c['name'].endswith('rh_imp_h2_sign') and c['grade'] == 'INTERFACES']
    want5 = [('PLACE-papers/OPEN_TRAILS.md', 19607)] if fault else []
    ok.append(d1 == want5)
    say('  C5 the live [D1] cell, an INTERFACES cell for rh_imp_h2_sign: %s ; want %s -> %s' % (d1, want5 or 'none', 'AS WANTED' if ok[-1] else 'NOT AS WANTED'))
    say('  THE YIELDS (the lineage rule): v4, the committed tight matcher, %d cells over %d names%s ; v5, the sentence-aware matcher, %s' % (
        len(v4), len(set(c['name'] for c in v4)), ' (HEAD carries v4 alone)' if fault else '',
        'not in HEAD' if fault else '%d cells over %d names' % (len(cells), len(set(c['name'] for c in cells)))))
    verdict = '%d OF %d AS WANTED' % (sum(ok), len(ok))
    say('### [K34] at %s: %s%s ; %.0f s' % (rev.upper(), verdict, ' (THE FAULT READ AT HEAD, AS WANTED)' if fault and all(ok) else '', time.time() - t0))
    return all(ok)


# ================================================================================ [K35] THE PRE-ROOT PUSH AFTER A LATE ANSWER
# ### (R381)(4) [K35]: the one-call tool's route that moves an act's own pre-root branch forward to HEAD, where the branch is local alone
# ### and an ancestor of HEAD. The controls run in a scratch pair (a bare origin and a clone, made by tempfile and removed after, its path
# ### printed nowhere), each git write of the planting by plain git in the scratch alone; the route under test is tools/standing/commit.py's
# ### write_route at the revision named, its mark in the scratch; the push is tools/push_gated.sh as committed, run by bash on the clone.
K35_ACT = 'b9k35'   # ### a planted act standing for none; its pre-root branch push-b9k35-preroot
K35_BRANCH = 'push-%s-preroot' % K35_ACT


def load_commit(rev):
    path = os.path.join(ROOT, 'tools', 'standing', 'commit.py')
    if rev == 'head':
        r = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:tools/standing/commit.py'], capture_output=True)
        if r.returncode != 0:
            raise SystemExit('### k35: HEAD:tools/standing/commit.py does not read')
        src = r.stdout.decode('utf-8')
    else:
        with open(path, encoding='utf-8') as fh:
            src = fh.read()
    sp = os.path.join(ROOT, 'tools', 'standing')
    if sp not in sys.path:
        sys.path.insert(0, sp)
    m = types.ModuleType('commit_%s' % rev)
    m.__file__ = path
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(src, '%s@%s' % (path, rev), 'exec'), m.__dict__)
    return m


def _g(repo, *a):
    return subprocess.run(['git', '-C', repo] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')


def _tip(repo, name):
    return _g(repo, 'rev-parse', '-q', '--verify', 'refs/heads/%s^{commit}' % name).stdout.strip()


def _names(repo):
    return sorted(l.strip() for l in _g(repo, 'for-each-ref', '--format=%(refname:short)', 'refs/heads/').stdout.split('\n') if l.strip())


def _push_gated(clone, branch):
    """(exit, the remote main read back by push_gated.sh) ; nothing of its output kept beside the read-back line's sha."""
    import shutil
    bash = shutil.which('bash') or 'bash'
    r = subprocess.run([bash, os.path.join(ROOT, 'tools', 'push_gated.sh').replace('\\', '/'), clone.replace('\\', '/'), branch],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=ROOT)
    back = ''
    for l in ((r.stdout or '') + '\n' + (r.stderr or '')).split('\n'):
        if l.startswith('push_gated: main read back at the remote: '):
            back = l.rsplit(' ', 1)[-1].strip()
    return r.returncode, back


def k35(rev):
    import shutil
    import tempfile
    t0 = time.time()
    M = load_commit(rev)
    fault = rev == 'head'
    ok = []
    say('### [K35] the planted controls at the %s revision of tools/standing/commit.py (%s)' % (rev.upper(), time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    tmp = tempfile.mkdtemp(prefix='k35_')
    try:
        origin, clone = os.path.join(tmp, 'origin.git'), os.path.join(tmp, 'clone')
        _g(tmp, 'init', '-q', '--bare', origin)
        _g(tmp, 'init', '-q', '-b', 'main', clone)
        os.makedirs(os.path.join(tmp, 'nohooks'))
        for k, v in (('user.email', 'planted@example.invalid'), ('user.name', 'planted'), ('core.autocrlf', 'false'),
                     ('commit.gpgsign', 'false'), ('core.hooksPath', os.path.join(tmp, 'nohooks').replace('\\', '/'))):
            _g(clone, 'config', k, v)
        _g(clone, 'remote', 'add', 'origin', origin.replace('\\', '/'))

        def commit(word):
            with open(os.path.join(clone, 'f.txt'), 'a', encoding='utf-8', newline='\n') as fh:
                fh.write(word + '\n')
            _g(clone, 'add', 'f.txt')
            _g(clone, 'commit', '-q', '-m', word)
            return _g(clone, 'rev-parse', 'HEAD').stdout.strip()

        mark = os.path.join(tmp, 'mark.json')

        def fwd(name):
            try:
                return 'DONE', M.write_route('relay', 'forward', [name], act=K35_ACT, repo=clone, mark_path=mark) or ''
            except M.Refused as e:
                return 'REFUSED', str(e)

        c1 = commit('c1')
        _g(clone, 'push', '-q', 'origin', 'main')
        _g(clone, 'branch', K35_BRANCH)                     # ### the act's pre-root branch at c1, local alone
        rc0, back0 = _push_gated(clone, K35_BRANCH)         # ### the pre-root push as the act makes it
        c2 = commit('c2 the answer banked after the pre-root push')
        names0 = _names(clone)
        # ### C1: the branch behind HEAD
        st, why = fwd(K35_BRANCH)
        tip1 = _tip(clone, K35_BRANCH)
        try:
            M.write_route('relay', 'branch', [K35_BRANCH], act=K35_ACT, repo=clone, mark_path=mark)
            remade = 'DONE'
        except M.Refused:
            remade = 'REFUSED'
        rc1, back1 = _push_gated(clone, K35_BRANCH)
        names1 = _names(clone)
        if fault:
            ok.append(rc0 == 0 and back0 == c1 and st == 'REFUSED' and "'forward' is not one of" in why and tip1 == c1 and remade == 'REFUSED'
                      and rc1 == 0 and back1 == c1 and back1 != c2 and names1 == names0)
            want = 'the route absent (the fault), the branch`s remake refused, the gated push sending the old tip: the remote main not HEAD'
        else:
            ok.append(rc0 == 0 and back0 == c1 and st == 'DONE' and tip1 == c2 and remade == 'REFUSED' and rc1 == 0 and back1 == c2 and names1 == names0)
            want = 'moved to HEAD, pushed by push_gated.sh, the remote main read back equal to HEAD, no branch deleted'
        say('  C1 a planted pre-root branch behind HEAD (pushed at c1, HEAD at c2 by a late answer): the route %s (%s) ; the branch at %s ; '
            'the remake by `branch` %s ; push_gated.sh exit %d, the remote main read back %s (HEAD %s) ; branches before %d, after %d, the same %s ; '
            'want %s -> %s' % (st, why[:90].replace('\n', ' '), 'HEAD' if tip1 == c2 else ('c1' if tip1 == c1 else tip1[:8]), remade, rc1,
                               'HEAD' if back1 == c2 else ('c1' if back1 == c1 else back1[:8] or 'none'), c2[:8], len(names0), len(names1),
                               names1 == names0, want, 'AS WANTED' if ok[-1] else 'NOT AS WANTED'))
        # ### C2: the branch no ancestor of HEAD
        _g(clone, 'checkout', '-q', '-b', 'side-planted', c1)
        c3 = commit('c3 off the line')
        _g(clone, 'checkout', '-q', 'main')
        _g(clone, 'branch', '-f', K35_BRANCH, c3)
        st, why = fwd(K35_BRANCH)
        tip2 = _tip(clone, K35_BRANCH)
        ok.append(st == 'REFUSED' and tip2 == c3 and (("'forward' is not one of" in why) if fault else ('NOT AN ANCESTOR OF HEAD' in why)))
        say('  C2 a planted pre-root branch that is no ancestor of HEAD: the route %s (%s) ; the branch at %s ; want refused, the branch as planted -> %s' % (
            st, why[:110].replace('\n', ' '), 'as planted' if tip2 == c3 else tip2[:8], 'AS WANTED' if ok[-1] else 'NOT AS WANTED'))
        # ### C3: another stage's branch of the act
        other = 'push-%s-record' % K35_ACT
        _g(clone, 'branch', other, c1)
        st, why = fwd(other)
        tip3 = _tip(clone, other)
        ok.append(st == 'REFUSED' and tip3 == c1 and (("'forward' is not one of" in why) if fault else ('NOT THE ACT`S OWN PRE-ROOT BRANCH' in why)))
        say('  C3 a planted branch behind HEAD that is not the act`s own pre-root branch (%s): the route %s (%s) ; want refused, the branch as planted -> %s' % (
            other, st, why[:100].replace('\n', ' '), 'AS WANTED' if ok[-1] else 'NOT AS WANTED'))
        # ### C4: the branch at HEAD already
        _g(clone, 'branch', '-f', K35_BRANCH, c2)
        st, why = fwd(K35_BRANCH)
        tip4 = _tip(clone, K35_BRANCH)
        ok.append(tip4 == c2 and ((st == 'REFUSED') if fault else (st == 'DONE' and 'NOTHING WRITTEN' in why)))
        say('  C4 a planted pre-root branch at HEAD already: the route %s (%s) ; want nothing written -> %s' % (
            st, why[:100].replace('\n', ' '), 'AS WANTED' if ok[-1] else 'NOT AS WANTED'))
        # ### C5: the branch's name standing at the remote
        _g(clone, 'branch', '-f', K35_BRANCH, c1)
        _g(clone, 'push', '-q', 'origin', 'refs/heads/%s:refs/heads/%s' % (K35_BRANCH, K35_BRANCH))
        st, why = fwd(K35_BRANCH)
        tip5 = _tip(clone, K35_BRANCH)
        ok.append(st == 'REFUSED' and tip5 == c1 and (("'forward' is not one of" in why) if fault else ('NOT LOCAL ALONE' in why)))
        say('  C5 a planted pre-root branch behind HEAD whose name stands at the remote: the route %s (%s) ; want refused, the branch as planted -> %s' % (
            st, why[:100].replace('\n', ' '), 'AS WANTED' if ok[-1] else 'NOT AS WANTED'))
    finally:
        if os.path.isabs(tmp) and os.path.basename(tmp).startswith('k35_'):
            def _rw(fn, p, _e):
                os.chmod(p, 0o700)
                fn(p)
            shutil.rmtree(tmp, onerror=_rw)
    verdict = '%d OF %d AS WANTED' % (sum(ok), len(ok))
    say('  THE SCRATCH PAIR REMOVED: %s' % (not os.path.exists(tmp)))
    say('### [K35] at %s: %s%s ; %.0f s' % (rev.upper(), verdict, ' (THE FAULT READ AT HEAD, AS WANTED)' if fault and all(ok) else '', time.time() - t0))
    return all(ok)


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] in ('k34', 'k35') and a[1] in ('head', 'work'):
        good = (k34 if a[0] == 'k34' else k35)(a[1])
        if '--bank' in a:
            p = os.path.join(ROOT, 'data', 'b771_repair_controls.txt')
            new = not os.path.exists(p)
            with open(p, 'a', encoding='utf-8', newline='\n') as fh:
                if new:
                    fh.write('b771 -- THE PLANTED CONTROLS OF THE KEYS OF (R381)(4), BANKED BY tools/b771_repair_controls.py --bank, EACH RUN APPENDED\n\n')
                fh.write('\n'.join(OUT) + '\n\n')
            print('appended to data/b771_repair_controls.txt')
        sys.exit(0 if good else 1)
    raise SystemExit(__doc__)
