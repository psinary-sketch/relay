# -*- coding: utf-8 -*-
"""tools/b832_ledgers.py -- b832, (R442)(6), (7): THE LEDGER LINE [L1] in OPEN_TRAILS, carried at b832 from tools/b831_ledgers.py by (R442)(2)(eh):
its frame, its controls on the papers' file, the orders, the identifiers and the screens kept; its sentence and its figures set to this act's.
The texts bank b832's: [O] at :7, [T](2) at :3, [C] (gp) at :11. One line at OPEN_TRAILS' end, the block [O] as it stands, with "its figures and
its outcome set by the seat from the banks" after it: THE OUTCOME in the words of [T](2) for the case the banks show -- the tag cut: [T](2)'s
first quoted sentence whole; no tag cut: its second, "The build at the class character's sequence stands on its branch at" the head, "its
criterion compiled at restored builds; no tag was cut at b832 because" the clause of (4) that held it, in the seat's words (HELD below, set by
a mend committed before the run where the banks show that case). THE FIGURES, each read from its bank at the run, none typed: the run from
source (data/b832_dispatch_rows.json, the read of dispatch 1); the prints by name (data/b832_axiom_prints.txt); the comparison with b825's run
(data/b832_print_comparison.txt); the bank of (5) (data/b832_statements.txt); the tag, main and the tags v0.61 and v0.62 read at the kernel's
clone and by one ls-remote of the kernel's remote. [C]: (gp) stands in data/b832_corrigendum.txt; this tool reads it there and writes it
nowhere. No registry row, no source row and no line of MAP_OF_LEAN ((7)).

  ledgers dry|write   write: OPEN_TRAILS.md in the papers' repository; data/b832_ledgers.txt and .json, the text by its file, line and sha256.
  readback            one ls-remote of the papers' main; the line read by git show of that commit and compared by its sha256;
                      data/b832_ledgers_readback.txt.

No PLACE-papers line is printed but the text appended; the identifiers and the account are counted, never printed; no git write; nothing
fetched but one ls-remote of the kernel at ledgers and the one ls-remote of the papers at readback. A control not as wanted holds the whole write.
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
import b832_worklist as K   # noqa: E402

ACT, NL, PP = 'b832', '\n', K.PP
EF = 'D:/SIDE-explicit-formula'
TEXTS, TEXTS_SHA = os.path.join(D, 'b832_texts.txt'), '2c2d595c81ef7940'
CORR = os.path.join(D, 'b832_corrigendum.txt')
PP_PIN = K.PRE_PP[:8]    # ### the papers' HEAD before the act (PRE_PP, tools/b832_worklist.py); no papers commit at this act before this one
OT = 'OPEN_TRAILS.md'
LBANK, LJSON = os.path.join(D, 'b832_ledgers.txt'), os.path.join(D, 'b832_ledgers.json')
RBANK = os.path.join(D, 'b832_ledgers_readback.txt')
ORDER = 'NO ORDER NAMED'   # ### [O] names no order (data/b832_texts.txt :7): "No order is opened by this line"
O_HEAD = "THE BUILD OF THE CRITERION AT THE CLASS CHARACTER'S SEQUENCE AT DISCRIMINANT −23, ITS CLOSING ACT"
O_LINE, T2_LINE, C_LINES = 7, 3, (11,)
BRANCH, TIP, BASE, TAG = 'push-b829-psi', '4a5ce557', 'ec8ac850', 'v0.63'
REF = 49986107085   # ### b825's run from source
HELD = None   # ### no tag cut: the clause of (4) that held it, in the seat's words, set by a mend committed before the run where the banks show it
PRINTS, COMP, STMTS, ROWS = 'data/b832_axiom_prints.txt', 'data/b832_print_comparison.txt', 'data/b832_statements.txt', 'data/b832_dispatch_rows.json'
# ### mended at b832 after the tag was cut: the bank of (5) with the tag is data/b832_statements_tagged.txt, the untagged bank pushed and kept
# ### (a pushed bank is never rewritten); read where it stands
if os.path.isfile(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'b832_statements_tagged.txt')):
    STMTS = 'data/b832_statements_tagged.txt'
NAMED_BANKS = (PRINTS, COMP, STMTS, ROWS)
NAMED_AHEAD = ('data/b832_closing.txt',)   # ### [O]'s own words name the closing page, written at this act's close after the line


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


def outcome(L, cut, held=None):
    """(R442)'s [T](2) at :3: the tag cut, its first quoted sentence whole; no tag cut, its second quoted part, the head, its third quoted part
    and the clause of (4) that held it in the seat's words."""
    l = L[T2_LINE - 1]
    q = re.findall(r'"([^"]+)"', l)
    if len(q) != 3 or not l.startswith('[T](2) THE SENTENCE FOR EACH OUTCOME. The tag is cut: "') or 'No tag is cut: "' not in l:
        die('[T](2)`S THREE QUOTED PARTS NOT READ AT :%d' % T2_LINE)
    if cut:
        return q[0]
    if not held:
        die('NO TAG CUT AND NO CLAUSE OF (4) SET IN HELD: THE SENTENCE IS SET BY A MEND BEFORE THE RUN')
    return '%s %s, %s %s.' % (q[1], TIP, q[2], held.rstrip('.'))


def bank(rel):
    p = os.path.join(RELAY, *rel.split('/'))
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def one(pat, text, what):
    m = re.search(pat, text)
    if not m:
        die('%s NOT READ (the pattern %r)' % (what, pat))
    return m


def figures():
    """Each figure from its bank: the run's read, the prints' count, the comparison's counts, the statements' foot."""
    rows = json.loads(bank(ROWS) or '[]')
    reads = [r for r in rows if r.get('kind') == 'read' and r.get('kernel') == 'SIDE-explicit-formula' and r.get('item') == 'source']
    sends = [r for r in rows if r.get('kind') == 'dispatch' and r.get('item') == 'source']
    rd = reads[-1] if reads else None
    pr = bank(PRINTS)
    m = one(r'## THE COUNT: names (\d+) \(new (\d+), b831`s (\d+), the target NONE \(no one target at this act\)\) ; printed (\d+) ; within \[propext, Classical.choice, Quot.sound\] (\d+) ; '
            r'outside or sorryAx (\d+) ; absent (\d+) ; declaration line not read (\d+) ; CONTROLS (\d+) OF (\d+) AS WANTED', pr, 'THE PRINTS` COUNT')
    names, new, own, printed, within, outside, absent, nodecl, cok, cn = (int(x) for x in m.groups())
    run_pr = int(one(r'the run from source: dispatch \d+, run (\d+)', pr, 'THE PRINTS` RUN').group(1))
    tip_pr = one(r'## SIDE-explicit-formula at ([0-9a-f]{8}), the head of push-b829-psi', pr, 'THE PRINTS` COMMIT').group(1)
    cp = bank(COMP)
    m = one(r'names in both (\d+) ; only in the restored run (\d+) ; only in the run from source (\d+) ; in both with a different list (\d+) ; error lines (\d+) and (\d+)', cp, 'THE COMPARISON`S COUNTS')
    both, only_ref, only_src, diff, err_a, err_b = (int(x) for x in m.groups())
    c_ctl = one(r'CONTROLS (\d+) OF (\d+) AS WANTED\.\*\*', cp, 'THE COMPARISON`S CONTROLS')
    c_ok = c_ctl.group(1) == c_ctl.group(2)
    c_run = int(one(r'THE AXIOMS FILE OF RUN (\d+) \(FROM SOURCE\) BESIDE THAT OF RUN %d' % REF, cp, 'THE COMPARISON`S RUNS').group(1))
    st = bank(STMTS)
    m = one(r'FILES (\d+) ; DECLARATIONS (\d+) ; CITABLE ITEMS (\d+), NAMES (\d+), NOT FOUND (\d+) ;[^\n]* AT ([0-9a-f]{8}) ; ([^\n*]+?)\.?\*\*', st, 'THE STATEMENTS` FOOT')
    sfiles, decls, items, snames, snf, s_at, s_tag = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5), m.group(6), m.group(7).strip()
    return dict(rd=rd, sends=sends, names=names, new=new, own=own, printed=printed, within=within, outside=outside, absent=absent, nodecl=nodecl,
                p_ok=cok == cn, run_pr=run_pr, tip_pr=tip_pr, both=both, only_ref=only_ref, only_src=only_src, diff=diff, err_a=err_a, err_b=err_b,
                c_ok=c_ok, c_run=c_run, sfiles=int(sfiles), decls=int(decls), items=int(items), snames=int(snames), snf=int(snf), s_at=s_at, s_tag=s_tag)


def green(r):
    """(4)(iv): KERNEL with exit 0, COMPLETED UNDER THE HOLD with no stop after it, no sorry, the built ref equal, the restore off."""
    return (bool(r) and r.get('verdict') == 'KERNEL' and r.get('sorry_warnings') == 0 and str(r.get('build_exit')) == '0' and r.get('built_equal') is True
            and str(r.get('completed_line') or '').startswith('COMPLETED UNDER THE HOLD') and r.get('stop_after_completed') == 0 and r.get('restore_input') == 'off')


def remote_refs():
    out, rc = g(EF, 'ls-remote', 'origin')
    refs = {}
    for l in out.splitlines():
        p = l.split('\t')
        if len(p) == 2:
            refs[p[1]] = p[0]
    return refs, rc


def ids():
    import b779_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def compose(otext, sent, f, k, cut):
    rd = f['rd']
    if cut:
        tagw = ('THE TAG: %s CUT at %s, its object %s, peeled equal at the remote; main at the remote %s, brought forward from %s, a forward move; '
                'the clone\'s main at %s; v0.61 and v0.62 unmoved' % (TAG, k['tag_peel'][:8], k['tag_obj'][:8], k['r_main'][:8], BASE, k['l_main'][:8]))
    else:
        tagw = 'THE TAG: NOT CUT; main at the remote %s, not moved; v0.61 and v0.62 unmoved' % k['r_main'][:8]
    return (otext + ' The outcome, in the words of (R442)\'s [T](2): "%s" THE RUN FROM SOURCE: dispatch %d, run %d, at %s on %s with the restore off: '
            'verdict %s, build exit %s, sorry warnings %d, the built ref %s, stops %d, restarts %d, the line "%s", stops after it %d, build %.1f min, run %.1f min. '
            'THE PRINTS by name from that run (relay %s): %d names, b831\'s %d among them, each within propext, Classical.choice and Quot.sound, none '
            'sorryAx, absent %d. THE COMPARISON with b825\'s run from source %d (relay %s): names in both %d, in both with a different list %d, only in '
            'b825\'s run %d, only in this run %d, error lines %d and %d. %s. THE BANK OF THE BUILD\'S STATEMENTS (relay %s): %d files, %d declarations, '
            '%d statements a paper may cite set apart (%d names), at %s, %s. The branch of the build %s stands at %s and is not removed.'
            % (sent, rd['n'], rd['run'], TIP, BRANCH, rd['verdict'], rd['build_exit'], rd['sorry_warnings'], 'EQUAL' if rd['built_equal'] else 'NOT EQUAL',
               rd['stops'], rd['restarts_n'], rd['completed_line'], rd['stop_after_completed'], rd['build_min'], rd['run_min'],
               PRINTS, f['names'], f['own'], f['absent'], REF, COMP, f['both'], f['diff'], f['only_ref'], f['only_src'], f['err_a'], f['err_b'],
               tagw, STMTS, f['sfiles'], f['decls'], f['items'], f['snames'], f['s_at'], f['s_tag'], BRANCH, TIP))


def ledgers(mode):
    import card as C
    import hostmask as HM
    import orders as O
    L = texts()
    otext = L[O_LINE - 1]
    f = figures()
    rd = f['rd']
    refs, rrc = remote_refs()
    k = dict(r_main=refs.get('refs/heads/main', ''), r_branch=refs.get('refs/heads/%s' % BRANCH, ''), r_tag=refs.get('refs/tags/%s' % TAG, ''),
             r_peel=refs.get('refs/tags/%s^{}' % TAG, ''), r61=refs.get('refs/tags/v0.61^{}', ''), r62=refs.get('refs/tags/v0.62^{}', ''),
             l_main=g(EF, 'rev-parse', 'refs/heads/main')[0].strip(), head=g(EF, 'rev-parse', 'refs/heads/%s' % BRANCH)[0].strip(),
             tag_obj=g(EF, 'rev-parse', '-q', '--verify', 'refs/tags/%s' % TAG)[0].strip(), tag_peel=g(EF, 'rev-parse', '-q', '--verify', '%s^{}' % TAG)[0].strip(),
             l61=g(EF, 'rev-parse', 'v0.61^{}')[0].strip(), l62=g(EF, 'rev-parse', 'v0.62^{}')[0].strip())
    cut = bool(k['tag_obj']) and k['tag_peel'].startswith(TIP) and k['r_peel'] == k['tag_peel'] and k['r_tag'] == k['tag_obj']
    main_fwd = k['r_main'].startswith(TIP) and k['l_main'] == k['r_main'] and g(EF, 'merge-base', '--is-ancestor', BASE, k['r_main'])[1] == 0
    tags_ok = k['l62'].startswith('ec8ac850') and k['l61'].startswith('9644ae03') and k['r62'] == k['l62'] and k['r61'] == k['l61']
    rule = (green(rd) and f['outside'] == 0 and f['absent'] == 0 and f['names'] == f['printed'] == f['within'] == 120 and f['diff'] == 0
            and f['only_ref'] == 0 and f['err_b'] == 0)
    sent = outcome(L, cut, HELD)
    line = compose(otext, sent, f, k, cut)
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
    ob, oa = dict(O.read(OL)), dict(O.read(NO))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    named = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', line)))
    p_ord = sum(1 for l in OL if 'W-ORD-NO-SUCH-ORDER-PLANTED' in l)
    p_named = sum(1 for l in OL if ORDER in l)
    rel_banks = [(p, g(RELAY, 'cat-file', '-e', 'HEAD:%s' % p)[1] == 0) for p in NAMED_BANKS]
    ahead = [(p, g(RELAY, 'cat-file', '-e', 'HEAD:%s' % p)[1] == 0) for p in NAMED_AHEAD]
    corr = open(CORR, encoding='utf-8').read()
    P_OK = (outcome(L, True).startswith('SIDE-explicit-formula v0.63, built from source with no sorry') and outcome(L, True).endswith('no inequality is decided.')
            and 'psi_criterion' in outcome(L, True) and outcome(L, False, 'the planted clause').startswith('The build at the class character') and TIP in outcome(L, False, 'x')
            and outcome(L, False, 'the planted clause').endswith('because the planted clause.'))
    c_in = [(n, L[n - 1][:4], corr.count(L[n - 1])) for n in C_LINES]
    c_ot = [n for n in C_LINES if L[n - 1] in base_o]
    I = ids()
    low = (line + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines([line], sc).values())
    ctl = [('the texts bank at its banked bytes (sha256 %s): [O] at :%d opening "%s" ; [T](2) at :%d' % (TEXTS_SHA, O_LINE, O_HEAD[:40], T2_LINE),
            otext.startswith(O_HEAD) and bool(sent)),
           ('the banks the line names committed at the relay`s HEAD: %s ; named ahead, written at the close: %s' % (
               ', '.join('%s %s' % (p, 'YES' if ok else 'NO') for p, ok in rel_banks), ', '.join('%s %s' % (p, 'NOT YET' if not ok else 'STANDS') for p, ok in ahead)),
            all(ok for _p, ok in rel_banks)),
           ('the run from source: sends %d ; its read %s' % (len(f['sends']), ('run %d %s, exit %s, sorry %s, built ref %s, restore %s, "%s", stops after it %s' % (
               rd['run'], rd['verdict'], rd['build_exit'], rd['sorry_warnings'], rd['built_equal'], rd.get('restore_input'), rd.get('completed_line'), rd.get('stop_after_completed'))) if rd else 'NOT READ'),
            bool(rd) and len(f['sends']) == 1 and rd['run'] == f['sends'][0]['run'] and str(rd.get('built_ref', '')).startswith(TIP)),
           ('the prints: names %d, new %d, b831`s %d, printed %d, within the three %d, outside or sorryAx %d, absent %d, declaration line not read %d, its controls %s ; at %s, run %d' % (
               f['names'], f['new'], f['own'], f['printed'], f['within'], f['outside'], f['absent'], f['nodecl'], 'ALL AS WANTED' if f['p_ok'] else 'NOT ALL', f['tip_pr'], f['run_pr']),
            f['p_ok'] and bool(rd) and f['run_pr'] == rd['run'] and k['head'].startswith(f['tip_pr'])),
           ('the comparison with run %d: run %d ; in both %d, differing %d, only in b825`s %d, only in this %d, error lines %d and %d ; its controls %s' % (
               REF, f['c_run'], f['both'], f['diff'], f['only_ref'], f['only_src'], f['err_a'], f['err_b'], 'ALL AS WANTED' if f['c_ok'] else 'NOT ALL'),
            f['c_ok'] and bool(rd) and f['c_run'] == rd['run']),
           ('(4)(iv) READ FROM THE BANKS: %s ; the tag %s' % ('ALL HOLD' if rule else 'NOT ALL HOLD', 'CUT' if cut else 'NOT CUT'), rule == cut or (not cut and HELD)),
           ('the kernel`s remote read once (exit %d): main %s, %s %s, %s %s peeled %s, v0.61 %s, v0.62 %s ; the clone: main %s, %s %s, the tag %s peeled %s' % (
               rrc, k['r_main'][:8], BRANCH, k['r_branch'][:8], TAG, k['r_tag'][:8] or 'ABSENT', k['r_peel'][:8] or '-', k['r61'][:8], k['r62'][:8],
               k['l_main'][:8], BRANCH, k['head'][:8], k['tag_obj'][:8] or 'ABSENT', k['tag_peel'][:8] or '-'),
            rrc == 0 and k['head'].startswith(TIP) and k['r_branch'] == k['head'] and tags_ok and (main_fwd if cut else (k['r_main'].startswith(BASE) and not k['r_tag']))),
           ('the statements bank: files %d, declarations %d, items %d, names %d, not found %d, at %s, %s' % (f['sfiles'], f['decls'], f['items'], f['snames'], f['snf'], f['s_at'], f['s_tag']),
            f['snf'] == 0 and TIP.startswith(f['s_at'][:8]) and ((TAG in f['s_tag']) if cut else ('NO TAG' in f['s_tag']))),
           ('[C]: (gp) once in data/b832_corrigendum.txt byte for byte (%s) ; in OPEN_TRAILS at HEAD %d ; written by this tool 0' % (
                ', '.join('%s %d' % (h, n) for _n, h, n in c_in), len(c_ot)), all(n == 1 for _n, _h, n in c_in) and not c_ot),
           ('the papers on main at %s, origin/main %s, the act`s pin %s (no papers commit before this one)' % (pp_head[:8], origin[:8], PP_PIN),
            branch == 'main' and pp_head.startswith(PP_PIN) and origin.startswith(PP_PIN)),
           ('OPEN_TRAILS` working file its bytes at HEAD, no carriage return, a final line end',
            work_o == base_o.encode('utf-8') and b'\r' not in work_o and base_o.endswith(NL)),
           ('the line enters absent from OPEN_TRAILS at HEAD, and once after the write', base_o.count(line) == 0 and new_o.count(line) == 1),
           ('the orders the line names: %s ; wanted none, [O] opening and naming no order (%s named at HEAD on %d lines)' % (', '.join(named) or 'none', ORDER, p_named),
            named == [] and p_named == 0),
           ('PLANTED: an order no line names counts 0 in OPEN_TRAILS (%d)' % p_ord, p_ord == 0),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, after the write %d ; moved %s' % (len(ob), len(oa), moved or 'none'),
            not moved and set(oa) == set(ob)),
           ('the line`s backticks paired (%d)' % line.count('`'), line.count('`') % 2 == 0),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (%d to %d lines)' % (len(OL) - 1, len(NO) - 1), new_o.startswith(base_o)),
           ('the author`s identifiers, the account and a host`s address in the line: %d (%d read, never printed)' % (idn, len(I)), idn == 0 and len(I) >= 4),
           ('the card`s screens over the line: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the line: %d' % HM.count(line), HM.count(line) == 0),
           ('PLANTED: [T](2)`s first sentence whole where the tag is cut, its second with the head and a planted clause where none is: %s' % ('AS READ' if P_OK else 'NOT AS READ'), P_OK)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R442) [O] AND [C]: THE LEDGER LINE [L1], READ %s by tools/b832_ledgers.py %s; the papers` repository at HEAD %s' % (ACT, utc(), mode, pp_head[:8]),
         '### [O]: the block [O] (data/b832_texts.txt :%d) whole, its figures and its outcome after it, the outcome in [T](2)`s words (:%d), one line' % (O_LINE, T2_LINE),
         '### at OPEN_TRAILS` end, a blank line before it; each figure read from its bank. [C]: (gp) stands in data/b832_corrigendum.txt, as the ruling',
         '### places it; none written here. No folder, file name or path of the author`s. No registry row, no source row and no line of MAP_OF_LEAN ((7)).', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '### ### **(7) [O] 1 OF 1, %s %s AFTER IT ; [C] %d OF %d IN THE CORRIGENDUM BANK ; THE TAG %s ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        ORDER, (oa.get(ORDER) or {}).get('status'), sum(1 for _n, _h, n in c_in if n == 1), len(C_LINES), 'CUT' if cut else 'NOT CUT',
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
    body = json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, lines=led, trail_sha256=sha(new_o), orders_moved=moved, tag_cut=cut,
                           corrigendum_in=CORR.replace(RELAY + os.sep, '').replace('\\', '/'), controls=[[w, o] for w, o in ctl]),
                      ensure_ascii=False, indent=1) + NL
    with open(LBANK, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(out)
    with open(LJSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(body)
    print('')
    print(NL.join(LP[len(P):]))
    print('written OPEN_TRAILS.md in the papers` repository; data/b832_ledgers.txt and .json')
    return 0


def readback():
    if os.path.exists(RBANK):
        die('%s STANDS ALREADY' % os.path.basename(RBANK))
    j = json.load(open(LJSON, encoding='utf-8'))
    r = subprocess.run(['git', '-C', PP, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True)
    tip = (r.stdout.decode().split() or [''])[0]
    head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    P = ['%s -- (R442): THE LEDGER LINE READ BACK AT THE PAPERS` REMOTE (%s, tools/b832_ledgers.py readback, read only but this bank)' % (ACT, utc()),
         '### one ls-remote of the papers` main: %s ; the line read by git show of that commit, compared with its sha256 in data/b832_ledgers.json' % tip[:8], '']
    eq = 0
    L = g(PP, 'show', '%s:%s' % (tip, OT))[0].split(NL) if tip else []
    for x in j['lines']:
        ok = 1 <= x['line'] <= len(L) and sha(L[x['line'] - 1]) == x['sha256']
        eq += ok
        P.append('  [%s] | %s | :%d | %s' % (x['key'], x['file'], x['line'], 'EQUAL AT THE REMOTE' if ok else 'NOT EQUAL AT THE REMOTE'))
    P += ['', '### ### **READ BACK AT THE REMOTE MAIN %s: %d OF %d EQUAL ; THE TIP THE ACT PUSHED %s.**' % (tip[:8], eq, len(j['lines']), 'YES' if tip and tip == head else 'NO')]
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
    sys.exit('usage: tools/b832_ledgers.py ledgers dry|write | readback')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
