# -*- coding: utf-8 -*-
"""tools/b773_biblio.py -- b773, (R383)(5) [G5]: THE BIBLIOGRAPHY'S ROWS of entries (q) and (al), each with the digest of the author's file
as the seat reads it where the author's fetches land, in the form of the latest row an act entered; and the reading [S1], banked whole.

Written by the Write tool and committed before its run (N2); its reads from tools/b773_errata.py (relay 6dfc99ed) and tools/b773_orders.py
(relay d94b3dcd), imported and not copied.

  g5 dry|write   THE PLACE (data/b773_misses.txt (5)): the ruling names no place and (11) bars a host folder in anything the act writes, so
                 the tool walks every fixed volume for a file of each size the entries give for the navigator's comparison copy, reads the
                 sha256 of each, and takes the copy that stands in a downloads folder, the place the author's fetches land; no folder name,
                 file name or path is printed or written, each copy named by its volume, the role of its place and its depth alone. A
                 work with no such copy, or whose digest does not open as the navigator's comparison digest, is left out, NOT FOUND
                 printed, and its row passes to the act after.
                 THE READ: BIBLIOGRAPHY.md at HEAD, its latest section an act entered (b764's section 6) for the form, and the absence of each
                 work by its key and its title (entry (q): a row standing takes the digest; none standing, the row is entered); the
                 entries' words for each work, venue, volume, year, pages and the navigator's size and digest, each read in the entries
                 bank; the line [S1] names, Which Structure Confines :65, and that file's digest's opening, read before [S1] is banked.
                 THE WRITE: BIBLIOGRAPHY.md, a section 7 at its end, no line above it changed; data/b773_spira_reading.txt, [S1] whole;
                 the [G5] section of data/b773_fact_items_read.txt and its json; data/b773_biblio_g5.txt and .json, each row by its line
                 and sha256.

No PLACE-papers line is printed but the lines this tool appends and the rows read, through the screens; the identifiers and the account are
counted, never printed; no git write; nothing fetched; no text of any paper read or banked.
"""
import hashlib
import json
import os
import string
import sys
import tempfile

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b773_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402
import b773_orders as O3    # noqa: E402

ACT, NL, PP = 'b773', '\n', K.PP
ENTRIES, ENTRIES_SHA = os.path.join(D, 'b773_entries.txt'), '015c8a97603db7b1'
BIB, WSC = 'BIBLIOGRAPHY.md', 'day1/Which_Structure_Confines_v2_5_0.md'
SPIRA = os.path.join(D, 'b773_spira_reading.txt')
FBANK, FJSON = os.path.join(D, 'b773_fact_items_read.txt'), os.path.join(D, 'b773_fact_items_read.json')
GBANK, GJSON = os.path.join(D, 'b773_biblio_g5.txt'), os.path.join(D, 'b773_biblio_g5.json')
PP_BEFORE = 'fdd1a0aa'   # ### [G4]'s commit in the papers (step 20), the last of the worklist's PP_CHAIN

# ### THE WORKS: key, entry, the size and the navigator's opening digest as the entries give them, the sha256 the seat's scratch walk read
# ### (fetch773.py, 14:20:19Z, a control here), the work's words in the row, the entries' words read for them, the grade's words
WORKS = [
    ('Spira1994', 'q', 195313, 'b74aac8a072a0c78', 'b74aac8a072a0c78ee850693d9bcfe18282105a0ad893aa460d79f40188bc892',
     'R. Spira, *Some zeros of the Titchmarsh counterexample*, Mathematics of Computation **63** (1994), number 208, 747–748',
     ['R. Spira, Some zeros of the Titchmarsh counterexample, Mathematics of Computation 63 (1994), number 208, pages 747 to 748',
      'by the author\'s fetch of 2026-11-27', 'sha256 opens b74aac8a072a0c78'],
     '`READ-AT-CONTENT (NAVIGATOR-SIDE)` — read at content at the navigator’s seat on 2026-11-27 from the author’s fetch of that date, '
     'its reading banked whole as relay `data/b773_spira_reading.txt` (`(R383)` [S1]); the pages carry a notice on redistribution, and no '
     'text of the paper is banked'),
    ('BombieriLagarias1999', 'al', 153458, '7c711330', '7c7113308ba8a12f038620cfd6a36fe434ecf5dd6b95b2848bb199b2a228b4ce',
     'Bombieri and Lagarias, *Complements to Li’s Criterion for the Riemann Hypothesis*, J. Number Theory **77** (1999), 274–287',
     ['Bombieri and Lagarias, Complements to Li\'s Criterion for the Riemann Hypothesis, J. Number Theory 77 (1999) 274-287',
      '7c711330 (153,458 bytes)'], None),
    ('AppelHaken1976', 'al', 239969, '33af60f6', '33af60f6cd17e136c4ef27c4a602b075dcc085fb02f9b5be3deefe8a566e9634',
     'Appel and Haken, *Every planar map is four colorable*, Bull. Amer. Math. Soc. **82** (1976), 711–712',
     ['Appel and Haken, Every planar map is four colorable, Bull. Amer. Math. Soc. 82 (1976) 711-712', '33af60f6 (239,969)'], None),
    ('AppelHakenKoch1977', 'al', 3902295, '1a56bdcf', '1a56bdcf7d1abf339e04b2dd4138454eb2b222d6fa64bbb3db690d908fba3fbd',
     'Appel, Haken and Koch, *Every planar map is four colorable, Part II: Reducibility*, Illinois J. Math. **21** (1977), 491–567',
     ['Appel, Haken and Koch, Every planar map is four colorable, Part II: Reducibility, Illinois J. Math. 21 (1977) 491-567',
      '1a56bdcf (3,902,295)'], None),
    ('Gonthier2008', 'al', 2706192, '12580972', '1258097252fa0a377dd8e7153a1c06231129aebafeb28115ec1116d61604fd53',
     'Gonthier, *Formal proof: the four-color theorem*, Notices Amer. Math. Soc. **55** (2008), 1382–1393',
     ['Gonthier, Formal proof: the four-color theorem, Notices Amer. Math. Soc. 55 (2008) 1382-1393', '12580972 (2,706,192)'], None),
]
AL_GRADE = ('`NAVIGATOR-SUPPLIED` — title, venue, volume, year and pages as `(R383)` entry (al) gives them, by the author’s fetch of '
            '2026-11-29; NOT READ AT CONTENT HERE')
TITLES = {'Spira1994': 'Titchmarsh counterexample', 'BombieriLagarias1999': 'Complements to Li', 'AppelHaken1976': 'four colorable',
          'AppelHakenKoch1977': 'Reducibility', 'Gonthier2008': 'four-color theorem'}
SKIP = {'.git', '.lake', 'node_modules', '$recycle.bin', 'system volume information', 'windows', 'program files', 'program files (x86)',
        'programdata', 'winsxs', '__pycache__', '.cache', 'site-packages', 'elan', '.elan', 'toolchains'}
HEAD_LINE = '## §7 — THE SOURCES ENTERED BY THE AUTHOR’S FETCH *(added %s, b773)*'
PARA = ('*Entered under `(R383)`(5) [G5], entries (q) and (al) (relay `data/b773_entries.txt`), in the form of the section above: five works '
        'the author fetched, each with the sha256 of the author’s file as b773 read it where the author’s fetches land, the file found by '
        'its size beside the digest the navigator read from its own copy for comparison, and each digest opening as that comparison '
        'digest. No text of any paper is banked, and none is read at content by this act. No entry above this section is edited.*')
TABLE_HEAD = ['| key | work | grade in this corpus |', '|:--|:--|:--|']


def role(p):
    q = p.replace('/', '\\').lower()
    if '\\downloads' in q or 'downloads\\' in q:
        return 'a downloads folder'
    if '\\temp\\claude\\' in q and '\\scratchpad' in q:
        return 'a session scratchpad'
    if '\\.claude\\projects\\' in q:
        return 'a session cache'
    if '\\appdata\\' in q:
        return 'an application data folder'
    return 'other'


def fsha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def walk(roots, sizes):
    out, n = [], 0
    stack = list(roots)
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
                        if e.name.lower() not in SKIP:
                            stack.append(e.path)
                    elif e.is_file(follow_symlinks=False):
                        n += 1
                        if e.stat(follow_symlinks=False).st_size in sizes:
                            out.append((e.stat(follow_symlinks=False).st_size, e.path))
                except OSError:
                    continue
    return out, n


def g5(mode):
    with open(ENTRIES, 'rb') as f:
        eb = f.read()
    et = eb.decode('utf-8')
    TX = E.texts()
    s1 = TX['S1'][2]
    day = E.today()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    chain = list(K.PP_CHAIN)
    base = E.at_head(BIB)
    BL = base.split(NL)
    src = E.source()
    # ### THE READ OF THE RECORD
    rows = []

    def row(item, where, path, ln, anchor, kind):
        v, how, line = O3.read_one(src, item, where, path, ln, anchor, kind)
        rows.append(dict(item=item, path=path, line=ln, anchor=anchor, kind=kind, verdict=v, how=how, line_text=line))
    row('form', 'pp', BIB, 249, '## §6 — THE EPSTEIN DOCUMENT’S WORKS NOT YET IN THE REGISTER *(added 2026-11-21, b764)*', 's')
    row('form', 'pp', BIB, 253, '| key | work | grade in this corpus |', 's')
    row('form', 'pp', BIB, 259, '| `Stark1975` | H. M. Stark (1975) |', 's')
    row('grade', 'pp', BIB, 235, '`READ-AT-CONTENT (NAVIGATOR-SIDE)`', 's')
    row('grade', 'pp', BIB, 215, '`NAVIGATOR-SUPPLIED` — title, venue, volume, year and pages established; ### NOT READ AT CONTENT HERE.', 's')
    for key, _e, *_r in WORKS:
        row(key, 'pp', BIB, None, '`%s`' % key, 'x')
        row(key, 'pp', BIB, None, TITLES[key], 'x')
    row('S1', 'pp', WSC, 65, 'has zeros off the critical line (proved by Davenport–Heilbronn (1936); explicit zeros computed by Titchmarsh '
        '(1986))', 's')
    wsc_b = E.git(PP, 'show', 'HEAD:' + WSC, raw=True)
    wsc_sha = E.sha(wsc_b) if wsc_b else ''
    # ### the entries' words for each work, read in its entry
    ew = []
    for key, letter, size, nav, _dig, _work, words, _g in WORKS:
        t = next((l for l in et.split(NL) if l.startswith('(%s) ' % letter)), '')
        for w in words:
            ew.append((key, w, w in t))
    # ### THE PLACE: the walk
    vols = [c + ':\\' for c in string.ascii_uppercase if os.path.isdir(c + ':\\')]
    found, nfiles = walk(vols, set(w[2] for w in WORKS))
    places = []
    entered, notfound = [], []
    for key, letter, size, nav, dig, work, words, g in WORKS:
        hits = []
        for z, p in found:
            if z == size:
                h = fsha(p)
                hits.append(dict(volume=p[0], role=role(p), depth=p.count(os.sep), sha256=h, opens=h.startswith(nav)))
        dl = [h for h in hits if h['role'] == 'a downloads folder']
        ok = len(dl) == 1 and dl[0]['opens']
        places.append(dict(key=key, size=size, navigator=nav, copies=hits, taken=dl[0] if ok else None))
        (entered if ok else notfound).append(key)
    # ### the planted controls
    td = tempfile.mkdtemp(prefix='b773g5_')
    pf = os.path.join(td, 'planted.bin')
    with open(pf, 'wb') as f:
        f.write(b'\0' * 777773)
    p_found, _n = walk([td], {777773})
    os.remove(pf)
    os.rmdir(td)
    p_x = O3.read_one(src, 'P', 'pp', BIB, None, 'Generalized Bombieri–Lagarias', 'x')[0]
    p_s = O3.read_one(src, 'P', 'pp', WSC, 65, 'proved by Spira (1994)', 's')[0]
    # ### THE TEXT
    take = [w for w in WORKS if w[0] in entered]
    lines = []
    for key, letter, size, nav, dig, work, words, g in take:
        pl = next(p for p in places if p['key'] == key)['taken']
        grade = (g or AL_GRADE) + '; the author’s file as b773 read it: %s bytes, sha256 `%s`' % (format(size, ','), pl['sha256'])
        lines.append('| `%s` | %s | %s |' % (key, work, grade))
    app = ['---', '', HEAD_LINE % day, '', PARA, ''] + TABLE_HEAD + lines
    new = base + NL + NL.join(app) + NL
    text = NL.join(app)
    I = E.ids()
    idn = E.idcount(text + NL + s1, I)
    scr, wr = E.screened(text + NL + s1)
    ticks = [k + 1 for k, l in enumerate(app) if l.count('`') % 2]
    once = all(base.count(l) == 0 and new.count(l) == 1 for l in lines)
    rec_ok = all(r['verdict'] == 'AGREES' for r in rows)
    ctl = [('the entries at their step-zero bytes (sha256 %s) and the texts bank read by tools/b773_errata.py`s own check' % ENTRIES_SHA,
            E.sha(eb)[:16] == ENTRIES_SHA and b'\r' not in eb and len(TX) == 24),
           ('the papers` HEAD %s, [G4]`s commit %s the last of the worklist`s PP_CHAIN (%s) (N3: [G4] committed before [G5])' % (
               pp_head[:8], PP_BEFORE, chain[-1][1] if chain else 'none'), pp_head.startswith(PP_BEFORE) and bool(chain) and chain[-1][1] == PP_BEFORE),
           ('the record`s lines read: %d of %d AGREE (the form of section 6, the two grades, each work absent by key and title, Which Structure '
            'Confines :65)' % (sum(1 for r in rows if r['verdict'] == 'AGREES'), len(rows)), rec_ok),
           ('Which Structure Confines` sha256 at HEAD opens b53210e7, as [S1] names it (%s)' % wsc_sha[:8], wsc_sha.startswith('b53210e7')),
           ('the entries` words for each work read in its entry: %d of %d (%s)' % (sum(1 for _k, _w, o in ew if o), len(ew),
                                                                            '; '.join('%s %s' % (k, 'READ' if o else 'ABSENT') for k, _w, o in ew)),
            all(o for _k, _w, o in ew)),
           ('the place: the files walked %d on volumes %s; each work`s copy in a downloads folder, one, opening as the navigator`s digest: '
            'FOUND %s ; NOT FOUND %s' % (nfiles, ', '.join(v[0] for v in vols), ', '.join(entered) or 'none', ', '.join(notfound) or 'none'),
            True),
           ('each digest read equal to the seat`s scratch walk of 14:20:19Z: %s' % '; '.join(
               '%s %s' % (p['key'], 'EQUAL' if p['taken'] and p['taken']['sha256'] == w[4] else 'NOT EQUAL') for p, w in zip(places, WORKS)),
            all(p['taken'] and p['taken']['sha256'] == w[4] for p, w in zip(places, WORKS))),
           ('PLANTED: a file of 777,773 bytes in a new temporary folder found by the walk (%d)' % len(p_found), len(p_found) == 1),
           ('PLANTED: a title BIBLIOGRAPHY holds (:133) read for absence reads NOT AS NAMED (%s)' % p_x, p_x == 'NOT AS NAMED'),
           ('PLANTED: Which Structure Confines :65 read for a credit it does not give reads NOT AS NAMED (%s)' % p_s, p_s == 'NOT AS NAMED'),
           ('[S1] taken whole from the texts bank (:%d to :%d), %d lines, sha256 %s' % (TX['S1'][0], TX['S1'][1], len(s1.split(NL)),
                                                                                    E.sha(s1 + NL)[:16]), bool(s1) and s1.startswith('THE SOURCE.')),
           ('each row entered one time, absent at HEAD', once),
           ('no field left in the appended text (%s)' % (sorted(set(E.FIELD.findall(text))) or 'none'), not E.FIELD.findall(text)),
           ('each appended line`s backticks paired (lines odd: %s)' % (ticks or 'none'), not ticks),
           ('BIBLIOGRAPHY`s bytes at HEAD a prefix of the new bytes (no line moves)', new.startswith(base)),
           ('the author`s identifiers, the account and a host`s address in the appended text and [S1]: %d (%d read, never printed)' % (
               idn, len(I)), idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text and [S1]: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ')]
    ok = all(o for _w, o in ctl)
    P = ['', '## [G5] THE BIBLIOGRAPHY`S ROWS AND [S1], READ %s by tools/b773_biblio.py g5; the papers` repository at HEAD %s' % (
        E.utc(), pp_head[:8]), '### the place of each file by its volume, the role of its place and its depth alone; no folder name, file '
        'name or path printed', '', '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE RECORD`S LINES: item | file | line | kind | the anchor | verdict, how']
    for r in rows:
        P.append('  [%s] | %s | %s | %s | "%s" | %s, %s' % (r['item'], r['path'], ':%d' % r['line'] if r['line'] else '-', r['kind'],
                                                         r['anchor'], r['verdict'], r['how']))
        if r['line_text'] is not None:
            n, _w = E.screened(r['line_text'])
            P.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if n else r['line_text'][:300]))
    P += ['', '## THE AUTHOR`S FILES: work | size | the navigator`s opening | each copy of that size: volume, role, depth, sha256, opening as '
          'the navigator`s | the copy taken']
    for p in places:
        P.append('  [%s] | %s bytes | %s | %s | %s' % (
            p['key'], format(p['size'], ','), p['navigator'],
            '; '.join('%s, %s, depth %d, %s, %s' % (c['volume'], c['role'], c['depth'], c['sha256'], 'OPENS' if c['opens'] else 'DIFFERS')
                      for c in p['copies']) or 'NONE',
            ('the copy in a downloads folder, sha256 %s' % p['taken']['sha256']) if p['taken'] else 'NOT FOUND, the row left out'))
    P = [p for p in P if p is not None]
    P += ['', '### ### **[G5] THE RECORD`S LINES READ %d, AGREE %d ; THE WORKS %d, FOUND AND ENTERED %d, NOT FOUND %d ; [S1] %d LINES ; '
          'CONTROLS %d OF %d AS WANTED ; %s.**' % (len(rows), sum(1 for r in rows if r['verdict'] == 'AGREES'), len(WORKS), len(entered),
                                                   len(notfound), len(s1.split(NL)), sum(1 for _w, o in ctl if o), len(ctl),
                                                   ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE APPENDED TEXT (BIBLIOGRAPHY)')
    for x in app:
        print('    ' + x)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED')
    for p in (GBANK, GJSON, SPIRA):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    fb = open(FBANK, encoding='utf-8').read()
    fj = json.load(open(FJSON, encoding='utf-8'))
    if '## [G5] ' in fb or 'G5' in fj.get('groups', {}):
        E.die('THE READ BANK HOLDS A [G5] SECTION ALREADY')
    sect = NL.join(P) + NL
    if E.idcount(sect, I) or E.screened(sect)[0]:
        E.die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK`S SECTION')
    E.put(os.path.join(PP, BIB), new)
    with open(os.path.join(PP, BIB), 'rb') as f:
        if f.read().decode('utf-8') != new:
            E.die('BIBLIOGRAPHY.md: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)')
    E.put(SPIRA, s1 + NL)
    NLs = new.split(NL)
    nb = len(BL) - 1
    led = [dict(key='section', line=NLs.index(HEAD_LINE % day, nb) + 1, sha256=E.sha(HEAD_LINE % day))]
    for (key, *_r), l in zip(take, lines):
        led.append(dict(key=key, line=NLs.index(l, nb) + 1, sha256=E.sha(l)))
    E.put(FBANK, fb.rstrip(NL) + NL + sect)
    fj.setdefault('groups', {})['G5'] = dict(at=E.utc(), pp_head=pp_head, rows=rows, places=places, entered=entered, not_found=notfound,
                                             controls=[[w, o] for w, o in ctl])
    E.put(FJSON, json.dumps(fj, ensure_ascii=False, indent=1) + NL)
    LP = ['%s -- (R383)(5) [G5]: THE BIBLIOGRAPHY`S ROWS, EACH BY ITS LINE AND sha256, AND [S1] (%s; the papers` HEAD %s before the write)' % (
        ACT, E.utc(), pp_head[:8]), '', '## key | BIBLIOGRAPHY line | sha256 of the line | the author`s file`s sha256']
    LP += ['  [%s] | :%d | %s | %s' % (r['key'], r['line'], r['sha256'][:16],
                                       next((p['taken']['sha256'] for p in places if p['key'] == r['key'] and p['taken']), '-')) for r in led]
    LP += ['', '## [S1]: data/b773_spira_reading.txt, %d lines, sha256 %s, the texts bank`s :%d to :%d whole' % (
        len(s1.split(NL)), E.sha(s1 + NL)[:16], TX['S1'][0], TX['S1'][1]),
        '', '### ### **[G5]: BIBLIOGRAPHY %d TO %d LINES ; ROWS ENTERED %d, NOT FOUND %d (%s) ; sha256 %s ; [S1] BANKED.**' % (
            nb, len(NLs) - 1, len(lines), len(notfound), ', '.join(notfound) or 'none', E.sha(new)[:16])]
    E.put(GBANK, NL.join(LP) + NL)
    E.put(GJSON, json.dumps(dict(act=ACT, group='G5', at=E.utc(), pp_head=pp_head, rows=led, places=places, entered=entered,
                                 not_found=notfound, bib_sha256=E.sha(new), s1_sha256=E.sha(s1 + NL)), ensure_ascii=False, indent=1) + NL)
    print(NL.join(LP))
    print('written BIBLIOGRAPHY.md in the papers` repository; data/b773_spira_reading.txt; the [G5] section of data/b773_fact_items_read.txt '
          'and .json; data/b773_biblio_g5.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'g5' and argv[1] in ('dry', 'write'):
        return g5(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
