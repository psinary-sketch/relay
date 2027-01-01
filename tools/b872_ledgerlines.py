"""tools/b872_ledgerlines.py -- b872, (R482)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md, ITS OUTCOME IN THE WORDS OF (7).

b872's own, WRITTEN WHOLE for this act at component 5 ((R482)(2)(iu): "THE PAGE OF THE CLOSE TOOL AND THE FEET OF THE LEDGER-LINES TOOL ARE SET
FROM THIS RULING'S OWN LINES, WRITTEN WHOLE ... and no line of a tools act's page is left standing in them"), in the form of b871's tool as
carried (data/b872_carry_ledgerlines.txt): the line of block [L] cut from the texts at their banked bytes, the seat's dispositions read from
this act's banks by needles each anchored to its bank's own foot line, the file read at the papers' HEAD, the controls with a planted negative,
one append, the read back and its bank. EVERY FOOT AND NEEDLE BELOW IS THIS ACT'S: the route check of (5)(a) (tools/b872_route_check.py), the
files differing of (5)(b) (tools/b872_prints.py), the bank of statements of (6)(a) (tools/b872_statements.py), the run from source of (5)(c),
(d) (tools/b872_source_build.py), the comparison of (5)(e) (tools/b872_print_comparison.py), the tag and main of (5)(f) (the kernel's push
capture by tools/push_gated.sh), and the saves read again of (6)(b) (tools/b872_saves.py).

THE OUTCOME is chosen from those feet by (7) and [T](7): (a) where the run reads as (5)(d) wants, the comparison as (5)(e) wants, the route
check as the expectations name, and the tag was pushed with main read back at the commit; else (b), with the cause in the bank's own words.
Each sentence is [T](7)'s own, quoted, with the names and figures it asks beside it from the banks; beside it one sentence for each of the
groups (4)(c) and (4)(d). SET AT b872 COMPONENT 4 from (R482)(7), (9) and [T](7), [L1] at the texts' :20, OPEN_TRAILS.md at :21088.

  python -X utf8 -I -u tools/b872_ledgerlines.py own dry|write

No identifier or host form in what it appends; no value of a function and no zero, and no numeral of the box ((15)); no git write; nothing
fetched. REGISTRY.md, ERRATA.md, FINDINGS.md and BIBLIOGRAPHY.md are not written ((9)).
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
OT_END = 21088   # ### b872: OPEN_TRAILS ends with b871's [L1] at :21088 (read at the papers' HEAD 70e9f21c, component 4)
OT_LAST = "[L1] THE THREE CLASS CHARACTERS OF THE FIELD OF DISCRIMINANT −23 UNDER ONE CRITERION"   # ### b871's [L1]
TEXTS_SHA = '51c6193ffff57b40'   # ### b872's texts (data/b872_texts.txt, 27149 bytes)
L1_AT = 20       # ### [L1] at data/b872_texts.txt :20, block [L] from :19 to :21
L1_HEAD = "[L1] THE CONTROL ON THE LINE BETWEEN THE FIELD'S SEQUENCE AND THE CLASS CHARACTER'S, AND THE TWO ARITHMETIC SIDES PARTED BY THE PRIME TERM ALONE"
CLAUSE = 'Entered under `(R482)`(9).'
TIP = '244b880b'          # ### the commit to be tagged, the head of push-b872-line
TAG = 'v0.66'
MAIN_BEFORE = '48e0b264'
KCAP = 'b872_SIDE-explicit-formula_push-b872-line_push_out.txt'   # ### the kernel's push capture (the tag's push writes it last)
STANDARD = {'propext', 'Classical.choice', 'Quot.sound'}

# ### the table's foot, fixed here and read by tools/b872_table.py (b869's form)
FOOT_TABLE = "### ### **THE TABLE READER: ROWS {rows} ; BESIDE {beside} {verdict}.**"
RX_TABLE = r'### ### \*\*THE TABLE READER: ROWS (\d+) ; BESIDE (data/b\d{3}_deposited_beside_inside\.txt) (EQUAL|DIFFERS[^*]*)\.\*\*'

RX_ROUTE = (r'(?m)^### ### \*\*THE ROUTE CHECK: theorems (\d+) in (\d+) files \((\d+) not at this commit\) ; \(R1\) (\S+) ; \(R2\) (\S+) ; '
            r'\(R3\) (\S+) ; \(R4\) (\S+) ; \(R5\) ([A-Z ]+?) ; AS THE EXPECTATIONS NAME \(N6\): (YES|NO)\.\*\*$')
RX_DIFFER = r'(?m)^## THE VERDICT: (NO FILE DIFFERS BEYOND THE ALLOWANCE|A FILE DIFFERS BEYOND THE ALLOWANCE)[^\n]*?(?: AT ([0-9a-f]{8}))? \(\(R482\)\(5\)\(b\)\)$'
RX_STMT = r'(?m)^### ### \*\*THE STATEMENTS BANK: FILES (\d+) ; DECLARATIONS (\d+) ; CITABLE ITEMS (\d+), NAMES (\d+), NOT FOUND (\d+)'
RX_SOURCE = (r'(?m)^### ### \*\*RUN (\d+): (\S+) ; (AS \(5\)\(d\) WANTS: KERNEL, EXIT 0, COMPLETED UNDER THE HOLD, NOTHING RESTORED AND NO SAVE MADE'
             r'|NOT AS \(5\)\(d\) WANTS, \(5\)\(g\))\.\*\*$')
RX_BUILD = r'(?m)^## THE VERDICT (\S+) ; the build`s exit .* ; the run (\S+) min, the build (\S+) min ; the workflow at (\S+)$'
RX_RESTARTS = r'(?m)^## THE RESTARTS (\d+)'
RX_PRINTS = (r'(?m)^### ### \*\*THE TWO PRINTS: names (\d+) \(b871`s run\) and (\d+) \(this run\), in both (\d+), differing (\d+) ; \(5\)\(e\) '
             r'(AS WANTED: 2,925 THE SAME AND THE (\d+) NEW|NOT AS WANTED) ; CONTROLS (\d+) OF (\d+) AS WANTED\.\*\*$')
RX_TAG = r'(?m)^push_gated: DONE -- main and (1) tag\(s\) pushed and read back$'
RX_MAINRB = r'(?m)^push_gated: main read back at the remote: ([0-9a-f]{40})\s*$'
RX_SAVES = (r'(?m)^### ### \*\*THE SAVES: ENTRIES (\d+), ([\d.]+) MB ; THE SAVE UNDER MAIN AT MAIN`S HEAD [0-9a-f]{8}: (FOUND|NOT THERE) ; '
            r'NOTHING DELETED, NO SETTING CHANGED\.\*\*$')
RX_DECL = r'(?m)^  (?:theorem|def) (\S+) -- (\S+) :(\d+)-:\d+$'
CITED = ('plane_statement', 'control_on_plane', 'plane_with_control', 'plane_span', 'c23_off_primePow', 'control_weight_iff_mul',
         'control_weight_six', 'prime_term_alone')
CITED_C = ('half_lt_x0', 'zq_zero_right_of_line')   # ### group (c), built
CITED_D = ('threeWeight_high_values', 'threeWeight_high_beside_control')   # ### group (d), built

HEAD3 = ("Half the control's count of representations lies one third of the way from the class character's sequence to the field's, at "
         "every index. On the line through those two sequences the product rule at the pair 2, 3 holds at the two ends and at no other point. "
         "The field's arithmetic side and the control's differ in the prime term alone: the field's weight is 0 off the prime powers, the "
         "control's is not 0 at 6, and for the control's sequence that vanishing is equivalent to the product rule at every coprime pair.")
SENT = {   # ### (R482)[T](7), quoted
    'a': HEAD3 + " SIDE-explicit-formula stands at the tag v0.66, cut on a run from source.",
    'b_head': HEAD3,
    'b_tail': "The statements stand on the act's branch, read green by restored builds. No tag was cut.",
    'c_built': "The control's zero has real part greater than 1/2, in one statement.",
    'd_built': ("The weight of the three is 0 at 12, 16, 24 and 48, beside the control's 2 log 12, 2 log 2, 0 and −8 log 2 − 2 log 3, "
                "the last of them negative."),
}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    import b872_worklist as K
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read().replace('\r', '') if os.path.isfile(p) else None


def foot_of(t):
    """the bank's own foot: its last line opening '### ### '"""
    L = [l for l in (t or '').split(NL) if l.startswith('### ### ')]
    return L[-1] if L else ''


def planted(case):
    """the positive control: each foot composed in its writer's format with planted figures, read once by its needle; beside each a
    negative, the foot with one word changed, read by no needle"""
    rows = (
        ('route', '### ### **THE ROUTE CHECK: theorems 58 in 4 files (0 not at this commit) ; (R1) NO ; (R2) NO ; (R3) YES ; (R4) NO ; (R5) NO ; AS THE EXPECTATIONS NAME (N6): YES.**',
         RX_ROUTE, 8, 'YES', ('ROUTE CHECK', 'ROUTE READ')),
        ('differ', '## THE VERDICT: NO FILE DIFFERS BEYOND THE ALLOWANCE: THE RUN OF (5)(c) MAY BE SENT AT 244b880b ((R482)(5)(b))', RX_DIFFER, 1, '244b880b', ('THE VERDICT', 'THE VERDICTS')),
        ('statements', '### ### **THE STATEMENTS BANK: FILES 4 ; DECLARATIONS 60 ; CITABLE ITEMS 9, NAMES 13, NOT FOUND 0 ; ROUTE READINGS 1 OF 1 ;', RX_STMT, 4, '0', ('STATEMENTS BANK', 'STATEMENT BANK')),
        ('source', '### ### **RUN 53085742108: KERNEL ; AS (5)(d) WANTS: KERNEL, EXIT 0, COMPLETED UNDER THE HOLD, NOTHING RESTORED AND NO SAVE MADE.**', RX_SOURCE, 1, 'KERNEL', ('KERNEL ;', 'KERNEL ,')),
        ('prints', '### ### **THE TWO PRINTS: names 2925 (b871`s run) and 2983 (this run), in both 2925, differing 58 ; (5)(e) AS WANTED: 2,925 THE SAME AND THE 58 NEW ; CONTROLS 9 OF 9 AS WANTED.**', RX_PRINTS, 5, '58', ('TWO PRINTS', 'TWO FILES')),
        ('tag', 'push_gated: DONE -- main and 1 tag(s) pushed and read back', RX_TAG, None, '1', ('main and 1', 'main and 2')),
        ('saves', '### ### **THE SAVES: ENTRIES 47, 10400.2 MB ; THE SAVE UNDER MAIN AT MAIN`S HEAD 48e0b264: FOUND ; NOTHING DELETED, NO SETTING CHANGED.**', RX_SAVES, 0, '47', ('NOTHING DELETED', 'ONE DELETED')),
        ('table', FOOT_TABLE.format(rows=39, beside='data/b871_deposited_beside_inside.txt', verdict='DIFFERS AT ROWS 36'), RX_TABLE, 1, 'data/b871_deposited_beside_inside.txt', ('TABLE READER', 'TABLE READ')),
    )
    for name, foot, rx, k, want, (a, b) in rows:
        m = re.findall(rx, 'x\n' + foot + '\n')
        got = (m[0] if isinstance(m[0], str) else m[0][k]) if len(m) == 1 else None
        case(got == want, 'PLANTED: the %s foot read once by its needle, field %s %r (%d)' % (name, k, got, len(m)))
        case(a in foot and not re.findall(rx, foot.replace(a, b)), 'PLANTED (negative): the %s foot with %r for %r read by no needle' % (name, b, a))


def one_foot(case, bank, rx, what, last=False):
    """the needle read at the bank's own foot line, once; where the bank holds it more than once, at the foot line; last=True: the last hit
    (a capture that more than one push wrote, the last push its last lines)"""
    t = rd(bank)
    if t is None:
        case(False, '%s: %s NOT YET WRITTEN' % (what, bank))
        return None
    m = re.findall(rx, t)
    if len(m) == 1 or (last and m):
        case(True, '%s: its needle in %s found %d, the %s read' % (what, bank, len(m), 'last' if last else 'one'))
        return m[-1]
    mf = re.findall(rx, foot_of(t) + NL)
    if len(mf) == 1:
        case(True, '%s: its needle found %d times in %s, read at the bank`s own foot line' % (what, len(m), bank))
        return mf[0]
    case(False, '%s: its needle in %s found %d times, %d at its foot' % (what, bank, len(m), len(mf)))
    return None


def read_rows():
    R = json.load(io.open(os.path.join(D, 'b872_dispatch_rows.json'), encoding='utf-8'))
    return dict((str(r.get('run')), r) for r in R if r.get('kind') == 'read')


def own(case):
    TXB = rd('b872_texts.txt')
    TX = TXB.split(NL)
    case(sha(open(os.path.join(D, 'b872_texts.txt'), 'rb').read()).startswith(TEXTS_SHA), 'b872`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[L1_AT - 2].startswith('---- [L]') and TX[L1_AT - 1].startswith(L1_HEAD) and TX[L1_AT].startswith('---- end [L]'),
         'b872`s block [L] at :%d to :%d, [L1] at :%d' % (L1_AT - 1, L1_AT + 1, L1_AT))
    ro = one_foot(case, 'b872_route_check.txt', RX_ROUTE, 'the route check, (5)(a)')
    di = one_foot(case, 'b872_files_differ.txt', RX_DIFFER, 'the files differing, (5)(b)')
    stt = one_foot(case, 'b872_statements.txt', RX_STMT, 'the bank of statements, (6)(a)')
    so = one_foot(case, 'b872_source_build.txt', RX_SOURCE, 'the run from source, (5)(c), (d)')
    bu = one_foot(case, 'b872_source_build.txt', RX_BUILD, 'the run from source`s minutes')
    rs = one_foot(case, 'b872_source_build.txt', RX_RESTARTS, 'the run from source`s restarts')
    pr = one_foot(case, 'b872_print_comparison.txt', RX_PRINTS, 'the comparison, (5)(e)')
    sv = one_foot(case, 'b872_saves.txt', RX_SAVES, 'the saves read again, (6)(b)')
    st = rd('b872_saves.txt') or ''
    case(len(re.findall(RX_SAVES, st)) == 2, 'the saves bank holds two readings, step zero`s and (6)(b)`s (%d)' % len(re.findall(RX_SAVES, st)))
    tg = one_foot(case, KCAP, RX_TAG, 'the tag`s push, (5)(f)', last=True)
    mrb = one_foot(case, KCAP, RX_MAINRB, 'main read back, (5)(f)', last=True)
    if not all((ro, di, stt, so, sv)):
        return [], None
    S = rd('b872_statements.txt') or ''
    decl = dict((n, (f.rsplit('/', 1)[-1], ln)) for n, f, ln in re.findall(RX_DECL, S))
    allc = CITED + CITED_C + CITED_D
    case(all(n in decl for n in allc), 'the %d cited statements found in the bank of statements (%d of %d)' % (len(allc), sum(1 for n in allc if n in decl), len(allc)))
    nm = lambda ns: ' ; '.join('`%s` (%s :%s)' % (n, decl[n][0], decl[n][1]) for n in ns if n in decl)   # noqa: E731
    names = nm(CITED)
    R = read_rows()
    fig_src = 'run %s, %s, the build %s min in a run of %s, restarts %s' % (so[0], so[1], bu[2] if bu else '-', bu[1] if bu else '-', rs if rs else '-')
    head = ("THE SEAT'S DISPOSITIONS FROM THE BANKS: the build's target, groups (4)(a) and (4)(b), and groups (4)(c) and (4)(d) read green by restored builds "
            "(relay `data/b872_dispatch_rows.json`); the statements %s, read at %s (`data/b872_statements.txt`, files %s, declarations %s); the route "
            "check (R1) %s, (R2) %s, (R3) %s, (R4) %s, (R5) %s (`data/b872_route_check.txt`); the files differing from v0.65 %s (`data/b872_files_differ.txt`); "
            "the run from source %s (`data/b872_source_build.txt`)" % (
                names, TIP, stt[0], stt[1], ro[3], ro[4], ro[5], ro[6], ro[7], 'none beyond the allowance' if di[0].startswith('NO FILE') else 'BEYOND THE ALLOWANCE', fig_src))
    if pr:
        head += '; the prints, names in both %s, differing %s, %s (`data/b872_print_comparison.txt`)' % (pr[2], pr[3], pr[4])
    head += '; the saves read again, %s entries, %s MB, the save under main %s (`data/b872_saves.txt`)' % (sv[0], sv[1], sv[2])
    good_run = so[2].startswith('AS (5)(d) WANTS')
    good_pr = bool(pr) and pr[4].startswith('AS WANTED')
    good_ro = ro[8] == 'YES'
    good_tag = bool(tg) and bool(mrb) and mrb.startswith(TIP)
    groups = (' Group (4)(c), the box, BUILT: "%s" (%s) Group (4)(d), the weights at 12, 16, 24 and 48, BUILT: "%s" (%s)' % (
        SENT['c_built'], nm(CITED_C), SENT['d_built'], nm(CITED_D)))
    if good_run and good_pr and good_ro and good_tag:
        out = 'a'
        tail = '; the tag %s at %s, main brought forward from %s to %s. "%s"%s' % (TAG, TIP, MAIN_BEFORE, mrb[:8], SENT['a'], groups)
    else:
        out = 'b'
        cause = ('the run stopped at its cap, broke or did not return by its hour (%s)' % so[2] if not good_run else
                 'the comparison read %s' % (pr[4] if pr else 'NOT WRITTEN') if not good_pr else
                 'the route check read other than wanted (N5 %s)' % ro[8] if not good_ro else
                 'main could not be brought forward, or the tag was not pushed and read back')
        tail = '. "%s" "%s" The cause: %s.%s' % (SENT['b_head'], SENT['b_tail'], cause, groups)
    F1 = ' ' + head + tail + ' ' + CLAUSE
    return [('L1', L1_AT, TX[L1_AT - 1].rstrip() + F1 + ' (relay `data/b872_texts.txt` :%d)' % L1_AT)], out


def run_own(how):
    import b872_worklist as K
    import hostmask as HM
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    planted(case)
    paras, out = own(case)
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    OL = ot.decode('utf-8').split(NL)
    case(ot.count(b'\n') == OT_END and OL[OT_END - 1].startswith(OT_LAST), 'OPEN_TRAILS.md ends at :%d with b871`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R482)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R482)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b871`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count(CLAUSE) == 1, 'one paragraph, [L1], the clause of (9) once in it')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    case(not re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', add) and '@' not in add, 'no identifier of a person`s form and no address in what is appended')
    # ### b872: (15) names the corners by their names and writes no numeral of them; the control reads a numeral beside a corner's name
    case(not re.search(r'(?<![A-Za-z])[xy][01]\s*(?::=|=|<|>|≤|≥)\s*[-−(]?\s*\d', add) and not re.search(r'\d\s*(?:<|>|≤|≥)\s*[xy][01](?![A-Za-z0-9])', add),
         'no numeral of the box beside a corner`s name in what is appended ((15))')
    case(bool(re.search(r'(?<![A-Za-z])[xy][01]\s*(?::=|=|<|>|≤|≥)\s*[-−(]?\s*\d', 'x' + '0 := 1')), 'PLANTED: a numeral set beside a corner`s name is found')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b872 -- (R482)(9): THIS ACT`S LEDGER LINE FOR OPEN_TRAILS.md, mode own, %s (%s) ; THE OUTCOME OF (7): %s' % (
        how, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), '(%s)' % out if out else 'NOT YET SET'))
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
        print('### ### **LEDGER LINES %d ; THE OUTCOME (%s) ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (len(paras), out, good, len(ctl)))
        return 0
    p = os.path.join(K.PP, OT)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    eq = open(p, 'rb').read() == new
    n1 = ot.count(b'\n') + 2
    rows = [dict(key='L1', texts_line=L1_AT, ot_line=n1, sha=sha(paras[0][2])[:16], outcome=out)]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b872 -- (R482)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b872_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before ; %d bytes, sha256 %s after ; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### one line, [L1] of block [L] ((R482)(9)) ; the outcome of (7)(%s) ; REGISTRY.md, ERRATA.md, FINDINGS.md and BIBLIOGRAPHY.md not written.' % out, '']
    bank += ["  [%s] b872`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; THE OUTCOME (7)(%s) ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, out, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b872_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b872_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b872', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq, outcome=out), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
