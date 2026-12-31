"""tools/b870_ledgerlines.py -- b870, (R480)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md, AND THE FEET OF ITS BANKS.

b870's own: carried from tools/b867_ledgerlines.py by the standing carry (data/b870_carry_ledgerlines.txt) and WRITTEN WHOLE at step zero
((R480)(2)(io): "THE PAGE OF THE CLOSE TOOL AND THE FEET OF THE LEDGER-LINES TOOL ARE SET FROM THIS RULING'S OWN LINES, WRITTEN WHOLE, and no
line of b867's parts or of b869's is left standing in them"). Its form is b867's -- the line of block [L] with the seat's dispositions read
from this act's banks by needles each found once, the file read at the papers' HEAD, the controls with a planted negative, one append, the
read back and its bank -- and every foot and needle is this act's: (4)(f) the rows of Watkins's Table 4, (4)(g) the control of the
polynomials (part 3's own foot, tools/b870_polynomials.py :129) and its search, (4) the edition, (5)(a) to (e), (7) the search, (6) the gate
and the entry, (9) the dated line of ERRATA, the registry block and the row of BIBLIOGRAPHY, (17) the table and its reader.

THE FEET THE SEAT'S OWN BANKS WRITE ARE FIXED HERE (FOOT_WATKINS, FOOT_SENT, FOOT_GATE, FOOT_SEARCH7, FOOT_BIB, FOOT_TABLE), and the scratch
that writes each bank imports its form, so that the form the needle reads is the form the bank holds; the needles of the banks a carried
tool writes (RX_EDITIONS, RX_WRITTEN, RX_REPIN, RX_BUILDER, RX_SCAN, RX_GLOSS, RX_SAFE, RX_SAFE_IN, RX_ERRATA, RX_REGISTRY, RX_TABLE_ROWS,
RX_POLY, RX_PSEARCH) are read from that tool's own format line, each named beside it. The control `own dry` composes each foot from its form
with planted figures and reads it back by its needle once, with a planted negative beside, before any bank stands ((R480)(2)(io): "a needle
is run against its bank and its yield printed before it is committed").

  own  (R480)(9): [L1] of data/b870_texts.txt (:11) with the seat's dispositions; banks data/b870_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b870_ledgerlines.py own dry|write

No identifier or host form in what it appends; no value of a function and no zero ((15)); no git write; nothing fetched. REGISTRY.md is
not written.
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

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21082   # ### b870 step zero: OPEN_TRAILS ends with b869's [L1] at :21082 (read at the papers' HEAD aa690bff)
OT_LAST = "[L1] WHICH MEMBERS OF THE FAMILY OF REAL COMBINATIONS OF THE ZETA FUNCTIONS OF THE IDEAL CLASSES"   # ### b869's [L1]
TEXTS_SHA = '3e90e84f'   # ### b870's texts (data/b870_texts.txt, 34858 bytes)
L1_HEAD = "[L1] THE CONTROL AT DISCRIMINANT −23 TAKES ITS ONE EDITION"
CLAUSE = 'Entered under `(R480)`(9).'

# ### THE FEET OF THE SEAT'S OWN BANKS, each written by the scratch that writes the bank, from this form by import
FOOT_WATKINS = "### ### **(4)(f) WATKINS`S TABLE 4 AT ITS TEXT: ROWS READ {n} ; AS WANTED {ok} ; OTHERWISE {bad} ; {verdict}.**"
RX_WATKINS = r'### ### \*\*\(4\)\(f\) WATKINS`S TABLE 4 AT ITS TEXT: ROWS READ (\d+) ; AS WANTED (\d+) ; OTHERWISE (\d+) ; (AS WANTED|NOT AS WANTED)\.\*\*'
FOOT_SENT = ("### ### **(5)(d): KEYS OF GROUP G IN THE ONE EDITION {n} ; SAME {same} ; DIFFERS {differs} ; NOT READ {nr} ; THE VERSION KEY {v} ; "
             "THE CONTROL OF (4)(g) {poly} ; {item}.**")
RX_SENT = (r'### ### \*\*\(5\)\(d\): KEYS OF GROUP G IN THE ONE EDITION (\d+) ; SAME (\d+) ; DIFFERS (\d+) ; NOT READ (\d+) ; THE VERSION KEY ([A-Z ]+) ; '
           r'THE CONTROL OF \(4\)\(g\) ([^;*]+) ; ([^*]+)\.\*\*')
FOOT_GATE = "### ### **THE SEAT`S READ OF THE GATE OF {title}: ITEMS {items} ; BESIDE THE ITEMS {beside} ; {entry}.**"
RX_GATE = r'### ### \*\*THE SEAT`S READ OF THE GATE OF .+?: ITEMS (\d+) ; BESIDE THE ITEMS (\d+) ; ([^*]+)\.\*\*'
FOOT_SEARCH7 = "### ### **(7): PAPERS {papers} ; LINES PRINTED {lines} ({per}) ; ITEMS {items} ; BESIDE THE ITEMS {beside} ; {count}.**"
RX_SEARCH7 = r'### ### \*\*\(7\): PAPERS (\d+) ; LINES PRINTED (\d+) \(([^)]*)\) ; ITEMS (\d+) ; BESIDE THE ITEMS (\d+) ; ([^*]+)\.\*\*'
FOOT_BIB = "### ### **(9) THE ROW OF BIBLIOGRAPHY.md FOR WATKINS: {what} ; BIBLIOGRAPHY.md :{line} ; READ BACK {rb}.**"
RX_BIB = r'### ### \*\*\(9\) THE ROW OF BIBLIOGRAPHY\.md FOR WATKINS: ([^;*]+) ; BIBLIOGRAPHY\.md :(\d+) ; READ BACK (EQUAL|DIFFERS)\.\*\*'
# ### the table reader's foot (tools/b870_table.py writes it by import), naming the table it is set beside ((R480)(17): b867's)
FOOT_TABLE = "### ### **THE TABLE READER: ROWS {rows} ; BESIDE {beside} {verdict}.**"
RX_TABLE = r'### ### \*\*THE TABLE READER: ROWS (\d+) ; BESIDE (data/b\d{3}_deposited_beside_inside\.txt) (EQUAL|DIFFERS[^*]*)\.\*\*'

# ### THE NEEDLES OF THE BANKS THE CARRIED TOOLS WRITE, each from that tool's own format line
RX_POLY = r'### ### \*\*THE POLYNOMIALS AND THE LEAST INDEX: LINES (\d+) ; SAME (\d+) ; DIFFERS (\d+) ; (AS WANTED|NOT AS WANTED)\.\*\*'   # ### tools/b870_polynomials.py :129
RX_PSEARCH = r'### ### \*\*THE SEARCH OF PART 3: (AS WANTED, NO HIT IN PART 3 OR IN THE ROUTINE IT IMPORTS|NOT AS WANTED)\.\*\*'   # ### scratch search869p.py
RX_EDITIONS = (r'KEYS (\d+) IN (\d+) PAPERS \(GROUP G (\d+) ; VERSION (\d+)\) ; APPLIED (\d+) ; RETURNED UNDER \(4\)\(b\) (\d+) ; RETURNED UNDER \(4\)\(d\) (\d+) ; '
               r'EDITIONS EQUAL TO PART 2 (\d+)')   # ### tools/b870_keys.py, its foot
RX_WRITTEN = r'EDITIONS WRITTEN (\d+) OF (\d+), EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL (\d+) ; SOURCES UNCHANGED (\d+)'   # ### tools/b870_keys.py write
RX_REPIN = r'ROWS (\d+) ; DISPOSITIONS (\d+): SAME (\d+), MOVED (\d+), STATEMENT DIFFERS (\d+), GONE (\d+), UNREAD (\d+)'   # ### tools/b870_repin.py, its foot
RX_BUILDER = r'THE POSITIVE CONTROL (AS WANTED|NOT AS WANTED) ; THE FIRING CONTROL (AS WANTED|NOT AS WANTED) ; THE ONE EDITION REFUSED (\d+)'   # ### tools/b870_builder.py
RX_SCAN = r'TABLE D HITS (\d+) ; TABLE E STRINGS (\d+) ; THE EXPECTATION OF \(5\)\(c\)[^*]*?(HOLDS|DOES NOT HOLD)'   # ### tools/b870_plan.py scan, its last foot
RX_GLOSS = r'\(5\)\(e\): PAPERS (\d+) ; EDITIONS (\d+) ; STANDING (\d+) ; TWICE (\d+) ; THE KEYS IN A GLOSSARY (\d+) ; [^;]+ ; CONTROLS (\d+) OF (\d+) AS WANTED'   # ### tools/b870_glossary.py
RX_SAFE = r'### THE COMMIT: ([0-9a-f]{8}) on push-b870-safe, its parent ([0-9a-f]{8})'   # ### tools/b870_safe.py
RX_SAFE_IN = r'(\d+) PAPERS INSIDE, THE REPOSITORY (PRIVATE|PUBLIC)'   # ### tools/b870_safe.py, its foot
RX_ERRATA = r'DATED LINES (\d+) ; ENTRIES FILED (\d+) ; ERRATA\.md :(\d+) TO :\d+ ; READ BACK (EQUAL|DIFFERS) ; CONTROLS (\d+) OF (\d+)'   # ### tools/b870_errata.py write
RX_REGISTRY = r'LEDGERS: REGISTRY BLOCKS (\d+), [^;]+ ; ERRATA NONE ; REGISTRY A PREFIX ; CONTROLS (\d+) OF (\d+) AS WANTED ; WRITTEN'   # ### tools/b870_registry.py write
RX_TABLE_ROWS = r'### ### \*\*THE TABLE: ROWS (\d+) ; AS DEPOSITED (\d+) ; AHEAD (\d+) ; NOT READ (\d+) ; NOTHING SENT TO ZENODO\.\*\*'   # ### tools/b870_table.py :176


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    import b870_worklist as K
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def planted(case):
    """the positive control: each foot composed from its form, or from the writing tool's own format, with planted figures, read back by
    its needle once with those figures; beside each, a negative, the foot with one word changed, read by no needle"""
    rows = (
        ('Watkins', FOOT_WATKINS.format(n=6, ok=6, bad=0, verdict='AS WANTED'), RX_WATKINS, 3, 'AS WANTED', ('TABLE 4 AT', 'TABLE 5 AT')),
        ('sentences', FOOT_SENT.format(n=9, same=8, differs=0, nr=1, v='SAME', poly='57 SAME', item='NO ITEM'), RX_SENT, 3, '1', ('GROUP G', 'GROUP F')),
        ('gate', FOOT_GATE.format(title='The Control at Discriminant −23: a planted title', items=0, beside=2, entry='THE EDITION ENTERS BY (6)(d)'), RX_GATE, 1, '2', ('BESIDE THE', 'NEAR THE')),
        ('search', FOOT_SEARCH7.format(papers=20, lines=12, per='THE CONTROL 9, EACH OTHER PAPER 0', items=0, beside=12, count='THE NAVIGATOR`S COUNT EQUAL'), RX_SEARCH7, 3, '0', ('LINES PRINTED', 'LINES SEEN')),
        ('bibliography', FOOT_BIB.format(what='APPENDED AT THE END OF ITS CELL ON WHAT IS READ', line=77, rb='EQUAL'), RX_BIB, 1, '77', ('FOR WATKINS', 'FOR ANOTHER')),
        ('table reader', FOOT_TABLE.format(rows=39, beside='data/b867_deposited_beside_inside.txt', verdict='DIFFERS AT ROWS 36'), RX_TABLE, 1, 'data/b867_deposited_beside_inside.txt', ('TABLE READER', 'TABLE READ')),
        ('polynomials', '### ### **THE POLYNOMIALS AND THE LEAST INDEX: LINES %d ; SAME %d ; DIFFERS %d ; %s.**' % (57, 57, 0, 'AS WANTED'), RX_POLY, 1, '57', ('LEAST INDEX', 'LEAST FIELD')),
        ('the table', '### ### **THE TABLE: ROWS %d ; AS DEPOSITED %d ; AHEAD %d ; NOT READ %d ; NOTHING SENT TO ZENODO.**' % (39, 17, 22, 0), RX_TABLE_ROWS, 2, '22', ('AS DEPOSITED', 'AS SENT')),
        ('editions', '### ### **KEYS %d IN %d PAPERS (GROUP G %d ; VERSION %d) ; APPLIED %d ; RETURNED UNDER (4)(b) %d ; RETURNED UNDER (4)(d) %d ; EDITIONS EQUAL TO PART 2 %d, ' % (10, 1, 9, 1, 10, 0, 0, 1), RX_EDITIONS, 4, '10', ('GROUP G', 'GROUP F')),
        ('errata', '### ### **DATED LINES 1 ; ENTRIES FILED 0 ; ERRATA.md :2572 TO :2572 ; READ BACK EQUAL ; CONTROLS 29 OF 29 AS WANTED.**', RX_ERRATA, 2, '2572', ('ENTRIES FILED', 'ENTRIES MADE')),
    )
    for name, foot, rx, k, want, (a, b) in rows:
        m = re.findall(rx, 'x\n' + foot + '\n')
        got = (m[0] if isinstance(m[0], str) else m[0][k]) if len(m) == 1 else None
        case(got == want, 'PLANTED: the %s foot read once by its needle, field %d %r (%d)' % (name, k, got, len(m)))
        case(a in foot and not re.findall(rx, foot.replace(a, b)), 'PLANTED (negative): the %s foot with %r for %r read by no needle' % (name, b, a))


def one(case, bank, rx, what):
    t = rd(bank)
    m = re.findall(rx, t) if t is not None else []
    case(len(m) == 1, '%s: its needle in %s found once (%s)' % (what, bank, len(m) if t is not None else 'NOT YET WRITTEN'))
    return m[0] if len(m) == 1 else None


def own(case):
    """b870's [L1]: the texts' line :11 as the navigator wrote it, cut from the bank, with the seat's dispositions from this act's banks
    ((R480)(9): "its figures and dispositions set by the seat from the banks"), each figure by a needle found once. Where a part of (4)(f)
    or (4)(g) is not as wanted, or the edition is not written or not entered, the dispositions say so with the cause ([L1]'s own last
    sentence: "An edition, a row or an entry the closing prints as NOT WRITTEN, NOT ENTERED or carried is named there with its cause")."""
    TXB = rd('b870_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b870`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[9].startswith('---- [L]') and TX[10].startswith(L1_HEAD) and TX[11].startswith('---- end [L]'),
         'b870`s block [L] at :10 to :12, [L1] at :11')
    wk = one(case, 'b870_watkins_rows.txt', RX_WATKINS, 'the rows of Watkins`s table, (4)(f)')
    po = one(case, 'b870_polynomials.txt', RX_POLY, 'the control of the polynomials, (4)(g)')
    ed = one(case, 'b870_editions.txt', RX_WRITTEN, 'the edition, (4)')
    se = one(case, 'b870_sentences.txt', RX_SENT, 'the sentences, (5)(d)')
    sr = one(case, 'b870_search.txt', RX_SEARCH7, 'the search, (7)')
    ga = one(case, 'b870_gate_read_EPS.txt', RX_GATE, 'the gate read, (6)')
    sa = one(case, 'b870_safe.txt', RX_SAFE, 'the entry, (6)(d)')
    er = one(case, 'b870_errata.txt', RX_ERRATA, 'the ERRATA line, (9)')
    bi = one(case, 'b870_bibliography.txt', RX_BIB, 'the row of BIBLIOGRAPHY, (9)')
    tb = one(case, 'b870_deposited_beside_inside.txt', RX_TABLE_ROWS, 'the table, (17)')
    if not (wk and po and tb):
        return []
    if wk[3] != 'AS WANTED' or po[3] != 'AS WANTED' or po[2] != '0':
        cause = ('a row of Watkins`s table read otherwise (%s of %s as wanted)' % (wk[1], wk[0])) if wk[3] != 'AS WANTED' else (
            'the control of the polynomials printed DIFFERS %s' % po[2])
        F1 = (" THE SEAT'S DISPOSITIONS FROM THE BANKS: NO KEY APPLIED, THE PAPER CARRIED: %s (relay `data/b870_watkins_rows.txt`, "
              "`data/b870_polynomials.txt`); The Control at Discriminant −23 stands at v1.31, carried by one line of the closing ((4)(f), (4)(g)); "
              "the table of (17) rows %s, AS DEPOSITED %s, AHEAD %s. %s" % (cause, tb[0], tb[1], tb[2], CLAUSE))
        return [('L1', 11, TX[10].rstrip() + F1 + ' (relay `data/b870_texts.txt` :11)')]
    if not all((ed, se, sr, ga, er, bi)):
        return []
    ent = ('entered in the gated repository at %s in the place of v1.31 (`data/b870_safe.txt`)' % sa[0]) if sa else 'NOT ENTERED, the closing naming the cause'
    F1 = (" THE SEAT'S DISPOSITIONS FROM THE BANKS: the rows of Watkins's Table 4 read at their text, %s of %s as wanted (relay "
          "`data/b870_watkins_rows.txt`); the control of the polynomials, lines %s, SAME %s, DIFFERS %s (`data/b870_polynomials.txt`); the "
          "edition v1.32 written by the 10 keys at part 2's digest, %s of %s, read back EQUAL %s (`data/b870_editions.txt`); its sentences "
          "of group G SAME %s of %s, DIFFERS %s, NOT READ %s (`data/b870_sentences.txt`); its gate items %s (`data/b870_gate_read_EPS.txt`), "
          "%s; its dated line at ERRATA.md :%s; the row of BIBLIOGRAPHY for Watkins at :%s; the search of (7) items %s; the table of (17) "
          "rows %s, AS DEPOSITED %s, AHEAD %s. %s" % (
              wk[1], wk[0], po[0], po[1], po[2], ed[0], ed[1], ed[2], se[1], se[0], se[2], se[3], ga[0], ent, er[2], bi[1], sr[3],
              tb[0], tb[1], tb[2], CLAUSE))
    return [('L1', 11, TX[10].rstrip() + F1 + ' (relay `data/b870_texts.txt` :11)')]


def run_own(how):
    import b870_worklist as K
    import hostmask as HM
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    planted(case)
    paras = own(case)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    OL = ot.decode('utf-8').split(NL)
    case(ot.count(b'\n') == OT_END and OL[OT_END - 1].startswith(OT_LAST),
         'OPEN_TRAILS.md ends at :%d with b869`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R480)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R480)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b869`s [L1] fails' % (OT_END - 2))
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
    print('b870 -- (R480)(9): THIS ACT`S LEDGER LINE FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    rows = [dict(key='L1', texts_line=11, ot_line=n1, sha=sha(paras[0][2])[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b870 -- (R480)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b870_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### one line, [L1] of block [L] ((R480)(9)); REGISTRY.md, ERRATA.md and FINDINGS.md not written.', '']
    bank += ["  [%s] b870`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b870_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b870_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b870', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq, l2_place=None), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
