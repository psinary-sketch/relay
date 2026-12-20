# -*- coding: utf-8 -*-
"""tools/b841_ledgers.py -- b841, (R451)(9): THE LEDGER LINE [L1]. One line at OPEN_TRAILS' end, the block [L1] (data/b841_texts.txt :7)
as it stands, with "the sentence of (7) for the outcome the banks show, set by the seat, with the new file, each compiled statement by name
and line, the premise's name, the prints, and the tag v0.19.0 with its commit where it is cut" after it. Every figure is read from its bank
at the run, none typed: the route check and the names' lines (data/b841_route_check.txt), the prints and their count
(data/b841_axiom_prints.txt), the dispatches (data/b841_dispatch_rows.json), the tag and main read at the kernel's clone and by one ls-remote
of its remote. THE OUTCOME: (7)'s sentence for COMPILED, read from the ferry (data/b841_ferry.txt :23) at its banked bytes; any other case
holds the write, and its sentence is set by a mend committed before the run. [C]: the corrigendum lines (id) and (ie) go to the act's
corrigendum bank and to no ledger of the papers ((9)); this tool writes them nowhere. No registry row (b793 wrote none for v0.18.0 beyond its
ledger line: data/b793_closing.txt :125, REGISTRY.md +0 -0), no line of ERRATA and no line of MAP_OF_LEAN ((9)).

Carried from tools/b829_ledgers.py by (R451)(2)(fi) ("the ledger-lines tool") and committed before its run; its controls kept, its figures,
its sentence and its kernel set to this act's.

  ledgers dry|write   write: OPEN_TRAILS.md in the papers' repository; data/b841_ledgers.txt and .json, the text by its file, line and sha256.
  readback            one ls-remote of the papers' main; the line read by git show of that commit and compared by its sha256;
                      data/b841_ledgers_readback.txt.

No PLACE-papers line is printed but the text appended; the identifiers and the account are counted, never printed; no git write; nothing
fetched but one ls-remote of the kernel at ledgers (main and the tag) and the one ls-remote of readback. A control not as wanted holds the
whole write.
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
import b841_worklist as K   # noqa: E402

ACT, NL, PP = 'b841', '\n', K.PP
LV = 'D:/SIDE-lv-conservation'
TEXTS, TEXTS_SHA = os.path.join(D, 'b841_texts.txt'), '3931b6a7ff6b7f05'
FERRY, FERRY_SHA = os.path.join(D, 'b841_ferry.txt'), '82e3549fc9fb88c9'
PP_PIN = K.PRE_PP[:8]    # ### the papers' HEAD before the act (PRE_PP); no papers commit at this act before this one
OT = 'OPEN_TRAILS.md'
LBANK, LJSON = os.path.join(D, 'b841_ledgers.txt'), os.path.join(D, 'b841_ledgers.json')
RBANK = os.path.join(D, 'b841_ledgers_readback.txt')
ORDER = 'W-ORD-TRANSFORMATION-STAGE-THREE'   # ### [L1] names it "for the stage it bears on"; the line opens and closes no order
L_HEAD = "[L1] THE DETERMINATION OF Φ BY THREE OF THE KERNEL'S CONDITIONS, C2, C4 AND C5, ON ONE NAMED PREMISE (HECKE)"
L_LINE, F7_LINE, C_LINES = 7, 23, (2, 3)
NEW_FILE = 'SIDELvConservation/DeterminationAtPhi.lean'
BRANCH, BASE, BASE_TAG, TAG = 'push-b841-determination', '3ab443b2', 'v0.18.0', 'v0.19.0'
# ### (part, the kernel commit of the group, the dispatch item)
GROUPS = (('(4)(a) the premise and the bound', '1a93ce6d', 'premise'), ('(4)(b) the determination', '9b623bdd', 'determination'),
          ('(4)(c) the two controls', 'c4297e16', 'controls'))
ROUTE, PRINTS, ROWS = 'data/b841_route_check.txt', 'data/b841_axiom_prints.txt', 'data/b841_dispatch_rows.json'
NAMED_BANKS = (ROUTE, PRINTS, ROWS)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    sys.exit('### %s -- NOTHING WRITTEN' % msg)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def lines_of(path, want):
    with open(path, 'rb') as f:
        b = f.read()
    if sha(b)[:16] != want or b'\r' in b:
        die('%s IS NOT ITS BANKED BYTES (sha256 %s)' % (os.path.basename(path), sha(b)[:16]))
    return b.decode('utf-8').split(NL)


def outcome(F):
    """(7)'s sentence for COMPILED, its words from the ferry's :23 whole, from "on one named premise" to "it places no zero." """
    m = re.search(r'COMPILED: (on one named premise, .*?; it places no zero\.)', F[F7_LINE - 1])
    if not m:
        die('(7)`S SENTENCE FOR COMPILED NOT FOUND AT THE FERRY`S :%d' % F7_LINE)
    return m.group(1)


def bank(rel):
    p = os.path.join(RELAY, *rel.split('/'))
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def one(pat, text, what):
    m = re.search(pat, text)
    if not m:
        die('%s NOT READ (the pattern %r)' % (what, pat))
    return m


def figures():
    rc = bank(ROUTE)
    m = one(r'### ### \*\*b841 THE ROUTE CHECK: theorems (\d+) ; the hypotheses exact (YES|NO) ; the premise a def of a Prop (YES|NO) ; axiom (YES|NO) ; '
            r'opaque (YES|NO) ; instance (YES|NO) ; sorry (YES|NO) ; the control (YES|NO|NOT BEGUN) ; files differing (\d+), beyond the allowance (\d+)\.\*\*',
            rc, 'THE ROUTE CHECK`S FOOT')
    route = dict(theorems=int(m.group(1)), exact=m.group(2), premise=m.group(3), axiom=m.group(4), opaque=m.group(5), instance=m.group(6),
                 sorry=m.group(7), control=m.group(8), differ=int(m.group(9)), beyond=int(m.group(10)))
    route['controls_ok'] = '-- AS WANTED' in rc and 'NOT AS WANTED' not in rc
    route['tip'] = one(r'at SIDE-lv-conservation ([0-9a-f]{8}) \(the branch push-b841-determination\)', rc, 'THE ROUTE CHECK`S COMMIT').group(1)
    route['lines'] = int(one(r'\(c\) the two controls at c4297e16: (\d+) lines', rc, 'THE FILE`S LINES').group(1))
    route['differing'] = re.findall(r'(?m)^  ([AMDR])  (\S+)$', rc)
    pr = bank(PRINTS)
    m = one(r'### ### \*\*b841 THE PRINTS: (\d+) names ; within the standard three (\d+) ; outside (\d+) ; no axioms line (\d+)\.\*\*', pr, 'THE PRINTS` COUNT')
    names, within, outside, missing = (int(x) for x in m.groups())
    m = one(r'## THE LAST GREEN DISPATCH: dispatch (\d+) \(item (\w+)\), run (\d+), at ([0-9a-f]{8})', pr, 'THE PRINTS` RUN')
    run_pr, tip_pr = int(m.group(3)), m.group(4)
    decl = re.findall(r'(?m)^  SIDELvConservation\.(\S+): axioms (\[[^\]]*\]|none), .*?; read at ' + re.escape(NEW_FILE) + r' :(\d+)$', pr)
    rows = json.loads(bank(ROWS) or '[]')
    reads = [r for r in rows if r.get('verdict') and r.get('kernel') == 'SIDE-lv-conservation']
    return dict(route=route, names=names, within=within, outside=outside, missing=missing, run_pr=run_pr, tip_pr=tip_pr, decl=decl, reads=reads,
                p_ok='-- AS WANTED' in pr and 'NOT AS WANTED' not in pr)


def green(r):
    return bool(r) and r.get('verdict') == 'KERNEL' and r.get('sorry_warnings') == 0 and str(r.get('build_exit')) == '0' and r.get('built_equal') is True


def group_reads(f):
    out = {}
    for _c, at, item in GROUPS:
        rs = [r for r in f['reads'] if r.get('item') == item and (r.get('built_ref') or '').startswith(at)]
        out[item] = rs[-1] if rs else None
    src = [r for r in f['reads'] if r.get('item') == 'source']
    out['source'] = src[-1] if src else None
    return out


def ids():
    import b779_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def compose(ltext, sent, f, gr, head, cmp_eq):
    dl = dict((n, int(k)) for n, _a, k in f['decl'])
    helpers = [n for n, _a, _k in f['decl'] if n not in ('HeckeThetaUnique', 'couplings_determine_Phi', 'C4_C5_growth', 'C4_alone_does_not_determine',
                                                        'hecke_hypotheses_at_theta', 'C4_clauses_at_theta')]
    grp = '; '.join('%s at %s (run %d)' % (c, at, gr[item]['run']) for c, at, item in GROUPS if green(gr[item]))
    broke = sum(1 for r in f['reads'] if r.get('verdict') != 'KERNEL')
    rt, s = f['route'], gr['source']
    return (ltext + ' THE OUTCOME, in the words of (R451)(7) for COMPILED: "%s" THE PREMISE: HeckeThetaUnique (%s :%d), declared by def as a '
            'proposition and the hypothesis of the theorem that uses it, as [T](1) worded it with no change to its hypotheses: a function holomorphic on '
            'the upper half-plane with period 2, the inversion law of C4_modularity and norm at most B times max(1, (Im τ)^(−1/2)) is a constant '
            'multiple of jacobiTheta there; it is Hecke\'s (1936), as Gelbart and Miller state its consequence, cited and not proved here. THE '
            'STATEMENTS, in the new file %s (%d lines) in SIDE-lv-conservation, by name and line: couplings_determine_Phi (:%d), its hypotheses '
            'exactly HeckeThetaUnique and C2_halfplane_nonvanishing, C4_modularity and C5_input at one function Φ, concluding Φ t = Phi t for every '
            't > 0; C4_C5_growth (:%d), the bound from C5 and the inversion law of C4, with no premise; the controls C4_alone_does_not_determine '
            '(:%d) and hecke_hypotheses_at_theta (:%d), with C4_clauses_at_theta (:%d); the helpers %s. THE GROUPS, each COMPILED with no sorry, '
            'each its own commit and its own dispatch, read before the next was begun: %s; %d dispatches of the groups and the run, %d breaking and '
            'mended forward. THE ROUTE CHECK: the hypotheses exact %s; the premise a def of a Prop %s; axiom %s, opaque %s, instance %s, sorry %s in '
            'the new file; the control %s. THE PRINTS, taken by name from the last green dispatch (run %d at %s): %d names, each within propext, '
            'Classical.choice and Quot.sound, none sorryAx. THE FILES DIFFERING from %s: %s alone. Main moved by fast-forward to %s; THE RUN FROM '
            'SOURCE run %d %s, its axioms file %s that of run %d; THE TAG %s CUT at %s; %s unmoved. The statement places no zero, and no paper takes '
            'a word of it at this act (relay %s, %s, %s).'
            % (sent, NEW_FILE, dl['HeckeThetaUnique'], NEW_FILE, rt['lines'], dl['couplings_determine_Phi'], dl['C4_C5_growth'],
               dl['C4_alone_does_not_determine'], dl['hecke_hypotheses_at_theta'], dl['C4_clauses_at_theta'],
               ', '.join('%s (:%d)' % (n, dl[n]) for n in helpers), grp, len(f['reads']), broke, rt['exact'], rt['premise'], rt['axiom'], rt['opaque'],
               rt['instance'], rt['sorry'], rt['control'], f['run_pr'], f['tip_pr'], f['names'], BASE_TAG,
               ' and '.join(p for _s, p in rt['differing']), head[:8], s['run'], s['verdict'], 'EQUAL LINE FOR LINE TO' if cmp_eq else 'NOT EQUAL TO',
               f['run_pr'], TAG, head[:8], BASE_TAG, ROUTE, PRINTS, ROWS))


def kept_of(rt):
    """the route check's readings as (6) wants them for the tag and (7) for COMPILED."""
    return (rt['exact'] == 'YES' and rt['premise'] == 'YES' and rt['axiom'] == rt['opaque'] == rt['instance'] == rt['sorry'] == 'NO'
            and rt['control'] == 'YES' and rt['beyond'] == 0)


def axfile(run):
    p = 'D:/b841-runs/lv-%d/build-module-%d/axioms.txt' % (run, run)
    return open(p, 'rb').read() if os.path.exists(p) else None


def ledgers(mode):
    import card as C
    import hostmask as HM
    import orders as O
    L = lines_of(TEXTS, TEXTS_SHA)
    F = lines_of(FERRY, FERRY_SHA)
    ltext = L[L_LINE - 1]
    f = figures()
    gr = group_reads(f)
    req = green(gr['premise']) and green(gr['determination'])
    ctl3 = green(gr['controls'])
    rt = f['route']
    kept = kept_of(rt)
    if not (req and ctl3 and kept and green(gr['source'])):
        die('THE BANKS DO NOT SHOW THE GROUPS COMPILED, THE ROUTE CHECK AS WANTED AND THE RUN FROM SOURCE GREEN: THE SENTENCE IS SET BY A MEND BEFORE THE RUN')
    sent = outcome(F)
    head = g(LV, 'rev-parse', 'refs/heads/main')[0].strip()
    a1, a2 = axfile(f['run_pr']), axfile(gr['source']['run'])
    cmp_eq = a1 is not None and a1 == a2
    line = compose(ltext, sent, f, gr, head, cmp_eq)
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
    rel_banks = [(p, g(RELAY, 'cat-file', '-e', 'HEAD:%s' % p)[1] == 0) for p in NAMED_BANKS]
    rem = {}
    for l in g(LV, 'ls-remote', 'origin', 'refs/heads/main', 'refs/tags/%s' % TAG, 'refs/tags/%s^{}' % TAG)[0].split(NL):
        if '\t' in l:
            rem[l.split('\t')[1]] = l.split('\t')[0]
    tag_local = g(LV, 'rev-parse', '%s^{}' % TAG)[0].strip()
    base_ok = g(LV, 'rev-parse', '%s^{}' % BASE_TAG)[0].strip().startswith(BASE)
    grp_ok = all(g(LV, 'merge-base', '--is-ancestor', at, head)[1] == 0 for _c, at, _i in GROUPS)
    c_ot = [n for n in C_LINES if L[n - 1] in base_o or L[n - 1][:80] in line]
    corr = bank('data/b675_corrigenda.txt')
    c_in = [(L[n - 1][:4], corr.count(L[n - 1][:80])) for n in C_LINES]
    I = ids()
    low = (line + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines([line], sc).values())
    ctl = [('the texts bank at its banked bytes (sha256 %s): [L1] at :%d opening "%s" ; the ferry at its bytes (sha256 %s), (7) at its :%d' % (
                TEXTS_SHA, L_LINE, L_HEAD[:40], FERRY_SHA, F7_LINE), ltext.startswith(L_HEAD) and bool(sent)),
           ('the banks the line names committed at the relay`s HEAD: %s' % ', '.join('%s %s' % (p, 'YES' if ok else 'NO') for p, ok in rel_banks),
            all(ok for _p, ok in rel_banks)),
           ('the prints: names %d, within the three %d, outside %d, no axioms line %d, the lines read %d, its controls %s ; at %s, run %d' % (
               f['names'], f['within'], f['outside'], f['missing'], len(f['decl']), 'AS WANTED' if f['p_ok'] else 'NOT AS WANTED', f['tip_pr'], f['run_pr']),
            f['p_ok'] and f['outside'] == 0 and f['missing'] == 0 and f['names'] == f['within'] == len(f['decl']) == 16 and head.startswith(f['tip_pr'])
            and green(gr['controls']) and gr['controls']['run'] == f['run_pr']),
           ('the route check at %s: its controls %s ; exact %s, premise %s, axiom %s, opaque %s, instance %s, sorry %s, control %s, differing %d beyond %d' % (
               rt['tip'], 'AS WANTED' if rt['controls_ok'] else 'NOT AS WANTED', rt['exact'], rt['premise'], rt['axiom'], rt['opaque'], rt['instance'],
               rt['sorry'], rt['control'], rt['differ'], rt['beyond']), rt['controls_ok'] and head.startswith(rt['tip']) and kept and rt['differ'] == 2),
           ('the groups and the run: %s' % ' ; '.join('%s %s' % (i, ('run %d %s' % (gr[i]['run'], gr[i]['verdict'])) if gr[i] else 'NOT READ')
                                                     for i in ('premise', 'determination', 'controls', 'source')),
            req and ctl3 and grp_ok and green(gr['source']) and (gr['source'].get('built_ref') or '').startswith(head[:8])),
           ('the axioms files of runs %d and %d byte for byte: %s' % (f['run_pr'], gr['source']['run'], 'EQUAL' if cmp_eq else 'NOT EQUAL'), cmp_eq),
           ('main at the clone %s, at the remote %s ; %s peeled at the clone %s, at the remote %s ; %s at %s' % (
               head[:8], rem.get('refs/heads/main', '-')[:8], TAG, tag_local[:8], rem.get('refs/tags/%s^{}' % TAG, '-')[:8], BASE_TAG, BASE),
            bool(head) and head == rem.get('refs/heads/main') == tag_local == rem.get('refs/tags/%s^{}' % TAG) and base_ok),
           ('[C]: (id) and (ie) in OPEN_TRAILS at HEAD or in the line %d ; their openings in the corrigenda bank %s ; written by this tool 0' % (
               len(c_ot), ', '.join('%s %d' % x for x in c_in)), not c_ot),
           ('the papers on main at %s, origin/main %s, the act`s pin %s (no papers commit before this one)' % (pp_head[:8], origin[:8], PP_PIN),
            branch == 'main' and pp_head.startswith(PP_PIN) and origin.startswith(PP_PIN)),
           ('OPEN_TRAILS` working file its bytes at HEAD, no carriage return, a final line end',
            work_o == base_o.encode('utf-8') and b'\r' not in work_o and base_o.endswith(NL)),
           ('the line enters absent from OPEN_TRAILS at HEAD, and once after the write', base_o.count(line) == 0 and new_o.count(line) == 1),
           ('the orders the line names: %s ; wanted %s alone, named by [L1] for the stage it bears on' % (', '.join(named) or 'none', ORDER), named == [ORDER]),
           ('PLANTED: an order no line names counts 0 in OPEN_TRAILS (%d)' % p_ord, p_ord == 0),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, after the write %d ; moved %s ; %s %s before and %s after (no order opened or closed)' % (
               len(ob), len(oa), moved or 'none', ORDER, (ob.get(ORDER) or {}).get('status'), (oa.get(ORDER) or {}).get('status')),
            not moved and set(oa) == set(ob) and ORDER in ob),
           ('the line`s backticks paired (%d)' % line.count('`'), line.count('`') % 2 == 0),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (%d to %d lines)' % (len(OL) - 1, len(NO) - 1), new_o.startswith(base_o)),
           ('the author`s identifiers, the account and a host`s address in the line: %d (%d read, never printed)' % (idn, len(I)), idn == 0 and len(I) >= 4),
           ('the card`s screens over the line: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the line: %d' % HM.count(line), HM.count(line) == 0),
           ('PLANTED: a route check reading sorry YES, and another reading the control NOT BEGUN, each holds the sentence: %s, %s' % (
               'HELD' if not kept_of(dict(rt, sorry='YES')) else 'NOT HELD', 'HELD' if not kept_of(dict(rt, control='NOT BEGUN')) else 'NOT HELD'),
            kept and not kept_of(dict(rt, sorry='YES')) and not kept_of(dict(rt, control='NOT BEGUN')))]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R451)(9) [L1] AND [C]: THE LEDGER LINE [L1], READ %s by tools/b841_ledgers.py %s; the papers` repository at HEAD %s' % (
             ACT, utc(), mode, pp_head[:8]),
         '### [L1]: the block [L1] (data/b841_texts.txt :%d) whole, its figures and its outcome after it, the outcome in (7)`s words (ferry :%d), one'
         % (L_LINE, F7_LINE),
         '### line at OPEN_TRAILS` end, a blank line before it; each figure read from its bank. [C]: (id) and (ie) go to the corrigendum bank, as (9)',
         '### places them; none written here. No folder, file name or path of the author`s. No registry row, no line of ERRATA and none of MAP_OF_LEAN.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '### ### **(9) [L1] 1 OF 1, %s %s AFTER IT ; THE OUTCOME COMPILED ; THE TAG %s CUT ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        ORDER, (oa.get(ORDER) or {}).get('status'), TAG, sum(1 for _w, o in ctl if o), len(ctl),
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
                           controls=[[w, o] for w, o in ctl]), ensure_ascii=False, indent=1) + NL
    with open(LBANK, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(out)
    with open(LJSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(body)
    print('')
    print(NL.join(LP[len(P):]))
    print('written OPEN_TRAILS.md in the papers` repository; data/b841_ledgers.txt and .json')
    return 0


def readback():
    if os.path.exists(RBANK):
        die('%s STANDS ALREADY' % os.path.basename(RBANK))
    j = json.load(open(LJSON, encoding='utf-8'))
    r = subprocess.run(['git', '-C', PP, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True)
    tip = (r.stdout.decode().split() or [''])[0]
    head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    P = ['%s -- (R451)(9): THE LEDGER LINE READ BACK AT THE PAPERS` REMOTE (%s, tools/b841_ledgers.py readback, read only but this bank)' % (ACT, utc()),
         '### one ls-remote of the papers` main: %s ; the line read by git show of that commit, compared with its sha256 in data/b841_ledgers.json' % tip[:8], '']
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
    sys.exit('usage: tools/b841_ledgers.py ledgers dry|write | readback')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
