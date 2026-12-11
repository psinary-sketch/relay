# -*- coding: utf-8 -*-
"""tools/b795_ledgers.py -- b795, (R405)(5)(b) and (9): THE TWO SOURCE ROWS [SR-36] AND [SR-37] OF BLOCK [S] ENTERED IN BIBLIOGRAPHY.md.
tools/b792_ledgers.py's route under this act's name (by (R405)(2)(u)), its form kept, written by the Write tool and committed before its run.

CHANGED FROM b792's, each for this act's block: (a) the rows are read from this act's texts bank (data/b795_texts.txt :16 and :17), its
sha256 pinned; no find bank: [SR-36]'s file was found and read at component 2 (data/b795_titchmarsh_read.txt) and [SR-37] names no file.
(b) THE PLACE: a new section 16, in the form of section 15, appended after the file's last line (:497, b792's dated line), holding the table
with the one row [SR-37] and, beneath it, the list of dated lines with the one line [SR-36]. (c) [SR-37] is entered as a row that names a
page read in the browser and no file ((9)): the work cell the row's words to its first full stop after the page's date, the grade cell
`READ-AT-CONTENT (NAVIGATOR-SIDE)` and the row's words from "No file", the read being the navigator's seat's. (d) [SR-36] is a read of a work
the file holds already (`Titchmarsh1986`, its entry :327): one dated line in the form of section 9's :373, as (5)(b) orders, its words the
seat's own from the read's bank (:34 to :41), and the author's file's full sha256 read from :327. (5)(b)'s condition for entering it, all
three verdicts borne out with or without a difference that changes no sense, is read from the read's bank and held as a control.

  python -X utf8 -I -u tools/b795_ledgers.py dry|write   write: BIBLIOGRAPHY.md in the papers' repository; data/b795_sources.txt and .json

No identifier or host form in what it appends (counted, never printed); no git write; nothing fetched. A control not as wanted holds the
whole write.
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b795_worklist as K   # noqa: E402
import b795_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b795_texts.txt')
TEXTS_SHA = '7f289263'
AT = {'SR-36': 16, 'SR-37': 17}
READ = os.path.join(RELAY, 'data', 'b795_titchmarsh_read.txt')
READ_ROW = (34, 41)
VERDICT = 'BORNE OUT 1, BORNE OUT WITH A DIFFERENCE THAT CHANGES NO SENSE 2, NOT BORNE OUT 0'
BIB = 'BIBLIOGRAPHY.md'
ENTRY = 327
ENTRY_OPEN = '| `Titchmarsh1986` | Titchmarsh, The Theory of the Riemann Zeta-Function, 2nd ed. (1986) |'
FILE_BYTES = '8,240,663 bytes'
FILE_SHA16 = 'ee495ba7e6b7af47'
KEY37 = 'NCBI-GeneticCodes'
SPLIT37 = '. No file: '
HEAD = '## §16 — THE SOURCES READ FOR THE RULING OF THE GATE ITEMS, ONE AT THE SEAT AND ONE AT THE NAVIGATOR’S SEAT *(added 2026-12-11, b795)*'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def row37(line):
    if not line.startswith('[SR-37] ') or line.count(SPLIT37) != 1 or '|' in line:
        raise SystemExit('### THE TEXTS :%d ARE NOT THE ROW [SR-37] IN ITS FORM' % AT['SR-37'])
    work, rest = line[len('[SR-37] '):].split(SPLIT37)
    return ('| `%s` | %s | `READ-AT-CONTENT (NAVIGATOR-SIDE)` — No file: %s (block [S] of `(R405)`, [SR-37] at relay `data/b795_texts.txt` :%d; '
            'entered under `(R405)`(9); relay `data/b795_sources.txt`) |' % (KEY37, work, rest, AT['SR-37']))


def line36(R, full):
    a, b = READ_ROW
    words = ' '.join(x.strip() for x in R[a - 1:b])
    if not words.startswith('[SR-36] E. C. Titchmarsh, The Theory of the Riemann Zeta-function') or words.count('|') != words.count('|t|') * 2:   # ### a dated line, no table: the bars of |t| alone
        raise SystemExit('### THE READ`S BANK :%d TO :%d ARE NOT THE ROW [SR-36] IN THE SEAT`S WORDS' % (a, b))
    return ('- **2026-12-11, b795, `(R405)`(5)(b)** — `Titchmarsh1986` (its entry, :%d), %s (block [S] of `(R405)`, [SR-36] at relay '
            '`data/b795_texts.txt` :%d; the seat’s words at relay `data/b795_titchmarsh_read.txt` :%d to :%d; entered under `(R405)`(5)(b) and (9); '
            'relay `data/b795_sources.txt`); the author’s file as b776 found it: %s, sha256 `%s`.' % (
                ENTRY, words[len('[SR-36] '):], AT['SR-36'], a, b, FILE_BYTES, full))


def compose(TL, R, full):
    return [('SR-37', row37(TL[AT['SR-37'] - 1])), ('SR-36', line36(R, full))]


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    TL = raw.decode('utf-8').split(NL)
    case(TL[AT['SR-36'] - 1].startswith('[SR-36] ') and TL[AT['SR-37'] - 1].startswith('[SR-37] '), 'the texts :16 and :17 open [SR-36] and [SR-37]')
    rt = io.open(READ, encoding='utf-8').read()
    R = rt.split(NL)
    case(rt.count(VERDICT) == 1 and git('cat-file', '-e', 'HEAD:data/b795_titchmarsh_read.txt', repo=RELAY)[0] == 0,
         '(5)(b): the read`s bank committed at the relay`s HEAD, its verdicts NOT BORNE OUT 0, so the row is entered')
    rc, bo = git('show', 'HEAD:%s' % BIB)
    work = open(os.path.join(K.PP, BIB), 'rb').read()
    case(rc == 0 and work == bo, 'BIBLIOGRAPHY.md: its working file its blob at the papers` HEAD')
    case(bo.endswith(b'\n') and not bo.endswith(b'\n\n') and b'\r' not in bo, 'BIBLIOGRAPHY.md ends with one line end, no carriage return (its last line :%d)' % bo.count(b'\n'))
    bs = bo.decode('utf-8')
    BL = bs.split(NL)
    m = re.search(r'%s, sha256 `([0-9a-f]{64})` \|$' % re.escape(FILE_BYTES), BL[ENTRY - 1])
    case(BL[ENTRY - 1].startswith(ENTRY_OPEN) and m and m.group(1).startswith(FILE_SHA16),
         'the treatise`s entry at :%d, its file %s, sha256 opening %s' % (ENTRY, FILE_BYTES, FILE_SHA16))
    full = m.group(1) if m else '0' * 64
    case(bs.count('(its entry, :327), Titchmarsh, the file of b776') == 1, 'the line of :373`s form already in the file once (section 9)')
    case(('`%s`' % KEY37) not in bs and '## §16' not in bs and 'b795' not in bs, 'no row keyed `%s`, no section 16 and no line naming b795 in the file' % KEY37)
    paras = compose(TL, R, full)
    blocks = ['', '---', '', HEAD, '',
              '*Entered under `(R405)`(9) (relay `data/b795_sources.txt`), in the form of §15: the row [SR-37] of block [S] of `(R405)`, a page read '
              'in the browser at the navigator’s seat and no file; and the row [SR-36], a read made by the seat at the author’s file under `(R405)`(5)(b), '
              'of a work this file holds already, by one dated line in the form of §9’s :373. Its three verdicts are borne out, two with a difference '
              'that changes no sense (relay `data/b795_titchmarsh_read.txt`).*', '',
              '| key | work | grade in this corpus |', '|:--|:--|:--|', paras[0][1], '',
              '*The reads of works this file holds already, one dated line each, under `(R405)`(5)(b):*', '', paras[1][1]]
    add = NL.join(blocks) + NL
    new = bo + add.encode('utf-8')
    case(new.startswith(bo) and new.count(b'\n') == bo.count(b'\n') + len(blocks), 'the file a prefix of the composition, %d line ends added' % len(blocks))
    case(paras[0][1].count('|') == 4 and not paras[1][1].startswith('|') and paras[1][1].count('|') == 2 * paras[1][1].count('|t|'),
         'the row [SR-37] four cell bars; the dated line [SR-36] no cell, its bars those of |t| alone (the seat`s words, p. 78)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    try:
        row37('[SR-37] no split here')
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a row [SR-37] without its "No file" sentence refused')
    try:
        line36(['x'] * 50, full)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a read`s bank without the row [SR-36] at :34 to :41 refused')
    case(not BL[ENTRY - 2].startswith(ENTRY_OPEN), 'PLANTED (negative): the line before :327 is not the treatise`s entry (the check can fail)')
    print('b795 -- (R405)(5)(b), (9): THE SOURCE ROWS [SR-36] AND [SR-37] FOR BIBLIOGRAPHY.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for k, p in paras:
        print('  [%s] %d characters ; %s' % (k, len(p), p[:150]))
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **SOURCE ROWS 2 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
        return 0
    p = os.path.join(K.PP, BIB)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    back = open(p, 'rb').read()
    eq = back == new
    base = bo.count(b'\n')
    at = {'HEAD': base + 4, 'SR-37': base + 10, 'SR-36': base + 14}
    rows = [dict(key=k, texts_line=AT[k], bib_line=at[k], sha=sha(p2)[:16]) for k, p2 in paras]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b795 -- (R405)(5)(b), (9): THE SOURCE ROWS [SR-36] AND [SR-37] ENTERED IN BIBLIOGRAPHY.md BY tools/b795_ledgers.py write (%s)' % stamp, '',
            '### BIBLIOGRAPHY.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(bo), sha(bo)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### section 16 at :%d' % at['HEAD'], '']
    bank += ['  [%s] texts :%d -> BIBLIOGRAPHY.md :%d, %s, sha256 %s' % (r['key'], r['texts_line'], r['bib_line'],
                                                                        'a row naming a page read in the browser and no file' if r['key'] == 'SR-37'
                                                                        else 'a dated line under the treatise`s entry :327, the seat`s words', r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **SOURCE ROWS 2 ENTERED ; BIBLIOGRAPHY.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        base + 1, base + len(blocks), 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b795_sources.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b795_sources.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b795', rows=rows, before=sha(bo), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
