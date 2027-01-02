"""tools/b874_ledgerlines.py -- b874, (R484)(9): THIS ACT'S LEDGER LINE, [L1] TO OPEN_TRAILS.md WITH ITS OUTCOME IN THE WORDS OF (7).

SET AT b874 component 6 (defects (c)): the carried copy held b873's feet, its outcome sentences, its [L2] and OPEN_TRAILS' end at :21090; it is
written whole here from (R484)'s own lines ((2)(jd): "THE PAGE OF THE CLOSE TOOL AND THE FEET OF THE LEDGER-LINES TOOL ARE SET FROM THIS RULING'S
OWN LINES, WRITTEN WHOLE, in the form of b873's page, and no line of b873's own outcome is left standing in them"), in the form of b873's tool:
the line of block [L] cut from the texts at their banked bytes, the seat's dispositions read from this act's banks by needles each anchored to
its bank's own foot line, the file read at the papers' HEAD, the controls with a planted negative, one write, the read back and its bank.
(9): "[L1] of block [L] to OPEN_TRAILS.md ... No line of BIBLIOGRAPHY is written at this act ... No line of ERRATA, FINDINGS or REGISTRY". So
one line and no other file.

THE FEET READ: the archive's statements of (3)(i) (tools/b874_archive_statements.py), the route check of (5)(a) (tools/b874_route_check.py),
the bank of statements of (6)(a) (tools/b874_statements.py), the table of the seven fields of (6)(c) (tools/b874_seven_table.py), the run from
source of (5)(c), (d) (tools/b874_source_build.py), the comparison of (5)(e) (tools/b874_print_comparison.py), the tag and main of (5)(f) (the
kernel's push capture by tools/push_gated.sh), and the saves read again of (6)(b) (tools/b874_saves.py).
THE OUTCOME by (7) and [T](10): (a) where the run reads as (5)(d) wants, the comparison as (5)(e) wants, the route check as (N8) names, and
the tag was pushed with main read back at the commit; else (b), with the cause in the bank's own words. Beside it one sentence for each of the
groups (4)(d), (4)(e) and (4)(f), and one for the read of (3)(i), each [T](10)'s own, quoted, BUILT or NOT BEGUN as the statements bank reads.
[L1] at the texts' :24; OPEN_TRAILS.md ends at :21092 with b873's [L1], read at the papers' HEAD 202112ba.

  python -X utf8 -I -u tools/b874_ledgerlines.py own dry|write

No identifier or host form in what it writes; no value of a function and no zero, no numeral of the box ((15)); no git write; nothing fetched.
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
OT_END = 21092   # ### OPEN_TRAILS ends with b873's [L1] at :21092 (read at the papers' HEAD 202112ba, b874 component 6)
OT_LAST = '[L1] THE TABLE OF DROPPED HYPOTHESES OF THE CRITERION OVER CONFIGURATIONS, TAKEN UP AGAIN, at b873 under (R483)'   # ### b873's [L1]
TEXTS_SHA = 'ff0bd8020bc01c62'   # ### b874's texts (data/b874_texts.txt, 28127 bytes)
L1_AT = 24   # ### block [L] from :23 to :25, [L1] at :24
L1_HEAD = "[L1] THE SEVEN CONDITIONS OF THE ALPÖGE ARCHIVE'S LAST STEP AT THE CONTROL, TAKEN TO LEAN, at b874 under (R484)"
CLAUSE = 'Entered under `(R484)`(9).'
TIP = '0f648568'          # ### the commit to be tagged, the head of push-b874-line (groups (a) to (d) with the mend)
TAG = 'v0.68'
MAIN_BEFORE = 'e3c0ed39'  # ### main as b873 left it, v0.67
KCAP = 'b874_SIDE-explicit-formula_push-b874-line_push_out.txt'   # ### the kernel's push capture (the tag's push writes it last)

RX_ARCH = r'(?m)^### ### \*\*THE NAMES (\d+) ; FOUND AT THE PIN (\d+) ; THE SAME AT THE HEAD (\d+) ; THE HEAD (THE PIN|[^;]+) ; THE LICENCE ([^;]+?) ; NO PROOF PRINTED'
RX_ROUTE = (r'(?m)^### ### \*\*THE ROUTE CHECK: theorems (\d+) in (\d+) files \((\d+) not at this commit\) ; \(R1\) (\S+) ; \(R2\) (\S+) ; '
            r'\(R3\) (\S+) ; \(R4\) (\S+) ; \(R5\) (\S+) ; AS THE EXPECTATION NAMES \(N8\): (YES|NO)\.\*\*$')
RX_STMT = r'(?m)^### ### \*\*THE STATEMENTS BANK: FILES (\d+) ; DECLARATIONS (\d+) ; CITABLE ITEMS (\d+), NAMES (\d+), NOT FOUND (\d+)'
RX_SEVEN = (r'(?m)^### ### \*\*THE ROWS (\d+) ; SAME (\d+) ; DIFFERS (\d+) ; OF THE SEVEN AT THE CONTROL: COMPILED AT THE CONTROL (\d+), '
            r'NOT COMPILED AT THIS ACT (\d+)\.\*\*$')
RX_SOURCE = (r'(?m)^### ### \*\*RUN (\d+): (\S+) ; (AS \(5\)\(d\) WANTS: KERNEL, EXIT 0, COMPLETED UNDER THE HOLD, NOTHING RESTORED AND NO SAVE MADE'
             r'|NOT AS \(5\)\(d\) WANTS, \(5\)\(g\))\.\*\*$')
RX_BUILD = r'(?m)^## THE VERDICT (\S+) ; the build`s exit .* ; the run (\S+) min, the build (\S+) min ; the workflow at (\S+)$'
RX_RESTARTS = r'(?m)^## THE RESTARTS (\d+)'
RX_PRINTS = (r'(?m)^### ### \*\*THE TWO PRINTS: names (\d+) \(b873`s run\) and (\d+) \(this run\), in both (\d+), differing (\d+) ; \(5\)\(e\) '
             r'(AS WANTED: 3,005 THE SAME AND THE (\d+) NEW|NOT AS WANTED) ; CONTROLS (\d+) OF (\d+) AS WANTED\.\*\*$')
RX_TAG = r'(?m)^push_gated: DONE -- main and (1) tag\(s\) pushed and read back$'
RX_MAINRB = r'(?m)^push_gated: main read back at the remote: ([0-9a-f]{40})\s*$'
RX_SAVES = (r'(?m)^### ### \*\*THE SAVES: ENTRIES (\d+), ([\d.]+) MB ; THE SAVE UNDER MAIN AT ([0-9a-f]{8}): (FOUND|NOT THERE) ; '
            r'UNDER MAIN AT MAIN`S HEAD ([0-9a-f]{8}): (FOUND|NOT THERE) ; NOTHING DELETED, NO SETTING CHANGED\.\*\*$')
RX_DECL = r'(?m)^  (?:theorem|def|structure) (\S+) -- (\S+) :(\d+)-:\d+$'
# ### set at b874 component 6 after the table tool's run stopped on it: the table tool reads its foot from here, as b873's did (b873_ledgerlines.py :62)
FOOT_TABLE = "### ### **THE TABLE READER: ROWS {rows} ; BESIDE {beside} {verdict}.**"
RX_TABLE = r'### ### \*\*THE TABLE READER: ROWS (\d+) ; BESIDE (data/b\d{3}_deposited_beside_inside\.txt) (EQUAL|DIFFERS[^*]*)\.\*\*'
# ### the statements each sentence names, with the file and line the bank gives; the seven compiled at the control by number (the fields' order)
CITED = ('LastStepConditions', 'WindowBound', 'ArchiveLastStep', 'entire_pole_shape', 'zq_poleSide', 'zqPosZeros')
CITED_D = ('rampQ', 'GRampQ', 'gRampQ', 'gRampQ_measurable', 'gRampQ_growth')
AT_CONTROL = (('1', 'meas', 'gRampQ_measurable'), ('2', 'growth', 'gRampQ_growth'), ('4', 'pos', 'zqPosZeros_pos'), ('5', 'diff', 'PhiQ_diff'),
              ('6', 'iso', 'zqPosZeros_iso'), ('7', 'pole', 'PhiQ_pole'))

HEAD3 = ("The seven conditions of the Alpöge archive's last step, its window bound and the step itself are stated in SIDE-explicit-formula, each "
         "field set beside the archive's at the pinned commit. The pole shape of an entire function not zero at 1 is compiled there by a proof of "
         "its own. At the control, the conditions on the side of the poles, the fourth to the seventh, are compiled.")
SENT = {   # ### (R484)[T](10), quoted
    'a': HEAD3 + " SIDE-explicit-formula stands at the tag v0.68, cut on a run from source.",
    'b_head': HEAD3,
    'b_tail': "The statements stand on the act's branch, read green by restored builds. No tag was cut.",
    'd': "The smoothed sum of the control's coefficients, with the archive's main term, is measurable and of the growth the second condition asks.",
    'e': "Its Laplace transform is the function with the poles, where Re s > 2: the third condition.",
    'f': ("The seven conditions hold at the control, in one compiled statement; and, the archive's last step granted as a named premise, the window "
          "bound fails there at the exponent 1/2 for every width."),
}
# ### the one sentence for the read of (3)(i): [T](10) gives "the fields that differ, by name, with the pinned text followed"; the differences
# ### as data/b874_seven_conditions.txt reads them, each a spelling of the pinned text's own object
READ3I = ("The archive's four statements were read at the pinned commit 3c2640f, each found there and the same at the mirror's head. Of the "
          "seven fields six read the same as this kernel's; the third, laplace, differs in the spelling of two names, Ioi and cexp at the pin "
          "against Set.Ioi and Complex.exp here; the window bound differs in the spelling of Icc against Set.Icc; and the last step in its form, a "
          "theorem with its hypotheses at the pin and a proposition of the same hypotheses in their order here; the pinned text followed in each.")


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
        ('archive', '### ### **THE NAMES 11 ; FOUND AT THE PIN 11 ; THE SAME AT THE HEAD 11 ; THE HEAD THE PIN ; THE LICENCE NOT FOUND ; NO PROOF PRINTED, NO FILE OF THE MIRROR IN A REPOSITORY.**',
         RX_ARCH, 1, '11', ('FOUND AT THE PIN', 'FOUND AT A PIN')),
        ('route', '### ### **THE ROUTE CHECK: theorems 38 in 4 files (2 not at this commit) ; (R1) NO ; (R2) NO ; (R3) NO ; (R4) NO ; (R5) NO ; AS THE EXPECTATION NAMES (N8): YES.**',
         RX_ROUTE, 8, 'YES', ('ROUTE CHECK', 'ROUTE READ')),
        ('statements', '### ### **THE STATEMENTS BANK: FILES 4 ; DECLARATIONS 50 ; CITABLE ITEMS 7, NAMES 12, NOT FOUND 0 ; ROUTE READINGS 1 OF 1 ;', RX_STMT, 4, '0', ('STATEMENTS BANK', 'STATEMENT BANK')),
        ('seven', '### ### **THE ROWS 11 ; SAME 7 ; DIFFERS 4 ; OF THE SEVEN AT THE CONTROL: COMPILED AT THE CONTROL 6, NOT COMPILED AT THIS ACT 1.**',
         RX_SEVEN, 3, '6', ('COMPILED AT THE CONTROL 6', 'COMPILED AT A CONTROL 6')),
        ('source', '### ### **RUN 53242494022: KERNEL ; AS (5)(d) WANTS: KERNEL, EXIT 0, COMPLETED UNDER THE HOLD, NOTHING RESTORED AND NO SAVE MADE.**', RX_SOURCE, 1, 'KERNEL', ('KERNEL ;', 'KERNEL ,')),
        ('prints', '### ### **THE TWO PRINTS: names 3005 (b873`s run) and 3055 (this run), in both 3005, differing 50 ; (5)(e) AS WANTED: 3,005 THE SAME AND THE 50 NEW ; CONTROLS 9 OF 9 AS WANTED.**', RX_PRINTS, 5, '50', ('TWO PRINTS', 'TWO FILES')),
        ('tag', 'push_gated: DONE -- main and 1 tag(s) pushed and read back', RX_TAG, None, '1', ('main and 1', 'main and 2')),
        ('saves', '### ### **THE SAVES: ENTRIES 33, 7300.1 MB ; THE SAVE UNDER MAIN AT 48e0b264: FOUND ; UNDER MAIN AT MAIN`S HEAD 0f648568: NOT THERE ; NOTHING DELETED, NO SETTING CHANGED.**',
         RX_SAVES, 0, '33', ('NOTHING DELETED', 'ONE DELETED')),
    )
    for name, foot, rx, k, want, (a, b) in rows:
        m = re.findall(rx, 'x\n' + foot + '\n')
        got = (m[0] if isinstance(m[0], str) else m[0][k]) if len(m) == 1 else None
        case(got == want, 'PLANTED: the %s foot read once by its needle, field %s %r (%d)' % (name, k, got, len(m)))
        case(a in foot and not re.findall(rx, foot.replace(a, b)), 'PLANTED (negative): the %s foot with %r for %r read by no needle' % (name, b, a))


def one_foot(case, bank, rx, what, last=False):
    """the needle read at the bank's own foot line, once; where the bank holds it more than once, at the foot line; last=True: the last hit"""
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
    case(TX[L1_AT - 2].startswith('---- [L]') and TX[L1_AT - 1].startswith(L1_HEAD) and TX[L1_AT].startswith('---- end [L]'),
         'b874`s block [L] at :%d to :%d, [L1] at :%d' % (L1_AT - 1, L1_AT + 1, L1_AT))
    ar = one_foot(case, 'b874_archive_statements.txt', RX_ARCH, 'the archive`s statements, (3)(i)')
    ro = one_foot(case, 'b874_route_check.txt', RX_ROUTE, 'the route check, (5)(a)')
    stt = one_foot(case, 'b874_statements.txt', RX_STMT, 'the bank of statements, (6)(a)')
    sv7 = one_foot(case, 'b874_seven_conditions.txt', RX_SEVEN, 'the table of the seven fields, (6)(c)')
    so = one_foot(case, 'b874_source_build.txt', RX_SOURCE, 'the run from source, (5)(c), (d)')
    bu = one_foot(case, 'b874_source_build.txt', RX_BUILD, 'the run from source`s minutes')
    rs = one_foot(case, 'b874_source_build.txt', RX_RESTARTS, 'the run from source`s restarts')
    pr = one_foot(case, 'b874_print_comparison.txt', RX_PRINTS, 'the comparison, (5)(e)')
    sv = one_foot(case, 'b874_saves.txt', RX_SAVES, 'the saves read again, (6)(b)', last=True)
    st = rd('b874_saves.txt') or ''
    case(len(re.findall(RX_SAVES, st)) == 2, 'the saves bank holds two readings, step zero`s and (6)(b)`s (%d)' % len(re.findall(RX_SAVES, st)))
    tg = one_foot(case, KCAP, RX_TAG, 'the tag`s push, (5)(f)', last=True)
    mrb = one_foot(case, KCAP, RX_MAINRB, 'main read back, (5)(f)', last=True)
    if not all((ar, ro, stt, sv7, so, sv)):
        return [], None
    S = rd('b874_statements.txt') or ''
    decl = dict((n, (f.rsplit('/', 1)[-1], ln)) for n, f, ln in re.findall(RX_DECL, S))
    # ### widened at b874 component 6: the fourth to the seventh condition stand only in section (i), '  [n] <kw> <name> -- :a-:b' under '### <file> -- '
    cur = None
    for l in S.split('\n'):
        m = re.match(r'^### (SIDEExplicitFormula/\S+\.lean) -- \d+ lines', l)
        if m:
            cur = m.group(1)
            continue
        m = re.match(r'^  \[\d+\] (?:theorem|def|structure) (\S+) -- :(\d+)-:\d+$', l)
        if m and cur:
            decl.setdefault(m.group(1), (cur.rsplit('/', 1)[-1], m.group(2)))
    allc = CITED + CITED_D + tuple(n for _i, _f, n in AT_CONTROL)
    case(all(n in decl for n in allc), 'the %d cited statements found in the bank of statements (%d of %d)' % (len(allc), sum(1 for n in allc if n in decl), len(allc)))
    nm = lambda ns: ' ; '.join('`%s` (%s :%s)' % (n, decl[n][0], decl[n][1]) for n in ns if n in decl)   # noqa: E731
    built = lambda f: ('NOT BUILT: %s does not stand at the commit' % f) not in S   # noqa: E731
    fig_src = 'run %s, %s, the build %s min in a run of %s, restarts %s' % (so[0], so[1], bu[2] if bu else '-', bu[1] if bu else '-', rs if rs else '-')
    head = ("THE SEAT'S DISPOSITIONS FROM THE BANKS: the archive's statements read at the pin, names %s, found %s, the same at the head %s, the head %s, "
            "the licence %s (`data/b874_archive_statements.txt`); the build's target, groups (4)(a), (4)(b) and (4)(c), and group (4)(d), each read green "
            "by a restored build (relay `data/b874_dispatch_rows.json`); the statements %s, read at %s (`data/b874_statements.txt`, files %s, declarations %s); "
            "the table of the seven fields, rows %s: SAME %s, DIFFERS %s (`data/b874_seven_conditions.txt`); at the control compiled %s of the seven, by "
            "number %s: %s; the route check (R1) %s, (R2) %s, (R3) %s, (R4) %s, (R5) %s (`data/b874_route_check.txt`); the run from source %s "
            "(`data/b874_source_build.txt`)" % (
                ar[0], ar[1], ar[2], ar[3], ar[4].strip(), nm(CITED + CITED_D), TIP, stt[0], stt[1], sv7[0], sv7[1], sv7[2], sv7[3],
                ', '.join(i for i, _f, _n in AT_CONTROL), nm(tuple(n for _i, _f, n in AT_CONTROL)), ro[3], ro[4], ro[5], ro[6], ro[7], fig_src))
    if pr:
        head += '; the prints, names %s of b873`s run and %s of this run, in both %s, differing %s, %s (`data/b874_print_comparison.txt`)' % (pr[0], pr[1], pr[2], pr[3], pr[4])
    head += '; the saves read again, %s entries, %s MB, the save under main at %s %s (`data/b874_saves.txt`)' % (sv[0], sv[1], sv[2], sv[3])
    good_run = so[2].startswith('AS (5)(d) WANTS')
    good_pr = bool(pr) and pr[4].startswith('AS WANTED')
    good_ro = ro[8] == 'YES'
    good_tag = bool(tg) and bool(mrb) and mrb.startswith(TIP)
    groups = (' Group (4)(d), the smoothed sum: %s.' % (('BUILT. "%s"' % SENT['d']) if built('SIDEExplicitFormula/Schema/ZQ/LastStep/Ramp.lean') else 'NOT BEGUN')
              + ' Group (4)(e), the transform`s identity: %s.' % (('BUILT. "%s"' % SENT['e']) if built('SIDEExplicitFormula/Schema/ZQ/LastStep/Transform.lean') else 'NOT BEGUN ((3)(c), no miss)')
              + ' Group (4)(f), the seven assembled: %s.' % (('BUILT. "%s"' % SENT['f']) if built('SIDEExplicitFormula/Schema/ZQ/LastStep/Assembled.lean') else 'NOT BEGUN ((3)(c), no miss)')
              + ' The read of (3)(i): "%s"' % READ3I)
    if good_run and good_pr and good_ro and good_tag:
        out = 'a'
        tail = '; the tag %s at %s, main brought forward from %s to %s. "%s"%s' % (TAG, TIP, MAIN_BEFORE, mrb[:8], SENT['a'], groups)
    else:
        out = 'b'
        cause = ('the run stopped at its cap, broke or did not return by its hour (%s)' % so[2] if not good_run else
                 'the comparison read %s' % (pr[4] if pr else 'NOT WRITTEN') if not good_pr else
                 'the route check read other than wanted (N8 %s)' % ro[8] if not good_ro else
                 'main could not be brought forward, or the tag was not pushed and read back')
        tail = '. "%s" "%s" The cause: %s.%s' % (SENT['b_head'], SENT['b_tail'], cause, groups)
    F1 = ' ' + head + tail + ' ' + CLAUSE
    return [('L1', L1_AT, TX[L1_AT - 1].rstrip() + F1 + ' (relay `data/b874_texts.txt` :%d)' % L1_AT)], out


def run_own(how):
    import b874_worklist as K
    import hostmask as HM
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    planted(case)
    paras, out = own(case)
    rc, ot = git('show', 'HEAD:%s' % OT)
    case(rc == 0 and open(os.path.join(K.PP, OT), 'rb').read() == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    OL = ot.decode('utf-8').split(NL)
    case(ot.count(b'\n') == OT_END and OL[OT_END - 1].startswith(OT_LAST), 'OPEN_TRAILS.md ends at :%d with b873`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R484)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R484)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b873`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count(CLAUSE) == 1, 'one line, [L1] with the clause of (9) once in it')
    add = (NL + paras[0][2] + NL) if paras else ''
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'the line`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is written')
    case(not re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', add) and '@' not in add, 'no identifier of a person`s form and no address in what is written')
    case(not re.search(r'(?<![A-Za-z])[xy][01]\s*(?::=|=|<|>|≤|≥)\s*[-−(]?\s*\d', add) and not re.search(r'\d\s*(?:<|>|≤|≥)\s*[xy][01](?![A-Za-z0-9])', add),
         'no numeral of the box beside a corner`s name in what is written ((15))')
    case(bool(re.search(r'(?<![A-Za-z])[xy][01]\s*(?::=|=|<|>|≤|≥)\s*[-−(]?\s*\d', 'x' + '0 := 1')), 'PLANTED: a numeral set beside a corner`s name is found')
    new_ot = ot + add.encode('utf-8')
    case(new_ot.startswith(ot) and (not paras or new_ot.count(b'\n') == ot.count(b'\n') + 2), 'OPEN_TRAILS.md a prefix of its composition, 2 line ends added (1 line)')
    print('b874 -- (R484)(9): THIS ACT`S LEDGER LINE FOR OPEN_TRAILS.md, mode own, %s (%s) ; THE OUTCOME OF (7): %s' % (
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
        f.write(new_ot)
    os.replace(p + '.tmp', p)
    eq = open(p, 'rb').read() == new_ot
    n1 = ot.count(b'\n') + 2
    rows = [dict(key='L1', file=OT, texts_line=L1_AT, line=n1, sha=sha(paras[0][2])[:16], outcome=out)]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b874 -- (R484)(9): THIS ACT`S LEDGER LINE, [L1] APPENDED TO OPEN_TRAILS.md, BY tools/b874_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before ; %d bytes, sha256 %s after ; read back %s' % (len(ot), sha(ot)[:16], len(new_ot), sha(new_ot)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### [L1] of block [L] with the outcome of (7)(%s) ; no line of BIBLIOGRAPHY, REGISTRY.md, ERRATA.md or FINDINGS.md written ((9)).' % out, '']
    bank += ["  [%s] b874`s texts :%d -> %s :%d, sha256 %s" % (r['key'], r['texts_line'], r['file'], r['line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; THE OUTCOME (7)(%s) ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        n1, out, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b874_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b874_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b874', mode='own', rows=rows, before=dict(ot=sha(ot)), after=dict(ot=sha(new_ot)), read_back=eq, outcome=out), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
