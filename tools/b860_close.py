# -*- coding: utf-8 -*-
"""tools/b860_close.py -- b860, (R470)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b860's own: carried from tools/b859_close.py by the standing carry (data/b860_carry_close.txt) and set at component 3 ((R470)(2)(hn)):
b859's closing() read the banks of its mends of the drafts; closing() is set to this act's (17): its helpers are kept (the waits from the
session file, each counted once and set apart; the read-backs of each commit against its remote's main; the act root; the screens of the
page) and the scans() route is b835's unchanged. closing() is set to this act: the count of (10) one disposition each, from the banks of
step zero, of (17)(a) and (c) (data/b860_published.txt and the parts' banks data/b860_published_1.txt to _3.txt and .json), of (17)(b)
(data/b860_deposited.txt), of (17)(d) (data/b860_token.txt) and of (9) (data/b860_ledgerlines.json); the expectations N1 to N7, each read
on its own; what the author then has by (17)(e); the root of (14).
  python -X utf8 -u tools/b860_close.py scans dry|bank
  python -X utf8 -u tools/b860_close.py closing dry|write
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
import b860_worklist as K   # noqa: E402
import b855_keys as KT      # noqa: E402  (its identifiers alone, for the scans' planted control; no keys tool at this act)
import b790_close as C      # noqa: E402

ACT = 'b860'
NL = '\n'
OPENING = '2026-12-27T18:53:22Z'        # ### b860: the opening row, step 1 (relay 208e2bef)
SCANS = 'b860_close_scans'
CLOSING = 'b860_closing.txt'
HOOK_BANK = 'data/b860_hook_refusals.txt'
GATED_AT = 'f35f3f15'   # ### b860: the gated repository's main at the act's start, which takes nothing at this act ((6), (15))
ROOT_HEADER = 'Next act'
D_HEADER = 'No second question'   # ### b860: no question but the root's at this act
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b860_relay_push-b860-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: [], D_HEADER: []}

VERS = ('05', '11', '13', '14', '19', '39')   # ### (N3): the six that stand as versions of records that existed
MONO_ALL = 'https://doi.org/10.5281/zenodo.19675355'   # ### the monograph's record for all its versions, which resolves to the newest
NOT_TAKEN = (
    'Any change to a public record or to a draft ; any paper, any key and any gate ; any kernel or tag of this programme`s own ; any build of a module or call of a toolchain ((12), (15)).',
    'A PUBLIC RECORD THAT READS DIFFERS: none at this act ; where one is read later, its field is changed by the author`s hand at the record`s page and its files by a new version alone ((12)).',
)
LEFT = (
    'WHAT (R469)(12), (R468)(12), (R467)(12), (R466)(12) AND (R465)(12) NAME AS LEFT stands as written there (data/b859_ferry.txt, data/b858_ferry.txt, data/b857_ferry.txt, data/b856_ferry.txt, data/b855_ferry.txt), one line a matter below ((12)).',
    'The licence files and the READMEs at the kernels` next tags.',
    'Whether the papers inside the gate take the author`s line.',
    'The Glossary entries and the name of the technique.',
    'The sentences noted for the editions after deposit, with the line of the description of Index Arity at the Critical Line the author asked of ("did it mean that?", [W41]).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked (the host scan) before its stage'),
    ('over the ceiling', 'the defaults of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('a record not public, a read not back', '(17)(a): NOT PUBLIC or NOT READ WITH ITS CAUSE, carried', None),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = ('the boundaries of the act (tools/standing/chain.py), each with the call that followed it: :31577 (17:29:03Z, before the author`s word) '
               'the find of the delivery by size and digest, the chain read later, defects (b) ; :32398 (19:22:14Z, step zero) a read of the ferry, '
               'the chain read the second call, defects (c) ; :33258 (20:08:34Z, component 3) the chain read, the restatement after it ; '
               'THE RULE HELD AT 1 OF 3')
PART_SUMMARIES = ('step zero: :31577 and :32398, the chain read not first after either ; component 1, parts 1 to 3: no summary met ; component 2: '
                  'no summary met ; component 3: :33258, the chain read the call that followed it')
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
    L = ['%s -- (R470)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b860_close.py scans)' % (ACT, C.utc()), '',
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


VRX = (r'a version of the record for all versions (\d+), beside a record that existed: (SAME|DIFFERS) \(the record`s own words: index (\d+) ; '
       r'the newest (True|False) ; below it record (\d+), version (\S+), index (\d+) \(status (\d+)\)\)')
ORX = r'a record of its own \(one version\): (SAME|DIFFERS) \(the record`s own words: index (\d+) ; the newest (True|False)\)'


def records():
    """the thirty-nine as the parts' banks hold them: the json of each part, the titles of the joined bank, the place among versions"""
    J = jl0('b860_published.json', {}).get('records', {})
    R = J if isinstance(J, dict) else {x['nn']: x for x in J}
    T = {}
    for l in lines_of('b860_published.txt'):
        m = re.match(r'^  (\d\d) (.+?) ; (https://zenodo\.org/records/\d+) ; (\S+)$', l)
        if m:
            T[m.group(1)] = (m.group(2), m.group(3), m.group(4))
    V, O = [], []
    for k in '123':
        for l in lines_of('b860_published_%s.txt' % k):
            m = re.search(VRX, l)
            if m:
                V.append(m.groups())
            m = re.search(ORX, l)
            if m:
                O.append(m.groups())
    return R, T, V, O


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
    price = jl0('b860_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 3.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    A_BY_H = float(price.get('a_by_h', 1.0))
    ev = tagged(('b860_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b860_defects.txt',), r'^    \(([a-z]+)\) ')
    ms = tagged(('b860_misses.txt',), r'^    \((\d+)\) ')
    steps = C.jl('b860_steps.json')['rows']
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
    # ### b860: the banks of (17), each by its foot as this act's tools wrote it
    pb = one(r'\(17\)\(a\) THE THIRTY-NINE: READ (\d+) ; PUBLIC (\d+) ; PUBLIC AND SAME (\d+) ; NOT SAME ([A-Z0-9, ]+) ; RELATIONS (\d+), RESOLVING TO A PUBLIC RECORD (\d+), NAMING NO RECORD OF ZENODO (\d+) ; \(17\)\(c\) A DESCRIPTION WITH A TOOL`S WORD (\d+)\.',
             C.rd('b860_published.txt'), 'the thirty-nine')
    parts = [one(r'\(17\)\(a\) THE RECORDS (\d\d) TO (\d\d): READ (\d+) ; PUBLIC (\d+) ; PUBLIC AND SAME (\d+) ; A ROW NOT SAME (\d+) ; CALLS (\d+), EACH A READ WITHOUT A TOKEN\.',
                 C.rd('b860_published_%s.txt' % k), 'part %s' % k) for k in '123']
    tb = one(r'\(17\)\(b\) THE TABLE: ROWS (\d+) ; KERNELS (\d+), AS PUSHED (\d+) ; PAPERS (\d+), AS PUSHED (\d+) ; THE MONOGRAPH (\d+), AS PUSHED (\d+) ; CALLS (\d+), EACH A READ WITHOUT A TOKEN\.',
             C.rd('b860_deposited.txt'), 'the table')
    TBR = [l.strip() for l in lines_of('b860_deposited.txt') if l.startswith('  THE ROW: ')]
    tk = C.rd('b860_token.txt') or ''
    # ### b860: the needle set from the form the token part wrote (data/b860_token.txt :4), mended after the close's dry run
    tkm = re.findall(r'^  THE TOKEN IN ITS PLACE: (True|False) ', tk, re.M)
    token = ('STANDING' if tkm[0] == 'True' else 'GONE') if len(tkm) == 1 else 'NOT READ'
    R, TT, V, O = records()
    nn = ['%02d' % i for i in range(1, 40)]
    pub = [n for n in nn if (R.get(n) or {}).get('public')]
    same = [n for n in nn if TT.get(n, ('', '', ''))[2] == 'SAME']
    ids = [n for n in nn if R.get(n) and R[n].get('doi') and R[n].get('doi') == R[n].get('doi_reserved')]
    rels = sum(int((R.get(n) or {}).get('relations', 0)) for n in nn)
    rres = sum(int((R.get(n) or {}).get('relations_resolving', 0)) for n in nn)
    vmap = dict(zip(VERS, V)) if len(V) == len(VERS) else {}
    vok = (len(V) == 6 and all(R[n]['concept'] == vmap[n][0] and vmap[n][1] == 'SAME' and int(vmap[n][6]) < int(vmap[n][2]) for n in VERS)
           and vmap['13'][0] == vmap['14'][0] and vmap['14'][4] == R['13']['record'] and int(vmap['13'][2]) < int(vmap['14'][2])
           and (R['13'].get('version'), R['14'].get('version')) == ('v0.18.0', 'v0.19.0'))
    ook = len(O) == 33 and all(o[0] == 'SAME' and o[1] == '0' and o[2] == 'True' for o in O)
    lo = jl0('b860_ledgerlines.json', {})
    hk = C.rd('b860_hook_control.txt') if os.path.isfile(os.path.join(D, 'b860_hook_control.txt')) else ''
    hr = [l for l in lines_of('b860_hook_refusals.txt') if l.strip() and not l.startswith('#')]
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    all_good = (pb[0] == '39' and pb[1] == '39' and pb[2] == '39' and pb[3].strip() == 'NONE' and pb[4] == pb[5] and pb[6] == '0' and pb[7] == '0'
                and len(pub) == 39 and len(same) == 39 and len(ids) == 39 and vok and ook
                and tb[0] == '39' and tb[2] == tb[1] == '19' and tb[4] == tb[3] == '19' and tb[6] == tb[5] == '1')
    rec_a = ('the author reads the table of what is deposited and names what follows the deposit, on which a ruling follows '
             '(recommended where each of the thirty-nine is public and reads SAME, (14))')
    rec_b = ('a short act for what this act carries, a record not public, a DIFFERS or a read not made, under its own ruling (recommended where one stands, (14))')
    recommended = rec_a if all_good else rec_b
    rans = rw['answer'] if rw else None
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = 'NOT USED: the close begun at %s, hour %.2f, %s hour %.2f' % (begun[11:], close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H)
    np_d = 'NOT USED: each of the thirty-nine read and public' if len(pub) == 39 else 'USED: %s' % ', '.join(n for n in nn if n not in pub)
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d, 'a record not public, a read not back': np_d}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 61acc79d): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b860-preroot in the relay, moved forward at each part, and in the papers, made at the ledger commit ; nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R470)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers in the scratch folder'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'NOT USED: a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 61acc79d), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'USED: as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper to the gate ((6))'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the drafts tool`s read of the versions mended three times by forward commits before its next run (relay cecf5c6b, 95c6bc24, c881428b ; defects (e)) ; no pushed commit rewritten'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question composed and banked before it was put'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'USED: at each tool run, each needle`s yield printed'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'USED: as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'USED: this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R470)(2)(ho)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: the drafts tool`s list of what it may delete EMPTY, 7 of 7 refused at its dry run ; no draft and no branch deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s and pushed at 19:29:56Z (relay 8a49f813), before component 1`s first write' % stepzero_end[11:]),
        ('(R470)(2)(hn)', 'THE TOOLS', 'USED: the tool of the folders, the drafts tool with its door (a read alone), no token and its list EMPTY, the ledger-lines tool and the close, carried by the standing carry under this act`s name, each committed before its run, a dry run counted as a run ; NOT RUN, each not carried: the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool'),
        ('(R470)(2)(ho)', 'THE PARTS BY (2)(af)', 'USED: (17)(a) in three parts of thirteen with (17)(c), then (17)(b), each with its bank committed, its step row and the relay pushed and read back before the next ; the summaries met by part: %s' % PART_SUMMARIES),
        ('(R470)(2)(hp)', 'THE REPEATS RESTATED ; THE ROOT BEFORE THE PAGE', 'USED: restated at step zero and after each summary ; the root`s question put through the composer before this page ; each summary with the call that followed it printed (data/b860_defects.txt, data/b860_events.txt)'),
        ('(R470)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b860_hook_control.txt)' % ('AS WANTED' if 'AS WANTED' in hk and 'NOT AS WANTED' not in hk else 'NOT AS WANTED')),
    )
    waits_line = ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                             '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R470)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b860_close.py closing)' % (ACT, now), '',
         '### The ruling (R470), one file: the ruling with its ferry and its texts, 50256 bytes, sha256 95e6ea88 (data/b860_ferry.txt ; its texts data/b860_texts.txt) ; no part 2 ; nothing beside it.',
         '### The opening row relay 208e2bef at %s ; the ceiling %.2f h by (3)(b), to %s, the waits apart ; (17)(a) by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING, CEIL_H, at_h(CEIL_H)[11:], A_BY_H, at_h(A_BY_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; (17)(a) first committed at %s (hour %.2f), %s ; the close begun at %s (hour %.2f), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), A_AT[11:], a_h, 'KEPT' if a_h <= A_BY_H else 'PASSED',
             begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % waits_line, '',
         '## (1) b859 AT ITS WEIGHT AND THE CORRIGENDUM (data/b860_corrigendum.txt)', '  ' + foot0('b860_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b859 BY (1): its last push capture and the appends to this act`s scan bank, each TAKEN at the opening row (relay 208e2bef)',
         '  THE SEARCH OF THE DRAFTS TOOL ((2)(hn), data/b860_drafts_search.txt): ' + foot0('b860_drafts_search.txt'),
         '  ITS DOOR LET THROUGH NO CALL BUT A READ (data/b860_drafts_dry.txt): ' + foot0('b860_drafts_dry.txt'),
         '  THE THIRTY-NINE ((17)(a), data/b860_published.txt): ' + foot0('b860_published.txt')]
    G += ['    part %d, records %s to %s: read %s, public %s, public and SAME %s, a row not SAME %s, calls %s, each a read without a token (data/b860_published_%d.txt)' % (
        i + 1, p[0], p[1], p[2], p[3], p[4], p[5], p[6], i + 1) for i, p in enumerate(parts)]
    G += ['    each, PUBLIC or NOT PUBLIC, files and fields beside its folder, its identifier beside the one reserved, its relations resolving of read:']
    for n in nn:
        r = R.get(n) or {}
        t = TT.get(n, ('NOT READ', 'NOT READ', 'NOT READ'))
        G.append('    %s %-58s %s %s ; identifier %s ; relations %s of %s ; %s' % (
            n, t[0][:58], 'PUBLIC' if r.get('public') else 'NOT PUBLIC', t[2], 'AS RESERVED' if n in ids else 'NOT AS RESERVED',
            r.get('relations_resolving', 0), r.get('relations', 0), t[1]))
    G += ['    THE PLACE AMONG VERSIONS, as each record`s own read gives it, the record below read on its own:']
    for n in VERS:
        v = vmap.get(n)
        G.append('    %s a version of %s at index %s, the newest %s ; below it record %s, %s, index %s ; %s' % (
            (n,) + ((v[0], v[2], v[3], v[4], v[5], v[6], v[1]) if v else ('NOT READ',) * 7)))
    G += ['    the other thirty-three, each a record of its own at index 0 and the newest: %s of 33' % sum(1 for o in O if o[0] == 'SAME' and o[1] == '0' and o[2] == 'True')]
    G += ['  THE SEARCH OF EACH PUBLIC DESCRIPTION FOR A TOOL`S WORDS ((17)(c)): a description with a tool`s word %s of %s' % (pb[7], pb[1]),
          '  THE TABLE ((17)(b), data/b860_deposited.txt): ' + foot0('b860_deposited.txt'),
          '    by kind: kernels %s, as pushed %s ; papers %s, as pushed %s ; the monograph %s, as pushed %s ; rows read AS PUSHED %d of %d' % (
              tb[1], tb[2], tb[3], tb[4], tb[5], tb[6], sum(1 for x in TBR if x == 'THE ROW: AS PUSHED'), len(TBR)),
          '  THE TOKEN`S PLACE ((17)(d), data/b860_token.txt): %s, no character of it read by the seat or printed ; none used at this act' % token,
          '  THIS ACT`S LEDGER LINES ((9)): %s ; [L2] entered in OPEN_TRAILS after [L1] under its own opening, the ledger-lines tool as carried holding no append beneath REGISTRY`s tables' % (
              ' ; '.join('[%s] ENTERED, OPEN_TRAILS.md :%d' % (r['key'], r['ot_line']) for r in lo.get('rows', [])) or 'NOT ENTERED: ' + foot0('b860_ledgerlines.txt')),
          '  NO LINE OF ERRATA, NO REGISTRY ROW, NO LINE OF FINDINGS: none written at this act',
          '  THE CORRIGENDUM LINES (mo) AND (mp): ENTERED in data/b860_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b860_author_words.txt before any clause resting on one ; none struck',
          '  THE SUMMARIES MET ((2)(hp)), EACH WITH THE CALL THAT FOLLOWED IT: ' + CHAIN_READS,
          '  WHAT (12) NAMES AS NOT TAKEN UP: below, each by one line',
          '  THE LIST OF (3)(d): data/b860_writes_after_lock.txt, banked at step zero',
          '  THE HOURS RUN, THE WAITS SET APART AND THE HOURS PAUSED: as the head of this page',
          '  THE TOOLS NAMED NOT RUN ((2)(hn)): the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool -- NOT RUN',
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
          '  events %d (data/b860_events.txt) ; defects %d (data/b860_defects.txt), lettered %s ; the hook`s refusals %d (data/b860_hook_refusals.txt)' % (
              len(ev), len(df), ', '.join(df) or 'NONE', len(hr)),
          '  the misses %d (data/b860_misses.txt), each with the reading taken' % len(ms), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- public %d of 39' % ('HOLDS' if len(pub) == 39 else 'DOES NOT HOLD', len(pub)),
          '  (N2) %s -- SAME beside its folder %d of 39 ; the identifier the one reserved %d of 39' % ('HOLDS' if len(same) == 39 and len(ids) == 39 else 'DOES NOT HOLD', len(same), len(ids)),
          '  (N3) %s -- %s each a version of the record that existed, SAME ; record 13 at index %s and record 14 at index %s above it (v0.18.0 then v0.19.0)' % (
              'HOLDS' if vok else 'DOES NOT HOLD', ', '.join(VERS), (vmap.get('13') or ['-'] * 3)[2], (vmap.get('14') or ['-'] * 3)[2]),
          '  (N4) %s -- relations %d, resolving to a public record %d' % ('HOLDS' if rels == rres and pb[6] == '0' else 'DOES NOT HOLD', rels, rres),
          '  (N5) %s -- a description with a tool`s word %s of %s' % ('HOLDS' if pb[7] == '0' else 'DOES NOT HOLD', pb[7], pb[1]),
          '  (N6) %s -- after each summary the chain read and the restatement the next two calls: %s' % (CR_N6, CHAIN_READS),
          '  (N7) %s -- kernels %s, archives THE SAME %s ; papers %s, each EQUAL TO THE FILE INSIDE THE GATE BUT AT THE LINES OF THE AUTHOR`S NAME %s (data/b860_deposited.txt)' % (
              'HOLDS' if tb[2] == tb[1] == '19' and tb[4] == tb[3] == '19' else 'DOES NOT HOLD', tb[1], tb[2], tb[3], tb[4]), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['', '## WHAT THE AUTHOR THEN HAS ((17)(e)), IN PLAIN WORDS ; THE SEAT PUBLISHES NOTHING AND CHANGES NOTHING',
          '  1. The count: %d of the thirty-nine records are public, and %d read SAME beside their folders, each at the identifier its draft reserved.' % (len(pub), len(same)),
          '  2. Carried: %s.' % ('no record ; none reads NOT PUBLIC, DIFFERS or NOT READ, so there is nothing for you to do about any record' if all_good
                                   else 'the records named above as NOT PUBLIC, DIFFERS or NOT READ ; a field may be changed by your hand at the record`s page, its files by a new version alone'),
          '  3. The table of what is deposited beside what is pushed: the relay`s bank data/b860_deposited.txt, one row a record ; a later sentence that a paper or a kernel is deposited at an edition or tag is read from it.',
          '  4. The monograph`s record for all its versions: %s ; it resolves to the newest (%s).' % (MONO_ALL, TT.get('39', ('', 'NOT READ', ''))[1]),
          '  5. The token: %s. %s' % (token, 'Delete it at Zenodo (your account, Applications, Personal access tokens) and delete the file it is kept in on this machine. No act needs it after that.'
                                     if token == 'STANDING' else 'Nothing to do.'),
          '', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b860 CLOSED AS A RECORD CLOSE: (17)(a) READ %s, PUBLIC %d, PUBLIC AND SAME %d, IDENTIFIER AS RESERVED %d ; THE SIX VERSIONS %s ; RELATIONS %d RESOLVING %d ; (17)(c) A TOOL`S WORD %s ; (17)(b) THE TABLE %s ROWS, AS PUSHED %d ; (17)(d) THE TOKEN %s ; NOTHING WRITTEN TO ZENODO ; LEDGER LINES %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              pb[0], len(pub), len(same), len(ids), 'AS EXPECTED' if vok else 'NOT AS EXPECTED', rels, rres, pb[7], tb[0],
              sum(1 for x in TBR if x == 'THE ROW: AS PUSHED'), token, len(lo.get('rows', [])), run_h, CEIL_H)]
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
