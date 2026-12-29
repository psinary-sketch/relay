# -*- coding: utf-8 -*-
"""tools/b863_close.py -- b863, (R473)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b863's own: carried from tools/b862_close.py by the standing carry (data/b863_carry_close.txt) and set at component 3 ((R473)(2)(hw)):
b862's closing() read the banks of eighteen kernels; closing() is set to this act's (17): its helpers are kept (the waits from the session
file, each counted once and set apart; the read-backs of each commit against its remote's main; the act root; the screens of the page)
and the scans() route is b835's unchanged. closing() is set to this act: the count of (10) one disposition each, from the banks of step
zero, of (17)(a) to (d) for SIDE-cosmo (data/b863_stands, _names, _commits_1, _readback, _readmes, _workflows), of (17)(e)
(data/b863_level.txt and .json), of (17)(f) (data/act_roots.txt's line for b862) and of (9) (data/b863_ledgerlines.json); each clone on
its own line; the expectations N1 to N7, each read on its own; what the author then has by (17)(g); the root of (14).
  python -X utf8 -u tools/b863_close.py scans dry|bank
  python -X utf8 -u tools/b863_close.py closing dry|write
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
import b863_worklist as K   # noqa: E402
import b855_keys as KT      # noqa: E402  (its identifiers alone, for the scans' planted control; no keys tool at this act)
import b790_close as C      # noqa: E402

ACT = 'b863'
NL = '\n'
OPENING = '2026-12-29T05:48:39Z'        # ### b863: the opening row, step 1 (relay 93cc0d32)
SCANS = 'b863_close_scans'
CLOSING = 'b863_closing.txt'
HOOK_BANK = 'data/b863_hook_refusals.txt'
GATED_AT = 'f35f3f15'   # ### b863: the gated repository's main at the act's start, which takes nothing at this act ((6), (15))
ROOT_HEADER = 'Next act'
D_HEADER = 'No second question'   # ### b863: no question but the root's at this act
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b863_relay_push-b863-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: [], D_HEADER: []}

NOT_TAKEN = (
    'Any Lean file: not taken up ; no Lean file, lakefile, manifest, toolchain file or workflow file is in a commit of this act ((12), (15)).',
    'A build, a run from source or a print of axioms: not taken up ; nothing built, no toolchain called, no dispatch sent ((12), (15)).',
    'A record or a version at Zenodo for a tag this act or b862 cut: not taken up ; it is the author`s to order ; no call went to Zenodo ((12), (15)).',
    'The About line of a repository: not taken up ((12)).',
    'The rows of the papers: not taken up ; each stands at its cited tag ((12)).',
    'The seventeen kernels b862 placed: not taken up ; each took no commit and no tag here, its clone`s main alone moved forward ((12), (17)(e)).',
    'AGENTS.md: not taken up ; it stands as it stands, read as a file of notes by its name, no line of it read or printed ((12), (17)(a)).',
    'A topic, a release or a setting of a repository: not taken up ; no visibility or setting changed ((12), (15)).',
    'A clone printed NOT LEVELLED: none ; each of the eighteen moved forward ((12)).',
)
LEFT = (
    'WHAT (R472)(12) AND THE RULINGS IT NAMES LEAVE stands as written there (data/b862_ferry.txt), one line a matter below ((12)).',
    'The READMEs and the licence files at the kernels` next tags: taken by b862 for 17 of 18 and by this act for SIDE-cosmo ; none carried.',
    'A record or a version at Zenodo for each new tag (b862`s seventeen and v0.3.2): the author`s to order.',
    'Whether the papers inside the gate take the author`s line.',
    'The Glossary entries and the name of the technique.',
    'The sentences noted for the editions after deposit.',
    'ORCID and the Project`s instructions, which the author sets by hand from the file the navigator gave on 27 December.',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked (the host scan) before its stage'),
    ('over the ceiling', 'the defaults of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('a kernel not public, ahead, its tag taken, a name not found, a push refused', '(17)(a) to (c): printed NOT PLACED and carried', None),
    ('a clone not moved forward by a fast-forward', '(17)(e), (f): printed NOT LEVELLED and carried, the root with it', None),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = ('the boundaries met in the act (tools/standing/chain.py), each with the call that followed it: :37742 (05:46:05Z, step zero) '
               'the worklist`s write, the chain read after the opening and amendment rows, defects (a) ; :38495 (06:35:57Z, component 2) the stage '
               'of the levelling bank, the chain read after component 2, the ledger line and the papers` push, at about 07:03Z, defects (f) ; THE RULE HELD AT 0 OF 2')
PART_SUMMARIES = ('step zero: :37742, the chain read not first ; component 1: no summary met ; component 2: :38495, the chain read not first ; '
                  'component 3: no summary met')
CR_N6 = 'DOES NOT HOLD'


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R473)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b863_close.py scans)' % (ACT, C.utc()), '',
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
    price = jl0('b863_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 2.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    A_PRICED_H = float(price.get('a_priced_at_h', 0.88))
    E_BY_H = 1.0   # ### (3): (17)(e) begun by hour 1
    ev = tagged(('b863_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b863_defects.txt',), r'^    \(([a-z]+)\) ')
    ms = tagged(('b863_misses.txt',), r'^    \((\d+)\) ')
    steps = C.jl('b863_steps.json')['rows']
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz, c1, cl = first('step zero'), first('component 1'), first('closing')
    stepzero_end = sz[-1] if sz else OPENING
    begun = cl[0] if cl else now
    rw = ([w for w in W if w['header'] == ROOT_HEADER] or [None])[-1]
    wait_s = lambda w: (w['wait'] or 0.0) if w else 0.0
    apart = wait_s(rw)
    run_h = C.hours(OPENING, now) - apart / 3600.0
    close_h = C.hours(OPENING, begun)
    close_kept = close_h <= CLOSE_BY_H
    A_AT = c1[0] if c1 else now
    a_h = C.hours(OPENING, A_AT)
    LVT = C.rd('b863_level.txt')
    E_AT = one(r'tools/b863_level\.py run, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', LVT, 'the levelling run`s time, (e)')
    e_h = C.hours(OPENING, E_AT)
    st = one(r'WHAT STANDS: PUBLIC (\d+) OF (\d+) ; THE TAG TO BE CUT FREE (\d+) OF (\d+) ; AT THE WRITTEN TAG (\d+), AHEAD (\d+) ; NOT PLACED, HEAD AHEAD (\d+) ; STANDING FOR \(17\)\(c\) (\d+)\.',
             C.rd('b863_stands.txt'), 'what stands, (a)')
    nm = one(r'THE NAMES: CITES (\d+) ; AT ITS LINE (\d+) ; AT ANOTHER LINE (\d+) ; NOT FOUND (\d+) ;', C.rd('b863_names.txt'), 'the names, (b)')
    rb = one(r'THE READ BACK: KERNELS PLACED (\d+) ; README SAME (\d+) OF (\d+) ; LICENSE ANSWERS (\d+) OF (\d+) ; THE NEW TAG LISTED AT ITS COMMIT (\d+) OF (\d+) ; THE WRITTEN TAG UNMOVED (\d+) OF (\d+)\.',
             C.rd('b863_readback.txt'), 'the read back, (d)')
    jn = one(r'THE OPENINGS AND THE LICENCE FILES: PLACED (\d+) OF (\d+) ; NOT PLACED (\d+)\.', C.rd('b863_readmes.txt'), 'the whole, (d)')
    p1 = one(r'PART 1: PLACED (\d+) OF (\d+) ; NOT PLACED (\d+)', C.rd('b863_commits_1.txt'), 'part 1, (c)')
    lv = one(r'THE CLONES: LEVEL ALREADY (\d+) ; MOVED FORWARD (\d+) \(BY ONE COMMIT (\d+)\) ; NOT LEVELLED (\d+) ; THE FAST-FORWARD CALLS SENT (\d+)\.', LVT, 'the clones, (e)')
    wf = one(r'THE WORKFLOWS BEGUN AT THE PUSH: (\d+) \(([^)]*)\) ; A RELEASE WORKFLOW BEGUN (\d+) ;', C.rd('b863_workflows.txt'), 'the workflows, (d)')
    r862 = [l for l in lines_of('act_roots.txt') if l.startswith('b862 ')]
    root862 = r862[-1].split() if len(r862) == 1 else None
    scan = one(r'\(the scan of the opening: ([^)]*)\)', C.rd('b863_commits_1.txt'), 'the scan of the opening, (c)')
    S = (jl0('b863_stands.json', {}).get('rows') or [{}])[0]
    NMC = (jl0('b863_names.json', {}).get('rows') or [{}])[0].get('cites', [])
    CM = (jl0('b863_commits_1.json', {}).get('rows') or [{}])[0]
    LVR = jl0('b863_level.json', {}).get('rows', [])
    lo = jl0('b863_ledgerlines.json', {})
    hk = C.rd('b863_hook_control.txt') if os.path.isfile(os.path.join(D, 'b863_hook_control.txt')) else ''
    hr = [l for l in lines_of('b863_hook_refusals.txt') if l.strip() and not l.startswith('#')]
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    placed = int(jn[0])
    b862_head = json.load(io.open(os.path.join(D, 'b862_stands.json'), encoding='utf-8'))
    b862_cosmo = [r for r in b862_head.get('rows', []) if r.get('repo') == 'SIDE-cosmo']
    as_read = bool(b862_cosmo) and b862_cosmo[0].get('head') == S.get('head')
    not_level = [r for r in LVR if not r.get('state', '').startswith(('LEVEL ALREADY', 'MOVED FORWARD'))]
    by_one_17 = sum(1 for r in LVR if r.get('repo') != 'SIDE-cosmo' and r.get('state') == 'MOVED FORWARD BY 1 COMMIT(S)')
    all_good = placed == 1 and int(rb[1]) == int(rb[2]) == 1 and not not_level and root862 is not None
    rec_a = ('the author reads two READMEs as they stand and names what is taken next, on which a ruling follows '
             '(recommended where SIDE-cosmo is placed, each clone is level and the root b862 carries is made, (14))')
    rec_b = ('a short act for what this act carries, the kernel not placed, a clone not levelled or the root not made, under its own ruling '
             '(recommended where one stands, (14))')
    recommended = rec_a if all_good else rec_b
    rans = rw['answer'] if rw else None
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = 'NOT USED: the close begun at %s, hour %.2f, %s hour %.2f' % (begun[11:], close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H)
    np_d = 'NOT USED: SIDE-cosmo public, its head as b862 read it, ahead by AGENTS.md and README.md alone, v0.3.2 free, its name found, no push refused' if placed == 1 else 'USED: SIDE-cosmo printed NOT PLACED and carried'
    nl_d = 'NOT USED: each of the eighteen clones moved forward by a fast-forward' if not not_level else 'USED: %s printed NOT LEVELLED and carried' % ', '.join(r['repo'] for r in not_level)
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d,
            'a kernel not public, ahead, its tag taken, a name not found, a push refused': np_d,
            'a clone not moved forward by a fast-forward': nl_d}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 1a683832): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b863-preroot in the relay, made at step zero and moved forward at each part, and in the papers, made at the ledger commit ; nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R473)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers in the scratch folder ; the kernels` objects in each clone`s own store, no working tree touched by the levelling but the fast-forward of a checked-out main'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'NOT USED: a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 1a683832), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'USED: as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper to the gate'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the levelling route mended by a forward commit before its run (relay ff41549b ; defects (d)) ; no pushed commit rewritten in any repository'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question composed and banked before it was put'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'USED: at each tool run, each needle`s yield printed'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'USED: as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'USED: this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R473)(2)(hx)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no repository, branch, tag, release or draft deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s and pushed at 06:30:41Z (relay a4aff897), before component 1`s first write' % stepzero_end[11:]),
        ('(R473)(2)(hw)', 'THE TOOLS', 'USED: the ledger-lines tool, the close and the READMEs tool carried by the standing carry under this act`s name, the READMEs tool set by its two changes printed old and new (data/b863_readmes_set.txt) ; the levelling route written, searched by its syntax tree and run dry first ; each committed before its run, a dry run counted as a run ; '
         'NOT RUN: the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool'),
        ('(R473)(2)(hx)', 'THE PARTS', 'USED: SIDE-cosmo (17)(a) to (d), then the clones (17)(e), then the root (17)(f), each with its bank committed, its step row and the relay pushed and read back before the next ; the summaries met by part: %s' % PART_SUMMARIES),
        ('(R473)(2)(hy)', 'THE REPEATS RESTATED ; THE CHAIN READ AND THE RESTATEMENT AFTER EACH SUMMARY', 'USED: restated at step zero and after each summary, late at both (defects (a), (f)) ; the root`s question put through the composer before this page'),
        ('(R473)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b863_hook_control.txt)' % ('AS WANTED' if 'NOT AS WANTED' not in hk and hk else 'NOT AS WANTED')),
    )
    waits_line = ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                             '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R473)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b863_close.py closing)' % (ACT, now), '',
         '### The ruling (R473), one file: the ruling with its ferry and its texts, 57371 bytes, sha256 70746a55 (data/b863_ferry.txt ; its texts data/b863_texts.txt) ; '
         'no file beside it ; SIDE-cosmo`s opening its block of b862`s openings file (data/b862_openings.md, 30007 bytes, sha256 8e1b9b52) ; no part 2.',
         '### The opening row relay 93cc0d32 at %s ; the ceiling %.2f h by (3)(a), to %s, the waits apart ; (17)(a) priced at hour %.2f ; (17)(e) begun by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING, CEIL_H, at_h(CEIL_H)[11:], A_PRICED_H, E_BY_H, at_h(E_BY_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; (17)(a) first committed at %s (hour %.2f) ; (17)(e) begun at %s (hour %.2f), %s ; the close begun at %s (hour %.2f), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), A_AT[11:], a_h, E_AT[11:], e_h, 'KEPT' if e_h <= E_BY_H else 'PASSED',
             begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % waits_line, '',
         '## (1) b862 AT ITS WEIGHT AND THE CORRIGENDUM (data/b863_corrigendum.txt)', '  ' + foot0('b863_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b862 BY (1): its last push capture, its hook refusals and the appends to its scan bank, each TAKEN at the opening row (relay 93cc0d32) ; its root`s parts bank TAKEN at relay ea5627ce and its root banks, untracked, rewritten by its root route at (17)(f)',
         '  THE SEARCH OF THE READMEs TOOL ((2)(hw)) (data/b863_readmes_search.txt): ' + foot0('b863_readmes_search.txt'),
         '  ITS DRY RUN (data/b863_readmes_dry.txt): ' + foot0('b863_readmes_dry.txt'),
         '  THE SEARCH OF THE LEVELLING ROUTE, before its mend (data/b863_level_search.txt): ' + foot0('b863_level_search.txt'),
         '    after its mend (data/b863_level_search_2.txt): ' + foot0('b863_level_search_2.txt'),
         '  ITS DRY RUN (data/b863_level_dry.txt): ' + foot0('b863_level_dry.txt') + ' (its count of fast-forward calls read the merge-base reads among them: defects (d), mended before the run)',
         '  SIDE-cosmo BY (17)(a) (data/b863_stands.txt): %s ; its head %s, %s ; ahead of v0.3.1 by %s commits, the paths that differ %s ; v0.3.1 at %s beside data/b860_deposited.txt %s ; v0.3.2 %s' % (
             S.get('public_listing'), S.get('head', '')[:8], 'AS b862 READ IT' if as_read else 'MOVED', S.get('ahead_commits'), S.get('paths_differ'),
             S.get('deposited'), S.get('written_vs_deposited'), 'FREE' if S.get('new_free_remote') and S.get('new_free_local') else 'TAKEN'),
         '  BY (17)(b) (data/b863_names.txt): cites %s ; at its line %s ; at another line %s ; not found %s ; %s' % (nm + ('; '.join('%s %s :%s %s' % (c.get('name'), c.get('file'), c.get('line'), c.get('state')) for c in NMC),)),
         '  BY (17)(c) (data/b863_commits_1.txt): part 1 placed %s of %s, not placed %s ; the commit %s, its paths %s, the licence file %s, the tag %s CUT at it and pushed, v0.3.1 %s' % (
             p1[0], p1[1], p1[2], (CM.get('commit') or '')[:8], '+'.join(CM.get('paths', [])), CM.get('licence'), CM.get('tag'), 'UNMOVED' if CM.get('written_unmoved') else 'MOVED'),
         '  BY (17)(d) (data/b863_readback.txt): README %s at v0.3.2 as a visitor reads it ; the licence file NOT READ BACK (it stood outside the commit, the read back reading a licence file only where the commit holds one: LICENSE answers %s of %s) ; the new tag listed at its commit %s of %s ; the written tag unmoved %s of %s' % (
             'SAME' if rb[1] == rb[2] == '1' else 'DIFFERS', rb[3], rb[4], rb[5], rb[6], rb[7], rb[8]),
         '  THE WORKFLOWS THE PUSH BEGAN, BY NAME ALONE (data/b863_workflows.txt): %s run(s) of %s, at the push of the branch and of the tag ; a release workflow begun %s ; neither awaited nor acted on' % wf,
         '  THE SCAN OF THE OPENING ((17)(c)): %s' % scan,
         '  BY (17)(e), EACH OF THE EIGHTEEN CLONES (data/b863_level.txt):']
    for r in LVR:
        G.append('    %-28s %-30s main %s -> %s by %s' % (r['repo'], r.get('state'), r.get('main', '')[:8], r.get('after', '')[:8], (r.get('route') or '').split(' (')[0]))
    G += ['    level already %s ; moved forward %s, by one commit %s ; not levelled %s ; the fast-forward calls sent %s' % lv,
          '  BY (17)(f), THE ROOT b862 CARRIES: %s' % ('MADE, %s, after b861`s %s (data/act_roots.txt ; data/b862_act_root.txt ; relay 7c37797e)' % (root862[1][:8], root862[2][:8]) if root862 else 'NOT MADE'),
          '    whether one root covers both acts: NO, the route`s to say ; the root route makes one root an act, its line in data/act_roots.txt named by the act ; b862`s root was made under b862`s name and over its banks, and b863`s is made at this close under its own',
          '  THIS ACT`S LEDGER LINE ((9)): %s' % (' ; '.join('[%s] ENTERED, OPEN_TRAILS.md :%d' % (r['key'], r['ot_line']) for r in lo.get('rows', [])) or 'NOT ENTERED: ' + foot0('b863_ledgerlines.txt')),
          '  NO LINE OF ERRATA, NO REGISTRY ROW, NO LINE OF FINDINGS: none written at this act',
          '  THE CORRIGENDUM LINES (my) TO (nc): ENTERED in data/b863_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b863_author_words.txt before any clause resting on one ; none struck',
          '  THE SUMMARIES MET ((2)(hy)), EACH WITH THE CALL THAT FOLLOWED IT: ' + CHAIN_READS,
          '  WHAT (12) NAMES AS NOT TAKEN UP: below, each by one line',
          '  THE LIST OF (3)(d): data/b863_writes_after_lock.txt, banked at step zero',
          '  THE HOURS RUN, THE WAITS SET APART AND THE HOURS PAUSED: as the head of this page',
          '  THE TOOLS NAMED NOT RUN ((2)(hw)): the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool -- NOT RUN',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-52s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED'] + ['  %-44s -> %-52s %s' % d for d in defaults]
    G += ['', '## WHAT (12) NAMES AS NOT TAKEN UP, EACH BY ONE LINE'] + ['  ' + x for x in NOT_TAKEN]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main)']
    for b in backs:
        G.append('  %s: remote main %s ; commits %d ; at or under the remote %d' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes nothing at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G.append('  SIDE-cosmo: its commit and its tag read back at the remote by (17)(c) and as a visitor by (17)(d), as above ; each clone`s main read again after its fast-forward by (17)(e)')
    G += ['  the scans: ' + foot0(SCANS + '.txt'), '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b863_events.txt) ; defects %d (data/b863_defects.txt), lettered %s ; the hook`s refusals %d (data/b863_hook_refusals.txt)' % (
              len(ev), len(df), ', '.join(df) or 'NONE', len(hr)),
          '  the misses %d (data/b863_misses.txt), each with the reading taken' % len(ms), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- SIDE-cosmo`s head %s, ahead of v0.3.1 by %s commits, the paths %s ; v0.3.2 %s' % (
              'HOLDS' if as_read and S.get('ahead_commits') == 4 and S.get('paths_differ') == ['AGENTS.md', 'README.md'] and S.get('new_free_remote') else 'DOES NOT HOLD',
              'AS b862 READ IT' if as_read else 'MOVED', S.get('ahead_commits'), S.get('paths_differ'), 'FREE' if S.get('new_free_remote') else 'TAKEN'),
          '  (N2) %s -- the name AT ITS LINE: %s of %s' % ('HOLDS' if nm[0] == nm[1] and nm[0] != '0' else 'DOES NOT HOLD', nm[1], nm[0]),
          '  (N3) %s -- the README read back %s' % ('HOLDS' if rb[1] == rb[2] == '1' else 'DOES NOT HOLD', 'SAME' if rb[1] == rb[2] == '1' else 'NOT SAME'),
          '  (N4) %s -- the clones: level already %s, moved forward %s, not levelled %s ; the seventeen b862 placed each by one commit: %d of 17' % (
              'HOLDS' if lv[3] == '0' and int(lv[0]) + int(lv[1]) == 18 and by_one_17 == 17 else 'DOES NOT HOLD', lv[0], lv[1], lv[3], by_one_17),
          '  (N5) %s -- the root b862 carries %s' % ('HOLDS' if root862 else 'DOES NOT HOLD', 'MADE, %s' % root862[1][:8] if root862 else 'NOT MADE'),
          '  (N6) %s -- after each summary the chain read and the restatement the next two calls: %s' % (CR_N6, CHAIN_READS),
          '  (N7) %s -- the push began %s (%s run(s), at the push of the branch and of the tag), a release workflow %s' % (
              'HOLDS' if wf[1] == 'Lean Action CI' and wf[2] == '0' else 'DOES NOT HOLD', 'one workflow, lean_action_ci.yml (Lean Action CI)' if wf[1] == 'Lean Action CI' else wf[1], wf[0], wf[2]), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['', '## WHAT THE AUTHOR THEN HAS ((17)(g)), IN PLAIN WORDS ; NOTHING AT ZENODO AND NOTHING IN A PAPER IS CHANGED',
          '  1. SIDE-cosmo now opens on its new opening, its earlier README kept beneath it under "Build and history", at the new tag v0.3.2 ; its licence file and v0.3.1 stand as they were ; with b862`s seventeen, each of the eighteen kernels opens on its opening.',
          '  2. The seat`s own copies of the eighteen kernels each stand level with GitHub on their default branch, moved forward and in no other way.',
          '  3. b862`s act root is made and pushed, so its record is closed in full ; this act`s own root follows at this close.',
          '  4. The records at Zenodo stand at the deposited tags ; a record or a version for v0.3.2 and b862`s seventeen new tags is the author`s to order.',
          '', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b863 CLOSED AS A RECORD CLOSE: SIDE-cosmo PLACED %d OF 1 AT v0.3.2, README SAME %s OF %s, THE NAME AT ITS LINE %s OF %s ; THE CLONES MOVED FORWARD %s, LEVEL ALREADY %s, NOT LEVELLED %s ; THE ROOT OF b862 %s ; NO TAG MOVED ; NOTHING BUILT ; NOTHING SENT TO ZENODO ; LEDGER LINES %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              placed, rb[1], rb[2], nm[1], nm[0], lv[1], lv[0], lv[3], ('MADE ' + root862[1][:8]) if root862 else 'NOT MADE', len(lo.get('rows', [])), run_h, CEIL_H)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN %s' % ((k, h, p),))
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
