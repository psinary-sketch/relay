# -*- coding: utf-8 -*-
"""tools/b867_close.py -- b867, (R477)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b867's own: carried from tools/b866_close.py by the standing carry (data/b867_carry_close.txt) and set at step zero ((R477)(2)(if)) from
this ruling's own lines: its helpers are kept (the waits from the session file, each counted once and set apart; the read-backs of each
commit against its remote's main; the act root; the screens of the page) and the scans() route is b835's unchanged, run by no route of
this act ((R477)(2)(if): the close names no scans bank it does not write). closing() is set to this act: the count of (10), one
disposition each, from the banks of step zero, of (17)(a) (data/b867_registrations.txt and its gate, read by its VERDICT line), of the
members tool's search and dry run, of (17)(c) (data/b867_controls.txt), (17)(d) (data/b867_control_field.txt), (17)(e)
(data/b867_fields.txt), (17)(f) (data/b867_scores.txt) and of (9) (data/b867_ledgerlines.json); the expectations N1 to N10, each read on
its own; what the author then has by (17)(g); the root of (14). Each foot is read by the needle tools/b867_ledgerlines.py fixes for it,
the form tools/b867_members.py writes by import; a bank not yet written prints NOT YET WRITTEN, so that the dry run at step zero runs to
its end ((R477)(2)(if)).
  python -X utf8 -u tools/b867_close.py closing dry|write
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
import b867_worklist as K   # noqa: E402
import b855_keys as KT      # noqa: E402  (its identifiers alone, for the helpers' planted control; no keys tool at this act)
import b790_close as C      # noqa: E402
import b867_ledgerlines as LL   # noqa: E402  (the feet's needles, one source with the members tool)

ACT = 'b867'
NL = '\n'
OPENING = '2026-12-30T01:33:02Z'        # ### b867: the opening row, step 1 (relay 3eb7c4ea)
OPENING_COMMIT = '3eb7c4ea'
AMEND_COMMIT = 'dfcb92e6'
SCANS = 'b867_close_scans'
CLOSING = 'b867_closing.txt'
HOOK_BANK = 'data/b867_hook_refusals.txt'
GATED_AT = '5245fb3a'   # ### the gated repository's main at the act's start, which takes nothing at this act ((6), (15))
ROOT_HEADER = 'Next act'
D_HEADER = 'No second question'   # ### no question but the root's at this act
FIELDS = LL.FIELDS
PRIMES_WANT = {-31: '2, 5, 7', -59: '3, 5, 7', -83: '3, 7, 11', -107: '3, 11, 13'}   # ### (N5)
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b867_relay_push-b867-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: [], D_HEADER: []}
NOT_RUN = ('the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records '
           'tool, the READMEs tool, the levelling route and the table reader')

NOT_TAKEN = (   # ### (R477)(12), NOT TAKEN UP, one line a matter
    'Any Lean file: not taken up ; no Lean file is in a commit of this act ((12), (15)).',
    'A build, a run from source or a print of axioms: not taken up ; nothing built, no toolchain called, no dispatch sent ((12), (15)).',
    'A key, an edition or a gate: not taken up ; no paper`s file written, the gated repository takes nothing ((4) to (7), (12)).',
    'A record or a version at Zenodo: not taken up ; it is the author`s to order ; no call went to Zenodo ((12), (15)).',
    'A kernel`s README or tag: not taken up ; no kernel took a commit and no tag was cut, moved or deleted ((12), (15)).',
    'The eleven other fields of class number 3, at which the least negative index of the principal form runs to 83317: not taken up ((12), [P](9)).',
    'Members at a complex t: not taken up ((12), [P](9)).',
    'A proof of the statement by the exponent patterns of Appendix A of the control paper: not taken up ; the navigator names it as the next step where the four hold ((12)).',
    'The family at a field of another class number: not taken up ((12)).',
    'A zero of any member: not taken up ; no value of a function computed and no zero located ((12), (15)).',
    'A sentence of a paper on this act`s result: written by no key here ; the author reads the scores ((9), (12)).',
)
LEFT = (   # ### (R477)(12), CARRIED, and what (R476)(12) and the rulings it names leave, one line a matter
    'CARRIED FROM b866, for the next act that calls the evaluators of tools/b800_pencil.py: a control of the floor that shows the two precisions differ in the arithmetic (corrigendum (np)).',
    'WHAT (R476)(12) AND THE RULINGS IT NAMES LEAVE stands as written there (data/b866_ferry.txt), one line a matter below ((12)).',
    'Heights above 445 for the room at the two ends of b866`s family ((R476)(12)).',
    'The family at a field of class number 2 ((R476)(12)).',
    'The three class characters of the field under one criterion, a build of its own ((R476)(12)).',
    'A second score of b866`s registration under other definitions ((R476)(12)).',
    'A record or a version at Zenodo for each tag cut since the deposit (b862`s, b863`s and b864`s): the author`s to order.',
    'The sentence beside CT-E1`s items, held for the next batch ((R476) [C] (nk)).',
    'Whether the papers inside the gate take the author`s line.',
    'The Glossary entries and the name of the technique.',
    'The sentences noted for the editions after deposit.',
    'b864`s and b866`s act roots, not made at their closes and not ordered by (R477).',
)
DEFAULTS = (   # ### (R477)(11) and the block's defaults
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked (the host scan) before its stage'),
    ('over the ceiling', 'the defaults of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('a control of (17)(c) FAILED', 'the four fields not run, the four NOT RUN WITH THE CAUSE', None),
    ('a sign not decided at a field', 'that field NOT SCORED WITH THE CAUSE', None),
    ('the control of the forecast OUTSIDE', 'the four fields run and reported, the four NOT SCORED', None),
    ('a carried tool not set in the half hour', 'that part by hand from the banks, named', None),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
# ### the summaries met in the act, each with the call that followed it (tools/standing/chain.py), set at the close from the chain read
SUMMARIES = (('step zero', ':8680', '01:30:55Z', 'the chain read', True), ('step zero', ':9427', '02:10:38Z', 'the chain read', True))
CHAIN_READS = ('the boundaries met in the act, each with the call that followed it: ' +
               ' ; '.join('%s (%s, %s) %s' % (b, at, part, nxt) for part, b, at, nxt, _ok in SUMMARIES) +
               ' ; THE RULE HELD AT %d OF %d' % (sum(1 for s in SUMMARIES if s[4]), len(SUMMARIES)))


def lines_of(name):
    return C.rd(name).split(NL) if os.path.isfile(os.path.join(D, name)) else []


def tagged(names, rx):
    out = []
    for n in names:
        out += [m.group(1) for m in (re.match(rx, l) for l in lines_of(n)) if m]
    return out


def act_root():
    r = [l for l in lines_of('act_roots.txt') if re.match(r'^\S*\s*%s\b' % ACT, l) or (' %s ' % ACT) in l[:40]]
    return r[-1].strip() if r else 'NOT YET MADE'


def reg_verdict():
    # ### the registration gate prints its verdict as a VERDICT line, not a foot (b866 defects (j)); read once by its own needle
    p = os.path.join(D, 'b867_reg_gate.txt')
    if not os.path.isfile(p):
        return 'NOT YET WRITTEN: data/b867_reg_gate.txt'
    v = [l.split(':', 1)[1].strip() for l in io.open(p, encoding='utf-8').read().split('\n') if l.strip().startswith('VERDICT') and ':' in l]
    return ('%s (its VERDICT line)' % v[0]) if len(v) == 1 else 'VERDICT LINES %d, NOT READ' % len(v)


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


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W0, _A = C.waits()
    W, seen = [], set()
    for w in W0:
        key = (w['header'], w['ask'])
        if key in seen:
            continue
        seen.add(key)
        W.append(w)
    price = jl0('b867_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 3.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    CONTROL_BY_H, FIELDS_BY_H = 1.5, 2.0   # ### (3)(c): the control field a half hour ahead of hour 2, the four fields begun by hour 2
    ev = tagged(('b867_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b867_defects.txt',), r'^    \(([a-z]+)\) ')
    ms = tagged(('b867_misses.txt',), r'^    \((\d+)\) ')
    steps = (jl0('b867_steps.json', {}) or {}).get('rows', [])
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz, c1, c2, c3, cl = first('step zero'), first('component 1'), first('component 2'), first('component 3'), first('closing')
    stepzero_end = sz[-1] if sz else OPENING
    begun = cl[0] if cl else now
    rw = ([w for w in W if w['header'] == ROOT_HEADER] or [None])[-1]
    apart = (rw['wait'] or 0.0) if rw else 0.0
    run_h = C.hours(OPENING, now) - apart / 3600.0
    # ### the root's wait falls before the close ((14): the question put before the closing page), so it is set apart from the close's
    # ### hour as from the page's ((3)(a)); the hour of the clock is printed beside it (mended at the close: the carried form read the clock alone)
    close_clock_h = C.hours(OPENING, begun)
    close_h = close_clock_h - apart / 3600.0
    close_kept = close_h <= CLOSE_BY_H
    hr_ = lambda xs: ('%s (hour %.2f)' % (xs[0][11:], C.hours(OPENING, xs[0]))) if xs else 'NOT YET'
    NY = 'NOT YET WRITTEN'
    tools = soft('b867_tools_dry.txt', LL.RX_TOOLS)
    search = soft('b867_members_search.txt', LL.RX_SEARCH)
    dry = soft('b867_members_dry.txt', LL.RX_DRY)
    seenr = soft('b867_registrations.txt', LL.RX_SEEN)
    ctl = soft('b867_controls.txt', LL.RX_CONTROLS)
    cf = soft('b867_control_field.txt', LL.RX_CONTROL)
    fs = {d: soft('b867_fields.txt', LL.rx_field(d)) for d in FIELDS}
    sc = soft('b867_scores.txt', LL.RX_SCORE)
    lo = jl0('b867_ledgerlines.json', {})
    hk = C.rd('b867_hook_control.txt') if os.path.isfile(os.path.join(D, 'b867_hook_control.txt')) else ''
    hr = [l for l in lines_of('b867_hook_refusals.txt') if l.strip() and not l.startswith('#')]
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    reg_push = [r for r in steps if r.get('phase') == 'component 1']
    scored = bool(sc) and all(w in ('HELD', 'REFUTED') for w in sc[:4])
    all_held = bool(sc) and all(w == 'HELD' for w in sc[:4])
    rec_a = ('the navigator reads the scores and the author names what is taken next, on which a ruling follows (recommended where the four are '
             'scored, HELD or REFUTED, (14))')
    rec_b = ('a short act for what this act carries, a run not ended, a field not scored or a tool not set, under its own ruling and the same '
             'registration (recommended where one stands, (14))')
    recommended = rec_a if scored else rec_b
    rans = rw['answer'] if rw else None
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = 'NOT USED: the close begun at %s, hour %.2f, %s hour %.2f' % (begun[11:], close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H)
    c_fail = bool(ctl) and 'FAILED' in ctl
    und = {d: (fs[d][6] if fs[d] else None) for d in FIELDS}
    und_any = [d for d in FIELDS if und[d] not in (None, '0')]
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d,
            'a control of (17)(c) FAILED': ('USED: a control FAILED, the four fields not run' if c_fail else 'NOT USED' if ctl else 'NOT YET: ' + NY),
            'a sign not decided at a field': (('USED at %s' % ', '.join(str(d) for d in und_any)) if und_any else
                                              'NOT USED: signs undecided 0 at each field' if all(fs.values()) else 'NOT YET: ' + NY),
            'the control of the forecast OUTSIDE': (('USED: OUTSIDE' if cf[5] == 'OUTSIDE' else 'NOT USED: AS WANTED') if cf else 'NOT YET: ' + NY),
            'a carried tool not set in the half hour': (('NOT USED: both run dry at step zero' if tools[0] == tools[1] == 'RUN DRY TO ITS END' else
                                                         'USED: %s ; %s' % tools) if tools else 'NOT YET: ' + NY)}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay %s): amendment row 1 ; no mirror built at this act' % AMEND_COMMIT),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b867-preroot in the relay, moved forward at each part, and in the papers at the ledger commit ; nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R477)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers in the scratch folder ; the members tool`s unit files under data/b867_*'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'NOT USED: a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE YET')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay %s), straight after the opening row' % AMEND_COMMIT),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'USED: as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper to the gate'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: each repair a forward commit ; no pushed commit rewritten in any repository'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question composed and banked before it was put'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'USED: each foot read by the needle its writer`s form fixes (tools/b867_ledgerlines.py), each yield printed'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'USED: as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'USED: no value of a function computed and no zero located ; no zero of the control printed ; this page screened'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R477)(2)(ig)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no repository, branch, tag, release or draft deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s, before component 1`s first write' % stepzero_end[11:]),
        ('(R477)(2)(if)', 'THE TOOLS', 'USED: the ledger-lines tool and the close carried by the standing carry under this act`s name, set from (R477) and run dry at step zero (%s) ; the members tool written, searched by its syntax tree (%s) and run dry first (%s) ; each committed before its run, a dry run counted as a run ; NOT RUN: %s' % (
            ' ; '.join(tools) if tools else NY, search[4] if search else NY, dry[0] if dry else NY, NOT_RUN)),
        ('(R477)(2)(ig)', 'THE PARTS', 'USED: (17)(a), the tool and its controls, the control field, the four fields and the score, each with its bank committed, its step row and the relay pushed and read back before the next'),
        ('(R477)(2)(ih)', 'THE REPEATS RESTATED ; THE CHAIN READ AND THE RESTATEMENT AFTER EACH SUMMARY', 'USED: restated at step zero and after each summary ; the root`s question put through the composer before this page'),
        ('(R477)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b867_hook_mask_control.txt)' % ('AS WANTED' if 'NOT AS WANTED' not in hk and hk else 'NOT AS WANTED')),
    )
    waits_line = ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                             '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'
    CT = ('K-1 %s ; K-2 %s ; K-3 %s ; K-4 %s ; K-5 %s' % ctl) if ctl else NY
    CF = ('n0 %s ; members read %s ; the indices met %s ; members other than t = 2 with no negative coefficient below 48 %s ; signs undecided %s ; '
          'the control of the forecast %s' % cf) if cf else NY
    FL = lambda d: (('the primes %s ; n0 %s (%s) ; members read %s ; the indices met %s ; between -1 and 0 %s ; signs undecided %s ; members '
                     'other than t = 2 with no negative coefficient below n0 %s' % fs[d]) if fs[d] else NY)
    SC = ('-31 %s ; -59 %s ; -83 %s ; -107 %s ; THE OUTCOME: %s' % sc) if sc else NY
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R477)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b867_close.py closing)' % (ACT, now), '',
         '### The ruling (R477), one file: the ruling with its ferry and its texts, 72615 bytes, sha256 c81ae73f (data/b867_ferry.txt ; its texts '
         'data/b867_texts.txt) ; no file beside it ; no part 2.',
         '### The opening row relay %s at %s ; the ceiling %.2f h by (3)(a), to %s, the root`s wait apart ; the control field begun by hour %.2f, %s ; '
         'the four fields begun by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING_COMMIT, OPENING, CEIL_H, at_h(CEIL_H)[11:], CONTROL_BY_H, at_h(CONTROL_BY_H)[11:], FIELDS_BY_H, at_h(FIELDS_BY_H)[11:],
             CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; (17)(a) first committed at %s ; component 2 first at %s ; component 3 first at %s ; '
         'the close begun at %s (hour %.2f with the root`s wait apart, %.2f of the clock), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), hr_(c1), hr_(c2), hr_(c3), begun[11:], close_h, close_clock_h,
             'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % waits_line, '',
         '## (1) b866 AT ITS WEIGHT AND THE CORRIGENDUM (data/b867_corrigendum.txt)',
         '  ' + (C.foot('b867_corrigendum.txt') if os.path.isfile(os.path.join(D, 'b867_corrigendum.txt')) else NY), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b866 BY (1): its last push capture and the appends to this act`s scan bank, each TAKEN at the opening row (relay %s) ; '
         'nine untracked working files of its tools left untracked and named (data/b867_corrigendum.txt)' % OPENING_COMMIT,
         '  THE CLOSE TOOL AND THE LEDGER-LINES TOOL (data/b867_tools_dry.txt): %s' % (('THE CLOSE TOOL %s ; THE LEDGER-LINES TOOL %s' % tools) if tools else NY),
         '  THE SEARCH OF THE MEMBERS TOOL (data/b867_members_search.txt): %s' % (('NETWORK %s ; A PROCESS OR A SEND %s ; A REMOTE, ZENODO OR A URL %s ; A WRITE OUTSIDE ITS NAMES %s ; %s' % search) if search else NY),
         '  ITS DRY RUN (data/b867_members_dry.txt): %s' % (('RUN DRY TO ITS END: %s' % dry) if dry else NY),
         '  BY (17)(a), THE REGISTRATION (data/b867_registrations.txt): %s ; its gate (data/b867_reg_gate.txt): %s ; the push that carries it: %s' % (
             ('BANKED ; ' + seenr) if seenr else NY, reg_verdict(),
             ('relay %s at %s' % (reg_push[0]['commit'][:8], reg_push[0]['at'])) if reg_push else 'NOT YET'),
         '  BY (17)(c), THE CONTROLS (data/b867_controls.txt): %s' % CT,
         '  BY (17)(d), THE CONTROL FIELD AT -23 (data/b867_control_field.txt, its stretches of t there): %s' % CF]
    G += ['  BY (17)(e), THE FIELD AT %d (data/b867_fields.txt, its stretches of t there): %s' % (d, FL(d)) for d in FIELDS]
    G += ['  BY (17)(f), THE SCORE (data/b867_scores.txt, each sentence cut from the banked block): %s' % SC,
          '  WHAT WAS PRINTED THAT THE REGISTRATION DOES NOT SCORE: for each index met as a least negative index, its exponents at the three primes (data/b867_fields.txt), named as unscored',
          '  THIS ACT`S LEDGER LINE ((9)): %s' % (' ; '.join('[%s] ENTERED, OPEN_TRAILS.md :%d' % (r['key'], r['ot_line']) for r in lo.get('rows', [])) or 'NOT YET ENTERED'),
          '  NO LINE OF ERRATA, NO REGISTRY ROW, NO LINE OF FINDINGS: none written at this act',
          '  THE CORRIGENDUM LINES (nm) TO (nr): ENTERED in data/b867_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b867_author_words.txt before any clause resting on one ; none struck',
          '  THE SUMMARIES MET ((2)(ih)), EACH WITH THE CALL THAT FOLLOWED IT: ' + CHAIN_READS,
          '  WHAT (12) NAMES: below, each by one line',
          '  THE LIST OF (3)(d): data/b867_writes_after_lock.txt, banked at step zero',
          '  THE HOURS RUN, THE WAITS SET APART AND THE HOURS PAUSED: as the head of this page',
          '  THE TOOLS NAMED NOT RUN ((2)(if)): %s -- NOT RUN' % NOT_RUN,
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-52s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED'] + ['  %-44s -> %-56s %s' % d for d in defaults]
    G += ['', '## WHAT (12) NAMES AS NOT TAKEN UP, EACH BY ONE LINE'] + ['  ' + x for x in NOT_TAKEN]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main)']
    for b in backs:
        G.append('  %s: remote main %s ; commits %d ; at or under the remote %d' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes nothing at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b867_events.txt) ; defects %d (data/b867_defects.txt), lettered %s ; the hook`s refusals %d (data/b867_hook_refusals.txt)' % (
              len(ev), len(df), ', '.join(df) or 'NONE', len(hr)),
          '  the misses %d (data/b867_misses.txt), each with the reading taken' % len(ms), '']
    hold = lambda c: 'HOLDS' if c else 'DOES NOT HOLD'
    primes = {d: (fs[d][0] if fs[d] else None) for d in FIELDS}

    def n9(d):
        f = fs[d]
        if not f:
            return None
        p = [int(x) for x in f[0].split(', ')]
        want = sorted({p[0] ** 2, p[0] * p[1]})
        got = sorted(int(x) for x in f[5].split(', ')) if f[5] != 'NONE' else []
        return got == want
    n4 = [cf[4] if cf else None] + [und[d] for d in FIELDS]
    G += ['## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %s' % (hold(tools[0] == tools[1] == 'RUN DRY TO ITS END') if tools else 'NOT READ', ('the close tool %s ; the ledger-lines tool %s' % tools) if tools else NY),
          '  (N2) %s -- the seat`s row %s' % (hold(seenr == 'NOTHING SEEN') if seenr else 'NOT READ', seenr or NY),
          '  (N3) %s -- %s' % (hold(all(x == 'AS WANTED' for x in ctl)) if ctl else 'NOT READ', CT),
          '  (N4) %s -- the signs undecided at -23 and the four: %s' % (hold(all(x == '0' for x in n4)) if all(x is not None for x in n4) else 'NOT READ',
                                                                       ' ; '.join('%s %s' % (d, x if x is not None else NY) for d, x in zip((-23,) + FIELDS, n4))),
          '  (N5) %s -- the primes: %s' % (hold(all(primes[d] == PRIMES_WANT[d] for d in FIELDS)) if all(primes.values()) else 'NOT READ',
                                           ' ; '.join('%d: %s' % (d, primes[d] or NY) for d in FIELDS)),
          '  (N6) %s -- after each summary the chain read and the restatement the next two calls: %s' % (hold(all(s[4] for s in SUMMARIES)), CHAIN_READS),
          '  (N7) %s -- the control of the forecast %s (the registration`s, standing or falling by block [P])' % (hold(cf[5] == 'AS WANTED') if cf else 'NOT READ', cf[5] if cf else NY),
          '  (N8) %s -- the four: %s (the registration`s)' % (hold(all_held) if sc else 'NOT READ', ', '.join(sc[:4]) if sc else NY),
          '  (N9) %s -- the indices met between -1 and 0 at each of the four, against p1^2 and p1*p2: %s (scored by nothing in [P])' % (
              hold(all(n9(d) for d in FIELDS)) if all(fs.values()) else 'NOT READ', ' ; '.join('%d: %s' % (d, fs[d][5] if fs[d] else NY) for d in FIELDS)),
          '  (N10) %s -- the page at hour %.2f with the waits apart, the ceiling %.2f' % (hold(run_h <= CEIL_H and close_kept), run_h, CEIL_H), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    late = [d for d in FIELDS if fs[d] and fs[d][7] != '0']
    G += ['', '## WHAT THE AUTHOR THEN HAS ((17)(g)), IN PLAIN WORDS ; NOTHING IN A PAPER, A KERNEL OR AT ZENODO IS CHANGED',
          '  1. Where the principal form`s member turns negative, and where the other members do: at -23 at %s, the others at %s ; %s.' % (
              cf[0] if cf else NY, cf[2] if cf else NY,
              ' ; '.join('at %d at %s, the others at %s' % (d, fs[d][1], fs[d][4]) if fs[d] else 'at %d %s' % (d, NY) for d in FIELDS)),
          '  2. Whether any other member waits as long: %s.' % (('at -23 %s ; ' % cf[3] if cf else '') + (' ; '.join('at %d %s' % (d, fs[d][7]) for d in FIELDS if fs[d]) or NY) +
                                                              (' (the fields with one or more: %s)' % ', '.join(str(d) for d in late) if late else '')),
          '  3. Whether the forecast held, in the sentence block [P] gives for that outcome: %s' % (sc[4].strip() if sc else NY),
          '  4. What was not scored, with its cause: %s' % ((', '.join('%d %s' % (d, w) for d, w in zip(FIELDS, sc[:4]) if w not in ('HELD', 'REFUTED')) or 'NONE') if sc else NY),
          '', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b867 CLOSED AS A RECORD CLOSE: THE REGISTRATION %s ; THE CONTROLS %s ; THE CONTROL OF THE FORECAST %s ; THE FOUR %s ; NO KERNEL WRITTEN ; NO TAG CUT OR MOVED ; NOTHING BUILT ; NOTHING SENT TO ZENODO ; NO VALUE OF A FUNCTION COMPUTED ; LEDGER LINES %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              'BANKED' if seenr else NY, 'AS WANTED 5 OF 5' if ctl and not c_fail else (CT if ctl else NY), cf[5] if cf else NY,
              ', '.join(sc[:4]) if sc else NY, len(lo.get('rows', [])), run_h, CEIL_H)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN %s' % ((k, h, p),))
    if re.search(r'\d+\.\d{5,}', text) or re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', text):
        sys.exit('### THE PAGE WOULD CARRY A FIGURE OF FIVE OR MORE PLACES OR AN IDENTIFIER`S FORM -- NOTHING WRITTEN')
    print(text)
    nfeet = 7 + len(FIELDS)
    left = sum(1 for x in (tools, search, dry, seenr, ctl, cf, sc) if not x) + sum(1 for d in FIELDS if not fs[d])
    if mode != 'write':
        print('DRY, NOTHING WRITTEN ; FEET NOT YET WRITTEN %d OF %d' % (left, nfeet))
        return 0
    with open(os.path.join(D, CLOSING), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('written data/%s' % CLOSING)
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a in (['closing', 'dry'], ['closing', 'write']):
        sys.exit(closing(a[1]))
    sys.exit(__doc__)
