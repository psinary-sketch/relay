# -*- coding: utf-8 -*-
"""tools/b870_close.py -- b870, (R480)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b870's own: carried from tools/b867_close.py by the standing carry (data/b870_carry_close.txt) and its page WRITTEN WHOLE at step zero
((R480)(2)(io): "THE PAGE OF THE CLOSE TOOL AND THE FEET OF THE LEDGER-LINES TOOL ARE SET FROM THIS RULING'S OWN LINES, WRITTEN WHOLE, and
no line of b867's parts or of b869's is left standing in them"). Its helpers are kept: the waits from the session file, each counted once
and set apart; the read-backs of each commit against its remote's main; the act root; the screens of the page (tools/b790_close.py). The
page is this act's alone: the count of (10) in its order, one disposition each, none silent; the defaults of (11), each as used; what (12)
does not take up and what it leaves, one line a matter; the root of (14); what the author then has by (17); the expectations N1 to N10
(data/b870_ferry.txt :132), each read on its own from the bank that holds it. Each foot is read by the needle tools/b870_ledgerlines.py
fixes for it; a bank not yet written prints NOT YET WRITTEN, so that the dry run at step zero runs to its end.
  python -X utf8 -u tools/b870_close.py closing dry|write
"""
import io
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
import b870_worklist as K   # noqa: E402
import b855_keys as KT      # noqa: E402  (its identifiers alone, for the helpers' planted control)
import b790_close as C      # noqa: E402
import b870_ledgerlines as LL   # noqa: E402  (the feet's needles, one source with the banks' writers)

ACT = 'b870'
NL = '\n'
OPENING = '2026-12-31T00:22:24Z'        # ### b870: the opening row, step 1 (relay dbf3d7bd)
OPENING_COMMIT = 'dbf3d7bd'
AMEND_COMMIT = '2bbb9c8b'
SCANS = 'b870_close_scans'
CLOSING = 'b870_closing.txt'
HOOK_BANK = 'data/b870_hook_refusals.txt'
GATED_AT = '2cffb4e9'   # ### the gated repository's main at the act's start (b867's entry), twenty papers inside
ROOT_HEADER = 'Next act'
D_HEADER = 'The gate'   # ### the one question of (6)(e), where an item stands
DELIVERY = (('part 1, the ruling with its ferry and its texts', 109036, '29118307d458a044'),
            ('part 2, the keys of one paper, in the dating 2026-12-31', 30859, 'f6d193ac6981232c'),
            ('part 3, the control of the polynomials', 9126, 'a66a4aeaee0d685b'))
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b870_relay_push-b870-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: [], D_HEADER: []}

# ### the tools of (2)(io): each with the act it was carried from, how, and its dry run's bank
CARRIED = ('keys', 'registry', 'repin', 'builder', 'glossary', 'refcompare', 'gate', 'safe', 'errata', 'plan', 'table', 'close', 'ledgerlines', 'price')
NOT_RUN = 'the records tool, the READMEs tool, the levelling route and the plan tool`s records part ((16)) ; the routine that decides a field (tools/b869_fields.py) ((12))'

NOT_TAKEN = (   # ### (R480)(12), NOT TAKEN UP, one line a matter
    'Any Lean file: not taken up ; none in a commit of this act ((12), (15)).',
    'A build, a run from source or a print of axioms: not taken up ; nothing built, no toolchain called ((12), (15)).',
    'A write to a kernel, a tag or a README: not taken up ; no kernel took a commit, no tag was cut, moved or deleted ((12), (15)).',
    'A record or a version at Zenodo, for the edition this act writes or for a tag an earlier act cut: not taken up, each the author`s to order ; no call went to Zenodo ((12)).',
    'The banks of the records and the table of the rows beside the prints: not taken up, by (16).',
    'The rows of the paper`s Correspondence, each at its cited tag: not taken up ; no row added, removed or changed ((12)).',
    'The nineteen papers that take no key: not taken up ((12)).',
    'A run of the routine that decides a field: not taken up ; the test is b869`s and banked ((12)).',
)
FOR_AUTHOR = 'FOR THE AUTHOR, WITH THE DELIVERY: the edition as composed (part 2, its target v1.32) ((12)).'
LEFT = (   # ### (R480)(12), LEFT WITH ITS REASON and CARRIED, one line a matter
    'A PROOF AT CLASS NUMBERS 4 TO 7: not written ; the paper says so in its row, and the statement there is an exact computation at each field ((12)).',
    'CLASS NUMBER 8 AND ABOVE, where the class family has four weights or more, and members with complex weights: not computed and not registered, as b869`s registration says at its [P](9) ((12)).',
    'A LEAN STATEMENT OF THE THEOREM: its steps use the class group of an imaginary quadratic field, which Lean`s library does not hold ; the polynomial identities by themselves could be compiled, and whether that is worth an act is the author`s to say ((12)).',
    'A SENTENCE IN ANOTHER PAPER OF THE TWENTY ON THIS RESULT: none is keyed ; the search of (7) prints the places for the navigator ((12)).',
    'A LINE OF FINDINGS, by (9) ((12)).',
    'A SOURCE THAT STATES THE THEOREM: none found by the navigator`s searches before (R477), read by title, and the paper claims no priority ; a source found and read at its text is entered by a later act ((12)).',
    'A READ BY ANOTHER HAND OF THE PROOF AT CLASS NUMBER 2 AND OF THE PARAGRAPH ON EACH MEMBER: not made ; the control of (4)(g) reads each of their formulas at each field, and such a read is the author`s to order ((12)).',
    'THE ACT ROOTS of b864, b866, b867 and b869: not made at their closes and not ordered here ((12)).',
    'CARRIED FROM b865, for the next act that calls the evaluators of tools/b800_pencil.py: a control of the floor ((R476)(1)(np)).',
    'WHAT (R479)(12) AND THE RULINGS IT NAMES LEAVE stands as written there (data/b869_ferry.txt), each matter by its line below ((12)).',
)
DEFAULTS = (   # ### (R480)(11), in its order
    ('the root`s answer not ready at the closing', 'the recommended option'),
    ('the papers` captures', 'staged after a masked read'),
    ('over the ceiling', 'the order of (3)(c)'),
    ('a stop of any kind', '(2)(ae), no question'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event'),
    ('a refusal of the close', '(R396)(2)(g)'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question'),
    ('the answer of (6)(e) not come', '(6)(f)'),
    ('a source not equal to its copy inside', 'no edition, the paper carried, (4)(a)'),
    ('a row of (4)(f) otherwise, or a DIFFERS of (4)(g)', 'no key applied, the paper carried, no question'),
    ('the file of (4)(f) not found by its digest', 'the one question of (4)(f) ; unanswered by the close`s hour, the paper carried'),
    ('a carry of a tool of b867 the route refuses', 'an event, no defect, by (2)(io)'),
    ('the host`s restart flag at a commit boundary', 'an event, the act going on ([W6])'),
)


def lines_of(name):
    return C.rd(name).split(NL) if os.path.isfile(os.path.join(D, name)) else []


def tagged(names, rx):
    out = []
    for n in names:
        out += [m.group(1) for m in (re.match(rx, l) for l in lines_of(n)) if m]
    return out


def act_root():
    r = [l for l in lines_of('act_roots.txt') if re.match(r'^\S*\s*%s\b' % ACT, l) or (' %s ' % ACT) in l[:40]]
    return r[-1].strip() if r else 'NOT MADE'


def jl0(name, default):
    p = os.path.join(D, name)
    return json.load(io.open(p, encoding='utf-8')) if os.path.isfile(p) else default


def at_h(h):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(C.ts(OPENING).timestamp() + h * 3600.0))


def soft(name, rx):
    """the one match of a foot's needle in a bank, or None where the bank is not yet written or the needle not found once"""
    if not os.path.isfile(os.path.join(D, name)):
        return None
    m = re.findall(rx, C.rd(name))
    return m[0] if len(m) == 1 else None


RX_INSIDE = r'### ### \*\*INSIDE AT 2cffb4e9: PAPERS (\d+) ; EQUAL TO THEIR BLOBS AT THE PAPERS` HEAD (\d+) ; THE SOURCE OF PART 2 (EQUAL|NOT EQUAL)\.\*\*'   # ### data/b870_inside.txt
RX_CARRY = r'(?m)^### ### \*\*.*?\*\*$'
RX_DRY = r'(?m)^  DRY (tools/b870_[a-z]+\.py): (RUN DRY TO ITS END|NOT TO ITS END[^\n]*|SET AT [^\n]*)$'   # ### data/b870_tools_dry.txt, a row a tool (scratch tooldry869.py)
# ### b870 at the close (02:46Z), by the Edit tool: the two needles set at step zero read their banks more than once each (the hook bank's
# ### "35 OF 35 AS WANTED" stands at :42 and the mask bank's AS WANTED at :9 and :12), so soft() printed NOT YET WRITTEN for banks that stand
# ### since the opening row (relay dbf3d7bd); each now anchored to its bank's own foot line, found once (data/b870_defects.txt (i))
RX_HOOK = r'(?m)^### ### \*\*CASES (\d+) ; AS WANTED (\d+) ; REFUSAL KINDS [A-Z,]+ ; ALLOWED CASES \d+ ; ALL AS WANTED (?:True|False)\*\*$'
RX_MASK = r'(?m)^### ### \*\*THE TWO CONTROLS AND THE STANDING CONTROL: (AS WANTED|NOT AS WANTED) ; PROFILE FORMS IN THIS BANK \d+\.\*\*$'


def table_words(name):
    """each row's word of a table bank: {row: word}, and the BETWEEN line of each row"""
    words, betw, cur = {}, {}, None
    for l in lines_of(name):
        m = re.match(r'^## (\d\d) ', l)
        if m:
            cur = m.group(1)
            continue
        if cur and l.startswith('  THE ROW: '):
            words[cur] = l[len('  THE ROW: '):].strip()
        if cur and l.startswith('  BETWEEN, IN ORDER: '):
            betw[cur] = l[len('  BETWEEN, IN ORDER: '):].strip()
    return words, betw


def closing(mode):
    now = C.utc()
    W0, _A = C.waits()
    W, seen = [], set()
    for w in W0:
        key = (w['header'], w['ask'])
        if key not in seen:
            seen.add(key)
            W.append(w)
    price = jl0('b870_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 3.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    GATE_BY_H = float(price.get('gate_begin_h', 2.0))
    ev = tagged(('b870_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b870_defects.txt',), r'^    \(([a-z]+)\) ')
    hr = [l for l in lines_of('b870_hook_refusals.txt') if l.strip() and not l.startswith('#')]
    steps = (jl0('b870_steps.json', {}) or {}).get('rows', [])
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz = first('step zero')
    cl = first('closing')
    begun = cl[0] if cl else now
    hr_ = lambda xs: ('%s (hour %.2f)' % (xs[0][11:19], C.hours(OPENING, xs[0]))) if xs else 'NOT YET'
    rw = ([w for w in W if w['header'] == ROOT_HEADER] or [None])[-1]
    gw = [w for w in W if w['header'] == D_HEADER]
    fw = [w for w in W if w['header'] not in (ROOT_HEADER, D_HEADER)]
    apart_s = sum((w['wait'] or 0.0) for w in W)
    root_s = (rw['wait'] or 0.0) if rw else 0.0
    run_h = C.hours(OPENING, now) - apart_s / 3600.0
    close_h = C.hours(OPENING, begun) - apart_s / 3600.0
    close_kept = close_h <= CLOSE_BY_H
    NY = 'NOT YET WRITTEN'
    S = soft
    pfx = lambda x, n: x if x else (NY,) * n
    # ### the banks, each foot by its needle
    sa_pre = S('b870_polynomials_search.txt', LL.RX_PSEARCH)
    dry = [m for m in re.findall(RX_DRY, C.rd('b870_tools_dry.txt'))] if os.path.isfile(os.path.join(D, 'b870_tools_dry.txt')) else []
    wk = S('b870_watkins_rows.txt', LL.RX_WATKINS)
    wrows = [l.strip() for l in lines_of('b870_watkins_rows.txt') if re.match(r'^  (CLASS NUMBER|ROW) ', l)]
    po = S('b870_polynomials.txt', LL.RX_POLY)
    ed = S('b870_editions.txt', LL.RX_EDITIONS)
    wr = S('b870_editions.txt', LL.RX_WRITTEN)
    ins = S('b870_inside.txt', RX_INSIDE)
    hk = S('b870_hook_control.txt', RX_HOOK)
    mk = S('b870_hook_mask_control.txt', RX_MASK)
    rp = S('b870_repin.txt', LL.RX_REPIN)
    bl = S('b870_builder_check.txt', LL.RX_BUILDER)
    rs = S('b870_reader_scan.txt', LL.RX_SCAN)
    gl = S('b870_glossary.txt', LL.RX_GLOSS)
    se = S('b870_sentences.txt', LL.RX_SENT)
    sr = S('b870_search.txt', LL.RX_SEARCH7)
    ga = S('b870_gate_read_EPS.txt', LL.RX_GATE)
    gb = first('component 4')   # ### the gate read's first commit, component 4
    sa = S('b870_safe.txt', LL.RX_SAFE)
    sf = S('b870_safe.txt', LL.RX_SAFE_IN)
    er = S('b870_errata.txt', LL.RX_ERRATA)
    bi = S('b870_bibliography.txt', LL.RX_BIB)
    rg = S('b870_registry.txt', LL.RX_REGISTRY)
    tb = S('b870_deposited_beside_inside.txt', LL.RX_TABLE_ROWS)
    tr = S('b870_table.txt', LL.RX_TABLE)
    lo = jl0('b870_ledgerlines.json', {})
    sm = jl0('b870_summaries.json', {}).get('rows', [])   # ### (2)(iq): each summary met, with the call that followed it, banked from the session file at each part's close
    inside = re.findall(r'STANDS SINCE: inside at ([0-9a-f]{8}) the edition (\S+\.md) ; (\d+) bytes ; sha256 ([0-9a-f]{16})',
                        C.rd('b870_deposited_beside_inside.txt')) if os.path.isfile(os.path.join(D, 'b870_deposited_beside_inside.txt')) else []
    mono = S('b870_deposited_beside_inside.txt', r'the monograph`s file (\S+\.md) inside at [0-9a-f]{8}, (UNCHANGED|CHANGED) since f35f3f15 ; sha256 ([0-9a-f]{16})')
    carried_paper = not (wk and wk[3] == 'AS WANTED' and po and po[3] == 'AS WANTED' and po[2] == '0')
    entered = bool(sa)
    # ### the root
    held = bool(ga) and ga[0] == '0' and bool(se) and se[2] == '0'
    rec_a = ('the author reads the edition as it stands and names what is taken next, on which a ruling follows (recommended where the gate prints '
             'no item and the check of (5)(d) prints no DIFFERS, (14))')
    rec_b = ('a short act for what this act carries, an item of the gate, a DIFFERS of the checks, a row of (4)(f) read otherwise or an edition '
             'not entered, under its own ruling (recommended where one stands, (14))')
    recommended = rec_a if (held and entered and not carried_paper) else rec_b
    rans = rw['answer'] if rw else None
    root_ready = bool(rw and rw['end'] and rans)
    # ### the defaults of (11), each as used, from the banks
    fill = {
        'the root`s answer not ready at the closing': ('NOT USED: the root answered at %s' % rw['end'][11:19]) if root_ready else 'USED: the root not answered at this page, the recommended option',
        'the papers` captures': 'USED: each papers` push capture read masked (the host scan) before its stage',
        'over the ceiling': 'NOT USED: the close begun at hour %.2f, %s hour %.2f' % (close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H),
        'a stop of any kind': 'NOT USED: no stop',
        'a doubt the composer cannot carry': 'NOT USED',
        'a refusal of the close': 'NOT USED',
        'a NOT CLEAR naming [U3] alone': 'NOT USED: no NOT CLEAR named [U3]',
        'the answer of (6)(e) not come': ('USED' if gw and not gw[-1]['end'] else 'NOT USED: %s' % ('the answer came' if gw else 'no question of (6)(e) put')),
        'a source not equal to its copy inside': (('NOT USED: the source EQUAL' if ins[2] == 'EQUAL' else 'USED: the source NOT EQUAL, the paper carried') if ins else 'NOT YET: ' + NY),
        'a row of (4)(f) otherwise, or a DIFFERS of (4)(g)': (('USED: no key applied, the paper carried' if carried_paper else 'NOT USED: the rows AS WANTED, DIFFERS 0') if (wk and po) else 'NOT YET: ' + NY),
        'the file of (4)(f) not found by its digest': ('USED: the question put' if fw else ('NOT USED: found by its digest' if wk else 'NOT YET: ' + NY)),
        'a carry of a tool of b867 the route refuses': 'NOT USED: each of the %d carried by the route, exit 0 (data/b870_carry_<tool>.txt)' % len(CARRIED),
        'the host`s restart flag at a commit boundary': 'NOT USED: the flag read at each commit by the one-call tool, none set',
    }
    defaults = [(a, b, fill[a]) for a, b in DEFAULTS]
    waits_line = ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:19], (w['end'] or 'NONE')[11:19],
                                                             '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'
    sm_line = (' ; '.join('%s (%s, %s) %s' % (r['boundary'], r['at'], r['part'], r['next']) for r in sm) +
               ' ; THE RULE HELD AT %d OF %d' % (sum(1 for r in sm if r['held']), len(sm))) if sm else NY + ': data/b870_summaries.json'
    G = ['%s -- THE CLOSING PAGE, (R480), A RECORD CLOSE IN THE WORDS OF (R390)(2) (tools/b870_close.py closing %s, %s)' % (ACT, mode, now), '',
         '### The act: one papers act on the author`s word of 31 December. The Control at Discriminant −23 to its one edition v1.32 by the 10 keys',
         '### of part 2 ; ahead of the keys, four rows of Watkins`s Table 4 read at their text and the control of the polynomials by part 3 ; the',
         '### paper to the gate ; nineteen papers stand with no key. The delivery, each found by its size and digest: ' +
         ' ; '.join('%s, %d bytes, sha256 %s' % d for d in DELIVERY) + '.',
         '### Opening row relay %s at %s ; amendment row 1 at relay %s.' % (OPENING_COMMIT, OPENING, AMEND_COMMIT),
         '### THE HOURS: the ceiling %.2f h (to %s) ; the gate read begun by hour %.2f (%s), begun at %s ; the close priced to begin by hour %.2f (%s), begun at hour %.2f with the waits apart (%s) ; the act at hour %.2f with the waits apart ; PAUSED 0.00.' % (
             CEIL_H, at_h(CEIL_H)[11:], GATE_BY_H, at_h(GATE_BY_H)[11:], hr_(gb), CLOSE_BY_H, at_h(CLOSE_BY_H)[11:], close_h, 'KEPT' if close_kept else 'NOT KEPT', run_h),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % waits_line,
         '### step zero whole at %s ; component 1 first at %s.' % (hr_(sz[-1:]), hr_(first('component 1'))),
         '', '## THE COUNT OF (10), IN ITS ORDER, ONE DISPOSITION EACH',
         '  THE LEFTOVERS OF b869 BY (1): its last push capture, the appends to this act`s scan bank and the hook`s refusals, each TAKEN at the opening row (relay %s) ; its closing read at 142 line ends (data/b870_corrigendum.txt).' % OPENING_COMMIT,
         '  THE TOOLS OF (2)(io): %d carried from b867 by tools/standing/carry.py, which takes its source by its path, each with its bank (data/b870_carry_<tool>.txt): %s ; THEIR DRY RUNS (data/b870_tools_dry.txt): %s.' % (
             len(CARRIED), ', '.join(CARRIED), (' ; '.join('%s %s' % m for m in dry)) if dry else NY),
         '  PART 3: tools/b870_polynomials.py, 9126 bytes, sha256 a66a4aeaee0d685b, beside the delivery`s 9126 bytes, a66a4aeaee0d685b: EQUAL ; READ WHOLE AND COMMITTED WITH NO LINE CHANGED (relay 2deed7fd) ; ITS SEARCH (data/b870_polynomials_search.txt): %s.' % (sa_pre or NY),
         '  THE READ OF (4)(f) (data/b870_watkins_rows.txt): %s ; ITS FOOT: rows read %s ; as wanted %s ; otherwise %s ; %s.' % (
             ((' ; '.join(wrows) if wrows else NY),) + pfx(wk, 4)),
         '  THE CONTROL OF (4)(g) (data/b870_polynomials.txt): ITS FOOT: lines %s ; SAME %s ; DIFFERS %s ; %s.' % pfx(po, 4),
         '  THE 10 KEYS OF PART 2 IN 1 PAPER (data/b870_editions.txt): keys %s in %s papers (group G %s ; version %s) ; APPLIED %s ; returned under (4)(b) %s, under (4)(d) %s ; editions equal to part 2 %s.' % pfx(ed, 8),
         '  THE SOURCE AND ITS COPY INSIDE (data/b870_inside.txt): papers inside %s ; equal to their blobs at the papers` head %s ; the source of part 2 %s.' % pfx(ins, 3),
         '  THE COMPOSITION AGAINST ITS DIGEST: %s.' % (('EQUAL to part 2`s target (124284 bytes, sha256 1ffcf23c)' if ed[7] == '1' else 'NOT EQUAL') if ed else NY),
         '  THE EDITION: %s.' % ((('WRITTEN %s OF %s, read back EQUAL %s, the source unchanged %s' % wr) if wr and wr[0] == '1' else
                                  ('NOT WRITTEN, ITS CAUSE: %s' % ('a row of (4)(f) read otherwise or a DIFFERS of (4)(g)' if carried_paper and wk and po else 'the editions bank')) if (wk and po) else NY)),
         '  THE SYNTHETIC ROWS OF (2)(io): as the keys tool`s controls print them (data/b870_editions.txt).',
         '  THE SCAN`S TWO CONTROLS AND THE HOOK`S TWO: the mask control %s (data/b870_hook_mask_control.txt) ; the hook`s control %s (data/b870_hook_control.txt).' % (
             mk or NY, ('%s of %s AS WANTED' % hk) if hk else NY),
         '  THE RE-PIN READER (data/b870_repin.txt): rows %s ; dispositions %s: SAME %s, MOVED %s, STATEMENT DIFFERS %s, GONE %s, UNREAD %s.' % pfx(rp, 7),
         '  THE BUILDER`S CHECK (data/b870_builder_check.txt): the positive control %s ; the firing control %s ; THE ONE EDITION REFUSED %s.' % pfx(bl, 3),
         '  THE READER`S SCAN (data/b870_reader_scan.txt): table D hits %s, each by paper, line and kind there ; table E strings %s ; the contribution statement read in each of the twenty ; its expectation %s.' % pfx(rs, 3),
         '  THE CHECK OF (5)(d) (data/b870_sentences.txt): the keys of group G %s ; SAME %s ; DIFFERS %s ; NOT READ %s ; the version key %s ; the control of (4)(g) %s ; %s ; the five parts apart, each key with its readings there.' % pfx(se, 7),
         '  THE COMPARISON OF (5)(e) (data/b870_glossary.txt): papers %s ; editions %s ; standing %s ; names standing twice %s ; the keys in a Glossary %s ; controls %s of %s ; the one entry written: The class family of a field ; a member ; a weight.' % pfx(gl, 7),
         '  THE SEARCH OF (7) (data/b870_search.txt): papers %s ; lines printed %s (%s) ; ITEMS %s ; beside the items %s ; %s ; its lines a paper at a time there.' % pfx(sr, 6),
         '  THE GATE (data/b870_gate_read_EPS.txt): ITEMS %s ; BESIDE THE ITEMS %s, each place printed for the navigator ; %s ; each section read by (6)(b) before an item was entered.' % pfx(ga, 3),
         '  THE ENTRY WITHOUT A QUESTION: %s.' % (('The Control at Discriminant −23, v1.32, in the place of v1.31, at the gated %s (its parent %s) ; %s PAPERS INSIDE, THE REPOSITORY %s ; the two maps rebuilt (data/b870_safe.txt)' % (
             sa + (sf if sf else (NY, NY)))) if sa else ('NOT ENTERED: the paper carried' if carried_paper and wk and po else NY)),
         '  THE QUESTION OF (6)(e) AND ITS ANSWER: %s.' % (('put at %s, answered at %s, its wait %.0f s, counted once' % (gw[-1]['ask'][11:19], (gw[-1]['end'] or 'NONE')[11:19], gw[-1]['wait'] or 0)) if gw else 'NONE PUT'),
         '  THE PAPER ENTERED OR CARRIED: %s.' % ('ENTERED' if entered else ('CARRIED' if carried_paper and wk and po else NY)),
         '  THE TABLE OF (17) (data/b870_deposited_beside_inside.txt): ROWS %s ; AS DEPOSITED %s ; AHEAD %s ; NOT READ %s ; beside b867`s table (data/b870_table.txt): %s.' % (
             pfx(tb, 4) + ((tr[2],) if tr else (NY,))),
         '  THIS ACT`S LEDGER LINE: [L1] at OPEN_TRAILS.md :%s, read back %s (data/b870_ledgerlines.txt).' % (
             (lo.get('rows') or [{}])[0].get('ot_line', NY), 'EQUAL' if lo.get('read_back') else NY),
         '  ITS DATED LINE OF ERRATA (data/b870_errata.txt): dated lines %s ; entries filed %s ; at ERRATA.md :%s ; read back %s.' % pfx(er, 4)[:4],
         '  THE REGISTRY ROW (data/b870_registry.txt): blocks %s ; controls %s of %s.' % pfx(rg, 3),
         '  THE ROW OF BIBLIOGRAPHY (data/b870_bibliography.txt): %s ; at BIBLIOGRAPHY.md :%s ; read back %s.' % pfx(bi, 3),
         '  THE CORRIGENDUM LINES: (ob) to (og) of block [C], entered in data/b870_corrigendum.txt with the corrigenda row (relay ff8919a1).',
         '  THE ENTRIES OF [W]: the author`s word and the root`s answer, each banked verbatim before a clause rests on it (data/b870_author_words.txt).',
         '  THE CLAUSES OF (2): each with the step at which it was used, or NOT USED, in the events bank (data/b870_events.txt) ; (2)(io) at steps 4 and 5 and the settings after them ; (2)(iq) below.',
         '  UNDER (2)(iq), EACH SUMMARY MET WITH THE CALL THAT FOLLOWED IT: ' + sm_line + '.',
         '  WHAT (12) NAMES AS NOT TAKEN UP: below, one line a matter.',
         '  THE LIST OF (3)(d): data/b870_writes_after_lock.txt, banked at step zero.',
         '  THE HOURS RUN, THE WAITS SET APART AND THE HOURS PAUSED: as the head of this page.',
         '  THE TOOLS NAMED NOT RUN: %s.' % NOT_RUN,
         '  THE EVENTS %d ; THE DEFECTS %d (%s) ; THE HOOK`S REFUSALS %d.' % (len(ev), len(df), ', '.join(df) or 'NONE', len(hr)),
         '', '## THE TWENTY PAPERS INSIDE AFTER THE ACT, the one of this act and the nineteen that stand, by file, size and sha256 (data/b870_deposited_beside_inside.txt)']
    G += ['  %s ; %s bytes ; sha256 %s (inside at %s)%s' % (n, b, s, g, ' -- THIS ACT`S PAPER ; deposited v1.30, record 36 (data/b860_deposited.txt)' if 'CONTROL_AT_DISCRIMINANT' in n else '')
          for g, n, b, s in inside] or ['  ' + NY]
    if mono:
        G.append('  %s ; sha256 %s (the monograph, %s since f35f3f15)' % (mono[0], mono[2], mono[1]))
    # ### the expectations, each read on its own
    hold = lambda c: 'HOLDS' if c else 'DOES NOT HOLD'
    w_now, b_now = table_words('b870_deposited_beside_inside.txt')
    w_867, _b = table_words('b867_deposited_beside_inside.txt')
    others = [k for k in sorted(set(w_now) | set(w_867)) if k != '36' and w_now.get(k) != w_867.get(k)]
    b36 = b_now.get('36', '')
    n9 = (bool(tb) and tb[:3] == ('39', '17', '22') and w_now.get('36') == 'AHEAD' and not others and
          b36.count('THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_3') == 2 and 'v1_31.md' in b36 and 'v1_32.md' in b36 and 'by b864' in b36 and 'by b870' in b36)
    G += ['', '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- the composition equals part 2`s digest, editions equal %s, returned under (4)(b) %s and (4)(d) %s.' % (
              ((hold(ed[7] == '1' and ed[5] == '0' and ed[6] == '0') if ed else 'NOT READ'),) + (pfx(ed, 8)[7], pfx(ed, 8)[5], pfx(ed, 8)[6])),
          '  (N2) %s -- the rows of Watkins`s table at 4, 5, 6, 7 and at the control: %s of %s as wanted.' % ((hold(wk[3] == 'AS WANTED') if wk else 'NOT READ'), pfx(wk, 4)[1], pfx(wk, 4)[0]),
          '  (N3) %s -- the control of the polynomials: lines %s, SAME %s, DIFFERS %s.' % (((hold(po[:3] == ('57', '57', '0')) if po else 'NOT READ'),) + pfx(po, 4)[:3]),
          '  (N4) %s -- the gate`s items %s.' % ((hold(ga[0] == '0') if ga else 'NOT READ'), pfx(ga, 3)[0]),
          '  (N5) %s -- the check of (5)(d): DIFFERS %s.' % ((hold(se[2] == '0') if se else 'NOT READ'), pfx(se, 7)[2]),
          '  (N6) %s -- after each summary the chain read and the restatement the next two calls: %s.' % ((hold(all(r['held'] for r in sm)) if sm else 'NOT READ'), sm_line),
          '  (N7) %s -- the search of (7) in The Control: %s ; items %s.' % ((hold(sr[3] == '0' and 'EQUAL' in sr[5]) if sr else 'NOT READ'), pfx(sr, 6)[5], pfx(sr, 6)[3]),
          '  (N8) %s -- the source %s ; the re-pin reader SAME %s of %s, GONE %s ; the builder refused %s.' % (
              (hold(ins[2] == 'EQUAL' and rp[1] == rp[2] and rp[5] == '0' and bl[2] == '0') if (ins and rp and bl) else 'NOT READ'),
              pfx(ins, 3)[2], pfx(rp, 7)[2], pfx(rp, 7)[1], pfx(rp, 7)[5], pfx(bl, 3)[2]),
          '  (N9) %s -- the table: rows %s, AS DEPOSITED %s, AHEAD %s ; row 36 %s, between: %s ; the other rows` words beside b867`s table: %s.' % (
              (hold(n9) if tb else 'NOT READ'), pfx(tb, 4)[0], pfx(tb, 4)[1], pfx(tb, 4)[2], w_now.get('36', NY), b36 or NY,
              ('DIFFERING AT ' + ' '.join(others)) if others else ('EACH THE SAME' if w_now else NY)),
          '  (N10) %s -- the act at hour %.2f with the waits apart, the ceiling %.2f.' % (hold(run_h <= CEIL_H), run_h, CEIL_H)]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED'] + ['  %-50s -> %-62s %s' % d for d in defaults]
    G += ['', '## WHAT (12) DOES NOT TAKE UP, ONE LINE A MATTER'] + ['  ' + x for x in NOT_TAKEN] + ['  ' + FOR_AUTHOR]
    G += ['', '## WHAT (12) LEAVES TO THE ACTS AFTER, WITH ITS REASON, ONE LINE A MATTER'] + ['  ' + x for x in LEFT]
    G += ['  (R479)(12): ' + x for x in LEFT_R479()]
    backs, gated = C.read_backs()
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main)']
    for b in backs:
        G.append('  %s: remote main %s ; commits %d ; at or under the remote %d' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['', '## THE ROOT OF (14)',
          '  THE QUESTION, put once before this page through the composer, the relay pushed and read back before it was composed (data/b870_put_1.json).',
          '  recommended: %s' % recommended,
          '  THE ANSWER: %s' % (('"%s" ; its wait %.0f s, set apart' % (rans, root_s)) if root_ready else 'NOT READY at this page: the recommended option by (11)'),
          '  the act root: ' + act_root(),
          '', '## WHAT THE AUTHOR THEN HAS, IN PLAIN WORDS ((17))',
          '  %s' % (('The Control at Discriminant −23 stands at v1.32, entered in the gated repository in the place of v1.31: it sets the principal form among the real combinations of the zeta functions of its field`s ideal classes, enters the theorem that the principal form shows its sign last among its family at class numbers 2 and 3 with its two proofs in a new Appendix B, and reports b869`s registered test at class numbers 4 to 7 as a result.') if entered else
                    ('The Control at Discriminant −23 stands at v1.31, carried: %s.' % ('no key applied, a row of (4)(f) or the control of (4)(g) not as wanted' if carried_paper and wk and po else NY))),
          '  The records at Zenodo stand at the deposited editions ; a record for a new edition is the author`s to order.',
          '  The table of what is deposited beside what stands since: %s rows, %s AS DEPOSITED, %s AHEAD.' % pfx(tb, 4)[:3],
          '',
          '### ### **b870 CLOSED AS A RECORD CLOSE: WATKINS`S ROWS %s ; THE POLYNOMIALS %s ; THE EDITION %s ; THE GATE ITEMS %s ; (5)(d) DIFFERS %s ; THE TABLE AS DEPOSITED %s, AHEAD %s ; NO KERNEL WRITTEN ; NO TAG CUT OR MOVED ; NOTHING BUILT ; NOTHING SENT TO ZENODO ; LEDGER LINES %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              pfx(wk, 4)[3], pfx(po, 4)[3], 'ENTERED' if entered else ('CARRIED' if carried_paper and wk and po else NY), pfx(ga, 3)[0], pfx(se, 7)[2],
              pfx(tb, 4)[1], pfx(tb, 4)[2], len(lo.get('rows', [])), run_h, CEIL_H)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN %s' % ((k, h, p),))
    if re.search(r'\d+\.\d{5,}', text) or re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', text):
        sys.exit('### THE PAGE WOULD CARRY A FIGURE OF FIVE OR MORE PLACES OR AN IDENTIFIER`S FORM -- NOTHING WRITTEN')
    print(text)
    feet = (('carry search', sa_pre), ('tools dry', dry), ('Watkins', wk), ('polynomials', po), ('inside', ins), ('hook', hk), ('mask', mk),
            ('summaries', sm), ('table', tb), ('reader', tr))
    feet_ed = (('editions', ed), ('written', wr), ('repin', rp), ('builder', bl), ('scan', rs), ('glossary', gl), ('sentences', se),
               ('search', sr), ('gate', ga), ('safe', sa), ('inside after', sf), ('errata', er), ('registry', rg), ('bibliography', bi))
    left = [n for n, x in feet if not x] + ([] if carried_paper and wk and po else [n for n, x in feet_ed if not x])
    print('### FEET NOT READ: %d %s' % (len(left), ', '.join(left)))
    if mode != 'write':
        print('DRY, NOTHING WRITTEN')
        return 0
    if left:
        sys.exit('### A FOOT NOT READ -- NOTHING WRITTEN')
    with open(os.path.join(D, CLOSING), 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    print('written data/%s' % CLOSING)
    return 0


def LEFT_R479():
    """what (R479)(12) and the rulings it names leave, one line a matter, cut from b869's ferry at its clause (12) by its own words"""
    t = C.rd('b869_ferry.txt') if os.path.isfile(os.path.join(D, 'b869_ferry.txt')) else ''
    c = [l for l in t.split(NL) if l.startswith('(12) ')]
    if len(c) != 1:
        return ['NOT READ: clause (12) of data/b869_ferry.txt found %d times' % len(c)]
    body = c[0]
    i = body.find('CARRIED FROM b865')   # ### the matters after its NOT TAKEN UP list, each opening with words in capitals
    if i < 0:
        return ['NOT READ: the matters of clause (12) of data/b869_ferry.txt not found by their first words']
    return [s.strip().rstrip('.') + '.' for s in re.split(r'\.\s+(?=(?:[A-Z(][A-Z\'’()0-9]*\s){2,})', body[i:]) if s.strip()]


if __name__ == '__main__':
    a = sys.argv[1:]
    if a in (['closing', 'dry'], ['closing', 'write']):
        sys.exit(closing(a[1]))
    sys.exit(__doc__)
