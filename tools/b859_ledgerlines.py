"""tools/b859_ledgerlines.py -- b859, (R469)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b859's own: carried from tools/b858_ledgerlines.py by the standing carry (data/b859_carry_ledgerlines.txt) and set at component 5
((R469)(2)(he)) to this act: b858's composer read its folders, its drafts and its monograph's relations, and wrote two lines; (R469)(9)
gives one line, [L1] of block [L]. Its form is kept -- the line of block [L] with the seat's figures read from this act's banks by needles
each found once, the file read at the papers' HEAD, the controls with a planted negative, one append, the read back and its bank -- and its
composer set to this act's banks: the names of (17)(a) (data/b859_names.txt), the drafts' files of (17)(a) (data/b859_drafts_files_*.txt,
five parts), the page texts and licences of (17)(b) (data/b859_pages.txt, data/b859_drafts_licences.txt), the relations of (17)(c)
(data/b859_drafts_relations.txt) and the read back of (17)(d) (data/b859_drafts.txt), each by its foot.

  own  (R469)(9): [L1] of data/b859_texts.txt (:10) with its figures; banks data/b859_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b859_ledgerlines.py own dry|write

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
import b859_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21058   # ### b859 component 6: OPEN_TRAILS ends with b858's [L1] at :21058, entered by b858's close (read at step zero, scratch sz858.py)
OT_LAST = "[L1] THE SHORT ACT AFTER b856, BEFORE THE AUTHOR PUBLISHES: THREE MENDS OF THE DRAFTS AT ZENODO"   # ### b858's [L1], set back from the carry's shift
TEXTS_SHA = '9f4c2bde'
L1_HEAD = "[L1] THE SHORT ACT AFTER b858, BEFORE THE AUTHOR PUBLISHES: TWO MENDS OF THE DRAFTS AT ZENODO"
CLAUSE = 'Entered under `(R469)`(9).'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b859's [L1]: the texts' line :10 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b859_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b859`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[8].startswith('---- [L]') and TX[9].startswith(L1_HEAD) and TX[10].startswith('---- end [L]'),
         'b859`s block [L] at :9 to :11, its one line [L1] at :10')

    def one(bank, rx, what):
        t = rd(bank) or ''
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: its needle in %s found once (%d)' % (what, bank, len(m)))
        return m[0] if len(m) == 1 else None

    # ### b859 component 6: the composer set to this act's banks, each by its foot as this act's tools wrote it, each needle's yield printed
    pt = one('b859_descs.txt', r'\(17\)\(a\) THE PAGE TEXTS: RECORDS (\d+) ; SET (\d+) ; NOT IN THE FILE (\d+) ; THE FILE`S TITLES MATCHED (\d+) OF (\d+) ;', 'the page texts of (17)(a)')
    ds = one('b859_drafts_descs.txt', r'\(17\)\(a\) THE DESCRIPTIONS IN THE DRAFTS: SET (\d+) ; NOT AS WANTED (\d+) ;', 'the drafts of (17)(a)')
    fn = one('b859_drafts_find.txt', r'THE NEW DRAFTS FOUND: (\d+) OF (\d+) ;', 'the new drafts found, (17)(b)')
    fi = [one('b859_drafts_fill%s.txt' % k, r'\(17\)\(b\) \d\d THE NEW DRAFT FILLED: FILES LEFT FROM THE EARLIER VERSION (\d+) ; SENT (\d+) ; FIELDS CLEARED (\d+) ; READ BACK (SAME|DIFFERS)', 'the fill of %s, (17)(b)' % k) for k in ('05', '11', '13', '19')]
    rl = one('b859_drafts_rels.txt', r'\(17\)\(c\) THE RELATIONS SET AGAIN: (\d+) ; NOT SET (\d+) ; A RELATION TO A REPLACED DRAFT STILL STANDING (\d+) ;', 'the relations of (17)(c)')
    rk = one('b859_drafts_rels.txt', r'SIDE-kernel_v1\.13 (\d+),', 'the relations to SIDE-kernel, (17)(c)')
    dl = one('b859_drafts_delete.txt', r'\(17\)\(c\) THE REPLACED DRAFTS: DELETED (\d+) OF (\d+) ;', 'the deletes of (17)(c)')
    st = one('b859_second_tag.txt', r'\(17\)\(d\) THE SECOND TAG: THE ASK PUT ONCE ; THE ANSWER (\w+) ; RECORD 14 (CARRIED|MADE)', 'the second tag of (17)(d)')
    dr = one('b859_drafts.txt', r'\(17\)\(e\): RECORDS (\d+) ; DRAFTS READ (\d+), NOT READ (\d+) ; READ BACK SAME (\d+), DIFFERS (\d+) ; A DESCRIPTION WITH A TOOL`S WORD (\d+) ;', 'the read back of (17)(e)')
    if not all([pt, ds, fn, rl, rk, dl, st, dr] + fi):
        return []
    F = (" THE SEAT'S FIGURES FROM THE BANKS: the description set word for word in %s of %s page texts, the file's titles matched %s of %s "
         "(relay `data/b859_descs.txt`), and in %s drafts, read SAME (relay `data/b859_drafts_descs.txt`); the four new drafts found %s of %s at the "
         "author's press of New version, each cleared, filled from its folder and read %s (relay `data/b859_drafts_find.txt`, `data/b859_drafts_fill05.txt`, "
         "`_fill11.txt`, `_fill13.txt`, `_fill19.txt`); %s relations set again, %s of them to SIDE-kernel's record, %s to a replaced draft left (relay "
         "`data/b859_drafts_rels.txt`); the replaced drafts deleted %s of %s (relay `data/b859_drafts_delete.txt`); the second tag of SIDE-lv-conservation "
         "%s on the author's answer, %s (relay `data/b859_second_tag.txt`); of %s drafts read back SAME %s and DIFFERS %s, a description with a "
         "tool's word %s, each a draft not published (relay `data/b859_drafts.txt`). %s" % (
             pt[1], pt[0], pt[3], pt[4], ds[0], fn[0], fn[1], '/'.join(sorted(set(x[3] for x in fi))), rl[0], rk, rl[2], dl[0], dl[1],
             st[1], st[0].lower(), dr[0], dr[3], dr[4], dr[5], CLAUSE))
    return [('L1', 10, TX[9].rstrip() + ' ' + F + ' (relay `data/b859_texts.txt` :10)')]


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
         'OPEN_TRAILS.md ends at :%d with b858`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R469)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R469)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b858`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count(CLAUSE) == 1, 'one paragraph, [L1], the clause of (9) once')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    case(not re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', add), 'no identifier of a person`s form in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b859 -- (R469)(9): THIS ACT`S LEDGER LINES FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b859 -- (R469)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b859_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] b859`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b859_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b859_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b859', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
