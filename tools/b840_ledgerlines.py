# -*- coding: utf-8 -*-
"""tools/b840_ledgerlines.py -- b840, (R450)(9)(a) and (b): THE LEDGER LINES TO OPEN_TRAILS.md, b839's CARRIED AND THEN THIS ACT'S OWN.

b840's own: carried from tools/b839_ledgerlines.py by the standing carry template (data/b840_carry_ledgerlines.txt; b839 -> b840,
R449 -> R450) and set at step zero by the seat (Write, after the carry; (R450)(2)(ff)): the carried file was b837's tool shifted twice and
never run at b839, its figures and needles b837's own; its form is kept -- each paragraph a line of block [L] with the seat's figures read
from the banks by needles each found once, the texts' line cited, appended to OPEN_TRAILS.md after one blank line, no dated line rewritten,
the file read back, each control able to fail and a control not as wanted holding the whole write -- and it is set in two modes:

  carried  (R450)(9)(a): b839's [L1], [L2] and [L3] of (R449) from data/b839_texts.txt (:25 to :27), in the words of (R449)(9): [L1] with
           its figures and dispositions set from b839's banks and its closing (data/b839_closing.txt) and the one clause the ruling orders,
           that the line is entered at b840, b839's ceiling the cause; [L2] as the texts give it, to the order W-ORD-EPSTEIN-CLASSICAL; [L3]
           to the order W-ORD-ZETA23-SERIAL-BUILD in the sentence READ, THE AXIOMS EQUAL as b839's bank gives it
           (data/b839_zeta23_axioms.txt :28), with the free memory at the call's start and the least read under it and the two lists
           (:13 to :20), the order closed. OPEN_TRAILS.md ending at b838's [L1] (:21014). Banks data/b840_ledgerlines_carried.txt and .json.
  own      (R450)(9)(b): this act's [L1] of data/b840_texts.txt (:11) with its figures from this act's banks; OPEN_TRAILS.md ending at the
           carried [L3]. Its figures are read from banks written at components 2 to 4; it is set at component 4 by the Edit tool and
           committed before its run. Until then its dry run prints NOT SET.

  python -X utf8 -I -u tools/b840_ledgerlines.py carried|own dry|write

No identifier or host form in what it appends; no value of a zero; no git write; nothing fetched.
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
import b840_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    return io.open(os.path.join(D, name), encoding='utf-8').read()


def carried(case):
    """b839's three lines composed; returns [(key, texts line, paragraph)]"""
    TX = rd('b839_texts.txt').split(NL)
    case(sha(rd('b839_texts.txt').encode('utf-8')).startswith('a36383e5'), 'b839`s texts at their banked bytes (a36383e5)')
    case(TX[23].startswith('---- [L] THE LEDGER LINES') and TX[27] == '---- end [L]', 'b839`s block [L] at :24 to :28')
    case([TX[k][:4] for k in (24, 25, 26)] == ['[L1]', '[L2]', '[L3]'], 'its [L1], [L2], [L3] at :25, :26, :27')
    CL = rd('b839_closing.txt')

    def one(rx, what):
        m = re.findall(rx, CL)
        case(len(m) == 1, 'b839`s closing: %s found once (%d)' % (what, len(m)))
        return m[0] if m else None
    keys = one(r'KEYS (\d+) IN 17 PAPERS \(GROUP Z (\d+) ; VERSION (\d+)\) ; APPLIED (\d+) ; RETURNED UNDER \(4\)\(b\) 0 ; RETURNED UNDER \(4\)\(d\) 0', 'the keys')
    src = one(r'SOURCE ROWS (\d+) ENTERED \((\d+) AS ROWS, (\d+) AS DATED LINES\)', 'the rows of [S]')
    eds = one(r'EDITIONS WRITTEN (\d+) OF 17, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL (\d+)', 'the editions')
    rp = one(r'ROWS (\d+) ; DISPOSITIONS (\d+): SAME (\d+), MOVED 0, STATEMENT DIFFERS 0, GONE 0, UNREAD 0', 'the re-pin reader')
    bc = one(r'THE SEVENTEEN EDITIONS REFUSED (\d+), THE ACT GOES ON', 'the builder`s check')
    sc = one(r'TABLE D HITS (\d+) ; TABLE E STRINGS (\d+)', 'the reader`s scan')
    se = one(r'the check of \(5\)\(d\) readings (\d+), SAME (\d+), NOT APPLICABLE (\d+), DIFFERS (\d+)', 'the check of (5)(d)')
    it = one(r'\(N2\) DOES NOT HOLD -- the gates printed (\d+) item\(s\) in (\d+) paper\(s\) \(APTS (\d+), BAL (\d+), RES (\d+)\)', 'the items')
    rg = one(r'REGISTRY BLOCKS (\d+), EACH NAMING ITS EDITION THE COPY OF RECORD', 'the registry blocks')
    hr = one(r'this page at 2026-12-20T14:32:54Z, hour (\d+\.\d+) of the clock, (\d+\.\d+) with the root`s wait set apart', 'the page`s hour')
    wt = one(r'Three papers asked 09:45:38\.794Z, answered 13:25:48\.782Z, (\d+) s \((\d+\.\d+) h\) ; Three', 'the wait of (6)(e)')
    sr = one(r'\(N5\) READ AT THE SEARCH`S FOOT -- ### ### \*\*\(7\): PS LINES (\d+), ITEMS (\d+),', 'the search`s line for the monograph')
    if None in (keys, src, eds, rp, bc, sc, se, it, rg, hr, wt, sr):
        return []
    F1 = (" THE SEAT'S FIGURES FROM b839'S BANKS: the %s keys of part 2 applied in the seventeen papers (group Z %s, the version keys %s), none "
          "returned, each composition equal to part 2's digest, %s editions written beside their sources and read back equal (relay "
          "`data/b839_keys.txt`, `data/b839_editions.txt`); the rows of [S] entered before the keys, %s, %s as rows and %s as dated lines "
          "(relay `data/b839_sources.txt`); the re-pin reader read %s dispositions of %s rows, each SAME (relay `data/b839_repin.txt`); the "
          "map's builder in its check mode refused %s of the seventeen; the reader's scan printed %s hits in table D and %s strings of table E; "
          "of the %s readings of (5)(d), %s SAME, %s NOT APPLICABLE and %s DIFFERS, each set beside its row and read at its paper's gate "
          "(relay `data/b839_sentences.txt`); the gates printed %s items in %s papers (A Place to Stand %s, Balance and Positivity %s, The "
          "Residue %s), each entered on the author's answer to the question of (R449)(6)(e), items carried, its wait %s s (%s h) inside the "
          "ceiling, and the other fourteen by (6)(d), all seventeen inside (relay `data/b839_safe.txt`); %s registry blocks; the page at hour "
          "%s of the clock, %s with the root's wait apart (relay `data/b839_closing.txt`). Entered at b840 under `(R450)`(9)(a), b839's "
          "ceiling the cause: the wait of the question of (6)(e) counted inside it left no hour for this line, nor for the dated lines of "
          "ERRATA for the seventeen editions, entered at b840 beside it." % (
              keys[0], keys[1], keys[2], eds[0], src[0], src[1], src[2], rp[1], rp[0], bc, sc[0], sc[1], se[0], se[1], se[2], se[3],
              it[0], it[1], it[2], it[3], it[4], wt[0], wt[1], rg, hr[0], hr[1]))
    AX = rd('b839_zeta23_axioms.txt').split(NL)
    case(AX[27].startswith('  READ, THE AXIOMS EQUAL: the axioms of the main theorem in the build made at this laboratory are those the source'),
         'b839`s axioms bank :28 the sentence of (3)(g), READ, THE AXIOMS EQUAL')
    m = re.search(r'free at start (\d+) MB', AX[12])
    m2 = re.search(r'least free (\d+) MB', AX[13])
    m3 = re.search(r'(\d+) s, exit 0', AX[12])
    case(m and m2 and m3 and AX[16].strip() == AX[19].strip() and 'depends on axioms: [propext, Classical.choice, Quot.sound]' in AX[16],
         'b839`s axioms bank :13 to :20: the free memory at the start and the least, the two lists equal')
    if not (m and m2 and m3):
        return []
    F3 = (" THE SEAT'S READ FROM THE BANK: %s The call began with %s MB free and read %s MB at the least under it, %s s, exit 0; this build "
          "prints %s, and the recorded run (AUDIT.md :80 at 3635e748) prints %s (relay `data/b839_zeta23_axioms.txt` :13 to :20, :28). "
          "The order is closed." % (AX[27].strip(), m.group(1), m2.group(1), m3.group(1), AX[16].strip(), AX[19].strip()))
    return [('L1', 25, TX[24] + F1 + ' (relay `data/b839_texts.txt` :25)'),
            ('L2', 26, TX[25] + ' (relay `data/b839_texts.txt` :26)'),
            ('L3', 27, TX[26] + F3 + ' (relay `data/b839_texts.txt` :27)')]


def run(mode, how):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    if mode == 'own':
        print('b840 -- (R450)(9)(b): THE LEDGER LINE, mode own: NOT SET -- its figures are read from banks written at components 2 to 4; '
              'set at component 4 by the Edit tool and committed before its run')
        print('### ### **NOT SET AT THIS STEP ; NOTHING WRITTEN.**')
        return 3
    paras = carried(case)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    OL = ot.decode('utf-8').split(NL)
    case(ot.count(b'\n') == 21014 and OL[21013].startswith("[L1] `W-ORD-ZETA23-SERIAL-BUILD`, CONTINUED ALONE UNDER (R448) AT b838"),
         'OPEN_TRAILS.md ends at :21014 with b838`s [L1] (%d line ends)' % ot.count(b'\n'))
    case('Entered at b840' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line entered at b840')
    case([k for k, _n, _p in paras] == ['L1', 'L2', 'L3'], 'three paragraphs: [L1], [L2], [L3]')
    case(all('(R449)' in p for _k, _n, p in paras), 'each names (R449), the ruling it was written under')
    case(sum(1 for _k, _n, p in paras if 'Entered at b840 under `(R450)`(9)(a), b839' in p) == 1 and paras and 'Entered at b840' in paras[0][2],
         'the clause of (9)(a) in [L1] alone')
    case(len(paras) == 3 and paras[1][2].startswith('[L2] `W-ORD-EPSTEIN-CLASSICAL`') and paras[2][2].startswith('[L3] `W-ORD-ZETA23-SERIAL-BUILD`')
         and 'READ, THE AXIOMS EQUAL' in paras[2][2], '[L2] names W-ORD-EPSTEIN-CLASSICAL and [L3] W-ORD-ZETA23-SERIAL-BUILD at their heads, [L3] in the sentence READ, THE AXIOMS EQUAL')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    case(not re.match(r"\[L1\] `W-ORD-ZETA23-SERIAL-BUILD`, CONTINUED ALONE UNDER \(R448\)", OL[21011] if len(OL) > 21011 else ''),
         'PLANTED (negative): :21012 read as b838`s [L1] fails')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 6, 'the file a prefix of the composition, 6 line ends added (3 lines)')
    print('b840 -- (R450)(9)(a): b839`S LEDGER LINES FOR OPEN_TRAILS.md, mode carried, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for _k, _n, p in paras:
        print('  ' + p)
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        print('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
        return 1
    if how != 'write':
        print('### ### **LEDGER LINES %d ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (len(paras), good, len(ctl)))
        return 0
    p = os.path.join(K.PP, OT)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    back = open(p, 'rb').read()
    eq = back == new
    rows, n = [], ot.count(b'\n') + 2
    for k, tl, para in paras:
        rows.append(dict(key=k, texts_line=tl, ot_line=n, sha=sha(para)[:16]))
        n += 2
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b840 -- (R450)(9)(a): b839`S LEDGER LINES [L1], [L2] AND [L3] APPENDED TO OPEN_TRAILS.md BY tools/b840_ledgerlines.py carried write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] b839`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 3 ; OPEN_TRAILS.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (rows[0]['ot_line'], rows[-1]['ot_line'], 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b840_ledgerlines_carried.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b840_ledgerlines_carried.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b840', mode='carried', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] in ('carried', 'own') and sys.argv[2] in ('dry', 'write'):
        sys.exit(run(sys.argv[1], sys.argv[2]))
    sys.exit(__doc__)
