# -*- coding: utf-8 -*-
"""tools/b831_ledgers.py -- b831, (R441): THE LEDGER LINE [L1] in OPEN_TRAILS, carried at b831 from tools/b830_ledgers.py (scratch
mk_led831.py): the texts bank b831`s, [O] at :14 and [T](8) at :10, [C] (go) at :18; the outcome composed from b831`s [T](8) (the third
group`s sentence in the place of "The explicit formula and the criterion are not compiled", the fourth`s in the place of "The criterion is not
compiled"); the route kept where every sum over zeros is over psiConfig and no statement carries a term at 0 or 1; the groups b831`s four;
the names 120, this act`s 26. b830`s text follows. (R440)(7): THE LEDGER LINE [L1]. One line at OPEN_TRAILS' end, the block [O] (data/b830_texts.txt :14) as
it stands, with "its figures and its outcome set by the seat from the banks" after it: the outcome in the words of [T](8) (:10) for the case
the banks show, the groups each with its commit and run, the route check's readings, the prints, the lines, the dispatches and the branch of
the build with its head. Every figure is read from its bank at the run, none typed: the prints and their count
(data/b830_axiom_prints.txt), the route check (data/b830_route_check.txt), the lines (data/b830_files_differ.txt), the dispatches
(data/b830_dispatch_rows.json), the branch's head read at the kernel's clone. [C]: the corrigendum line (gn) stands in
data/b830_corrigendum.txt; this tool reads it there and writes it nowhere. No registry row, no source row and no line of MAP_OF_LEAN.

Carried from tools/b829_ledgers.py at b830 (the close's tools carried under the act's name) and committed before its run; its controls kept,
its figures and its sentence set to this act's. THE OUTCOME: composed from [T](8) for the case the banks show: the two required groups
compiled and the route check reading the route kept (no name of the real axis in code, no LambdaQZeros in code, the count at psiConfig), with
the third group's words where group (c) compiled and the fourth's after them where group (d) compiled too, joined as [T](8) places them
before "No statement takes a premise."; any other case holds the write, and its sentence is set by a mend committed before the run.

  ledgers dry|write   write: OPEN_TRAILS.md in the papers' repository; data/b830_ledgers.txt and .json, the text by its file, line and sha256.
  readback            one ls-remote of the papers' main; the line read by git show of that commit and compared by its sha256;
                      data/b830_ledgers_readback.txt.

No PLACE-papers line is printed but the text appended; the identifiers and the account are counted, never printed; no git write; nothing
fetched but one ls-remote of the kernel's branch at ledgers (its head at the remote equal to the clone's) and the one ls-remote of readback. A control not as wanted holds the whole write.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b831_worklist as K   # noqa: E402

ACT, NL, PP = 'b831', '\n', K.PP
EF = 'D:/SIDE-explicit-formula'
TEXTS, TEXTS_SHA = os.path.join(D, 'b831_texts.txt'), '78af9beab18fb03e'
CORR = os.path.join(D, 'b831_corrigendum.txt')
PP_PIN = K.PRE_PP[:8]    # ### the papers' HEAD before the act (PRE_PP, tools/b830_worklist.py); no papers commit at this act before this one
OT = 'OPEN_TRAILS.md'
LBANK, LJSON = os.path.join(D, 'b831_ledgers.txt'), os.path.join(D, 'b831_ledgers.json')
RBANK = os.path.join(D, 'b831_ledgers_readback.txt')
ORDER = 'NO ORDER NAMED'   # ### [O] names no order (data/b831_texts.txt :14): "No order is opened by this line"
O_HEAD = "THE BUILD OF THE CRITERION AT THE CLASS CHARACTER'S SEQUENCE AT DISCRIMINANT −23, ITS THIRD ACT"
O_LINE, T8_LINE, C_LINES = 14, 10, (18,)
BRANCH = 'push-b829-psi'
# ### (part, what, the kernel commit of the group, the dispatch item, the extra words)
GROUPS = (('(4)(a)', 'the rectangle at psiLam over the configuration psiConfig, with no term at 0 or at 1, its horizontals vanishing along the good heights, on whose whole psiLam has no zero by its functional equation, the contour in one statement', '0dcb42fb', 'rectangle', ''),
          ('(4)(b)', 'the line of the coefficients at psiFn, the sum over the zeros of psiConfig by its count, and the full line at psiLam with no term at 0 or at 1', '470b53c4', 'lines', ', after one dispatch that broke at 72d8db8c and its mend'),
          ('(4)(c)', 'the explicit formula with no pole term, famZeroSide (psiConfig hE) k = -primeTermQ (lc psiA) k + famArch control k for every even k of the class, the family\'s formula at the control cited in the file\'s head as the control of [T](5)(ii)', '2f79fcf6', 'formula', ', after one dispatch that broke at 7892fa48 and its mend'),
          ('(4)(d)', 'the criterion, -primeTermQ (lc psiA) k + famArch control k at least 0 at every k of the test class exactly when every zero of psiLam has real part 1/2, binding no edge, and beside it the field\'s arithmetic side and this one in one statement', '4a5ce557', 'criterion', ''))
PRINTS, ROUTE, DIFFER, ROWS = 'data/b831_axiom_prints.txt', 'data/b831_route_check.txt', 'data/b831_files_differ.txt', 'data/b831_dispatch_rows.json'
NAMED_BANKS = (PRINTS, ROUTE, DIFFER, ROWS)
NAMED_AHEAD = ('data/b831_closing.txt',)   # ### [O]'s own words name the closing page, written at this act's close after the line


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    sys.exit('### %s -- NOTHING WRITTEN' % msg)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def texts():
    with open(TEXTS, 'rb') as f:
        b = f.read()
    if sha(b)[:16] != TEXTS_SHA or b'\r' in b:
        die('THE TEXTS BANK IS NOT ITS BANKED BYTES (sha256 %s)' % sha(b)[:16])
    return b.decode('utf-8').split(NL)


NOT_BOTH = 'The explicit formula and the criterion are not compiled'
THIRD = 'The explicit formula with no pole term is compiled: the sum over the zeros is the archimedean term of the control less the sum over the coefficients. The criterion is not compiled'
NOT_CRIT = 'The criterion is not compiled'
FOURTH = 'The criterion is compiled on the branch, at no tag: that arithmetic side is at least 0 on the test class exactly when every zero of the function has real part 1/2'


def outcome(L, third, fourth):
    """b831's [T](8) sentence for "The two required groups compile and the route check reads the route kept", its quoted text from :10; with
    the third group compiled, THIRD in the place of NOT_BOTH; with the fourth too, FOURTH in the place of NOT_CRIT within it, as [T](8) says."""
    m = re.search(r'The two required groups compile and the route check reads the route kept: "([^"]+)"', L[T8_LINE - 1])
    if not m:
        die('[T](8)`S SENTENCE FOR THE TWO GROUPS COMPILED AND THE ROUTE KEPT NOT FOUND AT :%d' % T8_LINE)
    s = m.group(1)
    if ('With the third group: "%s" gives place to "%s"' % (NOT_BOTH, THIRD)) not in L[T8_LINE - 1]:
        die('[T](8)`S WORDS FOR THE THIRD GROUP NOT FOUND AT :%d' % T8_LINE)
    if ('With the fourth: that sentence and, in the place of "%s", "%s"' % (NOT_CRIT, FOURTH)) not in L[T8_LINE - 1]:
        die('[T](8)`S WORDS FOR THE FOURTH GROUP NOT FOUND AT :%d' % T8_LINE)
    if s.count(NOT_BOTH) != 1 or s.count(". No statement takes a premise.") != 1:
        die('THE SENTENCE`S PARTS NOT ONCE EACH')
    if third:
        s = s.replace(NOT_BOTH, THIRD)
        if fourth:
            s = s.replace(NOT_CRIT, FOURTH)
    return s


def bank(rel):
    p = os.path.join(RELAY, *rel.split('/'))
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def one(pat, text, what):
    m = re.search(pat, text)
    if not m:
        die('%s NOT READ (the pattern %r)' % (what, pat))
    return m


def figures():
    """Each figure from its bank: the prints' count, the route check's readings, the lines, the dispatches."""
    pr = bank(PRINTS)
    m = one(r'## THE COUNT: names (\d+) \(new (\d+), this act`s (\d+), the target NONE \(no one target at this act\)\) ; printed (\d+) ; within \[propext, Classical.choice, Quot.sound\] (\d+) ; '
            r'outside or sorryAx (\d+) ; absent (\d+) ; declaration line not read (\d+) ; CONTROLS (\d+) OF (\d+) AS WANTED', pr, 'THE PRINTS` COUNT')
    names, new, own, printed, within, outside, absent, nodecl, cok, cn = (int(x) for x in m.groups())
    run_pr = int(one(r'the last green dispatch: dispatch \d+, run (\d+)', pr, 'THE PRINTS` RUN').group(1))
    tip_pr = one(r'## SIDE-explicit-formula at ([0-9a-f]{8}), the head of push-b829-psi', pr, 'THE PRINTS` COMMIT').group(1)
    rc = bank(ROUTE)
    m = one(r'### THE ROUTE CHECK: theorems (\d+) in (\d+) files \((\d+) not at this commit\) ; sums over psiConfig (YES|NO) ; a term at 0 or 1 (NONE|PRESENT) ; '
            r'the citation (YES|NO|NOT AT THIS COMMIT) ; the criterion`s hypotheses (NONE|PRINTED|NOT AT THIS COMMIT)', rc, 'THE ROUTE CHECK`S FOOT')
    route = dict(theorems=int(m.group(1)), files=int(m.group(2)), absent=int(m.group(3)), sums=m.group(4), poles=m.group(5), cite=m.group(6), crit=m.group(7))
    route['control'] = 'THE CONTROL: another configuration with a pole term read sums NO' in rc and '-- AS WANTED' in rc
    route_tip = one(r'at SIDE-explicit-formula ([0-9a-f]{8}) \(the branch push-b829-psi\)', rc, 'THE ROUTE CHECK`S COMMIT').group(1)
    df = bank(DIFFER)
    m = one(r'lines added (\d+), removed (\d+)', df, 'THE LINES')
    added, removed = int(m.group(1)), int(m.group(2))
    d_tip = one(r'AND THE HEAD OF THE BRANCH OF THE BUILD ([0-9a-f]{8})', df, 'THE DIFFER`S COMMIT').group(1)
    d_ok = 'NO FILE STANDING AT v0.62 DIFFERS BEYOND THE ALLOWANCE: THE BRANCH OF THE BUILD AT %s MAY BE CONTINUED' % d_tip in df
    m = one(r'files differing (\d+) ; new (\d+) ;', df, 'THE FILES DIFFERING')
    nfiles, nnew = int(m.group(1)), int(m.group(2))
    rows = json.loads(bank(ROWS) or '[]')
    reads = [r for r in rows if r.get('verdict') and r.get('kernel') == 'SIDE-explicit-formula']
    return dict(names=names, new=new, own=own, printed=printed, within=within, outside=outside, absent=absent, nodecl=nodecl, p_ok=cok == cn, run_pr=run_pr,
                tip_pr=tip_pr, route=route, route_tip=route_tip, added=added, removed=removed, d_ok=d_ok, d_tip=d_tip, nfiles=nfiles, nnew=nnew,
                reads=reads)


def green(r):
    return bool(r) and r.get('verdict') == 'KERNEL' and r.get('sorry_warnings') == 0 and str(r.get('build_exit')) == '0' and r.get('built_equal') is True


def group_reads(f):
    """{item: the read of the dispatch at the group's commit}."""
    out = {}
    for _c, _w, at, item, _x in GROUPS:
        rs = [r for r in f['reads'] if r.get('item') == item and (r.get('built_ref') or '').startswith(at)]
        out[item] = rs[-1] if rs else None
    return out


def ids():
    import b779_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def compose(otext, sent, f, gr, head):
    grp = '; '.join('%s %s, at %s (run %d%s)' % (c, w, at, gr[item]['run'], extra) for c, w, at, item, extra in GROUPS if green(gr[item]))
    broke = sum(1 for r in f['reads'] if r.get('verdict') != 'KERNEL')
    rt = f['route']
    return (otext + ' The outcome, in the words of (R441)\'s [T](8): "%s" The groups, each COMPILED in SIDE-explicit-formula on the branch of the build %s '
            'with no sorry, each its own commit and its own dispatch with the restore on, read before the next was begun: %s. The route check: %d theorems in '
            '%d new files; every sum over zeros in a statement over psiConfig, whose carrier is every zero of psiLam: %s; a term at 0 or at 1 in a statement: %s; '
            'the family\'s formula at the control cited in the head of Formula.lean: %s. The prints, taken by name from '
            'the last green dispatch (run %d at %s): %d names, this act\'s %d among them, each within propext, Classical.choice and Quot.sound, none '
            'sorryAx. Lines added %d and removed %d between v0.62 and the branch\'s head, in %d files of Schema/Field23/Psi new at v0.62, b829\'s four '
            'the same as at dc7a3fed and b830\'s four as at 8ba2ccd0, and the print list; no other file standing at v0.62 differs. %d dispatches, each with the restore on, %d of them '
            'breaking and mended forward. No run from source was sent and no tag was cut; v0.61 and v0.62 unmoved. The branch of the build: %s at %s '
            '(relay %s, %s, %s, %s).'
            % (sent.replace('\u2019', "'"), BRANCH, grp, rt['theorems'], rt['files'], rt['sums'], rt['poles'], rt['cite'], f['run_pr'], f['tip_pr'],
               f['names'], f['own'], f['added'], f['removed'], f['nnew'], len(f['reads']), broke, BRANCH, head[:8], PRINTS, ROUTE, DIFFER, ROWS))


def ledgers(mode):
    import card as C
    import hostmask as HM
    import orders as O
    L = texts()
    otext = L[O_LINE - 1]
    f = figures()
    gr = group_reads(f)
    req = all(green(gr[i]) for i in ('rectangle', 'lines'))
    third = green(gr['formula'])
    fourth = third and green(gr['criterion'])
    rt = f['route']
    kept = rt['sums'] == 'YES' and rt['poles'] == 'NONE'
    if not (req and kept):
        die('THE BANKS DO NOT SHOW THE TWO REQUIRED GROUPS COMPILED WITH THE ROUTE KEPT: THE SENTENCE IS SET BY A MEND BEFORE THE RUN')
    sent = outcome(L, third, fourth)
    head = g(EF, 'rev-parse', 'refs/heads/%s' % BRANCH)[0].strip()
    line = compose(otext, sent, f, gr, head)
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    origin = g(PP, 'rev-parse', 'origin/main')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    base_o, rc = g(PP, 'show', 'HEAD:%s' % OT)
    if rc != 0:
        die('%s ABSENT AT THE PAPERS` HEAD' % OT)
    work_o = open(os.path.join(PP, OT), 'rb').read()
    OL = base_o.split(NL)
    new_o = base_o + NL + line + NL
    NO = new_o.split(NL)
    # ### the controls
    ob, oa = dict(O.read(OL)), dict(O.read(NO))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    named = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', line)))
    p_ord = sum(1 for l in OL if 'W-ORD-NO-SUCH-ORDER-PLANTED' in l)
    p_named = sum(1 for l in OL if ORDER in l)
    rel_banks = [(p, g(RELAY, 'cat-file', '-e', 'HEAD:%s' % p)[1] == 0) for p in NAMED_BANKS]
    ahead = [(p, g(RELAY, 'cat-file', '-e', 'HEAD:%s' % p)[1] == 0) for p in NAMED_AHEAD]
    remote_b = g(EF, 'ls-remote', 'origin', 'refs/heads/%s' % BRANCH)[0].split()
    remote_b = remote_b[0] if remote_b else ''
    grp_ok = all(g(EF, 'merge-base', '--is-ancestor', at, head)[1] == 0 for _c, _w, at, _i, _x in GROUPS)
    tags_ok = g(EF, 'rev-parse', 'v0.62^{}')[0].strip().startswith('ec8ac850') and g(EF, 'rev-parse', 'v0.61^{}')[0].strip().startswith('9644ae03')
    no_v063 = g(EF, 'rev-parse', '-q', '--verify', 'refs/tags/v0.63')[1] != 0
    corr = open(CORR, encoding='utf-8').read()
    P_OK = (NOT_BOTH in outcome(L, False, False) and THIRD not in outcome(L, False, False) and THIRD in outcome(L, True, False)
            and FOURTH not in outcome(L, True, False) and FOURTH in outcome(L, True, True) and NOT_CRIT not in outcome(L, True, True)
            and FOURTH not in outcome(L, False, True) and outcome(L, True, True).endswith('no zero is located and no inequality is decided.'))
    c_in = [(n, L[n - 1][:4], corr.count(L[n - 1])) for n in C_LINES]
    c_ot = [n for n in C_LINES if L[n - 1] in base_o]
    I = ids()
    low = (line + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines([line], sc).values())
    ctl = [('the texts bank at its banked bytes (sha256 %s): [O] at :%d opening "%s" ; [T](8)`s sentence at :%d' % (
                TEXTS_SHA, O_LINE, O_HEAD[:40], T8_LINE), otext.startswith(O_HEAD) and bool(sent)),
           ('the banks the line names committed at the relay`s HEAD: %s ; named ahead, written at the close: %s' % (
               ', '.join('%s %s' % (p, 'YES' if ok else 'NO') for p, ok in rel_banks), ', '.join('%s %s' % (p, 'NOT YET' if not ok else 'STANDS') for p, ok in ahead)),
            all(ok for _p, ok in rel_banks)),
           ('the prints: names %d, new %d, this act`s %d, printed %d, within the three %d, outside or sorryAx %d, absent %d, declaration line not read %d, its controls %s ; at %s, run %d' % (
               f['names'], f['new'], f['own'], f['printed'], f['within'], f['outside'], f['absent'], f['nodecl'], 'ALL AS WANTED' if f['p_ok'] else 'NOT ALL', f['tip_pr'], f['run_pr']),
            f['p_ok'] and f['outside'] == 0 and f['absent'] == 0 and f['names'] == f['printed'] == f['within'] == 120 and f['own'] == 26 and head.startswith(f['tip_pr'])
            and green(gr['criterion']) and gr['criterion']['run'] == f['run_pr']),
           ('the route check at %s: its control %s ; sums over psiConfig %s, a term at 0 or 1 %s, the citation %s, the criterion`s hypotheses %s, files not at the commit %d' % (
               f['route_tip'], 'AS WANTED' if rt['control'] else 'NOT AS WANTED', rt['sums'], rt['poles'], rt['cite'], rt['crit'], rt['absent']),
            rt['control'] and head.startswith(f['route_tip']) and kept and rt['cite'] == 'YES' and rt['crit'] == 'NONE' and rt['absent'] == 0),
           ('the files differing at %s: added %d, removed %d, files %d, new %d ; the verdict that the branch may be continued %s' % (
               f['d_tip'], f['added'], f['removed'], f['nfiles'], f['nnew'], 'READ' if f['d_ok'] else 'NOT READ'),
            f['d_ok'] and head.startswith(f['d_tip']) and f['removed'] == 0),
           ('the groups: %s' % ' ; '.join('%s %s' % (i, ('run %d %s' % (gr[i]['run'], gr[i]['verdict'])) if gr[i] else 'NOT READ') for _c, _w, _a, i, _x in GROUPS),
            req and grp_ok),
           ('the branch %s at the clone %s, at the remote %s ; v0.61 and v0.62 unmoved ; no v0.63' % (BRANCH, head[:8], remote_b[:8]),
            bool(head) and head == remote_b and tags_ok and no_v063),
           ('[C]: (go) once in data/b831_corrigendum.txt byte for byte (%s) ; in OPEN_TRAILS at HEAD %d ; written by this tool 0' % (
                ', '.join('%s %d' % (h, k) for _n, h, k in c_in), len(c_ot)), all(k == 1 for _n, _h, k in c_in) and not c_ot),
           ('the papers on main at %s, origin/main %s, the act`s pin %s (no papers commit before this one)' % (pp_head[:8], origin[:8], PP_PIN),
            branch == 'main' and pp_head.startswith(PP_PIN) and origin.startswith(PP_PIN)),
           ('OPEN_TRAILS` working file its bytes at HEAD, no carriage return, a final line end',
            work_o == base_o.encode('utf-8') and b'\r' not in work_o and base_o.endswith(NL)),
           ('the line enters absent from OPEN_TRAILS at HEAD, and once after the write', base_o.count(line) == 0 and new_o.count(line) == 1),
           ('the orders the line names: %s ; wanted none, [O] opening and naming no order (%s named at HEAD on %d lines)' % (', '.join(named) or 'none', ORDER, p_named),
            named == [] and p_named == 0),
           ('PLANTED: an order no line names counts 0 in OPEN_TRAILS (%d)' % p_ord, p_ord == 0),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, after the write %d ; moved %s ; %s %s before and %s after (no order opened by this line)' % (
               len(ob), len(oa), moved or 'none', ORDER, (ob.get(ORDER) or {}).get('status'), (oa.get(ORDER) or {}).get('status')),
            not moved and set(oa) == set(ob) and (ob.get(ORDER) or {}).get('status') == (oa.get(ORDER) or {}).get('status')),
           ('the line`s backticks paired (%d)' % line.count('`'), line.count('`') % 2 == 0),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (%d to %d lines)' % (len(OL) - 1, len(NO) - 1), new_o.startswith(base_o)),
           ('the author`s identifiers, the account and a host`s address in the line: %d (%d read, never printed)' % (idn, len(I)), idn == 0 and len(I) >= 4),
           ('the card`s screens over the line: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the line: %d' % HM.count(line), HM.count(line) == 0),
           ('PLANTED: the third group`s sentence alone, the fourth`s within it, neither without the third, the closing words standing: %s' % ('AS READ' if P_OK else 'NOT AS READ'), P_OK)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R441) [O] AND [C]: THE LEDGER LINE [L1], READ %s by tools/b831_ledgers.py %s; the papers` repository at HEAD %s' % (
             ACT, utc(), mode, pp_head[:8]),
         '### [O]: the block [O] (data/b831_texts.txt :%d) whole, its figures and its outcome after it, the outcome in [T](8)`s words (:%d), one line'
         % (O_LINE, T8_LINE),
         '### at OPEN_TRAILS` end, a blank line before it; each figure read from its bank. [C]: (go) stands in data/b831_corrigendum.txt, as the ruling',
         '### places them; none written here. No folder, file name or path of the author`s. No registry row, no source row and no line of MAP_OF_LEAN ((7)).', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '### ### **(7) [O] 1 OF 1, %s %s AFTER IT ; [C] %d OF %d IN THE CORRIGENDUM BANK ; THE THIRD GROUP %s ; THE FOURTH GROUP %s ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        ORDER, (oa.get(ORDER) or {}).get('status'), sum(1 for _n, _h, k in c_in if k == 1), len(C_LINES), 'IN THE SENTENCE' if third else 'NOT IN IT', 'IN THE SENTENCE' if fourth else 'NOT IN IT',
        sum(1 for _w, o in ctl if o), len(ctl), ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE TEXT TO BE SET (OPEN_TRAILS.md)')
    print('    ' + line)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED')
    for p in (LBANK, LJSON):
        if os.path.exists(p):
            die('%s STANDS ALREADY' % os.path.basename(p))
    p = os.path.join(PP, OT)
    data = new_o.encode('utf-8')
    with open(p + '.tmp', 'wb') as fh:
        fh.write(data)
    os.replace(p + '.tmp', p)
    if open(p, 'rb').read() != data:
        die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)' % OT)
    led = [dict(key='L1', file=OT, line=NO.index(line, len(OL) - 1) + 1, sha256=sha(line))]
    LP = P + ['', '## THE LINES WRITTEN: key | file | line | sha256 of the text']
    LP += ['  [%s] | %s | :%d | %s' % (r['key'], r['file'], r['line'], r['sha256'][:16]) for r in led]
    LP += ['', '## THE TEXT SET', '    ' + line]
    LP += ['', '### ### **WRITTEN: OPEN_TRAILS %d TO %d LINES, sha256 %s ; TEXTS 1 OF 1.**' % (len(OL) - 1, len(NO) - 1, sha(new_o)[:16])]
    out = NL.join(LP) + NL
    if sum(out.lower().count(x.lower()) for x in I) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILE WRITTEN; READ IT)')
    body = json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, lines=led, trail_sha256=sha(new_o), orders_moved=moved,
                           corrigendum_in=CORR.replace(RELAY + os.sep, '').replace('\\', '/'), controls=[[w, o] for w, o in ctl]),
                      ensure_ascii=False, indent=1) + NL
    with open(LBANK, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(out)
    with open(LJSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(body)
    print('')
    print(NL.join(LP[len(P):]))
    print('written OPEN_TRAILS.md in the papers` repository; data/b831_ledgers.txt and .json')
    return 0


def readback():
    if os.path.exists(RBANK):
        die('%s STANDS ALREADY' % os.path.basename(RBANK))
    j = json.load(open(LJSON, encoding='utf-8'))
    r = subprocess.run(['git', '-C', PP, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True)
    tip = (r.stdout.decode().split() or [''])[0]
    head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    P = ['%s -- (R441): THE LEDGER LINE READ BACK AT THE PAPERS` REMOTE (%s, tools/b831_ledgers.py readback, read only but this bank)' % (ACT, utc()),
         '### one ls-remote of the papers` main: %s ; the line read by git show of that commit, compared with its sha256 in data/b831_ledgers.json' % tip[:8], '']
    eq = 0
    L = g(PP, 'show', '%s:%s' % (tip, OT))[0].split(NL) if tip else []
    for x in j['lines']:
        ok = 1 <= x['line'] <= len(L) and sha(L[x['line'] - 1]) == x['sha256']
        eq += ok
        P.append('  [%s] | %s | :%d | %s' % (x['key'], x['file'], x['line'], 'EQUAL AT THE REMOTE' if ok else 'NOT EQUAL AT THE REMOTE'))
    P += ['', '### ### **READ BACK AT THE REMOTE MAIN %s: %d OF %d EQUAL ; THE TIP THE ACT PUSHED %s.**' % (tip[:8], eq, len(j['lines']),
                                                                                                    'YES' if tip and tip == head else 'NO')]
    out = NL.join(P) + NL
    print(out, end='')
    with open(RBANK, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(out)
    return 0 if eq == len(j['lines']) else 1


def main(argv):
    if len(argv) == 2 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1])
    if argv == ['readback']:
        return readback()
    sys.exit('usage: tools/b831_ledgers.py ledgers dry|write | readback')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
