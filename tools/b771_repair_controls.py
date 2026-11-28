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


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == 'k34' and a[1] in ('head', 'work'):
        good = k34(a[1])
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
