"""tools/b861_ledgerlines.py -- b861, (R471)(9): THIS ACT'S LEDGER LINES [L1] AND [L2] TO OPEN_TRAILS.md.

b861's own: carried from tools/b860_ledgerlines.py by the standing carry (data/b861_carry_ledgerlines.txt) and set at component 3
((R471)(2)(hn)) to this act: (R471)(9) gives [L1] of block [L] to OPEN_TRAILS and [L2] as a dated note beneath REGISTRY's tables; "Where
the ledger-lines tool as carried cannot append beneath REGISTRY's tables, [L2] is entered in OPEN_TRAILS after [L1] under its own opening
and the closing says so." The tool as carried holds no append to REGISTRY.md, so [L2] goes to OPEN_TRAILS after [L1], its own paragraph
opening with its own key. Its form is kept -- each line of block [L] with the seat's figures read from this act's banks by needles each
found once, the file read at the papers' HEAD, the controls with a planted negative, one append, the read back and its bank -- and its
composer set to this act's banks: the thirty-nine as published (data/b861_published.txt) and the table (data/b861_deposited.txt), each by
its foot.

  own  (R471)(9): [L1] and [L2] of data/b861_texts.txt (:7, :8) with their figures; banks data/b861_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b861_ledgerlines.py own dry|write

No identifier or host form in what it appends; no value of a zero; no git write; nothing fetched. REGISTRY.md is not written.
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
import b861_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21062   # ### b861 component 3: OPEN_TRAILS ends with b860's [L1] at :21062 (read at step zero, scratch sz860.py)
OT_LAST = "[L1] THE SHORT ACT AFTER b858: RECORD 14, SIDE-lv-conservation AT v0.19.0, A DRAFT OF A NEW VERSION OF ITS RECORD"   # ### b860's [L1]
TEXTS_SHA = 'd8a35354'
L1_HEAD = "[L1] THE DEPOSIT PUBLISHED AND READ BACK: THIRTY-NINE RECORDS AT ZENODO"
L2_HEAD = "[L2] 27 DECEMBER 2026, A DATED NOTE: THE DEPOSIT OF THE WAVE."
CLAUSE = 'Entered under `(R471)`(9).'
L2_PLACE = ("Entered in OPEN_TRAILS after [L1] under its own opening, the ledger-lines tool as carried holding no append beneath REGISTRY's "
            "tables ((R471)(9)); REGISTRY.md is not written at b861.")


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b861's [L1] and [L2]: the texts' lines :7 and :8 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b861_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b861`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[5].startswith('---- [L]') and TX[6].startswith(L1_HEAD) and TX[7].startswith(L2_HEAD) and TX[8].startswith('---- end [L]'),
         'b861`s block [L] at :6 to :9, [L1] at :7 and [L2] at :8')

    def one(bank, rx, what):
        t = rd(bank) or ''
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: its needle in %s found once (%d)' % (what, bank, len(m)))
        return m[0] if len(m) == 1 else None

    pb = one('b861_published.txt', r'\(17\)\(a\) THE THIRTY-NINE: READ (\d+) ; PUBLIC (\d+) ; PUBLIC AND SAME (\d+) ; NOT SAME ([A-Z0-9, ]+) ; RELATIONS (\d+), RESOLVING TO A PUBLIC RECORD (\d+), NAMING NO RECORD OF ZENODO (\d+) ; \(17\)\(c\) A DESCRIPTION WITH A TOOL`S WORD (\d+)\.',
             'the thirty-nine as published, (17)(a) and (c)')
    tb = one('b861_deposited.txt', r'\(17\)\(b\) THE TABLE: ROWS (\d+) ; KERNELS (\d+), AS PUSHED (\d+) ; PAPERS (\d+), AS PUSHED (\d+) ; THE MONOGRAPH (\d+), AS PUSHED (\d+) ;',
             'the table, (17)(b)')
    if not all([pb, tb]):
        return []
    F1 = (" THE SEAT'S FIGURES FROM THE BANKS: read at the site with no token %s, public %s, public and SAME beside their folders %s, not SAME %s; "
          "relations %s, each resolving to a public record of Zenodo (%s); a description holding a tool's word %s (relay `data/b861_published.txt`); "
          "the table %s rows: kernels %s, as pushed %s; papers %s, as pushed %s, each file equal to its file inside the gate but at the lines of the "
          "author's name; the monograph %s, as pushed %s (relay `data/b861_deposited.txt`). %s" % (
              pb[0], pb[1], pb[2], pb[3].strip().lower(), pb[4], pb[5], pb[7], tb[0], tb[1], tb[2], tb[3], tb[4], tb[5], tb[6], CLAUSE))
    F2 = ' %s %s' % (L2_PLACE, CLAUSE)
    return [('L1', 7, TX[6].rstrip() + ' ' + F1 + ' (relay `data/b861_texts.txt` :7)'),
            ('L2', 8, TX[7].rstrip() + F2 + ' (relay `data/b861_texts.txt` :8)')]


def run_own(how):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    paras = own(case)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    OL = ot.decode('utf-8').split(NL)
    case(ot.count(b'\n') == OT_END and OL[OT_END - 1].startswith(OT_LAST),
         'OPEN_TRAILS.md ends at :%d with b860`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R471)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R471)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b860`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 2 and paras[0][2].startswith(L1_HEAD) and paras[1][2].startswith(L2_HEAD) and all(p[2].count(CLAUSE) == 1 for p in paras),
             'two paragraphs, [L1] then [L2] under its own opening, the clause of (9) once in each')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    case(not re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', add), 'no identifier of a person`s form in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 4), 'the file a prefix of the composition, 4 line ends added (2 lines)')
    print('b861 -- (R471)(9): THIS ACT`S LEDGER LINES FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for _k, _n, p in paras:
        print('  ' + p)
        print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl) or not paras:
        print('### ### **LEDGER LINES %d ; CONTROLS %d OF %d AS WANTED ; %s -- NOTHING WRITTEN.**' % (len(paras), good, len(ctl), 'DRY' if how != 'write' else 'REFUSED'))
        return 1 if how == 'write' else 0
    if how != 'write':
        print('### ### **LEDGER LINES %d ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (len(paras), good, len(ctl)))
        return 0
    p = os.path.join(K.PP, OT)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    eq = open(p, 'rb').read() == new
    n1 = ot.count(b'\n') + 2
    rows = [dict(key='L1', texts_line=7, ot_line=n1, sha=sha(paras[0][2])[:16]), dict(key='L2', texts_line=8, ot_line=n1 + 2, sha=sha(paras[1][2])[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b861 -- (R471)(9): THIS ACT`S LEDGER LINES [L1] AND [L2] APPENDED TO OPEN_TRAILS.md BY tools/b861_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### [L2] entered in OPEN_TRAILS after [L1] under its own opening: the tool as carried holds no append beneath REGISTRY`s tables ((R471)(9)); REGISTRY.md not written.', '']
    bank += ["  [%s] b861`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 2 ; OPEN_TRAILS.md :%d AND :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, n1 + 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b861_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b861_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b861', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq, l2_place='OPEN_TRAILS after [L1]'), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
