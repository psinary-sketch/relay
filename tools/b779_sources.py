# -*- coding: utf-8 -*-
"""tools/b779_sources.py -- b779, (R389)(3) and (6): the source files of part 3's block [SRC] (data/b779_texts.txt :3-:22) found by size
and digest at the place the author's fetches land, each row printed FOUND or NOT ENTERED; the files of block [SRC-N] (:24-:29) asked the
same way and printed apart, entering no bank ((6): "the closing names them once as received and not used"); a file of [SRC-N] named by
its digest's opening alone, with no size, is printed as named and not asked. b778's finder (tools/b778_sources.py find, its walk by
os.scandir) carried under this act's name, its rows read from part 3: [SRC] SRC-U1 to SRC-U18.

Usage:
  python -X utf8 -u tools/b779_sources.py find    step zero ((3)): reads the [SRC] rows SRC-U1 to SRC-U18; for each file a row names (its
                                                   size in bytes and the opening of its sha256) walks the account's downloads folder once
                                                   (every depth, by os.scandir, each size read from the folder's listing), reads the sha256
                                                   of each file of an asked size, and prints each file FOUND (one distinct digest opening as
                                                   given) or NOT ENTERED with its reason; then the [SRC-N] files the same way, apart; then
                                                   the rows of earlier banks part 3 :22 names, each read at HEAD in data/b776_sources.txt or
                                                   data/b778_sources.txt. Writes data/b779_sources_find.txt, refused where it stands.
  python -X utf8 -u tools/b779_sources.py bank dry|write    Component 1 ((6)): NOT YET WRITTEN FOR THIS ACT; refuses until a later version,
                                                   committed before its run, writes it.

Controls (each run, before any verdict is trusted): the delivery's three parts asked by their sizes and digests (part 1 20033 bytes,
77b8a7ab7b29d7a7; part 2 110507, da59ee6e38914976; part 3 28497, 842931165ca6dcec), named by the author's word and found at step zero
where the author's fetches land, each wanted FOUND (the positive control: the walk reaches the place); and one planted ask, part 1's size
with the digest opening 00000000, wanted NOT ENTERED (the matcher refuses a digest that does not open as given). A control otherwise than
wanted: every verdict of the run VOID, the bank not written.

NEVER a folder name, a file name or a path is printed or written: a candidate is named by its depth below the folder, its modification
time (UTC) and its full sha256. Nothing is copied, moved or changed at the folder, and no file is opened beyond the read of its digest:
no page of a source is printed (three of them carry a person's contact details, part 3 :12, :15, :19). No network read."""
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
PART3 = os.path.join(D, 'b779_texts.txt')
BANK = os.path.join(D, 'b779_sources_find.txt')
PARTS = (('part 1', 20033, '77b8a7ab7b29d7a7'), ('part 2', 110507, 'da59ee6e38914976'), ('part 3', 28497, '842931165ca6dcec'))
PLANT = ('planted', 20033, '00000000')
FILE_RX = re.compile(r'(\d+) bytes, ([0-9a-f]{8,64})\b')
# ### part 3 :22 ("ROWS OF EARLIER BANKS the keys rest on") and its [MAP] (:32-:38): b776's SRC-30, SRC-39, SRC-28, SRC-32 and SRC-12; b778's
# ### SRC-T1
EARLIER = (('data/b776_sources.txt', ('SRC-30', 'SRC-39', 'SRC-28', 'SRC-32', 'SRC-12')),
           ('data/b778_sources.txt', ('SRC-T1',)))
NOSIZE_RX = re.compile(r'(?<![\d,] bytes, )\b([0-9a-f]{8})\b')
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
            m = re.match(r'^  (SRC-U\d+)\s+(.*)$', l)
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
    if labs != ['SRC-U%d' % k for k in range(1, 19)]:
        sys.exit('### PART 3`S [SRC] ROWS ARE NOT SRC-U1 TO SRC-U18 IN ORDER (%s) -- NOTHING WRITTEN' % labs)
    asks, nofile = [], []
    for lab, txt, _i in src:
        fs = FILE_RX.findall(txt)
        for k, (z, w) in enumerate(fs, 1):
            asks.append((lab, k, int(z), w))
        if not fs:
            nofile.append((lab, txt))
    asksn, nosize = [], []
    for n, txt, _i in srcn:
        for k, (z, w) in enumerate(FILE_RX.findall(txt), 1):
            asksn.append((n, k, int(z), w))
        sized = set(w for _z, w in FILE_RX.findall(txt))
        nosize += [(n, w) for w in NOSIZE_RX.findall(txt) if w not in sized and not any(s.startswith(w) for s in sized)]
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

    out = ['b779 -- (R389)(3), (6): THE SOURCE FILES OF PART 3`S BLOCK [SRC] FOUND BY SIZE AND DIGEST, EACH FOUND OR NOT ENTERED, AND THE FILES OF [SRC-N] APART (%s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           '### written by tools/b779_sources.py find, committed before its run. The place: the account`s downloads folder, resolved by %s, walked once' % how,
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
    out += ['', '## THE [SRC] FILES ASKED (%d, from the %d rows SRC-U1 to SRC-U18)' % (len(asks), len(src))]
    found = ne = 0
    for lab, k, z, w in asks:
        v, h, how_ = verdict(z, w)
        found += (v == 'FOUND')
        ne += (v != 'FOUND')
        out.append('  %-7s | file %d | %s bytes | %s | %s | %s | %s' % (lab, k, format(z, ','), w, v, h or '-', how_))
    out += ['', '## THE [SRC] ROWS THAT NAME NO FILE: %s' % (' ; '.join('%s (%s)' % (l, t[:90]) for l, t in nofile) or 'NONE')]
    out += ['', '## THE [SRC-N] FILES, RECEIVED AND NOT USED AS SOURCES, ASKED APART (%d files on %d lines, each with its size); they enter no bank ((6))' % (len(asksn), len(srcn))]
    foundn = 0
    for n, k, z, w in asksn:
        v, h, how_ = verdict(z, w)
        foundn += (v == 'FOUND')
        out.append('  %-7s | file %d | %s bytes | %s | %s | %s | %s' % (n, k, format(z, ','), w, 'RECEIVED' if v == 'FOUND' else 'NOT FOUND', h or '-', how_))
    out += ['', '## THE [SRC-N] FILES NAMED BY THE OPENING OF THEIR DIGEST ALONE, WITH NO SIZE, NOT ASKED: %d -- %s' % (len(nosize), ' ; '.join('%s %s' % x for x in nosize) or 'NONE')]
    out += ['', '## THE ROWS OF EARLIER BANKS PART 3 :22 AND ITS [MAP] NAME, EACH READ AT HEAD IN ITS BANK']
    held = asked = 0
    for bank_, labs_ in EARLIER:
        bt = head_text(bank_) or ''
        for lab in labs_:
            asked += 1
            ks = [i for i, l in enumerate(bt.split(NL), 1) if re.match(r'^  %s\s+\|' % re.escape(lab), l)]
            held += bool(ks)
            out.append('  %-7s | %s | %s' % (lab, bank_, ('ROW AT %s' % ', '.join(':%d' % k for k in ks)) if ks else 'NOT IN THE BANK'))
    void = ctl_ok != len(ctl)
    # ### b779 step zero (the Edit tool): the foot's count of the [SRC-N] files named with no size joined inside the format, its first
    # ### run at relay 77b0fbf3 having stopped here (the format applied to the string's last piece alone), the bank not written
    out += ['', ('### ### **SOURCES: [SRC] ROWS %d ; FILES ASKED %d ; FOUND %d ; NOT ENTERED %d ; ROWS NAMING NO FILE %d ; [SRC-N] FILES %d, RECEIVED %d, NAMED WITH NO SIZE ' + str(len(nosize)) + ' ; EARLIER ROWS %d OF %d IN THEIR BANKS ; CONTROLS %d OF %d AS WANTED%s ; WALKED %d FILES ; %d s.**') % (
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


def bank(mode):
    """(R389)(6), Component 1: not yet written for this act."""
    sys.exit('### THE BANK ROUTE IS NOT YET WRITTEN FOR b779: a later version of this tool, committed before its run, writes it -- NOTHING WRITTEN')


def main(argv):
    if len(argv) == 3 and argv[1] == 'bank' and argv[2] in ('dry', 'write'):
        return bank(argv[2])
    if len(argv) != 2 or argv[1] != 'find':
        print(__doc__)
        return 1
    return find()


if __name__ == '__main__':
    sys.exit(main(sys.argv))
