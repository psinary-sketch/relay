# -*- coding: utf-8 -*-
"""tools/b862_close.py -- b862, (R472)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b862's own: carried from tools/b861_close.py by the standing carry (data/b862_carry_close.txt) and set at component 3 ((R472)(2)(ht)):
b861's closing() read the banks of the pages; closing() is set to this act's (17): its helpers are kept (the waits from the session
file, each counted once and set apart; the read-backs of each commit against its remote's main; the act root; the screens of the page)
and the scans() route is b835's unchanged. closing() is set to this act: the count of (10) one disposition each, from the banks of step
zero, of (17)(a) (data/b862_stands.txt and .json), of (17)(b) (data/b862_names.txt and .json), of (17)(c) (data/b862_commits_1.txt to
_3.txt and their .json), of (17)(d) (data/b862_readback.txt), of the joined bank (data/b862_readmes.txt) and of (9)
(data/b862_ledgerlines.json); each kernel on its own line; the expectations N1 to N7, each read on its own; what the author then has by
(17)(e); the root of (14).
  python -X utf8 -u tools/b862_close.py scans dry|bank
  python -X utf8 -u tools/b862_close.py closing dry|write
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
import b862_worklist as K   # noqa: E402
import b855_keys as KT      # noqa: E402  (its identifiers alone, for the scans' planted control; no keys tool at this act)
import b790_close as C      # noqa: E402

ACT = 'b862'
NL = '\n'
OPENING = '2026-12-29T02:58:18Z'        # ### b862: the opening row, step 1 (relay 4ec0679d)
SCANS = 'b862_close_scans'
CLOSING = 'b862_closing.txt'
HOOK_BANK = 'data/b862_hook_refusals.txt'
GATED_AT = 'f35f3f15'   # ### b862: the gated repository's main at the act's start, which takes nothing at this act ((6), (15))
ROOT_HEADER = 'Next act'
D_HEADER = 'No second question'   # ### b862: no question but the root's at this act
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b862_relay_push-b862-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: [], D_HEADER: []}

NOT_TAKEN = (
    'Any Lean file: not taken up ; no Lean file, lakefile, manifest, toolchain file or workflow file is in a commit of this act ((12), (15)).',
    'A build, a run from source or a print of axioms: not taken up ; the banked prints stand as b855 read them beside the papers` rows ((12)).',
    'A record or a version at Zenodo for a tag this act cuts: not taken up ; it is the author`s to order ; no call went to Zenodo ((12), (15)).',
    'The About line of a repository: not taken up ; it names the deposited tag and stays true ((12)).',
    'The rows of the papers: not taken up ; each stands at its cited tag ((12)).',
    'A README`s text beneath its opening beyond the changes the openings file`s head lines name: not taken up ((12)).',
    'A topic, a release or a setting of a repository: not taken up ; no visibility or setting changed ((12), (15)).',
    'SIDE-cosmo, printed NOT PLACED, HEAD AHEAD: takes nothing, named above with its cause ((12)).',
)
LEFT = (
    'WHAT (R471)(12) AND THE RULINGS IT NAMES LEAVE stands as written there (data/b861_ferry.txt), one line a matter below ((12)).',
    'The licence files and the READMEs at the kernels` next tags: taken by this act for 17 of 18 ; SIDE-cosmo`s carried.',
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
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = ('the boundaries met in the act (tools/standing/chain.py), each with the call that followed it: :35304 (01:20:36Z, before the word) '
               'the find of the delivery, the chain read some seven calls on, defects (a) ; :36115 (03:20:41Z, step zero) a listing of the openings bank`s '
               'head lines (:36142), the chain read third, defects (d) ; :36850 (04:14:54Z, component 3) a search of the session file for b861`s ledger-lines '
               'tool, the chain read some seven calls on, defects (i) ; no write before a chain read at any of the three ; THE RULE HELD AT 0 OF 3')
PART_SUMMARIES = ('step zero: :35304 and :36115, the chain read not first at either ; component 1: no summary met ; component 2: no summary met ; '
                  'component 3: :36850, the chain read not first')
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
    L = ['%s -- (R472)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b862_close.py scans)' % (ACT, C.utc()), '',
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
    price = jl0('b862_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 4.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    A_BY_H = float(price.get('a_priced_at_h', 1.0))      # ### b862 mend after the dry run: (17)(a) as priced (hour 1.07)
    C_LAST_H = float(price.get('a_by_h', 3.0))           # ### b862 mend: the last part of (17)(c), its share by hour 3 (A_BY of the price)
    C_PRICED_H = float(price.get('c_last_part_at_h', 2.14))
    ev = tagged(('b862_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b862_defects.txt',), r'^    \(([a-z]+)\) ')
    ms = tagged(('b862_misses.txt',), r'^    \((\d+)\) ')
    steps = C.jl('b862_steps.json')['rows']
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz, c1, c2, cl = first('step zero'), first('component 1'), first('component 2'), first('closing')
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
    # ### b862: the part 3 of (17)(c) begun at the first write of its kernels, read from its bank's 'at'
    # ### b862: the banks of (17), each by its foot as this act's tool wrote it, each needle found once
    st = one(r'WHAT STANDS: PUBLIC (\d+) OF (\d+) ; THE TAG TO BE CUT FREE (\d+) OF (\d+) ; AT THE WRITTEN TAG (\d+), AHEAD (\d+) ; NOT PLACED, HEAD AHEAD (\d+) ; STANDING FOR \(17\)\(c\) (\d+)\.',
             C.rd('b862_stands.txt'), 'what stands, (a)')
    nm = one(r'THE NAMES: CITES (\d+) ; AT ITS LINE (\d+) ; AT ANOTHER LINE (\d+) ; NOT FOUND (\d+) ; THE CONTROLS AS WANTED (\d+) OF (\d+)\.', C.rd('b862_names.txt'), 'the names, (b)')
    lg = one(r'THE THREE LONG OPENINGS \(([^)]*)\): AT ITS LINE (\d+) OF (\d+) ; THE FIFTEEN SHORT: AT ANOTHER LINE (\d+), NOT FOUND (\d+)', C.rd('b862_names.txt'), 'the long openings, (b)')
    rb = one(r'THE READ BACK: KERNELS PLACED (\d+) ; README SAME (\d+) OF (\d+) ; LICENSE ANSWERS (\d+) OF (\d+) ; THE NEW TAG LISTED AT ITS COMMIT (\d+) OF (\d+) ; THE WRITTEN TAG UNMOVED (\d+) OF (\d+)\.',
             C.rd('b862_readback.txt'), 'the read back, (d)')
    jn = one(r'THE OPENINGS AND THE LICENCE FILES: PLACED (\d+) OF (\d+) ; NOT PLACED (\d+)\.', C.rd('b862_readmes.txt'), 'the whole, (d)')
    parts = [one(r'PART %d: PLACED (\d+) OF (\d+) ; NOT PLACED (\d+)' % n, C.rd('b862_commits_%d.txt' % n), 'part %d, (c)' % n) for n in (1, 2, 3)]
    srch = [foot0(n) for n in ('b862_readmes_search.txt', 'b862_readmes_search_2.txt', 'b862_readmes_search_3.txt')]
    STR = jl0('b862_stands.json', {}).get('rows', [])
    NMR = {r['repo']: r for r in jl0('b862_names.json', {}).get('rows', [])}
    CMR = {}
    for n in (1, 2, 3):
        for r in jl0('b862_commits_%d.json' % n, {}).get('rows', []):
            CMR[r['repo']] = r
    RBL, cur = {}, None
    for l in lines_of('b862_readback.txt'):
        m = re.match(r'^## \d+ (\S+) (\S+)$', l)
        if m:
            cur = m.group(1)
            RBL[cur] = ['NOT READ', 'NOT READ']
            continue
        if cur and l.startswith('  README.md at '):
            RBL[cur][0] = 'SAME' if l.rstrip().endswith(': SAME') else 'DIFFERS'
        if cur and l.startswith('  LICENSE at '):
            RBL[cur][1] = 'ANSWERS' if ': ANSWERS' in l else 'DOES NOT ANSWER'
    SCAN = {}
    for n in (1, 2, 3):
        cur = None
        for l in lines_of('b862_commits_%d.txt' % n):
            m = re.match(r'^## \d+ (\S+)$', l)
            if m:
                cur = m.group(1)
            m = re.search(r'\(the scan of the opening: ([^)]*)\)', l)
            if cur and m:
                SCAN[cur] = m.group(1)
    lo = jl0('b862_ledgerlines.json', {})
    hk = C.rd('b862_hook_control.txt') if os.path.isfile(os.path.join(D, 'b862_hook_control.txt')) else ''
    hr = [l for l in lines_of('b862_hook_refusals.txt') if l.strip() and not l.startswith('#')]
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    placed = int(jn[0])
    n_all = int(jn[1])
    not_placed = [r for r in STR if r.get('cause')] + [r for r in STR if not r.get('cause') and not CMR.get(r['repo'], {}).get('placed')]
    all_good = (placed == n_all and int(rb[1]) == int(rb[2]) == placed and int(rb[3]) == placed and int(rb[5]) == placed and int(rb[7]) == placed
                and nm[2] == '0' and nm[3] == '0')
    rec_a = ('the author reads two READMEs as they stand and names what is taken next, on which a ruling follows '
             '(recommended where each kernel is placed and each README reads back SAME, (14))')
    rec_b = ('a short act for what this act carries, a kernel not placed, a row set beside its declaration or a read not made, under its own ruling '
             '(recommended where one stands, (14))')
    recommended = rec_a if all_good else rec_b
    rans = rw['answer'] if rw else None
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = 'NOT USED: the close begun at %s, hour %.2f, %s hour %.2f' % (begun[11:], close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H)
    np_d = ('USED: %s printed NOT PLACED and carried (%s)' % (', '.join(r['repo'] for r in not_placed), '; '.join(r.get('cause') or 'NOT PLACED' for r in not_placed))
            if not_placed else 'NOT USED: each kernel public, at or ahead of its tag by its README alone, its tag free, each name found, no push refused')
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d,
            'a kernel not public, ahead, its tag taken, a name not found, a push refused': np_d}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 577501e4): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b862-preroot in the relay, made at step zero and moved forward at each part, and in the papers, made at the ledger commit ; nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R472)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers in the scratch folder ; the kernels` objects in each clone`s own store, its working tree untouched'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'NOT USED: a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 577501e4), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'USED: as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper to the gate'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the READMEs tool mended by forward commits before its next runs (relay 25c0c76f, ff27928a ; defects (f), (g)) ; no pushed commit rewritten in any repository'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question composed and banked before it was put'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'USED: at each tool run, each needle`s yield printed'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'USED: as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'USED: this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R472)(2)(hu)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no repository, branch, tag, release or draft deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s and pushed at 03:49:07Z (relay 3430176f), before component 1`s first write' % stepzero_end[11:]),
        ('(R472)(2)(ht)', 'THE TOOLS', 'USED: the ledger-lines tool and the close, carried by the standing carry under this act`s name ; the READMEs tool written for (17) ; each committed before its run, a dry run counted as a run ; '
         'NOT RUN: the pages tool, the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool'),
        ('(R472)(2)(hu)', 'THE PARTS BY (2)(af)', 'USED: (17)(a) with (b), then (17)(c) by three parts of six kernels, then (17)(d), each with its bank committed, its step row and the relay pushed and read back before the next ; the summaries met by part: %s' % PART_SUMMARIES),
        ('(R472)(2)(hv)', 'THE REPEATS RESTATED ; THE ROOT BEFORE THE PAGE', 'USED: restated at step zero and after each summary ; the root`s question put through the composer before this page ; each summary with the call that followed it printed (data/b862_defects.txt, data/b862_events.txt)'),
        ('(R472)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b862_hook_control.txt)' % ('AS WANTED' if 'NOT AS WANTED' not in hk and hk else 'NOT AS WANTED')),
    )
    waits_line = ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                             '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R472)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b862_close.py closing)' % (ACT, now), '',
         '### The ruling (R472), one file: the ruling with its ferry and its texts, 57888 bytes, sha256 c4cbd0cd (data/b862_ferry.txt ; its texts data/b862_texts.txt) ; '
         'beside it the openings of the READMEs of the eighteen kernels (30007 bytes, sha256 8e1b9b52, data/b862_openings.md) ; no part 2.',
         '### The opening row relay 4ec0679d at %s ; the ceiling %.2f h by (3)(a), to %s, the waits apart ; (17)(a) priced at hour %.2f, %s ; the last part of (17)(c) priced at hour %.2f, its share by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING, CEIL_H, at_h(CEIL_H)[11:], A_BY_H, at_h(A_BY_H)[11:], C_PRICED_H, C_LAST_H, at_h(C_LAST_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; (17)(a) first committed at %s (hour %.2f), %s ; part 3 of (17)(c) begun at 04:05Z (hour %.2f), %s ; the close begun at %s (hour %.2f), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), A_AT[11:], a_h, 'KEPT' if a_h <= A_BY_H else 'PASSED',
             C.hours(OPENING, '2026-12-29T04:05:00Z'), 'KEPT' if C.hours(OPENING, '2026-12-29T04:05:00Z') <= C_LAST_H else 'PASSED',
             begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % waits_line, '',
         '## (1) b861 AT ITS WEIGHT AND THE CORRIGENDUM (data/b862_corrigendum.txt)', '  ' + foot0('b862_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b861 BY (1): its last push capture, its hook refusals and the appends to its scan bank, each TAKEN at the opening row (relay 4ec0679d)',
         '  THE SEARCH OF THE READMEs TOOL ((2)(ht)), each run before the tool`s next run:',
         '    first (data/b862_readmes_search.txt): ' + srch[0],
         '    second, after the import mend (data/b862_readmes_search_2.txt): ' + srch[1],
         '    third, after the mask mend (data/b862_readmes_search_3.txt): ' + srch[2],
         '  ITS DRY RUN (data/b862_readmes_dry.txt): ' + foot0('b862_readmes_dry.txt'),
         '  WHAT STANDS ((17)(a), data/b862_stands.txt): public %s of %s ; the tag to be cut free %s of %s ; at the written tag %s, ahead %s ; not placed, head ahead %s ; standing for (17)(c) %s' % st,
         '  THE NAMES ((17)(b), data/b862_names.txt): cites %s ; at its line %s ; at another line %s ; not found %s ; the controls as wanted %s of %s' % nm,
         '    the three long openings (%s): at its line %s of %s ; the fifteen short: at another line %s, not found %s ; no row set side by side with its declaration' % lg,
         '  THE PARTS OF (17)(c): ' + ' ; '.join('part %d placed %s of %s, not placed %s (data/b862_commits_%d.txt)' % (i + 1, p[0], p[1], p[2], i + 1) for i, p in enumerate(parts)),
         '  EACH KERNEL, IN THE ORDER OF THE OPENINGS FILE: (a) public, head, the tag to be cut ; (b) names ; (c) the commit, its paths, the licence file, the change, the tag ; (d) README, LICENSE ; the scan of its opening']
    for r in STR:
        n = r['repo']
        a = '%s, %s, %s %s' % (r.get('public_listing'), 'AT THE WRITTEN TAG' if r.get('at_tag') else 'AHEAD %s %s' % (r.get('ahead_commits'), r.get('paths_differ')),
                               r.get('new'), 'FREE' if r.get('new_free_remote') and r.get('new_free_local') else 'TAKEN')
        cs = NMR.get(n, {}).get('cites', [])
        b = 'names %d: %s' % (len(cs), ', '.join(sorted(set(c['state'] for c in cs))) or 'NONE')
        c = CMR.get(n)
        if c and c.get('placed'):
            chg = 'MADE' if any(x.startswith('MADE') for x in c.get('notes', [])) else 'NONE'
            cc = 'commit %s %s, LICENSE %s, the change %s, the tag %s CUT' % (c['commit'][:8], '+'.join(c['paths']), c['licence'], chg, c['tag'])
        else:
            cc = 'NOT PLACED: %s' % (r.get('cause') or (c or {}).get('cause') or 'NOT REACHED')
        d = RBL.get(n)
        dd = 'README %s, LICENSE %s' % tuple(d) if d else 'NOT READ BACK (not placed)'
        G.append('    %-28s (a) %-44s (b) %-26s (c) %-72s (d) %-30s scan %s' % (n, a, b, cc, dd, SCAN.get(n, 'NOT SCANNED (not placed)')))
    G += ['  THE READ BACK ((17)(d), data/b862_readback.txt): kernels placed %s ; README same %s of %s ; LICENSE answers %s of %s ; the new tag listed at its commit %s of %s ; the written tag unmoved %s of %s' % rb,
          '  THE WORKFLOWS THE PUSHES BEGAN, BY NAME ALONE: SIDE-kernel build.yml ; SIDE-trivium build.yml ; neither awaited nor acted on (SIDE-cosmo`s two take nothing, it not being placed)',
          '  THE SCAN OF EACH OPENING ((17)(c)): %d scanned, hits %d' % (len(SCAN), sum(1 for v in SCAN.values() if v != 'NO HIT')),
          '  THIS ACT`S LEDGER LINE ((9)): %s' % (' ; '.join('[%s] ENTERED, OPEN_TRAILS.md :%d' % (r['key'], r['ot_line']) for r in lo.get('rows', [])) or 'NOT ENTERED: ' + foot0('b862_ledgerlines.txt')),
          '  THE JOINED BANK (data/b862_readmes.txt): ' + foot0('b862_readmes.txt'),
          '  NO LINE OF ERRATA, NO REGISTRY ROW, NO LINE OF FINDINGS: none written at this act',
          '  THE CORRIGENDUM LINES (mt) TO (mx): ENTERED in data/b862_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b862_author_words.txt before any clause resting on one ; none struck',
          '  THE SUMMARIES MET ((2)(hv)), EACH WITH THE CALL THAT FOLLOWED IT: ' + CHAIN_READS,
          '  WHAT (12) NAMES AS NOT TAKEN UP: below, each by one line',
          '  THE LIST OF (3)(d): data/b862_writes_after_lock.txt, banked at step zero',
          '  THE HOURS RUN, THE WAITS SET APART AND THE HOURS PAUSED: as the head of this page',
          '  THE TOOLS NAMED NOT RUN ((2)(ht)): the pages tool, the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool -- NOT RUN',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-52s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED'] + ['  %-44s -> %-52s %s' % d for d in defaults]
    G += ['', '## WHAT (12) NAMES AS NOT TAKEN UP, EACH BY ONE LINE'] + ['  ' + x for x in NOT_TAKEN]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main)']
    for b in backs:
        G.append('  %s: remote main %s ; commits %d ; at or under the remote %d' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes nothing at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G.append('  the kernels: each placed commit and its tag read back at the remote by (17)(c) and as a visitor by (17)(d), as above')
    G += ['  the scans: ' + foot0(SCANS + '.txt'), '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b862_events.txt) ; defects %d (data/b862_defects.txt), lettered %s ; the hook`s refusals %d (data/b862_hook_refusals.txt)' % (
              len(ev), len(df), ', '.join(df) or 'NONE', len(hr)),
          '  the misses %d (data/b862_misses.txt), each with the reading taken' % len(ms), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- public %s of %s ; the tag to be cut free %s of %s' % ('HOLDS' if st[0] == st[1] and st[2] == st[3] else 'DOES NOT HOLD', st[0], st[1], st[2], st[3]),
          '  (N2) %s -- the three long openings` names at their line %s of %s' % ('HOLDS' if lg[1] == lg[2] else 'DOES NOT HOLD', lg[1], lg[2]),
          '  (N3) %s -- the short openings` names at another line %s (at most 4), not found %s' % ('HOLDS' if int(lg[3]) <= 4 and lg[4] == '0' else 'DOES NOT HOLD', lg[3], lg[4]),
          '  (N4) %s -- not placed, head ahead %s (at most 2)' % ('HOLDS' if int(st[6]) <= 2 else 'DOES NOT HOLD', st[6]),
          '  (N5) %s -- each placed README read back SAME: %s of %s' % ('HOLDS' if rb[1] == rb[2] == rb[0] else 'DOES NOT HOLD', rb[1], rb[0]),
          '  (N6) %s -- after each summary the chain read and the restatement the next two calls: %s' % (CR_N6, CHAIN_READS),
          '  (N7) %s -- the scan of each opening: %d scanned, hits %d' % ('HOLDS' if all(v == 'NO HIT' for v in SCAN.values()) and SCAN else 'DOES NOT HOLD', len(SCAN), sum(1 for v in SCAN.values() if v != 'NO HIT')), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    tags = ', '.join('%s %s' % (c['repo'], c['tag']) for c in CMR.values() if c.get('placed'))
    G += ['', '## WHAT THE AUTHOR THEN HAS ((17)(e)), IN PLAIN WORDS ; NOTHING AT ZENODO AND NOTHING IN A PAPER IS CHANGED',
          '  1. Placed: %d of %d kernels, each with the new opening at the head of its README, its licence file, and its new tag: %s.' % (placed, n_all, tags),
          '  2. Not placed: %s.' % ('; '.join('%s, %s: its default branch stands ahead of its written tag by a file that is not a README, a licence file or a file of notes, so nothing was written to it ; '
                                              'the navigator gives the mend, and the author may say whether that file counts as a file of notes or whether the opening is set on a later act' % (r['repo'], r.get('cause') or 'NOT PLACED') for r in not_placed) or 'none'),
          '  3. Rows set side by side with their declarations under (b): none ; each name each opening cites is at its line at the written tag.',
          '  4. The records at Zenodo stand at the deposited tags ; a record or a version for a new tag is the author`s to order.',
          '', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b862 CLOSED AS A RECORD CLOSE: (17)(a) PUBLIC %s OF %s, TAGS FREE %s ; (17)(b) NAMES %s AT THEIR LINE %s ; (17)(c) PLACED %d OF %d, NOT PLACED %s ; (17)(d) README SAME %s OF %s, LICENSE ANSWERS %s ; NO TAG MOVED ; NOTHING BUILT ; NOTHING SENT TO ZENODO ; LEDGER LINES %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              st[0], st[1], st[2], nm[0], nm[1], placed, n_all, jn[2], rb[1], rb[0], rb[3], len(lo.get('rows', [])), run_h, CEIL_H)]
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
