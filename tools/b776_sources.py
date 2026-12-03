# -*- coding: utf-8 -*-
"""tools/b776_sources.py -- b776, (R386)(3) and (5): the source files of part 4's block [SRC] (data/b776_sources_frame.txt :8-:63)
found by size and digest at the place the author's fetches land, each row printed FOUND or NOT ENTERED.

Usage:
  python -X utf8 -u tools/b776_sources.py find    step zero ((3)): reads the [SRC] rows; for each file a row names (its size in bytes and
                                                   the opening of its sha256) and for Watkins 2004 by b755's T8 digest ((5)(b);
                                                   data/b755_literature.txt :222-:223), walks the account's downloads folder once (every
                                                   depth), reads the sha256 of each file of an asked size, and prints each file FOUND
                                                   (one distinct digest opening as given) or NOT ENTERED with its reason; each row whose
                                                   source is a relay bank read at HEAD by its path and lines. Writes
                                                   data/b776_sources_find.txt, refused where that bank stands.
  python -X utf8 -u tools/b776_sources.py find2   THE SECOND FORM, by the author's word of 2026-12-03 on question 1 (data/b776_author_words_preseal.txt
                                                   :7-:9, data/b776_put_1.json): the two files the first form read NOT ENTERED (data/b776_sources_find.txt
                                                   :18-:19; Watkins 2004 by T8's digest and Davenport and Heilbronn 1936's opening page) asked alone,
                                                   each still NOT ENTERED in the first bank or nothing is asked; the same place, the same controls; the
                                                   walk by os.scandir, each size read from the folder's listing. Writes data/b776_sources_find_2.txt,
                                                   refused where that bank stands.
  python -X utf8 -u tools/b776_sources.py bank    Component 1 ((5)(a)): NOT WRITTEN AT STEP ZERO -- refuses.

Controls (each run, before any verdict is trusted): the delivery's four parts asked by their sizes and digests (part 1 21787 bytes,
ac40efa91ddb6e34; part 2 53502, f6b0302aa9103b14; part 3 68334, 684c82a2eb135d05; part 4 19431, 8ccfc70bfba80bf7), found at the same
place at 12:23Z by the seat, each wanted FOUND (the positive control: the walk reaches the place); and one planted ask, part 1's size with
the digest opening 00000000, wanted NOT ENTERED (the matcher refuses a digest that does not open as given). A control otherwise than
wanted: every verdict of the run VOID, the bank not written.

NEVER a folder name, a file name or a path is printed or written: a candidate is named by its depth below the folder, its modification
time (UTC) and its full sha256. Nothing is copied, moved or changed at the folder. No network read."""
import hashlib
import io
import os
import re
import subprocess
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
PART4 = os.path.join(D, 'b776_sources_frame.txt')
BANK = os.path.join(D, 'b776_sources_find.txt')
WATKINS = (402959, '151e34cce1b29777a463e2980ad06c2a5cb8c865b5940ef77d58538d254cb8c1')   # data/b755_literature.txt :222-:223, T8 (F10)
PARTS = (('part 1', 21787, 'ac40efa91ddb6e34'), ('part 2', 53502, 'f6b0302aa9103b14'), ('part 3', 68334, '684c82a2eb135d05'),
         ('part 4', 19431, '8ccfc70bfba80bf7'))
PLANT = ('planted', 21787, '00000000')
FILE_RX = re.compile(r'(\d+) bytes, ([0-9a-f]{8})\b')
BANK_RX = re.compile(r'relay (data/[A-Za-z0-9_.]+)((?:\s*(?::\d+(?:-:\d+)?|T\d+|S\d+|,)\s*)*)')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def root_folder():
    """the account's downloads folder: its known-folder entry, else the profile's default; returned with how it was resolved."""
    try:
        import winreg
        for sub in (r'Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders',
                    r'Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders'):
            try:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, sub) as k:
                    v, _ = winreg.QueryValueEx(k, '{374DE290-123F-4565-9164-39C4925E467B}')
                v = os.path.expandvars(v)
                if os.path.isdir(v):
                    return v, 'the account`s known-folder entry for downloads (%s)' % sub.rsplit('\\', 1)[1]
            except OSError:
                continue
    except ImportError:
        pass
    d = os.path.join(os.path.expanduser('~'), 'Downloads')
    if os.path.isdir(d):
        return d, 'the profile`s default downloads folder'
    return None, None


def rows():
    """the [SRC] rows of part 4: (label, text, line), each a row of two spaces, SRC-n and its text."""
    L = io.open(PART4, encoding='utf-8').read().replace('\r', '').split('\n')
    out = []
    for i, l in enumerate(L, 1):
        m = re.match(r'^  (SRC-\d+)\s+(.*)$', l)
        if m:
            out.append((m.group(1), m.group(2), i))
    return out


def git_lines(path):
    """the line count of a relay file at HEAD, or None where HEAD does not hold it."""
    r = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:%s' % path], capture_output=True)
    if r.returncode:
        return None
    return r.stdout.replace(b'\r', b'').count(b'\n')


def find():
    if os.path.exists(BANK):
        sys.exit('### %s STANDS -- NOTHING WRITTEN (refused where the bank stands)' % os.path.relpath(BANK, ROOT).replace(os.sep, '/'))
    t0 = time.time()
    R = rows()
    nums = [int(l[4:]) for l, _t, _i in R]
    if nums != list(range(1, 51)):
        sys.exit('### PART 4`S [SRC] ROWS ARE NOT SRC-1 TO SRC-50 IN ORDER (%s) -- NOTHING WRITTEN' % nums)
    asks = []   # (label, k, size, opening)
    banks = []  # (label, path, cites)
    nofile = []
    for lab, txt, i in R:
        fs = FILE_RX.findall(txt)
        for k, (z, w) in enumerate(fs, 1):
            asks.append((lab, k, int(z), w))
        if lab == 'SRC-7':
            asks.append((lab, 1, WATKINS[0], WATKINS[1]))
        if not fs:
            bs = BANK_RX.findall(txt)
            for path, cites in bs:
                banks.append((lab, path, cites.strip(' ,')))
            if not bs:
                nofile.append((lab, txt))
    ctl = [(n, 0, z, w) for n, z, w in PARTS] + [(PLANT[0], 0, PLANT[1], PLANT[2])]
    root, how = root_folder()
    if root is None:
        sys.exit('### THE DOWNLOADS FOLDER IS NOT FOUND (neither the known-folder entry nor the profile default) -- NOTHING WRITTEN')
    sizes = set(z for _l, _k, z, _w in asks + ctl)
    bysize, nfiles = {}, 0
    for d, dirs, files in os.walk(root, onerror=lambda e: None):
        for f in files:
            p = os.path.join(d, f)
            nfiles += 1
            try:
                z = os.path.getsize(p)
            except OSError:
                continue
            if z in sizes:
                bysize.setdefault(z, []).append(p)
    digests = {}

    def verdict(z, w):
        cands = []
        for p in bysize.get(z, []):
            try:
                h = digests.get(p) or digests.setdefault(p, sha(p))
            except OSError:
                continue
            cands.append((os.path.relpath(p, root).count(os.sep), time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(os.path.getmtime(p))), h))
        good = [c for c in cands if c[2].startswith(w)]
        hs = sorted(set(c[2] for c in good))
        if len(hs) == 1:
            g = sorted(good)[0]
            return 'FOUND', hs[0], 'candidates of the size %d, opening as given %d (one digest) ; the first at depth %d, modified %s' % (
                len(cands), len(good), g[0], g[1])
        if not cands:
            return 'NOT ENTERED', '', 'no file of that size at the place'
        if not good:
            return 'NOT ENTERED', '', 'files of that size %d, none opening as given (%s)' % (len(cands), ', '.join(sorted(set(c[2][:16] for c in cands))))
        return 'NOT ENTERED', '', 'files of that size opening as given with %d distinct digests' % len(hs)

    head = ['b776 -- (R386)(3), (5): THE SOURCE FILES OF PART 4`S BLOCK [SRC] FOUND BY SIZE AND DIGEST, EACH FOUND OR NOT ENTERED (%s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
            '### written by tools/b776_sources.py find, committed before its run. The place: the account`s downloads folder, resolved by %s, walked' % how,
            '### once at every depth (%d files); a file asked by its size and the opening of its sha256 as part 4 gives them, Watkins 2004 by b755`s T8' % nfiles,
            '### digest ((5)(b)). No folder name, file name or path printed: a candidate by its depth, its modification time (UTC) and its sha256.',
            '### rows: the row | the file`s number in the row | size | the opening given | VERDICT | the full sha256 | how', '']
    out = list(head)
    out.append('## THE CONTROLS (the delivery`s four parts, each wanted FOUND; one planted ask, part 1`s size with a digest opening 00000000, wanted NOT ENTERED)')
    ctl_ok = 0
    for n, _k, z, w in ctl:
        v, h, how_ = verdict(z, w)
        want = 'NOT ENTERED' if n == 'planted' else 'FOUND'
        ctl_ok += (v == want)
        out.append('  %-8s | %s bytes | %s | %s, wanted %s -- %s | %s | %s' % (n, format(z, ','), w, v, want, 'AS WANTED' if v == want else 'OTHERWISE', h or '-', how_))
    out.append('')
    out.append('## THE FILES ASKED (%d: %d of the [SRC] rows and Watkins 2004 by T8)' % (len(asks), len(asks) - 1))
    found = ne = 0
    for lab, k, z, w in asks:
        v, h, how_ = verdict(z, w)
        found += (v == 'FOUND')
        ne += (v != 'FOUND')
        out.append('  %-6s | file %d | %s bytes | %s | %s | %s | %s' % (lab, k, format(z, ','), w, v, h or '-', how_))
    out.append('')
    out.append('## THE ROWS WHOSE SOURCE IS A RELAY BANK, each read at HEAD by its path (its lines counted)')
    bp = 0
    for lab, path, cites in banks:
        n = git_lines(path)
        bp += n is not None
        out.append('  %-6s | %s | %s | %s' % (lab, path, cites or '-', ('PRESENT AT HEAD, %d lines' % n) if n is not None else 'NOT AT HEAD'))
    out.append('')
    out.append('## THE ROWS THAT ENTER NO FILE: %s' % (' ; '.join('%s (%s)' % (l, t[:90]) for l, t in nofile) or 'none'))
    out.append('')
    void = ctl_ok != len(ctl)
    out.append('### ### **SOURCES: ROWS %d ; FILES ASKED %d ; FOUND %d ; NOT ENTERED %d ; RELAY BANK ROWS %d, PRESENT %d ; NO FILE %d ; CONTROLS %d OF %d AS WANTED%s ; %d s.**' % (
        len(R), len(asks), found, ne, len(banks), bp, len(nofile), ctl_ok, len(ctl), ' -- EVERY VERDICT VOID' if void else '', round(time.time() - t0)))
    text = '\n'.join(out) + '\n'
    print(text, end='')
    if void:
        sys.exit('### A CONTROL OTHERWISE THAN WANTED -- THE BANK NOT WRITTEN')
    with io.open(BANK, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    back = io.open(BANK, encoding='utf-8').read()
    print('  written %s: %d lines, read back %s' % (os.path.relpath(BANK, ROOT).replace(os.sep, '/'), back.count('\n'), 'EQUAL' if back == text else 'DIFFERS'))
    return 0 if not ne else 2


BANK2 = os.path.join(D, 'b776_sources_find_2.txt')
ASK2 = (('SRC-7', 1, WATKINS[0], WATKINS[1]), ('SRC-9', 1, 183866, 'f775601c'))   # data/b776_sources_find.txt :18-:19


def walk_sizes(root, sizes):
    """every file below root at every depth by os.scandir, the size from the folder's listing; {size: [paths]} for the asked sizes, the count."""
    bysize, n, stack = {}, 0, [root]
    while stack:
        d = stack.pop()
        try:
            it = os.scandir(d)
        except OSError:
            continue
        with it:
            for e in it:
                try:
                    if e.is_dir(follow_symlinks=False):
                        stack.append(e.path)
                        continue
                    if not e.is_file(follow_symlinks=False):
                        continue
                    n += 1
                    z = e.stat(follow_symlinks=False).st_size
                except OSError:
                    continue
                if z in sizes:
                    bysize.setdefault(z, []).append(e.path)
    return bysize, n


def find2():
    rel2 = os.path.relpath(BANK2, ROOT).replace(os.sep, '/')
    if os.path.exists(BANK2):
        sys.exit('### %s STANDS -- NOTHING WRITTEN (refused where the bank stands)' % rel2)
    first = io.open(BANK, encoding='utf-8').read() if os.path.exists(BANK) else ''
    for lab, k, z, w in ASK2:
        needle = '  %-6s | file %d | %s bytes | %s | NOT ENTERED' % (lab, k, format(z, ','), w)
        if needle not in first:
            sys.exit('### %s file %d DOES NOT READ NOT ENTERED IN THE FIRST BANK -- NOTHING ASKED, NOTHING WRITTEN' % (lab, k))
    t0 = time.time()
    ctl = [(n, 0, z, w) for n, z, w in PARTS] + [(PLANT[0], 0, PLANT[1], PLANT[2])]
    root, how = root_folder()
    if root is None:
        sys.exit('### THE DOWNLOADS FOLDER IS NOT FOUND (neither the known-folder entry nor the profile default) -- NOTHING WRITTEN')
    bysize, nfiles = walk_sizes(root, set(z for _l, _k, z, _w in list(ASK2) + ctl))
    digests = {}

    def verdict(z, w):
        cands = []
        for p in bysize.get(z, []):
            try:
                h = digests.get(p) or digests.setdefault(p, sha(p))
                mt = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(os.path.getmtime(p)))
            except OSError:
                continue
            cands.append((os.path.relpath(p, root).count(os.sep), mt, h))
        good = [c for c in cands if c[2].startswith(w)]
        hs = sorted(set(c[2] for c in good))
        if len(hs) == 1:
            g = sorted(good)[0]
            return 'FOUND', hs[0], 'candidates of the size %d, opening as given %d (one digest) ; the first at depth %d, modified %s' % (
                len(cands), len(good), g[0], g[1])
        if not cands:
            return 'NOT ENTERED', '', 'no file of that size at the place'
        if not good:
            return 'NOT ENTERED', '', 'files of that size %d, none opening as given (%s)' % (len(cands), ', '.join(sorted(set(c[2][:16] for c in cands))))
        return 'NOT ENTERED', '', 'files of that size opening as given with %d distinct digests' % len(hs)

    out = ['b776 -- (R386)(5) AND THE AUTHOR`S WORD ON QUESTION 1: THE SECOND FORM OF THE FINDER, THE TWO FILES NOT ENTERED AT data/b776_sources_find.txt :18-:19 ASKED ALONE (%s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           '### written by tools/b776_sources.py find2, committed before its run, after the author`s word that both files are placed (data/b776_author_words_preseal.txt :7-:9).',
           '### The place: the account`s downloads folder, resolved by %s, walked once at every depth by os.scandir (%d files; the first form walked' % (how, nfiles),
           '### the same place by os.walk). No folder name, file name or path printed: a candidate by its depth, its modification time (UTC) and its sha256.',
           '### rows: the row | the file`s number in the row | size | the opening given | VERDICT | the full sha256 | how', '',
           '## THE CONTROLS (the delivery`s four parts, each wanted FOUND; one planted ask, part 1`s size with a digest opening 00000000, wanted NOT ENTERED)']
    ctl_ok = 0
    for n, _k, z, w in ctl:
        v, h, how_ = verdict(z, w)
        want = 'NOT ENTERED' if n == 'planted' else 'FOUND'
        ctl_ok += (v == want)
        out.append('  %-8s | %s bytes | %s | %s, wanted %s -- %s | %s | %s' % (n, format(z, ','), w, v, want, 'AS WANTED' if v == want else 'OTHERWISE', h or '-', how_))
    out += ['', '## THE TWO FILES ASKED']
    found = 0
    for lab, k, z, w in ASK2:
        v, h, how_ = verdict(z, w)
        found += (v == 'FOUND')
        out.append('  %-6s | file %d | %s bytes | %s | %s | %s | %s' % (lab, k, format(z, ','), w, v, h or '-', how_))
    void = ctl_ok != len(ctl)
    out += ['', '### ### **SOURCES, THE SECOND FORM: FILES ASKED %d ; FOUND %d ; NOT ENTERED %d ; CONTROLS %d OF %d AS WANTED%s ; WALKED %d FILES ; %d s.**' % (
        len(ASK2), found, len(ASK2) - found, ctl_ok, len(ctl), ' -- EVERY VERDICT VOID' if void else '', nfiles, round(time.time() - t0))]
    text = '\n'.join(out) + '\n'
    print(text, end='')
    if void:
        sys.exit('### A CONTROL OTHERWISE THAN WANTED -- THE BANK NOT WRITTEN')
    with io.open(BANK2, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    back = io.open(BANK2, encoding='utf-8').read()
    print('  written %s: %d lines, read back %s' % (rel2, back.count('\n'), 'EQUAL' if back == text else 'DIFFERS'))
    return 0 if found == len(ASK2) else 2


def main(argv):
    if len(argv) != 2 or argv[1] not in ('find', 'find2', 'bank'):
        sys.exit('### usage: python -X utf8 -u tools/b776_sources.py find|find2|bank')
    if argv[1] == 'bank':
        sys.exit('### bank: Component 1`s route ((R386)(5)(a)), not written at step zero -- NOTHING WRITTEN')
    if argv[1] == 'find2':
        return find2()
    return find()


if __name__ == '__main__':
    sys.exit(main(sys.argv))
