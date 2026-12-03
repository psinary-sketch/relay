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
  python -X utf8 -u tools/b776_sources.py bank dry|write    Component 1 ((5)(a)-(d)), written at Component 1 and committed before its
                                                   run: data/b776_sources.txt and .json, and BIBLIOGRAPHY.md's section 8 (see the
                                                   route's head below); dry prints and writes nothing.
  python -X utf8 -u tools/b776_sources.py frame dry|write   Component 1 ((6)(a)): data/b776_frame.txt, part 4's [FRAME] byte for byte.

Controls (each run, before any verdict is trusted): the delivery's four parts asked by their sizes and digests (part 1 21787 bytes,
ac40efa91ddb6e34; part 2 53502, f6b0302aa9103b14; part 3 68334, 684c82a2eb135d05; part 4 19431, 8ccfc70bfba80bf7), found at the same
place at 12:23Z by the seat, each wanted FOUND (the positive control: the walk reaches the place); and one planted ask, part 1's size with
the digest opening 00000000, wanted NOT ENTERED (the matcher refuses a digest that does not open as given). A control otherwise than
wanted: every verdict of the run VOID, the bank not written.

NEVER a folder name, a file name or a path is printed or written: a candidate is named by its depth below the folder, its modification
time (UTC) and its full sha256. Nothing is copied, moved or changed at the folder. No network read."""
import hashlib
import io
import json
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


# ================================================================================ COMPONENT 1: (5)(a)-(d) THE BANK, AND (6)(a) THE FRAME
# ### Written by the Edit tool at Component 1 (2026-12-03, after the author's word on question 2, data/b776_author_words_preseal.txt
# ### :10-:13) and committed before its run (N2). THE BANK: data/b776_sources.txt and .json, each [SRC] row with its size, its sha256 (each
# ### FOUND file's digest read again at the top level of the place, where both finders read every FOUND file at depth 0), the lines the row
# ### says were read and the dates; BIBLIOGRAPHY.md a section 8 at its end in the form of b773's section 7 (BIBLIOGRAPHY.md :263-:273 at the
# ### papers' cb89d930), one row a work: the [SRC] rows' works, SRC-8 excepted (its row Weil1952 at :199 stands, data/b776_misses.txt (3)),
# ### SRC-9 and SRC-13 a row for each of their two files (two documents, the file's name-identity law at :5), and part 3's [B] and [B2]
# ### (data/b776_texts.txt :26-:46, :280-:286) as written there; a work the file already holds by its key takes a second row under that key,
# ### as the file's sections do (`2511.22755` at :29 and :48), no line above the section changed. (5)(b) by the author's word on question 2;
# ### (5)(c) read at data/b755_cand_j.txt :14. THE FRAME: part 4's block [FRAME], its five lines (data/b776_sources_frame.txt :66-:70)
# ### byte for byte, nothing else in the file.
NL = '\n'
TEXTS = os.path.join(D, 'b776_texts.txt')
SBANK, SJSON = os.path.join(D, 'b776_sources.txt'), os.path.join(D, 'b776_sources.json')
FRAME = os.path.join(D, 'b776_frame.txt')
WREAD = os.path.join(D, 'b776_watkins_read.txt')
CANDJ = os.path.join(D, 'b755_cand_j.txt')
WORDS = os.path.join(D, 'b776_author_words_preseal.txt')
BIB = 'BIBLIOGRAPHY.md'
PART4_SHA, TEXTS_SHA = '8ccfc70bfba80bf7', '684c82a2eb135d05'
FRAME_LINES = (66, 70)
# ### the key of each work, by the file's cite-key rule (BIBLIOGRAPHY.md :7): the arXiv ID where the row gives one, else author and year,
# ### else author and work; HELD: the keys BIBLIOGRAPHY.md holds at HEAD (read 15:18Z, scratch bib776c.txt), each read again by the route
KEYS = {('SRC-1', 1): 'BombieriLagarias1999', ('SRC-2', 1): 'Omar2017', ('SRC-3', 1): 'Stark1967', ('SRC-4', 0): '1204.6297',
        ('SRC-5', 0): 'Hejhal1986', ('SRC-6', 0): 'BombieriGhosh2011', ('SRC-7', 1): 'Watkins2004',
        ('SRC-9', 1): 'DavenportHeilbronn1936', ('SRC-9', 2): 'Heilbronn-CollectedPapers', ('SRC-10', 1): 'ArtinWhaples1945',
        ('SRC-11', 1): '2302.00616', ('SRC-12', 1): 'Cohen1963', ('SRC-13', 1): 'math/9811068', ('SRC-13', 2): 'Connes-Selecta-1999',
        ('SRC-14', 1): '2511.22755', ('SRC-15', 1): 'math/9204217', ('SRC-16', 1): 'BerryKeating1999', ('SRC-17', 1): '1807.10810',
        ('SRC-18', 1): '2204.02714', ('SRC-19', 1): '1003.0059', ('SRC-20', 1): 'Gonek1984', ('SRC-21', 1): 'HughesKeatingOConnell2000',
        ('SRC-22', 1): 'KatzSarnak1999', ('SRC-23', 1): 'Lagarias1998', ('SRC-24', 1): 'math/0404394', ('SRC-25', 1): 'MazurWiles1984',
        ('SRC-26', 1): 'Montgomery1973', ('SRC-27', 1): 'Odlyzko1987', ('SRC-28', 1): 'Ostrowski1916', ('SRC-29', 0): '2004.09765',
        ('SRC-30', 1): 'Riemann1859', ('SRC-31', 1): 'Selberg1942', ('SRC-32', 1): 'Tate1950', ('SRC-33', 1): 'Thom1956',
        ('SRC-34', 1): 'math/0506326', ('SRC-35', 1): 'Weil1948', ('SRC-36', 1): 'Wiles1995', ('SRC-37', 1): '2503.15449',
        ('SRC-38', 1): 'Grothendieck1958', ('SRC-39', 1): 'Apostol1976', ('SRC-40', 1): '2410.18068', ('SRC-41', 1): 'Lehmer1964',
        ('SRC-42', 1): 'LMS-SelbergObituary2010', ('SRC-43', 1): '1509.00797', ('SRC-44', 1): 'Titchmarsh1986', ('SRC-45', 1): '2607.00332',
        ('SRC-46', 1): 'Keiper1992', ('SRC-47', 1): 'Spigler2025', ('SRC-48', 1): 'Hartshorne-AG', ('SRC-49', 1): 'Davenport-MNT',
        ('SRC-50', 1): '1506.00856'}
HELD = {'BombieriLagarias1999', '1204.6297', 'DavenportHeilbronn1936', 'ArtinWhaples1945', 'math/9811068', 'Connes-Selecta-1999',
        '2511.22755', '2204.02714', 'Ostrowski1916', 'Tate1950', 'math/0506326', 'Apostol1976'}
# ### the rows whose work or read part 4 gives in one row for two files, or which part 3 writes: (row, file) -> (work, read)
OVERRIDE = {('SRC-9', 1): ('Davenport and Heilbronn, On the zeros of certain Dirichlet series, J. London Math. Soc. 11 (1936), p. 181.',
                           'The opening page, from the author`s image, read at text 2 Dec.'),
            ('SRC-9', 2): ('The front matter of Heilbronn`s Collected Papers.',
                           'Contents only, which give the later note as pp. 307-312 (part 4`s SRC-9 gives no date for this file).'),
            ('SRC-13', 1): ('Connes, Trace formula in noncommutative geometry (1999), arXiv:math/9811068v1.',
                            'Read at text, 1 Dec: the introduction and Theorem 5.'),
            ('SRC-13', 2): ('Connes, Trace formula in noncommutative geometry (1999), the Selecta printing.',
                            'Read at text, 1 Dec: the introduction and Theorem 5.')}
B_ROWS = (('Keiper1992', 'SRC-46', (28, 28), (29, 35)), ('Spigler2025', 'SRC-47', (37, 38), (39, 46)),
          ('Grothendieck1958', 'SRC-38', (282, 282), None), ('MattuckTate1958', None, (283, 283), (284, 284)))
SPLIT = re.compile(r'(?<=[.)]) (?=Read |Bank: |Theorem 1\. |The opening page)')
FILE_SENT = re.compile(r'\s*\bFiles?:? [^;]*?\d+ bytes, [0-9a-f]{8}(?:; [^;]*?\d+ bytes, [0-9a-f]{8})*\.')
DATE = re.compile(r'\b(\d{1,2}) (Nov|Dec)\b')
HEAD8 = '## §8 — THE SOURCES READ AT THE NAVIGATOR’S SEAT, ENTERED BY THEIR BYTES *(added %s, b776)*'
PARA8 = ('*Entered under `(R386)`(5) (relay `data/b776_sources.txt`), in the form of the section above: the works part 4 of the delivery '
         'of `(R386)` names in its block [SRC], each read at the navigator’s seat and entered here by the sha256 of the author’s file as b776 '
         'found it where the author’s fetches land, or by the relay bank that holds its reading; and the four works of part 3’s rows [B] and '
         '[B2] as written there. A work this file already holds under its key takes a second row under that key, as the sections above do; '
         '`Weil1952` (§4) stands as it is, its source entering no file. No entry above this section is edited.*')
TABLE8 = ['| key | work | grade in this corpus |', '|:--|:--|:--|']


def _imports():
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'standing'))
    import b776_worklist as K   # noqa: E402
    import b776_address_scan as SC   # noqa: E402
    import project_set as PS   # noqa: E402
    import card as C   # noqa: E402
    return K, SC, PS, C


def _sha_b(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def _found(path):
    """the FOUND lines of a finder's bank: {(row, file): (size, sha256, modified)} and its controls' count."""
    out = {}
    t = io.open(path, encoding='utf-8').read()
    for m in re.finditer(r'^  (SRC-\d+)\s*\| file (\d+) \| ([\d,]+) bytes \| [0-9a-f]+ \| FOUND \| ([0-9a-f]{64}) \| .*?modified (\S+)$', t, re.M):
        out[(m.group(1), int(m.group(2)))] = (int(m.group(3).replace(',', '')), m.group(4), m.group(5))
    c = re.search(r'CONTROLS (\d+) OF (\d+) AS WANTED', t)
    return out, (int(c.group(1)), int(c.group(2))) if c else (0, -1)


def _bankrows(path):
    out = {}
    for m in re.finditer(r'^  (SRC-\d+)\s*\| (data/\S+) \| ([^|]+) \| (PRESENT AT HEAD, \d+ lines)$', io.open(path, encoding='utf-8').read(), re.M):
        out[m.group(1)] = (m.group(2), m.group(3).strip(), m.group(4))
    return out


def _parse(txt):
    m = SPLIT.search(txt)
    work, rest = (txt[:m.start()].strip(), txt[m.end():].strip()) if m else (txt.strip(), '')
    return work, FILE_SENT.sub('', rest).strip()


def _dates(s):
    return ['2026-%s-%02d' % ('11' if mo == 'Nov' else '12', int(d)) for d, mo in DATE.findall(s)]


def _cell(s):
    """a table cell: a backtick read as an apostrophe; a pipe inside the text escaped (\\|), as a markdown table needs (part 3 [B]'s
    Spigler row writes |rho|^2, its pipes escaped and no other character changed)."""
    return s.replace('`', "'").replace('|', '\\|').strip()


def _texts_lines(L, ab):
    return ' '.join(L[i - 1].strip() for i in range(ab[0], ab[1] + 1))


def bank(mode):
    K, SC, PS, C = _imports()
    t0 = time.time()
    day, utc = time.strftime('%Y-%m-%d', time.gmtime()), time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    p4b = open(PART4, 'rb').read()
    txb = open(TEXTS, 'rb').read()
    TL = txb.decode('utf-8').split(NL)
    R = rows()
    F1, c1 = _found(BANK)
    F2, c2 = _found(BANK2)
    FOUND = dict(F1)
    FOUND.update(F2)
    BR = _bankrows(BANK)
    pp = K.PP
    pp_head = subprocess.run(['git', '-C', pp, 'rev-parse', 'HEAD'], capture_output=True).stdout.decode().strip()
    base_b = subprocess.run(['git', '-C', pp, 'show', 'HEAD:' + BIB], capture_output=True).stdout
    work_b = open(os.path.join(pp, BIB), 'rb').read()
    base = base_b.decode('utf-8')
    # ### each FOUND file read again at the place's top level
    root, how = root_folder()
    sizes = set(v[0] for v in FOUND.values())
    tops = {}
    with os.scandir(root) as it:
        for e in it:
            try:
                if e.is_file(follow_symlinks=False):
                    z = e.stat(follow_symlinks=False).st_size
                    if z in sizes:
                        tops.setdefault(z, []).append(e.path)
            except OSError:
                continue
    reread = {}
    for k, (z, h, _mt) in FOUND.items():
        hs = [sha(p) for p in tops.get(z, [])]
        reread[k] = h in hs
    planted_reread = ('0' * 64) in [sha(p) for p in tops.get(FOUND[('SRC-1', 1)][0], [])]
    # ### THE ROWS
    entries, srows, missing = [], [], []
    for lab, txt, ln in R:
        if lab == 'SRC-8':
            srows.append(dict(row=lab, kind='no file', line=ln, text=txt))
            continue
        fk = sorted(k for (l, k) in KEYS if l == lab)
        for k in fk:
            work, read = OVERRIDE.get((lab, k)) or _parse(txt)
            key = KEYS[(lab, k)]
            f = FOUND.get((lab, k)) if k else None
            b = BR.get(lab)
            if k and not f:
                missing.append('%s file %d' % (lab, k))
            dates = _dates(read)
            if lab == 'SRC-7':   # part 4 gives no date: b755's bank (data/b755_literature.txt :1) and this act's read (data/b776_watkins_read.txt :1)
                dates = ['2026-11-14 (b755`s bank, T8)', '2026-12-03 (b776, data/b776_watkins_read.txt)']
            srows.append(dict(row=lab, file=k, line=ln, key=key, held=key in HELD, work=work, read=read, dates=dates,
                              size=f[0] if f else None, sha256=f[1] if f else None, modified=f[2] if f else None,
                              reread=reread.get((lab, k)) if f else None, bank=list(b) if b else None))
    # ### the BIBLIOGRAPHY's rows
    bmap = {b[1]: b for b in B_ROWS if b[1]}
    lines = []
    for r in srows:
        if r.get('kind') == 'no file':
            continue
        fl = ('the author’s file as b776 found it: %s bytes, sha256 `%s`' % (format(r['size'], ','), r['sha256'])) if r['size'] else None
        cite = 'relay `data/b776_sources.txt`, %s%s' % (r['row'], (' file %d' % r['file']) if r['file'] and r['row'] in ('SRC-9', 'SRC-13') else '')
        if r['row'] in bmap:
            bk, _l, wab, gab = bmap[r['row']]
            work = re.sub(r'\.\s*Read whole at text\.$', '', _cell(_texts_lines(TL, wab)))
            words = _cell(_texts_lines(TL, gab)) if gab else ''
            if r['row'] == 'SRC-38':   # [B2] "Read whole at text." with part 4's "Read whole from its scan, 2 Dec: ...", both words kept
                words = 'Read whole at text, %s' % _cell(r['read'])[len('Read whole '):] if r['read'].startswith('Read whole from') else \
                    'Read whole at text; %s' % _cell(r['read'])
            grade = '`READ-AT-CONTENT (NAVIGATOR-SIDE)` — %s (part 3 of `(R386)`, %s; %s); %s' % (
                words, '[B2]' if r['row'] == 'SRC-38' else '[B]', cite, fl)
        elif r['bank'] and r['size']:
            grade = ('`READ-AT-CONTENT` — %s; its introduction, Table 4’s row for class number 2 and its references read at b776 (relay '
                     '`data/b776_watkins_read.txt`) (%s); %s' % (_cell(r['read'].split(' The row for class number 2')[0]).rstrip('.'), cite, fl))
        elif r['bank']:
            grade = '`READ-AT-CONTENT` — %s (%s)' % (_cell(r['read']).rstrip('.'), cite)
        else:
            grade = '`READ-AT-CONTENT (NAVIGATOR-SIDE)` — %s (%s); %s' % (_cell(r['read']).rstrip('.'), cite, fl)
        work = _cell(r['work']).rstrip('.') if r['row'] not in bmap else work.rstrip('.')
        r['bib_row'] = '| `%s` | %s | %s |' % (r['key'], work, grade)
        lines.append(r['bib_row'])
    mt = B_ROWS[3]
    mt_row = '| `%s` | %s | `POINTER-ONLY` — %s (part 3 of `(R386)`, [B2]) |' % (mt[0], _cell(_texts_lines(TL, mt[2])).rstrip('.'),
                                                                               _cell(_texts_lines(TL, mt[3])).rstrip('.'))
    lines.append(mt_row)
    app = ['---', '', HEAD8 % day, '', PARA8, ''] + TABLE8 + lines
    text = NL.join(app)
    new = base + NL + text + NL
    # ### (5)(b) and (5)(c)
    words = io.open(WORDS, encoding='utf-8').read()
    w2 = '"S1 and S13" = "S1.1 stands, S13.1 returned"' in words
    wr = io.open(WREAD, encoding='utf-8').read() if os.path.exists(WREAD) else ''
    intro = re.search(r'p1:26-p1:31: "([^"]+)"', wr)
    cj = io.open(CANDJ, encoding='utf-8').read().split(NL)
    s21 = len(cj) > 14 and cj[13].lstrip().startswith('-20 ') and 'sigma 1.1339063522 ' in cj[13] and 'primes to 100000000' in cj[5]
    # ### THE CONTROLS
    I = [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]
    low = (text + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(text.split(NL), sc).values())
    held_read = {k: ('`%s`' % k) in base for k in set(KEYS.values()) | {'MattuckTate1958'}}
    keys_ok = all(held_read[k] == (k in HELD) for k in held_read)
    planted_key = ('`Spira1994`' in base) and 'Spira1994' not in HELD
    pipes = [i + 1 for i, l in enumerate(lines) if len(re.findall(r'(?<!\\)\|', l)) != 4]
    escaped = [i + 1 for i, l in enumerate(lines) if '\\|' in l]
    ticks = [i + 1 for i, l in enumerate(app) if l.count('`') % 2]
    once = all(base.count(l) == 0 and new.count(l) == 1 for l in lines)
    ctl = [('part 4 at its delivered bytes (sha256 %s, wanted %s)' % (_sha_b(p4b)[:16], PART4_SHA), _sha_b(p4b)[:16] == PART4_SHA),
           ('part 3 at its delivered bytes (sha256 %s, wanted %s)' % (_sha_b(txb)[:16], TEXTS_SHA), _sha_b(txb)[:16] == TEXTS_SHA),
           ('the finders` controls: the first %d of %d, the second %d of %d' % (c1 + c2), c1[0] == c1[1] == 5 and c2[0] == c2[1] == 5),
           ('[SRC] rows SRC-1 to SRC-50 in order', [int(l[4:]) for l, _t, _i in R] == list(range(1, 51))),
           ('each file the keys name FOUND by a finder (missing: %s)' % (', '.join(missing) or 'none'), not missing),
           ('each FOUND file read again at the place`s top level, its digest equal: %d of %d' % (sum(reread.values()), len(reread)),
            all(reread.values()) and len(reread) == 47),
           ('PLANTED: a digest of zeros asked at SRC-1`s size reads absent', not planted_reread),
           ('the relay bank rows SRC-4, -5, -6, -7, -29 PRESENT AT HEAD by the first finder (%s)' % ', '.join(sorted(BR)),
            set(BR) == {'SRC-4', 'SRC-5', 'SRC-6', 'SRC-7', 'SRC-29'}),
           ('BIBLIOGRAPHY.md`s working file its bytes at HEAD %s, no carriage return, a final line end' % pp_head[:8],
            bool(base_b) and base_b == work_b and b'\r' not in base_b and base_b.endswith(b'\n')),
           ('each key held at HEAD as the tool names it (held %d, new %d; otherwise: %s)' % (
               sum(1 for k in held_read if held_read[k]), sum(1 for k in held_read if not held_read[k]),
               ', '.join(k for k in held_read if held_read[k] != (k in HELD)) or 'none'), keys_ok),
           ('PLANTED: a key the file holds (Spira1994) read as held where the tool names it new', planted_key),
           ('each row four pipes unescaped, three cells (otherwise: %s ; rows with a pipe escaped inside a cell: %s)' % (
               pipes or 'none', escaped or 'none'), not pipes),
           ('each appended line`s backticks paired (otherwise: %s)' % (ticks or 'none'), not ticks),
           ('each row entered one time, absent at HEAD', once),
           ('BIBLIOGRAPHY`s bytes at HEAD a prefix of the new bytes', new.startswith(base)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0),
           ('(5)(b): the author`s word on question 2 banked, "S1.1 stands, S13.1 returned" (data/b776_author_words_preseal.txt)', w2),
           ('(5)(b): the introduction`s sentence read at data/b776_watkins_read.txt', bool(intro)),
           ('(5)(c): data/b755_cand_j.txt :14 reads -20 with sigma 1.1339063522, from the primes below 10^8 (:6)', s21)]
    ok = all(o for _w, o in ctl)
    P = ['b776 -- (R386)(5): THE SOURCES OF PART 4`S BLOCK [SRC] ENTERED BY THEIR BYTES, EACH WITH ITS SIZE, ITS sha256, THE LINES READ AND THE '
         'DATE, AND ITS ROW IN BIBLIOGRAPHY.md`S SECTION 8 (%s; the papers` HEAD %s before the write)' % (utc, pp_head[:8]),
         '### written by tools/b776_sources.py bank write, committed before its run. No folder name, file name or path of the author`s printed:',
         '### a file by its size, its sha256 and its modification time (UTC); each read again at the place`s top level at this run.',
         '### rows: the row | the file | size | sha256 | modified | read again | the lines read, as part 4 gives them | the dates | the key | its line',
         '', '## THE CONTROLS']
    P += ['  %-150s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    NLs = new.split(NL)
    nb = len(base.split(NL)) - 1
    for r in srows:
        if r.get('bib_row'):
            r['bib_line'] = NLs.index(r['bib_row'], nb) + 1
    mt_line = NLs.index(mt_row, nb) + 1
    P += ['', '## THE ROWS FOUND BY THEIR FILES']
    for r in srows:
        if r.get('size'):
            P.append('  %-6s | file %d | %s bytes | %s | modified %s | %s | %s | %s | `%s` %s | BIBLIOGRAPHY.md :%d' % (
                r['row'], r['file'], format(r['size'], ','), r['sha256'], r['modified'], 'READ AGAIN EQUAL' if r['reread'] else 'NOT READ AGAIN',
                r['read'], ', '.join(r['dates']) or 'no date given', r['key'], 'held above' if r['held'] else 'new', r['bib_line']))
    P += ['', '## THE ROWS WHOSE SOURCE IS A RELAY BANK, each by its bank line (SRC-7 also by its file, above)']
    for r in srows:
        if r.get('bank'):
            P.append('  %-6s | %s %s | %s | %s | `%s` %s | BIBLIOGRAPHY.md :%d' % (
                r['row'], r['bank'][0], r['bank'][1], r['bank'][2], r['read'], r['key'], 'held above' if r['held'] else 'new', r['bib_line']))
    P += ['', '## THE ROW THAT ENTERS NO FILE', '  SRC-8  | %s | BIBLIOGRAPHY.md`s row `Weil1952` (:199) stands; no new row (data/b776_misses.txt (3))' % (
        next(r['text'] for r in srows if r.get('kind') == 'no file'))]
    P += ['', '## [B] AND [B2] AS WRITTEN THERE (part 3, data/b776_texts.txt :26-:46, :280-:286)']
    for bk, lab, wab, gab in B_ROWS:
        ln = next((r['bib_line'] for r in srows if r.get('key') == bk), mt_line)
        P.append('  `%s` | %s | part 3 :%d-:%d%s | BIBLIOGRAPHY.md :%d' % (bk, lab or 'no file: cited through Grothendieck`s note', wab[0],
                                                                         (gab or wab)[1], '' if lab else ', POINTER-ONLY', ln))
    P += ['', '## (5)(b) WATKINS 2004 (SRC-7): its introduction read (data/b776_watkins_read.txt); by the author`s word on question 2 '
          '(data/b776_author_words_preseal.txt :10-:13): S1.1 STANDS ; S13.1 RETURNED UNDER (4)(d)',
          '  the introduction`s sentence, its opening words: "%s"' % ((intro.group(1)[:160] + ' ...') if intro else 'NOT READ'),
          '', '## (5)(c) S21: data/b755_cand_j.txt :14, "%s ... %s", from the primes to 10^8 (:6) ; S21 %s' % (
              cj[13].strip()[:3] if len(cj) > 14 else '', cj[13][cj[13].find('sigma'):cj[13].find(')', cj[13].find('sigma')) + 1] if len(cj) > 14 else '',
              'STANDS' if s21 else 'RETURNED')]
    nh = sum(1 for r in srows if r.get('held'))
    nn = sum(1 for r in srows if r.get('bib_row') and not r.get('held'))
    P += ['', '### ### **SOURCES BANKED: [SRC] ROWS %d ; FILES %d, EACH READ AGAIN %d ; RELAY BANK ROWS %d ; NO FILE 1 ; BIBLIOGRAPHY.md %d TO %d '
          'LINES, SECTION 8 ROWS %d (KEYS HELD ABOVE %d, NEW %d, [B2]`S POINTER-ONLY 1) ; (5)(b) S1.1 STANDS, S13.1 RETURNED ; (5)(c) S21 %s ; '
          'CONTROLS %d OF %d AS WANTED ; %d s ; %s.**' % (
              len(R), len(FOUND), sum(reread.values()), len(BR), nb, len(NLs) - 1, len(lines), nh, nn + 1, 'STANDS' if s21 else 'RETURNED',
              sum(1 for _w, o in ctl if o), len(ctl), round(time.time() - t0),
              ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD, NOTHING WRITTEN')]
    out = NL.join(P) + NL
    print(out, end='')
    print('')
    print('## THE APPENDED TEXT (BIBLIOGRAPHY.md, section 8)')
    for x in app:
        print('    ' + x)
    if mode == 'dry' or not ok:
        return 0 if ok else 1
    for p in (SBANK, SJSON):
        if os.path.exists(p):
            sys.exit('### %s STANDS -- NOTHING WRITTEN' % os.path.basename(p))
    o_idn = sum(out.lower().count(x.lower()) for x in I)
    if o_idn or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        sys.exit('### AN IDENTIFIER OR A SCREENED LINE IN THE BANK -- NOTHING WRITTEN')
    tmp = os.path.join(pp, BIB) + '.tmp'
    with open(tmp, 'wb') as f:
        f.write(new.encode('utf-8'))
    os.replace(tmp, os.path.join(pp, BIB))
    back = open(os.path.join(pp, BIB), 'rb').read()
    print('  BIBLIOGRAPHY.md written in the papers` repository: %d bytes, sha256 %s, read back %s' % (
        len(back), _sha_b(back)[:16], 'EQUAL' if back == new.encode('utf-8') else 'DIFFERS'))
    with io.open(SBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    js = dict(act='b776', at=utc, pp_head=pp_head, bib_sha256=_sha_b(new), bib_lines=[nb, len(NLs) - 1], rows=srows,
              mattuck_tate=dict(key=mt[0], line=mt_line, row=mt_row), controls=[[w, o] for w, o in ctl],
              watkins=dict(s1='STANDS', s13='RETURNED', word='data/b776_author_words_preseal.txt :10-:13'), s21='STANDS' if s21 else 'RETURNED')
    with io.open(SJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(js, ensure_ascii=False, indent=1) + NL)
    for p in (SBANK, SJSON):
        print('  written %s: %d bytes' % (os.path.relpath(p, ROOT).replace(os.sep, '/'), os.path.getsize(p)))
    return 0


def frame(mode):
    b = open(PART4, 'rb').read()
    if _sha_b(b)[:16] != PART4_SHA:
        sys.exit('### PART 4 IS NOT ITS DELIVERED BYTES -- NOTHING WRITTEN')
    L = b.split(b'\n')
    five = L[FRAME_LINES[0] - 1:FRAME_LINES[1]]
    lead = L[FRAME_LINES[0] - 2].decode('utf-8')
    ok = lead.startswith('---- [FRAME]') and [x[:6] for x in five] == [b'  (%d) ' % i for i in range(1, 6)] and L[FRAME_LINES[1]] == b''
    out = b'\n'.join(five) + b'\n'
    print('## (6)(a) THE FRAME: part 4 :%d-:%d under "%s ..." ; five lines (1) to (5) ; the line after blank ; %s' % (
        FRAME_LINES[0], FRAME_LINES[1], lead[:40], 'AS WANTED' if ok else 'NOT AS WANTED'))
    for x in five:
        print('    ' + x.decode('utf-8'))
    print('### ### **THE FRAME: 5 LINES, %d BYTES, sha256 %s ; %s.**' % (len(out), _sha_b(out)[:16],
                                                                        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD'))
    if mode == 'dry' or not ok:
        return 0 if ok else 1
    with open(FRAME, 'xb') as f:
        f.write(out)
    back = open(FRAME, 'rb').read()
    print('  written data/b776_frame.txt: %d bytes, read back %s ; each line equal to part 4`s: %s' % (
        len(back), 'EQUAL' if back == out else 'DIFFERS', all(back.split(b'\n')[i] == L[FRAME_LINES[0] - 1 + i] for i in range(5))))
    return 0


# ================================================================================ AMENDMENT 1 TO (R386): SRC-51
# ### Written by the Edit tool after the author's word on question 3 (data/b776_author_words_preseal.txt :15-:28, amendment 1 (i)) and
# ### committed before its run. find3: SRC-51 alone, by the size and the digest opening the amendment gives, at the same place with the same
# ### controls as find2; data/b776_sources_find_3.txt. amend1: the row FOUND enters the bank of (5) as part 4's rows did (data/b776_sources.txt,
# ### a section appended after its verdict, nothing above it changed; .json a key added) and BIBLIOGRAPHY.md a row in section 8's form,
# ### appended after the table's last row (:334), the key `Stark1975`, which the file holds at :259 (TITLE-UNVERIFIED, not read), taking a
# ### second row under that key as section 8 does for a key held above. Not FOUND, or found with another digest: nothing written, and the
# ### closing says (ii) does not apply and S13.1 stays returned.
BANK3 = os.path.join(D, 'b776_sources_find_3.txt')
ASK3 = (('SRC-51', 1, 892352, '94378db3bba5d58f'),)
AMEND_NEEDLE = ('(i) SRC-51: H. M. Stark, On complex quadratic fields with class-number two, Math. Comp. 29 (1975), 289-302. Read at text by the '
                'navigator on 3 December: the abstract, and §1 with Theorem 1 (if h(d) = 2, d is one of eighteen discriminants, the largest -427) '
                'and Theorem 2. The author\'s file, 892352 bytes, sha256 opening 94378db3bba5d58f')
S51_KEY = 'Stark1975'
S51_WORK = 'Stark, On complex quadratic fields with class-number two, Math. Comp. 29 (1975)'
S51_READ = 'Read at text, 3 Dec: the abstract, and §1 with Theorem 1 (if h(d) = 2, d is one of eighteen discriminants, the largest -427) and Theorem 2'
MATTUCK_ROW = '| `MattuckTate1958` |'


def _words_has_amendment():
    return io.open(WORDS, encoding='utf-8').read().count(AMEND_NEEDLE) == 1


def find3():
    rel3 = os.path.relpath(BANK3, ROOT).replace(os.sep, '/')
    if os.path.exists(BANK3):
        sys.exit('### %s STANDS -- NOTHING WRITTEN (refused where the bank stands)' % rel3)
    if not _words_has_amendment():
        sys.exit('### AMENDMENT 1 (i) NOT READ ONCE IN THE WORDS BANK -- NOTHING ASKED, NOTHING WRITTEN')
    t0 = time.time()
    ctl = [(n, 0, z, w) for n, z, w in PARTS] + [(PLANT[0], 0, PLANT[1], PLANT[2])]
    root, how = root_folder()
    if root is None:
        sys.exit('### THE DOWNLOADS FOLDER IS NOT FOUND (neither the known-folder entry nor the profile default) -- NOTHING WRITTEN')
    bysize, nfiles = walk_sizes(root, set(z for _l, _k, z, _w in list(ASK3) + ctl))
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

    out = ['b776 -- AMENDMENT 1 TO (R386), (i): THE THIRD FORM OF THE FINDER, SRC-51 ASKED ALONE BY THE SIZE AND THE DIGEST OPENING THE AMENDMENT GIVES (%s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           '### written by tools/b776_sources.py find3, committed before its run, after the author`s word on question 3 (data/b776_author_words_preseal.txt :21-:28).',
           '### The place: the account`s downloads folder, resolved by %s, walked once at every depth by os.scandir (%d files), as the second form walked it.' % (how, nfiles),
           '### No folder name, file name or path printed: a candidate by its depth, its modification time (UTC) and its sha256.',
           '### rows: the row | the file`s number in the row | size | the opening given | VERDICT | the full sha256 | how', '',
           '## THE CONTROLS (the delivery`s four parts, each wanted FOUND; one planted ask, part 1`s size with a digest opening 00000000, wanted NOT ENTERED)']
    ctl_ok = 0
    for n, _k, z, w in ctl:
        v, h, how_ = verdict(z, w)
        want = 'NOT ENTERED' if n == 'planted' else 'FOUND'
        ctl_ok += (v == want)
        out.append('  %-8s | %s bytes | %s | %s, wanted %s -- %s | %s | %s' % (n, format(z, ','), w, v, want, 'AS WANTED' if v == want else 'OTHERWISE', h or '-', how_))
    out += ['', '## THE FILE ASKED']
    found = 0
    for lab, k, z, w in ASK3:
        v, h, how_ = verdict(z, w)
        found += (v == 'FOUND')
        out.append('  %-6s | file %d | %s bytes | %s | %s | %s | %s' % (lab, k, format(z, ','), w, v, h or '-', how_))
    void = ctl_ok != len(ctl)
    out += ['', '### ### **SOURCES, THE THIRD FORM: FILES ASKED %d ; FOUND %d ; NOT ENTERED %d ; CONTROLS %d OF %d AS WANTED%s ; WALKED %d FILES ; %d s.**' % (
        len(ASK3), found, len(ASK3) - found, ctl_ok, len(ctl), ' -- EVERY VERDICT VOID' if void else '', nfiles, round(time.time() - t0))]
    text = '\n'.join(out) + '\n'
    print(text, end='')
    if void:
        sys.exit('### A CONTROL OTHERWISE THAN WANTED -- THE BANK NOT WRITTEN')
    with io.open(BANK3, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    back = io.open(BANK3, encoding='utf-8').read()
    print('  written %s: %d lines, read back %s' % (rel3, back.count('\n'), 'EQUAL' if back == text else 'DIFFERS'))
    return 0 if found == len(ASK3) else 2


def s51_row(h):
    return ('| `%s` | %s | `READ-AT-CONTENT (NAVIGATOR-SIDE)` — %s (relay `data/b776_sources.txt`, SRC-51, amendment 1 to `(R386)`); the author’s file as '
            'b776 found it: %s bytes, sha256 `%s` |' % (S51_KEY, _cell(S51_WORK), _cell(S51_READ), format(ASK3[0][2], ','), h))


def amend1(mode):
    K, _SC, _PS, _C = _imports()
    utc = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    F3, c3 = _found(BANK3) if os.path.exists(BANK3) else ({}, (0, -1))
    f = F3.get(('SRC-51', 1))
    pp = K.PP
    pp_head = subprocess.run(['git', '-C', pp, 'rev-parse', 'HEAD'], capture_output=True).stdout.decode().strip()
    base_b = subprocess.run(['git', '-C', pp, 'show', 'HEAD:' + BIB], capture_output=True).stdout
    work_b = open(os.path.join(pp, BIB), 'rb').read()
    base = base_b.decode('utf-8')
    BL = base.split(NL)
    last = [l for l in BL if l.strip()][-1]
    held = [i for i, l in enumerate(BL, 1) if l.startswith('| `%s` |' % S51_KEY)]
    # ### the file read again at the place's top level, or at its depth by the walk where it is not at the top
    again = None
    if f:
        root, _how = root_folder()
        cands = []
        with os.scandir(root) as it:
            for e in it:
                try:
                    if e.is_file(follow_symlinks=False) and e.stat(follow_symlinks=False).st_size == f[0]:
                        cands.append(e.path)
                except OSError:
                    continue
        if not cands:
            cands = walk_sizes(root, {f[0]})[0].get(f[0], [])
        again = any(sha(p) == f[1] for p in cands)
    row = s51_row(f[1]) if f else None
    new_b = (base + row + NL).encode('utf-8') if row else None
    sb = io.open(SBANK, encoding='utf-8').read()
    ctl = [('amendment 1 (i) read once in the words bank (data/b776_author_words_preseal.txt)', _words_has_amendment()),
           ('the third form`s controls %d of %d' % c3, c3[0] == c3[1] == 5),
           ('SRC-51 FOUND at 892,352 bytes, its sha256 opening 94378db3bba5d58f (data/b776_sources_find_3.txt)',
            bool(f) and f[0] == ASK3[0][2] and f[1].startswith(ASK3[0][3])),
           ('the file read again, its digest equal', again is True),
           ('BIBLIOGRAPHY.md`s working file equal to its blob at the papers` HEAD %s' % pp_head[:8], work_b == base_b and b'\r' not in base_b),
           ('its last row section 8`s last, `MattuckTate1958` ([B2]), the file ending in a newline', last.startswith(MATTUCK_ROW) and base.endswith(NL)),
           ('`Stark1975` held once above, at :%s, TITLE-UNVERIFIED' % (held[0] if held else '-'),
            len(held) == 1 and 'TITLE-UNVERIFIED' in BL[held[0] - 1]),
           ('the new row: three cells, its backticks paired, no unescaped pipe inside a cell',
            bool(row) and row.count('`') % 2 == 0 and len(re.findall(r'(?<!\\)\|', row)) == 4),
           ('the new file the old with one row appended, nothing above it changed', bool(new_b) and new_b.startswith(base_b) and new_b[len(base_b):].count(b'\n') == 1),
           ('the sources bank`s last line its verdict, no amendment section yet', sb.rstrip(NL).split(NL)[-1].startswith('### ### **SOURCES BANKED:') and 'AMENDMENT 1' not in sb)]
    ok = all(v for _w, v in ctl)
    out = ['', '## AMENDMENT 1 TO (R386), (i), BY THE AUTHOR`S WORD ON QUESTION 3 (data/b776_author_words_preseal.txt :21-:28): SRC-51 ENTERED BY ITS BYTES (%s; the papers` HEAD %s before the write)' % (utc, pp_head[:8]),
           '### written by tools/b776_sources.py amend1, committed before its run; the controls:']
    out += ['  %-150s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED') for w, v in ctl]
    if f:
        out.append('  SRC-51 | file 1 | %s bytes | %s | modified %s | %s | %s | 2026-12-03 | `%s` held above (:%d, TITLE-UNVERIFIED) | BIBLIOGRAPHY.md :%d' % (
            format(f[0], ','), f[1], f[2], 'READ AGAIN EQUAL' if again else 'READ AGAIN OTHERWISE', S51_READ + '.', S51_KEY, held[0] if held else 0,
            base.count(NL) + 1))
    v = ('### ### **AMENDMENT 1 (i): SRC-51 %s ; BIBLIOGRAPHY.md %d TO %d LINES, SECTION 8 ROWS 53 (`Stark1975` A SECOND ROW) ; (ii) %s ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        'FOUND AND ENTERED' if f else 'NOT FOUND', base.count(NL), base.count(NL) + 1, 'APPLIES: KEY S13.2 IN S13.1`S PLACE' if f else 'DOES NOT APPLY: S13.1 STAYS RETURNED',
        sum(1 for _w, x in ctl if x), len(ctl), ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD, NOTHING WRITTEN'))
    out.append(v)
    print(NL.join(out))
    if row:
        print('  the row, for the read:')
        print('    ' + row)
    if mode == 'dry' or not ok:
        return 0 if ok else 1
    with open(os.path.join(pp, BIB), 'wb') as fh:
        fh.write(new_b)
    back = open(os.path.join(pp, BIB), 'rb').read()
    with io.open(SBANK, 'a', encoding='utf-8', newline='\n') as fh:
        fh.write(NL.join(out) + NL)
    j = json.load(io.open(SJSON, encoding='utf-8'))
    j['amendment_1'] = dict(at=utc, row='SRC-51', file=1, bytes=f[0], sha256=f[1], modified=f[2], read_again=again, read=S51_READ + '.',
                            key=S51_KEY, held_at=held[0], bib_line=base.count(NL) + 1, bib_bytes=len(new_b), bib_sha256=_sha_b(new_b))
    with open(SJSON + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(j, indent=1, ensure_ascii=False) + NL)
    os.replace(SJSON + '.tmp', SJSON)
    print('  written BIBLIOGRAPHY.md: %d bytes, sha256 %s, read back %s ; appended data/b776_sources.txt ; data/b776_sources.json its key amendment_1' % (
        len(back), _sha_b(back)[:16], 'EQUAL' if back == new_b else 'DIFFERS'))
    return 0 if back == new_b else 1


def main(argv):
    if len(argv) == 3 and argv[1] in ('bank', 'frame', 'amend1') and argv[2] in ('dry', 'write'):
        return bank(argv[2]) if argv[1] == 'bank' else (frame(argv[2]) if argv[1] == 'frame' else amend1(argv[2]))
    if len(argv) != 2 or argv[1] not in ('find', 'find2', 'find3'):
        sys.exit('### usage: python -X utf8 -u tools/b776_sources.py find|find2|find3|bank dry|bank write|frame dry|frame write|amend1 dry|amend1 write')
    if argv[1] == 'find3':
        return find3()
    if argv[1] == 'find2':
        return find2()
    return find()


if __name__ == '__main__':
    sys.exit(main(sys.argv))
