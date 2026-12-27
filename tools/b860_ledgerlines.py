"""tools/b860_ledgerlines.py -- b860, (R470)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b860's own: carried from tools/b859_ledgerlines.py by the standing carry (data/b860_carry_ledgerlines.txt) and set at component 4
((R470)(2)(hk)) to this act: b859's composer read its folders, its drafts and its monograph's relations, and wrote one line; (R470)(9)
gives one line, [L1] of block [L]. Its form is kept -- the line of block [L] with the seat's figures read from this act's banks by needles
each found once, the file read at the papers' HEAD, the controls with a planted negative, one append, the read back and its bank -- and its
composer set to this act's banks: record 13 as published (data/b860_record13.txt), the new draft's find and fill (data/b860_drafts_find.txt,
data/b860_drafts_fill14.txt), the relations (data/b860_drafts_rels.txt), the delete (data/b860_drafts_delete3.txt) and the read back of (17)(c)
(data/b860_drafts.txt), each by its foot.

  own  (R470)(9): [L1] of data/b860_texts.txt (:8) with its figures; banks data/b860_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b860_ledgerlines.py own dry|write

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
import b860_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21060   # ### b860 component 4: OPEN_TRAILS ends with b859's [L1] at :21060, entered by b859's close (read at step zero, scratch sz859.py)
OT_LAST = "[L1] THE SHORT ACT AFTER b857, BEFORE THE AUTHOR PUBLISHES: TWO MENDS OF THE DRAFTS AT ZENODO"   # ### b859's [L1], as OPEN_TRAILS holds it
TEXTS_SHA = '94ffcbdc'
L1_HEAD = "[L1] THE SHORT ACT AFTER b859: RECORD 14, SIDE-lv-conservation AT v0.19.0, A DRAFT OF A NEW VERSION OF ITS RECORD"
CLAUSE = 'Entered under `(R470)`(9).'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b860's [L1]: the texts' line :10 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b860_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b860`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[6].startswith('---- [L]') and TX[7].startswith(L1_HEAD) and TX[8].startswith('---- end [L]'),
         'b860`s block [L] at :7 to :9, its one line [L1] at :8')

    def one(bank, rx, what):
        t = rd(bank) or ''
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: its needle in %s found once (%d)' % (what, bank, len(m)))
        return m[0] if len(m) == 1 else None

    # ### b860 component 4: the composer set to this act's banks, each by its foot as this act's tools wrote it, each needle's yield printed
    r13 = one('b860_record13.txt', r'\(17\)\(a\) RECORD 13: (PUBLIC|NOT READ)\S* AND (SAME|DIFFERS) ; DIFFERS (\d+) ;', 'record 13 as published, (17)(a)')
    fn = one('b860_drafts_find.txt', r'THE NEW DRAFTS FOUND: (\d+) OF (\d+) ;', 'the new draft found, (17)(b)')
    fi = one('b860_drafts_fill14.txt', r'\(17\)\(b\) 14 THE NEW DRAFT FILLED: FILES LEFT FROM THE EARLIER VERSION (\d+) ; SENT (\d+) ; FIELDS CLEARED (\d+) ; READ BACK (SAME|DIFFERS)', 'the fill of 14, (17)(b)')
    rl = one('b860_drafts_rels.txt', r'THE RELATIONS SET AGAIN: (\d+) ; NOT SET (\d+) ; A RELATION TO A REPLACED DRAFT STILL STANDING (\d+) ;', 'the relations, (17)(b)')
    rr = re.findall(r'(?m)^  (\d\d) -- SIDE-lv-conservation_v0\.19\.0, ', rd('b860_drafts_rels.txt') or '')
    case(len(rr) >= 1, 'the records whose relations were set again, in b860_drafts_rels.txt: %s' % ', '.join(rr))
    dl = one('b860_drafts_delete3.txt', r'\(17\)\(b\) THE REPLACED DRAFT: DELETED (\d+) OF (\d+) ;', 'the delete, (17)(b)')
    dr = one('b860_drafts.txt', r'\(17\)\(c\): RECORDS (\d+) ; DRAFTS READ (\d+), NOT READ (\d+) ; READ BACK SAME (\d+), DIFFERS (\d+) ; A DESCRIPTION WITH A TOOL`S WORD (\d+) ;.*?RECORD 13 READ AS PUBLISHED: SAME (\d+), DIFFERS (\d+) ;', 'the read back, (17)(c)')
    if not all([r13, fn, fi, rl, rr, dl, dr]):
        return []
    F = (" THE SEAT'S FIGURES FROM THE BANKS: record 13 read at the site %s and %s beside its folder (relay `data/b860_record13.txt`); record 14's new "
         "draft found %s of %s at the author's press of New version, cleared of the files it brought (%s left), its archive sent (%s), fields cleared %s, "
         "read back %s (relay `data/b860_drafts_find.txt`, `data/b860_drafts_fill14.txt`); %s relations set again, in records %s, %s to the replaced "
         "draft left (relay `data/b860_drafts_rels.txt`); the replaced draft deleted %s of %s (relay `data/b860_drafts_delete3.txt`); of %s drafts read back SAME %s "
         "and DIFFERS %s, a description with a tool's word %s, each a draft not published, and record 13 read as published SAME %s (relay "
         "`data/b860_drafts.txt`). %s" % (
             r13[0].lower(), r13[1], fn[0], fn[1], fi[0], fi[1], fi[2], fi[3], rl[0], ' and '.join(rr), rl[2], dl[0], dl[1],
             dr[1], dr[3], dr[4], dr[5], dr[6], CLAUSE))
    return [('L1', 8, TX[7].rstrip() + ' ' + F + ' (relay `data/b860_texts.txt` :8)')]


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
         'OPEN_TRAILS.md ends at :%d with b859`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R470)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R470)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b859`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count(CLAUSE) == 1, 'one paragraph, [L1], the clause of (9) once')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    case(not re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', add), 'no identifier of a person`s form in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b860 -- (R470)(9): THIS ACT`S LEDGER LINES FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    rows = [dict(key='L1', texts_line=8, ot_line=n1, sha=sha(paras[0][2])[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b860 -- (R470)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b860_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ["  [%s] b860`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b860_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b860_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b860', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
