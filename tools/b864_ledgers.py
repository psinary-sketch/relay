# -*- coding: utf-8 -*-
"""tools/b864_ledgers.py -- b864, (R474)(4)(e): THE SOURCES OF BLOCK [S] ENTERED IN BIBLIOGRAPHY.md BEFORE AN EDITION THAT CITES THEM.
tools/b795_ledgers.py's route under this act's name (the ledger tool in the form of b795's entry, BIBLIOGRAPHY.md §16, relay
data/b795_sources.txt), its form kept, written by the Write tool and committed before its run, a dry run counted as a run.

b864 ((R474)(4)(e) "By the ledger tool in the form of b839's entry (BIBLIOGRAPHY.md §17; relay data/b839_sources.txt), with its
controls"): carried from tools/b839_ledgers.py by tools/standing/carry.py (data/b864_carry_ledgers.txt; b839 -> b864, R449 -> R474), then
set by the Edit tool for this act's block of one row: the texts :10 ([SR-48]) between the heads of [S] at :9 and :11, the bank's sha256
12da0508 pinned; the place a new section 18 after the file's last line (:533, b842's dated line under `math/0309478`), in the form of §17,
holding the table with the one row and no dated line (DATED empty, its list not written); the controls set to §17 at :515 the last section
and no §18 and no line naming b864 in the file. Nothing else edited. b839's paragraph, as carried:

CHANGED FROM b795's, each for this act's block: (a) the rows are read from this act's texts bank (data/b864_texts.txt :13 to :21, [SR-38] to
[SR-46]), its sha256 pinned. (b) THE PLACE: a new section 17, in the form of section 16, appended after the file's last line (:511, b795's
dated line), headed for the sources read at the navigator's seat for the ruling of this act, holding the table with one row for each row of
[S] that names a work the file does not hold ([SR-38] to [SR-44], seven) and, beneath it, the list of dated lines, one for each row of [S]
that names a further read of a work the file holds ([SR-45] under `Platt2016` :407, [SR-46] under `Tollis1997` :408), each in the form of
§9's dated lines. (c) Each row says READ-AT-CONTENT (NAVIGATOR-SIDE), what was read and what was not, and the file's size and sha256 as [S]
gives them: the key cell the row's key, the work cell the row's words to its first ". READ ", the grade cell the rest of the row's words; a
bar inside a cell (Mehta's |x_j - x_k|) written as \\| so that the table keeps its three cells. (d) THE FIND: each file named by [S] is
looked for among the author's fetches by its size and sha256 (the roots of the seat's find of the delivery); the row says FOUND BY THE SEAT
where it is there and NOT FOUND AMONG THE AUTHOR'S FETCHES where it is not; no folder printed, banked or written. (e) No key of the table
already in the file; no section 17 and no line naming b864 in it. (f) `readback`: after the papers' commit is pushed, the remote's main read
by one ls-remote and set beside the papers' HEAD, and BIBLIOGRAPHY.md at that HEAD set beside the bytes this tool wrote; banked as
data/b864_sources_readback.txt.

  python -X utf8 -I -u tools/b864_ledgers.py dry|write|readback
    write: BIBLIOGRAPHY.md in the papers' repository; data/b864_sources.txt and .json      readback: data/b864_sources_readback.txt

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
import b864_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b864_texts.txt')
TEXTS_SHA = '12da0508'   # ### b864: data/b864_texts.txt, 33743 bytes, 12da0508d448fe68 (read at step zero)
ROWS = ['SR-48']   # ### b864 (R474)(4)(e): "one row for the row of [S]"
DATED = {}
AT = {'SR-48': 10}
S_HEAD, S_END = 9, 11   # ### b864: the heads of [S] in the texts bank
BIB = 'BIBLIOGRAPHY.md'
LAST = 533   # ### b864: b842's dated line under `math/0309478`, the file's last line at the papers' HEAD 3bf8e8ac
HEAD = '## §18 — THE SOURCE READ AT THE NAVIGATOR’S SEAT FOR THE RULING OF THE KEYS OF THREE PAPERS *(added 2026-12-29, b864)*'
NOTE = ('*Entered under `(R474)`(4)(e) (relay `data/b864_sources.txt`), in the form of §17, before an edition that cites it is written: one row '
        'for the row of block [S] of `(R474)`, [SR-48], read at the navigator’s seat on 29 December 2026 at the places it names. The size and '
        'sha256 are those [S] gives for the file read at the navigator’s seat; the row says whether the seat found that file among the author’s '
        'fetches by its size and digest.*')
DATED_HEAD = '*The further reads of works this file holds already, one dated line each, under `(R474)`(4)(e):*'
ROOTS = [os.path.join(os.path.expanduser('~'), 'Downloads'), os.path.dirname(K.PP.rstrip('/\\')), os.path.join(os.path.expanduser('~'), 'Desktop'),   # ### b864: the folder above the papers' clone, read, not typed
         os.path.join(os.path.expanduser('~'), 'Documents')]
FILE_RX = re.compile(r'The file: ([0-9,]+) bytes, sha256 ([0-9a-f]{64})')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def ids():
    import b864_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def find(want):
    """want: {(size, sha256)}; returns the set found among the author's fetches. No path leaves this function."""
    sizes = {s for s, _ in want}
    got = set()
    for r in ROOTS:
        if not os.path.isdir(r):
            continue
        for dp, dn, fn in os.walk(r):
            if dp.count(os.sep) - r.count(os.sep) > 2:
                dn[:] = []
                continue
            dn[:] = [d for d in dn if d not in ('.git', 'node_modules', '.lake')]
            for f in fn:
                p = os.path.join(dp, f)
                try:
                    sz = os.path.getsize(p)
                    if sz not in sizes:
                        continue
                    h = sha(open(p, 'rb').read())
                except OSError:
                    continue
                if (sz, h) in want:
                    got.add((sz, h))
    return got


def fileof(line):
    m = FILE_RX.search(line)
    if not m:
        raise SystemExit('### A ROW OF [S] NAMES NO FILE IN ITS FORM')
    return int(m.group(1).replace(',', '')), m.group(2)


def row(k, line, found):
    pre = '[%s] A ROW. Key `' % k
    if not line.startswith(pre) or line.count('. READ ') < 1:
        raise SystemExit('### THE TEXTS :%d ARE NOT THE ROW [%s] IN ITS FORM' % (AT[k], k))
    key, rest = line[len(pre):].split('`. ', 1)
    work, grade = rest.split('. READ ', 1)
    grade = 'READ ' + grade
    cell = lambda s: s.replace('|', '\\|')
    seat = ('FOUND BY THE SEAT among the author’s fetches by its size and digest' if found else
            'NOT FOUND AMONG THE AUTHOR’S FETCHES by its size and digest; the row stands on [S]')
    return key, ('| `%s` | %s | `READ-AT-CONTENT (NAVIGATOR-SIDE)` — %s The seat’s find: %s (block [S] of `(R474)`, [%s] at relay `data/b864_texts.txt` :%d; '
                 'entered under `(R474)`(4)(e); relay `data/b864_sources.txt`) |' % (key, cell(work), cell(grade), seat, k, AT[k]))


def dated(k, line, found, entry_line):
    key, at = DATED[k]
    pre = '[%s] A DATED LINE under the entry `%s` (BIBLIOGRAPHY.md :%d). ' % (k, key, at)
    if not line.startswith(pre):
        raise SystemExit('### THE TEXTS :%d ARE NOT THE ROW [%s] IN ITS FORM' % (AT[k], k))
    words = line[len(pre):]
    seat = ('found by the seat among the author’s fetches by its size and digest' if found else
            'not found among the author’s fetches by its size and digest; the line stands on [S]')
    return ('- **2026-12-20, b864, `(R474)`(4)(e)** — `%s` (its entry, :%d), %s The seat’s find: %s (block [S] of `(R474)`, [%s] at relay '
            '`data/b864_texts.txt` :%d; entered under `(R474)`(4)(e); relay `data/b864_sources.txt`).' % (key, at, words, seat, k, AT[k]))


def bars(s):
    return len(re.findall(r'(?<!\\)\|', s))


def readback():
    rc, head = git('rev-parse', 'HEAD')
    head = head.decode().strip()
    r = subprocess.run(['git', '-C', K.PP, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True, text=True)
    remote = (r.stdout.split() or [''])[0]
    J = json.load(io.open(os.path.join(RELAY, 'data', 'b864_sources.json'), encoding='utf-8'))
    rc2, blob = git('show', '%s:%s' % (head, BIB))
    eq_head = remote == head
    eq_blob = rc2 == 0 and sha(blob) == J['after']
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    L = ['b864 -- (R474)(4)(e): THE SECTION OF THE SOURCES READ BACK AT THE PAPERS` REMOTE, BEFORE THE KEYS ARE APPLIED (%s)' % stamp, '',
         '  the papers` main at the remote (one ls-remote): %s' % remote[:12],
         '  the papers` HEAD: %s -- %s' % (head[:12], 'EQUAL' if eq_head else '### DIFFERS'),
         '  BIBLIOGRAPHY.md at that HEAD: sha256 %s ; the bytes tools/b864_ledgers.py wrote: sha256 %s -- %s' % (
             sha(blob)[:16] if rc2 == 0 else 'NONE', J['after'][:16], 'EQUAL' if eq_blob else '### DIFFERS'), '',
         '### ### **THE SECTION READ BACK AT THE REMOTE: %s.**' % ('EQUAL' if eq_head and eq_blob else 'NOT EQUAL')]
    with io.open(os.path.join(RELAY, 'data', 'b864_sources_readback.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(L) + NL)
    print(NL.join(L))
    return 0 if eq_head and eq_blob else 1


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    TL = raw.decode('utf-8').split(NL)
    case(all(TL[AT[k] - 1].startswith('[%s] ' % k) for k in AT) and TL[S_HEAD - 1].startswith('---- [S] ') and TL[S_END - 1] == '---- end [S]'
         and S_END - S_HEAD - 1 == len(AT),
         'the texts :10 opens [SR-48], the one row between the heads of [S] at :9 and :11')
    rc, bo = git('show', 'HEAD:%s' % BIB)
    work = open(os.path.join(K.PP, BIB), 'rb').read()
    case(rc == 0 and work == bo, 'BIBLIOGRAPHY.md: its working file its blob at the papers` HEAD')
    case(bo.endswith(b'\n') and not bo.endswith(b'\n\n') and b'\r' not in bo and bo.count(b'\n') == LAST,
         'BIBLIOGRAPHY.md ends with one line end, no carriage return, its last line :%d (b842`s dated line)' % bo.count(b'\n'))
    bs = bo.decode('utf-8')
    BL = bs.split(NL)
    for k, (key, at) in DATED.items():
        case(BL[at - 1].startswith('| `%s` |' % key), 'the entry `%s` at :%d' % (key, at))
    case('## §18' not in bs and 'b864' not in bs and BL[514].startswith('## §17') and sum(1 for l in BL[515:] if l.startswith('## ')) == 0,
         'no section 18 and no line naming b864 in the file; §17 at :515 the last section')
    want = {}
    for k in AT:
        want[k] = fileof(TL[AT[k] - 1])
    got = find(set(want.values()))
    paras = []
    for k in ROWS:
        key, p = row(k, TL[AT[k] - 1], want[k] in got)
        case(('| `%s` |' % key) not in bs, 'no row keyed `%s` in the file' % key)
        case(bars(p) == 4, 'the row [%s] three cells, its inner bars escaped' % k)
        paras.append((k, p))
    for k in DATED:
        p = dated(k, TL[AT[k] - 1], want[k] in got, DATED[k][1])
        case(not p.startswith('|') and bars(p) == 0, 'the dated line [%s] no cell and no bar' % k)
        paras.append((k, p))
    blocks = ['', '---', '', HEAD, '', NOTE, '', '| key | work | grade in this corpus |', '|:--|:--|:--|'] + [p for k, p in paras[:len(ROWS)]] + ([
        '', DATED_HEAD, ''] + [p for k, p in paras[len(ROWS):]] if DATED else [])
    add = NL.join(blocks) + NL
    new = bo + add.encode('utf-8')
    case(new.startswith(bo) and new.count(b'\n') == bo.count(b'\n') + len(blocks), 'the file a prefix of the composition, %d line ends added' % len(blocks))
    I = ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    try:
        row('SR-48', '[SR-48] A ROW. no key here', False)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a row [SR-48] without its key refused')
    case(bars('| `k` | a |x| b | c |'.replace('|x|', '\\|x\\|')) == 4 and bars('| `k` | a |x| b | c |') == 6,
         'PLANTED: an unescaped bar inside a cell counted (the check can fail)')
    case(not BL[405].startswith('| `Platt2016` |'), 'PLANTED (negative): the line before :407 is not `Platt2016`s entry (the check can fail)')
    nf = sum(1 for k in AT if want[k] in got)
    print('b864 -- (R474)(4)(e): THE SOURCES OF BLOCK [S] FOR BIBLIOGRAPHY.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for k, p in paras:
        print('  [%s] %d characters ; %s ; %s' % (k, len(p), 'FOUND' if want[k] in got else 'NOT FOUND', p[:140]))
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **SOURCE ROWS 1 (1 ROW, 0 DATED LINES) ; FILES FOUND %d OF 1 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (nf, good, len(ctl)))
        return 0
    p = os.path.join(K.PP, BIB)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    back = open(p, 'rb').read()
    eq = back == new
    base = bo.count(b'\n')
    at = {'HEAD': base + 4}
    for i, k in enumerate(ROWS):
        at[k] = base + 10 + i
    for i, k in enumerate(DATED):
        at[k] = base + 10 + len(ROWS) + 3 + i
    rows = [dict(key=k, texts_line=AT[k], bib_line=at[k], found=want[k] in got, sha=sha(p2)[:16]) for k, p2 in paras]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b864 -- (R474)(4)(e): THE SOURCE OF BLOCK [S], [SR-48], ENTERED IN BIBLIOGRAPHY.md BY tools/b864_ledgers.py write (%s)' % stamp, '',
            '### BIBLIOGRAPHY.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(bo), sha(bo)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### section 18 at :%d' % at['HEAD'], '']
    bank += ['  [%s] texts :%d -> BIBLIOGRAPHY.md :%d, %s, %s, sha256 %s' % (
        r['key'], r['texts_line'], r['bib_line'],
        'ENTERED AS A ROW' if r['key'] in ROWS else 'ENTERED AS A DATED LINE under `%s` :%d' % DATED[r['key']],
        'the file FOUND by the seat by size and digest' if r['found'] else 'the file NOT FOUND among the author`s fetches', r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **SOURCE ROWS 1 ENTERED (1 AS A ROW, 0 AS DATED LINES) ; FILES FOUND %d OF 1 ; BIBLIOGRAPHY.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        nf, base + 1, base + len(blocks), 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b864_sources.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b864_sources.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b864', rows=rows, before=sha(bo), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    if sys.argv[1:] == ['readback']:
        sys.exit(readback())
    sys.exit(__doc__)
