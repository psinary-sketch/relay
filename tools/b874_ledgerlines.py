"""tools/b874_ledgerlines.py -- b874, (R484)(9): THIS ACT'S LEDGER LINES, [L1] TO OPEN_TRAILS.md WITH ITS OUTCOME IN THE WORDS OF (7),
AND [L2] TO BIBLIOGRAPHY.md, ONE ROW AFTER THE LAST ROW OF ITS TABLE, AS THE RULING GIVES IT.

b874's own, WRITTEN WHOLE at component 4 from (R484)'s own lines ((R484)(2)(ja): "THE PAGE OF THE CLOSE TOOL AND THE FEET OF THE
LEDGER-LINES TOOL ARE SET FROM THIS RULING'S OWN LINES, WRITTEN WHOLE, in the form of b873's page, and no line of b873's own outcome is left
standing in them"), in the form of b873's tool as carried: the lines of block [L] cut from the texts at their banked bytes, the seat's
dispositions read from this act's banks by needles each anchored to its bank's own foot line, the files read at the papers' HEAD, the
controls with a planted negative, one write of each file, the read back and its bank. EVERY FOOT AND NEEDLE BELOW IS THIS ACT'S: the route
check of (5)(a) (tools/b874_route_check.py), the files differing of (5)(b) (tools/b874_prints.py), the bank of statements of (6)(a)
(tools/b874_statements.py), the read of the fields of (6)(c) (tools/b874_field_use.py), the table of the rows of (6)(d)
(tools/b874_drops_table.py), the run from source of (5)(c), (d) (tools/b874_source_build.py), the comparison of (5)(e)
(tools/b874_print_comparison.py), the tag and main of (5)(f) (the kernel's push capture by tools/push_gated.sh), and the saves read again of
(6)(b) (tools/b874_saves.py).

THE OUTCOME is chosen from those feet by (7) and [T](7): (a) where the run reads as (5)(d) wants, the comparison as (5)(e) wants, the route
check as the expectations name, and the tag was pushed with main read back at the commit; else (b), with the cause in the bank's own words.
Each sentence is [T](7)'s own, quoted, with the names and figures it asks beside it from the banks; beside it one sentence for each of the
groups (4)(c) and (4)(d), NOT BEGUN at this act (data/b874_events.txt (27)). [L1] at the texts' :22, [L2] at :23; OPEN_TRAILS.md ends at
:21090 with b873's [L1] and BIBLIOGRAPHY.md at :543 with the last row of its table (§18), each read at the papers' HEAD b9cb3799.

  python -X utf8 -I -u tools/b874_ledgerlines.py own dry|write

No identifier or host form in what it writes; no value of a function and no zero, no numeral of the box and none of the toy point ((15));
no git write; nothing fetched. REGISTRY.md, ERRATA.md and FINDINGS.md are not written ((9)).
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
BIB = 'BIBLIOGRAPHY.md'
D = os.path.join(RELAY, 'data')
OT_END = 21090   # ### OPEN_TRAILS ends with b873's [L1] at :21090 (read at the papers' HEAD b9cb3799, b874 component 4)
OT_LAST = "[L1] THE CONTROL ON THE LINE BETWEEN THE FIELD'S SEQUENCE AND THE CLASS CHARACTER'S"   # ### b873's [L1]
BIB_END = 543    # ### BIBLIOGRAPHY ends with the last row of its table, §18's, at :543 (read at b9cb3799)
BIB_LAST = '| `2612.13303` |'
TEXTS_SHA = '91109fc4d0784e01'   # ### b874's texts (data/b874_texts.txt, 29249 bytes)
L1_AT, L2_AT = 22, 23   # ### block [L] from :21 to :24, [L1] at :22 and [L2] at :23
L1_HEAD = '[L1] THE TABLE OF DROPPED HYPOTHESES OF THE CRITERION OVER CONFIGURATIONS, TAKEN UP AGAIN'
L2_HEAD = '[L2] | `LMFDB-23.1.b` |'
L2_KEY = '`LMFDB-23.1.b`'
CLAUSE = 'Entered under `(R484)`(9).'
TIP = 'e3c0ed39'          # ### the commit to be tagged, the head of push-b874-line (group (b))
TAG = 'v0.67'
MAIN_BEFORE = '244b880b'  # ### main as b873 left it, v0.66
KCAP = 'b874_SIDE-explicit-formula_push-b874-line_push_out.txt'   # ### the kernel's push capture (the tag's push writes it last)

# ### the table's foot, fixed here and read by tools/b874_table.py (b869's form)
FOOT_TABLE = "### ### **THE TABLE READER: ROWS {rows} ; BESIDE {beside} {verdict}.**"
RX_TABLE = r'### ### \*\*THE TABLE READER: ROWS (\d+) ; BESIDE (data/b\d{3}_deposited_beside_inside\.txt) (EQUAL|DIFFERS[^*]*)\.\*\*'

RX_ROUTE = (r'(?m)^### ### \*\*THE ROUTE CHECK: theorems (\d+) in (\d+) files \((\d+) not at this commit\) ; \(R1\) (\S+) ; \(R2\) (\S+) ; '
            r'\(R3\) (\S+) ; \(R4\) (\S+) ; \(R5\) ([A-Z ]+?) ; AS THE EXPECTATIONS NAME \(N6\): (YES|NO)\.\*\*$')
RX_DIFFER = r'(?m)^## THE VERDICT: (NO FILE DIFFERS BEYOND THE ALLOWANCE|A FILE DIFFERS BEYOND THE ALLOWANCE)[^\n]*?(?: AT ([0-9a-f]{8}))? \(\(R484\)\(5\)\(b\)\)$'
RX_STMT = r'(?m)^### ### \*\*THE STATEMENTS BANK: FILES (\d+) ; DECLARATIONS (\d+) ; CITABLE ITEMS (\d+), NAMES (\d+), NOT FOUND (\d+)'
RX_DROPS = (r'(?m)^### ### \*\*THE TABLE AT ([0-9a-f]{8}): ROWS (\d+) ; WITNESS COMPILED (\d+) ; HOLDS WITHOUT IT, COMPILED (\d+) ; NOT DECIDED (\d+) ; '
            r'ROWS NOT AS WANTED (\d+) ; CONTROLS (\d+) OF (\d+) AS WANTED\.\*\*$')
RX_FIELD = (r'(?m)^### ### \*\*THE FIELD-USE READ AT ([0-9a-f]{8}): READS \(BY THE CONVERSE, BY THE FORWARD HALF\) strip (\d+) \((\d+), (\d+) ; strict (\d+), (\d+)\) ; '
            r'reflect_mem (\d+) \((\d+), (\d+) ; strict (\d+), (\d+)\) ; mult_reflect (\d+) \((\d+), (\d+) ; strict (\d+), (\d+)\) ; '
            r'count (\d+) \((\d+), (\d+) ; strict (\d+), (\d+)\) ; one_le_mult \d+ \(\d+, \d+ ; strict \d+, \d+\) ; '
            r'finite_window \d+ \(\d+, \d+ ; strict \d+, \d+\) ; CONTROLS (\d+) OF (\d+) AS WANTED\.\*\*$')   # ### mended at its first dry: each count holds a ` ; ` of its own
RX_SOURCE = (r'(?m)^### ### \*\*RUN (\d+): (\S+) ; (AS \(5\)\(d\) WANTS: KERNEL, EXIT 0, COMPLETED UNDER THE HOLD, NOTHING RESTORED AND NO SAVE MADE'
             r'|NOT AS \(5\)\(d\) WANTS, \(5\)\(g\))\.\*\*$')
RX_BUILD = r'(?m)^## THE VERDICT (\S+) ; the build`s exit .* ; the run (\S+) min, the build (\S+) min ; the workflow at (\S+)$'
RX_RESTARTS = r'(?m)^## THE RESTARTS (\d+)'
RX_PRINTS = (r'(?m)^### ### \*\*THE TWO PRINTS: names (\d+) \(b873`s run\) and (\d+) \(this run\), in both (\d+), differing (\d+) ; \(5\)\(e\) '
             r'(AS WANTED: 2,983 THE SAME AND THE (\d+) NEW|NOT AS WANTED) ; CONTROLS (\d+) OF (\d+) AS WANTED\.\*\*$')
RX_TAG = r'(?m)^push_gated: DONE -- main and (1) tag\(s\) pushed and read back$'
RX_MAINRB = r'(?m)^push_gated: main read back at the remote: ([0-9a-f]{40})\s*$'
RX_SAVES = (r'(?m)^### ### \*\*THE SAVES: ENTRIES (\d+), ([\d.]+) MB ; THE SAVE UNDER MAIN AT ([0-9a-f]{8}): (FOUND|NOT THERE) ; '
            r'UNDER MAIN AT MAIN`S HEAD ([0-9a-f]{8}): (FOUND|NOT THERE) ; NOTHING DELETED, NO SETTING CHANGED\.\*\*$')
RX_DECL = r'(?m)^  (?:theorem|def) (\S+) -- (\S+) :(\d+)-:\d+$'
CITED = ('cfgCount', 'hcount_iff_cfgCount', 'drop_one_le_mult_witness', 'drop_K1_holds_allTests')

HEAD3 = ("The local count of a configuration is a statement about its carrier and its multiplicity alone. With the multiplicity allowed to be "
         "0, a configuration off the line meets every other hypothesis of the criterion and positivity holds at it: the bound 1 ≤ mult is "
         "sharp. With the explicit formula given at every test, the criterion holds over the test class with evenness removed: evenness of "
         "the test and the formula's clause of evenness are one hypothesis.")
SENT = {   # ### (R484)[T](7), quoted
    'a': HEAD3 + " SIDE-explicit-formula stands at the tag v0.67, cut on a run from source.",
    'b_head': HEAD3,
    'b_tail': "The statements stand on the act's branch, read green by restored builds. No tag was cut.",
    'c_built': "Where the formula binds even tests, a configuration on the line has a negative arithmetic side at a test h ⋆ h̃ that is not even.",
    'd_built': ("Without finite windows the structure admits the whole strip as a carrier, over which the zero side is no sum and the formula "
                "holds by the value given to a sum that does not converge."),
}
GROUPS_CD = (' Group (4)(c), the witness of (K1) where the formula binds even tests: NOT BEGUN ((3)(c), no miss; relay `data/b874_events.txt` (27)).'
             ' Group (4)(d), the witness of finite_window: NOT BEGUN ((3)(c), no miss; the same).')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    import b874_worklist as K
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
        ('route', '### ### **THE ROUTE CHECK: theorems 14 in 2 files (2 not at this commit) ; (R1) NO ; (R2) YES ; (R3) YES ; (R4) YES ; (R5) NO ; AS THE EXPECTATIONS NAME (N6): YES.**',
         RX_ROUTE, 8, 'YES', ('ROUTE CHECK', 'ROUTE READ')),
        ('differ', '## THE VERDICT: NO FILE DIFFERS BEYOND THE ALLOWANCE: THE RUN OF (5)(c) MAY BE SENT AT e3c0ed39 ((R484)(5)(b))', RX_DIFFER, 1, 'e3c0ed39', ('THE VERDICT', 'THE VERDICTS')),
        ('statements', '### ### **THE STATEMENTS BANK: FILES 2 ; DECLARATIONS 22 ; CITABLE ITEMS 5, NAMES 6, NOT FOUND 0 ; ROUTE READINGS 1 OF 1 ;', RX_STMT, 4, '0', ('STATEMENTS BANK', 'STATEMENT BANK')),
        ('drops', '### ### **THE TABLE AT e3c0ed39: ROWS 12 ; WITNESS COMPILED 3 ; HOLDS WITHOUT IT, COMPILED 4 ; NOT DECIDED 5 ; ROWS NOT AS WANTED 0 ; CONTROLS 8 OF 8 AS WANTED.**',
         RX_DROPS, 4, '5', ('NOT DECIDED', 'UNDECIDED')),
        ('field', '### ### **THE FIELD-USE READ AT e3c0ed39: READS (BY THE CONVERSE, BY THE FORWARD HALF) strip 28 (4, 1 ; strict 3, 1) ; reflect_mem 23 (4, 1 ; strict 2, 1) ; '
                  'mult_reflect 17 (2, 1 ; strict 1, 1) ; count 12 (2, 0 ; strict 1, 0) ; one_le_mult 22 (2, 1 ; strict 2, 1) ; finite_window 54 (5, 1 ; strict 3, 1) ; CONTROLS 10 OF 10 AS WANTED.**',
         RX_FIELD, 9, '2', ('FIELD-USE', 'FIELD USE')),
        ('source', '### ### **RUN 53186145517: KERNEL ; AS (5)(d) WANTS: KERNEL, EXIT 0, COMPLETED UNDER THE HOLD, NOTHING RESTORED AND NO SAVE MADE.**', RX_SOURCE, 1, 'KERNEL', ('KERNEL ;', 'KERNEL ,')),
        ('prints', '### ### **THE TWO PRINTS: names 2983 (b873`s run) and 3005 (this run), in both 2983, differing 22 ; (5)(e) AS WANTED: 2,983 THE SAME AND THE 22 NEW ; CONTROLS 9 OF 9 AS WANTED.**', RX_PRINTS, 5, '22', ('TWO PRINTS', 'TWO FILES')),
        ('tag', 'push_gated: DONE -- main and 1 tag(s) pushed and read back', RX_TAG, None, '1', ('main and 1', 'main and 2')),
        ('saves', '### ### **THE SAVES: ENTRIES 33, 7300.1 MB ; THE SAVE UNDER MAIN AT 48e0b264: FOUND ; UNDER MAIN AT MAIN`S HEAD 244b880b: NOT THERE ; NOTHING DELETED, NO SETTING CHANGED.**',
         RX_SAVES, 0, '33', ('NOTHING DELETED', 'ONE DELETED')),
        ('table', FOOT_TABLE.format(rows=39, beside='data/b873_deposited_beside_inside.txt', verdict='DIFFERS AT ROWS 36'), RX_TABLE, 1, 'data/b873_deposited_beside_inside.txt', ('TABLE READER', 'TABLE READ')),
    )
    for name, foot, rx, k, want, (a, b) in rows:
        m = re.findall(rx, 'x\n' + foot + '\n')
        got = (m[0] if isinstance(m[0], str) else m[0][k]) if len(m) == 1 else None
        case(got == want, 'PLANTED: the %s foot read once by its needle, field %s %r (%d)' % (name, k, got, len(m)))
        case(a in foot and not re.findall(rx, foot.replace(a, b)), 'PLANTED (negative): the %s foot with %r for %r read by no needle' % (name, b, a))


def one_foot(case, bank, rx, what, last=False):
    """the needle read at the bank's own foot line, once; where the bank holds it more than once, at the foot line; last=True: the last hit
    (a capture or a bank that more than one reading wrote, the last its last lines)"""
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


def own(case):
    TXB = rd('b874_texts.txt')
    TX = TXB.split(NL)
    case(sha(open(os.path.join(D, 'b874_texts.txt'), 'rb').read()).startswith(TEXTS_SHA), 'b874`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[L1_AT - 2].startswith('---- [L]') and TX[L1_AT - 1].startswith(L1_HEAD) and TX[L2_AT - 1].startswith(L2_HEAD) and TX[L2_AT].startswith('---- end [L]'),
         'b874`s block [L] at :%d to :%d, [L1] at :%d, [L2] at :%d' % (L1_AT - 1, L2_AT + 1, L1_AT, L2_AT))
    ro = one_foot(case, 'b874_route_check.txt', RX_ROUTE, 'the route check, (5)(a)')
    di = one_foot(case, 'b874_files_differ.txt', RX_DIFFER, 'the files differing, (5)(b)')
    stt = one_foot(case, 'b874_statements.txt', RX_STMT, 'the bank of statements, (6)(a)')
    fu = one_foot(case, 'b874_field_use.txt', RX_FIELD, 'the read of the fields, (6)(c)')
    dt = one_foot(case, 'b874_drops_table.txt', RX_DROPS, 'the table of the rows, (6)(d)')
    so = one_foot(case, 'b874_source_build.txt', RX_SOURCE, 'the run from source, (5)(c), (d)')
    bu = one_foot(case, 'b874_source_build.txt', RX_BUILD, 'the run from source`s minutes')
    rs = one_foot(case, 'b874_source_build.txt', RX_RESTARTS, 'the run from source`s restarts')
    pr = one_foot(case, 'b874_print_comparison.txt', RX_PRINTS, 'the comparison, (5)(e)')
    sv = one_foot(case, 'b874_saves.txt', RX_SAVES, 'the saves read again, (6)(b)', last=True)
    st = rd('b874_saves.txt') or ''
    case(len(re.findall(RX_SAVES, st)) == 2, 'the saves bank holds two readings, step zero`s and (6)(b)`s (%d)' % len(re.findall(RX_SAVES, st)))
    tg = one_foot(case, KCAP, RX_TAG, 'the tag`s push, (5)(f)', last=True)
    mrb = one_foot(case, KCAP, RX_MAINRB, 'main read back, (5)(f)', last=True)
    l2 = TX[L2_AT - 1][len('[L2] '):].rstrip()
    case(l2.startswith('| ' + L2_KEY + ' |') and l2.endswith('|') and l2.count('`') % 2 == 0, '[L2] cut from the texts whole, a row of the table, its code spans closed')
    if not all((ro, di, stt, fu, dt, so, sv)):
        return [], None
    S = rd('b874_statements.txt') or ''
    decl = dict((n, (f.rsplit('/', 1)[-1], ln)) for n, f, ln in re.findall(RX_DECL, S))
    case(all(n in decl for n in CITED), 'the %d cited statements found in the bank of statements (%d of %d)' % (len(CITED), sum(1 for n in CITED if n in decl), len(CITED)))
    nm = lambda ns: ' ; '.join('`%s` (%s :%s)' % (n, decl[n][0], decl[n][1]) for n in ns if n in decl)   # noqa: E731
    fig_src = 'run %s, %s, the build %s min in a run of %s, restarts %s' % (so[0], so[1], bu[2] if bu else '-', bu[1] if bu else '-', rs if rs else '-')
    head = ("THE SEAT'S DISPOSITIONS FROM THE BANKS: the build's target, groups (4)(a) and (4)(b), read green by restored builds, each at its first "
            "dispatch (relay `data/b874_dispatch_rows.json`); the statements %s, read at %s (`data/b874_statements.txt`, files %s, declarations %s); "
            "the table of the rows at %s, rows %s: WITNESS COMPILED %s, HOLDS WITHOUT IT, COMPILED %s, NOT DECIDED %s (`data/b874_drops_table.txt`); "
            "where the converse uses each field that stays not decided, in the strict reading, the declarations h2_sign_cfg_imp_online calls that read it: "
            "strip %s, reflect_mem %s, mult_reflect %s, count %s (`data/b874_field_use.txt`); the route check (R1) %s, (R2) %s, (R3) %s, (R4) %s, (R5) %s "
            "(`data/b874_route_check.txt`); the files differing from v0.66 %s (`data/b874_files_differ.txt`); the run from source %s (`data/b874_source_build.txt`)" % (
                nm(CITED), TIP, stt[0], stt[1], dt[0], dt[1], dt[2], dt[3], dt[4], fu[4], fu[9], fu[14], fu[19],
                ro[3], ro[4], ro[5], ro[6], ro[7], 'none beyond the allowance' if di[0].startswith('NO FILE') else 'BEYOND THE ALLOWANCE', fig_src))
    if pr:
        head += '; the prints, names in both %s, differing %s, %s (`data/b874_print_comparison.txt`)' % (pr[2], pr[3], pr[4])
    head += '; the saves read again, %s entries, %s MB, the save under main at %s %s (`data/b874_saves.txt`)' % (sv[0], sv[1], sv[2], sv[3])
    good_run = so[2].startswith('AS (5)(d) WANTS')
    good_pr = bool(pr) and pr[4].startswith('AS WANTED')
    good_ro = ro[8] == 'YES'
    good_tag = bool(tg) and bool(mrb) and mrb.startswith(TIP)
    if good_run and good_pr and good_ro and good_tag:
        out = 'a'
        tail = '; the tag %s at %s, main brought forward from %s to %s. "%s"%s' % (TAG, TIP, MAIN_BEFORE, mrb[:8], SENT['a'], GROUPS_CD)
    else:
        out = 'b'
        cause = ('the run stopped at its cap, broke or did not return by its hour (%s)' % so[2] if not good_run else
                 'the comparison read %s' % (pr[4] if pr else 'NOT WRITTEN') if not good_pr else
                 'the route check read other than wanted (N6 %s)' % ro[8] if not good_ro else
                 'main could not be brought forward, or the tag was not pushed and read back')
        tail = '. "%s" "%s" The cause: %s.%s' % (SENT['b_head'], SENT['b_tail'], cause, GROUPS_CD)
    F1 = ' ' + head + tail + ' ' + CLAUSE
    return [('L1', L1_AT, TX[L1_AT - 1].rstrip() + F1 + ' (relay `data/b874_texts.txt` :%d)' % L1_AT), ('L2', L2_AT, l2)], out


def run_own(how):
    import b874_worklist as K
    import hostmask as HM
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    planted(case)
    paras, out = own(case)
    rc, ot = git('show', 'HEAD:%s' % OT)
    rc2, bib = git('show', 'HEAD:%s' % BIB)
    case(rc == 0 and open(os.path.join(K.PP, OT), 'rb').read() == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(rc2 == 0 and open(os.path.join(K.PP, BIB), 'rb').read() == bib, 'BIBLIOGRAPHY.md: its working file its blob at the papers` HEAD')
    OL = ot.decode('utf-8').split(NL)
    BL = bib.decode('utf-8').split(NL)
    case(ot.count(b'\n') == OT_END and OL[OT_END - 1].startswith(OT_LAST), 'OPEN_TRAILS.md ends at :%d with b873`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case(bib.count(b'\n') == BIB_END and BL[BIB_END - 1].startswith(BIB_LAST) and BL[BIB_END - 2].startswith('|:--|'),   # ### mended at its first dry: the separator at :542
         'BIBLIOGRAPHY.md ends at :%d with the last row of its last table (%d line ends)' % (BIB_END, bib.count(b'\n')))
    case('Entered under `(R484)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R484)(9)')
    case(L2_KEY not in bib.decode('utf-8'), 'BIBLIOGRAPHY.md holds no row of the key %s' % L2_KEY)
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b873`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 2 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count(CLAUSE) == 1 and paras[1][2].startswith('| ' + L2_KEY),
             'two lines, [L1] with the clause of (9) once in it, and [L2]')
    o_add = (NL + paras[0][2] + NL) if paras else ''
    b_add = (paras[1][2] + NL) if paras else ''
    add = o_add + b_add
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each line`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is written')
    case(not re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', add) and '@' not in add, 'no identifier of a person`s form and no address in what is written')
    case(not re.search(r'(?<![A-Za-z])[xy][01]\s*(?::=|=|<|>|≤|≥)\s*[-−(]?\s*\d', add) and not re.search(r'\d\s*(?:<|>|≤|≥)\s*[xy][01](?![A-Za-z0-9])', add),
         'no numeral of the box beside a corner`s name in what is written ((15))')
    case(bool(re.search(r'(?<![A-Za-z])[xy][01]\s*(?::=|=|<|>|≤|≥)\s*[-−(]?\s*\d', 'x' + '0 := 1')), 'PLANTED: a numeral set beside a corner`s name is found')
    case(not re.search(r'toyCfg\W{0,3}\d|\d\s*[+−-]\s*\d*\s*\*?\s*I\b', add), 'no numeral beside the toy configuration`s name and no complex numeral in what is written ((15))')
    new_ot = ot + o_add.encode('utf-8')
    new_bib = bib + b_add.encode('utf-8')
    case(new_ot.startswith(ot) and (not paras or new_ot.count(b'\n') == ot.count(b'\n') + 2), 'OPEN_TRAILS.md a prefix of its composition, 2 line ends added (1 line)')
    case(new_bib.startswith(bib) and (not paras or new_bib.count(b'\n') == bib.count(b'\n') + 1), 'BIBLIOGRAPHY.md a prefix of its composition, 1 line end added (1 row)')
    print('b874 -- (R484)(9): THIS ACT`S LEDGER LINES FOR OPEN_TRAILS.md AND BIBLIOGRAPHY.md, mode own, %s (%s) ; THE OUTCOME OF (7): %s' % (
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
    eqs = []
    for name, new in ((OT, new_ot), (BIB, new_bib)):
        p = os.path.join(K.PP, name)
        with open(p + '.tmp', 'wb') as f:
            f.write(new)
        os.replace(p + '.tmp', p)
        eqs.append(open(p, 'rb').read() == new)
    eq = all(eqs)
    n1, n2 = ot.count(b'\n') + 2, bib.count(b'\n') + 1
    rows = [dict(key='L1', file=OT, texts_line=L1_AT, line=n1, sha=sha(paras[0][2])[:16], outcome=out),
            dict(key='L2', file=BIB, texts_line=L2_AT, line=n2, sha=sha(paras[1][2])[:16])]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b874 -- (R484)(9): THIS ACT`S LEDGER LINES, [L1] APPENDED TO OPEN_TRAILS.md AND [L2] TO BIBLIOGRAPHY.md, BY tools/b874_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before ; %d bytes, sha256 %s after ; read back %s' % (len(ot), sha(ot)[:16], len(new_ot), sha(new_ot)[:16], 'EQUAL' if eqs[0] else 'DIFFERS'),
            '### BIBLIOGRAPHY.md: %d bytes, sha256 %s before ; %d bytes, sha256 %s after ; read back %s' % (len(bib), sha(bib)[:16], len(new_bib), sha(new_bib)[:16], 'EQUAL' if eqs[1] else 'DIFFERS'),
            '### [L1] of block [L] with the outcome of (7)(%s) ; [L2] as the ruling gives it, no file ; REGISTRY.md, ERRATA.md and FINDINGS.md not written.' % out, '']
    bank += ["  [%s] b874`s texts :%d -> %s :%d, sha256 %s" % (r['key'], r['texts_line'], r['file'], r['line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 2 ; OPEN_TRAILS.md :%d ; BIBLIOGRAPHY.md :%d ; THE OUTCOME (7)(%s) ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        n1, n2, out, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b874_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b874_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b874', mode='own', rows=rows, before=dict(ot=sha(ot), bib=sha(bib)), after=dict(ot=sha(new_ot), bib=sha(new_bib)), read_back=eq, outcome=out), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
