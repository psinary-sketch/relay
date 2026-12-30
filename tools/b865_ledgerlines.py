"""tools/b865_ledgerlines.py -- b865, (R475)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b865's own: carried from tools/b864_ledgerlines.py by the standing carry (data/b865_carry_ledgerlines.txt) and set at step zero
((R475)(2)(ic)) to this act: (R475)(9) gives [L1] of block [L] to OPEN_TRAILS, one line, and no dated note. Its form is kept -- the line
of block [L] with the seat's figures read from this act's banks by needles each found once, the file read at the papers' HEAD, the
controls with a planted negative, one append, the read back and its bank -- and its composer set to this act's banks: the field's end
(data/b865_field.txt), the far end (data/b865_far.txt) and the score (data/b865_scores.txt), each by its foot.

THE FOOTS ARE FIXED HERE (FOOT_FIELD, FOOT_FAR, FOOT_SCORE), and tools/b865_ends.py writes each bank's foot from them by import, so that
the form the needle reads is the form the tool writes ((R475)(2)(ic)); the control `own dry` composes each foot from its form with planted
figures and reads it back by its needle, once each, before any bank stands.

  own  (R475)(9): [L1] of data/b865_texts.txt (:9) with its figures; banks data/b865_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b865_ledgerlines.py own dry|write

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

NL = '\n'
OT = 'OPEN_TRAILS.md'
D = os.path.join(RELAY, 'data')
OT_END = 21074   # ### b865 step zero: OPEN_TRAILS ends with b864's [L1] at :21074 (read at step zero, PLACE-papers 84757edd)
OT_LAST = "[L1] ONE BATCH ENTERED BY ONE ACT: THREE GATED PAPERS"   # ### b864's [L1]
TEXTS_SHA = 'f49dd9fd'
L1_HEAD = "[L1] THE ROOM AT THE TWO ENDS OF THE FAMILY zeta_K + t L(s, psi)"
CLAUSE = 'Entered under `(R475)`(9).'
WORDS = ('HELD', 'REFUTED', 'NOT SCORED', 'NOT RUN')

# ### THE FOOTS, written by tools/b865_ends.py from these forms ((R475)(17)(d) to (f)); a parameter to four significant figures, a count
# ### and a word; no height and no value at a zero ((15)).
FOOT_FIELD = ("### ### **THE FIELD'S END: BIRTHS {births} ; ROOM NEGATIVE {room_neg} ; ROOM POSITIVE {room_pos} ; MEDIAN {median} ; "
              "BELOW 1e-2 {below_1e2} ; BELOW MEDIAN/100 {below_m100} ; THE CONTROL OF THE FORECAST {control}.**")
FOOT_FAR = ("### ### **THE FAR END: PAIRS {pairs} ; BIRTHS {births} ; ROOM NEGATIVE {room_neg} ; ROOM POSITIVE {room_pos} ; MEDIAN {median} ; "
            "BELOW 1e-3 {b3} ; BELOW 1e-2 {b2} ; BELOW M/1000 {m1000} ; BELOW M/100 {m100} ; BELOW M/40 {m40}.**")
FOOT_SCORE = ("### ### **THE SCORE: (i) {s1} ; (ii) {s2} ; (iii) {s3} ; (iv) {s4} ; (v) {s5} ; (vi) {s6} ; THE OUTCOME: {outcome}**")
FOOT_ZEROS = ("### ### **THE ZEROS BELOW 445: zeta_K {nz} ; L(s, psi) {nl} ; THE COUNT OF L(s, psi) {complete} AT THE STEP {step} ; "
              "HALVINGS {halvings} ; INTERVALS OF zeta_K {iz} ; WITH NO ZERO OF L(s, psi) {iz0} ; PAIRS OF L(s, psi) WITH NO ZERO OF zeta_K {pl0}.**")
FOOT_CONTROLS = "### ### **THE CONTROLS: C-1 {c1} ; C-2 {c2} ; C-3 {c3} ; C-4 {c4}.**"
FOOT_TOOLS = "### ### **THE TWO TOOLS AT STEP ZERO: THE CLOSE TOOL {close} ; THE LEDGER-LINES TOOL {ledger}.**"
FOOT_TABLE = "### ### **THE TABLE READER: ROWS {rows} ; BESIDE data/b864_deposited_beside_inside.txt {verdict}.**"
SEEN_ROW = "THE SEAT'S ACCOUNT OF WHAT IT HAS SEEN: {seen}"
NUM = r'([0-9.eE+-]+|NONE)'
RX_ZEROS = (r'### ### \*\*THE ZEROS BELOW 445: zeta_K (\d+) ; L\(s, psi\) (\d+) ; THE COUNT OF L\(s, psi\) (COMPLETE|NOT COMPLETE) AT THE STEP '
            r'(\S+) ; HALVINGS (\d+) ; INTERVALS OF zeta_K (\d+) ; WITH NO ZERO OF L\(s, psi\) (\d+) ; PAIRS OF L\(s, psi\) WITH NO ZERO OF zeta_K (\d+)\.\*\*')
RX_CONTROLS = r'### ### \*\*THE CONTROLS: C-1 (AS WANTED|FAILED) ; C-2 (AS WANTED|FAILED) ; C-3 (AS WANTED|FAILED) ; C-4 (AS WANTED|FAILED)\.\*\*'
RX_TOOLS = r'### ### \*\*THE TWO TOOLS AT STEP ZERO: THE CLOSE TOOL (RUN DRY TO ITS END|NOT SET[^;*]*) ; THE LEDGER-LINES TOOL (RUN DRY TO ITS END|NOT SET[^;*]*)\.\*\*'
RX_TABLE = r'### ### \*\*THE TABLE READER: ROWS (\d+) ; BESIDE data/b864_deposited_beside_inside\.txt (EQUAL|DIFFERS[^*]*)\.\*\*'
RX_SEEN = r"(?m)^THE SEAT'S ACCOUNT OF WHAT IT HAS SEEN: (NOTHING SEEN|SEEN[^\n]*)$"
WORD = r'(HELD|REFUTED|NOT SCORED[^;*]*?|NOT RUN[^;*]*?)'
RX_FIELD = (r'### ### \*\*THE FIELD\'S END: BIRTHS (\d+) ; ROOM NEGATIVE ' + NUM + r' ; ROOM POSITIVE ' + NUM + r' ; MEDIAN ' + NUM +
            r' ; BELOW 1e-2 (\d+) ; BELOW MEDIAN/100 (\d+) ; THE CONTROL OF THE FORECAST (AS WANTED|OUTSIDE)\.\*\*')
RX_FAR = (r'### ### \*\*THE FAR END: PAIRS (\d+) ; BIRTHS (\d+) ; ROOM NEGATIVE ' + NUM + r' ; ROOM POSITIVE ' + NUM + r' ; MEDIAN ' + NUM +
          r' ; BELOW 1e-3 (\d+) ; BELOW 1e-2 (\d+) ; BELOW M/1000 (\d+) ; BELOW M/100 (\d+) ; BELOW M/40 (\d+)\.\*\*')
RX_SCORE = (r'### ### \*\*THE SCORE: \(i\) ' + WORD + r' ; \(ii\) ' + WORD + r' ; \(iii\) ' + WORD + r' ; \(iv\) ' + WORD + r' ; \(v\) ' +
            WORD + r' ; \(vi\) ' + WORD + r' ; THE OUTCOME: (.+?)\*\*')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    import b865_worklist as K
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def planted(case):
    """the positive control: each foot composed from its form with planted figures, read back by its needle once with those figures; and
    a negative, a foot with one field changed, read by no needle"""
    f = FOOT_FIELD.format(births=202, room_neg='3.000e-5', room_pos='4.000e-5', median='0.08000', below_1e2=40, below_m100=9, control='AS WANTED')
    m = re.findall(RX_FIELD, 'x\n' + f + '\n')
    case(len(m) == 1 and m[0][0] == '202' and m[0][6] == 'AS WANTED', 'PLANTED: the field`s foot read once by its needle (%d)' % len(m))
    g = FOOT_FAR.format(pairs=201, births=200, room_neg='1.000e-3', room_pos='2.000e-3', median='0.5000', b3=1, b2=3, m1000=0, m100=2, m40=6)
    m = re.findall(RX_FAR, g)
    case(len(m) == 1 and m[0][0] == '201' and m[0][9] == '6', 'PLANTED: the far end`s foot read once by its needle (%d)' % len(m))
    s = FOOT_SCORE.format(s1='HELD', s2='REFUTED', s3='HELD', s4='NOT SCORED, THE CONTROL OUTSIDE', s5='HELD', s6='HELD', outcome='A SENTENCE.')
    m = re.findall(RX_SCORE, s)
    case(len(m) == 1 and m[0][3].startswith('NOT SCORED') and m[0][6] == 'A SENTENCE.', 'PLANTED: the score`s foot read once by its needle (%d)' % len(m))
    case(not re.findall(RX_FIELD, f.replace('BELOW 1e-2', 'BELOW 1e-3')), 'PLANTED (negative): a field`s foot with a field renamed read by no needle')
    for name, form, rx, vals, k, want in (
            ('zeros', FOOT_ZEROS, RX_ZEROS, dict(nz=681, nl=683, complete='COMPLETE', step='0.0125', halvings=0, iz=680, iz0=202, pl0=201), 6, '202'),
            ('controls', FOOT_CONTROLS, RX_CONTROLS, dict(c1='AS WANTED', c2='AS WANTED', c3='FAILED', c4='AS WANTED'), 2, 'FAILED'),
            ('tools', FOOT_TOOLS, RX_TOOLS, dict(close='RUN DRY TO ITS END', ledger='NOT SET, ITS CAUSE'), 1, 'NOT SET, ITS CAUSE'),
            ('table', FOOT_TABLE, RX_TABLE, dict(rows=39, verdict='EQUAL'), 1, 'EQUAL')):
        m = re.findall(rx, 'x\n' + form.format(**vals) + '\n')
        case(len(m) == 1 and m[0][k] == want, 'PLANTED: the %s foot read once by its needle (%d)' % (name, len(m)))
    m = re.findall(RX_SEEN, 'x\n' + SEEN_ROW.format(seen='NOTHING SEEN') + '\n')
    case(m == ['NOTHING SEEN'], 'PLANTED: the seat`s row read once by its needle')


def own(case):
    """b865's [L1]: the texts' line :9 with the seat's figures from this act's banks, each by a needle found once"""
    TXB = rd('b865_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b865`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[7].startswith('---- [L]') and TX[8].startswith(L1_HEAD) and TX[9].startswith('---- end [L]'),
         'b865`s block [L] at :8 to :10, [L1] at :9')

    def one(bank, rx, what):
        t = rd(bank)
        if t is None:
            case(False, '%s: %s NOT YET WRITTEN' % (what, bank))
            return None
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: its needle in %s found once (%d)' % (what, bank, len(m)))
        return m[0] if len(m) == 1 else None

    fe = one('b865_field.txt', RX_FIELD, 'the field`s end, (17)(d)')
    fa = one('b865_far.txt', RX_FAR, 'the far end, (17)(e)')
    sc = one('b865_scores_2.txt', RX_SCORE, 'the score, (17)(f)')   # ### the second score bank, the outcome cut from [P](11) (b865 defects (h))
    if not all([fe, fa, sc]):
        return []
    F1 = (" THE SEAT'S FIGURES FROM THE BANKS: at the field's end, births %s, the room %s on the negative side and %s on the positive, the median "
          "of |t*| %s, below 1e-2 %s and below one hundredth of the median %s, the control of the forecast %s (relay `data/b865_field.txt`); at "
          "the far end, pairs %s, births %s, the room %s on the negative side and %s on the positive, the median of |u*| %s, below 1e-3 %s, "
          "below 1e-2 %s, below M/1000 %s, below M/100 %s and below M/40 %s (relay `data/b865_far.txt`); the six: (i) %s, (ii) %s, (iii) %s, "
          "(iv) %s, (v) %s, (vi) %s; the outcome: %s (relay `data/b865_scores_2.txt`). %s" % (
              fe[0], fe[1], fe[2], fe[3], fe[4], fe[5], fe[6], fa[0], fa[1], fa[2], fa[3], fa[4], fa[5], fa[6], fa[7], fa[8], fa[9],
              sc[0], sc[1], sc[2], sc[3], sc[4], sc[5], sc[6].strip(), CLAUSE))
    return [('L1', 9, TX[8].rstrip() + ' ' + F1 + ' (relay `data/b865_texts.txt` :9)')]


def run_own(how):
    import b865_worklist as K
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
         'OPEN_TRAILS.md ends at :%d with b864`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R475)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R475)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b864`s [L1] fails' % (OT_END - 2))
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
    print('b865 -- (R475)(9): THIS ACT`S LEDGER LINES FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    rows = [dict(key='L1', texts_line=9, ot_line=n1, sha=sha(paras[0][2])[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b865 -- (R475)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b865_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### one line, [L1] of block [L] ((R475)(9)); REGISTRY.md, ERRATA.md and FINDINGS.md not written.', '']
    bank += ["  [%s] b865`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b865_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b865_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b865', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq, l2_place=None), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
