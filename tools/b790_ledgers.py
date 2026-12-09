"""tools/b790_ledgers.py -- b790, (R400)(4): THE SOURCE ROW [SR-9] OF PART 3'S BLOCK [S], AND THE ROWS [SR-4] TO [SR-6] OF (R398)'S. The row
whose file tools/b790_sources.py found (data/b790_sources_find.txt) enters BIBLIOGRAPHY.md's section 14 "in the form of its rows" (:465 to
:469), with the seat's read at the two places the row names (the seat's read governing where it differs, each difference printed), and
data/b790_sources.txt and .json. A row not found: nothing is written from it, and it is carried by one line ((4)).

tools/b788_ledgers.py's route under this act's name, written by the Write tool and committed before its run: no new section (section 14
stands, its table ending at :469; the row appended straight after the table's last row, the table kept whole), no order line and no
OPEN_TRAILS line ((4) enters none, and no gate item waits on [SR-9]). [SR-9]'s work stands under no key of the file (no row names Serre), so
it enters as a new row under the key `Serre2003`, the author and year as the section's rows key theirs. The section's last row is found as
the last table row after the section's head, since its key `1904.03123` stands twice in the file. The seat's read (READS below) was made at
13:22Z to 13:24Z on 9 December of the staged copy (tools/b790_sources.py stage, its sha256 read back equal), by its text layer (pypdf) at the
file's pages 1, 7, 8, 12 and 13, the pages numbered in the paper's own numbering 1 to 16.

  ledgers dry|write   write: BIBLIOGRAPHY.md in the papers' repository; data/b790_sources.txt and .json; data/b790_ledgers.txt and .json,
                      each text by its file, its line and its sha256.

No PLACE-papers line is printed but the text appended; the identifiers and the account are counted, never printed; no git write; nothing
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
import b790_worklist as K   # noqa: E402

ACT, NL, PP = 'b790', '\n', K.PP
TEXTS = ((os.path.join(D, 'b790_texts.txt'), '93bb704e91fc3110', ('SR-9',)),
         (os.path.join(D, 'b788_texts.txt'), '1ad8821b10208cc4', ('SR-4', 'SR-5', 'SR-6')))
FIND = os.path.join(D, 'b790_sources_find.txt')
PP_BASE = '4f41c3f3'     # ### the papers' head the ruling read; this act's commits before this route touch no ledger
BIB = 'BIBLIOGRAPHY.md'
SBANK, SJSON = os.path.join(D, 'b790_sources.txt'), os.path.join(D, 'b790_sources.json')
LBANK, LJSON = os.path.join(D, 'b790_ledgers.txt'), os.path.join(D, 'b790_ledgers.json')
ROWS = ('SR-9', 'SR-4', 'SR-5', 'SR-6')
SIZE_NOW = {}   # ### (R400)(4): each file at the size its row gives
HEAD14 = '## §14 '

KEYS = {'SR-9': 'Serre2003'}
READS = {
    'SR-9': dict(
        work=('J.-P. Serre, On a theorem of Jordan, Bull. Amer. Math. Soc. (N.S.) 40 (2003), 429–440 (also Math. Medley 29 (2002), 3–18), '
              'in the paper’s own numbering 1 to 16'),
        place='§5.3, the file’s pages 7 and 8, and the note 5.3, pages 12 and 13, by the text layer',
        file='the author’s file of the paper (16 pages)',
        read=('§5.3, “The case n = 3”, and the note 5.3 read whole at text by the seat on 9 December from the author’s file, by its text layer at '
              'the file’s pages 7 and 8 and 12 and 13, the page numbers read off the pages; page 1 gives the heads “Math. Medley, 29 (2002), 3-18” '
              'and “Bull. A.M.S., 40 (2003), 429-440”. §5.3: “The discriminant of f = x³ − x − 1 is −23; the polynomial f has a double root and a '
              'simple root mod 23; hence N₂₃(f) = 2”; for p ≠ 23, N_p(f) is 0 or 3 when (p/23) = 1 and 1 when (p/23) = −1, and in the first case 3 '
              'when p is of the form x² + xy + 6y² and 0 when it is of the form 2x² + xy + 3y²; “The smallest p of the form x² + xy + 6y² is 59”; '
              'F = q ∏ (1 − q^k)(1 − q^{23k}) is half the difference of the theta series of the two forms; “N_p(f) = a_p + 1 for all primes p”; '
              'the coefficients of F are multiplicative; “The q-series F is a newform of weight 1 and level 23”, its Dirichlet series the product '
              'over p of (1 − a_p p^{−s} + (p/23) p^{−2s})^{−1}. The note 5.3: the Galois closure L of the cubic field E = Q[X]/(f) has group S₃ '
              'and is unramified over K = Q(√−23), and “since h(−23) = 3, it is the Hilbert class field of K”; a prime ideal of K above p is '
              'principal exactly when p is represented by x² + xy + 6y²; the Artin L-function of the embedding of S₃ in GL₂(C) is characterised '
              'by “L(ρ, s) = ζ_E(s)/ζ(s)”; “Since S₃ is a dihedral group, Hecke’s theory applies and shows that” the series F with its '
              'coefficients “is a cusp form of weight 1 and level 23, with respect to the character ϵ”. Not read by the seat: the rest of the paper'),
        differs=['the row says "a prime of that field above p is principal"; the note`s prime is a prime ideal of K = Q(sqrt(-23)) above p, '
                 'the field the row names just before, so the row reads as the note does',
                 'the row says that F is a cusp form of weight 1 and level 23 by Hecke`s theory; the note adds "with respect to the character", '
                 'the quadratic character of K, which the row does not state'],
    ),
}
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
    s = {}
    for path, want_sha, rows in TEXTS:
        with open(path, 'rb') as f:
            b = f.read()
        if sha(b)[:16] != want_sha or b'\r' in b:
            die('A TEXTS BANK IS NOT ITS BANKED BYTES (sha256 %s)' % sha(b)[:16])
        for l in b.decode('utf-8').split(NL):
            m = re.match(r'^\[(SR-\d)\] (.*)$', l)
            if m and m.group(1) in rows:
                s[m.group(1)] = m.group(2)
    if sorted(s) != sorted(ROWS):
        die('THE TEXTS BANKS GIVE [S] ROWS %s' % sorted(s))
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
    import b790_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def held_rows(BL, key):
    return [l for l in BL if l.startswith('| `%s` |' % key)]


def last_of_14(BL):
    """the index (0-based) of section 14's last table row: the last line opening '| `' after the section's head, before any later '## '."""
    h = [i for i, l in enumerate(BL) if l.startswith(HEAD14)]
    if len(h) != 1:
        return None, len(h)
    last = None
    for i in range(h[0] + 1, len(BL)):
        if BL[i].startswith('## '):
            break
        if BL[i].startswith('| `'):
            last = i
    return last, 1


def ledgers(mode):
    import card as C
    import hostmask as HM
    import orders as O
    stext = texts()
    F, cf, other, fsha = found()
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    anc = g(PP, 'merge-base', '--is-ancestor', PP_BASE, 'HEAD')[1] == 0
    base_b, pin_b = at_rev('HEAD', BIB), at_rev(PP_BASE, BIB)
    base_o = at_rev('HEAD', 'OPEN_TRAILS.md')
    work_b = open(os.path.join(PP, BIB), 'rb').read()
    BL = base_b.split(NL)
    entered = [r for r in ROWS if r in F]
    rows = []
    for r in entered:
        n, z, h, dep, mt = F[r]
        R = READS[r]
        rows.append(dict(row=r, key=KEYS[r], file_no=n, size=z, sha256=h, depth=dep, modified=mt, work=R['work'], place=R['place'],
                         read=R['read'], differs=R['differs'],
                         bib_text='| `%s` | %s | `READ-AT-CONTENT` — %s (the block [S] of `(R400)`, %s, entered under `(R400)`(4); relay '
                                  '`data/b790_sources.txt`, %s); %s as b790 found it: %s bytes, sha256 `%s` |' % (
                                      KEYS[r], cell(R['work']), cell(R['read']).rstrip('.'), r, r, R['file'], format(z, ','), h)))
    li, nh = last_of_14(BL)
    at14 = li + 1 if li is not None else None
    tail_ok = at14 is not None and all(l.strip() == '' for l in BL[at14:])
    last_key = BL[li][:BL[li].index('|', 2) + 1] if li is not None else ''
    new_b = NL.join(BL[:at14] + [x['bib_text'] for x in rows] + BL[at14:]) if at14 else base_b
    NB = new_b.split(NL)
    for x in rows:
        x['bib_line'] = NB.index(x['bib_text']) + 1
    app_all = NL.join(x['bib_text'] for x in rows)
    ob = dict(O.read(base_o.split(NL)))
    named = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', app_all)))
    keys_held = [x['key'] for x in rows if held_rows(BL, x['key'])]
    p_held = bool(held_rows(BL, '1904.03123'))
    I = ids()
    low = (app_all + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(app_all.split(NL), sc).values())
    pipes = [x['row'] for x in rows if len(re.findall(r'(?<!\\)\|', x['bib_text'])) != 4]
    p_pipes = len(re.findall(r'(?<!\\)\|', '| `X` | a | b | c |')) != 4
    ticks = [i + 1 for i, l in enumerate(app_all.split(NL)) if l.count('`') % 2]
    once = all(base_b.count(x['bib_text']) == 0 and new_b.count(x['bib_text']) == 1 for x in rows)
    asked_ok = [x['row'] for x in rows if x['sha256'].startswith(re.findall(r'sha256 opening ([0-9a-f]+)', stext[x['row']])[x['file_no'] - 1])
                and x['size'] == SIZE_NOW.get(x['row'], x['size'])]
    ctl = [('the texts banks at their banked bytes (sha256 %s): [S] SR-9 of this act`s, SR-4 to SR-6 of b788`s' % ' + '.join(w for _p, w, _r in TEXTS), True),
           ('the find bank (sha256 %s): controls %d of %d ; rows FOUND %s ; NOT ENTERED %s' % (fsha, cf[0], cf[1], ', '.join(entered) or 'none',
                                                                                            ', '.join(sorted(set(r for r, _w in other) - set(entered))) or 'none'),
            cf == (3, 3) and entered == ['SR-9']),
           ('each FOUND file`s sha256 opening as its row gives it, at (4)`s size: %s' % ', '.join(asked_ok), sorted(asked_ok) == entered),
           ('each row entered has the seat`s read and a key; each row not found is carried by one line', all(r in READS and r in KEYS for r in entered)
            and all(r in WAITING for r in ROWS if r not in entered)),
           ('the papers on main at %s, %s an ancestor; BIBLIOGRAPHY at HEAD the bytes at %s' % (pp_head[:8], PP_BASE, PP_BASE),
            branch == 'main' and anc and base_b == pin_b),
           ('BIBLIOGRAPHY`s working file its bytes at HEAD, no carriage return, a final line end',
            work_b == base_b.encode('utf-8') and b'\r' not in work_b and base_b.endswith(NL)),
           ('section 14 stands once at HEAD (%d), its table`s last row at :%s (%s), nothing after it but blank lines' % (nh, at14, last_key),
            nh == 1 and at14 == 469 and last_key == '| `1904.03123` |' and tail_ok),
           ('each key new to the file, no row under it at HEAD (held: %s)' % (', '.join(keys_held) or 'none'), not keys_held),
           ('PLANTED: a key the file holds (1904.03123) read as held', p_held),
           ('the texts name no order (named: %s)' % (', '.join(named) or 'none'), not named),
           ('OPEN_TRAILS not written: its orders by tools/standing/orders.py`s rule at HEAD %d, OPEN %d, none moved by this route' % (
               len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN')), True),
           ('each section 14 row four pipes unescaped, three cells (otherwise: %s)' % (pipes or 'none'), not pipes),
           ('PLANTED: a row of five pipes refused by the pipe count', p_pipes is True),
           ('each appended line`s backticks paired (odd: %s)' % (ticks or 'none'), not ticks),
           ('each text entered one time, absent at HEAD', once),
           ('BIBLIOGRAPHY`s lines at HEAD unchanged around the new row (%d to %d lines)' % (len(BL) - 1, len(NB) - 1),
            at14 is not None and NB[:at14] == BL[:at14] and NB[at14 + len(rows):] == BL[at14:]),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(app_all), HM.count(app_all) == 0)]
    ok = all(o for _w, o in ctl)
    ROWHEAD = '## THE ROW [SR-9] (data/b790_texts.txt :5) AND THE ROWS [SR-4] TO [SR-6] (data/b788_texts.txt :4 to :8), EACH ENTERED OR CARRIED'
    P = ['%s -- (R400)(4): THE SOURCE ROW [SR-9], READ BY THE SEAT, AND THE ROWS [SR-4] TO [SR-6], READ %s by tools/b790_ledgers.py '
         '%s; the papers` repository at HEAD %s' % (ACT, utc(), mode, pp_head[:8]),
         '### each row whose file the finder found, entered in BIBLIOGRAPHY.md`s section 14 after its last row with the seat`s read; no OPEN_TRAILS',
         '### line. No folder, file name or path of the author`s.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', ROWHEAD]
    for x in rows:
        P.append('  %s | ENTERED as a new row under `%s` | file %d, %s bytes, sha256 %s, depth %d, modified %s | read at %s | BIBLIOGRAPHY.md :%d' % (
            x['row'], x['key'], x['file_no'], format(x['size'], ','), x['sha256'], x['depth'], x['modified'], x['place'], x['bib_line']))
        P.append('        THE SEAT`S READ: %s.' % x['read'].replace('’', "'"))
        for d in x['differs']:
            P.append('        WHERE THE SEAT`S READ DIFFERS FROM THE ROW OR IS NARROWER: %s' % d)
    for r in ROWS:
        if r not in F:
            gn, paper, item, at, cite = WAITING[r]
            P.append('  %s | NOT FOUND, CARRIED BY ONE LINE OF THE CLOSING to the author`s hand, nothing written from it and no key resting on it ((4)) | %s | '
                     'b786`s gate %s (%s) ITEM %s at %s stays open (relay %s)' % (r, ' ; '.join(w for rr, w in other if rr == r), gn, paper, item, at, cite))
    P += ['', '### ### **(4): ROWS ENTERED %d OF 4, CARRIED %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(rows), 4 - len(rows), sum(1 for _w, o in ctl if o), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE TEXT TO BE SET (BIBLIOGRAPHY.md)')
    for x in [x['bib_text'] for x in rows]:
        print('    ' + x)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED')
    for p in (SBANK, SJSON, LBANK, LJSON):
        if os.path.exists(p):
            die('%s STANDS ALREADY' % os.path.basename(p))
    p = os.path.join(PP, BIB)
    data = new_b.encode('utf-8')
    with open(p + '.tmp', 'wb') as f:
        f.write(data)
    os.replace(p + '.tmp', p)
    if open(p, 'rb').read() != data:
        die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)' % BIB)
    led = [dict(key=x['row'], file=BIB, line=x['bib_line'], sha256=sha(x['bib_text'])) for x in rows]
    LP = P + ['', '## THE LINES WRITTEN: key | file | line | sha256 of the text']
    LP += ['  [%s] | %s | :%d | %s' % (r['key'], r['file'], r['line'], r['sha256'][:16]) for r in led]
    LP += ['', '### ### **WRITTEN: BIBLIOGRAPHY %d TO %d LINES, sha256 %s ; TEXTS %d OF %d.**' % (
        len(BL) - 1, len(NB) - 1, sha(new_b)[:16], len(led), len(rows))]
    out = NL.join(LP) + NL
    if sum(out.lower().count(x.lower()) for x in I) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILE WRITTEN; READ IT)')
    S = P[:P.index('## THE CONTROLS')] + P[P.index(ROWHEAD):]
    with open(SBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(S) + NL)
    with open(SJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, find_sha256=fsha, rows=rows, carried=[r for r in ROWS if r not in F]),
                           ensure_ascii=False, indent=1) + NL)
    with open(LBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    with open(LJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, lines=led, bib_sha256=sha(new_b),
                                controls=[[w, o] for w, o in ctl]), ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(LP[len(P):]))
    print('written BIBLIOGRAPHY.md in the papers` repository; data/b790_sources.txt and .json; data/b790_ledgers.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1])
    sys.exit('usage: tools/b790_ledgers.py ledgers dry|write')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
