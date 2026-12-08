# -*- coding: utf-8 -*-
"""tools/b786_sources.py -- b786, (R396)(4): THE SOURCE ROWS b785 HELD TO THE AUTHOR'S HAND, [SR-2] AND [SR-4] OF (R395)'S BLOCK [S], each
found by size and digest at the place the author's fetches land, printed FOUND or NOT ENTERED; each FOUND file staged for the seat's own
read at the place its row names. tools/b785_sources.py's finder under this act's name, written from b785's copy at the relay's HEAD by
scratch mk_src786.py: its rows read from b785's texts bank (data/b785_texts.txt, block [S], :8 and :10), [SR-2] AND [SR-4] alone, and
[SR-2]'s size taken as (R396)(4) restates it, 261,932 bytes, its digest as the row gives it ((R396) part 3, (ck)); [SR-4] as its row gives it.

Usage:
  python -X utf8 -u tools/b786_sources.py find         (4): walks the account's downloads folder once (every depth, by os.scandir, each
                                                        size from the folder's listing), reads the sha256 of each file of an asked size, and
                                                        prints each asked file FOUND (one distinct digest opening as given) or NOT ENTERED with
                                                        its reason. Writes data/b786_sources_find.txt, refused where it stands.
  python -X utf8 -u tools/b786_sources.py stage <dir>  copies each FOUND file (by the find bank's full sha256, the walk run again) into <dir>,
                                                        which must exist and be empty and stand outside the relay, as sr<row>_<file>.<ext>, the
                                                        extension from the file's opening bytes; each copy's sha256 read back. Writes nothing in
                                                        the relay. The seat reads the copies there, at the places each row names.

Controls (each run of find, before any verdict is trusted): this delivery's part 1 asked by its size and digest (21478 bytes,
98f21eedf70040ac), named by the author's word and found at step zero, wanted FOUND (the walk reaches the place); one planted ask, the part's
size with the digest opening 00000000, wanted NOT ENTERED; and [SR-2] at the size b785's row gave (245,114 bytes) with its digest, wanted
NOT ENTERED (the size's correction is what finds it). A control otherwise than wanted: every verdict VOID, the bank not written.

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
FERRY = os.path.join(D, 'b785_texts.txt')   # ### b786: b785's texts bank, its block [S] ((R396)(4): "stand as written there")
FERRY_SHA = 'e72e061de5535565'
BANK = os.path.join(D, 'b786_sources_find.txt')
PARTS = (('part 1', 21478, '98f21eedf70040ac'),)
PLANT = ('planted', 21478, '00000000')
OLD = ('SR-2 old', 245114, '4c8ab1344d6280fb')   # ### b786: [SR-2] at b785's size, wanted NOT ENTERED
SIZE_NOW = {'SR-2': 261932}   # ### (R396)(4): "save that [SR-2]'s file is 261,932 bytes, its digest as the row gives it"
FILE_RX = re.compile(r'([\d,]+) bytes, sha256 opening ([0-9a-f]{8,64})\b')
ROWS = ['SR-2', 'SR-4']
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
    """the ferry's [S] rows: (label, text, line)."""
    L = io.open(FERRY, encoding='utf-8').read().replace('\r', '').split(NL)
    src, where = [], None
    for i, l in enumerate(L, 1):
        if l.startswith('---- ['):
            where = l[6:l.index(']')]
            continue
        if where == 'S':
            m = re.match(r'^\[(SR-\d+)\]\s+(.*)$', l)
            if m and m.group(1) in ROWS:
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
    fsha = hashlib.sha256(open(FERRY, 'rb').read()).hexdigest()
    src = blocks()
    labs = [l for l, _t, _i in src]
    if labs != ROWS:
        sys.exit('### THE TEXTS BANK`S [S] ROWS ARE NOT SR-2 AND SR-4 IN ORDER (%s) -- NOTHING WRITTEN' % labs)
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

    out = ['b786 -- (R396)(4): THE SOURCE ROWS [SR-2] AND [SR-4] FOUND BY SIZE AND DIGEST, EACH FOUND OR NOT ENTERED (%s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           '### written by tools/b786_sources.py find, committed before its run. The place: the account`s downloads folder, resolved by %s, walked once' % how,
           '### at every depth by os.scandir (%d files); a file asked by its size and the opening of its sha256 as block [S] gives them, [SR-2] at (4)`s' % nfiles,
           '### size (the texts bank`s sha256 %s, wanted %s). No folder name, file name or path printed: a candidate by its depth, its modification time (UTC) and its sha256.' % (fsha[:16], FERRY_SHA),
           '### rows: the row | the file`s number in the row | size | the opening given | VERDICT | the full sha256 | how', '',
           '## THE CONTROLS (part 1 of the delivery, wanted FOUND; one planted ask, the part`s size with a digest opening 00000000, wanted NOT ENTERED; [SR-2] at b785`s size, wanted NOT ENTERED)']
    ctl_ok = 0
    for n, _k, z, w in ctl:
        v, h, how_ = verdict(z, w)
        want = 'NOT ENTERED' if n in ('planted', OLD[0]) else 'FOUND'
        ctl_ok += (v == want)
        out.append('  %-8s | %s bytes | %s | %s, wanted %s -- %s | %s | %s' % (n, format(z, ','), w, v, want, 'AS WANTED' if v == want else 'OTHERWISE', h or '-', how_))
    out += ['', '## THE [S] FILES ASKED (%d, from the %d rows SR-2 and SR-4)' % (len(asks), len(src))]
    found = {}
    for lab, k, z, w in asks:
        v, h, how_ = verdict(z, w)
        if v == 'FOUND':
            found.setdefault(lab, []).append(k)
        out.append('  %-5s | file %d | %s bytes | %s | %s | %s | %s' % (lab, k, format(z, ','), w, v, h or '-', how_))
    served = [lab for lab in ROWS if lab in found]
    out += ['', '## THE ROWS SERVED (a row is served where one of its files is FOUND): %s ; NOT SERVED: %s ; ROWS NAMING NO FILE: %s' % (
        ', '.join('%s (file %s)' % (l, ', '.join(str(x) for x in found[l])) for l in served) or 'NONE',
        ', '.join(l for l in ROWS if l not in found) or 'NONE', ', '.join(nofile) or 'NONE')]
    void = ctl_ok != len(ctl) or fsha[:16] != FERRY_SHA
    out += ['', '### ### **SOURCES: [S] ROWS %d ; FILES ASKED %d ; FOUND %d ; ROWS SERVED %d OF %d ; CONTROLS %d OF %d AS WANTED%s ; WALKED %d FILES ; %d s.**' % (
        len(src), len(asks), sum(len(v) for v in found.values()), len(served), len(src), ctl_ok, len(ctl),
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
    except ValueError:   # ### b785 (the Edit tool, after the first stage run stopped here, nothing copied): another drive stands outside the relay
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
        sys.exit('usage: tools/b786_sources.py find | stage <dir>')
    return find()


if __name__ == '__main__':
    sys.exit(main(sys.argv))
