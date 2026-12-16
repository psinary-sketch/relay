"""b818, ruling (R428)(5)(c): SIDE-meta at v0.3 (6bb7b23b) built at the seat with its pin's toolchain, as (R403)(6)(b) had SIDE-compression
built at b793 (tools/b793_compression.py, carried here under b818's name: its kernel, tag, modules, run folder, check file and bank set from
(R428)(5)(c)'s words), and the one cited name, SIDEMeta.SIDESystem, a structure, printed from the relay's check file
(tools/b818_meta_check.lean). The kernel takes no commit and no checkout: its main stands past the tag (README.md alone differs), so the
files of the tag are read from git's blobs at 6bb7b23b into the run folder's source tree, outside every tracked tree, and built there; the
kernel's tree is read clean before and after. The kernel holds no Mathlib and no workflow ((5)(c)).

usage:
  python -X utf8 -u tools/b818_meta.py control         the reader's cases (b783_fano's) on planted lines; nothing run or written
  python -X utf8 -u tools/b818_meta.py run             the reads, the build and the check, the bank's lines printed; nothing banked
  python -X utf8 -u tools/b818_meta.py run --write     the same, banked at data/b818_meta_prints.txt
The bank names no folder of the host: the kernel, the run folder and the relay are printed by name.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
if T not in sys.path:
    sys.path.insert(0, T)
import b783_fano as F   # noqa: E402  (its pure reader read_prints and its control's cases)

ACT = 'b818'
KERNEL = 'D:/SIDE-meta'
TAG, WANT = 'v0.3', '6bb7b23b'   # ### (R428)(5)(c); the full commit read from the tag at the run and set beside this
TOOLCHAIN = 'leanprover/lean4:v4.29.0-rc8'
VERSION_NEEDLE = 'version 4.29.0-rc8'
MODULES = ['SIDEMeta/Meta/SIDESystem.lean', 'SIDEMeta/Meta/MechanismClasses.lean', 'SIDEMeta/Meta/Kappa.lean', 'SIDEMeta.lean']   # ### import order at the tag
RUN = 'D:/b818-runs/meta'
SRC, OUT = RUN + '/src', RUN + '/out'
RELAY = os.path.dirname(T).replace('\\', '/')
CHECK = RELAY + '/tools/b818_meta_check.lean'
BANK = RELAY + '/data/b818_meta_prints.txt'
NAMES = [('SIDEMeta.SIDESystem', 'SIDEMeta/Meta/SIDESystem.lean', 'SIDESystem')]
STD = {'propext', 'Classical.choice', 'Quot.sound'}


def mask(s):
    for a, b in ((SRC, 'the run folder`s source tree'), (OUT, 'the run folder'), (RUN, 'the run folder'), (KERNEL, 'SIDE-meta'), (RELAY, 'the relay')):
        for form in (a, a.replace('/', '\\'), a.lower(), a.replace('/', '\\').lower()):
            s = s.replace(form, b)
    return s


def git(*args):
    r = subprocess.run(['git', '-C', KERNEL] + list(args), capture_output=True)
    return r.returncode, r.stdout


def run(write):
    out = []
    P = out.append
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    P('%s -- SIDE-meta AT %s BUILT AT THE SEAT AND ITS CITED NAME PRINTED, (R428)(5)(c) (%s)' % (ACT, TAG, stamp[:10]))
    P('')
    P('### by tools/b818_meta.py run --write at %s: the files of the tag read from git`s blobs at %s into the run folder`s' % (stamp, WANT[:8]))
    P('### source tree, outside every tracked tree; each module built in import order with the toolchain the pin names to an olean in the')
    P('### run folder; the axioms printed from tools/b818_meta_check.lean with the search path that folder. No commit, no checkout.')
    P('')
    halt = []
    rc, peel = git('rev-parse', '%s^{commit}' % TAG)
    peel = peel.decode().strip()
    P('  THE TAG: %s peeled %s ; WANTED %s ; %s' % (TAG, peel[:8], WANT[:8], 'EQUAL' if peel.startswith(WANT) else 'NOT EQUAL'))
    if not peel.startswith(WANT):
        halt.append('TAG')
    rc, head = git('rev-parse', 'HEAD')
    rc, diff = git('diff', '--name-only', peel, 'HEAD')
    P('  THE KERNEL`S HEAD: %s ; the files that differ from the tag: %s' % (head.decode().strip()[:8], ', '.join(diff.decode().split()) or 'NONE'))
    rc, st = git('status', '--porcelain')
    P('  THE TREE BEFORE: %s' % ('CLEAN' if not st.strip() else 'NOT CLEAN: ' + mask(st.decode().strip())))
    rc, tc = git('show', '%s:lean-toolchain' % peel)
    tc = tc.decode().strip()
    P('  THE TOOLCHAIN PIN: %s ; %s' % (tc, 'AS READ (its pin, installed at the seat)' if tc == TOOLCHAIN else 'ANOTHER THAN READ'))
    if tc != TOOLCHAIN:
        halt.append('PIN')
    if os.path.isdir(RUN):
        shutil.rmtree(RUN)
    os.makedirs(OUT + '/SIDEMeta/Meta')
    os.makedirs(SRC + '/SIDEMeta/Meta')
    texts = {}
    for f in MODULES + ['lean-toolchain']:
        rc, blob = git('show', '%s:%s' % (peel, f))
        if rc != 0:
            halt.append('BLOB ' + f)
            continue
        with open(SRC + '/' + f, 'wb') as fh:
            fh.write(blob)
        texts[f] = blob
        if f.endswith('.lean'):
            imps = [l for l in blob.decode('utf-8').split('\n') if l.startswith('import ')]
            P('  THE FILE: %s at %s, %d bytes, %d lines, sha256 %s ; imports %s' % (
                f, peel[:8], len(blob), blob.count(b'\n'), hashlib.sha256(blob).hexdigest()[:16], ', '.join(imps) or 'none'))
    v = subprocess.run(['lean', '--version'], cwd=SRC, capture_output=True, text=True, encoding='utf-8')
    vline = (v.stdout or v.stderr).strip().split('\n')[0]
    P('  THE LEAN THE PIN RESOLVES: %s ; %s' % (vline, 'AS PINNED' if VERSION_NEEDLE in vline else 'NOT AS PINNED'))
    if VERSION_NEEDLE not in vline:
        halt.append('VERSION')
    if halt:
        P('### HALTED BEFORE THE BUILD: %s. Nothing built, nothing printed.' % ', '.join(halt))
        return finish(out, write, 2)
    env = dict(os.environ)
    env['LEAN_PATH'] = OUT
    built = True
    for f in MODULES:
        ol = OUT + '/' + f[:-len('.lean')] + '.olean'
        t0 = time.time()
        b = subprocess.run(['lean', f, '-o', ol], cwd=SRC, capture_output=True, text=True, encoding='utf-8', env=env)
        bl = [mask(l) for l in (b.stdout + b.stderr).split('\n') if l.strip()]
        P('  THE BUILD: lean %s -o <the run folder>/%s ; exit %d ; %.1f s ; output lines %d ; the olean %s' % (
            f, ol[len(OUT) + 1:], b.returncode, time.time() - t0, len(bl), ('%d bytes' % os.path.getsize(ol)) if os.path.exists(ol) else 'ABSENT'))
        for l in bl[:12]:
            P('    | %s' % l)
        if b.returncode != 0 or not os.path.exists(ol):
            err = [l for l in bl if 'error' in l]
            P('  THE ERROR`S OPENING LINE: %s' % (err[0] if err else (bl[0] if bl else 'none printed')))
            built = False
            break
    if not built:
        P('### VERDICT: NOT BUILT. No print; the row keeps its present sentence ((R428)(5)(f)).')
        tree_after(P)
        return finish(out, write, 1)
    t1 = time.time()
    c = subprocess.run(['lean', CHECK], cwd=SRC, capture_output=True, text=True, encoding='utf-8', env=env)
    cl = [mask(l) for l in (c.stdout + c.stderr).split('\n') if l.strip()]
    P('  THE CHECK: lean tools/b818_meta_check.lean, the search path the run folder ; exit %d ; %.1f s ; output lines %d' % (
        c.returncode, time.time() - t1, len(cl)))
    for l in cl:
        P('    | %s' % l)
    prof, errs = F.read_prints(cl, [n for n, _, _ in NAMES])
    P('  THE CITED NAME, in (P)`s form:')
    printed = within = 0
    for n, f, short in NAMES:
        lines = texts[f].decode('utf-8').split('\n')
        at = [i + 1 for i, l in enumerate(lines) if re.match(r'^\s*(theorem|lemma|def|structure)\s+%s\b' % re.escape(short), l)]
        p = prof[n]
        printed += p is not None
        within += p is not None and set(p) <= STD
        P('    %s: axioms %s, SIDE-meta at %s, built at the seat; read at %s :%s' % (n, F.profile_text(p), peel[:8], f, at[0] if at else 'NOT FOUND'))
    P('### VERDICT: BUILT, EXIT 0 ; PRINTED %d OF %d ; WITHIN THE THREE STANDARD AXIOMS %d OF %d ; ERROR OR sorryAx LINES %d ; THE CHECK EXIT %d' % (
        printed, len(NAMES), within, len(NAMES), len(errs), c.returncode))
    tree_after(P)
    return finish(out, write, 0 if printed == len(NAMES) and not errs and c.returncode == 0 else 1)


def tree_after(P):
    rc, st = git('status', '--porcelain')
    P('  THE TREE AFTER: %s ; no commit, no checkout, no file written in it' % ('CLEAN' if not st.strip() else 'NOT CLEAN: ' + mask(st.decode().strip())))


def finish(out, write, code):
    text = '\n'.join(out) + '\n'
    print(text, end='')
    if write:
        with open(BANK, 'xb') as f:
            f.write(text.encode('utf-8'))
        print('written data/b818_meta_prints.txt')
    return code


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['control']:
        sys.exit(F.control())
    if a in (['run'], ['run', '--write']):
        sys.exit(run('--write' in a))
    print(__doc__)
    sys.exit(2)
