"""b783, ruling (R393)(4)(k): SIDE-fano-darkness built at the seat at 0f6ce5b with leanprover/lean4:v4.29.0-rc8 and no Mathlib, and
the axioms of its five cited statements printed from the check file kept in the relay (tools/b783_fano_check.lean). The kernel takes
no commit: its tree is read clean before and after, and the olean is written to the run folder outside it.

usage:
  python -X utf8 -u tools/b783_fano.py control         the reader's cases on planted print lines; no lean run, nothing written
  python -X utf8 -u tools/b783_fano.py run             the reads, the build and the check, the bank's lines printed; nothing banked
  python -X utf8 -u tools/b783_fano.py run --write     the same, and the lines banked at data/b783_fano_prints.txt

The bank names no folder of the host: the kernel's place, the run folder and the relay are printed by name.
(R393)(4)(k): "The file does not build: the error's opening line is printed, no tag is cut, and the paper's cells stand."
"""
import hashlib
import os
import re
import subprocess
import sys
import time

ACT = 'b783'
KERNEL = 'D:/SIDE-fano-darkness'
WANT = '0f6ce5b131fe4e5c350989c2e9fb57cead09a7fb'
TOOLCHAIN = 'leanprover/lean4:v4.29.0-rc8'
VERSION_NEEDLE = 'version 4.29.0-rc8'
FILE = 'FanoTwoDarkness.lean'
FILE_LINES = 116
OUT = 'D:/b783-runs/fano'
RELAY = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\', '/')
CHECK = RELAY + '/tools/b783_fano_check.lean'
BANK = RELAY + '/data/b783_fano_prints.txt'
NS = 'FanoTwoDarkness'
NAMES = ['counts', 'point_line_count', 'pair_line_count', 'first_moment', 'second_moment']

DEP = re.compile(r"^'([^']+)' depends on axioms: \[(.*)\]\s*$")
NONE = re.compile(r"^'([^']+)' does not depend on any axioms\s*$")


def mask(s):
    """the host's folders printed by name."""
    for a, b in ((KERNEL, 'SIDE-fano-darkness'), (OUT, 'the run folder'), (RELAY, 'the relay')):
        for form in (a, a.replace('/', '\\'), a.lower(), a.replace('/', '\\').lower()):
            s = s.replace(form, b)
    return s


def read_prints(lines, names):
    """each name's profile from the print lines: a list of axioms, [] for none, or None where no line names it.
    Also the lines that carry an error or sorryAx. Pure."""
    prof, errors = {}, []
    for l in lines:
        m = DEP.match(l)
        if m:
            prof[m.group(1)] = [a.strip() for a in m.group(2).split(',') if a.strip()]
            continue
        m = NONE.match(l)
        if m:
            prof[m.group(1)] = []
            continue
        if 'error' in l or 'sorryAx' in l:
            errors.append(l)
    for l in lines:
        if 'sorryAx' in l and l not in errors:
            errors.append(l)
    return {n: prof.get(n) for n in names}, errors


def profile_text(p):
    if p is None:
        return 'NOT PRINTED'
    return 'none' if p == [] else '[' + ', '.join(p) + ']'


def control():
    cases = [
        ('a depends line read', ["'X.a' depends on axioms: [propext, Quot.sound]"], ['X.a'], {'X.a': ['propext', 'Quot.sound']}, 0),
        ('a none line read', ["'X.b' does not depend on any axioms"], ['X.b'], {'X.b': []}, 0),
        ('a name with no line NOT PRINTED', ["'X.a' does not depend on any axioms"], ['X.a', 'X.c'], {'X.a': [], 'X.c': None}, 0),
        ('sorryAx in a profile counted', ["'X.d' depends on axioms: [sorryAx]"], ['X.d'], {'X.d': ['sorryAx']}, 1),
        ('an error line counted', ["f.lean:3:0: error: unknown constant 'X.e'"], ['X.e'], {'X.e': None}, 1),
        ('a trailing CR read', ["'X.f' depends on axioms: [propext]\r"], ['X.f'], {'X.f': ['propext']}, 0),
    ]
    good = 0
    for title, lines, names, want, nerr in cases:
        got, errs = read_prints(lines, names)
        ok = got == want and len(errs) == nerr
        good += ok
        print('  CASE %-36s %s' % (title, 'AS WANTED' if ok else 'NOT AS WANTED: %r %r' % (got, errs)))
    print('### CONTROL: CASES %d ; AS WANTED %d' % (len(cases), good))
    return 0 if good == len(cases) else 1


def git(*args):
    r = subprocess.run(['git', '-C', KERNEL] + list(args), capture_output=True)
    return r.returncode, r.stdout


def run(write):
    out = []
    P = out.append
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    P('%s -- SIDE-fano-darkness BUILT AT THE SEAT AND ITS FIVE CITED STATEMENTS PRINTED, (R393)(4)(k) (%s)' % (ACT, stamp[:10]))
    P('')
    P('### by tools/b783_fano.py run --write at %s: the kernel read at its commit with its tree clean, its one file built with the toolchain' % stamp)
    P('### its lean-toolchain pins to an olean in the run folder, outside the tree, and the axioms printed from tools/b783_fano_check.lean')
    P('### with the search path set to that folder. The kernel takes no commit ((R393)(15)); its tree is read clean after the run.')
    P('')
    halt = []
    rc, head = git('rev-parse', 'HEAD')
    head = head.decode().strip()
    P('  THE COMMIT: HEAD %s ; WANTED %s ; %s' % (head, WANT, 'EQUAL' if head == WANT else 'NOT EQUAL'))
    if head != WANT:
        halt.append('HEAD')
    rc, st = git('status', '--porcelain')
    P('  THE TREE BEFORE: %s' % ('CLEAN' if not st.strip() else 'NOT CLEAN: ' + mask(st.decode().strip())))
    if st.strip():
        halt.append('TREE')
    rc, tc = git('show', '%s:lean-toolchain' % WANT)
    tc = tc.decode().strip()
    P('  THE TOOLCHAIN PIN: %s ; %s' % (tc, 'AS RULED' if tc == TOOLCHAIN else 'NOT AS RULED'))
    if tc != TOOLCHAIN:
        halt.append('TOOLCHAIN')
    rc, blob = git('show', '%s:%s' % (WANT, FILE))
    with open(KERNEL + '/' + FILE, 'rb') as f:
        work = f.read()
    hb, hw = hashlib.sha256(blob).hexdigest(), hashlib.sha256(work).hexdigest()
    P('  THE FILE: %s at %s, %d bytes, %d lines, sha256 %s ; the working file %s' % (
        FILE, WANT[:8], len(blob), blob.count(b'\n'), hb[:16], 'EQUAL' if hb == hw else 'NOT EQUAL, sha256 %s' % hw[:16]))
    if hb != hw or blob.count(b'\n') != FILE_LINES:
        halt.append('FILE')
    imports = [l for l in blob.decode('utf-8').split('\n') if l.startswith('import ')]
    P('  ITS IMPORTS: %s' % (', '.join(imports) if imports else 'none (vanilla Lean 4, no Mathlib)'))
    v = subprocess.run(['lean', '--version'], cwd=KERNEL, capture_output=True, text=True, encoding='utf-8')
    vline = (v.stdout or v.stderr).strip().split('\n')[0]
    P('  THE LEAN THE PIN RESOLVES: %s ; %s' % (vline, 'AS RULED' if VERSION_NEEDLE in vline else 'NOT AS RULED'))
    if VERSION_NEEDLE not in vline:
        halt.append('VERSION')
    if halt:
        P('### HALTED BEFORE THE BUILD: %s. Nothing built, nothing printed.' % ', '.join(halt))
        return finish(out, write, 2)
    os.makedirs(OUT, exist_ok=True)
    olean = OUT + '/FanoTwoDarkness.olean'
    if os.path.exists(olean):
        os.remove(olean)
    t0 = time.time()
    b = subprocess.run(['lean', FILE, '-o', olean], cwd=KERNEL, capture_output=True, text=True, encoding='utf-8')
    secs = time.time() - t0
    blines = [mask(l) for l in (b.stdout + b.stderr).split('\n') if l.strip()]
    P('  THE BUILD: lean %s -o <the run folder>/FanoTwoDarkness.olean ; exit %d ; %.1f s ; output lines %d ; the olean %s' % (
        FILE, b.returncode, secs, len(blines), ('%d bytes' % os.path.getsize(olean)) if os.path.exists(olean) else 'ABSENT'))
    for l in blines[:20]:
        P('    | %s' % l)
    if b.returncode != 0 or not os.path.exists(olean):
        err = [l for l in blines if 'error' in l]
        P('  THE ERROR\'S OPENING LINE: %s' % (err[0] if err else (blines[0] if blines else 'none printed')))
        P('### VERDICT: NOT BUILT. No print; no tag is cut; the paper\'s cells stand ((R393)(4)(k)).')
        tree_after(P)
        return finish(out, write, 1)
    env = dict(os.environ)
    env['LEAN_PATH'] = OUT
    t1 = time.time()
    c = subprocess.run(['lean', CHECK], cwd=KERNEL, capture_output=True, text=True, encoding='utf-8', env=env)
    csecs = time.time() - t1
    clines = [mask(l) for l in (c.stdout + c.stderr).split('\n') if l.strip()]
    P('  THE CHECK: lean tools/b783_fano_check.lean, the search path the run folder ; exit %d ; %.1f s ; output lines %d' % (
        c.returncode, csecs, len(clines)))
    for l in clines:
        P('    | %s' % l)
    full = ['%s.%s' % (NS, n) for n in NAMES]
    prof, errs = read_prints(clines, full)
    text = blob.decode('utf-8').split('\n')
    P('  THE FIVE, in (P)\'s form:')
    printed = 0
    for n, fn in zip(NAMES, full):
        at = [i + 1 for i, l in enumerate(text) if re.match(r'^theorem %s\b' % re.escape(n), l)]
        p = prof[fn]
        printed += p is not None
        P('    %s: axioms %s, SIDE-fano-darkness at %s, built at the seat; read at %s :%s' % (
            fn, profile_text(p), WANT[:8], FILE, at[0] if at else 'NOT FOUND'))
    std = {'propext', 'Classical.choice', 'Quot.sound'}
    within = sum(1 for fn in full if prof[fn] is not None and set(prof[fn]) <= std)
    P('### VERDICT: %s ; PRINTED %d OF 5 ; WITHIN THE THREE STANDARD AXIOMS %d OF 5 ; ERROR OR sorryAx LINES %d ; THE CHECK EXIT %d' % (
        'BUILT, EXIT 0' if b.returncode == 0 else 'NOT BUILT', printed, within, len(errs), c.returncode))
    tree_after(P)
    return finish(out, write, 0 if printed == 5 and not errs and c.returncode == 0 else 1)


def tree_after(P):
    rc, st = git('status', '--porcelain')
    P('  THE TREE AFTER: %s ; no commit, no file written in it' % ('CLEAN' if not st.strip() else 'NOT CLEAN: ' + mask(st.decode().strip())))


def finish(out, write, code):
    text = '\n'.join(out) + '\n'
    print(text, end='')
    if write:
        tmp = BANK + '.tmp'
        data = text.encode('utf-8')
        with open(tmp, 'wb') as f:
            f.write(data)
        os.replace(tmp, BANK)
        print('### BANKED: data/b783_fano_prints.txt, %d bytes, %d lines' % (len(data), text.count('\n')))
    return code


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['control']:
        sys.exit(control())
    if a and a[0] == 'run' and set(a[1:]) <= {'--write'}:
        sys.exit(run('--write' in a[1:]))
    print(__doc__)
    sys.exit(2)
