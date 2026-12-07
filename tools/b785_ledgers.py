# -*- coding: utf-8 -*-
"""tools/b785_ledgers.py -- b785, (R395)(10): THE LEDGER LINES. [S]: each row of block [S] whose file tools/b785_sources.py found
(data/b785_sources_find.txt) enters BIBLIOGRAPHY.md as a row of a new section 14 in the form of section 13, as (R390)(5) had it, with the
seat's own read at the place the row names (the seat's read governing where it differs, each difference printed), and data/b785_sources.txt
and .json; a row whose file was not found enters nothing and is named as waiting on the author's hand. Each row entered closes the gate items
of b784 that name its line, by one closing line appended to OPEN_TRAILS for each. [O]: the one order, one line at OPEN_TRAILS' end, as block
[O] writes it. [C] stands in data/b785_corrigendum.txt (Component 0).

tools/b784_ledgers.py's form under this act's name, written by the Write tool and committed before its run. The seat's reads (READS below)
were made between 16:41Z and 16:45Z on 7 December of the staged copies (tools/b785_sources.py stage, each copy's sha256 read back equal): SR-1's
image by the Read tool, p. 307 whole; SR-3's PDF by its text layer (pypdf), pp. 128-129 at the file's pages 11 and 12, the page numbers
read off the pages themselves.

  ledgers dry|write   write: BIBLIOGRAPHY.md and OPEN_TRAILS.md in the papers' repository; data/b785_sources.txt and .json;
                      data/b785_ledgers.txt and .json, each text by its file, its line and its sha256.
  readback            one ls-remote of the papers' main; each line of data/b785_ledgers.json read by git show of that commit and compared
                      by its sha256; data/b785_ledgers_readback.txt.

No PLACE-papers line is printed but the texts appended; the identifiers and the account are counted, never printed; no git write; nothing
fetched but the one ls-remote of readback. A control not as wanted holds the whole write.
"""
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
import b785_worklist as K   # noqa: E402

ACT, NL, PP = 'b785', '\n', K.PP
TEXTS, TEXTS_SHA = os.path.join(D, 'b785_texts.txt'), 'e72e061de5535565'
FIND = os.path.join(D, 'b785_sources_find.txt')
PP_PIN = 'ab9296a0'     # ### the papers' head the ruling read; no papers commit at this act before this one
OT, BIB = 'OPEN_TRAILS.md', 'BIBLIOGRAPHY.md'
SBANK, SJSON = os.path.join(D, 'b785_sources.txt'), os.path.join(D, 'b785_sources.json')
LBANK, LJSON = os.path.join(D, 'b785_ledgers.txt'), os.path.join(D, 'b785_ledgers.json')
RBANK = os.path.join(D, 'b785_ledgers_readback.txt')
NEW_ORDER = 'W-ORD-READ-KEYS-CARRY-SOURCE-ROWS'
ROWS = ('SR-1', 'SR-2', 'SR-3', 'SR-4')

# ### the key of each new work by the file's cite-key rule (BIBLIOGRAPHY.md :7, "Pre-arXiv items take an author-year key"); the second note
# ### of Davenport and Heilbronn beside `DavenportHeilbronn1936` (:290, the first note, p. 181) by the note's own subtitle; held or not by the
# ### seat's search at ab9296a0 over every key (133 keys): Davenport, Heilbronn, Rudnick, Ankeny, Cassels and a year with a letter after it
# ### stand on no key but DavenportHeilbronn1936, Heilbronn-CollectedPapers and Davenport-MNT, each another work
KEYS = {'SR-1': 'DavenportHeilbronn1936-II', 'SR-3': 'CasselsFrohlich1976'}
# ### the seat's reads, each at the place block [S] names; 'work' the reference as the seat enters it; 'differs' each point where the seat's
# ### read differs from the row or is narrower than it ((10): "where the seat's read differs from the row, the seat's governs and the
# ### difference is printed")
READS = {
    'SR-1': dict(
        work='Davenport and Heilbronn, On the zeros of certain Dirichlet series (second paper), J. London Math. Soc. 11 (1936), 307–312',
        place='p. 307, the opening page, whole',
        file='the author’s image of p. 307',
        read=('p. 307 read whole at text by the seat on 7 December from the author’s image of the page. It opens “In our previous paper we '
              'proved that”, for a positive definite quadratic form Q(x, y) = ax² + bxy + cy² with integer coefficients and a fundamental '
              'discriminant d = b² − 4ac with the class-number h(d) even, the function ζ(s, Q) has an infinity of zeros for σ > 1; “In this '
              'paper we shall prove that this also holds if h(d) is odd and greater than 1”. Its §2 gives, for σ > 1, ζ(s, Q) = (2/h(d)) '
              'Σ over the characters χ of the class-group of the conjugate of χ at the ideal-class of Q times L(s, χ), cited “Loc. cit., §4”. '
              'Its footnotes: received 28 May 1936, read 18 June 1936; the previous paper at J. London Math. Soc. 11 (1936), 181–185. Not '
              'read: pp. 308–312. The page prints no journal name and no last page of its own; those rest on the block [S] row and on the '
              'contents of the Collected Papers (:291)'),
        differs=['the image found is the 87,916-byte one the row names as reaching the navigator on 6 December; the 191,361-byte image '
                 'stands at no file of that size at the place, and the row says either serves',
                 'the page prints no journal name and no last page for this paper; "J. London Math. Soc. 11 (1936), 307–312" rests on the '
                 'row and on the Collected Papers\' contents (BIBLIOGRAPHY.md :291), not on the page read'],
        gate=('7', 'THE RESIDUE OF THE RIEMANN HYPOTHESIS v2.5', '4', ':315',
              'its reference line says the opening page of each note of Davenport and Heilbronn (pp. 181 and 307) was read at text',
              'data/b784_gate_read_RES.txt :53',
              'The same line stands in the criterion paper v3.2, The Epstein Control Object v1.2, Invariance Barriers v2.3 and Which '
              'Structure Confines v3.1.1, each served by the same row and none named as an item of its own gate')),
    'SR-3': dict(
        work=('Cassels and Fröhlich, Hans Arnold Heilbronn, Biographical Memoirs of Fellows of the Royal Society 22 (1976), the volume as '
              'the block [S] row gives it, DOI 10.1098/rsbm.1976.0005 on each page'),
        place='pp. 128–129',
        file='the author’s file of the memoir (18 pages)',
        read=('pp. 128–129 read at text by the seat on 7 December from the author’s file, by its text layer at the file’s pages 11 and 12, '
              'the page numbers read off the pages. Papers 10 and 11 of Heilbronn’s list, both with Davenport, define Epstein’s zeta-function '
              'of a definite binary form with integral coefficients and discriminant −d; when h(−d) = 1 it is a Dedekind zeta-function with '
              'an Euler product and has no zeros in ℜs > 1; Potter and Titchmarsh had shown infinitely many zeros on ℜs = ½ whatever h(−d); '
              '“In these two papers it is shown that if h(−d) ≠ 1 there are always infinitely many zeros in ℜs > 1”; for later information '
              'on the zeros of Epstein’s zeta-functions it points to Stark 1967b, and p. 128 names Stark 1967a for the class-number-one '
              'problem. Paper 10 also treats the Hurwitz zeta-function at a rational or transcendental parameter. Not read: the rest'),
        differs=['the row says the memoir refers to Stark 1967; the pages give Stark 1967b for the zeros of Epstein\'s zeta-functions and '
                 'Stark 1967a, on p. 128, for the class-number-one problem',
                 'the volume number 22 stands on no page read; the pages carry the DOI 10.1098/rsbm.1976.0005 and the running title '
                 'Biographical Memoirs'],
        gate=('2', 'THE EPSTEIN CONTROL OBJECT AT DISCRIMINANT −23 v1.2', '1', ':528',
              'its reference line says pp. 128–129 of Cassels and Fröhlich’s memoir were read at text, with no record of the read',
              'data/b784_gate_read_EPS.txt :37-:41', '')),
}
WAITING = {'SR-2': ('4', 'BALANCE AND POSITIVITY v1.0.2', '1', ':190', 'data/b784_gate_read_BAL.txt :34-:37'),
           'SR-4': ('8', 'THE THIRD IDENTITY ELEMENT OF ARITHMETIC v4.1', '1', ':262', 'data/b784_gate_read_TIE.txt :38-:45')}
HEAD14 = '## §14 — THE SOURCES READ FOR THE LEAN ACT’S THIRD CUT, ENTERED BY THEIR BYTES AND READ BY THE SEAT *(added %s, b785)*'
PARA14 = ('*Entered under `(R395)`(10) (relay `data/b785_sources.txt`), in the form of §13, as `(R390)`(5) had it: each row of the block [S] of '
          '`(R395)` whose file b785 found where the author’s fetches land, by its size and the opening of its sha256, read by the seat at '
          'the place the row names, the seat’s read governing where it differs from the row. A row whose file was not found enters nothing '
          'here and waits on the author’s hand. No entry above this section is edited.*')
TABLE14 = ['| key | work | grade in this corpus |', '|:--|:--|:--|']


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    sys.exit('### %s -- NOTHING WRITTEN' % msg)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def at_head(rel):
    t, rc = g(PP, 'show', 'HEAD:%s' % rel)
    if rc != 0:
        die('%s ABSENT AT THE PAPERS` HEAD' % rel)
    return t


def cell(s):
    return s.replace('`', "'").replace('|', '\\|').strip()


def texts():
    with open(TEXTS, 'rb') as f:
        b = f.read()
    if sha(b)[:16] != TEXTS_SHA or b'\r' in b:
        die('THE TEXTS BANK IS NOT ITS BANKED BYTES (sha256 %s)' % sha(b)[:16])
    L = b.decode('utf-8').split(NL)
    o = [l for l in L if l.startswith(NEW_ORDER + ' ')]
    s = dict((m.group(1), m.group(2)) for m in (re.match(r'^\[(SR-\d)\] (.*)$', l) for l in L) if m)
    if len(o) != 1 or sorted(s) != list(ROWS):
        die('THE TEXTS BANK GIVES [O] %d TIMES AND [S] ROWS %s' % (len(o), sorted(s)))
    return o[0], s


def found():
    """{row: (file number, size, full sha256, depth, modified)} for each FOUND file of the find bank; its controls; the find bank's sha256."""
    b = open(FIND, 'rb').read()
    t = b.decode('utf-8')
    out = {}
    for m in re.finditer(r'^  (SR-\d)\s*\| file (\d) \| ([\d,]+) bytes \| [0-9a-f]+ \| FOUND \| ([0-9a-f]{64}) \| .*?depth (\d+), modified (\S+)$', t, re.M):
        out[m.group(1)] = (int(m.group(2)), int(m.group(3).replace(',', '')), m.group(4), int(m.group(5)), m.group(6))
    c = re.search(r'CONTROLS (\d+) OF (\d+) AS WANTED', t)
    other = re.findall(r'^  (SR-\d)\s*\| file \d \| [\d,]+ bytes \| [0-9a-f]+ \| NOT ENTERED \| - \| (.*)$', t, re.M)
    return out, ((int(c.group(1)), int(c.group(2))) if c else (0, -1)), other, sha(b)[:16]


def ids():
    import b779_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def ledgers(mode):
    import card as C
    import hostmask as HM
    import orders as O
    otext, stext = texts()
    F, cf, other, fsha = found()
    day = time.strftime('%Y-%m-%d', time.gmtime())
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    origin = g(PP, 'rev-parse', 'origin/main')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    base_o, base_b = at_head(OT), at_head(BIB)
    work_o = open(os.path.join(PP, OT), 'rb').read()
    work_b = open(os.path.join(PP, BIB), 'rb').read()
    OL, BL = base_o.split(NL), base_b.split(NL)
    entered = [r for r in ROWS if r in F]
    # ### [S]: the rows of section 14, each with its file's size and full sha256 from the find bank
    rows = []
    for r in entered:
        n, z, h, dep, mt = F[r]
        R = READS[r]
        rows.append(dict(row=r, key=KEYS[r], file_no=n, size=z, sha256=h, depth=dep, modified=mt, work=R['work'], place=R['place'],
                         read=R['read'], differs=R['differs'],
                         bib_text='| `%s` | %s | `READ-AT-CONTENT` — %s (the block [S] of `(R395)`, %s; relay `data/b785_sources.txt`, %s); %s as b785 '
                                  'found it: %s bytes, sha256 `%s` |' % (KEYS[r], cell(R['work']), cell(R['read']).rstrip('.'), r, r, R['file'],
                                                                          format(z, ','), h)))
    app = ['---', '', HEAD14 % day, '', PARA14, ''] + TABLE14 + [x['bib_text'] for x in rows]
    new_b = base_b + NL + NL.join(app) + NL
    NB = new_b.split(NL)
    for x in rows:
        x['bib_line'] = NB.index(x['bib_text'], len(BL) - 1) + 1
    # ### OPEN_TRAILS: [O], then one closing line for each gate item a row entered closes
    closes = []
    for x in rows:
        gn, paper, item, at, what, cite, more = READS[x['row']]['gate']
        closes.append(('B784-GATE-%s-ITEM-%s' % (gn, item),
                       'B784-GATE-%s-ITEM-%s CLOSED at b785 under `(R395)`(10): b784’s gate %s, %s, its ITEM %s at %s, where %s. The record now holds '
                       'that read, the seat’s own of 7 December from %s (%s bytes, sha256 `%s`), entered as `%s` (BIBLIOGRAPHY.md :%d; relay '
                       '`data/b785_sources.txt`, %s). No edition is needed for it ((10)).%s (relay `%s`)' % (
                           gn, item, gn, paper, item, at, what, READS[x['row']]['file'], format(x['size'], ','),
                           x['sha256'], x['key'], x['bib_line'], x['row'], (' ' + more + '.') if more else '', cite)))
    o_texts = [('O', otext)] + closes
    new_o = base_o + ''.join(NL + t + NL for _k, t in o_texts)
    NO = new_o.split(NL)
    app_all = NL.join(app + [t for _k, t in o_texts])
    # ### the controls
    ob, oa = dict(O.read(OL)), dict(O.read(NO))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    named = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', NL.join(t for _k, t in o_texts))))
    p_ord = sum(1 for l in OL if 'W-ORD-NO-SUCH-ORDER-PLANTED' in l)
    keys_held = [x['key'] for x in rows if ('`%s`' % x['key']) in base_b]
    p_held = '`DavenportHeilbronn1936`' in base_b
    gate_ids_held = [k for k, _t in closes if k in base_o]
    I = ids()
    low = (app_all + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(app_all.split(NL), sc).values())
    pipes = [x['row'] for x in rows if len(re.findall(r'(?<!\\)\|', x['bib_text'])) != 4]
    ticks = [i + 1 for i, l in enumerate(app + [t for _k, t in o_texts]) if l.count('`') % 2]
    once = all(base_o.count(t) == 0 and new_o.count(t) == 1 for _k, t in o_texts) and all(base_b.count(x['bib_text']) == 0 and new_b.count(x['bib_text']) == 1 for x in rows)
    asked_ok = [x['row'] for x in rows if x['sha256'].startswith(re.findall(r'sha256 opening ([0-9a-f]+)', stext[x['row']])[x['file_no'] - 1])]
    ctl = [('the texts bank at its banked bytes (sha256 %s): [O] once, [S] SR-1 to SR-4' % TEXTS_SHA, True),
           ('the find bank (sha256 %s): controls %d of %d ; rows FOUND %s ; NOT ENTERED %s' % (fsha, cf[0], cf[1], ', '.join(entered) or 'none',
                                                                                            ', '.join(sorted(set(r for r, _w in other) - set(entered))) or 'none'),
            cf == (2, 2) and entered == ['SR-1', 'SR-3']),
           ('each FOUND file`s sha256 opening as its row gives it: %s' % ', '.join(asked_ok), sorted(asked_ok) == entered),
           ('each row entered has the seat`s read and a key, each row not found has none entered', all(r in READS and r in KEYS for r in entered)),
           ('the papers on main at %s, origin/main %s, the ruling`s %s (no papers commit before this one)' % (pp_head[:8], origin[:8], PP_PIN),
            branch == 'main' and pp_head.startswith(PP_PIN) and origin.startswith(PP_PIN)),
           ('OPEN_TRAILS` and BIBLIOGRAPHY`s working files their bytes at HEAD, no carriage return, a final line end',
            work_o == base_o.encode('utf-8') and work_b == base_b.encode('utf-8') and b'\r' not in work_o + work_b
            and base_o.endswith(NL) and base_b.endswith(NL)),
           ('each new key absent at HEAD (held: %s)' % (', '.join(keys_held) or 'none'), not keys_held),
           ('PLANTED: a key the file holds (DavenportHeilbronn1936) read as held', p_held),
           ('no section 14 at HEAD', '## §14 ' not in base_b),
           ('the order [O] enters absent from OPEN_TRAILS at HEAD (%d lines)' % sum(1 for l in OL if NEW_ORDER in l), not any(NEW_ORDER in l for l in OL)),
           ('the orders the OPEN_TRAILS texts name: %s ; wanted %s alone' % (', '.join(named) or 'none', NEW_ORDER), named == [NEW_ORDER]),
           ('PLANTED: an order no line names counts 0 in OPEN_TRAILS (%d)' % p_ord, p_ord == 0),
           ('the gate items` names absent at HEAD (held: %s)' % (', '.join(gate_ids_held) or 'none'), not gate_ids_held),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %s ; wanted %s alone, OPEN' % (
               len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
               moved or 'none', NEW_ORDER),
            moved == [NEW_ORDER] and set(oa) == set(ob) | {NEW_ORDER} and (oa.get(NEW_ORDER) or {}).get('status') == 'OPEN'),
           ('each section 14 row four pipes unescaped, three cells (otherwise: %s)' % (pipes or 'none'), not pipes),
           ('each appended line`s backticks paired (odd: %s)' % (ticks or 'none'), not ticks),
           ('each text entered one time, absent at HEAD', once),
           ('OPEN_TRAILS` and BIBLIOGRAPHY`s bytes at HEAD prefixes of the new bytes (%d to %d ; %d to %d lines)' % (
               len(OL) - 1, len(NO) - 1, len(BL) - 1, len(NB) - 1), new_o.startswith(base_o) and new_b.startswith(base_b)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(app_all), HM.count(app_all) == 0)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R395)(10) [S] AND [O]: THE SOURCES READ BY THE SEAT AND THE LEDGER LINES, READ %s by tools/b785_ledgers.py %s; the papers` '
         'repository at HEAD %s' % (ACT, utc(), mode, pp_head[:8]),
         '### [S]: each row whose file the finder found, entered in BIBLIOGRAPHY.md`s new section 14 with the seat`s read; [O] and one closing line',
         '### for each gate item a row entered closes, at OPEN_TRAILS` end, a blank line before each. No folder, file name or path of the author`s.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ROWS OF BLOCK [S] (data/b785_texts.txt :7-:10), EACH ENTERED OR WAITING']
    for x in rows:
        P.append('  %s | ENTERED as `%s` | file %d, %s bytes, sha256 %s, depth %d, modified %s | read at %s | BIBLIOGRAPHY.md :%d' % (
            x['row'], x['key'], x['file_no'], format(x['size'], ','), x['sha256'], x['depth'], x['modified'], x['place'], x['bib_line']))
        P.append('        THE SEAT`S READ: %s.' % x['read'].replace('’', "'"))
        for d in x['differs']:
            P.append('        WHERE THE SEAT`S READ DIFFERS FROM THE ROW OR IS NARROWER: %s' % d)
    for r in ROWS:
        if r not in F:
            gn, paper, item, at, cite = WAITING[r]
            P.append('  %s | NOT FOUND, WAITING ON THE AUTHOR`S HAND, nothing written from it ((10)) | %s | b784`s gate %s (%s) ITEM %s at %s stays open '
                     '(relay %s)' % (r, ' ; '.join(w for rr, w in other if rr == r), gn, paper, item, at, cite))
    P += ['', '## THE OPEN_TRAILS TEXTS: [O] as block [O] writes it (data/b785_texts.txt :13), then the closing lines']
    P += ['', '### ### **(10) [S], [O]: ROWS ENTERED %d OF 4, WAITING %d ; GATE ITEMS CLOSED %d OF 4 ; [O] 1 OF 1, %s OPEN ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(rows), 4 - len(rows), len(closes), NEW_ORDER, sum(1 for _w, o in ctl if o), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE TEXT TO BE SET (BIBLIOGRAPHY.md, then OPEN_TRAILS.md)')
    for x in app + [t for _k, t in o_texts]:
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
    led += [dict(key=k, file=OT, line=NO.index(t, len(OL) - 1) + 1, sha256=sha(t)) for k, t in o_texts]
    LP = P + ['', '## THE LINES WRITTEN: key | file | line | sha256 of the text']
    LP += ['  [%s] | %s | :%d | %s' % (r['key'], r['file'], r['line'], r['sha256'][:16]) for r in led]
    LP += ['', '### ### **WRITTEN: BIBLIOGRAPHY %d TO %d LINES, sha256 %s ; OPEN_TRAILS %d TO %d LINES, sha256 %s ; TEXTS %d OF %d.**' % (
        len(BL) - 1, len(NB) - 1, sha(new_b)[:16], len(OL) - 1, len(NO) - 1, sha(new_o)[:16], len(led), len(rows) + len(o_texts))]
    out = NL.join(LP) + NL
    if sum(out.lower().count(x.lower()) for x in I) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILES WRITTEN; READ THEM)')
    S = [l for l in P if not l.startswith('## THE OPEN_TRAILS TEXTS')]
    with open(SBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(S[:S.index('## THE CONTROLS')] + S[S.index('## THE ROWS OF BLOCK [S] (data/b785_texts.txt :7-:10), EACH ENTERED OR WAITING'):]) + NL)
    with open(SJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, find_sha256=fsha, rows=rows, waiting=[r for r in ROWS if r not in F]),
                           ensure_ascii=False, indent=1) + NL)
    with open(LBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    with open(LJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, lines=led, trail_sha256=sha(new_o), bib_sha256=sha(new_b),
                                orders_entered=[NEW_ORDER], controls=[[w, o] for w, o in ctl]), ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(LP[len(P):]))
    print('written BIBLIOGRAPHY.md and OPEN_TRAILS.md in the papers` repository; data/b785_sources.txt and .json; data/b785_ledgers.txt and .json')
    return 0


def readback():
    if os.path.exists(RBANK):
        die('%s STANDS ALREADY' % os.path.basename(RBANK))
    j = json.load(open(LJSON, encoding='utf-8'))
    r = subprocess.run(['git', '-C', PP, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True)
    tip = (r.stdout.decode().split() or [''])[0]
    head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    P = ['%s -- (R395)(10): THE LEDGER LINES READ BACK AT THE PAPERS` REMOTE (%s, tools/b785_ledgers.py readback, read only but this bank)' % (ACT, utc()),
         '### one ls-remote of the papers` main: %s ; each line read by git show of that commit, compared with its sha256 in data/b785_ledgers.json' % tip[:8], '']
    eq = 0
    files = {}
    for x in j['lines']:
        if x['file'] not in files:
            files[x['file']] = g(PP, 'show', '%s:%s' % (tip, x['file']))[0].split(NL) if tip else []
        L = files[x['file']]
        ok = 1 <= x['line'] <= len(L) and sha(L[x['line'] - 1]) == x['sha256']
        eq += ok
        P.append('  [%s] | %s | :%d | %s' % (x['key'], x['file'], x['line'], 'EQUAL AT THE REMOTE' if ok else 'NOT EQUAL AT THE REMOTE'))
    P += ['', '### ### **READ BACK AT THE REMOTE MAIN %s: %d OF %d EQUAL ; THE TIP THE ACT PUSHED %s.**' % (tip[:8], eq, len(j['lines']),
                                                                                                    'YES' if tip and tip == head else 'NO')]
    out = NL.join(P) + NL
    print(out, end='')
    with open(RBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    return 0 if eq == len(j['lines']) else 1


def main(argv):
    if len(argv) == 2 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1])
    if argv == ['readback']:
        return readback()
    sys.exit('usage: tools/b785_ledgers.py ledgers dry|write | readback')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
