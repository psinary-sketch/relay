# -*- coding: utf-8 -*-
"""tools/b842_ledgers.py -- b842, (R452)(4)(e): THE ONE DATED LINE OF BLOCK [S] ENTERED IN BIBLIOGRAPHY.md BEFORE A KEY IS APPLIED.
tools/b839_ledgers.py's route under this act's name ((R452)(2)(fl): "with them b839's tool for a dated line of BIBLIOGRAPHY.md, for (4)(e)"),
its form kept, written by the Write tool and committed before its run, a dry run counted as a run.

CHANGED FROM b839's, each for this act's block: (a) the one row is read from this act's texts bank (data/b842_texts.txt :17, [SR-47]), its
sha256 pinned, between the heads of [S] at :16 and :18. (b) THE PLACE: no new section and no table row: [SR-47] names a further read of a
work the file holds (`math/0309478`, its row in §17 at :521), so it is one dated line in the form of §17's dated lines (:531, :532, b839's),
appended after the file's last line (:532), in the list those lines open under their own head (:529). (c) The line says what [SR-47] says,
from its words after the key's clause to the end, the file's size and sha256 as [S] gives them, and the seat's find. (d) THE FIND: the file
named by [S] is looked for among the author's fetches by its size and sha256, as b839's tool looked; the line says found or not found; no
folder printed, banked or written. (e) No line naming b842 in the file. (f) `readback`: after the papers' commit is pushed, the remote's main
read by one ls-remote and set beside the papers' HEAD, and BIBLIOGRAPHY.md at that HEAD set beside the bytes this tool wrote; banked as
data/b842_sources_readback.txt.

  python -X utf8 -I -u tools/b842_ledgers.py dry|write|readback
    write: BIBLIOGRAPHY.md in the papers' repository; data/b842_sources.txt and .json      readback: data/b842_sources_readback.txt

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
import b842_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b842_texts.txt')
TEXTS_SHA = 'aed14a49'
K_ROW = 'SR-47'
AT_TEXTS = 17
KEY, KEY_AT = 'math/0309478', 521
BIB = 'BIBLIOGRAPHY.md'
LAST = 532
PRE = "[SR-47] A DATED LINE. Key `math/0309478` (its entry in §17 of the file). "
FORM_RX = re.compile(r'^- \*\*2026-12-20, b839, `\(R449\)`\(4\)\(e\)\*\* — `\S+` \(its entry, :\d+\), ')
ROOTS = [os.path.join(os.path.expanduser('~'), 'Downloads'), os.path.dirname(os.path.abspath(K.PP)), os.path.join(os.path.expanduser('~'), 'Desktop'),
         os.path.join(os.path.expanduser('~'), 'Documents')]   # ### b842: b839's typed folder read as the papers' parent, no host form written
FILE_RX = re.compile(r'The file: ([0-9,]+) bytes, sha256 ([0-9a-f]{64})')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def ids():
    import b842_address_scan as SC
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
        raise SystemExit('### THE ROW OF [S] NAMES NO FILE IN ITS FORM')
    return int(m.group(1).replace(',', '')), m.group(2)


def dated(line, found):
    if not line.startswith(PRE):
        raise SystemExit('### THE TEXTS :%d ARE NOT THE ROW [%s] IN ITS FORM' % (AT_TEXTS, K_ROW))
    words = line[len(PRE):]
    seat = ('found by the seat among the author’s fetches by its size and digest' if found else
            'not found among the author’s fetches by its size and digest; the line stands on [S]')
    return ('- **2026-12-20, b842, `(R452)`(4)(e)** — `%s` (its entry, :%d), %s The seat’s find: %s (block [S] of `(R452)`, [%s] at relay '
            '`data/b842_texts.txt` :%d; entered under `(R452)`(4)(e); relay `data/b842_sources.txt`).' % (KEY, KEY_AT, words, seat, K_ROW, AT_TEXTS))


def bars(s):
    return len(re.findall(r'(?<!\\)\|', s))


def readback():
    rc, head = git('rev-parse', 'HEAD')
    head = head.decode().strip()
    r = subprocess.run(['git', '-C', K.PP, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True, text=True)
    remote = (r.stdout.split() or [''])[0]
    J = json.load(io.open(os.path.join(RELAY, 'data', 'b842_sources.json'), encoding='utf-8'))
    rc2, blob = git('show', '%s:%s' % (head, BIB))
    eq_head = remote == head
    eq_blob = rc2 == 0 and sha(blob) == J['after']
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    L = ['b842 -- (R452)(4)(e): THE DATED LINE READ BACK AT THE PAPERS` REMOTE, BEFORE THE KEYS ARE APPLIED (%s)' % stamp, '',
         '  the papers` main at the remote (one ls-remote): %s' % remote[:12],
         '  the papers` HEAD: %s -- %s' % (head[:12], 'EQUAL' if eq_head else '### DIFFERS'),
         '  BIBLIOGRAPHY.md at that HEAD: sha256 %s ; the bytes tools/b842_ledgers.py wrote: sha256 %s -- %s' % (
             sha(blob)[:16] if rc2 == 0 else 'NONE', J['after'][:16], 'EQUAL' if eq_blob else '### DIFFERS'), '',
         '### ### **THE DATED LINE READ BACK AT THE REMOTE: %s.**' % ('EQUAL' if eq_head and eq_blob else 'NOT EQUAL')]
    with io.open(os.path.join(RELAY, 'data', 'b842_sources_readback.txt'), 'x', encoding='utf-8', newline='\n') as f:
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
    case(TL[AT_TEXTS - 1].startswith(PRE) and TL[15].startswith('---- [S] ') and TL[17] == '---- end [S]',
         'the texts :17 open [SR-47] in its form, between the heads of [S] at :16 and :18')
    rc, bo = git('show', 'HEAD:%s' % BIB)
    work = open(os.path.join(K.PP, BIB), 'rb').read()
    case(rc == 0 and work == bo, 'BIBLIOGRAPHY.md: its working file its blob at the papers` HEAD')
    case(bo.endswith(b'\n') and not bo.endswith(b'\n\n') and b'\r' not in bo and bo.count(b'\n') == LAST,
         'BIBLIOGRAPHY.md ends with one line end, no carriage return, its last line :%d (b839`s dated line)' % bo.count(b'\n'))
    bs = bo.decode('utf-8')
    BL = bs.split(NL)
    case(BL[KEY_AT - 1].startswith('| `%s` |' % KEY) and sum(1 for l in BL if l.startswith('| `%s` |' % KEY)) == 1, 'the entry `%s` at :%d, once' % (KEY, KEY_AT))
    case(BL[514].startswith('## §17') and not any(l.startswith('## §18') for l in BL), '§17 at :515 the last section')
    case(BL[528].startswith('*The further reads of works this file holds already') and all(FORM_RX.match(BL[i]) for i in (530, 531)),
         'the list of dated lines under its head at :529, its lines :531 and :532 in b839`s form')
    case(not re.search(r'(?<![0-9a-f])b842(?![0-9a-f])|\(R452\)', bs), 'no line naming b842 or (R452) in the file (b842 bounded, a digest`s letters read apart)')
    case(re.search(r'b842', '`03b842a2`') and not re.search(r'(?<![0-9a-f])b842(?![0-9a-f])', '`03b842a2`') and re.search(r'(?<![0-9a-f])b842(?![0-9a-f])', ', b842, '),
         'PLANTED: the bounded match reads a digest holding b842 as no name, and the act`s name in a line as one')
    want = fileof(TL[AT_TEXTS - 1])
    got = find({want})
    found = want in got
    p = dated(TL[AT_TEXTS - 1], found)
    case(not p.startswith('|') and bars(p) == 0, 'the dated line no cell and no bar')
    case(p.count('`') % 2 == 0 and '`a` b`'.count('`') % 2 == 1, 'the line`s code spans closed ; PLANTED: an odd count is found')
    add = p + NL
    new = bo + add.encode('utf-8')
    case(new.startswith(bo) and new.count(b'\n') == bo.count(b'\n') + 1, 'the file a prefix of the composition, 1 line end added')
    I = ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the address scan reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    try:
        dated('[SR-47] A DATED LINE. no key here', False)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a row [SR-47] out of its form refused')
    case(not BL[KEY_AT - 2].startswith('| `%s` |' % KEY), 'PLANTED (negative): the line before :%d is not the entry (the check can fail)' % KEY_AT)
    print('b842 -- (R452)(4)(e): THE DATED LINE OF BLOCK [S] FOR BIBLIOGRAPHY.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    print('  [%s] %d characters ; %s ; %s' % (K_ROW, len(p), 'FOUND' if found else 'NOT FOUND', p[:160]))
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **SOURCE ROWS 1 (0 ROWS, 1 DATED LINE) ; FILES FOUND %d OF 1 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (int(found), good, len(ctl)))
        return 0
    pth = os.path.join(K.PP, BIB)
    with open(pth + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(pth + '.tmp', pth)
    back = open(pth, 'rb').read()
    eq = back == new
    at = bo.count(b'\n') + 1
    rows = [dict(key=K_ROW, texts_line=AT_TEXTS, bib_line=at, found=found, sha=sha(p)[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b842 -- (R452)(4)(e): THE DATED LINE OF BLOCK [S], [SR-47], ENTERED IN BIBLIOGRAPHY.md BY tools/b842_ledgers.py write (%s)' % stamp, '',
            '### BIBLIOGRAPHY.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(bo), sha(bo)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '',
            '  [%s] texts :%d -> BIBLIOGRAPHY.md :%d, ENTERED AS A DATED LINE under `%s` :%d, %s, sha256 %s' % (
                K_ROW, AT_TEXTS, at, KEY, KEY_AT, 'the file FOUND by the seat by size and digest' if found else 'the file NOT FOUND among the author`s fetches', rows[0]['sha'])]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **SOURCE ROWS 1 ENTERED (0 AS ROWS, 1 AS DATED LINE) ; FILES FOUND %d OF 1 ; BIBLIOGRAPHY.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        int(found), at, at, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b842_sources.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b842_sources.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b842', rows=rows, before=sha(bo), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    if sys.argv[1:] == ['readback']:
        sys.exit(readback())
    sys.exit(__doc__)
