# -*- coding: utf-8 -*-
"""tools/b792_sources.py -- b792, (R402)(4): THE NINETEEN SOURCE ROWS [SR-10] TO [SR-16] AND [SR-25] TO [SR-35] OF PART 3, each file found
by size and digest at the place the author's fetches land, printed FOUND or NOT ENTERED; each FOUND file staged for the seat's own read at
the place its row names. tools/b790_sources.py's finder under this act's name, its rows read from this act's texts bank (data/b792_texts.txt,
blocks [A], [C], [G], [K], [L], [M] and [O], each row a line opening "[SR-nn] "). The finder looks once ((4)).

CHANGED FROM b790's, each for this act's part: (a) one texts bank, its sha256 pinned; the nineteen rows in part 3's order. (b) THE FILE
PATTERN: a row gives a file as "<size> bytes, sha256 opening <hex>" or, at [SR-25] and at [SR-14]'s second copy, "<size> bytes, <hex>";
both read, the hex at least 16 characters. (c) THE ROWS WITH NO FILE ((4)): [SR-32] names a web site and [SR-35] page images; each is
ENTERED AS A ROW WITH NO FILE whatever the walk finds. [SR-35] names one file beside its pages, the book's front matter (1,437,125 bytes);
it is asked and printed and decides nothing. (d) THE CONTROLS: the delivery's zip, named by the author's word (85,200 bytes,
998d3ff7a4267638), wanted FOUND; one planted ask, the zip's size with the digest opening 0000000000000000, wanted NOT ENTERED; [SR-10]'s
size with the digest opening 0000000000000000, wanted NOT ENTERED (a size alone finds nothing).

Usage:
  python -X utf8 -u tools/b792_sources.py find         (4): walks the account's downloads folder once (every depth, by os.scandir, each
                                                        size from the folder's listing), reads the sha256 of each file of an asked size, and
                                                        prints each asked file FOUND (one distinct digest opening as given) or NOT ENTERED with
                                                        its reason. Writes data/b792_sources_find.txt, refused where it stands.
  python -X utf8 -u tools/b792_sources.py stage <dir>  copies each FOUND file (by the find bank's full sha256, the walk run again) into <dir>,
                                                        which must exist and be empty and stand outside the relay, as sr<row>_<file>.<ext>, the
                                                        extension from the file's opening bytes; each copy's sha256 read back. Writes nothing in
                                                        the relay. The seat reads the copies there, at the places each row names.

A control otherwise than wanted: every verdict VOID, the bank not written.

NEVER a folder name, a file name or a path of the author's is printed or written: a candidate is named by its depth below the folder, its
modification time (UTC) and its full sha256. Nothing is moved or changed at the folder. No network read."""
import hashlib
import io
import os
import re
import shutil
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
TEXTS = ((os.path.join(D, 'b792_texts.txt'), '357ff386b7006296', ('SR-10', 'SR-11', 'SR-12', 'SR-13', 'SR-14', 'SR-15', 'SR-16', 'SR-25', 'SR-26', 'SR-27',
                                                                  'SR-28', 'SR-29', 'SR-30', 'SR-31', 'SR-32', 'SR-33', 'SR-34', 'SR-35')),)
FERRY_SHA = ' + '.join(w for _t, w, _r in TEXTS)
BANK = os.path.join(D, 'b792_sources_find.txt')
PARTS = (('the zip', 85200, '998d3ff7a4267638'),)
PLANT = ('planted', 85200, '0000000000000000')
OLD = ('SR-10 planted', 2033451, '0000000000000000')
SIZE_NOW = {}
FILE_RX = re.compile(r'([\d,]+) bytes, (?:sha256 opening )?([0-9a-f]{16,64})\b')
ROWS = list(TEXTS[0][2])
NO_FILE_ROWS = ('SR-32', 'SR-35')   # ### (R402)(4): "each is entered as its row says it, a row that says no file was read"
BLOCKS = ('A', 'C', 'G', 'K', 'L', 'M', 'O')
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
    """the texts bank's rows it is asked for, in ROWS order: (label, text, line)."""
    src = []
    for path, _w, want in TEXTS:
        L = io.open(path, encoding='utf-8').read().replace('\r', '').split(NL)
        where = None
        for i, l in enumerate(L, 1):
            if l.startswith('---- ['):
                where = l[6:l.index(']')]
                continue
            if where in BLOCKS:
                m = re.match(r'^\[(SR-\d+)\]\s+(.*)$', l)
                if m and m.group(1) in want:
                    src.append((m.group(1), m.group(2), i))
    return src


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


def asks_of(src):
    asks = []
    for lab, txt, _i in src:
        for k, (z, w) in enumerate(FILE_RX.findall(txt), 1):
            asks.append((lab, k, SIZE_NOW.get(lab, int(z.replace(',', ''))), w))
    return asks


def find():
    rel = os.path.relpath(BANK, ROOT).replace(os.sep, '/')
    if os.path.exists(BANK):
        sys.exit('### %s STANDS -- NOTHING WRITTEN (refused where the bank stands)' % rel)
    t0 = time.time()
    fsha = ' + '.join(hashlib.sha256(open(t, 'rb').read()).hexdigest()[:16] for t, _w, _r in TEXTS)
    src = blocks()
    labs = [l for l, _t, _i in src]
    if labs != ROWS:
        sys.exit('### THE TEXTS BANK`S ROWS ARE NOT THE NINETEEN IN ORDER (%s) -- NOTHING WRITTEN' % labs)
    asks = asks_of(src)
    nofile = [lab for lab, txt, _i in src if not FILE_RX.search(txt)]
    ctl = [(n, 0, z, w) for n, z, w in PARTS] + [(PLANT[0], 0, PLANT[1], PLANT[2]), (OLD[0], 0, OLD[1], OLD[2])]
    root, how = root_folder()
    if root is None:
        sys.exit('### THE DOWNLOADS FOLDER IS NOT FOUND (neither the known-folder entry nor the profile default) -- NOTHING WRITTEN')
    bysize, nfiles = walk_sizes(root, set(z for _l, _k, z, _w in asks + ctl))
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

    out = ['b792 -- (R402)(4): THE NINETEEN SOURCE ROWS FOUND BY SIZE AND DIGEST, EACH FILE FOUND OR NOT ENTERED (%s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           '### written by tools/b792_sources.py find, committed before its run. The place: the account`s downloads folder, resolved by %s, walked once' % how,
           '### at every depth by os.scandir (%d files); a file asked by its size and the opening of its sha256 as part 3`s row gives them (the texts bank`s' % nfiles,
           '### sha256 %s, wanted %s). No folder name, file name or path printed: a candidate by its depth, its modification time (UTC) and its sha256.' % (fsha, FERRY_SHA),
           '### rows: the row | the file`s number in the row | size | the opening given | VERDICT | the full sha256 | how', '',
           '## THE CONTROLS (the delivery`s zip, wanted FOUND; one planted ask, the zip`s size with a digest opening 0000000000000000, wanted NOT ENTERED; [SR-10]`s size with a digest opening 0000000000000000, wanted NOT ENTERED)']
    ctl_ok = 0
    for n, _k, z, w in ctl:
        v, h, how_ = verdict(z, w)
        want = 'NOT ENTERED' if n in ('planted', OLD[0]) else 'FOUND'
        ctl_ok += (v == want)
        out.append('  %-13s | %s bytes | %s | %s, wanted %s -- %s | %s | %s' % (n, format(z, ','), w, v, want, 'AS WANTED' if v == want else 'OTHERWISE', h or '-', how_))
    out += ['', '## THE FILES ASKED (%d, from the %d rows of part 3)' % (len(asks), len(src))]
    found = {}
    for lab, k, z, w in asks:
        v, h, how_ = verdict(z, w)
        if v == 'FOUND':
            found.setdefault(lab, []).append(k)
        out.append('  %-5s | file %d | %s bytes | %s | %s | %s | %s' % (lab, k, format(z, ','), w, v, h or '-', how_))
    disp = []
    for lab in ROWS:
        if lab in NO_FILE_ROWS:
            d = 'ENTERED AS A ROW WITH NO FILE ((4))' + (' -- its front-matter file %s, deciding nothing' % ('FOUND' if lab in found else 'NOT FOUND') if lab == 'SR-35' else '')
        elif lab in found:
            d = 'ENTERED (file %s FOUND)' % ', '.join(str(x) for x in found[lab])
        else:
            d = 'NOT FOUND'
        disp.append((lab, d))
    out += ['', '## THE NINETEEN ROWS, EACH ITS DISPOSITION BY (4) (a row with a file is ENTERED where one of its files is FOUND; [SR-32] and [SR-35] ENTERED AS A ROW WITH NO FILE)']
    out += ['  %-5s | %s' % (l, d) for l, d in disp]
    n_ent = sum(1 for _l, d in disp if d.startswith('ENTERED ('))
    n_nof = sum(1 for _l, d in disp if d.startswith('ENTERED AS A ROW'))
    n_nf = sum(1 for _l, d in disp if d == 'NOT FOUND')
    void = ctl_ok != len(ctl) or fsha != FERRY_SHA
    out += ['', '### ### **SOURCES: ROWS %d ; FILES ASKED %d ; FOUND %d ; ENTERED %d ; ENTERED AS A ROW WITH NO FILE %d ; NOT FOUND %d%s ; ROWS NAMING NO FILE BY THE PATTERN: %s ; CONTROLS %d OF %d AS WANTED%s ; WALKED %d FILES ; %d s.**' % (
        len(src), len(asks), sum(len(v) for v in found.values()), n_ent, n_nof, n_nf,
        (' (' + ', '.join(l for l, d in disp if d == 'NOT FOUND') + ')') if n_nf else '', ', '.join(nofile) or 'NONE', ctl_ok, len(ctl),
        ' -- EVERY VERDICT VOID' if void else '', nfiles, round(time.time() - t0))]
    text = NL.join(out) + NL
    print(text, end='')
    if void:
        sys.exit('### A CONTROL OTHERWISE THAN WANTED -- THE BANK NOT WRITTEN')
    with io.open(BANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    back = io.open(BANK, encoding='utf-8').read()
    print('  written %s: %d lines, read back %s' % (rel, back.count(NL), 'EQUAL' if back == text else 'DIFFERS'))
    return 0


def _ext(p):
    with open(p, 'rb') as f:
        b = f.read(16)
    for sig, e in ((b'%PDF', 'pdf'), (b'\x89PNG', 'png'), (b'\xff\xd8\xff', 'jpg'), (b'GIF8', 'gif'), (b'RIFF', 'webp'), (b'PK\x03\x04', 'zip')):
        if b.startswith(sig):
            return e
    try:
        open(p, encoding='utf-8').read(4096)
        return 'txt'
    except UnicodeDecodeError:
        return 'bin'


def stage(dst):
    """each FOUND file of the find bank copied into dst by its full sha256 (the walk run again), each copy's digest read back."""
    dst = os.path.abspath(dst)
    if not os.path.isdir(dst) or os.listdir(dst):
        sys.exit('### THE STAGE FOLDER MUST EXIST AND BE EMPTY -- NOTHING COPIED')
    try:
        inside = os.path.commonpath([dst, ROOT]) == ROOT
    except ValueError:
        inside = False
    if inside:
        sys.exit('### THE STAGE FOLDER STANDS INSIDE THE RELAY -- NOTHING COPIED')
    t = io.open(BANK, encoding='utf-8').read()
    want = [(m.group(1), int(m.group(2)), int(m.group(3).replace(',', '')), m.group(4)) for m in
            re.finditer(r'^  (SR-\d+)\s*\| file (\d+) \| ([\d,]+) bytes \| [0-9a-f]+ \| FOUND \| ([0-9a-f]{64}) \|', t, re.M)]
    root, _how = root_folder()
    bysize, _n = walk_sizes(root, set(z for _l, _k, z, _h in want))
    for lab, k, z, h in want:
        src = [p for p in bysize.get(z, []) if sha(p) == h]
        if not src:
            print('  %-5s file %d | %s bytes | NOT FOUND AGAIN -- NOT STAGED' % (lab, k, format(z, ',')))
            continue
        name = 'sr%s_%d.%s' % (lab.split('-')[1], k, _ext(src[0]))
        out = os.path.join(dst, name)
        shutil.copyfile(src[0], out)
        print('  %-5s file %d | %s bytes | staged as %s | read back %s' % (lab, k, format(z, ','), name, 'EQUAL' if sha(out) == h else 'DIFFERS'))
    return 0


def main(argv):
    if len(argv) == 3 and argv[1] == 'stage':
        return stage(argv[2])
    if len(argv) != 2 or argv[1] != 'find':
        sys.exit('usage: tools/b792_sources.py find | stage <dir>')
    return find()


if __name__ == '__main__':
    sys.exit(main(sys.argv))
