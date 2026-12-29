"""tools/b864_ledgerlines.py -- b864, (R474)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b864's own: carried from tools/b863_ledgerlines.py by the standing carry (data/b864_carry_ledgerlines.txt) and set at component 3
((R474)(2)(hq)) to this act: (R474)(9) gives [L1] of block [L] to OPEN_TRAILS, one line, and no dated note. Its form is kept -- the line
of block [L] with the seat's figures read from this act's banks by needles each found once, the file read at the papers' HEAD, the
controls with a planted negative, one append, the read back and its bank -- and its composer set to this act's banks: what stands
(data/b864_stands.txt), the names (data/b864_names.txt), the read back (data/b864_readback.txt) and the whole (data/b864_readmes.txt),
each by its foot.

  own  (R474)(9): [L1] of data/b864_texts.txt (:10) with its figures; banks data/b864_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b864_ledgerlines.py own dry|write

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
import b864_worklist as K   # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21070   # ### b864 component 3: OPEN_TRAILS ends with b863's [L1] at :21070 (read at component 3)
OT_LAST = "[L1] THE OPENING OF EACH KERNEL'S README AND THE LICENCE FILES"   # ### b863's [L1]
TEXTS_SHA = 'a3e1d5dd'
L1_HEAD = "[L1] THE OPENING OF SIDE-cosmo's README PLACED AND THE ACT ROOT OF b863"
CLAUSE = 'Entered under `(R474)`(9).'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def own(case):
    """b864's [L1]: the texts' line :10 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b864_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b864`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[8].startswith('---- [L]') and TX[9].startswith(L1_HEAD) and TX[10].startswith('---- end [L]'),
         'b864`s block [L] at :9 to :11, [L1] at :10')

    def one(bank, rx, what):
        t = rd(bank) or ''
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: its needle in %s found once (%d)' % (what, bank, len(m)))
        return m[0] if len(m) == 1 else None

    st = one('b864_stands.txt', r'WHAT STANDS: PUBLIC (\d+) OF (\d+) ; THE TAG TO BE CUT FREE (\d+) OF \d+ ; AT THE WRITTEN TAG \d+, AHEAD \d+ ; NOT PLACED, HEAD AHEAD (\d+) ;', 'what stands, (17)(a)')
    nm = one('b864_names.txt', r'THE NAMES: CITES (\d+) ; AT ITS LINE (\d+) ; AT ANOTHER LINE (\d+) ; NOT FOUND (\d+) ; THE CONTROLS AS WANTED (\d+) OF (\d+)\.', 'the names, (17)(b)')
    rb = one('b864_readback.txt', r'THE READ BACK: KERNELS PLACED (\d+) ; README SAME (\d+) OF \d+ ; LICENSE ANSWERS (\d+) OF \d+ ; THE NEW TAG LISTED AT ITS COMMIT (\d+) OF \d+ ; THE WRITTEN TAG UNMOVED (\d+) OF \d+\.', 'the read back, (17)(d)')
    jn = one('b864_readmes.txt', r'THE OPENINGS AND THE LICENCE FILES: PLACED (\d+) OF (\d+) ; NOT PLACED (\d+)\.', 'the whole, (17)(d)')
    lv = one('b864_level.txt', r'THE CLONES: LEVEL ALREADY (\d+) ; MOVED FORWARD (\d+) \(BY ONE COMMIT (\d+)\) ; NOT LEVELLED (\d+) ;', 'the clones, (17)(e)')
    rt = one('act_roots.txt', r'(?m)^b863 ([0-9a-f]{64}) (56e30717[0-9a-f]{56})$', 'the root b863 carries, (17)(f)')
    if not all([st, nm, rb, jn, lv, rt]):
        return []
    F1 = (" THE SEAT'S FIGURES FROM THE BANKS: SIDE-cosmo public %s of %s, its default branch ahead of v0.3.1 by AGENTS.md and README.md alone, "
          "the tag v0.3.2 free %s; placed %s of %s, one commit of README.md pushed with no force and v0.3.2 cut at it and pushed, LICENSE standing, "
          "no tag that stood moved; not placed %s (relay `data/b864_stands.txt`, `data/b864_readmes.txt`). The name cited %s, at its line %s, "
          "at another line %s, not found %s (relay `data/b864_names.txt`). Read back as a visitor reads it: README same %s, the new tag listed at "
          "its commit %s, the written tag unmoved %s (relay `data/b864_readback.txt`). The clones of the eighteen: level already %s, moved forward "
          "%s, by one commit %s, not levelled %s (relay `data/b864_level.txt`). The act root of b863 made, %s, after b861's %s "
          "(relay `data/act_roots.txt`). %s" % (
              st[0], st[1], st[2], jn[0], jn[1], jn[2], nm[0], nm[1], nm[2], nm[3], rb[1], rb[3], rb[4],
              lv[0], lv[1], lv[2], lv[3], rt[0][:8], rt[1][:8], CLAUSE))
    return [('L1', 10, TX[9].rstrip() + ' ' + F1 + ' (relay `data/b864_texts.txt` :10)')]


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
         'OPEN_TRAILS.md ends at :%d with b863`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R474)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R474)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b863`s [L1] fails' % (OT_END - 2))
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
    print('b864 -- (R474)(9): THIS ACT`S LEDGER LINES FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b864 -- (R474)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b864_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### one line, [L1] of block [L] ((R474)(9)); REGISTRY.md, ERRATA.md and FINDINGS.md not written.', '']
    bank += ["  [%s] b864`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b864_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b864_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b864', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq, l2_place=None), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
