"""tools/b792_ledgers.py -- b792, (R402)(4): THE SOURCE ROWS OF PART 3 ([SR-10] TO [SR-16], [SR-25] TO [SR-35]) ENTERED IN BIBLIOGRAPHY.md.
tools/b790_ledgers.py's route under this act's name (by (2)(u)), written by the Write tool and committed before its run.

CHANGED FROM b790's, each for this act's part: (a) the rows are read from this act's texts bank, every line opening "[SR-nn] " in blocks
[A], [C], [G], [K], [L], [M] and [O]; the find bank is data/b792_sources_find.txt. (b) THE READ: (4) enters each row "with the navigator's
read at the places the row names", so the grade cell carries the row's own words, the read of the navigator's seat, graded
`READ-AT-CONTENT (NAVIGATOR-SIDE)` as sections 9 to 13 grade such reads; the seat composes no read. (c) THE PLACE: a new section 15, in the
form of section 13, appended after the file's last non-blank (:470, b790's row `Serre2003`), so section 14's table, whose rows are reads by
the seat, takes no navigator's row. (d) A work the file holds already ([SR-28], `2611.13129` at :406) takes one dated line under the
section, in the form of section 13's :453-:455, and no new row. (e) [SR-32] and [SR-35] are entered as rows that say no file was read: their
byte cell says no file, the row's words say so, and [SR-35]'s front-matter file is named beside. (f) A row not found ([SR-30], [SR-31],
[SR-33] at the find) has nothing written from it and is carried by one line of the closing. The keys: author and year, or the arXiv id,
as the file's rows key theirs.

  python -X utf8 -u tools/b792_ledgers.py ledgers dry|write   write: BIBLIOGRAPHY.md in the papers' repository; data/b792_sources.txt and
                                                              .json; data/b792_ledgers.txt and .json.

No identifier or host form in what it appends (counted, never printed); no git write; nothing fetched. A control not as wanted holds the whole
write."""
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
import b792_worklist as K   # noqa: E402

ACT, NL, PP = 'b792', '\n', K.PP
TEXTS = os.path.join(D, 'b792_texts.txt')
TEXTS_SHA = '357ff386b7006296'
FIND = os.path.join(D, 'b792_sources_find.txt')
PP_BASE = K.PRE_PP
BIB = 'BIBLIOGRAPHY.md'
SBANK, SJSON = os.path.join(D, 'b792_sources.txt'), os.path.join(D, 'b792_sources.json')
LBANK, LJSON = os.path.join(D, 'b792_ledgers.txt'), os.path.join(D, 'b792_ledgers.json')
ROWS = ('SR-10', 'SR-11', 'SR-12', 'SR-13', 'SR-14', 'SR-15', 'SR-16', 'SR-25', 'SR-26', 'SR-27', 'SR-28', 'SR-29', 'SR-30', 'SR-31', 'SR-32',
        'SR-33', 'SR-34', 'SR-35')
NO_FILE = ('SR-32', 'SR-35')
KEYS = {'SR-10': 'LeeYang1952-II', 'SR-11': 'MallowsSloane1973', 'SR-12': 'Duursma2001', 'SR-13': 'math/0510182', 'SR-14': 'Ihara1966',
        'SR-15': 'Hashimoto1989', 'SR-16': 'LubotzkyPhillipsSarnak1988', 'SR-25': '2611.38669', 'SR-26': 'Weil1964', 'SR-27': '2612.09198',
        'SR-28': '2611.13129', 'SR-29': '2612.11934', 'SR-30': '2611.38136', 'SR-31': 'HexagonMath-2611.01238', 'SR-32': 'Naskrecki2026',
        'SR-33': '2612.00545', 'SR-34': 'HexagonMath-2611.01389', 'SR-35': 'Boas1954'}
HELD = {'SR-28': 406}   # ### the work the file holds already, its row's line at HEAD
LAST_NB = 470
SPLIT = re.compile(r'\. (?=The author.s (?:text )?file|A preprint\. File|No file|Two editions)')
GRADE = '`READ-AT-CONTENT (NAVIGATOR-SIDE)`'
HEAD15 = '## §15 — THE SOURCES READ AT THE NAVIGATOR’S SEAT FOR THE RULING OF THE LAST ENTRIES, ENTERED BY THEIR BYTES *(added 2026-12-10, b792)*'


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
    b = open(TEXTS, 'rb').read()
    if sha(b)[:16] != TEXTS_SHA or b'\r' in b:
        die('THE TEXTS BANK IS NOT ITS BANKED BYTES (sha256 %s)' % sha(b)[:16])
    s = {}
    for i, l in enumerate(b.decode('utf-8').split(NL), 1):
        m = re.match(r'^\[(SR-\d+)\] (.*)$', l)
        if m:
            s[m.group(1)] = (m.group(2), i)
    if tuple(sorted(s, key=lambda r: int(r[3:]))) != ROWS:
        die('THE TEXTS BANK GIVES ROWS %s' % sorted(s))
    return s


def found():
    b = open(FIND, 'rb').read()
    t = b.decode('utf-8')
    out = {}
    for m in re.finditer(r'^  (SR-\d+)\s*\| file (\d) \| ([\d,]+) bytes \| [0-9a-f]+ \| FOUND \| ([0-9a-f]{64}) \| .*?depth (\d+), modified (\S+)$', t, re.M):
        out.setdefault(m.group(1), []).append((int(m.group(2)), int(m.group(3).replace(',', '')), m.group(4), int(m.group(5)), m.group(6)))
    c = re.search(r'CONTROLS (\d+) OF (\d+) AS WANTED', t)
    disp = dict(re.findall(r'^  (SR-\d+) \| (ENTERED[^\n]*|NOT FOUND)$', t, re.M))
    return out, ((int(c.group(1)), int(c.group(2))) if c else (0, -1)), disp, sha(b)[:16]


def ids():
    import b792_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def ledgers(mode):
    import card as C
    import hostmask as HM
    stext = texts()
    F, cf, disp, fsha = found()
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    anc = g(PP, 'merge-base', '--is-ancestor', PP_BASE, 'HEAD')[1] == 0
    base_b, pin_b = at_rev('HEAD', BIB), at_rev(PP_BASE, BIB)
    work_b = open(os.path.join(PP, BIB), 'rb').read()
    BL = base_b.split(NL)
    lnb = max(i + 1 for i, l in enumerate(BL) if l.strip())
    entered = [r for r in ROWS if r in F and r not in NO_FILE] + [r for r in NO_FILE]
    entered = [r for r in ROWS if r in entered]
    carried = [r for r in ROWS if r not in entered]
    rows, dated = [], []
    for r in entered:
        txt, tl = stext[r]
        parts = SPLIT.split(txt, maxsplit=1)
        work, rest = (parts[0].rstrip('.'), parts[1]) if len(parts) == 2 else (None, txt)
        fl = F.get(r, [])
        if r in NO_FILE:
            fcell = 'no file: the row says so' + ((' ; its front-matter file as b792 found it: %s bytes, sha256 `%s`' % (format(fl[0][1], ','), fl[0][2])) if fl else '')
        else:
            fcell = 'the author’s file%s as b792 found it: %s' % ('s' if len(fl) > 1 else '', ' ; '.join('%s bytes, sha256 `%s`' % (format(z, ','), h) for _n, z, h, _d, _m in fl))
        src = '(part 3 of `(R402)`, [%s] at relay `data/b792_texts.txt` :%d; entered under `(R402)`(4); relay `data/b792_sources.txt`)' % (r, tl)
        x = dict(row=r, key=KEYS[r], texts_line=tl, work=work, files=[dict(file_no=n, size=z, sha256=h, depth=d, modified=m) for n, z, h, d, m in fl])
        if r in HELD:
            x['text'] = '- **2026-12-10, b792, `(R402)`(4)** — `%s` (its entry, :%d), %s: %s %s; %s' % (KEYS[r], HELD[r], cell(work), cell(rest).rstrip('.'), src, fcell)
            dated.append(x)
        else:
            x['text'] = '| `%s` | %s | %s — %s %s; %s |' % (KEYS[r], cell(work or ''), GRADE, cell(rest).rstrip('.'), src, fcell)
            rows.append(x)
    head = ['', '---', '', HEAD15, '',
            '*Entered under `(R402)`(4) (relay `data/b792_sources.txt`), in the form of §13: each row of part 3 of `(R402)` ([SR-10] to [SR-16], '
            '[SR-25] to [SR-35]) whose file b792 found where the author’s fetches land, by its size and the opening of its sha256, with the '
            'navigator’s read at the places the row names, the row’s own words; [SR-32] and [SR-35] each as a row that says no file was read. '
            'Not found, nothing written from it: %s.*' % (', '.join('[%s]' % r for r in carried) or 'none'), '',
            '| key | work | grade in this corpus |', '|:--|:--|:--|']
    tail = ['', '*The reads of works this file holds already, one dated line each, under `(R402)`(4):*', ''] if dated else []
    app = head + [x['text'] for x in rows] + tail + [x['text'] for x in dated]
    new_b = NL.join(BL[:lnb] + app) + NL
    NB = new_b.split(NL)
    for x in rows + dated:
        x['bib_line'] = NB.index(x['text']) + 1
    app_all = NL.join(app)
    keys_held = [x['key'] for x in rows if ('`%s`' % x['key']) in base_b]
    held_ok = all(BL[HELD[r] - 1].startswith('| `%s` |' % KEYS[r]) for r in HELD)
    I = ids()
    low = (app_all + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(app_all.split(NL), sc).values())
    pipes = [x['row'] for x in rows if len(re.findall(r'(?<!\\)\|', x['text'])) != 4]
    ticks = [i + 1 for i, l in enumerate(app_all.split(NL)) if l.count('`') % 2]
    nowork = [x['row'] for x in rows + dated if not x['work']]
    ctl = [('the texts bank at its banked bytes (sha256 %s), 18 rows SR-10 to SR-16 and SR-25 to SR-35' % TEXTS_SHA, True),
           ('the find bank (sha256 %s): controls %d of %d ; FOUND %s' % (fsha, cf[0], cf[1], ', '.join(r for r in ROWS if r in F)), cf == (3, 3)),
           ('the find bank`s dispositions agree with this route`s: entered %s ; carried %s' % (', '.join(entered), ', '.join(carried) or 'none'),
            all(disp.get(r, '').startswith('ENTERED') == (r in entered) for r in ROWS)),
           ('each FOUND file`s size and sha256 opening as its row gives it (%d files)' % sum(len(v) for v in F.values()),
            all(any(int(z.replace(',', '')) == fz and fh.startswith(w)
                    for z, w in re.findall(r'([\d,]+) bytes, (?:sha256 opening )?([0-9a-f]{16,64})\b', stext[r][0]))
                for r in F for _n, fz, fh, _d, _m in F[r]) and sum(len(v) for v in F.values()) == 15),
           ('each row split into its work and its read (no split: %s)' % (', '.join(nowork) or 'none'), not nowork),
           ('the papers on main at %s, %s an ancestor; BIBLIOGRAPHY at HEAD the bytes at %s' % (pp_head[:8], PP_BASE[:8], PP_BASE[:8]),
            branch == 'main' and anc and base_b == pin_b),
           ('BIBLIOGRAPHY`s working file its bytes at HEAD, no carriage return, a final line end',
            work_b == base_b.encode('utf-8') and b'\r' not in work_b and base_b.endswith(NL)),
           ('the last non-blank at :%d, wanted :%d; no section 15 at HEAD' % (lnb, LAST_NB), lnb == LAST_NB and '## §15 ' not in base_b),
           ('each new key absent at HEAD (held: %s)' % (', '.join(keys_held) or 'none'), not keys_held),
           ('the held work`s row at its line (%s)' % ', '.join('%s :%d' % (KEYS[r], HELD[r]) for r in HELD), held_ok),
           ('PLANTED: a key the file holds (`Serre2003`) read as held', '`Serre2003`' in base_b),
           ('each table row four pipes unescaped (otherwise: %s)' % (pipes or 'none'), not pipes),
           ('each appended line`s backticks paired (odd: %s)' % (ticks or 'none'), not ticks),
           ('the file`s lines before the section unchanged (%d to %d lines)' % (len(BL) - 1, len(NB) - 1), NB[:lnb] == BL[:lnb]),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(app_all), HM.count(app_all) == 0)]
    ok = all(o for _w, o in ctl)
    ROWHEAD = '## THE ROWS OF PART 3, EACH ENTERED, ENTERED AS A ROW WITH NO FILE, ENTERED AS A DATED LINE, OR NOT FOUND'
    P = ['%s -- (R402)(4): THE SOURCE ROWS OF PART 3 ENTERED IN BIBLIOGRAPHY.md, %s by tools/b792_ledgers.py %s; the papers` repository at HEAD %s'
         % (ACT, utc(), mode, pp_head[:8]),
         '### each row whose file the finder found, and [SR-32] and [SR-35], entered in a new section 15 after the file`s last non-blank, the row`s',
         '### own words as the navigator`s read; a work the file holds, by a dated line. No folder, file name or path of the author`s.', '',
         '## THE CONTROLS']
    P += ['  %-150s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', ROWHEAD]
    for r in ROWS:
        x = next((y for y in rows + dated if y['row'] == r), None)
        if x is None:
            P.append('  %-5s | NOT FOUND, CARRIED BY ONE LINE OF THE CLOSING to the author`s hand, nothing written from it ((4)) | texts :%d' % (r, stext[r][1]))
            continue
        kind = 'ENTERED AS A DATED LINE (the work held at :%d)' % HELD[r] if r in HELD else ('ENTERED AS A ROW WITH NO FILE' if r in NO_FILE else 'ENTERED')
        P.append('  %-5s | %s under `%s` | %s | texts :%d | BIBLIOGRAPHY.md :%d' % (
            r, kind, x['key'], ' ; '.join('file %d, %s bytes, sha256 %s, depth %d, modified %s' % (f['file_no'], format(f['size'], ','), f['sha256'], f['depth'], f['modified'])
                                         for f in x['files']) or 'no file', x['texts_line'], x['bib_line']))
    n_e = sum(1 for x in rows if x['row'] not in NO_FILE)
    P += ['', '### ### **(4): ROWS 18 ; ENTERED %d ; ENTERED AS A ROW WITH NO FILE %d ; ENTERED AS A DATED LINE %d ; NOT FOUND %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        n_e, sum(1 for x in rows if x['row'] in NO_FILE), len(dated), len(carried), sum(1 for _w, o in ctl if o), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE TEXT TO BE SET (BIBLIOGRAPHY.md, after :%d)' % lnb)
    for x in app:
        print('    ' + x[:220] + (' ...' if len(x) > 220 else ''))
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
    led = [dict(key=x['row'], file=BIB, line=x['bib_line'], sha256=sha(x['text'])) for x in rows + dated]
    LP = P + ['', '## THE LINES WRITTEN: key | file | line | sha256 of the text']
    LP += ['  [%s] | %s | :%d | %s' % (r['key'], r['file'], r['line'], r['sha256'][:16]) for r in led]
    LP += ['', '### ### **WRITTEN: BIBLIOGRAPHY %d TO %d LINES, sha256 %s ; TEXTS %d.**' % (len(BL) - 1, len(NB) - 1, sha(new_b)[:16], len(led))]
    out = NL.join(LP) + NL
    if sum(out.lower().count(x.lower()) for x in I) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILE WRITTEN; READ IT)')
    S = P[:P.index('## THE CONTROLS')] + P[P.index(ROWHEAD):]
    with open(SBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(S) + NL)
    with open(SJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, find_sha256=fsha, rows=rows, dated=dated, carried=carried),
                           ensure_ascii=False, indent=1) + NL)
    with open(LBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    with open(LJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, lines=led, bib_sha256=sha(new_b),
                                controls=[[w, o] for w, o in ctl]), ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(LP[len(P):]))
    print('written BIBLIOGRAPHY.md in the papers` repository; data/b792_sources.txt and .json; data/b792_ledgers.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1])
    sys.exit('usage: tools/b792_ledgers.py ledgers dry|write')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
