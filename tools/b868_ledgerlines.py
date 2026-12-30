"""tools/b868_ledgerlines.py -- b868, (R478)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md.

b868's own: carried from tools/b867_ledgerlines.py by the standing carry (data/b868_carry_ledgerlines.txt; the route carries from the act
before alone, so from b867 and not from b866, one line of the events bank saying so, (R478)(2)(il)) and set at step zero from this
ruling's own lines, its form b866's (a computing act on one registration): (R478)(9) gives [L1] of block [L] to OPEN_TRAILS, one line,
its figures and its outcome set by the seat from the banks. Its form is kept -- the line of block [L] with the seat's figures read from
this act's banks by needles each found once, the file read at the papers' HEAD, the controls with a planted negative, one append, the
read back and its bank.

THE FEET ARE FIXED HERE (FOOT_TOOLS, FOOT_ROUTINE, FOOT_SEARCH, FOOT_DRY, FOOT_CONTROLS, FOOT_FORECAST, FOOT_SET, FOOT_BYCLASS, FOOT_SCORE
and the seat's row SEEN_ROW), and tools/b868_fields.py writes each bank's foot from them by import, so that the form the needle reads is
the form the tool writes ((R478)(2)(il)); the control `own dry` composes each foot from its form with planted figures and reads it back by
its needle, once each, before any bank stands. What a foot prints: a discriminant, an index, a count, a coefficient as a rational, a word;
no value of a function and no zero ((15)).

  own  (R478)(9): [L1] of data/b868_texts.txt (:9) with its figures; banks data/b868_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b868_ledgerlines.py own dry|write

No identifier or host form in what it appends; no git write; nothing fetched. REGISTRY.md, ERRATA.md and FINDINGS.md are not written.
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
OT_END = 21080   # ### b868 step zero: OPEN_TRAILS ends with b867's [L1] at :21080 (read at the papers' HEAD 5373152f)
OT_LAST = "[L1] A THEOREM ENTERED IN THE CONTROL AT DISCRIMINANT −23 WITH ITS PROOF"   # ### b867's [L1]
TEXTS_SHA = '11790f90'   # ### b868's texts (data/b868_texts.txt, 46639 bytes): [L] at :8 to :10, [L1] at :9
L1_HEAD = "[L1] WHICH MEMBERS OF THE FAMILY OF REAL COMBINATIONS OF THE ZETA FUNCTIONS OF THE IDEAL CLASSES"
CLAUSE = 'Entered under `(R478)`(9).'
SETS = ('T-4', 'T-5', 'T-6', 'T-7')
SET_SIZE = {'T-4': 44, 'T-5': 21, 'T-6': 49, 'T-7': 28}   # ### [P](3) and (7): 142 in all
STATEMENTS = ('S-4', 'S-5', 'S-6', 'S-7', 'S-G')
CLASS_NUMBERS = (2, 3, 4, 5, 6, 7)

# ### THE FEET, written by tools/b868_fields.py from these forms ((R478)(17)(a) to (f), (10)).
LIST = r'(NONE|-?[0-9][-0-9, ]*)'                 # ### a list of discriminants or indices, or NONE
VALS = r'(NONE|-?[0-9][-0-9/, ]*)'                # ### a list of rationals, or NONE
VERDICT_SET = ('THE TWO MEMBERS AND NO OTHER, EXACT', 'THE TWO MEMBERS AND SUMS OVER SUBGROUPS, EXACT', 'A MEMBER THAT IS NO SUM OVER A SUBGROUP', 'NOT DECIDED')
FOOT_TOOLS = "### ### **THE TWO TOOLS AT STEP ZERO: THE CLOSE TOOL {close} ; THE LEDGER-LINES TOOL {ledger}.**"
RX_TOOLS = r'### ### \*\*THE TWO TOOLS AT STEP ZERO: THE CLOSE TOOL (RUN DRY TO ITS END|NOT SET[^;*]*) ; THE LEDGER-LINES TOOL (RUN DRY TO ITS END|NOT SET[^;*]*)\.\*\*'
FOOT_ROUTINE = "### ### **THE ROUTINE: tools/b868_family.py {nbytes} BYTES, SHA256 {sha} ; THE DELIVERY'S PART 2 {dsha} ; {verdict}.**"
RX_ROUTINE = (r"### ### \*\*THE ROUTINE: tools/b868_family\.py (\d+) BYTES, SHA256 ([0-9a-f]{16}) ; THE DELIVERY'S PART 2 ([0-9a-f]{16}) ; "
              r"(READ WHOLE AND COMMITTED WITH NO LINE CHANGED|CHANGED BY AN AMENDMENT ROW[^*]*)\.\*\*")
FOOT_SEARCH = ("### ### **THE SEARCH OF {tool}: NETWORK {net} ; A PROCESS OR A SEND {proc} ; A REMOTE, ZENODO OR A URL {remote} ; "
               "A WRITE OUTSIDE ITS NAMES {wout} ; {verdict}.**")
FOOT_DRY = "### ### **THE FIELDS TOOL RUN DRY TO ITS END: {what} ; NOTHING OF THE FOUR SETS COMPUTED.**"
RX_DRY = r'### ### \*\*THE FIELDS TOOL RUN DRY TO ITS END: ([^;*]+) ; NOTHING OF THE FOUR SETS COMPUTED\.\*\*'
FOOT_CONTROLS = ("### ### **THE CONTROLS: K-1 {k1} ; K-2 {k2} ; K-3 {k3} (THE MODEL SENT {sent}, NOT SENT {nsent}) ; K-4 {k4} ; "
                 "K-5 {k5} ; K-6 {k6}.**")
AW = r'(AS WANTED|FAILED)'
RX_CONTROLS = (r'### ### \*\*THE CONTROLS: K-1 ' + AW + r' ; K-2 ' + AW + r' ; K-3 ' + AW + r' \(THE MODEL SENT (\d+), NOT SENT (\d+)\) ; '
               r'K-4 ' + AW + r' ; K-5 ' + AW + r' ; K-6 ' + AW + r'\.\*\*')
FOOT_FORECAST = ("### ### **THE CONTROL OF THE FORECAST: FIELDS MARKED WHOLE {n} ; THE TWO MEMBERS AND NO OTHER, EXACT, WITH THE FIGURES OF "
                 "PART 3 {k} ; THE ROUTES EQUAL {r} ; {verdict}.**")
RX_FORECAST = (r'### ### \*\*THE CONTROL OF THE FORECAST: FIELDS MARKED WHOLE (\d+) ; THE TWO MEMBERS AND NO OTHER, EXACT, WITH THE FIGURES OF '
               r'PART 3 (\d+) ; THE ROUTES EQUAL (\d+) ; (AS WANTED|OUTSIDE)\.\*\*')
FOOT_SET = ("### ### **THE SET {s}: FIELDS {n} ; THE TWO AND NO OTHER {a} ; THE TWO AND SUMS OVER SUBGROUPS {b} ; A MEMBER THAT IS NO SUM {c} ; "
            "NOT DECIDED {d} ; ANOTHER MEMBER AT {other} ; NOT DECIDED AT {undec} ; FIGURES OF PART 3 NOT RETURNED AT {miss} ; "
            "THE VALUES AT n0 {vals} ; THE SUM OF ORDER 3 BELOW THE SUM OF ORDER 2 AT {o32}.**")
FOOT_BYCLASS = "### ### **THE TWO MEMBERS ALONE, BY CLASS NUMBER: 2 {c2} ; 3 {c3} ; 4 {c4} ; 5 {c5} ; 6 {c6} ; 7 {c7}.**"
OF = r'(\d+ OF \d+)'
RX_BYCLASS = (r'### ### \*\*THE TWO MEMBERS ALONE, BY CLASS NUMBER: 2 ' + OF + r' ; 3 ' + OF + r' ; 4 ' + OF + r' ; 5 ' + OF + r' ; 6 ' + OF +
              r' ; 7 ' + OF + r'\.\*\*')
FOOT_SCORE = "### ### **THE SCORE: (S-4) {s4} ; (S-5) {s5} ; (S-6) {s6} ; (S-7) {s7} ; (S-G) {sg} ; THE OUTCOME: {outcome}**"
WORD = r'(HELD|REFUTED|NOT DECIDED[^;*]*?|NOT SCORED[^;*]*?|NOT RUN[^;*]*?)'
RX_SCORE = (r'### ### \*\*THE SCORE: \(S-4\) ' + WORD + r' ; \(S-5\) ' + WORD + r' ; \(S-6\) ' + WORD + r' ; \(S-7\) ' + WORD +
            r' ; \(S-G\) ' + WORD + r' ; THE OUTCOME: (.+?)\*\*')
SEEN_ROW = "THE SEAT'S ACCOUNT OF WHAT IT HAS SEEN: {seen}"
RX_SEEN = r"(?m)^THE SEAT'S ACCOUNT OF WHAT IT HAS SEEN: (NOTHING SEEN|SEEN[^\n]*)$"


def rx_search(tool):
    """the needle of one tool's search foot: network, process, remote, write outside, the verdict"""
    return (r'### ### \*\*THE SEARCH OF ' + re.escape(tool) + r': NETWORK (\d+) ; A PROCESS OR A SEND (\d+) ; A REMOTE, ZENODO OR A URL (\d+) ; '
            r'A WRITE OUTSIDE ITS NAMES (\d+) ; (AS WANTED|NOT AS WANTED)\.\*\*')


def rx_set(s):
    """the needle of one set's foot: fields, the four verdict counts, the lists, the values at n0, order 3 below order 2"""
    return (r'### ### \*\*THE SET ' + re.escape(s) + r': FIELDS (\d+) ; THE TWO AND NO OTHER (\d+) ; THE TWO AND SUMS OVER SUBGROUPS (\d+) ; '
            r'A MEMBER THAT IS NO SUM (\d+) ; NOT DECIDED (\d+) ; ANOTHER MEMBER AT ' + LIST + r' ; NOT DECIDED AT ' + LIST + r' ; '
            r'FIGURES OF PART 3 NOT RETURNED AT ' + LIST + r' ; THE VALUES AT n0 ' + VALS + r' ; THE SUM OF ORDER 3 BELOW THE SUM OF ORDER 2 AT '
            r'(NONE|\d+ OF \d+)\.\*\*')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    import b868_worklist as K
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def planted(case):
    """the positive control: each foot composed from its form with planted figures, read back by its needle once with those figures; and
    negatives, a foot with one word changed or another set's name, read by no needle"""
    f = FOOT_SET.format(s='T-6', n=49, a=47, b=1, c=0, d=1, other='-3299', undec='-5000', miss='NONE', vals='-2, -4/3', o32='40 OF 49')
    m = re.findall(rx_set('T-6'), 'x\n' + f + '\n')
    case(len(m) == 1 and m[0][0] == '49' and m[0][5] == '-3299' and m[0][8] == '-2, -4/3' and m[0][9] == '40 OF 49',
         'PLANTED: a set`s foot read once by its needle (%d)' % len(m))
    case(not re.findall(rx_set('T-4'), f), 'PLANTED (negative): the foot of T-6 read by no needle of T-4')
    case(not re.findall(rx_set('T-6'), f.replace('NOT DECIDED AT', 'UNDECIDED AT')), 'PLANTED (negative): a set`s foot with a field renamed read by no needle')
    s = FOOT_SCORE.format(s4='HELD', s5='REFUTED', s6='NOT DECIDED AT -3299', s7='NOT SCORED, A CAUSE', sg='HELD', outcome='A SENTENCE.')
    m = re.findall(RX_SCORE, s)
    case(len(m) == 1 and m[0][2].startswith('NOT DECIDED') and m[0][3].startswith('NOT SCORED') and m[0][5] == 'A SENTENCE.',
         'PLANTED: the score`s foot read once by its needle (%d)' % len(m))
    case(not re.findall(RX_SCORE, s.replace('(S-G)', '(S-H)')), 'PLANTED (negative): a score with a statement renamed read by no needle')
    for name, form, rx, vals, k, want in (
            ('controls', FOOT_CONTROLS, RX_CONTROLS, dict(k1='AS WANTED', k2='AS WANTED', k3='AS WANTED', sent=12, nsent=7, k4='AS WANTED', k5='FAILED', k6='AS WANTED'), 6, 'FAILED'),
            ('controls (the model`s count)', FOOT_CONTROLS, RX_CONTROLS, dict(k1='AS WANTED', k2='AS WANTED', k3='AS WANTED', sent=12, nsent=7, k4='AS WANTED', k5='FAILED', k6='AS WANTED'), 4, '7'),
            ('forecast', FOOT_FORECAST, RX_FORECAST, dict(n=53, k=53, r=53, verdict='AS WANTED'), 3, 'AS WANTED'),
            ('by class', FOOT_BYCLASS, RX_BYCLASS, dict(c2='18 OF 18', c3='16 OF 16', c4='54 OF 54', c5='25 OF 25', c6='50 OF 51', c7='31 OF 31'), 4, '50 OF 51'),
            ('tools', FOOT_TOOLS, RX_TOOLS, dict(close='RUN DRY TO ITS END', ledger='NOT SET, ITS CAUSE'), 1, 'NOT SET, ITS CAUSE'),
            ('routine', FOOT_ROUTINE, RX_ROUTINE, dict(nbytes=34213, sha='8f736d5d001879fc', dsha='8f736d5d001879fc', verdict='READ WHOLE AND COMMITTED WITH NO LINE CHANGED'), 3, 'READ WHOLE AND COMMITTED WITH NO LINE CHANGED'),
            ('search', FOOT_SEARCH.replace('{tool}', 'tools/b868_fields.py'), rx_search('tools/b868_fields.py'), dict(net=0, proc=0, remote=0, wout=0, verdict='AS WANTED'), 4, 'AS WANTED'),
            ('dry', FOOT_DRY, RX_DRY, dict(what='THE LISTS AND ONE CONTROL FIELD'), 0, 'THE LISTS AND ONE CONTROL FIELD')):
        m = re.findall(rx, 'x\n' + form.format(**vals) + '\n')
        got = m[0] if len(m) == 1 and isinstance(m[0], str) else (m[0][k] if len(m) == 1 else None)
        case(got == want, 'PLANTED: the %s foot read once by its needle (%d)' % (name, len(m)))
    case(not re.findall(rx_search('tools/b868_family.py'), FOOT_SEARCH.format(tool='tools/b868_fields.py', net=0, proc=0, remote=0, wout=0, verdict='AS WANTED')),
         'PLANTED (negative): the fields tool`s search read by no needle of the routine`s')
    m = re.findall(RX_SEEN, 'x\n' + SEEN_ROW.format(seen='NOTHING SEEN') + '\n')
    case(m == ['NOTHING SEEN'], 'PLANTED: the seat`s row read once by its needle')


def figures(case):
    """the figures [L1] takes: the count by class number, each set's foot and the score, each by its needle found once; None where a bank
    is not yet written"""
    def one(bank, rx, what):
        t = rd(bank)
        if t is None:
            case(False, '%s: %s NOT YET WRITTEN' % (what, bank))
            return None
        m = re.findall(rx, t)
        case(len(m) == 1, '%s: its needle in %s found once (%d)' % (what, bank, len(m)))
        return m[0] if len(m) == 1 else None
    bc = one('b868_scores.txt', RX_BYCLASS, 'the count by class number, (17)(f)')
    st = [one('b868_fields.txt', rx_set(s), 'the set %s, (17)(e)' % s) for s in SETS]
    sc = one('b868_scores.txt', RX_SCORE, 'the score, (17)(f)')
    return bc, st, sc


def own(case):
    """b868's [L1]: the texts' line :9 as the navigator wrote it, cut from the bank, with the seat's figures from this act's banks
    ((R478)(9): "its figures and its outcome set by the seat from the banks"), each figure by a needle found once."""
    TXB = rd('b868_texts.txt')
    TX = TXB.split(NL)
    case(sha(TXB.encode('utf-8')).startswith(TEXTS_SHA), 'b868`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[7].startswith('---- [L]') and TX[8].startswith(L1_HEAD) and TX[9].startswith('---- end [L]'),
         'b868`s block [L] at :8 to :10, [L1] at :9')
    bc, st, sc = figures(case)
    if not (bc and all(st) and sc):
        return []
    alone = '; '.join('class number %d at %s fields' % (h, c) for h, c in zip(CLASS_NUMBERS, bc))
    other = '; '.join('%s: %s' % (s, f[5]) for s, f in zip(SETS, st))
    undec = '; '.join('%s: %s' % (s, f[6]) for s, f in zip(SETS, st))
    words = ', '.join('(%s) %s' % (n, w.strip()) for n, w in zip(STATEMENTS, sc[:5]))
    F1 = (" THE SEAT'S FIGURES FROM THE BANKS: the two members alone, %s, the 53 controls and the 142 of the test together (relay "
          "`data/b868_scores.txt`); another member with no negative coefficient below n0, %s; not decided, %s (relay `data/b868_fields.txt`); "
          "%s; the outcome: %s %s" % (alone, other, undec, words, sc[5].strip(), CLAUSE))
    return [('L1', 9, TX[8].rstrip() + F1 + ' (relay `data/b868_texts.txt` :9)')]


def run_own(how):
    import b868_worklist as K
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
    case('Entered under `(R478)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R478)(9)')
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
    print('b868 -- (R478)(9): THIS ACT`S LEDGER LINE FOR OPEN_TRAILS.md, mode own, %s (%s)' % (how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
    bank = ['b868 -- (R478)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b868_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### one line, [L1] of block [L] ((R478)(9)); REGISTRY.md, ERRATA.md and FINDINGS.md not written.', '']
    bank += ["  [%s] b868`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b868_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b868_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b868', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq, l2_place=None), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
