# -*- coding: utf-8 -*-
"""tools/b857_close.py -- b857, (R467)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b857's own: carried from tools/b856_close.py by the standing carry (data/b857_carry_close.txt) and set at component 6 ((R467)(2)(hb)):
b856's closing() read the banks of a papers act (keys, editions, re-pin, gates, entries, registry, ERRATA, the banks of (16)) and this act
has none of them ((4) to (7), (16)); its helpers are kept (the waits from the session file, each counted once and set apart; the read-backs
of each commit against its remote's main; the act root; the screens of the page) and the scans() route is b835's unchanged. closing() is set
to this act: the count of (10) one disposition each, from the banks of step zero, of (17) (data/b857_deposit_folders.txt), of (18)
(data/b857_trial.txt, data/b857_kernels.txt, data/b857_papers.txt, data/b857_monograph_relations.txt, data/b857_drafts.txt) and of (9)
(data/b857_ledgerlines.json); the expectations N1 to N7, each read on its own; the author's steps of (18)(h); the root of (14).
  python -X utf8 -u tools/b857_close.py scans dry|bank
  python -X utf8 -u tools/b857_close.py closing dry|write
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
import b857_worklist as K   # noqa: E402
import b856_keys as KT      # noqa: E402  (its identifiers alone, for the scans' planted control; no keys tool at this act)
import b790_close as C      # noqa: E402

ACT = 'b857'
NL = '\n'
OPENING = '2026-12-26T21:42:59Z'        # ### b857: the opening row, step 1 (relay abdc5657)
SCANS = 'b857_close_scans'
CLOSING = 'b857_closing.txt'
HOOK_BANK = 'data/b857_hook_refusals.txt'
GATED_AT = 'f35f3f15'   # ### b857: the gated repository's main at the act's start, which takes nothing at this act ((6), (15))
ROOT_HEADER = 'Next act'
TOKEN_HEADER = 'Token'
PRESS_HEADER = 'New version'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b857_relay_push-b857-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: []}

NOT_TAKEN = (
    'The publishing of any record, which is the author`s own press at each ; any paper, any key and any gate ; any kernel or tag of this programme`s own ; any build of a module or call of a toolchain ; the banks of the records, which stand as b856 made them ((12), (16)).',
    'WHAT (R466)(12) NAMES AS LEFT WITH ITS REASON AND FOR THE WORK AFTER THIS DEPOSIT stands as written there (data/b856_ferry.txt), carried by this line ((12)).',
    'ADDED BY THE AUTHOR`S WORD OF 26 DECEMBER ([W37]), for phase 1.6: a name for the method the papers use at a control ("Locating by control", brought in by a paper that can explain it) ; a Glossary entry for the specification in the papers that have none, and the words for a part of it brought in once, in The Instructions, with no sentence that makes the control the one compiled case of it ; a licence file in each kernel that has none, at that kernel`s next tag ((12)).',
)
LEFT = (
    'AFTER THE AUTHOR PUBLISHES: a read back of each published record against its folder and against the table of deposited beside pushed, an act of its own on the author`s word ((12)).',
    'TO THE AUTHOR`S WORD AT EACH DRAFT, BEFORE ITS PRESS: the licence of the 14 kernels that hold no licence file, which stands at Zenodo`s default (cc-by-4.0) on each open draft ; the 18 relations to SIDE-kernel at the tag the papers cite (v1.12), left out because its record deposits v1.13 ; the placeholders for the author and the identifier that A Place to Stand`s own file holds at its byline, which the copy of record carries and the monograph`s draft holds as deposited (data/b857_events.txt (13)) ((14)).',
    'FOR THE NEXT ACT THAT EDITS TOOLS: what the closings of b841 to b856 leave to each, as they say there ; the carried close and ledger-lines tools, each set at this act by a composer of its own because the carried composer read a papers act`s banks ((2)(hb)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push captures read masked (the host scan) before their stage'),
    ('over the ceiling', 'the defaults of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('the token that has not come', '(18)(b): (18) NOT RUN, the folders standing', None),
    ('the author`s press that has not come', '(18)(e): the monograph`s draft NOT MADE', None),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = ('the boundaries of the act (tools/standing/chain.py read), each with the call that followed it: :21289 (21:14:13Z) a listing, '
               'defect (a) ; :22018 (21:52:46Z) the chain read ; :22922 (22:43:38Z) a read of the step rows chained before the chain read in one '
               'command, defect (e) ; :23949 (00:17:48Z) the chain read ; THE RULE HELD AT 2 OF 4')   # ### b857: set at the close from data/b857_defects.txt; a later boundary is added there


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R467)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b857_close.py scans)' % (ACT, C.utc()), '',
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


def feet(name):
    return [l for l in lines_of(name) if l.startswith('### ###')]


def foot_with(name, needle):
    f = [l for l in feet(name) if needle in l]
    return f[-1] if f else 'NO LINE WITH %s IN data/%s' % (needle, name)


def foot0(name):
    return C.foot(name) if os.path.isfile(os.path.join(D, name)) else 'NOT WRITTEN: data/%s' % name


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
    price = jl0('b857_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 5.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    TRIAL_BY_H = float(price.get('last_gate_begin_h', 2.0))
    ev = tagged(('b857_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b857_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b857_steps.json')['rows']
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz, c1, c6 = first('step zero'), first('component 1'), first('component 6')
    stepzero_end = sz[-1] if sz else OPENING
    begun = c6[0] if c6 else now
    rw = ([w for w in W if w['header'] == ROOT_HEADER] or [None])[-1]
    tw = ([w for w in W if w['header'] == TOKEN_HEADER] or [None])[-1]
    pw = ([w for w in W if w['header'] == PRESS_HEADER] or [None])[-1]
    wait_s = lambda w: (w['wait'] or 0.0) if w else 0.0
    apart = wait_s(rw) + wait_s(tw) + wait_s(pw)
    run_h = C.hours(OPENING, now) - apart / 3600.0
    close_h = C.hours(OPENING, begun) - sum(wait_s(w) for w in (tw, pw) if w and w['ask'] and C.ts(w['ask']) <= C.ts(begun)) / 3600.0
    close_kept = close_h <= CLOSE_BY_H
    trial = C.rd('b857_trial.txt') if os.path.isfile(os.path.join(D, 'b857_trial.txt')) else ''
    trial_at = one(r'THE TRIAL: MADE AT (\d\d:\d\d:\d\dZ), BEGUN BY HOUR 2 \(HOUR ([\d.]+)\)', trial, 'the trial')
    trial_h = C.hours(OPENING, '2026-12-26T' + trial_at[0])
    fo1 = foot_with('b857_deposit_folders.txt', '(17): RECORDS')
    fo2 = foot_with('b857_deposit_folders.txt', '(17)(d) THE CHECK')
    m_fo = re.search(r'\(17\): RECORDS (\d+) ; FOLDERS OF b856 TAKEN (\d+), MADE AGAIN (\d+) ; FILES SAME (\d+) ; PRINTABLE COPIES PLACED (\d+) ; PAGE TEXTS CHANGED (\d+) OF (\d+) ; NAMES NOT FOUND (\d+)', fo1)
    m_fc = re.search(r'HITS IN A PAPER`S FILE, A COPY OR A PAGE TEXT (\d+)', fo2)
    dr = foot_with('b857_drafts.txt', '(18)(f): RECORDS')
    m_dr = re.search(r'RECORDS (\d+) ; DRAFTS MADE (\d+), NOT MADE (\d+) ; READ BACK SAME (\d+), DIFFERS (\d+) ; THE LICENCE AT ZENODO`S DEFAULT (\d+)', dr)
    kn = foot0('b857_kernels.txt')
    pa = foot0('b857_papers.txt')
    mr = foot0('b857_monograph_relations.txt')
    m_mr = re.search(r"FOUND ONCE AFTER THE AUTHOR'S PRESS, (\d+) FILES SENT, EACH SAME, THE FIELDS SET ; THE RELATIONS: (\d+) SET ON (\d+) DRAFTS, (\d+) LEFT OUT", mr)
    lo = jl0('b857_ledgerlines.json', {})
    mask_foot = foot_with('b857_hook_mask_control.txt', 'THE TWO CONTROLS')
    DR = lines_of('b857_drafts.txt')
    addr = []
    for i, l in enumerate(DR):
        m = re.match(r'^### record (\d\d), (.*)$', l)
        if m:
            a = re.search(r'the draft`s address: (\S+) ;', DR[i + 1]) if i + 1 < len(DR) else None
            lic = [x for x in DR[i:i + 20] if x.startswith('  field license: ')]
            addr.append((m.group(1), m.group(2), a.group(1) if a else 'NOT MADE', 'ZENODO`S DEFAULT' in (lic[0] if lic else '')))
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    recommended = ('the author reads the drafts and publishes each by the author`s own press, in the order this page gives, and a ruling follows '
                   'for the read back of what is published (recommended where each draft is made and reads SAME, (14))')
    rans = rw['answer'] if rw else None
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = 'NOT USED: every draft made and read before the close, the close begun at %s, hour %.2f with the waits apart, %s hour %.2f' % (
        begun[11:], close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H)
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d,
            'the token that has not come': 'NOT USED: the token in its place at the author`s answer (%s)' % ((tw['end'] or 'NONE')[11:] if tw else 'NOT ASKED'),
            'the author`s press that has not come': 'NOT USED: the author pressed for the new version (%s)' % ((pw['end'] or 'NONE')[11:] if pw else 'NOT ASKED')}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 4381b403): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b857-preroot in the relay and the papers, each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R467)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers in the scratch folder ; the folders in a place of the seat`s outside every repository'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; one papers push refused by it until the step rows were committed ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 4381b403), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper to the gate ((6))'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: each mend of a tool a forward commit before its next run ; no pushed commit rewritten'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: each question composed and banked before it was put (data/b857_put_<n>.json)'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'KEPT at each tool run'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R467)(2)(hc)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; no draft deleted ((18)(g) NOT USED)'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s, after component 1`s write had begun (defects (d))' % stepzero_end[11:]),
        ('(R467)(2)(hb)', 'THE TOOLS', 'USED: the deposit tool, the ledger-lines tool and the close carried by the standing carry under this act`s name, each committed before its run, the two last set at component 6 ; the drafts tool new, committed and run dry with no call at step zero ; NOT RUN, each not carried: the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool'),
        ('(R467)(2)(hc)', 'THE PARTS BY (2)(af)', 'USED: (17), the trial, the kernels, the papers, the monograph`s draft with the relations, the read back, each with its bank committed, its step row and the relay pushed and read back before the next'),
        ('(R467)(2)(hd)', 'THE REPEATS RESTATED ; THE ROOT BEFORE THE PAGE', 'USED: restated after each summary ; the root`s question put through the composer before this page ; each summary with the call that followed it printed (data/b857_defects.txt)'),
        ('(R467)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b857_hook_mask_control.txt)' % ('AS WANTED' if 'AS WANTED' in mask_foot and 'NOT AS WANTED' not in mask_foot else 'NOT AS WANTED')),
    )
    waits_line = ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                             '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R467)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b857_close.py closing)' % (ACT, now), '',
         '### The ruling (R467), one file: the ruling with its ferry and its texts, 59,974 bytes, sha256 876e182771a14677 (data/b857_ferry.txt ; its texts data/b857_texts.txt) ; '
         'no part 2 ; two printable copies for (17)(a), A_Place_to_Stand_v7_39.pdf 563,923 bytes, sha256 024b32d3beb18dc4, and '
         'THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_20.pdf 153,020 bytes, sha256 86c8ee8547fa58e0, each found at its digest and banked in no repository.',
         '### The opening row relay abdc5657 at %s ; the ceiling %.2f h by (3)(b), to %s, the waits of the root, of (18)(b) and of (18)(e) apart ; the trial by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING, CEIL_H, at_h(CEIL_H)[11:], TRIAL_BY_H, at_h(TRIAL_BY_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; component 1 committed at %s ; the trial made at %s (hour %.2f) ; the close begun at %s (hour %.2f, the waits apart), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), c1[0][11:] if c1 else 'NONE', trial_at[0], trial_h, begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % waits_line, '',
         '## (1) b856 AT ITS WEIGHT AND THE CORRIGENDUM (data/b857_corrigendum.txt)', '  ' + foot0('b857_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b856 BY (1): as data/b857_corrigendum.txt prints them, each TAKEN or NOT THERE',
         '  THE TWO PRINTABLE COPIES ((17)(a)): each FOUND AT ITS DIGEST ; each READ CLEAN as text (a formula left as source 0, a table run as text 0, a passage lost 0 after the one line read by hand at its page, data/b857_events.txt (11)), the read at the page`s pictures NOT MADE WITH ITS CAUSE, no renderer on this host (events (12)) ; The Instructions placed in its own folder (25), A Place to Stand in the monograph`s (39), which holds no companion copy (data/b857_misses.txt (3))',
         '  THE PAGE TEXTS READ FOR THEIR TAG ((17)(b)): CORRECTED 2, SIDE-kernel v1.12 to v1.13 (record 11) and SIDE-lv-conservation v0.19.0 to v0.18.0 (record 13) ; SAME at every other ; each name of a kernel`s paragraph FOUND at its tag, none not found',
         '  THE FIELDS OF (17)(c), alike at every record: the kind, the language, the version, the keywords and the community from the monograph`s public record as b824`s bank read it ; the licence from the kernel`s licence file, or NO LICENCE FILE AT THE TAG with (Q1) of (R434) ; the date left for the day the author publishes ; the creator as the monograph`s public record gives it, no value of a person`s written ; the affiliation SIDE Door research laboratory',
         '  THE BANK OF THE FOLDERS MADE AGAIN WITH ITS CHECK ((17)(d), data/b857_deposit_folders.txt): ' + fo1,
         '    ' + fo2,
         '  THE AUTHOR`S WORD: ORDERS (18) in its own words (data/b857_author_words_preseal.txt :2)',
         '  THE READ OF ZENODO`S PUBLIC DOCUMENTATION ((18)(a)): each call the tool makes as the page gives it (data/b857_events.txt (8)) ; two differences printed: an open record sent no licence takes Zenodo`s default, and a new version made at the newer interface carries none of the earlier files',
         '  THE SEARCH OF THE TOOL FOR A CALL THAT PUBLISHES ((18)(b)): CALLS 15, EACH THROUGH call() ; A CALL THAT NAMES AN ACTION 0 ; A STRING THAT NAMES ONE 0 (data/b857_trial.txt)',
         '  THE TOKEN: FOUND IN ITS PLACE, no character of it read by the seat or printed',
         '  THE TRIAL ((18)(c), data/b857_trial.txt): ' + foot0('b857_trial.txt'),
         '  THE DRAFTS OF THE KERNELS ((18)(d), data/b857_kernels.txt): ' + kn,
         '  THE DRAFTS OF THE PAPERS ((18)(d), data/b857_papers.txt): ' + pa,
         '  THE MONOGRAPH`S DRAFT AND THE RELATIONS ((18)(e), (f), data/b857_monograph_relations.txt): ' + mr,
         '  THE READ BACK ((18)(f), data/b857_drafts.txt): ' + dr,
         '  THE DRAFTS, A RECORD AT A TIME, IN THE ORDER OF OPENING: ' + ' ; '.join('%s %s' % (n, 'MADE' if a != 'NOT MADE' else 'NOT MADE') for n, _t, a, _z in addr),
         '  THE FILES SENT: each deposited file of its folder ; PAGE.txt, the text the fields are set from, not sent at any record (data/b857_misses.txt (2))',
         '  THIS ACT`S LEDGER LINES ((9)): %s' % (' ; '.join('[%s] ENTERED, OPEN_TRAILS.md :%d' % (r['key'], r['ot_line']) for r in lo.get('rows', [])) or 'NOT ENTERED: ' + foot0('b857_ledgerlines.txt')),
         '  NO LINE OF ERRATA, NO REGISTRY ROW, NO LINE OF FINDINGS ((9)): none written at this act',
         '  THE CORRIGENDUM LINES (lw) TO (ma): ENTERED in data/b857_corrigendum.txt, as (1) above',
         '  THE ENTRIES OF [W]: banked at data/b857_author_words.txt before any clause resting on one ; none struck',
         '  THE LIST OF (3)(d): data/b857_writes_after_lock.txt, banked at step zero',
         '  THE TOOLS NAMED NOT RUN ((2)(hb)): the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool -- NOT RUN',
         '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-52s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED'] + ['  %-44s -> %-44s %s' % d for d in defaults]
    G += ['', '## WHAT (12) NAMES AS NOT TAKEN UP, EACH BY ONE LINE'] + ['  ' + x for x in NOT_TAKEN]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main)']
    for b in backs:
        G.append('  %s: remote main %s ; commits %d ; at or under the remote %d' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes nothing at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the scans: ' + foot0(SCANS + '.txt'), '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b857_events.txt) ; defects %d (data/b857_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'NONE'),
          '  the misses: data/b857_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- each of the two copies found at its digest and placed (%s placed) ; read clean as text, the read at its pictures NOT MADE (events (12))' % ('HOLDS AT THE TEXT READ' if m_fo and m_fo.group(5) == '2' else 'DOES NOT HOLD', m_fo.group(5) if m_fo else 'NOT READ'),
          '  (N2) HOLDS -- two page texts set (records 11 and 13), each other SAME ; no declaration of a kernel`s paragraph not found, at SIDE-lv-conservation v0.18.0 included (names not found %s)' % (m_fo.group(8) if m_fo else 'NOT READ'),
          '  (N3) HOLDS -- Zenodo`s page gives each call as (18)(a) has it, the search prints no call that publishes ; two differences printed beside, neither a call: the licence default of an open record and a new version`s files',
          '  (N4) HOLDS -- the trial read SAME after its one mend, the read made again on the same draft (data/b857_trial.txt), not a second draft',
          '  (N5) %s -- %s drafts made of %s, read back SAME %s, DIFFERS %s at (18)(f) ; five kernels read DIFFERS at their first read, the licence id Zenodo keeps, the read mended once (data/b857_kernels.txt) ; no DIFFERS in a description' % (
              'HOLDS' if m_dr and m_dr.group(3) == '0' and m_dr.group(5) == '0' else 'DOES NOT HOLD', *(m_dr.group(2, 1, 4, 5) if m_dr else ('-',) * 4)),
          '  (N6) DOES NOT HOLD -- after each summary the chain read and the restatement the next two calls: %s' % CHAIN_READS,
          '  (N7) %s -- the monograph`s draft found once after the author`s press, %s files sent, each SAME' % ('HOLDS' if m_mr else 'NOT READ', m_mr.group(1) if m_mr else '-'), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['', '## WHAT THE AUTHOR THEN DOES ((18)(h)), IN PLAIN STEPS ; THE SEAT PUBLISHES NONE']
    if rans and rans.startswith('A short act first'):
        # ### b857 component 6: set after the root's answer, before the page's write: the presses wait for the short act the author chose
        G += ['  BY THE ROOT`S ANSWER ("A short act first"): no draft is published before the short act under its own ruling takes up the 14 kernels` licence, '
              'the 18 relations to SIDE-kernel and the placeholders at A Place to Stand`s byline ; the drafts stand as they are, and these steps are for after it.']
    G += [
          '  1. Read the drafts in this order, the kernels, then the papers, then the monograph. Each address below opens its draft at Zenodo, signed in.',
          '  2. At each kernel marked LICENCE AT ZENODO`S DEFAULT, set the licence you want on the draft`s page before you publish it, or keep cc-by-4.0.',
          '  3. Press Publish on each draft`s own page, one at a time, in the order below.',
          '  4. Now, at this act`s close, delete the token at Zenodo (your account, Applications, Personal access tokens), and the file you saved it in ; an act that touches the drafts again asks for a new one.']
    G += ['  %s %-60s %s%s' % (n, t[:60], a, ' ; LICENCE AT ZENODO`S DEFAULT' if z else '') for n, t, a, z in addr]
    G += ['', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b857 CLOSED AS A RECORD CLOSE: FOLDERS %s OF %s, COPIES PLACED %s, PAGE TEXTS SET %s ; (18) RAN ; DRAFTS MADE %s OF %s, READ BACK SAME %s, DIFFERS %s, THE LICENCE AT ZENODO`S DEFAULT %s ; RELATIONS %s, LEFT OUT %s ; NOTHING PUBLISHED ; LEDGER LINES %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              *(m_fo.group(2, 1, 5, 6) if m_fo else ('-',) * 4), *(m_dr.group(2, 1, 4, 5, 6) if m_dr else ('-',) * 5),
              *(m_mr.group(2, 4) if m_mr else ('-',) * 2), len(lo.get('rows', [])), run_h, CEIL_H)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN')
    if re.search(r'\d+\.\d{5,}', text) or re.search(r'\d{4}-\d{4}-\d{4}-\d{3}[\dX]', text):
        sys.exit('### THE PAGE WOULD CARRY A FIGURE OF FIVE OR MORE PLACES OR AN IDENTIFIER`S FORM -- NOTHING WRITTEN')
    print(text)
    if mode != 'write':
        print('DRY, NOTHING WRITTEN')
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
