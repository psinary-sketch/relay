# -*- coding: utf-8 -*-
"""tools/b778_sources.py -- b778, (R388)(3) and (5): the source files of part 3's block [SRC] (data/b778_texts.txt :3-:7) found by size
and digest at the place the author's fetches land, each row printed FOUND or NOT ENTERED; the files of block [SRC-N] (:9-:14) asked the
same way and printed apart, entering no bank ((5): "the closing names them once as received and not used"). b777's finder
(tools/b777_sources.py find, its walk by os.scandir) carried under this act's name, its rows read from part 3: [SRC] SRC-T1 to SRC-T3.

Usage:
  python -X utf8 -u tools/b778_sources.py find    step zero ((3)): reads the [SRC] rows SRC-T1 to SRC-T3; for each file a row names (its
                                                   size in bytes and the opening of its sha256) walks the account's downloads folder once
                                                   (every depth, by os.scandir, each size read from the folder's listing), reads the sha256
                                                   of each file of an asked size, and prints each file FOUND (one distinct digest opening as
                                                   given) or NOT ENTERED with its reason; then the [SRC-N] files the same way, apart; then
                                                   the rows of earlier banks part 3 :7 and its [MAP] name, each read at HEAD in
                                                   data/b776_sources.txt or data/b777_sources.txt. Writes data/b778_sources_find.txt,
                                                   refused where it stands.

Controls (each run, before any verdict is trusted): the delivery's three parts asked by their sizes and digests (part 1 15977 bytes,
7761fee120650515; part 2 18301, a1526498c74232a8; part 3 11667, 5349327a96eb8f19), named by the author's word and found at step zero
where the author's fetches land, each wanted FOUND (the positive control: the walk reaches the place); and one planted ask, part 1's size
with the digest opening 00000000, wanted NOT ENTERED (the matcher refuses a digest that does not open as given). A control otherwise than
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
PART3 = os.path.join(D, 'b778_texts.txt')
BANK = os.path.join(D, 'b778_sources_find.txt')
PARTS = (('part 1', 15977, '7761fee120650515'), ('part 2', 18301, 'a1526498c74232a8'), ('part 3', 11667, '5349327a96eb8f19'))
PLANT = ('planted', 15977, '00000000')
FILE_RX = re.compile(r'(\d+) bytes, ([0-9a-f]{8,64})\b')
# ### part 3 :7 ("ROWS OF EARLIER BANKS the keys rest on") and its [MAP] (:17-:19): b776's SRC-9, SRC-32, SRC-38 and SRC-46; b777's SRC-R9,
# ### SRC-R10, SRC-R23 and SRC-R26
EARLIER = (('data/b776_sources.txt', ('SRC-9', 'SRC-32', 'SRC-38', 'SRC-46')),
           ('data/b777_sources.txt', ('SRC-R9', 'SRC-R10', 'SRC-R23', 'SRC-R26')))
NL = '\n'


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


def blocks():
    """part 3's [SRC] rows (label, text, line) and [SRC-N] lines (n, text, line), each a row of two spaces."""
    L = io.open(PART3, encoding='utf-8').read().replace('\r', '').split(NL)
    src, srcn, where = [], [], None
    for i, l in enumerate(L, 1):
        if l.startswith('---- ['):
            where = l[6:l.index(']')]
            continue
        if where == 'SRC':
            m = re.match(r'^  (SRC-T\d+)\s+(.*)$', l)
            if m:
                src.append((m.group(1), m.group(2), i))
        elif where == 'SRC-N' and l.startswith('  ') and l.strip():
            srcn.append(('N%d' % (len(srcn) + 1), l.strip(), i))
    return src, srcn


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


def head_text(path):
    r = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:%s' % path], capture_output=True)
    return r.stdout.decode('utf-8', 'replace').replace('\r', '') if r.returncode == 0 else None


def find():
    rel = os.path.relpath(BANK, ROOT).replace(os.sep, '/')
    if os.path.exists(BANK):
        sys.exit('### %s STANDS -- NOTHING WRITTEN (refused where the bank stands)' % rel)
    t0 = time.time()
    src, srcn = blocks()
    labs = [l for l, _t, _i in src]
    if labs != ['SRC-T%d' % k for k in range(1, 4)]:
        sys.exit('### PART 3`S [SRC] ROWS ARE NOT SRC-T1 TO SRC-T3 IN ORDER (%s) -- NOTHING WRITTEN' % labs)
    asks, nofile = [], []
    for lab, txt, _i in src:
        fs = FILE_RX.findall(txt)
        for k, (z, w) in enumerate(fs, 1):
            asks.append((lab, k, int(z), w))
        if not fs:
            nofile.append((lab, txt))
    asksn = []
    for n, txt, _i in srcn:
        for k, (z, w) in enumerate(FILE_RX.findall(txt), 1):
            asksn.append((n, k, int(z), w))
    ctl = [(n, 0, z, w) for n, z, w in PARTS] + [(PLANT[0], 0, PLANT[1], PLANT[2])]
    root, how = root_folder()
    if root is None:
        sys.exit('### THE DOWNLOADS FOLDER IS NOT FOUND (neither the known-folder entry nor the profile default) -- NOTHING WRITTEN')
    bysize, nfiles = walk_sizes(root, set(z for _l, _k, z, _w in asks + asksn + ctl))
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

    out = ['b778 -- (R388)(3), (5): THE SOURCE FILES OF PART 3`S BLOCK [SRC] FOUND BY SIZE AND DIGEST, EACH FOUND OR NOT ENTERED, AND THE FILES OF [SRC-N] APART (%s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           '### written by tools/b778_sources.py find, committed before its run. The place: the account`s downloads folder, resolved by %s, walked once' % how,
           '### at every depth by os.scandir (%d files); a file asked by its size and the opening of its sha256 as part 3 gives them. No folder name, file' % nfiles,
           '### name or path printed: a candidate by its depth, its modification time (UTC) and its sha256.',
           '### rows: the row | the file`s number in the row | size | the opening given | VERDICT | the full sha256 | how', '',
           '## THE CONTROLS (the delivery`s three parts, each wanted FOUND; one planted ask, part 1`s size with a digest opening 00000000, wanted NOT ENTERED)']
    ctl_ok = 0
    for n, _k, z, w in ctl:
        v, h, how_ = verdict(z, w)
        want = 'NOT ENTERED' if n == 'planted' else 'FOUND'
        ctl_ok += (v == want)
        out.append('  %-8s | %s bytes | %s | %s, wanted %s -- %s | %s | %s' % (n, format(z, ','), w, v, want, 'AS WANTED' if v == want else 'OTHERWISE', h or '-', how_))
    out += ['', '## THE [SRC] FILES ASKED (%d, from the %d rows SRC-T1 to SRC-T3)' % (len(asks), len(src))]
    found = ne = 0
    for lab, k, z, w in asks:
        v, h, how_ = verdict(z, w)
        found += (v == 'FOUND')
        ne += (v != 'FOUND')
        out.append('  %-7s | file %d | %s bytes | %s | %s | %s | %s' % (lab, k, format(z, ','), w, v, h or '-', how_))
    out += ['', '## THE [SRC] ROWS THAT NAME NO FILE: %s' % (' ; '.join('%s (%s)' % (l, t[:90]) for l, t in nofile) or 'NONE')]
    out += ['', '## THE [SRC-N] FILES, RECEIVED AND NOT USED AS SOURCES, ASKED APART (%d files on %d lines); they enter no bank ((5))' % (len(asksn), len(srcn))]
    foundn = 0
    for n, k, z, w in asksn:
        v, h, how_ = verdict(z, w)
        foundn += (v == 'FOUND')
        out.append('  %-7s | file %d | %s bytes | %s | %s | %s | %s' % (n, k, format(z, ','), w, 'RECEIVED' if v == 'FOUND' else 'NOT FOUND', h or '-', how_))
    out += ['', '## THE ROWS OF EARLIER BANKS PART 3 :7 AND ITS [MAP] NAME, EACH READ AT HEAD IN ITS BANK']
    held = asked = 0
    for bank_, labs_ in EARLIER:
        bt = head_text(bank_) or ''
        for lab in labs_:
            asked += 1
            ks = [i for i, l in enumerate(bt.split(NL), 1) if re.match(r'^  %s\s+\|' % re.escape(lab), l)]
            held += bool(ks)
            out.append('  %-7s | %s | %s' % (lab, bank_, ('ROW AT %s' % ', '.join(':%d' % k for k in ks)) if ks else 'NOT IN THE BANK'))
    void = ctl_ok != len(ctl)
    out += ['', '### ### **SOURCES: [SRC] ROWS %d ; FILES ASKED %d ; FOUND %d ; NOT ENTERED %d ; ROWS NAMING NO FILE %d ; [SRC-N] FILES %d, RECEIVED %d ; EARLIER ROWS %d OF %d IN THEIR BANKS ; CONTROLS %d OF %d AS WANTED%s ; WALKED %d FILES ; %d s.**' % (
        len(src), len(asks), found, ne, len(nofile), len(asksn), foundn, held, asked, ctl_ok, len(ctl),
        ' -- EVERY VERDICT VOID' if void else '', nfiles, round(time.time() - t0))]
    text = NL.join(out) + NL
    print(text, end='')
    if void:
        sys.exit('### A CONTROL OTHERWISE THAN WANTED -- THE BANK NOT WRITTEN')
    with io.open(BANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    back = io.open(BANK, encoding='utf-8').read()
    print('  written %s: %d lines, read back %s' % (rel, back.count(NL), 'EQUAL' if back == text else 'DIFFERS'))
    return 0 if not ne else 2


def main(argv):
    if len(argv) != 2 or argv[1] != 'find':
        print(__doc__)
        return 1
    return find()


if __name__ == '__main__':
    sys.exit(main(sys.argv))
