"""tools/b857_ledgerlines.py -- b857, (R467)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b857's own: carried from tools/b856_ledgerlines.py by the standing carry (data/b857_carry_ledgerlines.txt) and set at component 5
((R467)(2)(he)) to this act: b856's composer read its folders, its drafts and its monograph's relations, and wrote two lines; (R467)(9)
gives one line, [L1] of block [L]. Its form is kept -- the line of block [L] with the seat's figures read from this act's banks by needles
each found once, the file read at the papers' HEAD, the controls with a planted negative, one append, the read back and its bank -- and its
composer set to this act's banks: the names of (17)(a) (data/b857_names.txt), the drafts' files of (17)(a) (data/b857_drafts_files_*.txt,
five parts), the page texts and licences of (17)(b) (data/b857_pages.txt, data/b857_drafts_licences.txt), the relations of (17)(c)
(data/b857_drafts_relations.txt) and the read back of (17)(d) (data/b857_drafts.txt), each by its foot.

  own  (R467)(9): [L1] of data/b857_texts.txt (:10) with its figures; banks data/b857_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b857_ledgerlines.py own dry|write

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
import b857_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21056   # ### b857 component 5: OPEN_TRAILS ends with b856's [L2] at :21056, entered by b856's close (read at step zero, scratch sz857.py)
OT_LAST = "[L2] A SUBJECT CLUSTER NOTED BY THE AUTHOR FOR PHASE 2"
TEXTS_SHA = '728c09c9'
L1_HEAD = "[L1] THE SHORT ACT AFTER b856, BEFORE THE AUTHOR PUBLISHES: THREE MENDS OF THE DRAFTS AT ZENODO"
CLAUSE = 'Entered under `(R467)`(9).'
PARTS = ('39', '20_24', '25_29', '30_34', '35_38')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b857's [L1]: the texts' line :10 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b857_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b857`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[8].startswith('---- [L]') and TX[9].startswith(L1_HEAD) and TX[10].startswith('---- end [L]'),
         'b857`s block [L] at :9 to :11, its one line [L1] at :10')

    def one(bank, rx, what):
        t = rd(bank) or ''
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: its needle in %s found once (%d)' % (what, bank, len(m)))
        return m[0] if len(m) == 1 else None

    nm = one('b857_names.txt', r'\(17\)\(a\): DEPOSIT COPIES SET (\d+) OF 20 \(THE MONOGRAPH`S FOUR LINES AND THE TWO LINES IN EACH OF THE NINETEEN\), NOT SET (\d+) ; PRINTABLE COPIES MADE (\d+), NOT MADE (\d+) ; THE COMPANIONS` COPIES REPLACED AND EQUAL (\d+) OF (\d+) ;', 'the names of (17)(a)')
    fl = [one('b857_drafts_files_%s.txt' % k, r'\(17\)\(a\) THE DRAFTS` FILES: DRAFTS (\d+) ; READ SAME (\d+) ; NOT AS WANTED (\d+) ;', 'the drafts` files, part %s' % k) for k in PARTS]
    pg = one('b857_pages.txt', r'\(17\)\(b\) IN THE PAGE TEXTS: SET (\d+), THE KERNELS WITH A LICENCE FILE READ AND NOT CHANGED (\d+) ; \(17\)\(c\): THE SENTENCE ADDED (\d+) ;', 'the page texts of (17)(b), (c)')
    lc = one('b857_drafts_licences.txt', r'\(17\)\(b\): KERNEL DRAFTS WITH NO LICENCE FILE (\d+) ; THE LICENCE SET AND READ SAME (\d+) ; NOT AS WANTED (\d+) ;', 'the licences of (17)(b)')
    rl = one('b857_drafts_relations.txt', r'THE RELATIONS: DRAFTS (\d+) SET, NOT SET (\d+) ; RELATIONS (\d+), TO SIDE-kernel`S RECORD FROM THE ROWS AT v1\.12 (\d+) ; LEFT OUT (\d+) ; THE SENTENCE SET ;', 'the relations of (17)(c)')
    dr = one('b857_drafts.txt', r'\(17\)\(d\): RECORDS (\d+) ; DRAFTS READ (\d+), NOT READ (\d+) ; READ BACK SAME (\d+), DIFFERS (\d+) ; THE LICENCE AT ZENODO`S DEFAULT (\d+) ; EACH A DRAFT NOT PUBLISHED ;', 'the read back of (17)(d)')
    if not all([nm, pg, lc, rl, dr] + fl):
        return []
    fd, fs = sum(int(x[0]) for x in fl), sum(int(x[1]) for x in fl)
    F = (" THE SEAT'S FIGURES FROM THE BANKS: the deposit copies set %s of 20 and not set %s, the printable copies made %s and not made %s, by Microsoft "
         "Edge in its headless print mode, and the companions' copies in the monograph's folder equal %s of %s (relay `data/b857_names.txt`); the "
         "drafts of papers taking their files %s, read SAME %s (relay `data/b857_drafts_files_*.txt`); the MIT licence set on %s of %s kernel drafts "
         "with no licence file and read SAME, the %s with a licence file not changed (relay `data/b857_drafts_licences.txt`, `data/b857_pages.txt`); "
         "%s relations on %s drafts, %s of them to SIDE-kernel's record, %s left out, and the sentence added %s (relay `data/b857_drafts_relations.txt`); "
         "of %s drafts read back SAME %s and DIFFERS %s, the licence at Zenodo's default %s, each a draft not published (relay `data/b857_drafts.txt`). %s" % (
             nm[0], nm[1], nm[2], nm[3], nm[4], nm[5], fd, fs, lc[1], lc[0], pg[1], rl[2], rl[0], rl[3], rl[4], pg[2],
             dr[0], dr[3], dr[4], dr[5], CLAUSE))
    return [('L1', 10, TX[9].rstrip() + ' ' + F + ' (relay `data/b857_texts.txt` :10)')]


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
         'OPEN_TRAILS.md ends at :%d with b856`s [L2] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R467)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R467)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b856`s [L2] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count(CLAUSE) == 1, 'one paragraph, [L1], the clause of (9) once')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    case(not re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', add), 'no identifier of a person`s form in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b857 -- (R467)(9): THIS ACT`S LEDGER LINES FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    rows = [dict(key='L1', texts_line=10, ot_line=n1, sha=sha(paras[0][2])[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b857 -- (R467)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b857_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] b857`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b857_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b857_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b857', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
