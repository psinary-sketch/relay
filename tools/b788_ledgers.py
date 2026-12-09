"""tools/b788_ledgers.py -- b788, (R398)(4): THE SOURCE ROWS [SR-4] TO [SR-8] OF PART 3'S BLOCK [S]. Each row whose file
tools/b788_sources.py found (data/b788_sources_find.txt) enters BIBLIOGRAPHY.md's section 14 "in the form of its rows" (:465 to :467), with
the seat's read at the place the row names (the seat's read governing where it differs, each difference printed), and data/b788_sources.txt
and .json; the gate item it closes takes its closing line appended to OPEN_TRAILS in the form of b786's (:20782). A row not found: nothing
is written from it, nothing waits on it, and it is carried by one line ((4)).

tools/b786_ledgers.py's route under this act's name ((R398)(2)(o)), written by the Write tool and committed before its run: no new section
(section 14 stands, its table ending at :467; each row appended straight after the table's last row, the table kept whole), and no order line
((R398)(4) enters none). Both rows found name works the file already holds under their keys (`MazurWiles1984` :308, `1904.03123` :448, each
row naming the same file's sha256), so each enters as a second row under its key, as section 8's note orders ("A work this file already holds
under its key takes a second row under that key"). The two rows close one item, b786's gate 6 ITEM 1, by one closing line naming both.
The seat's read (READS below) was made at 03:28Z to 03:31Z on 9 December of the staged copies (tools/b788_sources.py stage, each sha256 read
back equal): [SR-7] at the scan's pages 186 and 187 (journal pp. 179, 180) as the page images the scan holds, extracted whole by pypdf and
read as images; [SR-8] at its pages 1 and 2 by its text layer (pypdf) and its references [17] and [18] at pages 11 and 12.

  ledgers dry|write   write: BIBLIOGRAPHY.md and OPEN_TRAILS.md in the papers' repository; data/b788_sources.txt and .json;
                      data/b788_ledgers.txt and .json, each text by its file, its line and its sha256.

No PLACE-papers line is printed but the texts appended; the identifiers and the account are counted, never printed; no git write; nothing
fetched. A control not as wanted holds the whole write."""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b788_worklist as K   # noqa: E402

ACT, NL, PP = 'b788', '\n', K.PP
TEXTS, TEXTS_SHA = os.path.join(D, 'b788_texts.txt'), '1ad8821b10208cc4'
FIND = os.path.join(D, 'b788_sources_find.txt')
PP_BASE = '183cfdc2'     # ### the papers' head the ruling read; this act's commits since (the editions, REGISTRY) touch neither ledger
OT, BIB = 'OPEN_TRAILS.md', 'BIBLIOGRAPHY.md'
SBANK, SJSON = os.path.join(D, 'b788_sources.txt'), os.path.join(D, 'b788_sources.json')
LBANK, LJSON = os.path.join(D, 'b788_ledgers.txt'), os.path.join(D, 'b788_ledgers.json')
ROWS = ('SR-4', 'SR-5', 'SR-6', 'SR-7', 'SR-8')
SIZE_NOW = {}   # ### (R398)(4): each file at the size its row gives
LAST14 = '| `Rudnick2022` |'   # ### section 14's last row at the base (:467), after which each row is appended

# ### the key: each work already stands under its key (the arXiv ID canonical, BIBLIOGRAPHY.md :7; MazurWiles1984 at :308), so each row is a
# ### second row under that key
KEYS = {'SR-7': 'MazurWiles1984', 'SR-8': '1904.03123'}
READS = {
    'SR-7': dict(
        work=('B. Mazur and A. Wiles, Class fields of abelian extensions of Q, Inventiones Mathematicae 76 (1984), 179–330, in the scan of the '
              'whole volume 76'),
        place='journal pp. 179 and 180, the file’s pages 186 and 187, as images',
        file='the author’s scan of the volume (558 pages)',
        read=('pp. 179 and 180 read whole as images by the seat on 9 December from the author’s scan of the volume, the file’s pages 186 and 187, '
              'the page numbers read off the pages. Page 179 gives the head “Invent. math. 76, 179–330 (1984)”, the title, the dedication “To K. '
              'Iwasawa” and the table of contents, and its Introduction, §1, opens: “Let p be an odd prime number. The object of this paper is to '
              'show that the zeroes of the p-adic L-functions of Kubota-Leopoldt are equal to the eigenvalues of certain “arithmetically-defined” '
              'operators acting on finite-dimensional Q_p-vector spaces”, the spaces “defined by Iwasawa in terms of limits of certain components '
              'of the ideal class groups of towers of cyclotomic number fields”; p. 180: “our method sheds no light on whether Iwasawa’s '
              'arithmetically-defined operators are semi-simple; a nontrivial question in the event of a multiple zero of some Kubota-Leopoldt '
              'p-adic L-function (of which no example is known)”. Not read by the seat: the rest of the paper and of the volume'),
        differs=['the row names "the Göttingen library`s scan"; the seat read the two pages and not the scan`s own front matter, and does not '
                 'state where the scan was made',
                 'the row says the pages have no text layer; pypdf reads 8 characters on each of the two pages, none of the page`s text, and the '
                 'seat read the page images'],
    ),
    'SR-8': dict(
        work=('R. Garunkštis, Zeros of the extended Selberg class zeta-functions and of their derivatives, arXiv:1904.03123v2 (30 October 2019), '
              '12 pages'),
        place='its abstract and Introduction, pp. 1 and 2; its references [17] and [18]',
        file='the author’s PDF of the preprint (12 pages)',
        read=('the abstract and the Introduction read at text by the seat on 9 December from the author’s PDF, by its text layer at pp. 1 and 2, '
              'and its references [17] and [18] at the file’s pages 11 and 12. Page 1 gives “arXiv:1904.03123v2 [math.NT] 30 Oct 2019”; the '
              'abstract: “R. Spira showed that ζ′(1/2 + it) = 0 implies ζ(1/2 + it) = 0”; the Introduction: “Speiser [17] showed that the '
              'Riemann hypothesis (RH) is equivalent to the absence of non-real zeros of the derivative of the Riemann zeta-function ζ(s) left '
              'of the critical line σ = 1/2. Later on, Levinson and Montgomery [11] obtained the quantitative version of the Speiser’s '
              'result”; p. 2: “the result of Spira [18, Corollary 3] that ζ(1/2 + it) = 0 if ζ′(1/2 + it) = 0”. The references: “[17] '
              'Speiser A. Geometrisches zur Riemannschen Zetafunktion. Mathematische Annalen 1934; 110 (1): 514–521”; “[18] Spira R. On the '
              'Riemann zeta function. Journal of the London Mathematical Society. Second Series 1976; 44: 325–328”. Not read by the seat: '
              'the paper past its Introduction but for the two references; Speiser’s and Spira’s papers'),
        differs=['the row gives the paper as that of Turkish Journal of Mathematics 43 (2019), 2921–2930; the pages the seat read (1, 2, 11, 12) '
                 'do not name the journal, and the seat does not read the venue',
                 'the references give the titles and volumes of Speiser`s and Spira`s papers (Math. Ann. 110, 514–521; J. London Math. Soc. (2) '
                 '44, 325–328), which the row does not'],
    ),
}
# ### the one gate item the two found rows close (b786's gate 6, data/b786_gate_read_SIMP.txt :21-:23 and :16-:19, :57-:59)
GATE = dict(
    name='B786-GATE-6-ITEM-1', rows=('SR-7', 'SR-8'), gate='6', paper='SIMPLICITY OF RIEMANN ZEROS v2.0.3', item='1', at=':91',
    what=('its line says Mazur and Wiles add that their method does not decide whether those operators are semi-simple and that no example '
          'of one is known, where the record named pp. 179–181 of their paper read at text and not the passage; and the gate printed for the '
          'author’s read that the record did not say at which place of Garunkštis’s paper Spira’s theorem (:138) and Speiser’s (:139, :173) '
          'were read'),
    more=('Page 180 gives the sentence :91 reports; the Introduction of Garunkštis’s paper gives Speiser’s theorem with his reference [17], and '
          'its abstract and p. 2 give Spira’s, “[18, Corollary 3]”, as :138 cites it'),
    cite='data/b786_gate_read_SIMP.txt :16-:23')
WAITING = {'SR-4': ('8', 'THE THIRD IDENTITY ELEMENT OF ARITHMETIC v4.2', '1', ':263', 'data/b786_gate_read_TIE.txt :10-:14'),
           'SR-5': ('3', 'INVARIANCE BARRIERS IN ANALYTIC NUMBER THEORY v2.4', '1', ':168', 'data/b786_gate_read_INV.txt :20-:22'),
           'SR-6': ('3', 'INVARIANCE BARRIERS IN ANALYTIC NUMBER THEORY v2.4', '1', ':171', 'data/b786_gate_read_INV.txt :20-:22')}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    sys.exit('### %s -- NOTHING WRITTEN' % msg)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def at_rev(rev, rel):
    t, rc = g(PP, 'show', '%s:%s' % (rev, rel))
    if rc != 0:
        die('%s ABSENT AT %s' % (rel, rev))
    return t


def cell(s):
    return s.replace('`', "'").replace('|', '\\|').strip()


def texts():
    with open(TEXTS, 'rb') as f:
        b = f.read()
    if sha(b)[:16] != TEXTS_SHA or b'\r' in b:
        die('THE TEXTS BANK IS NOT ITS BANKED BYTES (sha256 %s)' % sha(b)[:16])
    L = b.decode('utf-8').split(NL)
    s = dict((m.group(1), m.group(2)) for m in (re.match(r'^\[(SR-\d)\] (.*)$', l) for l in L) if m)
    if sorted(s) != sorted(ROWS):
        die('THE TEXTS BANK GIVES [S] ROWS %s' % sorted(s))
    return s


def found():
    b = open(FIND, 'rb').read()
    t = b.decode('utf-8')
    out = {}
    for m in re.finditer(r'^  (SR-\d)\s*\| file (\d) \| ([\d,]+) bytes \| [0-9a-f]+ \| FOUND \| ([0-9a-f]{64}) \| .*?depth (\d+), modified (\S+)$', t, re.M):
        out[m.group(1)] = (int(m.group(2)), int(m.group(3).replace(',', '')), m.group(4), int(m.group(5)), m.group(6))
    c = re.search(r'CONTROLS (\d+) OF (\d+) AS WANTED', t)
    other = re.findall(r'^  (SR-\d)\s*\| file \d \| [\d,]+ bytes \| [0-9a-f]+ \| NOT ENTERED \| - \| (.*)$', t, re.M)
    return out, ((int(c.group(1)), int(c.group(2))) if c else (0, -1)), other, sha(b)[:16]


def ids():
    import b788_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def held_rows(BL, key):
    return [l for l in BL if l.startswith('| `%s` |' % key)]


def ledgers(mode):
    import card as C
    import hostmask as HM
    import orders as O
    stext = texts()
    F, cf, other, fsha = found()
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    anc = g(PP, 'merge-base', '--is-ancestor', PP_BASE, 'HEAD')[1] == 0
    base_o, base_b = at_rev('HEAD', OT), at_rev('HEAD', BIB)
    pin_o, pin_b = at_rev(PP_BASE, OT), at_rev(PP_BASE, BIB)
    work_o = open(os.path.join(PP, OT), 'rb').read()
    work_b = open(os.path.join(PP, BIB), 'rb').read()
    OL, BL = base_o.split(NL), base_b.split(NL)
    entered = [r for r in ROWS if r in F]
    rows = []
    for r in entered:
        n, z, h, dep, mt = F[r]
        R = READS[r]
        rows.append(dict(row=r, key=KEYS[r], file_no=n, size=z, sha256=h, depth=dep, modified=mt, work=R['work'], place=R['place'],
                         read=R['read'], differs=R['differs'],
                         bib_text='| `%s` | %s | `READ-AT-CONTENT` — %s (the block [S] of `(R398)`, %s, entered under `(R398)`(4) as a second row '
                                  'under this key; relay `data/b788_sources.txt`, %s); %s as b788 found it: %s bytes, sha256 `%s` |' % (
                                      KEYS[r], cell(R['work']), cell(R['read']).rstrip('.'), r, r, R['file'], format(z, ','), h)))
    # ### section 14's table: its last row at the base, each new row straight after it (the table kept whole)
    last = [i for i, l in enumerate(BL) if l.startswith(LAST14)]
    at14 = last[0] + 1 if len(last) == 1 else None
    tail_ok = at14 is not None and all(l.strip() == '' for l in BL[at14:])
    new_b = NL.join(BL[:at14] + [x['bib_text'] for x in rows] + BL[at14:]) if at14 else base_b
    NB = new_b.split(NL)
    for x in rows:
        x['bib_line'] = NB.index(x['bib_text']) + 1
    closes = []
    byrow = dict((x['row'], x) for x in rows)
    if all(r in byrow for r in GATE['rows']):
        a, b = byrow['SR-7'], byrow['SR-8']
        closes.append((GATE['name'],
                       '%s CLOSED at b788 under `(R398)`(4): b786’s gate %s, %s, its ITEM %s at %s, where %s. The record now holds the passage, the '
                       'seat’s own read of 9 December from %s (%s bytes, sha256 `%s`) at pp. 179 and 180, entered as a second row of `%s` '
                       '(BIBLIOGRAPHY.md :%d; relay `data/b788_sources.txt`, SR-7); and the place in Garunkštis’s paper, the seat’s own read of '
                       '9 December from %s (%s bytes, sha256 `%s`) at its abstract, its Introduction and its references [17] and [18], entered as '
                       'a second row of `%s` (BIBLIOGRAPHY.md :%d; relay `data/b788_sources.txt`, SR-8). No edition is needed for it ((4)). %s. '
                       '(relay `%s`)' % (
                           GATE['name'], GATE['gate'], GATE['paper'], GATE['item'], GATE['at'], GATE['what'], READS['SR-7']['file'],
                           format(a['size'], ','), a['sha256'], a['key'], a['bib_line'], READS['SR-8']['file'], format(b['size'], ','),
                           b['sha256'], b['key'], b['bib_line'], GATE['more'], GATE['cite'])))
    new_o = base_o + ''.join(NL + t + NL for _k, t in closes)
    NO = new_o.split(NL)
    app_all = NL.join([x['bib_text'] for x in rows] + [t for _k, t in closes])
    ob, oa = dict(O.read(OL)), dict(O.read(NO))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    named = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', app_all)))
    keys_held = [x['key'] for x in rows if any(x['sha256'] in l for l in held_rows(BL, x['key']))]
    p_held = bool(held_rows(BL, 'MazurWiles1985'))
    gate_ids_held = [k for k, _t in closes if k in base_o]
    I = ids()
    low = (app_all + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(app_all.split(NL), sc).values())
    pipes = [x['row'] for x in rows if len(re.findall(r'(?<!\\)\|', x['bib_text'])) != 4]
    p_pipes = len(re.findall(r'(?<!\\)\|', '| `X` | a | b | c |')) != 4
    ticks = [i + 1 for i, l in enumerate(app_all.split(NL)) if l.count('`') % 2]
    once = all(base_o.count(t) == 0 and new_o.count(t) == 1 for _k, t in closes) and all(base_b.count(x['bib_text']) == 0 and new_b.count(x['bib_text']) == 1 for x in rows)
    asked_ok = [x['row'] for x in rows if x['sha256'].startswith(re.findall(r'sha256 opening ([0-9a-f]+)', stext[x['row']])[x['file_no'] - 1])
                and x['size'] == SIZE_NOW.get(x['row'], x['size'])]
    ctl = [('the texts bank at its banked bytes (sha256 %s): [S] SR-4 to SR-8' % TEXTS_SHA, True),
           ('the find bank (sha256 %s): controls %d of %d ; rows FOUND %s ; NOT ENTERED %s' % (fsha, cf[0], cf[1], ', '.join(entered) or 'none',
                                                                                            ', '.join(sorted(set(r for r, _w in other) - set(entered))) or 'none'),
            cf == (3, 3) and entered == ['SR-7', 'SR-8']),
           ('each FOUND file`s sha256 opening as its row gives it, at (4)`s size: %s' % ', '.join(asked_ok), sorted(asked_ok) == entered),
           ('each row entered has the seat`s read and a key; each row not found is carried by one line', all(r in READS and r in KEYS for r in entered)
            and all(r in WAITING for r in ROWS if r not in entered)),
           ('the gate item closed by both found rows, by one closing line (%d)' % len(closes), len(closes) == 1),
           ('the papers on main at %s, %s an ancestor; OPEN_TRAILS and BIBLIOGRAPHY at HEAD the bytes at %s' % (pp_head[:8], PP_BASE, PP_BASE),
            branch == 'main' and anc and base_o == pin_o and base_b == pin_b),
           ('OPEN_TRAILS` and BIBLIOGRAPHY`s working files their bytes at HEAD, no carriage return, a final line end',
            work_o == base_o.encode('utf-8') and work_b == base_b.encode('utf-8') and b'\r' not in work_o + work_b
            and base_o.endswith(NL) and base_b.endswith(NL)),
           ('section 14 stands once at HEAD, its table`s last row at :%s, nothing after it but blank lines' % at14,
            base_b.count('## §14 ') == 1 and tail_ok),
           ('each key held at HEAD in a row naming the same file`s full sha256, so a second row under it (held: %s)' % (', '.join(keys_held) or 'none'),
            sorted(keys_held) == sorted(x['key'] for x in rows)),
           ('PLANTED: a key the file does not hold (MazurWiles1985) read as not held', not p_held),
           ('the gate items` names absent at HEAD (held: %s)' % (', '.join(gate_ids_held) or 'none'), not gate_ids_held),
           ('the texts name no order (named: %s)' % (', '.join(named) or 'none'), not named),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %s ; wanted none moved' % (
               len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
               moved or 'none'), not moved and set(oa) == set(ob)),
           ('each section 14 row four pipes unescaped, three cells (otherwise: %s)' % (pipes or 'none'), not pipes),
           ('PLANTED: a row of five pipes refused by the pipe count', p_pipes is True),
           ('each appended line`s backticks paired (odd: %s)' % (ticks or 'none'), not ticks),
           ('each text entered one time, absent at HEAD', once),
           ('BIBLIOGRAPHY`s lines at HEAD unchanged around the new rows, OPEN_TRAILS` bytes a prefix (%d to %d ; %d to %d lines)' % (
               len(OL) - 1, len(NO) - 1, len(BL) - 1, len(NB) - 1),
            new_o.startswith(base_o) and at14 is not None and NB[:at14] == BL[:at14] and NB[at14 + len(rows):] == BL[at14:]),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(app_all), HM.count(app_all) == 0)]
    ok = all(o for _w, o in ctl)
    ROWHEAD = '## THE ROWS [SR-4] TO [SR-8] (data/b788_texts.txt :4 to :12), EACH ENTERED OR CARRIED'
    P = ['%s -- (R398)(4): THE SOURCE ROWS [SR-4] TO [SR-8], READ BY THE SEAT, AND THE LEDGER LINES, READ %s by tools/b788_ledgers.py '
         '%s; the papers` repository at HEAD %s' % (ACT, utc(), mode, pp_head[:8]),
         '### each row whose file the finder found, entered in BIBLIOGRAPHY.md`s section 14 after its last row with the seat`s read; one closing',
         '### line for the gate item the rows entered close, at OPEN_TRAILS` end, a blank line before it. No folder, file name or path of the author`s.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', ROWHEAD]
    for x in rows:
        P.append('  %s | ENTERED as a second row of `%s` | file %d, %s bytes, sha256 %s, depth %d, modified %s | read at %s | BIBLIOGRAPHY.md :%d' % (
            x['row'], x['key'], x['file_no'], format(x['size'], ','), x['sha256'], x['depth'], x['modified'], x['place'], x['bib_line']))
        P.append('        THE SEAT`S READ: %s.' % x['read'].replace('’', "'"))
        for d in x['differs']:
            P.append('        WHERE THE SEAT`S READ DIFFERS FROM THE ROW OR IS NARROWER: %s' % d)
    for r in ROWS:
        if r not in F:
            gn, paper, item, at, cite = WAITING[r]
            P.append('  %s | NOT FOUND, CARRIED BY ONE LINE OF THE CLOSING, nothing written from it and nothing waiting on it ((4)) | %s | b786`s gate %s '
                     '(%s) ITEM %s at %s stays open (relay %s)' % (r, ' ; '.join(w for rr, w in other if rr == r), gn, paper, item, at, cite))
    P += ['', '### ### **(4): ROWS ENTERED %d OF 5, CARRIED %d ; GATE ITEMS CLOSED %d OF 3 ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(rows), 5 - len(rows), len(closes), sum(1 for _w, o in ctl if o), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE TEXT TO BE SET (BIBLIOGRAPHY.md, then OPEN_TRAILS.md)')
    for x in [x['bib_text'] for x in rows] + [t for _k, t in closes]:
        print('    ' + x)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED')
    for p in (SBANK, SJSON, LBANK, LJSON):
        if os.path.exists(p):
            die('%s STANDS ALREADY' % os.path.basename(p))
    for rel, new in ((BIB, new_b), (OT, new_o)):
        p = os.path.join(PP, *rel.split('/'))
        data = new.encode('utf-8')
        with open(p + '.tmp', 'wb') as f:
            f.write(data)
        os.replace(p + '.tmp', p)
        if open(p, 'rb').read() != data:
            die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILES WRITTEN; READ THEM)' % rel)
    led = [dict(key=x['row'], file=BIB, line=x['bib_line'], sha256=sha(x['bib_text'])) for x in rows]
    led += [dict(key=k, file=OT, line=NO.index(t, len(OL) - 1) + 1, sha256=sha(t)) for k, t in closes]
    LP = P + ['', '## THE LINES WRITTEN: key | file | line | sha256 of the text']
    LP += ['  [%s] | %s | :%d | %s' % (r['key'], r['file'], r['line'], r['sha256'][:16]) for r in led]
    LP += ['', '### ### **WRITTEN: BIBLIOGRAPHY %d TO %d LINES, sha256 %s ; OPEN_TRAILS %d TO %d LINES, sha256 %s ; TEXTS %d OF %d.**' % (
        len(BL) - 1, len(NB) - 1, sha(new_b)[:16], len(OL) - 1, len(NO) - 1, sha(new_o)[:16], len(led), len(rows) + len(closes))]
    out = NL.join(LP) + NL
    if sum(out.lower().count(x.lower()) for x in I) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILES WRITTEN; READ THEM)')
    S = P[:P.index('## THE CONTROLS')] + P[P.index(ROWHEAD):]
    with open(SBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(S) + NL)
    with open(SJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, find_sha256=fsha, rows=rows, carried=[r for r in ROWS if r not in F]),
                           ensure_ascii=False, indent=1) + NL)
    with open(LBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    with open(LJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, lines=led, trail_sha256=sha(new_o), bib_sha256=sha(new_b),
                                controls=[[w, o] for w, o in ctl]), ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(LP[len(P):]))
    print('written BIBLIOGRAPHY.md and OPEN_TRAILS.md in the papers` repository; data/b788_sources.txt and .json; data/b788_ledgers.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1])
    sys.exit('usage: tools/b788_ledgers.py ledgers dry|write')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
