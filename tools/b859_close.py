# -*- coding: utf-8 -*-
"""tools/b859_close.py -- b859, (R469)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b859's own: carried from tools/b858_close.py by the standing carry (data/b859_carry_close.txt) and set at component 4 ((R469)(2)(hk)):
b858's closing() read the banks of its three mends; closing() is set to this act's (17): its helpers are kept (the waits from the session
file, each counted once and set apart; the read-backs of each commit against its remote's main; the act root; the screens of the page) and
the scans() route is b835's unchanged. closing() is set to this act: the count of (10) one disposition each, from the banks of step zero,
of (17)(a) (data/b859_record13.txt), of (17)(b) (data/b859_drafts_find.txt, data/b859_drafts_fill14.txt, data/b859_drafts_rels.txt,
the delete's banks), of (17)(c) (data/b859_drafts.txt) and of (9) (data/b859_ledgerlines.json); the expectations N1 to N7, each read on
its own; the author's steps of (17)(d); the root of (14).
  python -X utf8 -u tools/b859_close.py scans dry|bank
  python -X utf8 -u tools/b859_close.py closing dry|write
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
import b859_worklist as K   # noqa: E402
import b855_keys as KT      # noqa: E402  (its identifiers alone, for the scans' planted control; no keys tool at this act)
import b790_close as C      # noqa: E402

ACT = 'b859'
NL = '\n'
OPENING = '2026-12-27T14:24:45Z'        # ### b859: the opening row, step 1 (relay 14111b91)
SCANS = 'b859_close_scans'
CLOSING = 'b859_closing.txt'
HOOK_BANK = 'data/b859_hook_refusals.txt'
GATED_AT = 'f35f3f15'   # ### b859: the gated repository's main at the act's start, which takes nothing at this act ((6), (15))
ROOT_HEADER = 'Next act'
D_HEADER = 'Record 13'
DELBANK = 'b859_drafts_delete3.txt'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b859_relay_push-b859-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: [], D_HEADER: []}

NOT_TAKEN = (
    'The publishing of any record, which is the author`s own press at each ; any paper, any key and any gate ; any kernel or tag of this programme`s own ; any build of a module or call of a toolchain ; the banks of the records, which stand as b855 made them ; the public record 13, of which no word is changed ((12), (15), (16)).',
    'WHAT (R468)(12), (R467)(12), (R466)(12) AND (R465)(12) NAME AS LEFT stands as written there (data/b858_ferry.txt, data/b857_ferry.txt, data/b856_ferry.txt, data/b855_ferry.txt), carried by this line ((12)).',
)
LEFT = (
    'AFTER THE AUTHOR PUBLISHES THE THIRTY-EIGHT: a read back of each published record against its folder and against the table of deposited beside pushed, an act of its own on the author`s word ((12)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked (the host scan) before its stage'),
    ('over the ceiling', 'the defaults of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('the token that is not in its place', '(17)(e): (b) and (c) NOT MADE, the steps to the author', 'NOT USED: the token FOUND IN ITS PLACE at step zero'),
    ('the author`s press that has not come', '(17)(a): the draft stands as it is, carried', 'NOT USED: record 13 public and its new version`s draft found'),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = 'the boundaries of the act (tools/standing/chain.py read), each with the call that followed it: :29946 (14:20:54Z, during the carries before the opening row) a read of a scratch script, the chain read after the intake, defect (a) ; :30696 (15:00:36Z, component 1, after its commit) the chain read, the restatement the second call ; THE RULE HELD AT 1 OF 2 FOR THE FIRST CALL, 1 OF 2 FOR BOTH'
PART_SUMMARIES = 'step zero: :29946, a read of a scratch script the call that followed it ; component 1: :30696, the chain read the call that followed it ; components 2 to 4: no summary met'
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
    L = ['%s -- (R469)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b859_close.py scans)' % (ACT, C.utc()), '',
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
    price = jl0('b859_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 3.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    A_BY_H = float(price.get('a_by_h', 1.0))
    ev = tagged(('b859_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b859_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b859_steps.json')['rows']
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz, c1, c4 = first('step zero'), first('component 1'), first('component 4')
    stepzero_end = sz[-1] if sz else OPENING
    begun = c4[0] if c4 else now
    rw = ([w for w in W if w['header'] == ROOT_HEADER] or [None])[-1]
    dw = ([w for w in W if w['header'] == D_HEADER] or [None])[-1]
    wait_s = lambda w: (w['wait'] or 0.0) if w else 0.0
    apart = wait_s(rw) + wait_s(dw)
    run_h = C.hours(OPENING, now) - apart / 3600.0
    close_by_h = CLOSE_BY_H + wait_s(dw) / 3600.0
    close_h = C.hours(OPENING, begun) - wait_s(dw) / 3600.0
    close_kept = close_h <= CLOSE_BY_H
    A_AT = c1[0] if c1 else now
    a_h = C.hours(OPENING, A_AT)
    # ### b859: the banks of (17), each by its foot as this act's tools wrote it
    r13 = one(r'\(17\)\(a\) RECORD 13: (PUBLIC|NOT READ)\S* AND (SAME|DIFFERS) ; DIFFERS (\d+) ;', C.rd('b859_record13.txt'), 'record 13')
    R13 = [l.strip() for l in lines_of('b859_record13.txt') if l.startswith('  ')]
    fn = one(r'THE NEW DRAFTS FOUND: (\d+) OF (\d+) ;', C.rd('b859_drafts_find.txt'), 'the new draft found')
    FN = [l.strip() for l in lines_of('b859_drafts_find.txt') if re.match(r'^  \d\d ', l)]
    fi = one(r'\(17\)\(b\) 14 THE NEW DRAFT FILLED: FILES LEFT FROM THE EARLIER VERSION (\d+) ; SENT (\d+) ; FIELDS CLEARED (\d+) ; READ BACK (SAME|DIFFERS)', C.rd('b859_drafts_fill14.txt'), 'the fill of 14')
    CL = ([re.sub(r'^.*CLEARED, BY NAME: ', '', l).strip() for l in lines_of('b859_drafts_fill14.txt') if 'CLEARED, BY NAME: ' in l] or ['NONE'])[0]
    rl = one(r'THE RELATIONS SET AGAIN: (\d+) ; NOT SET (\d+) ; A RELATION TO A REPLACED DRAFT STILL STANDING (\d+) ;', C.rd('b859_drafts_rels.txt'), 'the relations')
    RLR = [m.group(1) for m in (re.match(r'^  (\d\d) -- SIDE-lv-conservation_v0\.19\.0, references: ', l) for l in lines_of('b859_drafts_rels.txt')) if m]
    d1 = one(r'\(17\)\(b\) THE REPLACED DRAFT: DELETED (\d+) OF (\d+) ;', C.rd('b859_drafts_delete.txt'), 'the first delete')
    D1 = [l.strip() for l in lines_of('b859_drafts_delete.txt') if re.match(r'^  \d\d: ', l)]
    rr = one(r'THE DRAFT 14 READ AGAIN: READ BACK (SAME|DIFFERS) \(DIFFERS (\d+)\) ;', C.rd('b859_drafts_reread14.txt'), 'the read again of 14')
    dl = one(r'\(17\)\(b\) THE REPLACED DRAFT: DELETED (\d+) OF (\d+) ;', C.rd(DELBANK), 'the delete')
    DL = [l.strip() for l in lines_of(DELBANK) if re.match(r'^  \d\d: ', l)]
    DT = C.rd('b859_drafts.txt')
    dr = one(r'\(17\)\(c\): RECORDS (\d+) ; DRAFTS READ (\d+), NOT READ (\d+) ; READ BACK SAME (\d+), DIFFERS (\d+) ; A DESCRIPTION WITH A TOOL`S WORD (\d+) ; THE LICENCE AT ZENODO`S DEFAULT (\d+) ; EACH A DRAFT NOT PUBLISHED ; RECORD 13 READ AS PUBLISHED: SAME (\d+), DIFFERS (\d+) ; BESIDE b858`S BANK: LINES SAME (\d+), CHANGED (\d+), NEW (\d+) ;', DT, 'the read back')
    ctl_e = one(r'\(17\)\(e\) THE CONTROL, RUN FIRST: planted (\d+), found (\d+) ; a clean one read clean: (AS WANTED|NOT AS WANTED)', DT, 'the search`s control')
    lo = jl0('b859_ledgerlines.json', {})
    hk = C.rd('b859_hook_control.txt') if os.path.isfile(os.path.join(D, 'b859_hook_control.txt')) else ''
    DR = DT.split(NL)
    addr = []
    for i, l in enumerate(DR):
        m = re.match(r'^### record (\d\d), (.*)$', l)
        if m:
            blk = DR[i:i + 30]
            nxt = [j for j in range(1, len(blk)) if blk[j].startswith('### record ')]
            blk = blk[:nxt[0]] if nxt else blk
            a = re.search(r'the draft`s address: (\S+) ;', blk[1]) if len(blk) > 1 else None
            pub = any('PUBLISHED BY THE AUTHOR`S OWN PRESS' in x for x in blk)
            rb = [x for x in blk if x.startswith('  READ BACK: ') or x.startswith('  READ AS PUBLISHED: ')]
            sd = [x for x in blk if x.startswith('  the state: ')]
            sr = [x for x in blk if x.startswith('  the description searched for the words of a tool: ')]
            o80 = [x for x in blk if x.startswith('  the description`s opening 80: ')]
            addr.append(dict(n=m.group(1), t=m.group(2), pub=pub, a=('https://zenodo.org/records/25676434' if pub else (a.group(1) if a else 'NOT READ')),
                             rb=(re.sub(r' \[b858: \w+\]$', '', rb[0].split(': ', 1)[1])[:4] if rb else 'NOT READ'),
                             draft='A DRAFT NOT PUBLISHED' in (sd[0] if sd else ''), srch=re.sub(r' \[b858: \w+\]$', '', sr[0].split(': ', 1)[1]) if sr else ('PUBLISHED' if pub else 'NOT READ'),
                             o80=re.sub(r' \[b858: \w+\]$', '', o80[0].split(': ', 1)[1]) if o80 else None))
    drafts = [x for x in addr if not x['pub']]
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    made_all = (r13[0] == 'PUBLIC' and r13[1] == 'SAME' and fn[0] == '1' and fi[0] == '0' and fi[1] == '1' and fi[3] == 'SAME'
                and rl[1] == '0' and rl[2] == '0' and dl[0] == '1')
    all_same = dr[1] == '38' and dr[3] == '38' and dr[4] == '0' and dr[5] == '0' and dr[7] == '1' and dr[8] == '0'
    rec_a = ('the author reads the drafts and publishes each by the author`s own press, in the order this page gives, and a ruling follows '
             'for the read back of what is published (recommended where record 14`s new draft is made and the thirty-eight read SAME, (14))')
    rec_b = ('a short act for what this act carries, a mend not made or a DIFFERS of the read back, under its own ruling (recommended where one stands, (14))')
    recommended = rec_a if made_all and all_same else rec_b
    rans = rw['answer'] if rw else None
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = 'NOT USED: each mend made and read before the close, the close begun at %s, hour %.2f, %s hour %.2f' % (
        begun[11:], close_h, 'before' if close_kept else 'AFTER', CLOSE_BY_H)
    fill = {'the root`s answer not ready at the closing': root_d, 'over the ceiling': over_d}
    defaults = [(a, b, c if c is not None else fill[a]) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay ee03ef23): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b859-preroot in the relay and the papers, each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R469)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers in the scratch folder ; the folders in the seat`s lasting place outside every repository'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'NOT USED: a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay ee03ef23), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'USED: as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper to the gate ((6))'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the drafts tool`s comparison beside b858`s bank mended by a forward commit before its next run (9b62c4a9, defects (c)) ; the close mended before its write ; no pushed commit rewritten'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question composed and banked before it was put (data/b859_put_<n>.json)'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'USED: at each tool run, each needle`s yield printed'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'USED: as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'USED: this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R469)(2)(hl)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'USED for (17)(b) alone: record 14`s draft of b856, 25670749, deleted %s of 1 after its successor read SAME and no relation to it stood ; the new draft brought 0 files, none removed ; no branch deleted' % dl[0]),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s and pushed at 14:57Z, before component 1`s first write' % stepzero_end[11:]),
        ('(R469)(2)(hk)', 'THE TOOLS', 'USED: the tool of the folders, the drafts tool with its door, its list of one and its search, the ledger-lines tool and the close, carried by the standing carry under this act`s name, each committed before its run but the ledger-lines tool, run dry once before its commit (defects (d)), the two last set at component 4 ; NOT RUN, each not carried: the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool'),
        ('(R469)(2)(hl)', 'THE PARTS BY (2)(af)', 'USED: (17)(a), (b), (c) and (9), each with its bank committed, its step row and the relay pushed and read back before the next ; the summaries met by part: %s' % PART_SUMMARIES),
        ('(R469)(2)(hm)', 'THE REPEATS RESTATED ; THE ROOT BEFORE THE PAGE', 'USED: restated at step zero and after each summary ; the root`s question put through the composer before this page ; each summary with the call that followed it printed (data/b859_defects.txt, data/b859_events.txt)'),
        ('(R469)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b859_hook_control.txt)' % ('AS WANTED' if 'AS WANTED' in hk and 'NOT AS WANTED' not in hk else 'NOT AS WANTED')),
    )
    waits_line = ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                             '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'
    ker = [x for x in drafts if int(x['n']) <= 19]
    pap = [x for x in drafts if 20 <= int(x['n']) <= 38]
    mon = [x for x in drafts if x['n'] == '39']
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R469)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b859_close.py closing)' % (ACT, now), '',
         '### The ruling (R469), one file: the ruling with its ferry and its texts, 50746 bytes, sha256 921eb4193dba59d5 (data/b859_ferry.txt ; its texts data/b859_texts.txt) ; no part 2 ; nothing beside it.',
         '### The opening row relay 14111b91 at %s ; the ceiling %.2f h by (3)(b), to %s, the waits apart ; (17)(a) by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING, CEIL_H, at_h(CEIL_H)[11:], A_BY_H, at_h(A_BY_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; (17)(a) committed at %s (hour %.2f), %s ; the close begun at %s (hour %.2f), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), A_AT[11:], a_h, 'KEPT' if a_h <= A_BY_H else 'PASSED',
             begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % waits_line, '',
         '## (1) b858 AT ITS WEIGHT AND THE CORRIGENDUM (data/b859_corrigendum.txt)', '  ' + foot0('b859_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b858 BY (1): its last push capture and the appends to this act`s scan bank, each TAKEN at the opening row (relay 14111b91)',
         '  THE TOKEN: FOUND IN ITS PLACE, no character of it read by the seat or printed',
         '  THE SEARCH OF THE DRAFTS TOOL FOR A CALL THAT NAMES AN ACTION ((2)(hk), data/b859_drafts_search.txt): ' + foot0('b859_drafts_search.txt'),
         '  THE ONE IDENTIFIER IT MAY DELETE: 14 25670749 (data/b859_drafts_dry.txt)',
         '  RECORD 13 ((17)(a), data/b859_record13.txt): %s, and %s beside its folder, DIFFERS %s:' % (r13[0], r13[1], r13[2])]
    G += ['    ' + x for x in R13]
    G += ['  RECORD 14`S NEW DRAFT ((17)(b), data/b859_drafts_find.txt): FOUND %s of %s' % (fn[0], fn[1])]
    G += ['    ' + x for x in FN]
    G += ['    14: the files it brought removed (left %s), the archive sent (%s), each field set from the page text, CLEARED: %s ; read back %s (data/b859_drafts_fill14.txt)' % (fi[0], fi[1], CL, fi[3])]
    G += ['  THE RELATIONS SET AGAIN ((17)(b), data/b859_drafts_rels.txt): %s set, %s not set, %s to the replaced draft left ; in records %s' % (rl[0], rl[1], rl[2], ', '.join(RLR) or 'NONE')]
    G += ['  THE REPLACED DRAFT OF RECORD 14 ((17)(b)): the first send (data/b859_drafts_delete.txt) deleted %s of %s:' % (d1[0], d1[1])] + ['    ' + x for x in D1]
    G += ['    the new draft read again alone (data/b859_drafts_reread14.txt): %s, DIFFERS %s ; the first send`s refusal a read of the draft that did not come back, not a difference' % (rr[0], rr[1])]
    d2 = one(r'\(17\)\(b\) THE REPLACED DRAFT: DELETED (\d+) OF (\d+) ;', C.rd('b859_drafts_delete2.txt'), 'the second delete')
    D2 = [l.strip() for l in lines_of('b859_drafts_delete2.txt') if re.match(r'^  \d\d: ', l)]
    G += ['    the second send (data/b859_drafts_delete2.txt): deleted %s of %s, the drafts whose reads did not come back counted as holders by the tool`s guard:' % (d2[0], d2[1])] + ['    ' + x for x in D2]
    G += ['    Zenodo read again by one draft (data/b859_drafts_reread17.txt): ' + foot0('b859_drafts_reread17.txt')]
    G += ['    the third send (data/%s): DELETED %s of %s' % (DELBANK, dl[0], dl[1])] + ['    ' + x for x in DL]
    G += ['  THE SEARCH OF THE THIRTY-EIGHT DESCRIPTIONS ((17)(c)): the control first, planted %s, found %s, a clean one %s ; a description with a tool`s word %s ; ' % (ctl_e[0], ctl_e[1], ctl_e[2], dr[5])
          + ' ; '.join('%s %s' % (x['n'], x['srch']) for x in drafts),
          '  THE READ BACK ((17)(c), data/b859_drafts.txt): ' + foot0('b859_drafts.txt'),
          '    each, files and fields, and its state: ' + ' ; '.join('%s %s%s' % (x['n'], x['rb'], '' if (x['draft'] or x['pub']) else ' NOT A DRAFT') for x in addr),
          '    record 13 read as published: SAME %s, DIFFERS %s' % (dr[7], dr[8]),
          '  THIS ACT`S LEDGER LINE ((9)): %s' % (' ; '.join('[%s] ENTERED, OPEN_TRAILS.md :%d' % (r['key'], r['ot_line']) for r in lo.get('rows', [])) or 'NOT ENTERED: ' + foot0('b859_ledgerlines.txt')),
          '  NO LINE OF ERRATA, NO REGISTRY ROW, NO LINE OF FINDINGS ((9)): none written at this act',
          '  THE CORRIGENDUM LINES (ml) TO (mn): ENTERED in data/b859_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b859_author_words.txt before any clause resting on one ; none struck',
          '  THE SUMMARIES MET ((2)(hm)), EACH WITH THE CALL THAT FOLLOWED IT: ' + CHAIN_READS,
          '  WHAT (12) NAMES AS NOT TAKEN UP: below, each by one line',
          '  THE LIST OF (3)(d): data/b859_writes_after_lock.txt, banked at step zero',
          '  THE TOOLS NAMED NOT RUN ((2)(hk)): the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool -- NOT RUN',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-52s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED'] + ['  %-44s -> %-48s %s' % d for d in defaults]
    G += ['', '## WHAT (12) NAMES AS NOT TAKEN UP, EACH BY ONE LINE'] + ['  ' + x for x in NOT_TAKEN]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main)']
    for b in backs:
        G.append('  %s: remote main %s ; commits %d ; at or under the remote %d' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD'))))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (it takes nothing at this act)' % ((gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the scans: ' + foot0(SCANS + '.txt'), '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b859_events.txt) ; defects %d (data/b859_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'NONE'),
          '  the misses: data/b859_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- record 13 %s and %s beside its folder, its identifier the one b858 reserved (data/b859_record13.txt)' % ('HOLDS' if r13[0] == 'PUBLIC' and r13[1] == 'SAME' else 'DOES NOT HOLD', r13[0], r13[1]),
          '  (N2) %s -- found %s of %s ; files left from the earlier version %s ; archive sent %s ; read back %s' % (
              'HOLDS' if fn[0] == '1' and fi[0] == '0' and fi[1] == '1' and fi[3] == 'SAME' else 'DOES NOT HOLD', fn[0], fn[1], fi[0], fi[1], fi[3]),
          '  (N3) %s -- %s relations set again, in records %s, %s to the replaced draft left' % (
              'HOLDS' if sorted(RLR) == ['25', '39'] and rl[1] == '0' and rl[2] == '0' else 'DOES NOT HOLD', rl[0], ', '.join(RLR) or 'NONE', rl[2]),
          '  (N4) %s -- the replaced draft deleted %s of %s (data/%s)' % ('HOLDS' if dl[0] == '1' else 'DOES NOT HOLD', dl[0], dl[1], DELBANK),
          '  (N5) %s -- a description with a tool`s word %s of %s drafts, the control first as wanted' % ('HOLDS' if dr[5] == '0' and ctl_e[2] == 'AS WANTED' else 'DOES NOT HOLD', dr[5], dr[1]),
          '  (N6) %s -- after each summary the chain read and the restatement the next two calls: %s' % (CR_N6, CHAIN_READS),
          '  (N7) %s -- the read back %s SAME of %s drafts, DIFFERS %s, each a draft not published' % ('HOLDS' if all_same and all(x['draft'] for x in drafts) else 'DOES NOT HOLD', dr[3], dr[1], dr[4]), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['', '## WHAT THE AUTHOR THEN DOES ((17)(d)), IN PLAIN STEPS, EACH WITH WHAT IT DOES ; THE SEAT PUBLISHES NONE',
          '  1. Sign in at Zenodo. Each address below opens a draft`s own page; a draft is seen by you alone until you publish it.',
          '  2. The order: first the kernels that remain (records 01 to 19, record 13 being public already), then the papers (20 to 38), then the monograph (39). A paper`s record points to the kernels it cites and the monograph`s to all; in this order every link a record makes points to a record already public.',
          '  3. Record 14 (SIDE-lv-conservation at v0.19.0) is now the new version of record 13`s page: its draft below is the one Zenodo made at your press of New version, filled by this act. Publish it with the kernels. b856`s earlier draft for it is deleted, and records 25 and 39 now point to the new one.',
          '  4. On each draft, before you press anything, look at: the title and the version ; the creator (your name and identifier) and the affiliation SIDE Door research laboratory ; the licence ; the files listed ; and THE DESCRIPTION, which on each kernel is the one reticent sentence b858 set. On the kernels with a public record (05, 11, 14, 19) the page says it is a new version of that record.',
          '  5. The Publish button is in the panel at the right of each draft`s page. Pressing it makes the record public, fixes its files and registers its DOI. IT CANNOT BE UNDONE: a published record`s files are fixed for good, and a later change is a new version beside it, never an edit of it.',
          '  6. If anything on a draft looks wrong, do not publish it: leave it a draft and say so to the navigator; a draft can still be mended.',
          '  7. The token: after the last record is published, delete it at Zenodo (your account, Applications, Personal access tokens) and delete the file it is kept in on this machine. No act needs it after that.',
          '  THE DRAFTS, each by its address as it now stands:']
    G += ['    %s %-70s %s%s' % (x['n'], x['t'][:70], x['a'], '  (a new version of its public record)' if x['n'] in ('05', '11', '14', '19') else '') for x in ker + pap + mon]
    G += ['  RECORD 13, PUBLIC: %s' % ([x['a'] for x in addr if x['pub']] or ['NOT READ'])[0]]
    G += ['', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b859 CLOSED AS A RECORD CLOSE: (17)(a) RECORD 13 %s AND %s ; (17)(b) RECORD 14`S NEW DRAFT FOUND %s OF 1, FILLED, READ %s ; RELATIONS SET AGAIN %s IN RECORDS %s, TO THE REPLACED DRAFT LEFT %s ; THE REPLACED DRAFT DELETED %s OF 1 ; (17)(c) READ BACK SAME %s OF %s DRAFTS, DIFFERS %s, A TOOL`S WORD %s, RECORD 13 AS PUBLISHED SAME %s ; NOTHING PUBLISHED BY THE SEAT ; LEDGER LINES %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              r13[0], r13[1], fn[0], fi[3], rl[0], ' AND '.join(RLR) or 'NONE', rl[2], dl[0], dr[3], dr[1], dr[4], dr[5], dr[7], len(lo.get('rows', [])), run_h, CEIL_H)]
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
