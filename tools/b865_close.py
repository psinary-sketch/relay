# -*- coding: utf-8 -*-
"""tools/b865_close.py -- b865, (R475)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b865's own: carried from tools/b864_close.py by the standing carry (data/b865_carry_close.txt) and set at step zero ((R475)(2)(ic)), b864's
closing() having stood as b863 left it (b864 defects (c), (i)): its helpers are kept (the waits from the session file, each counted once and
set apart; the read-backs of each commit against its remote's main; the act root; the screens of the page) and the scans() route is b835's
unchanged. closing() is set to this act: the count of (10), one disposition each, from the banks of step zero, of (17)(a) (data/b865_
registrations.txt, its gate), of the ends tool's search and dry run, of (17)(c) (data/b865_controls.txt), the zeros (data/b865_zeros.txt),
(17)(d) (data/b865_field.txt), (17)(e) (data/b865_far.txt), (17)(f) (data/b865_scores.txt) and of (9) (data/b865_ledgerlines.json); the
expectations N1 to N10, each read on its own; what the author then has by (17)(g); the root of (14). Each foot is read by the needle
tools/b865_ledgerlines.py fixes for it, the form tools/b865_ends.py writes; a bank not yet written prints NOT YET WRITTEN, so that the
dry run at step zero runs to its end ((R475)(2)(ic)).
  python -X utf8 -u tools/b865_close.py scans dry|bank
  python -X utf8 -u tools/b865_close.py closing dry|write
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
import b865_worklist as K   # noqa: E402
import b855_keys as KT      # noqa: E402  (its identifiers alone, for the scans' planted control; no keys tool at this act)
import b790_close as C      # noqa: E402
import b865_ledgerlines as LL   # noqa: E402  (the feet's needles, one source with the ends tool)

ACT = 'b865'
NL = '\n'
OPENING = '2026-12-29T21:39:07Z'        # ### b865: the opening row, step 1 (relay 97fbaf6d)
OPENING_COMMIT = '97fbaf6d'
AMEND_COMMIT = '5c4c69fa'
SCANS = 'b865_close_scans'
CLOSING = 'b865_closing.txt'
HOOK_BANK = 'data/b865_hook_refusals.txt'
GATED_AT = '5245fb3a'   # ### b865: the gated repository's main at the act's start, which takes nothing at this act ((6), (15))
ROOT_HEADER = 'Next act'
D_HEADER = 'No second question'   # ### b865: no question but the root's at this act
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b865_relay_push-b865-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: [], D_HEADER: []}

NOT_TAKEN = (
    'Any Lean file: not taken up ; no Lean file is in a commit of this act ((12), (15)).',
    'A build, a run from source or a print of axioms: not taken up ; nothing built, no toolchain called, no dispatch sent ((12), (15)).',
    'A key, an edition or a gate: not taken up ; no paper`s file written, the gated repository takes nothing ((4) to (7), (12)).',
    'A record or a version at Zenodo: not taken up ; it is the author`s to order ; no call went to Zenodo ((12), (15)).',
    'A kernel`s README or tag: not taken up ; no kernel took a commit and no tag was cut, moved or deleted ((12), (15)).',
    'Heights above 445: not taken up ; the registration`s test there is for a ruling of its own ((12), [P](9)).',
    'The family at a field of class number 2: not taken up ((12)).',
    'The three class characters of the field under one criterion: not taken up ; a build of its own ((12)).',
    'A second score of this registration under other definitions: not taken up ((12)).',
    'A sentence of a paper on this act`s result: written by no key here ; the author reads the scores ((12)).',
)
LEFT = (
    'WHAT (R474)(12) AND THE RULINGS IT NAMES LEAVE stands as written there (data/b864_ferry.txt), one line a matter below ((12)).',
    'A record or a version at Zenodo for each tag cut since the deposit (b862`s, b863`s and b864`s): the author`s to order.',
    'The sentence beside CT-E1`s items, held for the next batch ([C] (nk)).',
    'Whether the papers inside the gate take the author`s line.',
    'The Glossary entries and the name of the technique.',
    'The sentences noted for the editions after deposit.',
    'b864`s act root, not made at its close and not ordered by (R475).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked (the host scan) before its stage'),
    ('over the ceiling', 'the defaults of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('a control of (17)(c) FAILED', 'the far end not run, the six NOT RUN WITH THE CAUSE', None),
    ('a count of zeros NOT COMPLETE', 'the six NOT SCORED WITH THE CAUSE', None),
    ('the control of the forecast OUTSIDE', 'the far end run and reported, the six NOT SCORED', None),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
# ### the summaries met in the act, each with the call that followed it (tools/standing/chain.py), set at the close from the chain read
SUMMARIES = (('step zero', ':5479', '21:28:26Z', 'the chain read', True), ('step zero', ':6510', '22:15:53Z', 'the chain read', True))
CHAIN_READS = ('the boundaries met in the act, each with the call that followed it: ' +
               ' ; '.join('%s (%s, %s) %s' % (b, at, part, nxt) for part, b, at, nxt, _ok in SUMMARIES) +
               ' ; THE RULE HELD AT %d OF %d' % (sum(1 for s in SUMMARIES if s[4]), len(SUMMARIES)))


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R475)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b865_close.py scans)' % (ACT, C.utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s' % ACT,
         '### own pass; the identifier scan by the gate`s kinds, the host`s folders by hostmask`s count, the profile`s folder by its long and short names,',
         '### and a profile path in its drive or shell form (b790`s arms, read from tools/b790_close.py unchanged). By place, line and kind alone. The',
         '### hook`s own bank (%s) is among the banks, counted as any other.' % HOOK_BANK, '', '## THE CONTROLS FIRST']
    L += ['  %-150s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED') for w, v in ctl]
    L += ['', '## THE BANKS: bank | bytes | lines | struck | stems | excepted | identifier kinds | host forms | profile name | profile paths']
    L += ['  %-56s %9d %6d | %d | %d | %d | %s | %d | %d | %d' % (r['bank'], r['bytes'], r['lines'], r['struck'], r['stems'], r['excepted'],
                                                                  ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in rows]
    L += ['', '## THE FERRY HITS, BY PLACE (bank :line col, the label; each read by hand)']
    L += ['  %s :%d col %d  %s' % h for h in hits] or ['  NONE']
    L += ['', '## THE BANKS WITH AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME OR A PROFILE PATH: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in nk) or 'NONE')]
    v = '### ### **THE SCANS: BANKS %d ; FERRY HITS %d ; IDENTIFIER KINDS %d BANKS ; HOST FORMS %d ; PROFILE NAME %d ; PROFILE PATHS %d IN %d BANKS ; CONTROLS %d OF %d AS WANTED ; %d s ; %s.**' % (
        len(rows), len(hits), sum(1 for r in rows if r['kinds']), sum(r['host'] for r in rows), sum(r['profile'] for r in rows),
        sum(r['ppath'] for r in rows), sum(1 for r in rows if r['ppath']), sum(1 for _w, x in ctl if x), len(ctl), int(time.time() - t0),
        ('WRITTEN' if mode == 'bank' else 'DRY, NOTHING WRITTEN') if ok else 'A CONTROL NOT AS WANTED, NOTHING WRITTEN')
    L += ['', v]
    text = NL.join(L) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text):
        sys.exit('### THE SCANS BANK WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME OR A PROFILE PATH -- NOTHING PRINTED OR WRITTEN')
    print(text)
    if mode != 'bank' or not ok:
        return 0 if ok else 1
    with open(os.path.join(D, SCANS + '.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    with open(os.path.join(D, SCANS + '.json'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=C.utc(), controls=[dict(what=w, ok=x) for w, x in ctl], rows=rows,
                                hits=[dict(bank=a, line=b, col=c, label=d) for a, b, c, d in hits], verdict=v), indent=1, ensure_ascii=False) + NL)
    print('written data/%s.txt and .json' % SCANS)
    return 0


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


def foot0(name):
    return C.foot(name) if os.path.isfile(os.path.join(D, name)) else 'NOT WRITTEN: data/%s' % name


def reg_verdict():
    # ### the registration gate prints its verdict as a VERDICT line, not a foot (b865 events (37)); read once by its own needle
    p = os.path.join(D, 'b865_reg_gate.txt')
    if not os.path.isfile(p):
        return 'NOT WRITTEN: data/b865_reg_gate.txt'
    v = [l.split(':', 1)[1].strip() for l in io.open(p, encoding='utf-8').read().split('\n') if l.strip().startswith('VERDICT') and ':' in l]
    return ('%s (its VERDICT line)' % v[0]) if len(v) == 1 else 'VERDICT LINES %d, NOT READ' % len(v)


def jl0(name, default):
    p = os.path.join(D, name)
    return json.load(io.open(p, encoding='utf-8')) if os.path.isfile(p) else default


def at_h(h):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(C.ts(OPENING).timestamp() + h * 3600.0))


def one(rx, text, what):
    m = re.findall(rx, text)
    if len(m) != 1:
        sys.exit('### THE NEEDLE OF %s FOUND %d TIMES, NOT ONCE -- NOTHING WRITTEN' % (what, len(m)))
    return m[0]


def feet(name):
    return [l for l in lines_of(name) if l.startswith('### ### **')]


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
    price = jl0('b865_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 5.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    FIELD_BY_H, FAR_BY_H = 2.0, 3.0   # ### (3)(c): the field's end by hour 2, the far end begun by hour 3
    ev = tagged(('b865_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b865_defects.txt',), r'^    \(([a-z]+)\) ')
    ms = tagged(('b865_misses.txt',), r'^    \((\d+)\) ')
    steps = (jl0('b865_steps.json', {}) or {}).get('rows', [])
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz, c1, c2, c3, cl = first('step zero'), first('component 1'), first('component 2'), first('component 3'), first('closing')
    stepzero_end = sz[-1] if sz else OPENING
    begun = cl[0] if cl else now
    rw = ([w for w in W if w['header'] == ROOT_HEADER] or [None])[-1]
    apart = (rw['wait'] or 0.0) if rw else 0.0
    run_h = C.hours(OPENING, now) - apart / 3600.0
    close_h = C.hours(OPENING, begun)
    close_kept = close_h <= CLOSE_BY_H
    hr_ = lambda xs: ('%s (hour %.2f)' % (xs[0][11:], C.hours(OPENING, xs[0]))) if xs else 'NOT YET'
    # ### the second run's bank where it stands (the first, data/b865_tools_dry.txt, kept as its run fell: the close's TypeError, mended forward)
    tools = soft('b865_tools_dry_2.txt', LL.RX_TOOLS) or soft('b865_tools_dry.txt', LL.RX_TOOLS)
    table = soft('b865_table.txt', LL.RX_TABLE)
    seenr = soft('b865_registrations.txt', LL.RX_SEEN)
    zeros = soft('b865_zeros.txt', LL.RX_ZEROS)
    ctl = soft('b865_controls.txt', LL.RX_CONTROLS)
    fe = soft('b865_field.txt', LL.RX_FIELD)
    fa = soft('b865_far.txt', LL.RX_FAR)
    sc = soft('b865_scores_2.txt', LL.RX_SCORE)   # ### the second score bank (b865 defects (h))
    lo = jl0('b865_ledgerlines.json', {})
    hk = C.rd('b865_hook_control.txt') if os.path.isfile(os.path.join(D, 'b865_hook_control.txt')) else ''
    hr = [l for l in lines_of('b865_hook_refusals.txt') if l.strip() and not l.startswith('#')]
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    reg_push = [r for r in steps if r.get('phase') == 'component 1']
    NY = 'NOT YET WRITTEN'
    scored = bool(sc) and all(w in ('HELD', 'REFUTED') for w in sc[:6])
    all_held = bool(sc) and all(w == 'HELD' for w in sc[:6])
    rec_a = ('the navigator reads the scores and the author names what is taken next, on which a ruling follows (recommended where the six are '
             'scored, HELD or REFUTED, (14))')
    rec_b = ('a short act for what this act carries, a run not ended, a count not complete or a tool not set, under its own ruling and the same '
             'registration (recommended where one stands, (14))')
    recommended = rec_a if scored else rec_b
    rans = rw['answer'] if rw else None
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = 'NOT USED: the close begun at %s, hour %.2f, %s hour %.2f' % (begun[11:], close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H)
    c_fail = bool(ctl) and 'FAILED' in ctl
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d,
            'a control of (17)(c) FAILED': ('USED: a control FAILED, the far end not run' if c_fail else 'NOT USED' if ctl else 'NOT YET: ' + NY),
            'a count of zeros NOT COMPLETE': (('USED: NOT COMPLETE' if zeros[2] != 'COMPLETE' else 'NOT USED: COMPLETE at the step %s' % zeros[3]) if zeros else 'NOT YET: ' + NY),
            'the control of the forecast OUTSIDE': (('USED: OUTSIDE' if fe[6] == 'OUTSIDE' else 'NOT USED: AS WANTED') if fe else 'NOT YET: ' + NY)}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay %s): amendment row 1 ; no mirror built at this act' % AMEND_COMMIT),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b865-preroot in the relay, moved forward at each part, and in the papers at the ledger commit ; nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R475)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers in the scratch folder ; the ends tool`s unit files under data/b865_*'),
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
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'USED: each foot read by the needle its writer`s form fixes (tools/b865_ledgerlines.py), each yield printed'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'USED: as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'USED: this page screened for the figures ; no list of zeros and no unit file quoted'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R475)(2)(id)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no repository, branch, tag, release or draft deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s, before component 1`s first write' % stepzero_end[11:]),
        ('(R475)(2)(ic)', 'THE TOOLS', 'USED: the ledger-lines tool and the close carried by the standing carry under this act`s name, set and run dry at step zero (%s) ; the table reader tracked (%s) ; the ends tool written, searched by its syntax tree and run dry first ; each committed before its run, a dry run counted as a run ; '
         'NOT RUN: the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool, the READMEs tool and the levelling route' % (
             ' ; '.join(tools) if tools else NY, table[1] if table else NY)),
        ('(R475)(2)(id)', 'THE PARTS', 'USED: (17)(a), the tool and its controls, the field`s end, the far end and the score, each with its bank committed, its step row and the relay pushed and read back before the next'),
        ('(R475)(2)(ie)', 'THE REPEATS RESTATED ; THE CHAIN READ AND THE RESTATEMENT AFTER EACH SUMMARY', 'USED: restated at step zero and after each summary ; the root`s question put through the composer before this page'),
        ('(R475)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b865_hook_control.txt)' % ('AS WANTED' if 'NOT AS WANTED' not in hk and hk else 'NOT AS WANTED')),
    )
    waits_line = ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                             '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'
    FE = ('births %s ; the room %s on the negative side, %s on the positive ; the median of |t*| %s ; below 1e-2 %s ; below one hundredth of '
          'the median %s ; the control of the forecast %s' % fe) if fe else NY
    FA = ('pairs %s ; births %s ; the room %s on the negative side, %s on the positive ; the median of |u*| %s ; below 1e-3 %s ; below 1e-2 %s ; '
          'below M/1000 %s ; below M/100 %s ; below M/40 %s' % fa) if fa else NY
    SC = ('(i) %s ; (ii) %s ; (iii) %s ; (iv) %s ; (v) %s ; (vi) %s ; THE OUTCOME: %s' % sc) if sc else NY
    ZE = ('zeta_K %s ; L(s, psi) %s, %s at the step %s, halvings %s ; intervals of zeta_K %s, with no zero of L(s, psi) %s ; pairs of L(s, psi) '
          'with no zero of zeta_K %s' % zeros) if zeros else NY
    CT = ('C-1 %s ; C-2 %s ; C-3 %s ; C-4 %s' % ctl) if ctl else NY
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R475)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b865_close.py closing)' % (ACT, now), '',
         '### The ruling (R475), one file: the ruling with its ferry and its texts, 70053 bytes, sha256 7b00c07a (data/b865_ferry.txt ; its texts '
         'data/b865_texts.txt) ; no file beside it ; no part 2.',
         '### The opening row relay %s at %s ; the ceiling %.2f h by (3)(a), to %s, the root`s wait apart ; the field`s end by hour %.2f, %s ; the far '
         'end begun by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING_COMMIT, OPENING, CEIL_H, at_h(CEIL_H)[11:], FIELD_BY_H, at_h(FIELD_BY_H)[11:], FAR_BY_H, at_h(FAR_BY_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; (17)(a) first committed at %s ; component 2 first at %s ; component 3 first at %s ; '
         'the close begun at %s (hour %.2f), %s.' % (stepzero_end[11:], C.hours(OPENING, stepzero_end), hr_(c1), hr_(c2), hr_(c3), begun[11:], close_h,
                                                     'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % waits_line, '',
         '## (1) b864 AT ITS WEIGHT AND THE CORRIGENDUM (data/b865_corrigendum.txt)', '  ' + foot0('b865_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b864 BY (1): its last push capture and the appends to this act`s scan bank, each TAKEN at the opening row (relay %s) ; '
         'nine untracked working files of its tools left untracked and named (data/b865_corrigendum.txt)' % OPENING_COMMIT,
         '  THE CLOSE TOOL AND THE LEDGER-LINES TOOL (data/b865_tools_dry.txt): %s' % (('THE CLOSE TOOL %s ; THE LEDGER-LINES TOOL %s' % tools) if tools else NY),
         '  THE TABLE READER (data/b865_table.txt): %s' % (('TRACKED ; ROWS %s ; %s' % table) if table else NY),
         '  THE SEARCH OF THE ENDS TOOL (data/b865_ends_search.txt, NOT AS WANTED as it fell, ast.walk read as a listing ; mended, data/b865_ends_search_2.txt): ' + foot0('b865_ends_search_2.txt'),
         '  ITS DRY RUN (data/b865_ends_dry.txt): ' + foot0('b865_ends_dry.txt'),
         '  BY (17)(a), THE REGISTRATION (data/b865_registrations.txt): %s ; its gate (data/b865_reg_gate.txt): %s ; the push that carries it: %s' % (
             ('BANKED ; ' + seenr) if seenr else NY, reg_verdict(),
             ('relay %s at %s' % (reg_push[0]['commit'][:8], reg_push[0]['at'])) if reg_push else 'NOT YET'),
         '  BY (17)(c), THE CONTROLS (data/b865_controls.txt): %s' % CT,
         '  BY (17)(d), THE ZEROS BELOW 445 (data/b865_zeros.txt): %s' % ZE,
         '  BY (17)(d), THE FIELD`S END (data/b865_field.txt): %s' % FE,
         '  BY (17)(e), THE FAR END (data/b865_far.txt): %s' % FA,
         '  BY (17)(f), THE SCORE (data/b865_scores_2.txt ; the first, data/b865_scores.txt, kept as it fell, its sentence retyped with code marks): %s' % SC,
         '  WHAT WAS PRINTED THAT THE REGISTRATION DOES NOT SCORE: the rooms below heights 20, 50, 100 and 200 with the slope, and the spacing of the ten least births` parents (data/b865_far.txt), named as unscored',
         '  THIS ACT`S LEDGER LINE ((9)): %s' % (' ; '.join('[%s] ENTERED, OPEN_TRAILS.md :%d' % (r['key'], r['ot_line']) for r in lo.get('rows', [])) or 'NOT ENTERED: ' + foot0('b865_ledgerlines.txt')),
         '  NO LINE OF ERRATA, NO REGISTRY ROW, NO LINE OF FINDINGS: none written at this act',
         '  THE CORRIGENDUM LINES (ni) TO (nl): ENTERED in data/b865_corrigendum.txt, as (1) above',
         '  THE ENTRIES OF [W]: banked at data/b865_author_words.txt before any clause resting on one ; none struck',
         '  THE SUMMARIES MET ((2)(ie)), EACH WITH THE CALL THAT FOLLOWED IT: ' + CHAIN_READS,
         '  WHAT (12) NAMES AS NOT TAKEN UP: below, each by one line',
         '  THE LIST OF (3)(d): data/b865_writes_after_lock.txt, banked at step zero',
         '  THE HOURS RUN, THE WAITS SET APART AND THE HOURS PAUSED: as the head of this page',
         '  THE TOOLS NAMED NOT RUN ((2)(ic)): the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool, the READMEs tool and the levelling route -- NOT RUN',
         '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-52s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED'] + ['  %-44s -> %-52s %s' % d for d in defaults]
    G += ['', '## WHAT (12) NAMES AS NOT TAKEN UP, EACH BY ONE LINE'] + ['  ' + x for x in NOT_TAKEN]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main)']
    for b in backs:
        G.append('  %s: remote main %s ; commits %d ; at or under the remote %d' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes nothing at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the scans: ' + foot0(SCANS + '.txt'), '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b865_events.txt) ; defects %d (data/b865_defects.txt), lettered %s ; the hook`s refusals %d (data/b865_hook_refusals.txt)' % (
              len(ev), len(df), ', '.join(df) or 'NONE', len(hr)),
          '  the misses %d (data/b865_misses.txt), each with the reading taken' % len(ms), '']
    hold = lambda c: 'HOLDS' if c else 'DOES NOT HOLD'
    G += ['## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- %s ; on the second run, the close`s first having fallen on a TypeError (events (10), (11))' % (hold(tools and tools[0] == tools[1] == 'RUN DRY TO ITS END') if tools else 'NOT READ', ('the close tool %s ; the ledger-lines tool %s' % tools) if tools else NY),
          '  (N2) %s -- the table reader %s' % (hold(table[1] == 'EQUAL') if table else 'NOT READ', table[1] if table else NY),
          '  (N3) %s -- the seat`s row %s' % (hold(seenr == 'NOTHING SEEN') if seenr else 'NOT READ', seenr or NY),
          '  (N4) DOES NOT HOLD -- the first reading at the step 0.0125 counted 685 against 684.0000, the evaluator`s NaN at r = 0 read as a sign, and a halving was begun on it ; after the mend the count read COMPLETE at 0.0125 (%s) (events (25), defects (g))' % (('%s at the step %s, halvings %s' % zeros[2:5]) if zeros else NY),
          '  (N5) %s -- %s' % (hold(all(x == 'AS WANTED' for x in ctl)) if ctl else 'NOT READ', CT),
          '  (N6) %s -- after each summary the chain read and the restatement the next two calls: %s' % (hold(all(s[4] for s in SUMMARIES)), CHAIN_READS),
          '  (N7) %s -- the pairs of L(s, psi) with no zero of zeta_K %s, the intervals of the field`s end %s' % (
              hold(zeros[7] == '201' and zeros[6] == '202') if zeros else 'NOT READ', zeros[7] if zeros else NY, zeros[6] if zeros else NY),
          '  (N8) %s -- the control of the forecast %s (the registration`s, standing or falling by block [P])' % (hold(fe[6] == 'AS WANTED') if fe else 'NOT READ', fe[6] if fe else NY),
          '  (N9) %s -- the six: %s (the registration`s)' % (hold(all_held) if sc else 'NOT READ', ', '.join(sc[:6]) if sc else NY),
          '  (N10) %s -- the page at hour %.2f with the waits apart, the ceiling %.2f' % (hold(run_h <= CEIL_H and close_kept), run_h, CEIL_H), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['', '## WHAT THE AUTHOR THEN HAS ((17)(g)), IN PLAIN WORDS ; NOTHING IN A PAPER, A KERNEL OR AT ZENODO IS CHANGED',
          '  1. The two rooms at each end, side by side: at the field`s end %s and %s ; at the far end %s and %s.' % (
              ((fe[1], fe[2]) if fe else (NY, '-')) + ((fa[2], fa[3]) if fa else (NY, '-'))),
          '  2. The births below each bar: at the field`s end %s below 1e-2 and %s below one hundredth of the median ; at the far end %s below 1e-3, %s below 1e-2, %s below M/1000, %s below M/100 and %s below M/40.' % (
              ((fe[4], fe[5]) if fe else (NY, '-')) + ((fa[5], fa[6], fa[7], fa[8], fa[9]) if fa else (NY, '-', '-', '-', '-'))),
          '  3. Whether the forecast held, in the sentence block [P] gives for that outcome: %s' % (sc[6].strip() if sc else NY),
          '  4. What was not scored, with its cause: %s' % ((', '.join('(%s) %s' % (n, w) for n, w in zip(('i', 'ii', 'iii', 'iv', 'v', 'vi'), sc[:6]) if w not in ('HELD', 'REFUTED')) or 'NONE') if sc else NY),
          '', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b865 CLOSED AS A RECORD CLOSE: THE REGISTRATION %s ; THE CONTROLS %s ; THE FIELD`S END %s ; THE FAR END %s ; THE SIX %s ; NO KERNEL WRITTEN ; NO TAG CUT OR MOVED ; NOTHING BUILT ; NOTHING SENT TO ZENODO ; LEDGER LINES %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              'BANKED' if seenr else NY, 'AS WANTED 4 OF 4' if ctl and not c_fail else (CT if ctl else NY), ('BIRTHS ' + fe[0]) if fe else NY,
              ('BIRTHS ' + fa[1]) if fa else NY, ', '.join(sc[:6]) if sc else NY, len(lo.get('rows', [])), run_h, CEIL_H)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN %s' % ((k, h, p),))
    if re.search(r'\d+\.\d{5,}', text) or re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', text):
        sys.exit('### THE PAGE WOULD CARRY A FIGURE OF FIVE OR MORE PLACES OR AN IDENTIFIER`S FORM -- NOTHING WRITTEN')
    print(text)
    if mode != 'write':
        print('DRY, NOTHING WRITTEN ; FEET NOT YET WRITTEN %d OF 8' % sum(1 for x in (tools, table, seenr, zeros, ctl, fe, fa, sc) if not x))
        return 0
    with open(os.path.join(D, CLOSING), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('written data/%s' % CLOSING)
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a in (['scans', 'dry'], ['scans', 'bank']):
        sys.exit(scans(a[1]))
    if a in (['closing', 'dry'], ['closing', 'write']):
        sys.exit(closing(a[1]))
    sys.exit(__doc__)
