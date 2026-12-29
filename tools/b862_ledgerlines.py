"""tools/b862_ledgerlines.py -- b862, (R472)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b862's own: carried from tools/b861_ledgerlines.py by the standing carry (data/b862_carry_ledgerlines.txt) and set at component 3
((R472)(2)(hq)) to this act: (R472)(9) gives [L1] of block [L] to OPEN_TRAILS, one line, and no dated note. Its form is kept -- the line
of block [L] with the seat's figures read from this act's banks by needles each found once, the file read at the papers' HEAD, the
controls with a planted negative, one append, the read back and its bank -- and its composer set to this act's banks: what stands
(data/b862_stands.txt), the names (data/b862_names.txt), the read back (data/b862_readback.txt) and the whole (data/b862_readmes.txt),
each by its foot.

  own  (R472)(9): [L1] of data/b862_texts.txt (:10) with its figures; banks data/b862_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b862_ledgerlines.py own dry|write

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
import b862_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21068   # ### b862 component 3: OPEN_TRAILS ends with b861's [L1] at :21068 (read at component 3)
OT_LAST = "[L1] THE ACCOUNT'S PUBLIC FRONT PAGE AND THE ABOUT LINES OF THE DEPOSIT'S PUBLIC REPOSITORIES"   # ### b861's [L1]
TEXTS_SHA = '1f8e2835'
L1_HEAD = "[L1] THE OPENING OF EACH KERNEL'S README AND THE LICENCE FILES"
CLAUSE = 'Entered under `(R472)`(9).'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b862's [L1]: the texts' line :10 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b862_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b862`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[8].startswith('---- [L]') and TX[9].startswith(L1_HEAD) and TX[10].startswith('---- end [L]'),
         'b862`s block [L] at :9 to :11, [L1] at :10')

    def one(bank, rx, what):
        t = rd(bank) or ''
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: its needle in %s found once (%d)' % (what, bank, len(m)))
        return m[0] if len(m) == 1 else None

    st = one('b862_stands.txt', r'WHAT STANDS: PUBLIC (\d+) OF (\d+) ; THE TAG TO BE CUT FREE (\d+) OF \d+ ; AT THE WRITTEN TAG \d+, AHEAD \d+ ; NOT PLACED, HEAD AHEAD (\d+) ;', 'what stands, (17)(a)')
    nm = one('b862_names.txt', r'THE NAMES: CITES (\d+) ; AT ITS LINE (\d+) ; AT ANOTHER LINE (\d+) ; NOT FOUND (\d+) ; THE CONTROLS AS WANTED (\d+) OF (\d+)\.', 'the names, (17)(b)')
    rb = one('b862_readback.txt', r'THE READ BACK: KERNELS PLACED (\d+) ; README SAME (\d+) OF \d+ ; LICENSE ANSWERS (\d+) OF \d+ ; THE NEW TAG LISTED AT ITS COMMIT (\d+) OF \d+ ; THE WRITTEN TAG UNMOVED (\d+) OF \d+\.', 'the read back, (17)(d)')
    jn = one('b862_readmes.txt', r'THE OPENINGS AND THE LICENCE FILES: PLACED (\d+) OF (\d+) ; NOT PLACED (\d+)\.', 'the whole, (17)(d)')
    if not all([st, nm, rb, jn]):
        return []
    F1 = (" THE SEAT'S FIGURES FROM THE BANKS: kernels public %s of %s, the tag to be cut free %s; placed %s of %s, each one commit of README.md "
          "with LICENSE where it was added or set, pushed with no force, its next tag cut at it and pushed, no tag that stood moved; not placed %s, SIDE-cosmo, "
          "its default branch ahead of its written tag by a path other than a README, a licence file or a file of notes (relay `data/b862_stands.txt`, "
          "`data/b862_readmes.txt`). Names cited %s, at their line %s, at another line %s, not found %s, the controls as wanted %s of %s "
          "(relay `data/b862_names.txt`). Read back as a visitor reads it: README same %s, LICENSE answering %s, the new tag listed at its commit %s, "
          "the written tag unmoved %s (relay `data/b862_readback.txt`). %s" % (
              st[0], st[1], st[2], jn[0], jn[1], jn[2], nm[0], nm[1], nm[2], nm[3], nm[4], nm[5], rb[1], rb[2], rb[3], rb[4], CLAUSE))
    return [('L1', 10, TX[9].rstrip() + ' ' + F1 + ' (relay `data/b862_texts.txt` :10)')]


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
         'OPEN_TRAILS.md ends at :%d with b861`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R472)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R472)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b861`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count(CLAUSE) == 1,
             'one paragraph, [L1], the clause of (9) once in it')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    case(not re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', add), 'no identifier of a person`s form in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b862 -- (R472)(9): THIS ACT`S LEDGER LINES FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b862 -- (R472)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b862_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### one line, [L1] of block [L] ((R472)(9)); REGISTRY.md, ERRATA.md and FINDINGS.md not written.', '']
    bank += ["  [%s] b862`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b862_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b862_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b862', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq, l2_place=None), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
