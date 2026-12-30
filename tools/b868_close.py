# -*- coding: utf-8 -*-
"""tools/b868_close.py -- b868, (R478)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b868's own: carried from tools/b867_close.py by the standing carry (data/b868_carry_close.txt; the route carries from the act before
alone, so from b867 and not from b866, one line of the events bank saying so, (R478)(2)(il)) and set at step zero from this ruling's own
lines: its helpers are kept (the waits from the session file, each counted once and set apart; the read-backs of each commit against its
remote's main; the act root; the screens of the page); b867's papers page is dropped and closing() is b866's computing page (carried beside
in b867's tool as closing_b867) set to this act: the count of (10), one disposition each, from the banks of step zero, of (17)(a)
(data/b868_registrations.txt and its gate, read by its VERDICT line, data/b865_defects.txt (j)), of the routine's commit and the two new
tools' searches and the fields tool's dry run ((17)(b)), of (17)(c) (data/b868_controls.txt), (17)(d) (data/b868_control_fields.txt),
(17)(e) (data/b868_fields.txt), (17)(f) (data/b868_scores.txt) and of (9) (data/b868_ledgerlines.json); the expectations N1 to N10, each
read on its own; what the author then has by (17)(g); the root of (14). Each foot is read by the needle tools/b868_ledgerlines.py fixes for
it, the form tools/b868_fields.py writes by import; a bank not yet written prints NOT YET WRITTEN, so that the dry run at step zero runs to
its end ((R478)(2)(il)). It names no scans bank it does not write.
  python -X utf8 -u tools/b868_close.py closing dry|write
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
import b868_worklist as K   # noqa: E402
import b855_keys as KT      # noqa: E402  (its identifiers alone, for the helpers' planted control; no keys tool at this act)
import b790_close as C      # noqa: E402
import b868_ledgerlines as LL   # noqa: E402  (the feet's needles, one source with the fields tool)

ACT = 'b868'
NL = '\n'
OPENING = '2026-12-30T21:29:51Z'        # ### b868: the opening row, step 1 (relay e8f9ac4c)
OPENING_COMMIT = 'e8f9ac4c'
AMEND_COMMIT = 'a31097c4'
SCANS = 'b868_close_scans'              # ### the helpers' name for it alone; no route of this act writes or reads it
CLOSING = 'b868_closing.txt'
HOOK_BANK = 'data/b868_hook_refusals.txt'
GATED_AT = '2cffb4e9'   # ### the gated repository's main at the act's start, which takes nothing at this act ((6), (15))
ROOT_HEADER = 'Next act'
D_HEADER = 'No second question'   # ### no question but the root's at this act
SETS = LL.SETS
TOOLS2 = ('tools/b868_family.py', 'tools/b868_fields.py')
WHOLE = {2: 18, 3: 16, 4: 10, 5: 4, 6: 2, 7: 3}   # ### [P](5): the 53 fields part 3 marks WHOLE, by class number
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b868_relay_push-b868-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: [], D_HEADER: []}
NOT_RUN = ('the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records '
           'tool, the READMEs tool, the levelling route and the table tool')

NOT_TAKEN = (   # ### (R478)(12), NOT TAKEN UP, one line a matter
    'Any Lean file: not taken up ; no Lean file is in a commit of this act ((12), (15)).',
    'A build, a run from source or a print of axioms: not taken up ; nothing built, no toolchain called, no dispatch sent ((12), (15)).',
    'A key, an edition or a gate: not taken up ; no paper`s file written, the gated repository takes nothing ((4) to (7), (12)).',
    'A record or a version at Zenodo: not taken up ; it is the author`s to order ; no call went to Zenodo ((12), (15)).',
    'A kernel`s README or tag: not taken up ; no kernel took a commit and no tag was cut, moved or deleted ((12), (15)).',
    'The fields of class number 8 and above, at which the family has four weights or more: not taken up ((12), [P](9)).',
    'Members with complex weights: not taken up ((12), [P](9)).',
    'A proof at class numbers 4 to 7: not taken up ((12), [P](9)).',
    'A zero of any member, and any value of a function: not taken up ; none computed and none located ((12), (15)).',
)
LEFT = (   # ### (R478)(12), CARRIED, and what (R477)(12) and the rulings it names leave, one line a matter
    'CARRIED FROM b865, for the next act that calls the evaluators of tools/b800_pencil.py: a control of the floor that shows the two precisions differ in the arithmetic ((R476)(1)(np)).',
    'A SENTENCE OF A PAPER ON THIS ACT`S RESULT: written by no key here ((12)).',
    'THE CONTROL PAPER`S ONE EDITION AFTER THIS ACT, a papers act`s: the theorem at class number 3 with its proof, as (R477) keyed them and b867 did not enter them after the author`s strike ([W49]), the keys cut once more with the remark of (1)(ny) mended ; the theorem at class number 2 with its proof ; and what this act banks ((12)).',
    'THE LINE b867`s GATE SET BESIDE ITS ITEMS FOR THE NAVIGATOR (data/b867_gate_read_OPP.txt :53 ; data/b867_closing.txt :85): no item, and no key is cut for it ((12)).',
    'WHAT (R477)(12) AND THE RULINGS IT NAMES LEAVE stands as written there (data/b867_ferry.txt), one line a matter below ((12)).',
    'A Lean statement of the theorem at class number 3, its steps using the class group ((R477)(12)).',
    'A line of FINDINGS for the theorem ((R477)(12)).',
    'The criterion paper`s row C27, for the author`s read with the papers that carry it ((R477)(12)).',
    'A source for the theorem at class number 3 ((R477)(12)).',
    'Heights above 445 for b866`s family ; the three class characters under one criterion ; a second score of b866`s registration ((R476)(12) as (R477)(12) names it).',
    'A record or a version at Zenodo for each tag cut since the deposit: the author`s to order.',
    'The sentence beside CT-E1`s items ; whether the papers inside take the author`s line ; the Glossary entries and the technique`s name ; the sentences noted for the editions after deposit ((R477)(12)).',
    'b864`s, b866`s and b867`s act roots, not made at their closes and not ordered by (R478).',
)
DEFAULTS = (   # ### (R478)(11) and the block's defaults
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked (the host scan) before its stage'),
    ('over the ceiling', 'the defaults of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('a control of (17)(c) FAILED', 'the four sets not run, the five NOT RUN WITH THE CAUSE', None),
    ('the control of the forecast OUTSIDE', 'the four sets run and reported, the five NOT SCORED', None),
    ('a field the routine does not decide', 'named with the step, scored by [P](4)', None),
    ('a field at which the routine raises', 'its last line banked, the field not decided, the run going on', None),
    ('a figure of part 3 not returned at T-4', '(S-4) NOT SCORED WITH THE CAUSE', None),
    ('a carried tool not set in the half hour', 'that part by hand from the banks, named', None),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
# ### the summaries met in the act, each with the call that followed it (tools/standing/chain.py), set at the close from the chain read
SUMMARIES = (('step zero', ':14821', '21:28:53Z', 'the chain read, then the restatement', True),
             ('component 1', ':15725', '22:13:27Z', 'the chain read, then the restatement', True))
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
    # ### the registration gate prints its verdict as a VERDICT line, not a foot (data/b865_defects.txt (j)); read once by its own needle
    p = os.path.join(D, 'b868_reg_gate.txt')
    if not os.path.isfile(p):
        return 'NOT YET WRITTEN: data/b868_reg_gate.txt'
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
    price = jl0('b868_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 3.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    CONTROL_BY_H, FIELDS_BY_H = 1.5, 2.0   # ### (3)(c): the control of the forecast a half hour ahead of hour 2, the four sets begun by hour 2
    ev = tagged(('b868_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b868_defects.txt',), r'^    \(([a-z]+)\) ')
    ms = tagged(('b868_misses.txt',), r'^    \((\d+)\) ')
    steps = (jl0('b868_steps.json', {}) or {}).get('rows', [])
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz, c1, c2, c3, cl = first('step zero'), first('component 1'), first('component 2'), first('component 3'), first('closing')
    stepzero_end = sz[-1] if sz else OPENING
    begun = cl[0] if cl else now
    rw = ([w for w in W if w['header'] == ROOT_HEADER] or [None])[-1]
    apart = (rw['wait'] or 0.0) if rw else 0.0
    run_h = C.hours(OPENING, now) - apart / 3600.0
    close_clock_h = C.hours(OPENING, begun)
    close_h = close_clock_h - apart / 3600.0
    close_kept = close_h <= CLOSE_BY_H
    hr_ = lambda xs: ('%s (hour %.2f)' % (xs[0][11:], C.hours(OPENING, xs[0]))) if xs else 'NOT YET'
    NY = 'NOT YET WRITTEN'
    tools = soft('b868_tools_dry.txt', LL.RX_TOOLS)
    routine = soft('b868_routine.txt', LL.RX_ROUTINE)
    srch = {t: soft('b868_search.txt', LL.rx_search(t)) for t in TOOLS2}
    dry = soft('b868_fields_dry.txt', LL.RX_DRY)
    seenr = soft('b868_registrations.txt', LL.RX_SEEN)
    ctl = soft('b868_controls.txt', LL.RX_CONTROLS)
    fc = soft('b868_control_fields.txt', LL.RX_FORECAST)
    st = {s: soft('b868_fields.txt', LL.rx_set(s)) for s in SETS}
    bc = soft('b868_scores.txt', LL.RX_BYCLASS)
    sc = soft('b868_scores.txt', LL.RX_SCORE)
    lo = jl0('b868_ledgerlines.json', {})
    hk = C.rd('b868_hook_mask_control.txt') if os.path.isfile(os.path.join(D, 'b868_hook_mask_control.txt')) else ''
    hr = [l for l in lines_of('b868_hook_refusals.txt') if l.strip() and not l.startswith('#')]
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    reg_push = [r for r in steps if r.get('phase') == 'component 1']
    words = list(sc[:5]) if sc else []
    scored = bool(sc) and all(w in ('HELD', 'REFUTED') for w in words)
    all_held = bool(sc) and all(w == 'HELD' for w in words)
    rec_a = ('the navigator reads the scores and the author names what is taken next, on which a ruling follows (recommended where the five are '
             'scored, HELD or REFUTED, (14))')
    rec_b = ('a short act for what this act carries, a run not ended, a field not decided or a tool not set, under its own ruling and the same '
             'registration (recommended where one stands, (14))')
    recommended = rec_a if scored else rec_b
    rans = rw['answer'] if rw else None
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = 'NOT USED: the close begun at %s, hour %.2f, %s hour %.2f' % (begun[11:], close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H)
    c_fail = bool(ctl) and 'FAILED' in ctl
    undec = {s: (st[s][6] if st[s] else None) for s in SETS}
    und_any = [s for s in SETS if undec[s] not in (None, 'NONE')]
    miss4 = st['T-4'][7] if st['T-4'] else None
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d,
            'a control of (17)(c) FAILED': ('USED: a control FAILED, the four sets not run' if c_fail else 'NOT USED' if ctl else 'NOT YET: ' + NY),
            'the control of the forecast OUTSIDE': (('USED: OUTSIDE' if fc[3] == 'OUTSIDE' else 'NOT USED: AS WANTED') if fc else 'NOT YET: ' + NY),
            'a field the routine does not decide': (('USED at %s' % ' ; '.join('%s %s' % (s, undec[s]) for s in und_any)) if und_any else
                                                    'NOT USED: no field not decided' if all(st.values()) else 'NOT YET: ' + NY),
            'a field at which the routine raises': (('NOT USED: no field raised, no row of the unit files carries an error' if not any('THE ERROR ' in ln for ln in (C.rd('b868_fields.txt') or '').split(NL))
                                                     else 'USED: the fields whose rows carry THE ERROR in data/b868_fields.txt') if all(st.values()) else 'NOT YET: ' + NY),
            'a figure of part 3 not returned at T-4': (('USED at %s' % miss4 if miss4 != 'NONE' else 'NOT USED: each figure of part 3 returned at T-4') if miss4 else 'NOT YET: ' + NY),
            'a carried tool not set in the half hour': (('NOT USED: both run dry at step zero' if tools[0] == tools[1] == 'RUN DRY TO ITS END' else
                                                         'USED: %s ; %s' % tools) if tools else 'NOT YET: ' + NY)}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay %s): amendment row 1 ; no mirror built at this act' % AMEND_COMMIT),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b868-preroot in the relay, moved forward at each part, and in the papers at the ledger commit ; nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R478)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers in the scratch folder ; the fields tool`s unit files under data/b868_*'),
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
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'USED: each foot read by the needle its writer`s form fixes (tools/b868_ledgerlines.py), each yield printed'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'USED: as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'USED: no value of a function computed and no zero located ; no zero of the control printed ; this page screened'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED, NOT KEPT AT ONE PART: as (R478)(2)(im) and defects (c)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no repository, branch, tag, release or draft deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s, before component 1`s first write' % stepzero_end[11:]),
        ('(R478)(2)(il)', 'THE TOOLS', 'USED: the ledger-lines tool and the close carried by the standing carry under this act`s name from b867 (the route carries from the act before alone), set from (R478) and run dry at step zero (%s) ; the routine (%s) ; the fields tool written ; the searches by the syntax tree (%s) ; the fields tool run dry after the searches, as (17)(b) orders them (%s, its one FAIL its own check of the search bank`s absence, defects (a)) ; each committed before its run, a dry run counted as a run ; NOT RUN: %s' % (
            ' ; '.join(tools) if tools else NY, routine[3] if routine else NY,
            ' ; '.join('%s %s' % (t, srch[t][4] if srch[t] else NY) for t in TOOLS2), (dry if isinstance(dry, str) else dry[0]) if dry else NY, NOT_RUN)),
        ('(R478)(2)(im)', 'THE PARTS', 'USED, NOT KEPT AT ONE PART: (17)(a), the two tools and the controls and the control of the forecast each with its bank committed, its step row and the relay pushed and read back before the next (relay 9adefdf6, 781e4618) ; the four sets, the score and the ledger-lines banks committed (relay 8cce226e, 6e139c2d) and NOT pushed before the root`s question, which cited them ; pushed after the author`s answer and read back at 49b1af9a (defects (c), events (23))'),
        ('(R478)(2)(in)', 'THE REPEATS RESTATED ; THE CHAIN READ AND THE RESTATEMENT AFTER EACH SUMMARY', 'USED: restated at step zero and after each summary ; the root`s question put through the composer before this page'),
        ('(R478)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b868_hook_mask_control.txt)' % ('AS WANTED' if hk and 'NOT AS WANTED' not in hk else 'NOT AS WANTED' if hk else NY)),
    )
    waits_line = ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                             '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'
    CT = ('K-1 %s ; K-2 %s ; K-3 %s (the model sent %s, not sent %s) ; K-4 %s ; K-5 %s ; K-6 %s' % ctl) if ctl else NY
    FC = ('fields marked WHOLE %s ; the two members and no other, exact, with the figures of part 3 %s ; the routes equal %s ; %s' % fc) if fc else NY
    SL = lambda s: (('fields %s ; the two and no other %s ; the two and sums over subgroups %s ; a member that is no sum %s ; not decided %s ; '
                     'another member at %s ; not decided at %s ; figures of part 3 not returned at %s' % st[s][:8]) if st[s] else NY)
    SC = ('(S-4) %s ; (S-5) %s ; (S-6) %s ; (S-7) %s ; (S-G) %s ; THE OUTCOME: %s' % sc) if sc else NY
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R478)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b868_close.py closing)' % (ACT, now), '',
         '### The ruling (R478), three parts: part 1 the ruling with its ferry and its texts, 92217 bytes, sha256 e0eb91cc (data/b868_ferry.txt ; '
         'its texts data/b868_texts.txt) ; part 2 the routine, 34213 bytes, sha256 8f736d5d (tools/b868_family.py) ; part 3 the figures seen at '
         'the navigator`s seat, 8445 bytes, sha256 22be663b (data/b868_seen.txt).',
         '### The opening row relay %s at %s ; the ceiling %.2f h by (3)(a), to %s, the root`s wait apart ; the control of the forecast begun by '
         'hour %.2f, %s ; the four sets begun by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING_COMMIT, OPENING, CEIL_H, at_h(CEIL_H)[11:], CONTROL_BY_H, at_h(CONTROL_BY_H)[11:], FIELDS_BY_H, at_h(FIELDS_BY_H)[11:],
             CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; (17)(a) first committed at %s ; component 2 first at %s ; component 3 first at %s ; '
         'the close begun at %s (hour %.2f with the root`s wait apart, %.2f of the clock), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), hr_(c1), hr_(c2), hr_(c3), begun[11:], close_h, close_clock_h,
             'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % waits_line, '',
         '## (1) b867 AT ITS WEIGHT AND THE CORRIGENDUM (data/b868_corrigendum.txt)',
         '  ' + (C.foot('b868_corrigendum.txt') if os.path.isfile(os.path.join(D, 'b868_corrigendum.txt')) else NY), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b867 BY (1): its last push capture and the appends to this act`s scan bank, each TAKEN at the opening row (relay %s) ; '
         'its other working files named (data/b868_corrigendum.txt)' % OPENING_COMMIT,
         '  THE CLOSE TOOL AND THE LEDGER-LINES TOOL (data/b868_tools_dry.txt): %s' % (('THE CLOSE TOOL %s ; THE LEDGER-LINES TOOL %s' % tools) if tools else NY),
         '  THE ROUTINE (data/b868_routine.txt): %s' % (('tools/b868_family.py %s bytes, sha256 %s ; the delivery`s part 2 %s ; %s' % routine) if routine else NY)]
    G += ['  THE SEARCH OF %s (data/b868_search.txt): %s' % (t, ('NETWORK %s ; A PROCESS OR A SEND %s ; A REMOTE, ZENODO OR A URL %s ; A WRITE OUTSIDE ITS NAMES %s ; %s' % srch[t]) if srch[t] else NY) for t in TOOLS2]
    G += ['  THE FIELDS TOOL`S DRY RUN (data/b868_fields_dry.txt): %s' % (('RUN DRY TO ITS END: %s' % dry) if dry else NY),
          '  BY (17)(a), THE REGISTRATION (data/b868_registrations.txt, part 3 beside it as data/b868_seen.txt): %s ; its gate (data/b868_reg_gate.txt): %s ; the push that carries it: %s' % (
              ('BANKED ; ' + seenr) if seenr else NY, reg_verdict(),
              ('relay %s at %s' % (reg_push[0]['commit'][:8], reg_push[0]['at'])) if reg_push else 'NOT YET'),
          '  BY (17)(c), THE CONTROLS (data/b868_controls.txt): %s' % CT,
          '  BY (17)(d), THE CONTROL OF THE FORECAST AT THE 53 FIELDS MARKED WHOLE (data/b868_control_fields.txt): %s' % FC]
    G += ['  BY (17)(e), THE SET %s (data/b868_fields.txt, its %d fields): %s' % (s, LL.SET_SIZE[s], SL(s)) for s in SETS]
    G += ['  BY (17)(f), THE SCORE (data/b868_scores.txt, each sentence cut from the banked block): %s' % SC,
          '  WHAT WAS PRINTED THAT THE REGISTRATION DOES NOT SCORE: at each field with a subgroup other than the least and the whole, the largest of the sums` least negative indices as a fraction of n0 (data/b868_fields.txt) ; the values at n0 and the order of the sums at T-6 (N5, N9), named as unscored',
          '  THIS ACT`S LEDGER LINE ((9)): %s' % (' ; '.join('[%s] ENTERED, OPEN_TRAILS.md :%d' % (r['key'], r['ot_line']) for r in lo.get('rows', [])) or 'NOT YET ENTERED'),
          '  NO LINE OF ERRATA, NO REGISTRY ROW, NO LINE OF FINDINGS: none written at this act ((9))',
          '  THE CORRIGENDUM LINES (nx) TO (oa): ENTERED in data/b868_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b868_author_words.txt before any clause resting on one ; none struck',
          '  THE SUMMARIES MET ((2)(in)), EACH WITH THE CALL THAT FOLLOWED IT: ' + CHAIN_READS,
          '  WHAT (12) NAMES: below, each by one line',
          '  THE LIST OF (3)(d): data/b868_writes_after_lock.txt, banked at step zero',
          '  THE HOURS RUN, THE WAITS SET APART AND THE HOURS PAUSED: as the head of this page',
          '  THE TOOLS NAMED NOT RUN ((2)(il)): %s -- NOT RUN' % NOT_RUN,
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
          '  events %d (data/b868_events.txt) ; defects %d (data/b868_defects.txt), lettered %s ; the hook`s refusals %d (data/b868_hook_refusals.txt)' % (
              len(ev), len(df), ', '.join(df) or 'NONE', len(hr)),
          '  the misses %d (data/b868_misses.txt), each with the reading taken' % len(ms), '']
    hold = lambda c: 'HOLDS' if c else 'DOES NOT HOLD'
    vals = {s: (st[s][8] if st[s] else None) for s in SETS}
    o32 = st['T-6'][9] if st['T-6'] else None
    G += ['## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %s' % (hold(tools[0] == tools[1] == 'RUN DRY TO ITS END') if tools else 'NOT READ', ('the close tool %s ; the ledger-lines tool %s' % tools) if tools else NY),
          '  (N2) %s -- the seat`s row %s' % (hold(seenr == 'NOTHING SEEN') if seenr else 'NOT READ', seenr or NY),
          '  (N3) %s -- %s' % (hold(not c_fail) if ctl else 'NOT READ', CT),
          '  (N4) %s -- the fields not decided: %s' % (hold(not und_any) if all(st.values()) else 'NOT READ',
                                                     ' ; '.join('%s %s' % (s, undec[s] if undec[s] is not None else NY) for s in SETS)),
          '  (N5) %s -- the values at n0: T-5 %s ; T-7 %s (scored by nothing in [P])' % (
              hold(vals['T-5'] == '-2' and vals['T-7'] == '-2') if vals['T-5'] and vals['T-7'] else 'NOT READ', vals['T-5'] or NY, vals['T-7'] or NY),
          '  (N6) %s -- after each summary the chain read and the restatement the next two calls: %s' % (hold(all(s[4] for s in SUMMARIES)), CHAIN_READS),
          '  (N7) %s -- the control of the forecast %s (the registration`s, standing or falling by block [P])' % (hold(fc[3] == 'AS WANTED') if fc else 'NOT READ', fc[3] if fc else NY),
          '  (N8) %s -- the five: %s (the registration`s)' % (hold(all_held) if sc else 'NOT READ', ', '.join(w.strip() for w in words) if sc else NY),
          '  (N9) %s -- at T-6 the sum of order 3 below the sum of order 2 at %s of the set`s %d (scored by nothing in [P])' % (
              hold(o32 == '%d OF %d' % (LL.SET_SIZE['T-6'], LL.SET_SIZE['T-6'])) if o32 else 'NOT READ', o32 or NY, LL.SET_SIZE['T-6']),
          '  (N10) %s -- the page at hour %.2f with the waits apart, the ceiling %.2f' % (hold(run_h <= CEIL_H and close_kept), run_h, CEIL_H), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['', '## WHAT THE AUTHOR THEN HAS ((17)(g)), IN PLAIN WORDS ; NOTHING IN A PAPER, A KERNEL OR AT ZENODO IS CHANGED',
          '  1. The fields of each class number at which the principal form`s member and the field`s zeta function are the two members with no negative coefficient below n0: %s ; the controls the 53 fields part 3 marks WHOLE (%s), the test the other 142.' % (
              (' ; '.join('class number %d at %s' % (h, c) for h, c in zip(LL.CLASS_NUMBERS, bc))) if bc else NY,
              ', '.join('%d at class number %d' % (WHOLE[h], h) for h in LL.CLASS_NUMBERS)),
          '  2. Each field at which another member has none, with that member (data/b868_fields.txt): %s.' % (' ; '.join('%s at %s' % (s, st[s][5]) for s in SETS) if all(st.values()) else NY),
          '  3. Each field not decided: %s.' % (' ; '.join('%s at %s' % (s, undec[s]) for s in SETS) if all(st.values()) else NY),
          '  4. The outcome, in the sentence block [P] gives for it: %s' % (sc[5].strip() if sc else NY),
          '', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b868 CLOSED AS A RECORD CLOSE: THE REGISTRATION %s ; THE CONTROLS %s ; THE CONTROL OF THE FORECAST %s ; THE FIVE %s ; NO KERNEL WRITTEN ; NO TAG CUT OR MOVED ; NOTHING BUILT ; NOTHING SENT TO ZENODO ; NO VALUE OF A FUNCTION COMPUTED ; LEDGER LINES %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              'BANKED' if seenr else NY, 'AS WANTED 6 OF 6' if ctl and not c_fail else (CT if ctl else NY), fc[3] if fc else NY,
              ', '.join(w.strip() for w in words) if sc else NY, len(lo.get('rows', [])), run_h, CEIL_H)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN %s' % ((k, h, p),))
    if re.search(r'\d+\.\d{5,}', text) or re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', text):
        sys.exit('### THE PAGE WOULD CARRY A FIGURE OF FIVE OR MORE PLACES OR AN IDENTIFIER`S FORM -- NOTHING WRITTEN')
    print(text)
    nfeet = 9 + len(SETS)
    left = sum(1 for x in (tools, routine, srch[TOOLS2[0]], srch[TOOLS2[1]], dry, seenr, ctl, fc, bc, sc) if not x) + sum(1 for s in SETS if not st[s])
    if mode != 'write':
        print('DRY, NOTHING WRITTEN ; FEET NOT YET WRITTEN %d OF %d' % (left, nfeet + 1))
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
