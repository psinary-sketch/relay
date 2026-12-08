# -*- coding: utf-8 -*-
"""tools/b786_ledgers.py -- b786, (R396)(4): THE SOURCE ROWS b785 HELD TO THE AUTHOR'S HAND. Each row of [SR-2] and [SR-4] whose file
tools/b786_sources.py found (data/b786_sources_find.txt) enters BIBLIOGRAPHY.md's section 14 "in the form of its two rows" (:465, :466), with
the seat's read at the place the row names (the seat's read governing where it differs, each difference printed), and data/b786_sources.txt
and .json; the gate item it closes takes its closing line appended to OPEN_TRAILS in the form of b785's (:20707, :20709). A row not found:
nothing is written from it, nothing waits on it, and it is carried by one line ((4)).

tools/b785_ledgers.py's route under this act's name, written by the Write tool and committed before its run: no new section (section 14
stands, its table ending at :466; each row appended straight after the table's last row, the table kept whole), and no order line ((R396)
enters none). The seat's read (READS below) was made at 13:5xZ on 8 December of the staged copy (tools/b786_sources.py stage, its sha256 read
back equal): page 1 whole by its text layer (pypdf), p. 6 at Theorem 4 and p. 8 at its reference [1], the page numbers read off the pages.

  ledgers dry|write   write: BIBLIOGRAPHY.md and OPEN_TRAILS.md in the papers' repository; data/b786_sources.txt and .json;
                      data/b786_ledgers.txt and .json, each text by its file, its line and its sha256.

No PLACE-papers line is printed but the texts appended; the identifiers and the account are counted, never printed; no git write; nothing
fetched. A control not as wanted holds the whole write.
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
import b786_worklist as K   # noqa: E402

ACT, NL, PP = 'b786', '\n', K.PP
TEXTS, TEXTS_SHA = os.path.join(D, 'b785_texts.txt'), 'e72e061de5535565'
FIND = os.path.join(D, 'b786_sources_find.txt')
PP_BASE = '6b77fa51'     # ### the papers' head the ruling read; this act's commits since (the editions, REGISTRY) touch neither ledger
OT, BIB = 'OPEN_TRAILS.md', 'BIBLIOGRAPHY.md'
SBANK, SJSON = os.path.join(D, 'b786_sources.txt'), os.path.join(D, 'b786_sources.json')
LBANK, LJSON = os.path.join(D, 'b786_ledgers.txt'), os.path.join(D, 'b786_ledgers.json')
ROWS = ('SR-2', 'SR-4')
SIZE_NOW = {'SR-2': 261932}   # ### (R396)(4)
LAST14 = '| `CasselsFrohlich1976` |'   # ### section 14's last row at the base (:466), after which each row is appended

# ### the key by the file's cite-key rule (BIBLIOGRAPHY.md :7, "Pre-arXiv items take an author-year key", as b785 read it for its two rows):
# ### the notes are dated 9 April 2022 and carry no arXiv number; Rudnick stands on no key at the base (the seat's search, 13:5xZ)
KEYS = {'SR-2': 'Rudnick2022'}
READS = {
    'SR-2': dict(
        work=('Z. Rudnick, Analytic number theory, Spring 2022: Ankeny’s theorem for the rational function field, lecture notes dated '
              '9 April 2022, 8 pages, unrefereed'),
        place='page 1 whole; p. 6 at Theorem 4; p. 8 at its reference [1]',
        file='the author’s file of the notes (8 pages)',
        read=('page 1 read whole at text by the seat on 8 December from the author’s file, by its text layer, with p. 6 at Theorem 4 and p. 8 '
              'at its reference [1], the page numbers read off the pages. Page 1 gives the title “Analytic Number Theory, Spring 2022: '
              'Ankeny’s Theorem for the Rational Function Field”, Ze’ev Rudnick, dated April 9, 2022; it states that Ankeny’s theorem (1952), '
              'assuming the Generalized Riemann Hypothesis “for all Dirichlet L-functions”, gives for every nontrivial subgroup G of (Z/NZ)* '
              'a residue a = O((log N)²) not in G, and names as its first application that the least non-residue modulo a large prime p is '
              'at most O((log p)²); p. 6, “Theorem 4. Assume GRH. Then n(p) ≪ (log p)²”; p. 8, “[1] N.C. Ankeny, The least quadratic non '
              'residue. Ann. of Math. (2) 55, (1952). 65–72”. Not read by the seat: the rest; the block [S] row gives the notes read whole at '
              'the navigator’s seat on 6 December'),
        differs=['the title, the seat`s to read by the row: page 1 gives "Analytic Number Theory, Spring 2022: Ankeny`s Theorem for the '
                 'Rational Function Field", which agrees with Balance and Positivity v1.0.2 :190; nothing is carried to that paper`s next edition',
                 'the row says "every proper subgroup"; page 1 says "every nontrivial subgroup", and p. 7 says "any proper subgroup"',
                 'the row gives the size 245,114 bytes; the file is 261,932 bytes at the digest the row gives, as (R396)(4) and part 3 (ck) restate it',
                 'the seat read page 1, p. 6 and p. 8, not the notes whole; the reference [1] gives Ankeny`s title, which the row does not'],
        gate=('4', 'BALANCE AND POSITIVITY v1.0.2', '1', ':190',
              'its reference line says Rudnick’s notes were read whole, with no bibliography row and no bank of the notes, and the record could '
              'not say which statement the notes give for :98’s bound on the least quadratic non-residue',
              'data/b784_gate_read_BAL.txt :34-:39',
              'The notes give it on page 1, as Ankeny’s first application, and as their Theorem 4 at p. 6, on the Generalized Riemann Hypothesis; '
              'the title on page 1 agrees with :190')),
}
WAITING = {'SR-4': ('8', 'THE THIRD IDENTITY ELEMENT OF ARITHMETIC v4.1', '1', ':262', 'data/b784_gate_read_TIE.txt :38-:45')}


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
    if not all(r in s for r in ROWS):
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
    import b786_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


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
                         bib_text='| `%s` | %s | `READ-AT-CONTENT` — %s (the block [S] of `(R395)`, %s, entered under `(R396)`(4); relay '
                                  '`data/b786_sources.txt`, %s); %s as b786 found it: %s bytes, sha256 `%s` |' % (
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
    for x in rows:
        gn, paper, item, at, what, cite, more = READS[x['row']]['gate']
        closes.append(('B784-GATE-%s-ITEM-%s' % (gn, item),
                       'B784-GATE-%s-ITEM-%s CLOSED at b786 under `(R396)`(4): b784’s gate %s, %s, its ITEM %s at %s, where %s. The record now holds '
                       'that file, the seat’s own read of 8 December from %s (%s bytes, sha256 `%s`), entered as `%s` (BIBLIOGRAPHY.md :%d; relay '
                       '`data/b786_sources.txt`, %s). No edition is needed for it ((4)).%s (relay `%s`)' % (
                           gn, item, gn, paper, item, at, what, READS[x['row']]['file'], format(x['size'], ','),
                           x['sha256'], x['key'], x['bib_line'], x['row'], (' ' + more + '.') if more else '', cite)))
    new_o = base_o + ''.join(NL + t + NL for _k, t in closes)
    NO = new_o.split(NL)
    app_all = NL.join([x['bib_text'] for x in rows] + [t for _k, t in closes])
    ob, oa = dict(O.read(OL)), dict(O.read(NO))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    named = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', app_all)))
    keys_held = [x['key'] for x in rows if ('`%s`' % x['key']) in base_b]
    p_held = '`CasselsFrohlich1976`' in base_b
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
    ctl = [('the texts bank at its banked bytes (sha256 %s): [S] SR-2 and SR-4' % TEXTS_SHA, True),
           ('the find bank (sha256 %s): controls %d of %d ; rows FOUND %s ; NOT ENTERED %s' % (fsha, cf[0], cf[1], ', '.join(entered) or 'none',
                                                                                            ', '.join(sorted(set(r for r, _w in other) - set(entered))) or 'none'),
            cf == (3, 3) and entered == ['SR-2']),
           ('each FOUND file`s sha256 opening as its row gives it, at (4)`s size: %s' % ', '.join(asked_ok), sorted(asked_ok) == entered),
           ('each row entered has the seat`s read and a key; each row not found is carried by one line', all(r in READS and r in KEYS for r in entered)
            and all(r in WAITING for r in ROWS if r not in entered)),
           ('the papers on main at %s, %s an ancestor; OPEN_TRAILS and BIBLIOGRAPHY at HEAD the bytes at %s' % (pp_head[:8], PP_BASE, PP_BASE),
            branch == 'main' and anc and base_o == pin_o and base_b == pin_b),
           ('OPEN_TRAILS` and BIBLIOGRAPHY`s working files their bytes at HEAD, no carriage return, a final line end',
            work_o == base_o.encode('utf-8') and work_b == base_b.encode('utf-8') and b'\r' not in work_o + work_b
            and base_o.endswith(NL) and base_b.endswith(NL)),
           ('section 14 stands once at HEAD, its table`s last row at :%s, nothing after it but blank lines' % at14,
            base_b.count('## §14 ') == 1 and tail_ok),
           ('each new key absent at HEAD (held: %s)' % (', '.join(keys_held) or 'none'), not keys_held),
           ('PLANTED: a key the file holds (CasselsFrohlich1976) read as held', p_held),
           ('the gate items` names absent at HEAD (held: %s)' % (', '.join(gate_ids_held) or 'none'), not gate_ids_held),
           ('the texts name no order (named: %s)' % (', '.join(named) or 'none'), not named),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %s ; wanted none moved' % (
               len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
               moved or 'none'), not moved and set(oa) == set(ob)),
           ('each section 14 row four pipes unescaped, three cells (otherwise: %s)' % (pipes or 'none'), not pipes),
           ('PLANTED: a row of five pipes refused by the pipe count', p_pipes is True),   # ### mended before the write: the first dry (13:57:05Z) wanted False, the predicate inverted
           ('each appended line`s backticks paired (odd: %s)' % (ticks or 'none'), not ticks),
           ('each text entered one time, absent at HEAD', once),
           ('BIBLIOGRAPHY`s lines at HEAD unchanged around the new row, OPEN_TRAILS` bytes a prefix (%d to %d ; %d to %d lines)' % (
               len(OL) - 1, len(NO) - 1, len(BL) - 1, len(NB) - 1),
            new_o.startswith(base_o) and at14 is not None and NB[:at14] == BL[:at14] and NB[at14 + len(rows):] == BL[at14:]),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(app_all), HM.count(app_all) == 0)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R396)(4): THE SOURCE ROWS b785 HELD TO THE AUTHOR`S HAND, READ BY THE SEAT, AND THE LEDGER LINES, READ %s by tools/b786_ledgers.py '
         '%s; the papers` repository at HEAD %s' % (ACT, utc(), mode, pp_head[:8]),
         '### each row whose file the finder found, entered in BIBLIOGRAPHY.md`s section 14 after its last row with the seat`s read; one closing',
         '### line for each gate item a row entered closes, at OPEN_TRAILS` end, a blank line before it. No folder, file name or path of the author`s.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ROWS [SR-2] AND [SR-4] (data/b785_texts.txt :8, :10), EACH ENTERED OR CARRIED']
    for x in rows:
        P.append('  %s | ENTERED as `%s` | file %d, %s bytes, sha256 %s, depth %d, modified %s | read at %s | BIBLIOGRAPHY.md :%d' % (
            x['row'], x['key'], x['file_no'], format(x['size'], ','), x['sha256'], x['depth'], x['modified'], x['place'], x['bib_line']))
        P.append('        THE SEAT`S READ: %s.' % x['read'].replace('’', "'"))
        for d in x['differs']:
            P.append('        WHERE THE SEAT`S READ DIFFERS FROM THE ROW OR IS NARROWER: %s' % d)
    for r in ROWS:
        if r not in F:
            gn, paper, item, at, cite = WAITING[r]
            P.append('  %s | NOT FOUND, CARRIED BY ONE LINE OF THE CLOSING, nothing written from it and nothing waiting on it ((4)) | %s | b784`s gate %s '
                     '(%s) ITEM %s at %s stays open (relay %s)' % (r, ' ; '.join(w for rr, w in other if rr == r), gn, paper, item, at, cite))
    P += ['', '### ### **(4): ROWS ENTERED %d OF 2, CARRIED %d ; GATE ITEMS CLOSED %d OF 2 ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(rows), 2 - len(rows), len(closes), sum(1 for _w, o in ctl if o), len(ctl),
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
    S = P[:P.index('## THE CONTROLS')] + P[P.index('## THE ROWS [SR-2] AND [SR-4] (data/b785_texts.txt :8, :10), EACH ENTERED OR CARRIED'):]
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
    print('written BIBLIOGRAPHY.md and OPEN_TRAILS.md in the papers` repository; data/b786_sources.txt and .json; data/b786_ledgers.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1])
    sys.exit('usage: tools/b786_ledgers.py ledgers dry|write')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
