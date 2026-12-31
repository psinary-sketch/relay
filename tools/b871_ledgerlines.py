"""tools/b871_ledgerlines.py -- b871, (R481)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md, ITS OUTCOME IN THE WORDS OF (7).

b871's own, WRITTEN WHOLE for this act at component 5 ((R481)(2)(iu): "THE PAGE OF THE CLOSE TOOL AND THE FEET OF THE LEDGER-LINES TOOL ARE SET
FROM THIS RULING'S OWN LINES, WRITTEN WHOLE ... and no line of a tools act's page is left standing in them"), in the form of b870's tool as
carried (data/b871_carry_ledgerlines.txt): the line of block [L] cut from the texts at their banked bytes, the seat's dispositions read from
this act's banks by needles each anchored to its bank's own foot line, the file read at the papers' HEAD, the controls with a planted negative,
one append, the read back and its bank. EVERY FOOT AND NEEDLE BELOW IS THIS ACT'S: the route check of (5)(a) (tools/b871_route_check.py), the
files differing of (5)(b) (tools/b871_prints.py), the bank of statements of (6)(a) (tools/b871_statements.py), the run from source of (5)(c),
(d) (tools/b871_source_build.py), the comparison of (5)(e) (tools/b871_print_comparison.py), the tag and main of (5)(f) (the kernel's push
capture by tools/push_gated.sh), and the saves read again of (6)(b) (tools/b871_saves.py).

THE OUTCOME is chosen from those feet by (7) and [T](9): (a) where the run reads as (5)(d) wants, the comparison as (5)(e) wants, the route
check as the expectations name, and the tag was pushed with main read back at the commit; else (b), with the cause in the bank's own words.
Each sentence is [T](9)'s own, quoted, with the names and figures it asks beside it from the banks; beside it one sentence for each of the
groups (4)(c) to (4)(e) and one for the comment mend.

  python -X utf8 -I -u tools/b871_ledgerlines.py own dry|write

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
OT_END = 21086   # ### b871: OPEN_TRAILS ends with b870's [L1] at :21086 (read at the papers' HEAD bac49b90, component 5)
OT_LAST = "[L1] THE KERNEL'S WORKFLOW GIVES A RUN FROM SOURCE THE MEANS TO SAVE ITS BUILD"   # ### b870's [L1]
TEXTS_SHA = 'b7f311e67080e150'   # ### b871's texts (data/b871_texts.txt, 36529 bytes)
L1_AT = 23       # ### [L1] at data/b871_texts.txt :23, block [L] from :22 to :24
L1_HEAD = "[L1] THE THREE CLASS CHARACTERS OF THE FIELD OF DISCRIMINANT −23 UNDER ONE CRITERION, BESIDE THE CONTROL"
CLAUSE = 'Entered under `(R481)`(9).'
TIP = '48e0b264'          # ### the commit to be tagged
TAG = 'v0.65'
MAIN_BEFORE = '8228e207'
KCAP = 'b871_SIDE-explicit-formula_push-b871-three_push_out.txt'   # ### the kernel's push capture (the tag's push writes it last)
STANDARD = {'propext', 'Classical.choice', 'Quot.sound'}

# ### the table's foot, fixed here and read by tools/b871_table.py (b869's form)
FOOT_TABLE = "### ### **THE TABLE READER: ROWS {rows} ; BESIDE {beside} {verdict}.**"
RX_TABLE = r'### ### \*\*THE TABLE READER: ROWS (\d+) ; BESIDE (data/b\d{3}_deposited_beside_inside\.txt) (EQUAL|DIFFERS[^*]*)\.\*\*'

RX_ROUTE = (r'(?m)^### ### \*\*THE ROUTE CHECK: theorems (\d+) in (\d+) files \((\d+) not at this commit\) ; \(R1\) (\S+) ; \(R2\) (\S+) ; '
            r'\(R3\) (\S+) ; \(R4\) (\S+) ; \(R5\) ([A-Z ]+?) ; AS THE EXPECTATIONS NAME \(N5\): (YES|NO)\.\*\*$')
RX_DIFFER = r'(?m)^## THE VERDICT: (NO FILE DIFFERS BEYOND THE ALLOWANCE|A FILE DIFFERS BEYOND THE ALLOWANCE)[^\n]*?(?: AT ([0-9a-f]{8}))? \(\(R481\)\(5\)\(b\)\)$'
RX_STMT = r'(?m)^### ### \*\*THE STATEMENTS BANK: FILES (\d+) ; DECLARATIONS (\d+) ; CITABLE ITEMS (\d+), NAMES (\d+), NOT FOUND (\d+)'
RX_SOURCE = (r'(?m)^### ### \*\*RUN (\d+): (\S+) ; (AS \(5\)\(d\) WANTS: KERNEL, EXIT 0, COMPLETED UNDER THE HOLD, NOTHING RESTORED AND NO SAVE MADE'
             r'|NOT AS \(5\)\(d\) WANTS, \(5\)\(g\))\.\*\*$')
RX_BUILD = r'(?m)^## THE VERDICT (\S+) ; the build`s exit .* ; the run (\S+) min, the build (\S+) min ; the workflow at (\S+)$'
RX_RESTARTS = r'(?m)^## THE RESTARTS (\d+)'
RX_PRINTS = (r'(?m)^### ### \*\*THE TWO PRINTS: names (\d+) \(b870`s run\) and (\d+) \(this run\), in both (\d+), differing (\d+) ; \(5\)\(e\) '
             r'(AS WANTED: 2,867 THE SAME AND THE (\d+) NEW|NOT AS WANTED) ; CONTROLS (\d+) OF (\d+) AS WANTED\.\*\*$')
RX_TAG = r'(?m)^push_gated: DONE -- main and (1) tag\(s\) pushed and read back$'
RX_MAINRB = r'(?m)^push_gated: main read back at the remote: ([0-9a-f]{40})\s*$'
RX_SAVES = r'(?m)^### ### \*\*THE SAVES: ENTRIES (\d+), ([\d.]+) MB ; THE SAVE UNDER MAIN: (FOUND|NOT THERE) ; NOTHING DELETED, NO SETTING CHANGED\.\*\*$'
RX_DECL = r'(?m)^  (?:theorem|def) (\S+) -- (\S+) :(\d+)-:\d+$'
CITED = ('famJoin_productLemma', 'threeConfig_mult_two', 'three_explicitFormula', 'three_criterion', 'three_beside_control')

SENT = {   # ### [T](9), quoted
    'a': ("The field's configuration and the class character's, taken twice, stand summed as one configuration of the family. Its zero side "
          "is at least 0 on the test class exactly when the Riemann Hypothesis, the Generalized Hypothesis at the quadratic character modulo "
          "23 and the Hypothesis for the class character's function all hold, and that equivalence stands in one theorem with the control's "
          "verdict, where the same inequality at the control's weights is false. The equivalence proves neither of its sides. "
          "SIDE-explicit-formula stands at the tag v0.65, cut on a run from source."),
    'b_head': ("The field's configuration and the class character's, taken twice, stand summed as one configuration of the family. Its zero "
               "side is at least 0 on the test class exactly when the Riemann Hypothesis, the Generalized Hypothesis at the quadratic character "
               "modulo 23 and the Hypothesis for the class character's function all hold, and that equivalence stands in one theorem with the "
               "control's verdict, where the same inequality at the control's weights is false. The equivalence proves neither of its sides."),
    'b_tail': "The statements stand on the act's branch, read green by restored builds. No tag was cut.",
    'c_built': ("At 2, 3, 4, 6 and 8 the weight of the three is 0, 0, 0, 0 and 6 log 2, beside the control's 0, 0, 2 log 2, 2 log 6 and "
                "6 log 2: the two differ at 4 and at 6."),
}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    import b871_worklist as K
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
        ('route', '### ### **THE ROUTE CHECK: theorems 58 in 3 files (2 not at this commit) ; (R1) NO ; (R2) NO ; (R3) YES ; (R4) NO ; (R5) NOT AT THIS COMMIT ; AS THE EXPECTATIONS NAME (N5): YES.**',
         RX_ROUTE, 8, 'YES', ('ROUTE CHECK', 'ROUTE READ')),
        ('differ', '## THE VERDICT: NO FILE DIFFERS BEYOND THE ALLOWANCE: THE RUN OF (5)(c) MAY BE SENT AT 48e0b264 ((R481)(5)(b))', RX_DIFFER, 1, '48e0b264', ('THE VERDICT', 'THE VERDICTS')),
        ('statements', '### ### **THE STATEMENTS BANK: FILES 3 ; DECLARATIONS 64 ; CITABLE ITEMS 10, NAMES 19, NOT FOUND 0 ; ROUTE READINGS 1 OF 1 ;', RX_STMT, 4, '0', ('STATEMENTS BANK', 'STATEMENT BANK')),
        ('source', '### ### **RUN 53019243575: KERNEL ; AS (5)(d) WANTS: KERNEL, EXIT 0, COMPLETED UNDER THE HOLD, NOTHING RESTORED AND NO SAVE MADE.**', RX_SOURCE, 1, 'KERNEL', ('KERNEL ;', 'KERNEL ,')),
        ('prints', '### ### **THE TWO PRINTS: names 2867 (b870`s run) and 2925 (this run), in both 2867, differing 58 ; (5)(e) AS WANTED: 2,867 THE SAME AND THE 58 NEW ; CONTROLS 9 OF 9 AS WANTED.**', RX_PRINTS, 5, '58', ('TWO PRINTS', 'TWO FILES')),
        ('tag', 'push_gated: DONE -- main and 1 tag(s) pushed and read back', RX_TAG, None, '1', ('main and 1', 'main and 2')),
        ('saves', '### ### **THE SAVES: ENTRIES 47, 10400.2 MB ; THE SAVE UNDER MAIN: FOUND ; NOTHING DELETED, NO SETTING CHANGED.**', RX_SAVES, 0, '47', ('NOTHING DELETED', 'ONE DELETED')),
        ('table', FOOT_TABLE.format(rows=39, beside='data/b869_deposited_beside_inside.txt', verdict='DIFFERS AT ROWS 36'), RX_TABLE, 1, 'data/b869_deposited_beside_inside.txt', ('TABLE READER', 'TABLE READ')),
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
    R = json.load(io.open(os.path.join(D, 'b871_dispatch_rows.json'), encoding='utf-8'))
    return dict((str(r.get('run')), r) for r in R if r.get('kind') == 'read')


def own(case):
    TXB = rd('b871_texts.txt')
    TX = TXB.split(NL)
    case(sha(open(os.path.join(D, 'b871_texts.txt'), 'rb').read()).startswith(TEXTS_SHA), 'b871`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[L1_AT - 2].startswith('---- [L]') and TX[L1_AT - 1].startswith(L1_HEAD) and TX[L1_AT].startswith('---- end [L]'),
         'b871`s block [L] at :%d to :%d, [L1] at :%d' % (L1_AT - 1, L1_AT + 1, L1_AT))
    ro = one_foot(case, 'b871_route_check.txt', RX_ROUTE, 'the route check, (5)(a)')
    di = one_foot(case, 'b871_files_differ.txt', RX_DIFFER, 'the files differing, (5)(b)')
    stt = one_foot(case, 'b871_statements.txt', RX_STMT, 'the bank of statements, (6)(a)')
    so = one_foot(case, 'b871_source_build.txt', RX_SOURCE, 'the run from source, (5)(c), (d)')
    bu = one_foot(case, 'b871_source_build.txt', RX_BUILD, 'the run from source`s minutes')
    rs = one_foot(case, 'b871_source_build.txt', RX_RESTARTS, 'the run from source`s restarts')
    pr = one_foot(case, 'b871_print_comparison.txt', RX_PRINTS, 'the comparison, (5)(e)')
    sv = one_foot(case, 'b871_saves.txt', RX_SAVES, 'the saves read again, (6)(b)')
    st = rd('b871_saves.txt') or ''
    case(len(re.findall(RX_SAVES, st)) == 3, 'the saves bank holds three readings, the first, the mended and (6)(b)`s (%d)' % len(re.findall(RX_SAVES, st)))
    tg = one_foot(case, KCAP, RX_TAG, 'the tag`s push, (5)(f)', last=True)
    mrb = one_foot(case, KCAP, RX_MAINRB, 'main read back, (5)(f)', last=True)
    if not all((ro, di, stt, so, sv)):
        return [], None
    S = rd('b871_statements.txt') or ''
    decl = dict((n, (f.rsplit('/', 1)[-1], ln)) for n, f, ln in re.findall(RX_DECL, S))
    case(all(n in decl for n in CITED), 'the five cited statements found in the bank of statements (%d of %d)' % (sum(1 for n in CITED if n in decl), len(CITED)))
    names = ' ; '.join('`%s` (%s :%s)' % (n, decl[n][0], decl[n][1]) for n in CITED if n in decl)
    R = read_rows()
    src = R.get(so[0], {})
    fig_src = 'run %s, %s, the build %s min in a run of %s, restarts %s' % (so[0], so[1], bu[2] if bu else '-', bu[1] if bu else '-', rs if rs else '-')
    head = ("THE SEAT'S DISPOSITIONS FROM THE BANKS: the build's target, groups (4)(a) and (4)(b), and group (4)(c) read green by restored builds "
            "(relay `data/b871_dispatch_rows.json`); the statements %s, read at %s (`data/b871_statements.txt`, files %s, declarations %s); the route "
            "check (R1) %s, (R2) %s, (R3) %s, (R4) %s, (R5) %s (`data/b871_route_check.txt`); the files differing from v0.64 %s (`data/b871_files_differ.txt`); "
            "the run from source %s (`data/b871_source_build.txt`)" % (
                names, TIP, stt[0], stt[1], ro[3], ro[4], ro[5], ro[6], ro[7], 'none beyond the allowance' if di[0].startswith('NO FILE') else 'BEYOND THE ALLOWANCE', fig_src))
    if pr:
        head += '; the prints, names in both %s, differing %s, %s (`data/b871_print_comparison.txt`)' % (pr[2], pr[3], pr[4])
    head += '; the saves read again, %s entries, %s MB, the save under main %s (`data/b871_saves.txt`)' % (sv[0], sv[1], sv[2])
    good_run = so[2].startswith('AS (5)(d) WANTS')
    good_pr = bool(pr) and pr[4].startswith('AS WANTED')
    good_ro = ro[8] == 'YES'
    good_tag = bool(tg) and bool(mrb) and mrb.startswith(TIP)
    groups = (' Group (4)(c), BUILT: "%s" Group (4)(d), the box, NOT BEGUN, the hour of (3)(c) having come. Group (4)(e), NOT BEGUN, likewise. '
              'THE COMMENT MEND of Schema/ZQ/Family.lean at :17, :19, :20, :150 and :151: MADE, at %s.' % (SENT['c_built'], TIP))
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
    return [('L1', L1_AT, TX[L1_AT - 1].rstrip() + F1 + ' (relay `data/b871_texts.txt` :%d)' % L1_AT)], out


def run_own(how):
    import b871_worklist as K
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
    case(ot.count(b'\n') == OT_END and OL[OT_END - 1].startswith(OT_LAST), 'OPEN_TRAILS.md ends at :%d with b870`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R481)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R481)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b870`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count(CLAUSE) == 1, 'one paragraph, [L1], the clause of (9) once in it')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    case(not re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', add) and '@' not in add, 'no identifier of a person`s form and no address in what is appended')
    case('x0' not in add and 'x1' not in add and 'y0' not in add and 'y1' not in add, 'no corner of the box named in what is appended ((15))')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b871 -- (R481)(9): THIS ACT`S LEDGER LINE FOR OPEN_TRAILS.md, mode own, %s (%s) ; THE OUTCOME OF (7): %s' % (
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
    bank = ['b871 -- (R481)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b871_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before ; %d bytes, sha256 %s after ; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### one line, [L1] of block [L] ((R481)(9)) ; the outcome of (7)(%s) ; REGISTRY.md, ERRATA.md, FINDINGS.md and BIBLIOGRAPHY.md not written.' % out, '']
    bank += ["  [%s] b871`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; THE OUTCOME (7)(%s) ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, out, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b871_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b871_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b871', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq, outcome=out), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
