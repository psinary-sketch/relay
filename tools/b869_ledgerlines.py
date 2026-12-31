"""tools/b869_ledgerlines.py -- b869, (R479)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b869's own: carried from tools/b867_ledgerlines.py by the standing carry (data/b869_carry_ledgerlines.txt) and set at step zero
((R479)(2)(if)) to this act: (R479)(9) gives [L1] of block [L] to OPEN_TRAILS, one line, and no dated note. Its form is kept -- the line
of block [L] with the seat's figures read from this act's banks by needles each found once, the file read at the papers' HEAD, the
controls with a planted negative, one append, the read back and its bank -- and its composer set to this act's banks: the control field
at -23 (data/b869_control_field.txt), the four fields (data/b869_fields.txt) and the score (data/b869_scores.txt), each by its foot.

THE FEET ARE FIXED HERE (FOOT_CONTROLS, FOOT_CONTROL, FOOT_FIELD, FOOT_SCORE, FOOT_TOOLS, FOOT_SEARCH, FOOT_DRY and the seat's row
SEEN_ROW), and tools/b869_members.py writes each bank's foot from them by import, so that the form the needle reads is the form the tool
writes ((R479)(2)(if)); the control `own dry` composes each foot from its form with planted figures and reads it back by its needle,
once each, before any bank stands.

  own  (R479)(9): [L1] of data/b869_texts.txt (:11) with its figures; banks data/b869_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b869_ledgerlines.py own dry|write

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
OT_END = 21078   # ### b869 component 6: OPEN_TRAILS ends with b867's [L1] at :21078 (read at the papers' HEAD 416d5275)
OT_LAST = "[L1] THE LEAST NEGATIVE COEFFICIENT OF −F′/F ACROSS THE MEMBERS OF THE FAMILY zeta_K + t L(s, psi)"   # ### b867's [L1]
TEXTS_SHA = '4f62fd60'   # ### b869's texts (data/b869_texts.txt, 33468 bytes)
L1_HEAD = "[L1] A THEOREM ENTERED IN THE CONTROL AT DISCRIMINANT −23 WITH ITS PROOF"
CLAUSE = 'Entered under `(R479)`(9).'
FIELDS = (-31, -59, -83, -107)
WORD = r'(HELD|REFUTED|NOT SCORED[^;*]*?|NOT RUN[^;*]*?)'

# ### THE FEET, written by tools/b869_members.py from these forms ((R479)(17)(a) to (f)); an index, a count, a list of indices, a word;
# ### no value of a function and no zero ((15)).
FOOT_TOOLS = "### ### **THE TWO TOOLS AT STEP ZERO: THE CLOSE TOOL {close} ; THE LEDGER-LINES TOOL {ledger}.**"
FOOT_SEARCH = ("### ### **THE SEARCH OF THE MEMBERS TOOL: NETWORK {net} ; A PROCESS OR A SEND {proc} ; A REMOTE, ZENODO OR A URL {remote} ; "
               "A WRITE OUTSIDE ITS NAMES {wout} ; {verdict}.**")
FOOT_DRY = "### ### **THE MEMBERS TOOL RUN DRY TO ITS END: {what} ; NOTHING OF THE FOUR FIELDS COMPUTED.**"
FOOT_CONTROLS = "### ### **THE CONTROLS: K-1 {k1} ; K-2 {k2} ; K-3 {k3} ; K-4 {k4} ; K-5 {k5}.**"
FOOT_CONTROL = ("### ### **THE CONTROL FIELD AT -23: n0 {n0} ; MEMBERS READ {count} ; INDICES MET {met} ; MEMBERS OTHER THAN t = 2 WITH NO "
                "NEGATIVE COEFFICIENT BELOW 48 {late} ; SIGNS UNDECIDED {und} ; THE CONTROL OF THE FORECAST {control}.**")
FOOT_FIELD = ("### ### **THE FIELD AT {d}: PRIMES {primes} ; n0 {n0} ({row}) ; MEMBERS READ {count} ; INDICES MET {met} ; INDICES MET "
              "BETWEEN -1 AND 0 {met10} ; SIGNS UNDECIDED {und} ; MEMBERS OTHER THAN t = 2 WITH NO NEGATIVE COEFFICIENT BELOW n0 {late}.**")
FOOT_SCORE = "### ### **THE SCORE: -31 {s1} ; -59 {s2} ; -83 {s3} ; -107 {s4} ; THE OUTCOME: {outcome}**"
SEEN_ROW = "THE SEAT'S ACCOUNT OF WHAT IT HAS SEEN: {seen}"
# ### b869 component 5: the table reader`s foot of (R479)(17), b865`s form (tools/b865_ledgerlines.py :56, :63), beside b864`s table as (17) orders
FOOT_TABLE = "### ### **THE TABLE READER: ROWS {rows} ; BESIDE data/b864_deposited_beside_inside.txt {verdict}.**"
RX_TABLE = r'### ### \*\*THE TABLE READER: ROWS (\d+) ; BESIDE data/b864_deposited_beside_inside\.txt (EQUAL|DIFFERS[^*]*)\.\*\*'
LIST = r'([0-9][0-9, ]*|NONE)'
RX_TOOLS = r'### ### \*\*THE TWO TOOLS AT STEP ZERO: THE CLOSE TOOL (RUN DRY TO ITS END|NOT SET[^;*]*) ; THE LEDGER-LINES TOOL (RUN DRY TO ITS END|NOT SET[^;*]*)\.\*\*'
RX_SEARCH = (r'### ### \*\*THE SEARCH OF THE MEMBERS TOOL: NETWORK (\d+) ; A PROCESS OR A SEND (\d+) ; A REMOTE, ZENODO OR A URL (\d+) ; '
             r'A WRITE OUTSIDE ITS NAMES (\d+) ; (AS WANTED|NOT AS WANTED)\.\*\*')
RX_DRY = r'### ### \*\*THE MEMBERS TOOL RUN DRY TO ITS END: ([^;*]+) ; NOTHING OF THE FOUR FIELDS COMPUTED\.\*\*'
RX_CONTROLS = (r'### ### \*\*THE CONTROLS: K-1 (AS WANTED|FAILED) ; K-2 (AS WANTED|FAILED) ; K-3 (AS WANTED|FAILED) ; '
               r'K-4 (AS WANTED|FAILED) ; K-5 (AS WANTED|FAILED)\.\*\*')
RX_CONTROL = (r'### ### \*\*THE CONTROL FIELD AT -23: n0 (\d+) ; MEMBERS READ (\d+) ; INDICES MET ' + LIST + r' ; MEMBERS OTHER THAN t = 2 WITH NO '
              r'NEGATIVE COEFFICIENT BELOW 48 (\d+) ; SIGNS UNDECIDED (\d+) ; THE CONTROL OF THE FORECAST (AS WANTED|OUTSIDE)\.\*\*')
RX_SCORE = (r'### ### \*\*THE SCORE: -31 ' + WORD + r' ; -59 ' + WORD + r' ; -83 ' + WORD + r' ; -107 ' + WORD + r' ; THE OUTCOME: (.+?)\*\*')
RX_SEEN = r"(?m)^THE SEAT'S ACCOUNT OF WHAT IT HAS SEEN: (NOTHING SEEN|SEEN[^\n]*)$"


def rx_field(d):
    """the needle of one field's foot: primes, n0, the row's word, members read, indices met, between -1 and 0, signs undecided, late"""
    return (r'### ### \*\*THE FIELD AT ' + re.escape(str(d)) + r': PRIMES (\d+, \d+, \d+) ; n0 (\d+) \((AS THE BANKED ROW|NOT AS THE BANKED ROW[^)]*)\) ; '
            r'MEMBERS READ (\d+) ; INDICES MET ' + LIST + r' ; INDICES MET BETWEEN -1 AND 0 ' + LIST + r' ; SIGNS UNDECIDED (\d+) ; '
            r'MEMBERS OTHER THAN t = 2 WITH NO NEGATIVE COEFFICIENT BELOW n0 (\d+)\.\*\*')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    import b869_worklist as K
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def planted(case):
    """the positive control: each foot composed from its form with planted figures, read back by its needle once with those figures; and
    a negative, a foot with one field changed, read by no needle"""
    f = FOOT_FIELD.format(d=-59, primes='3, 5, 7', n0=315, row='AS THE BANKED ROW', count=5496, met='3, 9, 15, 27', met10='9, 15', und=0, late=0)
    m = re.findall(rx_field(-59), 'x\n' + f + '\n')
    case(len(m) == 1 and m[0][1] == '315' and m[0][5] == '9, 15' and m[0][7] == '0', 'PLANTED: a field`s foot read once by its needle (%d)' % len(m))
    case(not re.findall(rx_field(-31), f), 'PLANTED (negative): the foot of -59 read by no needle of -31')
    case(not re.findall(rx_field(-59), f.replace('INDICES MET BETWEEN', 'INDICES SEEN BETWEEN')), 'PLANTED (negative): a field`s foot with a field renamed read by no needle')
    g = FOOT_CONTROL.format(n0=48, count=5496, met='2, 4, 6, 12, 16, 24', late=0, und=0, control='AS WANTED')
    m = re.findall(RX_CONTROL, g)
    case(len(m) == 1 and m[0][2] == '2, 4, 6, 12, 16, 24' and m[0][5] == 'AS WANTED', 'PLANTED: the control field`s foot read once by its needle (%d)' % len(m))
    s = FOOT_SCORE.format(s1='HELD', s2='REFUTED', s3='NOT SCORED, A SIGN NOT DECIDED', s4='HELD', outcome='A SENTENCE.')
    m = re.findall(RX_SCORE, s)
    case(len(m) == 1 and m[0][2].startswith('NOT SCORED') and m[0][4] == 'A SENTENCE.', 'PLANTED: the score`s foot read once by its needle (%d)' % len(m))
    for name, form, rx, vals, k, want in (
            ('controls', FOOT_CONTROLS, RX_CONTROLS, dict(k1='AS WANTED', k2='AS WANTED', k3='FAILED', k4='AS WANTED', k5='AS WANTED'), 2, 'FAILED'),
            ('tools', FOOT_TOOLS, RX_TOOLS, dict(close='RUN DRY TO ITS END', ledger='NOT SET, ITS CAUSE'), 1, 'NOT SET, ITS CAUSE'),
            ('search', FOOT_SEARCH, RX_SEARCH, dict(net=0, proc=0, remote=0, wout=0, verdict='AS WANTED'), 4, 'AS WANTED'),
            ('dry', FOOT_DRY, RX_DRY, dict(what='K-1 AND THE CONTROL FIELD TO n = 60'), 0, 'K-1 AND THE CONTROL FIELD TO n = 60')):
        m = re.findall(rx, 'x\n' + form.format(**vals) + '\n')
        got = m[0] if len(m) == 1 and isinstance(m[0], str) else (m[0][k] if len(m) == 1 else None)
        case(got == want, 'PLANTED: the %s foot read once by its needle (%d)' % (name, len(m)))
    m = re.findall(RX_SEEN, 'x\n' + SEEN_ROW.format(seen='NOTHING SEEN') + '\n')
    case(m == ['NOTHING SEEN'], 'PLANTED: the seat`s row read once by its needle')


def figures(case):
    """the figures of the control field, the four fields and the score, each by its needle found once; None where a bank is not yet written"""
    def one(bank, rx, what):
        t = rd(bank)
        if t is None:
            case(False, '%s: %s NOT YET WRITTEN' % (what, bank))
            return None
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: its needle in %s found once (%d)' % (what, bank, len(m)))
        return m[0] if len(m) == 1 else None
    cf = one('b869_control_field.txt', RX_CONTROL, 'the control field, (17)(d)')
    fs = [one('b869_fields.txt', rx_field(d), 'the field at %d, (17)(e)' % d) for d in FIELDS]
    sc = one('b869_scores.txt', RX_SCORE, 'the score, (17)(f)')
    return cf, fs, sc


def own(case):
    """b869's [L1]: the texts' line :10 as the navigator wrote it, cut from the bank, with the seat's dispositions from this act's banks
    ((R479)(9): "its figures and dispositions set by the seat from the banks"), each figure by a needle found once. Set at component 6
    (20:12Z): the line was written before the author's strike of CT-F4 (amendment row 2), and its head names a theorem entered in The
    Control at Discriminant -23 that this act did not enter; the seat's dispositions open with that, in the author's words of the cause."""
    TXB = rd('b869_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b869`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[8].startswith('---- [L]') and TX[9].startswith(L1_HEAD) and TX[10].startswith('---- end [L]'),
         'b869`s block [L] at :9 to :11, [L1] at :10')

    def one(bank, rx, what):
        t = rd(bank)
        m = re.findall(rx, t) if t is not None else []
        case(len(m) == 1, '%s: its needle in %s found once (%d)' % (what, bank, len(m)))
        return m[0] if len(m) == 1 else None
    po = one('b869_poly.txt', r'THE POLYNOMIALS OF \(5\)\(d\): (\d+) PATTERNS ; SAME (\d+) ; DIFFERS (\d+)', 'the polynomials, (5)(d)')
    se = one('b869_sentences.txt', r'KEYS OF GROUP F IN THE ONE EDITION (\d+) ; SAME (\d+) ; DIFFERS (\d+)', 'the sentences, (5)(d)')
    ga = one('b869_gate_read_OPP.txt', r'Hypothesis: ITEMS (\d+) ; BESIDE THE ITEMS (\d+)', 'the gate read, (6)')
    sa = one('b869_safe.txt', r'### THE COMMIT: ([0-9a-f]{8}) on push-b869-safe', 'the entry, (6)(d)')
    er = one('b869_errata.txt', r'ERRATA\.md :(\d+) TO :\d+ ; READ BACK EQUAL', 'the ERRATA line, (9)')
    sr = one('b869_search.txt', r'\(7\): PAPERS \d+ ; LINES PRINTED \d+ \([^)]*\) ; ITEMS (\d+) ; BESIDE THE ITEMS (\d+)', 'the search, (7)')
    tb = one('b869_deposited_beside_inside.txt', r'THE TABLE: ROWS (\d+) ; AS DEPOSITED (\d+) ; AHEAD (\d+)', 'the table, (17)')
    if not all((po, se, ga, sa, er, sr, tb)):
        return []
    F1 = (" THE SEAT'S DISPOSITIONS FROM THE BANKS: BY THE AUTHOR'S STRIKE OF CT-F4 AFTER THE OPENING (2026-12-30 18:36:43Z, "
          "`(R479)`(4)(e), the act's amendment row 2), THE CONTROL AT DISCRIMINANT −23 TOOK NO EDITION AT THIS ACT: none of its eight keys "
          "applied, the theorem above NOT ENTERED and its proof not written in the paper, no gate, no line of ERRATA or REGISTRY; it stands at "
          "v1.31, carried by one line of the closing. The cause, as the author gave it: an independent referee's read of the proof found the "
          "theorem and its proof sound and found two clauses of the remark that closes key CT-F4 inexact (one range of v is stated without "
          "the condition on the primes it needs, and the dependence on the third prime is not said); the navigator carries the keys again in "
          "a later ruling. The polynomials of the proof computed again by the seat in exact arithmetic, as the word let it: patterns %s, SAME "
          "%s, DIFFERS %s (relay `data/b869_poly.txt`). The criterion paper v3.25: its three keys applied at part 2's digest (relay "
          "`data/b869_editions.txt`), its sentences of group F SAME %s of %s (`data/b869_sentences.txt`), its gate items %s "
          "(`data/b869_gate_read_OPP.txt`), entered in the gated repository at %s in the place of v3.24 (`data/b869_safe.txt`), its dated line "
          "at ERRATA.md :%s; the search of (7) items %s; the table of (17) rows %s, AS DEPOSITED %s, AHEAD %s. %s" % (
              po[0], po[1], po[2], se[1], se[0], ga[0], sa, er, sr[0], tb[0], tb[1], tb[2], CLAUSE))
    return [('L1', 10, TX[9].rstrip() + F1 + ' (relay `data/b869_texts.txt` :10)')]


def own_b867(case):
    """b867's [L1], as carried, kept for its history and not called"""
    TXB = rd('b869_texts.txt')
    TX = TXB.split(NL)
    cf, fs, sc = figures(case)
    if not (cf and all(fs) and sc):
        return []
    parts = ["at −23, the control, n0 %s, members read %s, indices met %s, members other than t = 2 with no negative coefficient below 48 %s, "
             "signs undecided %s, the control of the forecast %s (relay `data/b869_control_field.txt`)" % cf]
    for d, f in zip(FIELDS, fs):
        parts.append("at −%d, the primes %s, n0 %s (%s), members read %s, indices met %s, between −1 and 0 %s, signs undecided %s, members "
                     "other than t = 2 with no negative coefficient below n0 %s" % ((-d,) + tuple(f[:2]) + (f[2].lower(),) + tuple(f[3:])))
    F1 = (" THE SEAT'S FIGURES FROM THE BANKS: %s (relay `data/b869_fields.txt`); the four: −31 %s, −59 %s, −83 %s, −107 %s; the outcome: %s "
          "(relay `data/b869_scores.txt`). %s" % ('; '.join(parts), sc[0], sc[1], sc[2], sc[3], sc[4].strip(), CLAUSE))
    return [('L1', 11, TX[10].rstrip() + ' ' + F1 + ' (relay `data/b869_texts.txt` :11)')]


def run_own(how):
    import b869_worklist as K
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
         'OPEN_TRAILS.md ends at :%d with b867`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R479)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R479)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b867`s [L1] fails' % (OT_END - 2))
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
    print('b869 -- (R479)(9): THIS ACT`S LEDGER LINES FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b869 -- (R479)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b869_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### one line, [L1] of block [L] ((R479)(9)); REGISTRY.md, ERRATA.md and FINDINGS.md not written.', '']
    bank += ["  [%s] b869`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b869_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b869_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b869', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq, l2_place=None), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
