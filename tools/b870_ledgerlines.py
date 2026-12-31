"""tools/b870_ledgerlines.py -- b870, (R480)(9): THIS ACT'S LEDGER LINE [L1] TO OPEN_TRAILS.md, ITS OUTCOME IN THE WORDS OF (7).

b870's own, WRITTEN WHOLE for this act ((R480)(2)(ir): "THE PAGE OF THE CLOSE TOOL AND THE FEET OF THE LEDGER-LINES TOOL ARE SET FROM THIS
RULING'S OWN LINES, WRITTEN WHOLE ... and no line of a papers act's page is left standing in them"). Carried from tools/b867_ledgerlines.py by
the standing carry at step zero (data/b870_carry_ledgerlines.txt); its form is kept -- the line of block [L] cut from the texts at their
banked bytes, the seat's dispositions read from this act's banks by needles each anchored to its bank's own foot line, the file read at the
papers' HEAD, the controls with a planted negative, one append, the read back and its bank -- and every foot and needle below is this act's:
the saves of (3)(e) and (6) (tools/b870_saves.py :95), the edit stated of (4)(b) (data/b870_workflow.txt), the trial of (4)(e)
(data/b870_trial.txt), the move of main of (4)(g) (data/b870_main_move.txt), the files differing of (5)(a), the run from source of (5)(c)
and the restored read of (5)(e) (tools/b870_source_build.py :586, :612), and the comparison of (5)(d) (tools/b870_print_comparison.py :232).

THE OUTCOME is chosen from those feet by (7): (b) where the run's foot is not THE SAVE ON MAIN MADE; (d) where the comparison reads a name of
the 2,864 otherwise; (f) where one of the three names prints an axiom beyond the standard three; (e) where the restored read is not as (5)(e)
wants; else (a). Each sentence is (7)'s own, quoted, with the figures (7) names beside it from the banks.

  own  (R480)(9): [L1] of data/b870_texts.txt (:13) with the seat's dispositions; banks data/b870_ledgerlines.txt and .json.

  python -X utf8 -I -u tools/b870_ledgerlines.py own dry|write

No identifier or host form in what it appends; no value of a function and no zero ((15)); no git write; nothing fetched. REGISTRY.md,
ERRATA.md, FINDINGS.md and BIBLIOGRAPHY.md are not written ((9)).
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
OT_END = 21084   # ### b870: OPEN_TRAILS ends with b869's [L1] at :21084 (read at the papers' HEAD c289cf71)
OT_LAST = "[L1] THE CONTROL AT DISCRIMINANT −23 TAKES ITS ONE EDITION"   # ### b869's [L1]
TEXTS_SHA = '15f1f5bb'   # ### b870's texts (data/b870_texts.txt, 11516 bytes)
L1_HEAD = "[L1] THE KERNEL'S WORKFLOW GIVES A RUN FROM SOURCE THE MEANS TO SAVE ITS BUILD"
CLAUSE = 'Entered under `(R480)`(9).'
MAIN_AT = '8228e207'
V064_AT = '80f6d356'
STANDARD = {'propext', 'Classical.choice', 'Quot.sound'}

# ### THE NEEDLES, each read from the format line of the tool that writes its bank; a bank written twice (the saves) is read at its last foot
RX_SAVES = r'(?m)^### ### \*\*THE SAVES: ENTRIES (\d+), ([\d.]+) MB ; THE THREE EXPECTED: FOUND (\d), NOT THERE (\d) ; NOTHING DELETED, NO SETTING CHANGED\.\*\*$'
RX_EDIT = r'(?m)^### ### \*\*THE EDIT STATED: (\d+) PLACES, LINES ADDED (\d+), REMOVED (\d+) ; THE BUILD STEP :176 TO :351 (UNCHANGED|CHANGED) ; THE NEW FILE (\d+) LINES, sha256 ([0-9a-f]{16})\.\*\*$'
RX_TRIAL = r'(?m)^### ### \*\*THE TRIAL: (\d+) OF (\d+) AS WANTED ; (THE TRIAL READS AS WANTED, NO MEND)[^*]*\*\*$'
RX_MOVE = r'(?m)^### ### \*\*MAIN MOVED FORWARD ([0-9a-f]{8}) -> ([0-9a-f]{8}), READ BACK AT THE REMOTE AND IN THE CLONE ; NO TAG CUT OR MOVED ; THE BRANCH KEPT\.\*\*$'
RX_SINCE = r'(?m)^### ### \*\*FILES DIFFERING (\d+) ; README\.md AND THE ONE FILE OF \(4\)\(c\) AND NO OTHER: (YES|NO)[^*]*\*\*$'
RX_SOURCE = r'(?m)^### ### \*\*RUN (\d+): (\S+) ; (THE SAVE ON MAIN MADE, AS \(5\)\(c\) WANTS|NOT AS \(5\)\(c\) WANTS, \(7\)\(b\))\.\*\*$'
RX_RESTORED = r'(?m)^### ### \*\*THE RESTORED READ: (AS \(5\)\(e\) WANTS, THE SAVE ON MAIN RESTORED|NOT AS \(5\)\(e\) WANTS)\.\*\*$'
RX_RESTORED_RUN = r'(?m)^## \(R480\)\(5\)\(e\): THE RESTORED READ, RUN (\d+) \(dispatch (\d+)\), APPENDED'
RX_PRINTS = (r'(?m)^### ### \*\*THE TWO PRINTS: names (\d+) \(b832`s run\) and (\d+) \(this run\), in both (\d+), differing (\d+) ; \(5\)\(d\) '
             r'(AS WANTED: 2,864 THE SAME AND THE THREE NEW|NOT AS WANTED) ; CONTROLS (\d+) OF (\d+) AS WANTED\.\*\*$')
RX_SAME = r'(?m)^  (AS WANTED|NOT AS WANTED) the names in both 2,864, each with the same list -- in both (\d+), differing lists (\d+)$'
RX_THREE = r'(?m)^  (?:AS WANTED|NOT AS WANTED) each of the three printed with its list -- (.*)$'
RX_BUILD = r'(?m)^## THE VERDICT (\S+) ; the build`s exit .* ; the run (\S+) min, the build (\S+) min ; the workflow at (\S+)$'
RX_RESTARTS = r'(?m)^## THE RESTARTS (\d+)'

SENT = {
    'a': ("By the workflow's file alone, the kernel's main stands above v0.64. A run from source at main completed under the hold, saved its "
          "build under main, and printed every name of the print list: the 2,864 names of b832's run from source, each with the same axioms, "
          "and the three the print step refused before. A second run restored the save whole, built nothing and printed the same. No Lean was "
          "written and no tag was cut."),
    'b': "The workflow's change stands on main and its trial read as wanted. The save under main was not made.",
    'd': ("The run from source at main and b832's run from source print different axioms at the names listed, the Lean of the two commits "
          "being one."),
    'e': "The save under main was made. The run that restored it did not read as the run it restores.",
}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    import b870_worklist as K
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
        ('saves', '### ### **THE SAVES: ENTRIES 47, 10400.2 MB ; THE THREE EXPECTED: FOUND 2, NOT THERE 1 ; NOTHING DELETED, NO SETTING CHANGED.**', RX_SAVES, 0, '47', ('NOTHING DELETED', 'ONE DELETED')),
        ('edit', '### ### **THE EDIT STATED: 8 PLACES, LINES ADDED 58, REMOVED 10 ; THE BUILD STEP :176 TO :351 UNCHANGED ; THE NEW FILE 502 LINES, sha256 575cf677bb0e34a4.**', RX_EDIT, 1, '58', ('THE NEW FILE', 'THE OLD FILE')),
        ('trial', '### ### **THE TRIAL: 15 OF 15 AS WANTED ; THE TRIAL READS AS WANTED, NO MEND, MAIN MAY BE MOVED BY (4)(g).**', RX_TRIAL, 0, '15', ('NO MEND', 'ONE MEND')),
        ('move', '### ### **MAIN MOVED FORWARD 80f6d356 -> 8228e207, READ BACK AT THE REMOTE AND IN THE CLONE ; NO TAG CUT OR MOVED ; THE BRANCH KEPT.**', RX_MOVE, 1, '8228e207', ('NO TAG', 'A TAG')),
        ('since', '### ### **FILES DIFFERING 2 ; README.md AND THE ONE FILE OF (4)(c) AND NO OTHER: YES, THE RUN MAY BE SENT.**', RX_SINCE, 1, 'YES', ('NO OTHER', 'ONE OTHER')),
        ('source', '### ### **RUN 52918710538: KERNEL ; THE SAVE ON MAIN MADE, AS (5)(c) WANTS.**', RX_SOURCE, 2, 'THE SAVE ON MAIN MADE, AS (5)(c) WANTS', ('KERNEL ;', 'KERNEL ,')),
        ('restored', '### ### **THE RESTORED READ: AS (5)(e) WANTS, THE SAVE ON MAIN RESTORED.**', RX_RESTORED, None, 'AS (5)(e) WANTS, THE SAVE ON MAIN RESTORED', ('RESTORED READ', 'RESTORED RUN')),
        ('prints', '### ### **THE TWO PRINTS: names 2864 (b832`s run) and 2867 (this run), in both 2864, differing 3 ; (5)(d) AS WANTED: 2,864 THE SAME AND THE THREE NEW ; CONTROLS 9 OF 9 AS WANTED.**', RX_PRINTS, 4, 'AS WANTED: 2,864 THE SAME AND THE THREE NEW', ('TWO PRINTS', 'TWO FILES')),
    )
    for name, foot, rx, k, want, (a, b) in rows:
        m = re.findall(rx, 'x\n' + foot + '\n')
        got = (m[0] if isinstance(m[0], str) else m[0][k]) if len(m) == 1 else None
        case(got == want, 'PLANTED: the %s foot read once by its needle, field %s %r (%d)' % (name, k, got, len(m)))
        case(a in foot and not re.findall(rx, foot.replace(a, b)), 'PLANTED (negative): the %s foot with %r for %r read by no needle' % (name, b, a))
    pt = '  AS WANTED each of the three printed with its list -- A.b [propext, Quot.sound] ; C.d [propext, sorryAx] ; E.f []'
    ax = axioms_of_three(re.findall(RX_THREE, pt)[0])
    case(ax == [('A.b', ['propext', 'Quot.sound']), ('C.d', ['propext', 'sorryAx']), ('E.f', [])], 'PLANTED: the three names` lists parsed (%r)' % (ax,))
    case(beyond(ax) == ['C.d'], 'PLANTED (negative): sorryAx read as beyond the standard three, at C.d alone')


def axioms_of_three(s):
    out = []
    for part in s.split(' ; '):
        m = re.match(r'^(\S+) \[(.*)\]$', part.strip())
        if m:
            out.append((m.group(1), [x.strip() for x in m.group(2).split(',') if x.strip()]))
    return out


def beyond(ax):
    return [n for n, l in ax if any(x not in STANDARD for x in l) or l == ['ABSENT']]


def one_foot(case, bank, rx, what, k=None):
    """the needle read at the bank's own foot line, once; for a bank whose foot is not the needle's (source, restored), the needle once in the bank"""
    t = rd(bank)
    if t is None:
        case(False, '%s: %s NOT YET WRITTEN' % (what, bank))
        return None
    m = re.findall(rx, t)
    f = foot_of(t)
    mf = re.findall(rx, f + NL)
    if len(m) == 1:
        case(True, '%s: its needle in %s found once' % (what, bank))
        return m[0]
    if len(mf) == 1:
        case(True, '%s: its needle found %d times in %s, read at the bank`s own foot line' % (what, len(m), bank))
        return mf[0]
    case(False, '%s: its needle in %s found %d times, %d at its foot' % (what, bank, len(m), len(mf)))
    return None


def read_rows():
    R = json.load(io.open(os.path.join(D, 'b870_dispatch_rows.json'), encoding='utf-8'))
    return dict((str(r.get('run')), r) for r in R if r.get('kind') == 'read')


def own(case):
    TXB = rd('b870_texts.txt')
    TX = TXB.split(NL)
    case(sha(open(os.path.join(D, 'b870_texts.txt'), 'rb').read()).startswith(TEXTS_SHA), 'b870`s texts at their banked bytes (%s)' % TEXTS_SHA)
    case(TX[11].startswith('---- [L]') and TX[12].startswith(L1_HEAD) and TX[13].startswith('---- end [L]'), 'b870`s block [L] at :12 to :14, [L1] at :13')
    sv = one_foot(case, 'b870_saves.txt', RX_SAVES, 'the saves read again, (6)')
    st = rd('b870_saves.txt') or ''
    case(len(re.findall(RX_SAVES, st)) == 2, 'the saves bank holds two readings, (3)(e) and (6) (%d)' % len(re.findall(RX_SAVES, st)))
    ed = one_foot(case, 'b870_workflow.txt', RX_EDIT, 'the edit stated, (4)(b)')
    tr = one_foot(case, 'b870_trial.txt', RX_TRIAL, 'the trial, (4)(e)')
    mv = one_foot(case, 'b870_main_move.txt', RX_MOVE, 'the move of main, (4)(g)')
    si = one_foot(case, 'b870_files_since_v063.txt', RX_SINCE, 'the files differing, (5)(a)')
    so = one_foot(case, 'b870_source_build.txt', RX_SOURCE, 'the run from source, (5)(c)')
    ro = one_foot(case, 'b870_source_build.txt', RX_RESTORED, 'the restored read, (5)(e)')
    rr = one_foot(case, 'b870_source_build.txt', RX_RESTORED_RUN, 'the restored run`s number, (5)(e)')
    bu = one_foot(case, 'b870_source_build.txt', RX_BUILD, 'the run from source`s minutes, (5)(c)')
    rs = one_foot(case, 'b870_source_build.txt', RX_RESTARTS, 'the run from source`s restarts, (5)(c)')
    pr = one_foot(case, 'b870_print_comparison.txt', RX_PRINTS, 'the comparison, (5)(d)')
    sm = one_foot(case, 'b870_print_comparison.txt', RX_SAME, 'the 2,864 names, (5)(d)')
    th = one_foot(case, 'b870_print_comparison.txt', RX_THREE, 'the three names, (5)(d)')
    if not all((sv, ed, tr, mv, si, so)):
        return [], None
    if mv and mv[1] != MAIN_AT:
        case(False, 'main moved to %s, not %s' % (mv[1], MAIN_AT))
    R = read_rows()
    src = R.get(so[0], {})
    key = (src.get('cache') or {}).get('key') or '-'
    fig_src = 'run %s, %s, the build %s min, restarts %s, the key `%s` under main' % (so[0], so[1], bu[2] if bu else '-', rs if rs else '-', key)
    head = ("THE SEAT'S DISPOSITIONS FROM THE BANKS: the runner's saves read at step zero and again after (5), the last reading %s entries, "
            "%s MB (relay `data/b870_saves.txt`); the edit stated, %s places, lines added %s and removed %s, the build step unchanged, the file "
            "%s lines, sha256 %s (`data/b870_workflow.txt`); the trial %s of %s as wanted (`data/b870_trial.txt`); main moved %s -> %s by the one "
            "file, no tag, v0.64 at %s (`data/b870_main_move.txt`)" % (sv[0], sv[1], ed[0], ed[1], ed[2], ed[4], ed[5], tr[0], tr[1], mv[0], mv[1], V064_AT))
    if so[2] != 'THE SAVE ON MAIN MADE, AS (5)(c) WANTS':
        out = 'b'
        tail = '; the run from source %s: %s (`data/b870_source_build.txt`). "%s" The root names one more run.' % (fig_src, so[2], SENT['b'])
    else:
        ax = axioms_of_three(th) if th else []
        bad3 = beyond(ax)
        if not (pr and sm and th and ro and rr):
            return [], None
        rest = R.get(rr[0], {})
        fig_rest = 'run %s, %s, %s min' % (rr[0], rest.get('verdict'), rest.get('run_min'))
        figs = ('; the run from source %s (`data/b870_source_build.txt`); the prints names %s and %s, in both %s (`data/b870_print_comparison.txt`); '
                'the restored read %s, %s' % (fig_src, pr[0], pr[1], pr[2], fig_rest, ro))
        if sm[0] != 'AS WANTED':
            out = 'd'
            tail = '%s. "%s" In both %s, differing lists %s, each named in the bank; the save stands.' % (figs, SENT['d'], sm[1], sm[2])
        elif ro != 'AS (5)(e) WANTS, THE SAVE ON MAIN RESTORED':
            out = 'e'
            tail = '%s. "%s" The Lean act does not open on that save until the navigator has read its lines.' % (figs, SENT['e'])
        elif bad3 or pr[4] != 'AS WANTED: 2,864 THE SAME AND THE THREE NEW':
            out = 'f'
            tail = ('%s. The name%s %s print%s beyond the standard three, carried to the navigator with its print`s own lines; of the other names: "%s"' % (
                figs, '' if len(bad3) == 1 else 's', ', '.join('`%s`' % n for n in bad3) or '(the comparison NOT AS WANTED)', 's' if len(bad3) == 1 else '', SENT['a']))
        else:
            out = 'a'
            tail = '%s; the three names %s. "%s"' % (figs, ' ; '.join('`%s` [%s]' % (n, ', '.join(l)) for n, l in ax), SENT['a'])
    F1 = ' ' + head + tail + ' ' + CLAUSE
    return [('L1', 13, TX[12].rstrip() + F1 + ' (relay `data/b870_texts.txt` :13)')], out


def run_own(how):
    import b870_worklist as K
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
    case(ot.count(b'\n') == OT_END and OL[OT_END - 1].startswith(OT_LAST), 'OPEN_TRAILS.md ends at :%d with b869`s [L1] (%d line ends)' % (OT_END, ot.count(b'\n')))
    case('Entered under `(R480)`(9)' not in ot.decode('utf-8'), 'OPEN_TRAILS.md holds no line of (R480)(9)')
    case(not OL[OT_END - 3].startswith(OT_LAST), 'PLANTED (negative): :%d read as b869`s [L1] fails' % (OT_END - 2))
    case('`a` b`'.count('`') % 2 == 1, 'PLANTED: an odd count of code marks is found')
    if paras:
        case(len(paras) == 1 and paras[0][2].startswith(L1_HEAD) and paras[0][2].count(CLAUSE) == 1, 'one paragraph, [L1], the clause of (9) once in it')
    add = ''.join(NL + p + NL for _k, _n, p in paras)
    case(all(p.count('`') % 2 == 0 for _k, _n, p in paras), 'each paragraph`s code spans closed')
    case(HM.count(add) == 0 and not re.search(r'\d+\.\d{5,}', add), 'no host form and no figure of five places or more in what is appended')
    case(not re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', add) and '@' not in add, 'no identifier of a person`s form and no address in what is appended')
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and (not paras or new.count(b'\n') == ot.count(b'\n') + 2), 'the file a prefix of the composition, 2 line ends added (1 line)')
    print('b870 -- (R480)(9): THIS ACT`S LEDGER LINE FOR OPEN_TRAILS.md, mode own, %s (%s) ; THE OUTCOME OF (7): %s' % (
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
    rows = [dict(key='L1', texts_line=13, ot_line=n1, sha=sha(paras[0][2])[:16], outcome=out)]
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b870 -- (R480)(9): THIS ACT`S LEDGER LINE [L1] APPENDED TO OPEN_TRAILS.md BY tools/b870_ledgerlines.py own write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before ; %d bytes, sha256 %s after ; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'),
            '### one line, [L1] of block [L] ((R480)(9)) ; the outcome of (7)(%s) ; REGISTRY.md, ERRATA.md, FINDINGS.md and BIBLIOGRAPHY.md not written.' % out, '']
    bank += ["  [%s] b870`s texts :%d -> OPEN_TRAILS.md :%d, sha256 %s" % (r['key'], r['texts_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 1 ; OPEN_TRAILS.md :%d ; THE OUTCOME (7)(%s) ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (n1, out, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(D, 'b870_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(D, 'b870_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b870', mode='own', rows=rows, before=sha(ot), after=sha(new), read_back=eq, outcome=out), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


def main(argv):
    if len(argv) != 2 or argv[0] != 'own' or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run_own(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
