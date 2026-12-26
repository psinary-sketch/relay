"""tools/b856_ledgerlines.py -- b856, (R466)(9): THIS ACT'S LEDGER LINES [L1] AND [L2] TO OPEN_TRAILS.md.

b856's own: carried from tools/b855_ledgerlines.py by the standing carry (data/b856_carry_ledgerlines.txt) and set at component 6
((R466)(2)(hb)) to this act: b855's composer read the banks of a papers act (keys, editions, re-pin, gates, registry, ERRATA, the records)
and this act has none of them ((4) to (7), (16)); its form is kept -- the line of block [L] with the seat's figures read from this act's
banks by needles each found once, the file read at the papers' HEAD, the controls with a planted negative, one append, the read back and its
bank -- and its composer set to this act's banks: the folders of (17) (data/b856_deposit_folders.txt, its two feet), the drafts of (18)
(data/b856_drafts.txt, its foot) and the monograph's draft with the relations (data/b856_monograph_relations.txt, its foot). [L2] is entered
in the words the block gives ((9): "being a note of the author's own"), with its place in the texts beside it.

  own  (R466)(9): [L1] of data/b856_texts.txt (:10) with its figures, then [L2] (:11) in its own words; banks data/b856_ledgerlines.txt
       and .json.

  python -X utf8 -I -u tools/b856_ledgerlines.py own dry|write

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
import b856_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21052   # ### b856 component 6: OPEN_TRAILS ends with b855's [L1] at :21052, entered by b855's close (read at step zero, scratch sz856.py)
OT_LAST = "[L1] THE LAST ACT BEFORE THE AUTHOR OPENS THE RECORDS: SEVEN GATED PAPERS"
TEXTS_SHA = 'fd81ef1e'
L1_HEAD = "[L1] THE ACT AFTER b855: THE FOLDERS OF THE DEPOSIT COMPLETED"
L2_HEAD = "[L2] A SUBJECT CLUSTER NOTED BY THE AUTHOR FOR PHASE 2"
CLAUSE = 'Entered under `(R466)`(9).'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b856's [L1] and [L2]: the texts' lines :10 and :11, [L1] with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b856_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b856`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[8].startswith('---- [L]') and TX[9].startswith(L1_HEAD) and TX[10].startswith(L2_HEAD) and TX[11].startswith('---- end [L]'),
         'b856`s block [L] at :9 to :12, its [L1] at :10 and its [L2] at :11')

    def one(bank, rx, what):
        t = rd(bank) or ''
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: its needle in %s found once (%d)' % (what, bank, len(m)))
        return m[0] if len(m) == 1 else None

    fo = one('b856_deposit_folders.txt', r'\(17\): RECORDS (\d+) ; FOLDERS OF b855 TAKEN (\d+), MADE AGAIN (\d+) ; FILES SAME (\d+) ; PRINTABLE COPIES PLACED (\d+) ; PAGE TEXTS CHANGED (\d+) OF (\d+) ; NAMES NOT FOUND (\d+) ;', 'the folders of (17)')
    fc = one('b856_deposit_folders.txt', r'\(17\)\(d\) THE CHECK: PAPERS` FILES EQUAL (\d+), NOT EQUAL (\d+) ; COMPANIONS EQUAL (\d+) OF (\d+) ; FILES SCANNED (\d+) ; HITS IN A KERNEL`S ARCHIVE (\d+) ; HITS IN A PAPER`S FILE, A COPY OR A PAGE TEXT (\d+) ;', 'the check of (17)(d)')
    dr = one('b856_drafts.txt', r'\(18\)\(f\): RECORDS (\d+) ; DRAFTS MADE (\d+), NOT MADE (\d+) ; READ BACK SAME (\d+), DIFFERS (\d+) ; THE LICENCE AT ZENODO`S DEFAULT (\d+) ; EACH A DRAFT NOT PUBLISHED ;', 'the drafts of (18)')
    mr = one('b856_monograph_relations.txt', r"THE MONOGRAPH'S DRAFT: FOUND ONCE AFTER THE AUTHOR'S PRESS, (\d+) FILES SENT, EACH SAME, THE FIELDS SET ; THE RELATIONS: (\d+) SET ON (\d+) DRAFTS, (\d+) LEFT OUT \(SIDE-kernel AT v1\.12\) ;", 'the monograph`s draft and the relations')
    if not all((fo, fc, dr, mr)):
        return []
    F = (" THE SEAT'S FIGURES FROM THE BANKS: of %s records, %s folders of b855 taken and %s made again, %s printable copies placed from the delivery, "
         "%s of %s page texts set with the fields and %s name of a kernel's paragraph not found at its tag (relay `data/b856_deposit_folders.txt`); "
         "the check run again: %s papers' files equal to their copies inside and %s not, companions %s of %s equal, %s files scanned, hits in %s files and "
         "members of kernels' archives and in no paper's file, copy or page text (%s); at Zenodo %s drafts made and %s not made, read back SAME %s and "
         "DIFFERS %s, each a draft not published, the licence of %s kernels that hold no licence file at Zenodo's default, for the author to set before "
         "publishing (relay `data/b856_drafts.txt`); the monograph's draft found after the author's press, %s files sent; %s relations set on %s drafts "
         "and %s left out, each to SIDE-kernel at the tag the papers cite, whose record deposits the tag after it "
         "(relay `data/b856_monograph_relations.txt`). %s" % (
             fo[0], fo[1], fo[2], fo[4], fo[5], fo[6], fo[7], fc[0], fc[1], fc[2], fc[3], fc[4], fc[5], fc[6],
             dr[1], dr[2], dr[3], dr[4], dr[5], mr[0], mr[1], mr[2], mr[3], CLAUSE))
    return [('L1', 10, TX[9].rstrip() + ' ' + F + ' (relay `data/b856_texts.txt` :10)'),
            ('L2', 11, TX[10].rstrip() + ' ' + CLAUSE + ' (relay `data/b856_texts.txt` :11)')]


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
         'OPEN_TRAILS.md ends at :%d with b855`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R466)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R466)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b855`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 2 and paras[0][2].startswith(L1_HEAD) and paras[1][2].startswith(L2_HEAD)
             and all(p.count(CLAUSE) == 1 for _k, _n, p in paras), 'two paragraphs, [L1] and [L2], the clause of (9) once in each')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    case(not re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', add), 'no identifier of a person`s form in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 4), 'the file a prefix of the composition, 4 line ends added (2 lines)')
    print('b856 -- (R466)(9): THIS ACT`S LEDGER LINES FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    rows = [dict(key='L1', texts_line=10, ot_line=n1, sha=sha(paras[0][2])[:16]), dict(key='L2', texts_line=11, ot_line=n1 + 2, sha=sha(paras[1][2])[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b856 -- (R466)(9): THIS ACT`S LEDGER LINES [L1] AND [L2] APPENDED TO OPEN_TRAILS.md BY tools/b856_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] b856`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 2 ; OPEN_TRAILS.md :%d AND :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, n1 + 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b856_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b856_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b856', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
