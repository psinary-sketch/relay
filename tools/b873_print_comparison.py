# -*- coding: utf-8 -*-
"""tools/b873_print_comparison.py -- SET AT b873 FOR (R483)(5)(e), MENDED AT COMPONENT 4 BEFORE ITS FIRST RUN: the reference is b872's run
from source 53085742108 at 244b880b (data/b872_closing.txt :77, :87), the names in both to be its 2,983 each with the same list, the names
in this run alone the act's new names (the print list at push-b873-line and not at 244b880b), each with the three standard axioms or fewer,
none in b872's alone. (Step zero had set b871's run 53019243575 at 48e0b264 and its 2,925, which b872 compared against.) The text below is
as carried.
(R483)(5)(d):THE AXIOMS FILE OF THIS ACT'S RUN FROM SOURCE AT MAIN SET BESIDE THE AXIOMS FILE OF b832'S
RUN FROM SOURCE 50266615026 AT 4a5ce557, NAME BY NAME. Carried from tools/b832_print_comparison.py by (R483)(2)(ir); set at b873 component 3,
before its run: its reference, named RESTORED in b813's code and kept so, is b832's run (data/b832_closing.txt :13); (5)(d) wants the names
in both 2,864, each with the same list, the names in this run alone the three of print_targets.txt :358, :359 and :2192 (THREE below, read
from the file at main), and none in b832's alone. The lines below that name b825 are b832's as carried. Reads two artifacts as text:
  the reference: run 50266615026 (b832's run from source at 4a5ce557, the restore off), under the data volume's folder of b832's runs;
  (b832's text: the reference run 49986107085 (b825's run from source at ec8ac850, the restore off, 2744 entries));
  the run from source: the run named at the call, under the folder of b873's runs. A name of this act's run that the reference lacks is
  printed as absent from the reference: the build's new names are read there, each to print the standard three or fewer; a name of
  b825's run printing another list here is a difference ((4)(iv), (vi)).
THE READ OF AN ENTRY: a head line opens with the name in single quotes, then "depends on axioms: [" or "does not depend on any axioms";
Lean wraps a long list over the head line and the lines after it, each continuation opening with a space, until the line that closes the
bracket; an entry is read WHOLE, head and continuations joined (data/b809_misses.txt (1)). A line that is neither a head nor a continuation,
and any line carrying "error", is an error line of its file.
THE COMPARISON: the names in each, to be the same names; for each name the list of axioms each prints, to be the same list; the error lines
in each. One line for the count and one for each name that differs; the two entries printed whole where they differ.
THE CONTROLS, synthetic ((5)): a name absent from one file; a name whose list differs; a wrapped entry read whole (equal to its one-line form,
and a wrapped entry differing only in its continuation caught); an error line counted; two equal files read AGREE. And PLANTED on the
restored file itself: the file beside itself AGREE; a copy with one name removed and one wrapped entry's last axiom removed, both caught.
  python -X utf8 -I -u tools/b873_print_comparison.py control
  python -X utf8 -I -u tools/b873_print_comparison.py compare <run> dry|write      write: data/b873_print_comparison.txt, once (mode x)
Refuses where this file differs from its blob at the relay's HEAD (committed before its run).
"""
import hashlib
import io
import os
import re
import subprocess
import sys
import time

NL = '\n'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SELF = 'tools/b873_print_comparison.py'
BANK = 'data/b873_print_comparison.txt'
RESTORED = 53085742108   # ### MENDED AT b873 component 4, (R483)(5)(e): b872's run from source at 244b880b (data/b872_closing.txt :77), the reference; the carried label "restored" kept
RESTORED_DIR = 'D:/b872-runs'   # ### b872's run folder
SOURCE_DIR = 'D:/b873-runs'
N3_NAMES = 2983   # ### (R483)(5)(e): the names in both are to be the 2,983 of b872's run, each with the same list
STANDARD = ('propext', 'Classical.choice', 'Quot.sound')
MAIN_AT, TIP_REF = '244b880b', 'push-b873-line'   # ### the act's new names: the lines of print_targets.txt at the branch's head and not at main (244b880b, v0.66)


def three_names():
    """(R483)(5)(e): the act's new names, the lines of print_targets.txt at the act's branch and not at main, read at the call (the carried name kept)."""
    def lines(ref):
        r = subprocess.run(['git', '-C', 'D:/SIDE-explicit-formula', 'show', '%s:print_targets.txt' % ref], capture_output=True)
        return [x.strip() for x in r.stdout.decode('utf-8', 'replace').replace('\r', '').split(NL) if x.strip()]
    base = set(lines(MAIN_AT))
    return [x for x in lines(TIP_REF) if x not in base]
HEAD = re.compile(r"^'(.+?)' (depends on axioms: \[(.*)|does not depend on any axioms)\s*$")


def _git(*a):
    return subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True)


def committed():
    here = open(os.path.join(ROOT, *SELF.split('/')), 'rb').read()
    r = _git('show', 'HEAD:' + SELF)
    if r.returncode != 0 or r.stdout.replace(b'\r', b'') != here.replace(b'\r', b''):
        sys.exit('### %s DIFFERS FROM ITS BLOB AT THE RELAY`S HEAD, OR IS NOT COMMITTED -- NOTHING RUN' % SELF)
    return _git('rev-parse', '--short=8', 'HEAD').stdout.decode().strip(), hashlib.sha256(here).hexdigest()


def parse(text):
    """(entries {name: (tuple of axioms, the entry's lines whole)}, errors [lines], repeated [names], wrapped count). Pure."""
    L = text.replace('\r', '').split(NL)
    entries, errors, repeated, wrapped = {}, [], [], 0
    i = 0
    while i < len(L):
        l = L[i]
        if not l.strip():
            i += 1
            continue
        m = HEAD.match(l)
        if not m:
            errors.append(l)
            i += 1
            continue
        name, lines = m.group(1), [l]
        if m.group(2).startswith('does not depend'):
            ax = ()
        else:
            body = m.group(3)
            while not body.rstrip().endswith(']') and i + 1 < len(L) and L[i + 1].startswith(' '):
                i += 1
                lines.append(L[i])
                body += ' ' + L[i].strip()
            if len(lines) > 1:
                wrapped += 1
            if not body.rstrip().endswith(']'):
                errors.append('AN ENTRY NOT CLOSED: ' + ' | '.join(lines))
            ax = tuple(x.strip() for x in body.rstrip().rstrip(']').split(',') if x.strip())
        if name in entries:
            repeated.append(name)
        entries[name] = (ax, lines)
        i += 1
    errors += [l for l in L if 'error' in l.lower() and l not in errors and not HEAD.match(l)]
    return entries, errors, repeated, wrapped


def compare(text_a, text_b):
    """the comparison of two axioms files. Pure."""
    a, ea, ra, wa = parse(text_a)
    b, eb, rb, wb = parse(text_b)
    only_a = [n for n in a if n not in b]
    only_b = [n for n in b if n not in a]
    differ = [n for n in a if n in b and a[n][0] != b[n][0]]
    return dict(a=a, b=b, only_a=only_a, only_b=only_b, differ=differ, errors_a=ea, errors_b=eb, repeated_a=ra, repeated_b=rb,
                wrapped_a=wa, wrapped_b=wb, agree=not (only_a or only_b or differ or ea or eb or ra or rb))


def controls(restored_text=None):
    out = []

    def put(name, ok, det):
        out.append((name, bool(ok), det))
    one = "'A.x' depends on axioms: [propext, Classical.choice, Quot.sound]" + NL + "'A.y' does not depend on any axioms" + NL
    c = compare(one, one)
    put('two equal files read AGREE', c['agree'] and len(c['a']) == 2, (len(c['a']), c['agree']))
    c = compare(one, "'A.x' depends on axioms: [propext, Classical.choice, Quot.sound]" + NL)
    put('a name absent from one file caught', not c['agree'] and c['only_a'] == ['A.y'] and not c['only_b'], c['only_a'])
    c = compare(one, "'A.x' depends on axioms: [propext, Quot.sound]" + NL + "'A.y' does not depend on any axioms" + NL)
    put('a name whose list differs caught', not c['agree'] and c['differ'] == ['A.x'], c['differ'])
    wr = "'A.x' depends on axioms: [propext," + NL + " Classical.choice," + NL + " Quot.sound]" + NL + "'A.y' does not depend on any axioms" + NL
    c = compare(one, wr)
    put('a wrapped entry read whole, equal to its one-line form', c['agree'] and c['wrapped_b'] == 1 and c['b']['A.x'][0] == ('propext', 'Classical.choice', 'Quot.sound'),
        (c['wrapped_b'], c['b']['A.x'][0]))
    wr2 = "'A.x' depends on axioms: [propext," + NL + " Classical.choice," + NL + " sorryAx]" + NL + "'A.y' does not depend on any axioms" + NL
    c = compare(one, wr2)
    put('a wrapped entry differing only in a continuation line caught (a head-line reader reads both as [propext,)', not c['agree'] and c['differ'] == ['A.x'], c['differ'])
    c = compare(one, one + "error: unknown constant 'A.z'" + NL)
    put('an error line counted, the files not read AGREE', not c['agree'] and len(c['errors_b']) == 1, c['errors_b'])
    c = compare(one, one + "'A.x' depends on axioms: [propext]" + NL)
    put('a name printed twice caught', not c['agree'] and c['repeated_b'] == ['A.x'], c['repeated_b'])
    if restored_text is not None:
        c = compare(restored_text, restored_text)
        put('PLANTED: the restored file beside itself AGREE, every entry read', c['agree'] and len(c['a']) > 0, (len(c['a']), c['wrapped_a']))
        L = restored_text.replace('\r', '').split(NL)
        first = next(i for i, l in enumerate(L) if HEAD.match(l) and l.rstrip().endswith(']'))
        wrap = next(i for i, l in enumerate(L) if HEAD.match(l) and l.rstrip().endswith(',') and i + 1 < len(L) and L[i + 1].startswith(' '))
        j = wrap
        while not L[j].rstrip().endswith(']'):
            j += 1
        gone = HEAD.match(L[first]).group(1)
        wname = HEAD.match(L[wrap]).group(1)
        P = list(L)
        P[j - 1] = P[j - 1].rstrip().rstrip(',') + ']'
        del P[j]
        del P[first]
        c = compare(restored_text, NL.join(P))
        put('PLANTED: the restored file with one name removed and one wrapped entry`s last axiom removed: both caught, nothing else',
            c['only_a'] == [gone] and c['differ'] == [wname] and not c['only_b'], (c['only_a'], c['differ'], c['only_b']))
    return out


def art(d, run):
    return os.path.join(d, 'ef-%s' % run, 'build-module-%s' % run)


def read(p):
    return io.open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else None


def main(a):
    commit, sha = committed()
    rp = os.path.join(art(RESTORED_DIR, RESTORED), 'axioms.txt')
    rt = read(rp)
    if rt is None:
        sys.exit('### THE RESTORED RUN`S AXIOMS FILE NOT FOUND -- NOTHING RUN')
    ctl = controls(rt)
    for nm, ok, det in ctl:
        print('  %s %s -- %s' % ('AS WANTED' if ok else 'NOT AS WANTED', nm, str(det)[:160]))
    good = sum(1 for _n, ok, _d in ctl if ok)
    print('### CONTROLS %d OF %d AS WANTED' % (good, len(ctl)))
    if a == ['control']:
        sys.exit(0 if good == len(ctl) else 1)
    if len(a) != 3 or a[0] != 'compare' or a[2] not in ('dry', 'write'):
        sys.exit(__doc__)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    run = int(a[1])
    sd = art(SOURCE_DIR, run)
    st = read(os.path.join(sd, 'axioms.txt'))
    if st is None:
        sys.exit('### THE RUN FROM SOURCE`S AXIOMS FILE NOT FOUND (download the run first) -- NOTHING WRITTEN')
    mem = read(os.path.join(sd, 'mem.log')) or ''
    ref = (read(os.path.join(sd, 'ref.txt')) or '').split()
    rref = (read(os.path.join(art(RESTORED_DIR, RESTORED), 'ref.txt')) or '').split()
    c = compare(rt, st)
    h = lambda t: hashlib.sha256(t.replace('\r', '').encode('utf-8')).hexdigest()   # noqa: E731
    L = ['b873 -- THE COMPARISON OF THE TWO PRINTS, (R483)(5)(e): THE AXIOMS FILE OF RUN %d (FROM SOURCE AT THE COMMIT TO BE TAGGED) BESIDE THAT OF RUN %d (b872`S RUN FROM SOURCE AT 244b880b), NAME BY NAME (%s)' % (
        run, RESTORED, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '### by tools/b873_print_comparison.py, sha256 %s, committed at relay %s before its run; both artifacts read as text from the data volume`s' % (sha[:16], commit),
         '### run folders of b872 and b873, nothing of them run; an entry Lean wraps read whole (data/b809_misses.txt (1)); "restored run" below names', '### b872`s run, the reference (the carried label)', '',
         '## THE TWO FILES',
         '  restored run %d: built %s at %s ; lines %d ; sha256 %s ; entries %d, of them wrapped %d, with no axiom %d ; error lines %d ; names printed twice %d' % (
             RESTORED, (rref or ['-'])[0][:8], (rref or ['-', '-'])[-1], len(rt.replace('\r', '').rstrip(NL).split(NL)), h(rt)[:16], len(c['a']), c['wrapped_a'],
             sum(1 for v in c['a'].values() if not v[0]), len(c['errors_a']), len(c['repeated_a'])),
         '  run from source %d: built %s at %s ; lines %d ; sha256 %s ; entries %d, of them wrapped %d, with no axiom %d ; error lines %d ; names printed twice %d' % (
             run, (ref or ['-'])[0][:8], (ref or ['-', '-'])[-1], len(st.replace('\r', '').rstrip(NL).split(NL)), h(st)[:16], len(c['b']), c['wrapped_b'],
             sum(1 for v in c['b'].values() if not v[0]), len(c['errors_b']), len(c['repeated_b'])),
         '  the run from source`s memory log: %s' % ' | '.join(l for l in mem.replace('\r', '').split(NL) if l.startswith(('COMPLETED UNDER THE HOLD', 'END STOPPED', 'LOW')))[:400],
         '  the files EQUAL BYTE FOR BYTE (carriage returns aside): %s' % (h(rt) == h(st)),
         '  (N3)`s figure: %d names ; the restored file`s entries read: %d ; the two %s' % (N3_NAMES, len(c['a']), 'EQUAL' if N3_NAMES == len(c['a']) else 'DIFFER (the count read governs; the navigator`s figure printed beside it)'),
         '', '## THE COUNT',
         '  names in both %d ; only in the restored run %d ; only in the run from source %d ; in both with a different list %d ; error lines %d and %d' % (
             len([n for n in c['a'] if n in c['b']]), len(c['only_a']), len(c['only_b']), len(c['differ']), len(c['errors_a']), len(c['errors_b'])), '',
         '## EACH NAME THAT DIFFERS (%d)' % (len(c['only_a']) + len(c['only_b']) + len(c['differ']))]
    for n in c['only_a']:
        L += ['  ONLY IN THE RESTORED RUN: %s' % n] + ['    restored: ' + x for x in c['a'][n][1]]
    for n in c['only_b']:
        L += ['  ONLY IN THE RUN FROM SOURCE: %s' % n] + ['    from source: ' + x for x in c['b'][n][1]]
    for n in c['differ']:
        L += ['  THE LIST DIFFERS: %s' % n] + ['    restored: ' + x for x in c['a'][n][1]] + ['    from source: ' + x for x in c['b'][n][1]]
    if not (c['only_a'] or c['only_b'] or c['differ']):
        L += ['  none']
    L += ['', '## THE ERROR LINES']
    L += ['  restored: ' + x for x in c['errors_a']] + ['  from source: ' + x for x in c['errors_b']] or []
    if not (c['errors_a'] or c['errors_b']):
        L += ['  none in either file']
    three = three_names()
    both = [n for n in c['a'] if n in c['b']]
    W = [('the names in both the 2,983 of b872`s run, each with the same list', len(both) == N3_NAMES and not c['differ'], 'in both %d, differing lists %d' % (len(both), len(c['differ']))),
         ('the names in this run alone the act`s new names (%d, the print list at the branch and not at main)' % len(three), bool(three) and sorted(c['only_b']) == sorted(three), '%d: %s' % (len(c['only_b']), ', '.join(c['only_b']))),
         ('each new name printed with the three standard axioms or fewer', all(n in c['b'] and set(c['b'][n][0]) <= set(STANDARD) for n in three),
          ' ; '.join('%s [%s]' % (n.rsplit('.', 1)[-1], ', '.join(c['b'][n][0]) if n in c['b'] else 'ABSENT') for n in three)),
         ('no name in b872`s run alone', not c['only_a'], len(c['only_a'])),
         ('no error line in this run`s file', not c['errors_b'], len(c['errors_b']))]
    L += ['', '## AGAINST (R483)(5)(e) (the act`s new names read from the print list: %d)' % len(three)]
    L += ['  %s %s -- %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w, v) for w, ok, v in W]
    L += ['', '## THE CONTROLS']
    L += ['  %s %s -- %s' % ('AS WANTED' if ok else 'NOT AS WANTED', nm, str(det)[:200]) for nm, ok, det in ctl]
    L += ['', '### ### **THE TWO PRINTS: names %d (b872`s run) and %d (this run), in both %d, differing %d ; (5)(e) %s ; CONTROLS %d OF %d AS WANTED.**' % (
        len(c['a']), len(c['b']), len(both), len(c['only_a']) + len(c['only_b']) + len(c['differ']),
        ('AS WANTED: 2,983 THE SAME AND THE %d NEW' % len(three)) if all(ok for _w, ok, _v in W) else 'NOT AS WANTED', good, len(ctl))]
    t = NL.join(L) + NL
    print(t)
    if a[2] == 'write':
        with io.open(os.path.join(ROOT, *BANK.split('/')), 'x', encoding='utf-8', newline='\n') as f:
            f.write(t)
        print('WROTE', BANK)
    else:
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main(sys.argv[1:])
