# -*- coding: utf-8 -*-
"""tools/b794_ctl.py -- b794, (R404)(6)(a), (2)(ag): EACH PAPER'S BUILDER CHECK BEFORE ITS GATE READ. b792's scratch ctl792.py (b790's ctl790.py,
b788's ctl788.py) carried under this act's name ((R404)(2)(u)) by scratch mk_gate794.py and committed before any run: the gated clone's
committed Lean map builder (build_lean_map.py) run in its `check` mode, which writes nothing, for one edition of this act, over (1) the clone
at HEAD as it stands (the positive control); (2) a scratch copy of the clone's papers with the edition, the papers' blob at HEAD, added under
its own name (the treatment: "over the gated clone with the edition added"); (2b) beside it, the same copy with the edition's earlier edition
taken out, the edition in its predecessor's place as an entry would stand (printed, not the ruled treatment); (3) the treatment's copy with A
Place to Stand v7.0 added (the control that the check fires, on the row b780's halt named, :1883 K3, and on no row of the edition). Every line
the builder prints opening REFUSED or NOTE is kept. Copies under the scratch folder named alone, each in a new folder (none removed); no
paper, clone or kernel edited; one bank written, data/b794_builder_check_<KEY>.txt, mode x. (R400)(2)(v): for a new entry, which has no
edition inside, run (2b) is VACUOUS and printed so. The papers' place read from the worklist's blob at the relay's HEAD, never printed.
Usage: python -X utf8 -I -u tools/b794_ctl.py <relay folder> <KEY> <scratch folder>"""
import hashlib, io, json, os, subprocess, sys, time
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
RELAY, KEY, SCR = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, os.path.join(RELAY, 'tools'))
sys.path.insert(0, os.path.join(RELAY, 'tools', 'standing'))
import b794_gate as GT   # the gate tool's ORDER, TITLES, EDITIONS, EARLIER (committed)
CLONE = 'D:/Leveled-Foundations-Safe'
KERN = 'D:/'
SP = SCR
if not os.path.isdir(SP) or os.path.abspath(SP).lower().startswith(os.path.abspath(RELAY).lower()):
    sys.exit('### THE COPIES GO UNDER A SCRATCH FOLDER OUTSIDE THE RELAY -- NOTHING RUN')
src = subprocess.run(['git', '-C', RELAY, 'show', 'HEAD:tools/b794_worklist.py'], capture_output=True).stdout.decode('utf-8')
pps = [eval(l.split('=', 1)[1].strip()) for l in src.split('\n') if l.startswith('PP =')]
if len(pps) != 1:
    sys.exit('### THE WORKLIST BLOB CARRIES %d PP LINES -- NOTHING RUN' % len(pps))
PP = pps[0]
if KEY not in GT.ORDER:
    sys.exit('### THE KEY %s IS NOT ONE OF %s -- NOTHING RUN' % (KEY, ', '.join(GT.ORDER)))
BANK = os.path.join(RELAY, 'data', 'b794_builder_check_%s.txt' % KEY)
STAMP = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())
if os.path.exists(BANK):
    sys.exit('### THE BANK STANDS -- NOTHING RUN')
eds = GT.papers_bank()
mine = [e for e in eds if e['edition'] == GT.EDITIONS[KEY]]
if len(mine) != 1:
    sys.exit('### THE EDITIONS BANK NAMES THE EDITION %d TIMES -- NOTHING RUN' % len(mine))
ED = mine[0]
TITLE = '%s %s' % (GT.TITLES[KEY].split(':')[0], os.path.basename(ED['edition']).rsplit('_v', 1)[1][:-3].replace('_', '.').join(['v', '']))


def git(repo, *a):
    return subprocess.run(['git', '-C', repo] + list(a), capture_output=True).stdout


def sha(b):
    return hashlib.sha256(b).hexdigest()


path = ED['edition']
name = os.path.basename(path)
earlier = GT.EARLIER.get(KEY)   # ### None for a companion ((2)(v))
ed = git(PP, 'show', 'HEAD:%s' % path)
v70 = git(PP, 'show', 'HEAD:day1/A_Place_to_Stand_v7_0.md')
pp8 = git(PP, 'rev-parse', '--short=8', 'HEAD').decode().strip()
cl8 = git(CLONE, 'rev-parse', '--short=8', 'HEAD').decode().strip()
clb = git(CLONE, 'rev-parse', '--abbrev-ref', 'HEAD').decode().strip()
clean = git(CLONE, 'status', '--porcelain', '--untracked-files=all') == b''
bsha = sha(open(os.path.join(CLONE, 'build_lean_map.py'), 'rb').read())
rsha = sha(open(os.path.join(RELAY, 'tools', 'b775_safe_leanmap.py'), 'rb').read())
if not sha(ed).startswith(ED['comp_sha'][:16]) or os.path.exists(os.path.join(CLONE, name)):
    sys.exit('### THE EDITION AT THE PAPERS` HEAD NOT AT THE EDITIONS BANK`S DIGEST, OR ITS NAME IN THE CLONE -- NOTHING RUN')
if (earlier is None) != (KEY in GT.COMPANIONS) or (earlier is not None and not os.path.exists(os.path.join(CLONE, earlier))):
    sys.exit('### ITS EARLIER EDITION %s NOT IN THE CLONE, OR A COMPANION WITH ONE -- NOTHING RUN' % earlier)
OUT = []


def p(s=''):
    OUT.append(s)
    print(s)


def run(tag, folder):
    r = subprocess.run([sys.executable, '-X', 'utf8', '-I', '-u', os.path.join(CLONE, 'build_lean_map.py'), 'check', '--papers', folder,
                        '--kernels', KERN], cwd=CLONE, capture_output=True)
    out = (r.stdout + r.stderr).decode('utf-8', 'replace').replace('\r', '').split('\n')
    ref = [l.strip() for l in out if l.startswith('  REFUSED')]
    note = [l.strip() for l in out if l.lstrip().startswith('NOTE')]
    ver = [l.strip() for l in out if l.startswith('### ### ')]
    p('  (%s) exit %d ; REFUSED LINES %d ; NOTE LINES %d' % (tag, r.returncode, len(ref), len(note)))
    for l in ref + note + ver:
        p('      ' + l)
    return r.returncode, ref, ver, note


def copy_with(tag, extra, drop=()):
    d = os.path.join(SP, 'ctl794_%s_%s_%s' % (KEY, STAMP, tag))
    os.makedirs(d)
    n = 0
    for f in sorted(os.listdir(CLONE)):
        if f.endswith('.md') and f not in drop:
            with open(os.path.join(CLONE, f), 'rb') as a, open(os.path.join(d, f), 'wb') as b:
                b.write(a.read())
            n += 1
    for nm, text in extra:
        with open(os.path.join(d, nm), 'wb') as fh:
            fh.write(text)
    return d, n


p('b794 -- (R404)(6)(a), (2)(ag): THE LEAN MAP BUILDER IN ITS CHECK MODE OVER THE GATED CLONE WITH %s (%s) ADDED, BEFORE ITS GATE READ, AS b788`S (6)(a) '
  'RAN IT (%s, tools/b794_ctl.py %s)' % (TITLE, KEY, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), KEY))
p()
p('### the clone`s committed build_lean_map.py in its check mode, which writes nothing; the copies of the clone`s papers under the scratch folder')
p('### alone; no paper, clone or kernel edited; the kernels read at their tags by the builder; every REFUSED and NOTE line kept.')
p()
p('## WHAT WAS RUN ON')
p('  the gated clone: HEAD %s on %s, clean %s ; its build_lean_map.py sha256 %s, the relay`s tools/b775_safe_leanmap.py %s, %s' % (
    cl8, clb, clean, bsha[:16], rsha[:16], 'EQUAL' if bsha == rsha else 'DIFFERS'))
p('  the papers` HEAD %s: %s %d bytes, sha256 %s (the editions bank`s %s: %s) ; its earlier edition in the clone %s ; '
  'day1/A_Place_to_Stand_v7_0.md sha256 %s' % (pp8, path, len(ed), sha(ed)[:16], ED['comp_sha'][:16],
                                                'EQUAL' if sha(ed).startswith(ED['comp_sha'][:16]) else 'DIFFERS', earlier or 'NONE, a new entry by (R400)(2)(v)', sha(v70)[:16]))
p()
p('## THE RUNS')
r1 = run('1 the clone at HEAD as it stands: THE POSITIVE CONTROL', CLONE)
d2, n2 = copy_with('2', [(name, ed)])
r2 = run('2 %s added as %s beside the %d files of the clone: THE TREATMENT OF (6)(a)' % (TITLE, name, n2), d2)
if earlier is not None:
    d2b, n2b = copy_with('2b', [(name, ed)], drop=(earlier,))
    r2b = run('2b beside it: %s in the place of %s, %d files (as an entry would stand; printed, not the ruled treatment)' % (name, earlier, n2b + 1), d2b)
else:
    p('  (2b) VACUOUS: no earlier edition inside ((R400)(2)(v)); the entry stands as run (2), an added file')
    r2b = (0, [], [], [])
d3, n3 = copy_with('3', [(name, ed), ('A_Place_to_Stand_v7_0.md', v70)], drop=('A_Place_to_Stand_v7_3.md', 'A_Place_to_Stand_v7_2.md'))
r3 = run('3 the treatment`s copy with A Place to Stand v7.0 added beside v7.4 (b790`s firing control): THE CONTROL THAT THE CHECK FIRES ON THE ROW AT :1883 AND ON NO ROW OF THE PAPER', d3)
c1 = r1[0] == 0 and not r1[1]
c3 = r3[0] != 0 and len(r3[1]) == 1 and ':1883 K3' in r3[1][0] and 'A_Place_to_Stand_v7_0.md' in r3[1][0]
held = r2[0] == 0 and not r2[1]
held2b = r2b[0] == 0 and not r2b[1]
p()
p('## THE READING')
p('  (1) %s ; (3) %s' % ('AS WANTED, REFUSED 0' if c1 else 'NOT AS WANTED', 'AS WANTED, REFUSED 1 AT :1883 K3, AS AT b780 TO b792' if c3 else 'NOT AS WANTED'))
if c1 and c3:
    p('  (2) %s' % ('THE BUILDER REFUSES NO ROW OF %s: THE GATE GOES ON ; (N2) HOLDS FOR IT' % TITLE if held else
                    'THE BUILDER REFUSES A ROW OF %s, PRINTED WHOLE ABOVE: THE EDITION DOES NOT GO TO THE AUTHOR AS AN ENTRY ; (N2) DOES NOT HOLD' % TITLE))
    p('  (2b) %s' % (('REFUSED 0 IN ITS PREDECESSOR`S PLACE' if earlier else 'VACUOUS, NO PREDECESSOR INSIDE') if held2b else 'REFUSED %d IN ITS PREDECESSOR`S PLACE, PRINTED WHOLE ABOVE' % len(r2b[1])))
    p('  NOTE LINES: (1) %d ; (2) %d ; (2b) %d ; (3) %d, each printed above' % (len(r1[3]), len(r2[3]), len(r2b[3]), len(r3[3])))
else:
    p('  (2) NOT READ: A CONTROL NOT AS WANTED')
p()
p('### ### **THE BUILDER IN ITS CHECK MODE FOR %s: THE POSITIVE CONTROL %s ; THE FIRING CONTROL %s ; THE EDITION %s ; IN ITS PREDECESSOR`S PLACE %s ; '
  'NOTE LINES %d ; NOTHING WRITTEN BUT THIS BANK.**' % (
      KEY, 'AS WANTED' if c1 else 'NOT AS WANTED', 'AS WANTED' if c3 else 'NOT AS WANTED',
      ('REFUSED 0, THE GATE GOES ON' if held else 'REFUSED %d' % len(r2[1])) if (c1 and c3) else 'NOT READ',
      (('REFUSED 0' if earlier else 'VACUOUS, A NEW ENTRY') if held2b else 'REFUSED %d' % len(r2b[1])), len(r2[3]) + len(r2b[3])))
with io.open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(OUT) + '\n')
print('written data/b794_builder_check_%s.txt' % KEY)
