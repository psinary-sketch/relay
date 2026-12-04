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


# ### (R388)(5), b778 Component 1: THE BANK ROUTE, b777's (tools/b777_sources.py bank) carried under this act's name, its rows read from
# ### part 3's [SRC] (data/b778_texts.txt :4-:6).
# ###   python -X utf8 -u tools/b778_sources.py bank dry|write
# ### Each FOUND row (data/b778_sources_find.txt) enters data/b778_sources.txt and .json with its size, its sha256, the places part 3 says were
# ### read and the dates; a work BIBLIOGRAPHY.md does not hold takes a row of a new section 10 at the file's end in section 9's form (key | work
# ### | grade); a work it holds takes a dated line below that table naming its entries by key and line, no earlier line rewritten, the ledger's
# ### old bytes a prefix of its new ((2)). Held or not by the seat's search at 55fb0177 over every line of the file, table rows, lists and
# ### prose alike (scratch bibheld778.py, 2026-12-04T16:4xZ): SRC-T2 by its arXiv number at :29, :48 and :297; SRC-T1 by Euler, E72,
# ### Enestrom, Variae, series infinitas, 1744 and 1737 (no line names the work; :322 names Euler's year in Apostol's entry); SRC-T3 by
# ### Hadamard and 1896 (no line names the work; :354 is de la Vallee Poussin's). The files of [SRC-N] enter neither bank. Each FOUND file is
# ### read again at the place's top level. Refused, nothing written, where a control reads otherwise or a bank stands.
SBANK, SJSON = os.path.join(D, 'b778_sources.txt'), os.path.join(D, 'b778_sources.json')
BIB = 'BIBLIOGRAPHY.md'
PART3_SHA = '5349327a96eb8f19'
# ### the key of each new work by the file's cite-key rule (BIBLIOGRAPHY.md :7): pre-arXiv items take an author-year key, the year the one
# ### the row gives (Euler's cover dated 1744; Hadamard's Bulletin of 1896)
KEYS = {'SRC-T1': 'Euler1744', 'SRC-T3': 'Hadamard1896'}
# ### the work BIBLIOGRAPHY.md holds at 55fb0177: row -> (its key, the lines holding it, what holds it there); each read again by the route
HELD = {'SRC-T2': ('2511.22755', (29, 48, 297), 'its entries')}
DATE = re.compile(r'\b(\d{1,2}) Dec\b')
HEAD10 = '## §10 — THE SOURCES READ AT THE NAVIGATOR’S SEAT FOR THE RULING OF THE CARRIED ITEMS, ENTERED BY THEIR BYTES *(added %s, b778)*'
PARA10 = ('*Entered under `(R388)`(5) (relay `data/b778_sources.txt`), in the form of §9: each work part 3 of the delivery of `(R388)` names in '
          'its block [SRC] that this file does not hold, read at the navigator’s seat and entered here by the sha256 of the author’s file as b778 '
          'found it where the author’s fetches land. A work this file holds already takes a dated line below the table, naming its entries by key '
          'and line; no line above is rewritten. The files of part 3’s block [SRC-N] enter no row. No entry above this section is edited.*')
TABLE10 = ['| key | work | grade in this corpus |', '|:--|:--|:--|']
DATED10 = '*The reads of works this file holds already, one dated line each, under `(R388)`(5):*'


def _found():
    """the finder's bank: {row: (size, sha256, depth, modified)}, its controls, the [SRC-N] files' sha256s."""
    t = io.open(BANK, encoding='utf-8').read()
    out = {}
    for m in re.finditer(r'^  (SRC-T\d+)\s*\| file 1 \| ([\d,]+) bytes \| [0-9a-f]+ \| FOUND \| ([0-9a-f]{64}) \| .*?depth (\d+), modified (\S+)$', t, re.M):
        out[m.group(1)] = (int(m.group(2).replace(',', '')), m.group(3), int(m.group(4)), m.group(5))
    c = re.search(r'CONTROLS (\d+) OF (\d+) AS WANTED', t)
    n = re.findall(r'^  N\d+\s*\| file \d+ \| [\d,]+ bytes \| [0-9a-f]+ \| RECEIVED \| ([0-9a-f]{64})', t, re.M)
    return out, ((int(c.group(1)), int(c.group(2))) if c else (0, -1)), n


def _cell(s):
    """a table cell: a backtick read as an apostrophe, a pipe escaped (b776's form)."""
    return s.replace('`', "'").replace('|', '\\|').strip()


def _split(txt):
    """a row's text: (the work, the places read, (size, opening)) about its file's sentence."""
    m = FILE_RX.search(txt)
    if not m:
        return txt.strip(), '', None
    return txt[:m.start()].strip().rstrip('.').strip(), txt[m.end():].strip().lstrip('.').strip(), (int(m.group(1)), m.group(2))


def _dates(read):
    """the dates a row gives ('n Dec'); every row of b778's [SRC] gives its own (part 3 :4-:6)."""
    return sorted(set('2026-12-%02d' % int(d) for d in DATE.findall(read))), 'the row'


def bank(mode):
    import hashlib as _h
    import json
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'standing'))
    import b778_worklist as K   # noqa: E402
    import b778_address_scan as SC   # noqa: E402
    import project_set as PS   # noqa: E402
    import card as C   # noqa: E402
    import hostmask as HM   # noqa: E402
    t0 = time.time()
    day, utc = time.strftime('%Y-%m-%d', time.gmtime()), time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    txb = open(PART3, 'rb').read()
    src, srcn = blocks()
    F, cf, nsha = _found()
    pp = K.PP
    pp_head = subprocess.run(['git', '-C', pp, 'rev-parse', 'HEAD'], capture_output=True).stdout.decode().strip()
    base_b = subprocess.run(['git', '-C', pp, 'show', 'HEAD:' + BIB], capture_output=True).stdout
    work_b = open(os.path.join(pp, BIB), 'rb').read()
    base = base_b.decode('utf-8')
    BL = base.split(NL)
    # ### each FOUND file read again at the place's top level
    root, _how = root_folder()
    sizes = set(v[0] for v in F.values())
    tops = {}
    with os.scandir(root) as it:
        for e in it:
            try:
                if e.is_file(follow_symlinks=False) and e.stat(follow_symlinks=False).st_size in sizes:
                    tops.setdefault(e.stat(follow_symlinks=False).st_size, []).append(e.path)
            except OSError:
                continue
    shas = dict((z, [sha(p) for p in ps]) for z, ps in tops.items())
    reread = dict((lab, v[1] in shas.get(v[0], [])) for lab, v in F.items())
    planted_reread = ('0' * 64) in shas.get(F['SRC-T1'][0], []) if 'SRC-T1' in F else True
    # ### THE ROWS
    rows = []
    for lab, txt, ln in src:
        work, read, asked = _split(txt)
        f = F.get(lab)
        ds, dhow = _dates(read)
        rows.append(dict(row=lab, line=ln, key=HELD[lab][0] if lab in HELD else KEYS.get(lab), held=lab in HELD,
                         held_lines=list(HELD[lab][1]) if lab in HELD else [], work=work, read=read, dates=ds, dates_from=dhow,
                         asked=list(asked) if asked else None, size=f[0] if f else None, sha256=f[1] if f else None,
                         depth=f[2] if f else None, modified=f[3] if f else None, reread=reread.get(lab)))
    lines, dated = [], []
    for r in rows:
        fl = 'the author’s file as b778 found it: %s bytes, sha256 `%s`' % (format(r['size'] or 0, ','), r['sha256'])
        cite = 'part 3 of `(R388)`, [SRC] %s; relay `data/b778_sources.txt`, %s' % (r['row'], r['row'])
        if r['held']:
            r['bib_text'] = '- **%s, b778, `(R388)`(5)** — `%s` (%s, %s), %s: read at the navigator’s seat, %s: %s (%s); %s.' % (
                day, r['key'], HELD[r['row']][2], ', '.join(':%d' % x for x in r['held_lines']), _cell(r['work']), ', '.join(r['dates']),
                _cell(r['read']).rstrip('.'), cite, fl)
            dated.append(r['bib_text'])
        else:
            r['bib_text'] = '| `%s` | %s | `READ-AT-CONTENT (NAVIGATOR-SIDE)` — %s (%s); %s |' % (
                r['key'], _cell(r['work']), _cell(r['read']).rstrip('.'), cite, fl)
            lines.append(r['bib_text'])
    app = ['---', '', HEAD10 % day, '', PARA10, ''] + TABLE10 + lines + ['', DATED10, ''] + dated
    text = NL.join(app)
    new = base + NL + text + NL
    NLs = new.split(NL)
    nb = len(BL) - 1
    for r in rows:
        r['bib_line'] = NLs.index(r['bib_text'], nb) + 1 if r['bib_text'] in NLs[nb:] else None
    # ### THE CONTROLS
    I = [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]
    low = (text + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(text.split(NL), sc).values())

    def cell1(i):
        """a table row's key cell."""
        if not 0 < i <= len(BL) or not BL[i - 1].startswith('|'):
            return ''
        c = BL[i - 1].split('|')
        return c[1] if len(c) > 2 else ''
    new_held = [r['key'] for r in rows if not r['held'] and ('`%s`' % r['key']) in base]
    held_bad = ['%s :%d' % (r['key'], x) for r in rows if r['held'] for x in r['held_lines'] if ('`%s`' % r['key']) not in cell1(x)]
    held_all = [i for i, l in enumerate(BL, 1) if '2511.22755' in l]
    missing = [r['row'] for r in rows if not r['size']]
    asked_bad = [r['row'] for r in rows if r['size'] and not (r['asked'] and r['asked'][0] == r['size'] and r['sha256'].startswith(r['asked'][1]))]
    pipes = [i + 1 for i, l in enumerate(lines) if len(re.findall(r'(?<!\\)\|', l)) != 4]
    ticks = [i + 1 for i, l in enumerate(app) if l.count('`') % 2]
    once = all(base.count(l) == 0 and new.count(l) == 1 for l in lines + dated)
    srcn_in = [h[:16] for h in nsha if h[:16] in text]
    nodate = [r['row'] for r in rows if not r['dates']]
    ctl = [('part 3 at its delivered bytes (sha256 %s, wanted %s)' % (_h.sha256(txb).hexdigest()[:16], PART3_SHA),
            _h.sha256(txb).hexdigest()[:16] == PART3_SHA),
           ('the finder`s controls %d of %d' % cf, cf[0] == cf[1] == 4),
           ('[SRC] rows SRC-T1 to SRC-T3 in order', [l for l, _t, _i in src] == ['SRC-T1', 'SRC-T2', 'SRC-T3']),
           ('each row FOUND by the finder (missing: %s)' % (', '.join(missing) or 'none'), not missing),
           ('each FOUND file at the size and digest opening its row gives (otherwise: %s)' % (', '.join(asked_bad) or 'none'), not asked_bad),
           ('each FOUND file read again at the place`s top level, its digest equal: %d of %d' % (sum(reread.values()), len(reread)),
            all(reread.values()) and len(reread) == 3),
           ('PLANTED: a digest of zeros asked at SRC-T1`s size reads absent', not planted_reread),
           ('each row gives its date (otherwise: %s)' % (', '.join(nodate) or 'none'), not nodate),
           ('BIBLIOGRAPHY.md`s working file its bytes at HEAD %s, no carriage return, a final line end' % pp_head[:8],
            bool(base_b) and base_b == work_b and b'\r' not in base_b and base_b.endswith(b'\n')),
           ('each new key absent at HEAD (held: %s)' % (', '.join(new_held) or 'none'), not new_held),
           ('each held key at its entries` lines (otherwise: %s)' % (', '.join(held_bad) or 'none'), not held_bad),
           ('the held work`s number on no line beyond its entries (lines %s)' % held_all, held_all == [29, 48, 297]),
           ('PLANTED: a key the file holds (Titchmarsh1986) read as held', '`Titchmarsh1986`' in base),
           ('the rows: section 10 %d and dated lines %d, together the 3 rows' % (len(lines), len(dated)), len(lines) == 2 and len(dated) == 1 and len(rows) == 3),
           ('each row four pipes unescaped, three cells (otherwise: %s)' % (pipes or 'none'), not pipes),
           ('each appended line`s backticks paired (otherwise: %s)' % (ticks or 'none'), not ticks),
           ('each row and dated line entered one time, absent at HEAD', once),
           ('BIBLIOGRAPHY`s bytes at HEAD a prefix of the new bytes', new.startswith(base)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0),
           ('the host forms in the appended text: %d' % HM.count(text), HM.count(text) == 0),
           ('the [SRC-N] files (%d) in the appended text: %s' % (len(nsha), srcn_in or 'none'), not srcn_in and len(nsha) == 6)]
    ok = all(o for _w, o in ctl)
    P = ['b778 -- (R388)(5): THE SOURCES OF PART 3`S BLOCK [SRC] ENTERED BY THEIR BYTES, EACH WITH ITS SIZE, ITS sha256, THE PLACES READ AND THE '
         'DATE, AND ITS ROW IN BIBLIOGRAPHY.md`S SECTION 10 OR A DATED LINE ON ITS ENTRIES (%s; the papers` HEAD %s before the write)' % (utc, pp_head[:8]),
         '### written by tools/b778_sources.py bank write, committed before its run. No folder name, file name or path of the author`s printed:',
         '### a file by its size, its sha256, its depth and its modification time (UTC); each read again at the place`s top level at this run.',
         '### rows: the row | size | sha256 | depth, modified | read again | the places read, as part 3 gives them | the dates | the key | its line',
         '', '## THE CONTROLS']
    P += ['  %-150s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ROWS, EACH FOUND BY ITS FILE (part 3, data/b778_texts.txt :4-:6)']
    for r in rows:
        P.append('  %-7s | %s bytes | %s | depth %s, modified %s | %s | %s | %s (%s) | `%s` %s | BIBLIOGRAPHY.md :%s' % (
            r['row'], format(r['size'] or 0, ','), r['sha256'], r['depth'], r['modified'], 'READ AGAIN EQUAL' if r['reread'] else 'NOT READ AGAIN',
            r['read'], ', '.join(r['dates']), r['dates_from'], r['key'],
            ('held at %s, a dated line' % ', '.join(':%d' % x for x in r['held_lines'])) if r['held'] else 'new, section 10', r['bib_line']))
    P += ['', '## THE WORK BIBLIOGRAPHY.md HOLDS ALREADY ((5): SRC-T2), BY THE SEAT`S SEARCH AT 55fb0177 OVER EVERY LINE OF THE FILE '
          '(the arXiv number, the title and the authors for SRC-T2; the author, the work, its Enestrom number and its years for SRC-T1 and SRC-T3; '
          'scratch bibheld778.py): %d' % len(dated)]
    P += ['  %-7s `%s` at %s, %s' % (r['row'], r['key'], ', '.join(':%d' % x for x in r['held_lines']), HELD[r['row']][2])
          for r in rows if r['held']]
    P += ['', '## WHAT ENTERS NO ROW HERE',
          '  the files of part 3`s block [SRC-N] (data/b778_texts.txt :9-:14): %d files on %d lines, received (data/b778_sources_find.txt), '
          'entering neither this bank nor BIBLIOGRAPHY.md; the closing names them once ((5))' % (len(nsha), len(srcn)),
          '  the rows of earlier banks part 3 :7 names (b776`s SRC-32, SRC-38, SRC-46; b777`s SRC-R23, SRC-R9, SRC-R10, SRC-R26): standing in their '
          'banks (data/b778_sources_find.txt :28-:36), entered at their acts and not again']
    P += ['', '### ### **SOURCES BANKED: [SRC] ROWS %d ; FILES %d, EACH READ AGAIN %d ; BIBLIOGRAPHY.md %d TO %d LINES, SECTION 10 ROWS %d, DATED LINES '
          'ON ENTRIES HELD %d ; [SRC-N] FILES %d IN NEITHER BANK ; CONTROLS %d OF %d AS WANTED ; %d s ; %s.**' % (
              len(rows), len(F), sum(reread.values()), nb, len(NLs) - 1, len(lines), len(dated), len(nsha),
              sum(1 for _w, o in ctl if o), len(ctl), round(time.time() - t0),
              ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD, NOTHING WRITTEN')]
    out = NL.join(P) + NL
    print(out, end='')
    print('')
    print('## THE APPENDED TEXT (BIBLIOGRAPHY.md, section 10 and the dated line)')
    for x in app:
        print('    ' + x)
    if mode == 'dry' or not ok:
        return 0 if ok else 1
    for p in (SBANK, SJSON):
        if os.path.exists(p):
            sys.exit('### %s STANDS -- NOTHING WRITTEN' % os.path.basename(p))
    if sum(out.lower().count(x.lower()) for x in I) or HM.count(out) or [h for h in nsha if h[:16] in out] \
            or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        sys.exit('### AN IDENTIFIER, A HOST FORM, AN [SRC-N] DIGEST OR A SCREENED LINE IN THE BANK -- NOTHING WRITTEN')
    tmp = os.path.join(pp, BIB) + '.tmp'
    with open(tmp, 'wb') as f:
        f.write(new.encode('utf-8'))
    os.replace(tmp, os.path.join(pp, BIB))
    back = open(os.path.join(pp, BIB), 'rb').read()
    print('  BIBLIOGRAPHY.md written in the papers` repository: %d bytes, sha256 %s, read back %s' % (
        len(back), _h.sha256(back).hexdigest()[:16], 'EQUAL' if back == new.encode('utf-8') else 'DIFFERS'))
    with io.open(SBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    js = dict(act='b778', at=utc, pp_head=pp_head, bib_sha256=_h.sha256(new.encode('utf-8')).hexdigest(), bib_lines=[nb, len(NLs) - 1],
              rows=rows, held=[r['row'] for r in rows if r['held']], srcn_files=len(nsha), controls=[[w, o] for w, o in ctl])
    with io.open(SJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(js, ensure_ascii=False, indent=1) + NL)
    for p in (SBANK, SJSON):
        print('  written %s: %d bytes' % (os.path.relpath(p, ROOT).replace(os.sep, '/'), os.path.getsize(p)))
    return 0


def main(argv):
    if len(argv) == 3 and argv[1] == 'bank' and argv[2] in ('dry', 'write'):
        return bank(argv[2])
    if len(argv) != 2 or argv[1] != 'find':
        print(__doc__)
        return 1
    return find()


if __name__ == '__main__':
    sys.exit(main(sys.argv))
