# -*- coding: utf-8 -*-
"""b874_archive_statements.py -- (R484)(2)(jd), (3)(i): THE READ OF THE ARCHIVE'S FOUR STATEMENTS AT THE MIRROR THE PAPER PINS, this act's
own tool, written at b874 step zero with a planted control and committed before its run.

It reads a clone of the public mirror the paper pins (The Alpöge Archive Beside Weil's Criterion v1.24 :399: "The Alpöge archive's public
mirror at commit `3c2640f`, a mirror of the original release of 20 November 2026"), made without a sign-in (the credential helper off) in a
scratch folder outside every repository of the programme; the folder is given as the first argument and printed nowhere. Nothing of the
mirror is run: each file is read as a blob by git cat-file at a named commit. For each name of (3)(i) it banks the whole statement, from the
declaration's keyword to the end of its type and no proof (a theorem to its `:=`, the proof cut; a structure to its last field; a definition
whole, its body being what it states), with its file, its line and the file's sha256; first at the pin 3c2640f, then at the mirror's head on
the day of the act (read from the clone's own fetch of that day), saying for each name whether its statement is the same at the two. A name
not found is printed NOT FOUND with the search that looked for it. The licence: the name and opening line of the mirror's licence file, or
NOT FOUND with the search. The bank holds statements and no proof; no file of the mirror enters a repository.

THE PLANTED CONTROL, run before every read and printed: a planted file holding a theorem with a proof, a structure and a definition; the
extractor must give the theorem's statement without a line of its proof, the structure to its last field, the definition whole, and NOT
FOUND for a name the file does not hold. A control not as wanted writes nothing.

  python -X utf8 -u tools/b874_archive_statements.py <clone> dry      prints the reading, writes nothing
  python -X utf8 -u tools/b874_archive_statements.py <clone> write    writes data/b874_archive_statements.txt (mode x)
"""
import datetime as DT
import hashlib
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK = os.path.join(ROOT, 'data', 'b874_archive_statements.txt')
PIN = '3c2640f015af442db8e3c971161f893e4266f580'
PIN7 = '3c2640f'
DL = 'src/Development/AutomorphicArithmetic/DedekindLFunctions/'
# ### (R484)(3)(i): the four statements, the theorem for a family beside them, and the definitions that give the smoothed sum for the
# ### trivial character with the objects poleData's statement names (its g and its Z)
NAMES = [
    ('structure', 'PoleData', DL + 'LandauZeroFreeCriterion.lean', 'the four'),
    ('def', 'WindowHypU', DL + 'LandauZeroFreeCriterion.lean', 'the four'),
    ('theorem', 'landau_window', DL + 'LandauTheorems/landauWindow.lean', 'the four'),
    ('theorem', 'poleData_abstract', DL + 'LandauTheorems/poleData.lean', 'the four'),
    ('theorem', 'poleData', DL + 'LandauTheorems/poleData.lean', 'beside: the theorem for a family'),
    ('def', 'ramp', DL + 'CharFamily.lean', 'beside: the smoothed sum'),
    ('def', 'Gchi', DL + 'CharFamily.lean', 'beside: the smoothed sum, its branch at the trivial character'),
    ('def', 'G', DL + 'CharFamily.lean', 'beside: the smoothed sum for the trivial character'),
    ('def', 'Gm', DL + 'CharFamily.lean', 'beside: the smoothed sum of a family'),
    ('def', 'gm', DL + 'LandauZeroFreeCriterion.lean', 'beside: the g of poleData'),
    ('def', 'zeroSet', DL + 'LandauZeroFreeCriterion.lean', 'beside: the Z of poleData'),
]
NL = '\n'


def extract(text, kind, name):
    """(line, statement) or (None, search) -- the statement from its keyword to the end of its type, no proof."""
    L = text.split(NL)
    pat = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable )*' + kind + r'\s+' + re.escape(name) + r'(?=[\s:({\[]|$)')
    hits = [k for k, l in enumerate(L) if pat.match(l)]
    search = 'the pattern %r over the file`s %d lines' % (pat.pattern, len(L))
    if len(hits) != 1:
        return None, search + (' (hits %d)' % len(hits))
    a = hits[0]
    if kind == 'theorem':
        b = a
        while ':=' not in L[b]:
            b += 1
        out = L[a:b + 1]
        out[-1] = out[-1][:out[-1].index(':=')].rstrip()
    elif kind == 'structure':
        b = a + 1
        while b < len(L) and L[b].strip() and (L[b].startswith(' ') or L[b].startswith('\t')):
            b += 1
        out = L[a:b]
    else:
        b = a + 1
        while b < len(L) and L[b].strip() and (L[b].startswith(' ') or L[b].startswith('\t')):
            b += 1
        out = L[a:b]
    return a + 1, NL.join(out)


def control():
    planted = NL.join(['namespace X', '', 'structure S (a : Nat) : Prop where', '  f : a = a', '  g : 0 ≤ a', '',
                       'def D (n : Nat) : Nat :=', '  n + 1', '', 'theorem T {n : Nat} (h : 0 < n) :', '    0 < n + 1 := by',
                       '  exact Nat.succ_pos n', '', 'end X'])
    r = [extract(planted, 'theorem', 'T'), extract(planted, 'structure', 'S'), extract(planted, 'def', 'D'), extract(planted, 'theorem', 'U')]
    ok = (r[0] == (10, 'theorem T {n : Nat} (h : 0 < n) :\n    0 < n + 1') and 'exact' not in r[0][1]
          and r[1] == (3, 'structure S (a : Nat) : Prop where\n  f : a = a\n  g : 0 ≤ a')
          and r[2] == (7, 'def D (n : Nat) : Nat :=\n  n + 1') and r[3][0] is None)
    return ok


def blob(G, commit, path):
    p = subprocess.run(['git', '-c', 'credential.helper=', '-C', G, 'cat-file', 'blob', commit + ':' + path], capture_output=True)
    return p.stdout if p.returncode == 0 else None


def git(G, *a):
    return subprocess.run(['git', '-c', 'credential.helper=', '-C', G] + list(a), capture_output=True, text=True, encoding='utf-8',
                          errors='replace').stdout.strip()


def main(argv):
    if len(argv) != 2 or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    G, mode = argv
    ok = control()
    print('THE PLANTED CONTROL: a theorem cut at its `:=` with no line of its proof, a structure to its last field, a definition whole, '
          'NOT FOUND for a name absent: %s' % ('AS WANTED' if ok else 'NOT AS WANTED'))
    if not ok:
        sys.exit('### THE CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if git(G, 'cat-file', '-t', PIN) != 'commit':
        sys.exit('### THE PIN %s IS NOT A COMMIT OF THE CLONE -- NOTHING WRITTEN' % PIN7)
    head = git(G, 'rev-parse', 'refs/remotes/origin/HEAD') or git(G, 'rev-parse', 'HEAD')
    fetched = git(G, 'log', '-1', '--format=%cI', head)
    pin_date = git(G, 'log', '-1', '--format=%cI %s', PIN)
    nfiles = len(git(G, 'ls-tree', '-r', '--name-only', PIN).split(NL))
    now = DT.datetime.now(DT.timezone.utc).replace(microsecond=0).strftime('%Y-%m-%dT%H:%M:%SZ')
    out = ['b874 -- THE ARCHIVE`S STATEMENTS AT THE MIRROR THE PAPER PINS, (R484)(3)(i), by tools/b874_archive_statements.py, read %s' % now, '',
           '### THE MIRROR: the public mirror the paper pins (The Alpöge Archive Beside Weil`s Criterion v1.24 :399), a repository on GitHub named Riemann,',
           '### found by the platform`s public commit search for the hash 3c2640f (the one hit whose repository and date read as a mirror of the release of',
           '### 20 November 2026) and cloned without a sign-in and without blobs into a scratch folder outside every repository of the programme; its owner',
           '### and the folder printed nowhere. Each file read as a blob at a named commit; nothing of the mirror run; no proof printed.',
           '### THE PIN: %s, %s ; files in its tree %d' % (PIN, pin_date, nfiles),
           '### THE MIRROR`S HEAD ON THE DAY OF THE ACT (the clone`s fetch of %s): %s, committed %s ; %s' % (now[:10], head, fetched,
               'THE SAME COMMIT AS THE PIN' if head == PIN else 'A LATER COMMIT THAN THE PIN'), '']
    same_n = found_n = 0
    for kind, name, path, role in NAMES:
        bp = blob(G, PIN, path)
        if bp is None:
            out += ['## %s %s (%s): NOT FOUND AT THE PIN -- the file %s not in the pin`s tree' % (kind, name, role, path), '']
            continue
        ln, st = extract(bp.decode('utf-8'), kind, name)
        if ln is None:
            out += ['## %s %s (%s): NOT FOUND AT THE PIN -- %s in %s' % (kind, name, role, st, path), '']
            continue
        found_n += 1
        bh = blob(G, head, path)
        if bh is None:
            sh = 'NOT FOUND AT THE HEAD (the file not in its tree)'
        else:
            lh, sth = extract(bh.decode('utf-8'), kind, name)
            sh = ('THE SAME AT THE HEAD (its line :%d, the file`s sha256 %s)' % (lh, hashlib.sha256(bh).hexdigest()) if sth == st else
                  'DIFFERS AT THE HEAD (its line %s): %s' % (lh, sth))
            same_n += 1 if sth == st else 0
        out += ['## %s %s (%s): %s :%d ; the file`s sha256 at the pin %s ; %d lines' % (kind, name, role, path, ln, hashlib.sha256(bp).hexdigest(),
                bp.decode('utf-8').count(NL) + 1), st, '   -- %s' % sh, '']
    lic = [n for n in git(G, 'ls-tree', '-r', '--name-only', PIN).split(NL) if re.search(r'(?i)(^|/)(licen[cs]e|copying)[^/]*$', n)]
    if lic:
        for n in lic:
            t = (blob(G, PIN, n) or b'').decode('utf-8', 'replace').split(NL)
            out.append('## THE LICENCE: %s ; its opening line: %s' % (n, t[0] if t else ''))
    else:
        out.append('## THE LICENCE: NOT FOUND -- the pattern (?i)(^|/)(licen[cs]e|copying)[^/]*$ over the %d paths of the pin`s tree, root and every '
                   'folder, matched none; the pin`s root holds %s' % (nfiles, ', '.join(git(G, 'ls-tree', '--name-only', PIN).split(NL))))
    out.append('')
    out.append('### ### **THE NAMES %d ; FOUND AT THE PIN %d ; THE SAME AT THE HEAD %d ; THE HEAD %s ; THE LICENCE %s ; NO PROOF PRINTED, NO FILE OF THE MIRROR IN A REPOSITORY.**' % (
        len(NAMES), found_n, same_n, 'THE PIN' if head == PIN else head[:7], 'FOUND' if lic else 'NOT FOUND'))
    t = NL.join(out) + NL
    for bad in (G, G.replace('/', '\\'), os.path.expanduser('~'), os.path.basename(os.path.expanduser('~'))):
        if bad and bad in t:
            sys.exit('### A FOLDER OF THE HOST IN THE BANK -- NOTHING WRITTEN')
    print(t)
    if mode == 'write':
        with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(t)
        print('WRITTEN data/b874_archive_statements.txt')


if __name__ == '__main__':
    main(sys.argv[1:])
