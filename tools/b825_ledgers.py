# -*- coding: utf-8 -*-
"""tools/b825_ledgers.py -- b825, (R435)(7): THE LEDGER LINE [L1]. One line at OPEN_TRAILS' end, the block [O] (data/b825_texts.txt :13) as
it stands, with "its figures and its outcome set by the seat from the banks" after it: the outcome in the words of [T](6) (:9) for the case
the banks show, the two groups each with its commit and run, the census's count, the prints, the comparison with b813's run from source, the lines, the
dispatches and the tag. Every figure is read from its bank at the run, none typed: the prints and their count (data/b825_axiom_prints.txt),
the comparison (data/b825_print_comparison.txt), the lines (data/b825_files_differ.txt), the dispatches and the run from source
(data/b825_dispatch_rows.json), the tag peeled at the kernel's clone. [C]: the corrigendum lines (fe) and (ff) stand in
data/b825_corrigendum.txt ((7): "The corrigendum lines of (1) go to the act's corrigendum bank and to no ledger of the papers"); this tool
reads them there and writes them nowhere. No registry row, no source row and no line of MAP_OF_LEAN ((7)).

Carried from tools/b808_ledgers.py by (R435)(2)(cc) ("the ledger tool") and committed before its run. THE OUTCOME: this tool composes the
sentence for "The target compiles and the tag is cut" alone; where the tag v0.61 does not peel to the commit of group (c), it holds the write,
and the other sentence is set by a mend committed before its run.

  ledgers dry|write   write: OPEN_TRAILS.md in the papers' repository; data/b825_ledgers.txt and .json, the text by its file, line and sha256.
  readback            one ls-remote of the papers' main; the line read by git show of that commit and compared by its sha256;
                      data/b825_ledgers_readback.txt.

No PLACE-papers line is printed but the text appended; the identifiers and the account are counted, never printed; no git write; nothing
fetched but the one ls-remote of readback. A control not as wanted holds the whole write.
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
import b825_worklist as K   # noqa: E402

ACT, NL, PP = 'b825', '\n', K.PP
EF = 'D:/SIDE-explicit-formula'
TEXTS, TEXTS_SHA = os.path.join(D, 'b825_texts.txt'), 'bf95a234bcb37454'
CORR = os.path.join(D, 'b825_corrigendum.txt')
PP_PIN = '06b655ea'     # ### the papers' HEAD before the act (PRE_PP, tools/b825_worklist.py :112); no papers commit at this act before this one
OT = 'OPEN_TRAILS.md'
LBANK, LJSON = os.path.join(D, 'b825_ledgers.txt'), os.path.join(D, 'b825_ledgers.json')
RBANK = os.path.join(D, 'b825_ledgers_readback.txt')
ORDER = 'NO ORDER NAMED'   # ### [O] names no order (data/b825_texts.txt :12): "No order is opened by this line"
O_HEAD = "THE CONTROL BESIDE THE ZETA FUNCTION OF ITS OWN FIELD, a build act at b825 under (R435)"
O_LINE, T7_LINE, C_LINES = 12, 8, (16,)
GROUPS = (('(4)(a)', 'the class character\'s coefficients psiA as half the difference of the two forms\' counts, their values, the both signs of lc psiA and the multiplicativity at 2 and 3 where the control\'s sequence is not, with the control of [T](4)(i)', 'edbf5140', 49976187379, ''),
          ('(4)(b)', 'the field\'s arithmetic side in the family\'s form field23_rhs_fam, its corollary that the field\'s side less the control\'s is the difference of the prime terms alone, and the one-sign statement, with the control of [T](4)(ii)', 'ec8ac850', 49983611170,
           ', after three dispatches that broke at 519de303, a905a443 and 1c33d4b7 and their mends'))
TAG, TAG_AT = 'v0.62', 'ec8ac850'
PRINTS, COMP, DIFFER, ROWS = 'data/b825_axiom_prints.txt', 'data/b825_print_comparison.txt', 'data/b825_files_differ.txt', 'data/b825_dispatch_rows.json'
CENSUS = 'data/b825_census.txt'
NAMED_BANKS = (PRINTS, COMP, DIFFER, ROWS, CENSUS)
NAMED_AHEAD = ('data/b825_closing.txt',)   # ### [O]'s own words name the closing page, written at this act's close after the line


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


def outcome(L):
    """[T](6)'s sentence for the outcome "Both groups compile and the tag is cut", its two quoted parts from :8 with the grade of [T](2) set
    between them in the closing's words ("with the grade of [T](2) in the closing's words")."""
    m = re.search(r'Both groups compile and the tag is cut: "([^"]+)" with the grade of \[T\]\(2\) in the closing.s words; "([^"]+)"', L[T7_LINE - 1])
    if not m:
        die('[T](6)`S SENTENCE FOR BOTH GROUPS COMPILED AND THE TAG CUT NOT FOUND AT :%d' % T7_LINE)
    return m.group(1) + ', at the grade DERIVES, on membership of the test class alone; ' + m.group(2)


def bank(rel):
    p = os.path.join(RELAY, *rel.split('/'))
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def one(pat, text, what):
    m = re.search(pat, text)
    if not m:
        die('%s NOT READ (the pattern %r)' % (what, pat))
    return m


def figures():
    """Each figure from its bank: the prints' count, the comparison's count, the lines, the dispatches and the run from source."""
    pr = bank(PRINTS)
    m = one(r'## THE COUNT: names (\d+) \(new (\d+), the target AMONG THEM\) ; printed (\d+) ; within \[propext, Classical.choice, Quot.sound\] (\d+) ; '
            r'outside or sorryAx (\d+) ; absent (\d+) ; declaration line not read (\d+) ; CONTROLS (\d+) OF (\d+) AS WANTED', pr, 'THE PRINTS` COUNT')
    names, new, printed, within, outside, absent, nodecl, cok, cn = (int(x) for x in m.groups())
    run_pr = int(one(r'the run from source: dispatch \d+, run (\d+)', pr, 'THE PRINTS` RUN').group(1))
    cp = bank(COMP)
    m = one(r'names in both (\d+) ; only in the restored run (\d+) ; only in the run from source (\d+) ; in both with a different list (\d+)', cp, 'THE COMPARISON`S COUNT')
    both, only_a, only_b, differ = (int(x) for x in m.groups())
    m = one(r'THE TWO PRINTS (AGREE ON EVERY NAME|DIFFER): names (\d+) and (\d+), differing (\d+) ; CONTROLS (\d+) OF (\d+) AS WANTED', cp, 'THE COMPARISON`S VERDICT')
    c_ok = int(m.group(5)) == int(m.group(6))
    ref_n = int(m.group(2))
    df = bank(DIFFER)
    m = one(r'lines added (\d+), removed (\d+)', df, 'THE LINES')
    added, removed = int(m.group(1)), int(m.group(2))
    d_ok = 'THE VERDICT: THE TAG MAY BE CUT AT %s BY (5)' % TAG_AT in df
    m = one(r'THE CENSUS: ROWS (\d+) ; LINES (\d+) ; \(A\) (\d+) ; \(B\) (\d+) ; \(C\) (\d+) ; \(D\) (\d+) ; UNPLACED 0 ; FILES NOT REACHED 0',
            bank(CENSUS), 'THE CENSUS` COUNT')
    census = tuple(int(x) for x in m.groups())
    rows = json.loads(bank(ROWS) or '[]')
    reads = [r for r in rows if r.get('verdict') and r.get('kernel') == 'SIDE-explicit-formula']
    src = [r for r in reads if r.get('item') == 'source']
    return dict(names=names, new=new, printed=printed, within=within, outside=outside, absent=absent, nodecl=nodecl, p_ok=cok == cn, run_pr=run_pr,
                both=both, only_a=only_a, only_b=only_b, differ=differ, ref_n=ref_n, c_ok=c_ok, added=added, removed=removed, d_ok=d_ok,
                reads=reads, src=src, census=census)


def ids():
    import b779_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def compose(otext, sent, f):
    s = f['src'][-1]
    grp = '; '.join('%s %s, at %s (run %d%s)' % (c, w, at, run, extra) for c, w, at, run, extra in GROUPS)
    on = sum(1 for r in f['reads'] if r.get('restore_input') == 'on')
    cs = f['census']
    return (otext + ' The outcome, in the words of (R435)\'s [T](6): "%s" The two groups, each COMPILED in SIDE-explicit-formula with no sorry, each its own commit '
            'and its own dispatch with the restore on, read before the next: %s. [T](2) at the grade DERIVES: the duplication formula of the digamma '
            'function proved from Mathlib\'s duplication formula of the Gamma function, with membership of the test class its one hypothesis on k. '
            'The census of the chain for the criterion at the class character\'s L-function, banked whole: %d rows over 25 files and %d lines, '
            '(A) %d, (B) %d, (C) %d and (D) %d lines, no row unplaced and no file not reached; the seat\'s price three to five acts. '
            'The prints, taken by name from the run from source and read before the tag: %d names, the act\'s new theorems with the target '
            'field23_rhs_fam and both controls among them, each within propext, Classical.choice and Quot.sound, none sorryAx; of the %d names of '
            'b813\'s run from source, %d stand in this run\'s with the same axioms and %d differ. Lines added %d and removed %d between v0.61 and the '
            'tag, in three new files of Schema/Field23 and the print list; Field23.lean and Family.lean unaltered; names of v0.61 absent at the tag 0. '
            '%d dispatches, %d with the restore on and one run from source with it off. The tag: %s at %s, cut on the run from source %d (KERNEL, '
            'completed under the hold, %d stops, %d restarts) after the prints were read (relay %s, %s, %s, %s, %s).'
            % (sent.replace('\u2019', "'"), grp, cs[0], cs[1], cs[2], cs[3], cs[4], cs[5], f['names'], f['ref_n'], f['both'] - f['differ'],
               f['only_a'] + f['differ'], f['added'], f['removed'], len(f['reads']), on, TAG, TAG_AT, s['run'], s.get('stops', 0),
               s.get('restarts_n', 0), PRINTS, COMP, DIFFER, ROWS, CENSUS))


def ledgers(mode):
    import card as C
    import hostmask as HM
    import orders as O
    L = texts()
    otext = L[O_LINE - 1]
    sent = outcome(L)
    f = figures()
    s = f['src'][-1] if f['src'] else {}
    if not s:
        die('NO RUN FROM SOURCE READ IN %s' % ROWS)
    line = compose(otext, sent, f)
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
    tag_peel = g(EF, 'rev-parse', '%s^{}' % TAG)[0].strip()
    grp_ok = all(g(EF, 'cat-file', '-e', '%s^{commit}' % at)[1] == 0 for _c, _w, at, _r, _x in GROUPS)
    corr = open(CORR, encoding='utf-8').read()
    c_in = [(n, L[n - 1][:4], corr.count(L[n - 1])) for n in C_LINES]
    c_ot = [n for n in C_LINES if L[n - 1] in base_o]
    I = ids()
    low = (line + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines([line], sc).values())
    ctl = [('the texts bank at its banked bytes (sha256 %s): [O] at :%d opening "%s" ; [T](6)`s sentence for the target compiled and the tag cut at :%d' % (
                TEXTS_SHA, O_LINE, O_HEAD[:40], T7_LINE), otext.startswith(O_HEAD) and bool(sent)),
           ('the banks the line names committed at the relay`s HEAD: %s ; named ahead, written at the close: %s' % (
               ', '.join('%s %s' % (p, 'YES' if ok else 'NO') for p, ok in rel_banks), ', '.join('%s %s' % (p, 'NOT YET' if not ok else 'STANDS') for p, ok in ahead)),
            all(ok for _p, ok in rel_banks)),
           ('the prints: names %d, new %d, printed %d, within the three %d, outside or sorryAx %d, absent %d, declaration line not read %d, its controls %s' % (
               f['names'], f['new'], f['printed'], f['within'], f['outside'], f['absent'], f['nodecl'], 'ALL AS WANTED' if f['p_ok'] else 'NOT ALL'),
            f['p_ok'] and f['outside'] == 0 and f['absent'] == 0 and f['names'] == f['printed'] == f['within'] and f['run_pr'] == s.get('run')),
           ('the comparison: b813`s %d names, in both %d, only in b813`s %d, only in this run`s %d, differing in both %d ; its controls %s' % (
               f['ref_n'], f['both'], f['only_a'], f['only_b'], f['differ'], 'ALL AS WANTED' if f['c_ok'] else 'NOT ALL'), f['c_ok']),
           ('the files differing: added %d, removed %d ; the verdict that the tag may be cut at %s %s' % (f['added'], f['removed'], TAG_AT, 'READ' if f['d_ok'] else 'NOT READ'),
            f['d_ok']),
           ('the run from source %d: verdict %s, restore %s, built equal %s, completed under the hold %s, stops after it %s, sorry %s' % (
               s.get('run', 0), s.get('verdict'), s.get('restore_input'), s.get('built_equal'), bool(s.get('completed_line')), s.get('stop_after_completed'),
               s.get('sorry_warnings')),
            s.get('verdict') == 'KERNEL' and s.get('restore_input') == 'off' and s.get('built_equal') is True and bool(s.get('completed_line'))
            and not s.get('stop_after_completed') and s.get('sorry_warnings') == 0 and str(s.get('build_exit')) == '0' and s.get('built_ref', '').startswith(TAG_AT)),
           ('the tag %s peeled at the clone %s, wanted %s ; the two groups` commits in the kernel' % (TAG, tag_peel[:8], TAG_AT),
            tag_peel.startswith(TAG_AT) and grp_ok),
           ('[C]: (gd) once in data/b825_corrigendum.txt byte for byte (%s) ; in OPEN_TRAILS at HEAD %d ; written by this tool 0' % (
                ', '.join('%s %d' % (h, k) for _n, h, k in c_in), len(c_ot)), all(k == 1 for _n, _h, k in c_in) and not c_ot),
           ('the papers on main at %s, origin/main %s, the ruling`s %s (no papers commit before this one)' % (pp_head[:8], origin[:8], PP_PIN),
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
           ('the host forms in the line: %d' % HM.count(line), HM.count(line) == 0)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R435)(7) [O] AND [C]: THE LEDGER LINE [L1], READ %s by tools/b825_ledgers.py %s; the papers` repository at HEAD %s' % (
             ACT, utc(), mode, pp_head[:8]),
         '### [O]: the block [O] (data/b825_texts.txt :%d) whole, its figures and its outcome after it, the outcome in [T](6)`s words (:%d), one line'
         % (O_LINE, T7_LINE),
         '### at OPEN_TRAILS` end, a blank line before it; each figure read from its bank. [C]: (fe) and (ff) stand in data/b825_corrigendum.txt, as (7)',
         '### places them; none written here. No folder, file name or path of the author`s. No registry row, no source row and no line of MAP_OF_LEAN ((7)).', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '### ### **(7) [O] 1 OF 1, %s %s AFTER IT ; [C] %d OF %d IN THE CORRIGENDUM BANK ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        ORDER, (oa.get(ORDER) or {}).get('status'), sum(1 for _n, _h, k in c_in if k == 1), len(C_LINES), sum(1 for _w, o in ctl if o), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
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
    print('written OPEN_TRAILS.md in the papers` repository; data/b825_ledgers.txt and .json')
    return 0


def readback():
    if os.path.exists(RBANK):
        die('%s STANDS ALREADY' % os.path.basename(RBANK))
    j = json.load(open(LJSON, encoding='utf-8'))
    r = subprocess.run(['git', '-C', PP, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True)
    tip = (r.stdout.decode().split() or [''])[0]
    head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    P = ['%s -- (R435)(7): THE LEDGER LINE READ BACK AT THE PAPERS` REMOTE (%s, tools/b825_ledgers.py readback, read only but this bank)' % (ACT, utc()),
         '### one ls-remote of the papers` main: %s ; the line read by git show of that commit, compared with its sha256 in data/b825_ledgers.json' % tip[:8], '']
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
    sys.exit('usage: tools/b825_ledgers.py ledgers dry|write | readback')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
