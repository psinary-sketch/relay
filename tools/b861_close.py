# -*- coding: utf-8 -*-
"""tools/b861_close.py -- b861, (R471)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b861's own: carried from tools/b860_close.py by the standing carry (data/b861_carry_close.txt) and set at component 3 ((R471)(2)(hq)):
b860's closing() read the banks of the thirty-nine records; closing() is set to this act's (17): its helpers are kept (the waits from
the session file, each counted once and set apart; the read-backs of each commit against its remote's main; the act root; the screens
of the page) and the scans() route is b835's unchanged. closing() is set to this act: the count of (10) one disposition each, from the
banks of step zero, of (17)(a) (data/b861_visibility.txt, data/b861_fields_before.txt and .json), of (17)(b) (data/b861_front_repo.txt),
of (17)(c) (data/b861_about_set.txt), of (17)(d) (data/b861_readback.txt), of (N7) (data/b861_visibility_after.txt), of the joining bank
(data/b861_pages.txt) and of (9) (data/b861_ledgerlines.json); the expectations N1 to N7, each read on its own; what the author then has
by (17)(e); the root of (14).
  python -X utf8 -u tools/b861_close.py scans dry|bank
  python -X utf8 -u tools/b861_close.py closing dry|write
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
import b861_worklist as K   # noqa: E402
import b855_keys as KT      # noqa: E402  (its identifiers alone, for the scans' planted control; no keys tool at this act)
import b790_close as C      # noqa: E402

ACT = 'b861'
NL = '\n'
OPENING = '2026-12-27T21:43:10Z'        # ### b861: the opening row, step 1 (relay 5f31aa6c)
SCANS = 'b861_close_scans'
CLOSING = 'b861_closing.txt'
HOOK_BANK = 'data/b861_hook_refusals.txt'
GATED_AT = 'f35f3f15'   # ### b861: the gated repository's main at the act's start, which takes nothing at this act ((6), (15))
ROOT_HEADER = 'Next act'
D_HEADER = 'No second question'   # ### b861: no question but the root's at this act
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b861_relay_push-b861-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: [], D_HEADER: []}

NOT_TAKEN = (
    'A README, a licence file or any file of a repository that exists: not taken up ; they wait for the kernels` next tags ((12)).',
    'The visibility of the papers` repository and of the gated repository: not taken up ; each read PRIVATE before the act and after it ((12), (N7)).',
    'A topic, a release, a social image or any setting beyond the two fields: not taken up ((12)).',
    'ORCID and the Project`s instructions: not taken up ; the author sets them by hand from the file the navigator gave on 27 December ((12)).',
    'Any change at Zenodo: not taken up ; no call went to Zenodo at this act ((12), (15)).',
)
LEFT = (
    'WHAT (R470)(12) AND THE RULINGS IT NAMES LEAVE stands as written there (data/b860_ferry.txt), one line a matter below ((12)).',
    'The licence files and the READMEs at the kernels` next tags.',
    'Whether the papers inside the gate take the author`s line.',
    'The Glossary entries and the name of the technique.',
    'The sentences noted for the editions after deposit.',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked (the host scan) before its stage'),
    ('over the ceiling', 'the defaults of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('a repository not public, a call refused, the account`s name standing', '(17)(a) and (c): printed and carried', None),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = ('the boundaries met in the act (tools/standing/chain.py), each with the call that followed it: :34086 (21:42:40Z, step zero) '
               'the opening row`s stage, the chain read after the third commit, defects (a) ; :34883 (22:45:21Z, component 3) the chain read, '
               'the restatement after it ; THE RULE HELD AT 1 OF 2')
PART_SUMMARIES = ('step zero: :34086, the chain read not first ; component 1: no summary met ; component 2: no summary met ; '
                  'component 3: :34883, the chain read the call that followed it')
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
    L = ['%s -- (R471)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b861_close.py scans)' % (ACT, C.utc()), '',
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
    price = jl0('b861_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 3.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    A_BY_H = float(price.get('a_by_h', 1.0))
    ev = tagged(('b861_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b861_defects.txt',), r'^    \(([a-z]+)\) ')
    ms = tagged(('b861_misses.txt',), r'^    \((\d+)\) ')
    steps = C.jl('b861_steps.json')['rows']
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
    # ### b861: the banks of (17), each by its foot as this act's tools wrote it, each needle found once
    va = one(r'REPOSITORIES (\d+) ; PRIVATE (\d+) ; PUBLIC (\d+) ; BESIDE THE RELAY`S BANK: A VISIBILITY OTHER THAN ITS ROW (\d+) ', C.rd('b861_visibility.txt'), 'the listing of (a)')
    fb = one(r'ROWS (\d+) ; OTHER ROWS PUBLIC (\d+) OF (\d+) ; NOT PUBLIC OR NOT FOUND (\d+) (\[.*?\]) ; THE ACCOUNT`S OWN NAME (.+?) ; THE TWO PRIVATE: (\w+), (\w+)\.',
             C.rd('b861_fields_before.txt'), 'the fields before, (a)')
    fr = one(r'\(17\)\(b\) THE NEW REPOSITORY: (MADE|NOT MADE[^;]*) ; README\.md sha256 ([0-9a-f]{16}) ; PLACES SET (\d+) ; SCAN HITS (\d+)\.', C.rd('b861_front_repo.txt'), 'the new repository, (b)')
    frc = one(r'THE COMMIT ([0-9a-f]{8}) ; ITS FILES (\[.*?\]) ; ONE PUSH, NO FORCE', C.rd('b861_front_repo.txt'), 'its commit, (b)')
    fri = one(r'ISSUES (ON|OFF) ; THE ABOUT LINE (\w+) ; THE WEBSITE (\w+) ; VISIBILITY (\w+)', C.rd('b861_front_repo.txt'), 'its Issues, (b)')
    frd = one(r'THE DELIVERED TEXT: (\d+) bytes, sha256 ([0-9a-f]{16})', C.rd('b861_front_repo.txt'), 'the delivered text, (b)')
    frf = one(r'README\.md: (\d+) bytes, sha256 ([0-9a-f]{16})', C.rd('b861_front_repo.txt'), 'the file made, (b)')
    frs = one(r'THE SCAN BEFORE THE PUSH: (.+)', C.rd('b861_front_repo.txt'), 'the scan of the file, (b)')
    ab = one(r'\(17\)\(c\): CALLS (\d+) ; ANSWERED SAME (\d+) ; NOT SET (\d+)\.', C.rd('b861_about_set.txt'), 'the About lines, (c)')
    rb = one(r'\(17\)\(d\): THE FRONT PAGE SHOWS THE TEXT (\w+) ; README AS SERVED (\w+) ; ISSUES (\w+) ; REPOSITORIES SET (\d+), BOTH FIELDS SAME (\d+) ; LINKS (\d+) \(doi\.org (\d+), GitHub (\d+)\), ANSWERING ON THEIR ROWS (\d+) ; CARRIED (\d+) (\[.*?\])\.',
             C.rd('b861_readback.txt'), 'the read back, (d)')
    vb = one(r'A VISIBILITY CHANGED (\d+) (\[.*?\]) ; NEW (\d+) (\[.*?\]) ; GONE (\d+) (\[.*?\]) ; THE TWO PRIVATE: PLACE-papers (\w+) ; (\S+) (\w+)\.', C.rd('b861_visibility_after.txt'), 'the listing after, (N7)')
    pg = one(r'THE PAGES: THE NEW REPOSITORY (MADE|NOT MADE) ; REPOSITORIES SET (\d+), BOTH FIELDS SAME (\d+) ; LINKS (\d+), ANSWERING ON THEIR ROWS (\d+) ; CARRIED (\d+) ; THE BANKS JOINED (\d+)\.', C.rd('b861_pages.txt'), 'the pages')
    srch = [foot0(n) for n in ('b861_pages_search.txt', 'b861_pages_search_2.txt', 'b861_pages_search_3.txt')]
    FB = jl0('b861_fields_before.json', {})
    ROWS = FB.get('rows', [])
    acct = [r['name'] for r in ROWS if r.get('row') == 'THE FRONT PAGE']
    acct = acct[0] if acct else 'NOT READ'
    MASK = '<account>'   # ### b861: the account's name is an identifier kind to the page's screen (id4); the page carries the masked form push_gated prints
    FRONT = 'https://github.com/%s' % MASK
    ISSUES = 'https://github.com/%s/%s/issues' % (MASK, MASK)
    SETL = {}
    for l in lines_of('b861_about_set.txt'):
        m = re.match(r'^  (\S+): (SET|NOT SET[^;]*) ; (.*)$', l)
        if m:
            SETL[m.group(1)] = (m.group(2), m.group(3))
    RBL = {}
    for l in lines_of('b861_readback.txt'):
        m = re.match(r'^  (\S+)\s+the About line (\w+) ; the website (\w+) ; public (\w+)$', l)
        if m:
            RBL[m.group(1)] = m.groups()[1:]
    vis_row = '2026-12-27 | PUBLIC | %s | made public at b861' % acct
    vis_in = sum(1 for l in lines_of('repo_visibility.txt') if l.startswith(vis_row))
    lo = jl0('b861_ledgerlines.json', {})
    hk = C.rd('b861_hook_control.txt') if os.path.isfile(os.path.join(D, 'b861_hook_control.txt')) else ''
    hr = [l for l in lines_of('b861_hook_refusals.txt') if l.strip() and not l.startswith('#')]
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    made = fr[0] == 'MADE'
    n_set = int(rb[3])
    all_good = (made and fri[0] == 'ON' and rb[0] == 'YES' and rb[1] == 'SAME' and rb[2] == 'ANSWERS' and int(ab[0]) == int(ab[1]) == int(fb[1]) and ab[2] == '0'
                and n_set == int(rb[4]) == int(ab[0]) + 1 and rb[5] == rb[8] and rb[9] == '0' and vb[0] == '0' and vb[6] == vb[8] == 'PRIVATE' and fr[3] == '0')
    rec_a = ('the author reads the front page as it stands and names what follows the deposit, on which a ruling follows '
             '(recommended where the new repository is made and each field reads back SAME, (14))')
    rec_b = ('a short act for what this act carries, a repository not set, a link that lands elsewhere or a read not made, under its own ruling (recommended where one stands, (14))')
    recommended = rec_a if all_good else rec_b
    rans = rw['answer'] if rw else None
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = 'NOT USED: the close begun at %s, hour %.2f, %s hour %.2f' % (begun[11:], close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H)
    np_d = ('NOT USED: each other row public (%s of %s), no call refused (NOT SET %s), no repository of the account`s name before the act (%s)' % (fb[1], fb[2], ab[2], fb[5])
            if fb[3] == '0' and ab[2] == '0' and fb[5] == 'NONE STANDS' else 'USED: not public %s ; not set %s ; the account`s name %s' % (fb[4], ab[2], fb[5]))
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d, 'a repository not public, a call refused, the account`s name standing': np_d}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay e17016ad): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b861-preroot in the relay, moved forward at each part, and in the papers, made at the ledger commit ; nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R471)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers and the new repository`s clone in the scratch folder'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'NOT USED: a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay e17016ad), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'USED: as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper to the gate'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the pages tool mended by a forward commit before its second search (relay 0b269977 ; defects (d)) and its join mode added by one (relay 4bacb801) ; no pushed commit rewritten'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question composed and banked before it was put'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'USED: at each tool run, each needle`s yield printed'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'USED: as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'USED: this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R471)(2)(hr)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no repository, branch, tag, release or draft deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s and pushed at 22:25:01Z (relay 9120d43e), before component 1`s first write' % stepzero_end[11:]),
        ('(R471)(2)(hq)', 'THE TOOLS', 'USED: the ledger-lines tool and the close, carried by the standing carry under this act`s name ; the pages tool written for (17) ; each committed before its run, a dry run counted as a run ; NOT CARRIED: the drafts tool and the tool of the folders ; NOT RUN, each not carried: the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool'),
        ('(R471)(2)(hr)', 'THE PARTS BY (2)(af)', 'USED: (17)(a) with (b), then (17)(c) with (d), each with its bank committed, its step row and the relay pushed and read back before the next ; the summaries met by part: %s' % PART_SUMMARIES),
        ('(R471)(2)(hs)', 'THE REPEATS RESTATED ; THE ROOT BEFORE THE PAGE', 'USED: restated at step zero and after each summary ; the root`s question put through the composer before this page ; each summary with the call that followed it printed (data/b861_defects.txt, data/b861_events.txt)'),
        ('(R471)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b861_hook_control.txt)' % ('AS WANTED' if 'AS WANTED' in hk and 'NOT AS WANTED' not in hk else 'NOT AS WANTED')),
    )
    waits_line = ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                             '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R471)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b861_close.py closing)' % (ACT, now), '',
         '### The ruling (R471), one file: the ruling with its ferry and its texts, 52238 bytes, sha256 5f061e52 (data/b861_ferry.txt ; its texts data/b861_texts.txt) ; '
         'beside it the front page`s text (8473 bytes, sha256 28cc4c6a, data/b861_front_page.md) and the About lines (4230 bytes, sha256 5bd26c4d, data/b861_about_lines.txt) ; no part 2.',
         '### The opening row relay 5f31aa6c at %s ; the ceiling %.2f h by (3)(b), to %s, the waits apart ; (17)(a) by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING, CEIL_H, at_h(CEIL_H)[11:], A_BY_H, at_h(A_BY_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; (17)(a) first committed at %s (hour %.2f), %s ; the close begun at %s (hour %.2f), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), A_AT[11:], a_h, 'KEPT' if a_h <= A_BY_H else 'PASSED',
             begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % waits_line, '',
         '## (1) b860 AT ITS WEIGHT AND THE CORRIGENDUM (data/b861_corrigendum.txt)', '  ' + foot0('b861_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b860 BY (1): its last push capture and the appends to its scan bank, each TAKEN at the opening row (relay 5f31aa6c)',
         '  THE SEARCH OF THE PAGES TOOL ((2)(hq)), each run before the tool`s next run:',
         '    first (data/b861_pages_search.txt): ' + srch[0],
         '    second, after the mend (data/b861_pages_search_2.txt): ' + srch[1],
         '    third, after the join mode (data/b861_pages_search_3.txt): ' + srch[2],
         '  ITS DRY RUN (data/b861_pages_dry.txt): ' + foot0('b861_pages_dry.txt'),
         '  THE VISIBILITY READ OF (17)(a) (data/b861_visibility.txt): repositories %s, private %s, public %s, a visibility other than the relay`s bank`s row %s' % va,
         '    the rows of the About-lines file %s ; the other rows public %s of %s, not public or not found %s %s ; a repository of the account`s own name before the act: %s ; the two private %s and %s (data/b861_fields_before.txt)' % fb,
         '  THE NEW REPOSITORY ((17)(b), data/b861_front_repo.txt): %s ; its one commit %s, its files %s, one push, no force ; Issues %s ; its About line %s, its website %s, visibility %s' % (
             fr[0], frc[0], frc[1], fri[0], fri[1], fri[2], fri[3]),
         '    the delivered text %s bytes, sha256 %s ; the file made %s bytes, sha256 %s, the account`s name set at the %s places the text marks, nothing else changed' % (frd[0], frd[1], frf[0], frf[1], fr[2]),
         '  EACH ROW OF THE ABOUT-LINES FILE: its two fields before (data/b861_fields_before.json) ; SET or NOT SET (data/b861_about_set.txt) ; READ BACK as a visitor (data/b861_readback.txt)']
    for r in ROWS:
        nm = r['name']
        before = 'About line %s, website %s' % ('EMPTY' if not r.get('description') else 'BANKED', 'EMPTY' if not r.get('homepage') else 'BANKED')
        st = 'SET at (17)(b) with the new repository' if r.get('row') == 'THE FRONT PAGE' else (SETL.get(nm, ('NOT SET: NO CALL', ''))[0])
        b = RBL.get(nm)
        G.append('    %-28s before: %-36s %-40s read back: %s' % (MASK if nm == acct else nm, before, st, ('About line %s, website %s, public %s' % b) if b else 'NOT READ'))
    G += ['  EACH LINK OF THE FRONT PAGE AS A VISITOR`S READ ANSWERS IT ((17)(d)): links %s (doi.org %s, each asked with no redirect followed and its location`s record set beside b860`s table ; GitHub %s), answering on their rows %s, carried %s %s' % (
              rb[5], rb[6], rb[7], rb[8], rb[9], rb[10]),
          '    the front page as a visitor reads it: shows the text %s ; README.md as served %s ; the Issues page %s' % (rb[0], rb[1], rb[2]),
          '  THE SCAN OF THE FRONT PAGE`S FILE ((17)(b)): %s ; hits %s' % (frs.strip(), fr[3]),
          '  THIS ACT`S LEDGER LINE ((9)): %s' % (' ; '.join('[%s] ENTERED, OPEN_TRAILS.md :%d' % (r['key'], r['ot_line']) for r in lo.get('rows', [])) or 'NOT ENTERED: ' + foot0('b861_ledgerlines.txt')),
          '  THE ROW OF THE VISIBILITY BANK (data/repo_visibility.txt): %s' % ('APPENDED after its last line, 1 dated row for the new repository' if vis_in == 1 else 'NOT FOUND ONCE (%d)' % vis_in),
          '  THE JOINING BANK [L1] CITES (data/b861_pages.txt): ' + foot0('b861_pages.txt'),
          '  NO LINE OF ERRATA, NO REGISTRY ROW, NO LINE OF FINDINGS: none written at this act',
          '  THE CORRIGENDUM LINES (mq) TO (ms): ENTERED in data/b861_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b861_author_words.txt before any clause resting on one ; none struck',
          '  THE SUMMARIES MET ((2)(hs)), EACH WITH THE CALL THAT FOLLOWED IT: ' + CHAIN_READS,
          '  WHAT (12) NAMES AS NOT TAKEN UP: below, each by one line',
          '  THE LIST OF (3)(d): data/b861_writes_after_lock.txt, banked at step zero',
          '  THE HOURS RUN, THE WAITS SET APART AND THE HOURS PAUSED: as the head of this page',
          '  THE TOOLS NAMED NOT RUN ((2)(hq)): the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool -- NOT RUN',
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
          '  events %d (data/b861_events.txt) ; defects %d (data/b861_defects.txt), lettered %s ; the hook`s refusals %d (data/b861_hook_refusals.txt)' % (
              len(ev), len(df), ', '.join(df) or 'NONE', len(hr)),
          '  the misses %d (data/b861_misses.txt), each with the reading taken' % len(ms), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- each other row of the About-lines file public %s of %s' % ('HOLDS' if fb[1] == fb[2] and fb[3] == '0' else 'DOES NOT HOLD', fb[1], fb[2]),
          '  (N2) %s -- a repository of the account`s name before the act: %s ; the new one %s' % ('HOLDS' if fb[5] == 'NONE STANDS' and made else 'DOES NOT HOLD', fb[5], fr[0]),
          '  (N3) %s -- repositories set %s, both fields reading back SAME %s ; the calls of (c) %s, answered SAME %s' % (
              'HOLDS' if n_set == int(rb[4]) and ab[0] == ab[1] else 'DOES NOT HOLD', rb[3], rb[4], ab[0], ab[1]),
          '  (N4) %s -- links %s, answering on their rows %s, each doi.org link`s location on its row`s record ; carried %s' % ('HOLDS' if rb[5] == rb[8] and rb[9] == '0' else 'DOES NOT HOLD', rb[5], rb[8], rb[9]),
          '  (N5) %s -- the scan of the front page`s file: hits %s' % ('HOLDS' if fr[3] == '0' else 'DOES NOT HOLD', fr[3]),
          '  (N6) %s -- after each summary the chain read and the restatement the next two calls: %s' % (CR_N6, CHAIN_READS),
          '  (N7) %s -- before: the papers` repository %s, the gated repository %s ; after: the papers` repository %s, %s %s ; a visibility changed %s' % (
              'HOLDS' if fb[6] == fb[7] == vb[6] == vb[8] == 'PRIVATE' and vb[0] == '0' else 'DOES NOT HOLD', fb[6], fb[7], vb[6], vb[7], vb[8], vb[0]), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['', '## WHAT THE AUTHOR THEN HAS ((17)(e)), IN PLAIN WORDS ; NOTHING AT ZENODO, IN A PAPER OR IN A KERNEL IS CHANGED',
          '  1. The front page: %s ; the place readers write, the new repository`s Issues: %s.' % (FRONT, ISSUES),
          '  2. The count: %d repositories set, the new one and %s others, each About line and website field reading back SAME as a visitor reads them (%s of %d).' % (n_set, ab[0], rb[4], n_set),
          '  3. Carried: %s.' % ('nothing ; no repository reads NOT SET or DIFFERS, no link lands elsewhere and no read was not made, so there is nothing for you to do' if all_good
                                 else 'the repositories and links named above as NOT SET, DIFFERS, NOT READ or carried ; the navigator gives the mend of each'),
          '  4. To set a field back: the value each field held before the act stands in data/b861_fields_before.json, and data/b861_pages.txt prints it beside the one call that restores it, '
          'gh api -X PATCH repos/%s/<name> -f "description=<the About line before>" -f "homepage=<the website before>", sent from your own signed-in client ; the new repository itself is removed only by your hand at its settings page.' % MASK,
          '', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b861 CLOSED AS A RECORD CLOSE: (17)(b) THE NEW REPOSITORY %s, ISSUES %s ; (17)(c) CALLS %s, ANSWERED SAME %s, NOT SET %s ; (17)(d) REPOSITORIES SET %d, BOTH FIELDS SAME %s ; LINKS %s ANSWERING ON THEIR ROWS %s ; CARRIED %s ; A VISIBILITY CHANGED %s ; NOTHING SENT TO ZENODO ; LEDGER LINES %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              fr[0], fri[0], ab[0], ab[1], ab[2], n_set, rb[4], rb[5], rb[8], rb[9], vb[0], len(lo.get('rows', [])), run_h, CEIL_H)]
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
