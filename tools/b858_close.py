# -*- coding: utf-8 -*-
"""tools/b858_close.py -- b858, (R468)(2): THE RECORD CLOSE, AND THE COUNT OF (10).
b858's own: carried from tools/b857_close.py by the standing carry (data/b858_carry_close.txt) and set at component 5 ((R468)(2)(he)):
b857's closing() read the banks of its folders, its trial, its drafts made and its monograph's relations, and this act makes no draft;
its helpers are kept (the waits from the session file, each counted once and set apart; the read-backs of each commit against its remote's
main; the act root; the screens of the page) and the scans() route is b835's unchanged. closing() is set to this act: the count of (10)
one disposition each, from the banks of step zero, of (17)(a) (data/b858_names.txt, data/b858_drafts_files_*.txt), of (17)(b)
(data/b858_pages.txt, data/b858_drafts_mitid.txt, data/b858_drafts_licences.txt), of (17)(c) (data/b858_drafts_relations.txt), of (17)(d)
(data/b858_drafts.txt) and of (9) (data/b858_ledgerlines.json); the expectations N1 to N7, each read on its own; the author's steps of
(17)(f); the root of (14).
  python -X utf8 -u tools/b858_close.py scans dry|bank
  python -X utf8 -u tools/b858_close.py closing dry|write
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
import b858_worklist as K   # noqa: E402
import b855_keys as KT      # noqa: E402  (its identifiers alone, for the scans' planted control; no keys tool at this act ; b857's close read b855's, the carry's shift set back)
import b790_close as C      # noqa: E402

ACT = 'b858'
NL = '\n'
OPENING = '2026-12-27T00:59:26Z'        # ### b858: the opening row, step 1 (relay 4c36870e)
SCANS = 'b858_close_scans'
CLOSING = 'b858_closing.txt'
HOOK_BANK = 'data/b858_hook_refusals.txt'
GATED_AT = 'f35f3f15'   # ### b858: the gated repository's main at the act's start, which takes nothing at this act ((6), (15))
ROOT_HEADER = 'Next act'
TOKEN_HEADER = 'Token'
PARTS = ('39', '20_24', '25_29', '30_34', '35_38')
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b858_relay_push-b858-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP)) if os.path.isfile(os.path.join(D, RELAY_CAP)) else []
C.QKEYS = {ROOT_HEADER: []}

NOT_TAKEN = (
    'The publishing of any record, which is the author`s own press at each ; any paper, any key and any gate ; any kernel or tag of this programme`s own ; any build of a module or call of a toolchain ; the banks of the records, which stand as b855 made them ((12), (16)).',
    'WHAT (R467)(12) AND (R465)(12) NAME AS LEFT stands as written there (data/b857_ferry.txt, data/b855_ferry.txt), carried by this line ((12)).',
)
LEFT = (
    'FOR EACH KERNEL`S NEXT TAG: a licence file in each of the fourteen kernels that hold none, of the licence (17)(b) set on its record, the MIT licence ((12)).',
    'FOR A PAPERS ACT AFTER THE DEPOSIT, on the author`s word: whether A Place to Stand`s file inside the gate keeps its two marks, and whether the nineteen take a line for the author`s name inside the gate as the monograph has one ((12)).',
    'AFTER THE AUTHOR PUBLISHES: a read back of each published record against its folder and against the table of deposited beside pushed, an act of its own on the author`s word ((12)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` push capture read masked (the host scan) before its stage'),
    ('over the ceiling', 'the defaults of (3)(c)', None),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop ; the write of (17)(a) that stopped at a backup path was the tool`s own exit, mended and run again whole (defects (f))'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'NOT USED'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('the token that is not in its place', '(17)(e): the mends NOT MADE, the steps to the author', 'NOT USED: the token FOUND IN ITS PLACE at step zero'),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = ('the boundaries of the act (tools/standing/chain.py read), each with the call that followed it: :24878 (01:05:57Z) a listing, '
               'defect (a) ; :25727 (01:40:42Z) the chain read, the restatement after it ; :26953 (03:03:33Z, component 5, after the scans bank) the chain read, the restatement after it ; THE RULE HELD AT 2 OF 3')   # ### b858: set at the close from data/b858_defects.txt; a later boundary is added there


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R468)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b858_close.py scans)' % (ACT, C.utc()), '',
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
    price = jl0('b858_price.json', {})
    CEIL_H = float(price.get('ceiling_taken_h', 4.0))
    CLOSE_BY_H = float(price.get('begin_close_h', CEIL_H))
    A_BY_H = float(price.get('a_by_h', 1.0))
    ev = tagged(('b858_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b858_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b858_steps.json')['rows']
    first = lambda ph: [r['at'] for r in steps if r.get('phase') == ph]
    sz, c1, c5 = first('step zero'), first('component 1'), first('component 5')
    stepzero_end = sz[-1] if sz else OPENING
    begun = c5[0] if c5 else now
    rw = ([w for w in W if w['header'] == ROOT_HEADER] or [None])[-1]
    wait_s = lambda w: (w['wait'] or 0.0) if w else 0.0
    apart = wait_s(rw)
    run_h = C.hours(OPENING, now) - apart / 3600.0
    close_h = C.hours(OPENING, begun)
    close_kept = close_h <= CLOSE_BY_H
    A_AT = '2026-12-27T01:53:48Z'   # ### the write of (17)(a) begun (data/b858_events.txt (14))
    a_h = C.hours(OPENING, A_AT)
    NB = C.rd('b858_names.txt')
    nm = one(r'\(17\)\(a\): DEPOSIT COPIES SET (\d+) OF 20 \(THE MONOGRAPH`S FOUR LINES AND THE TWO LINES IN EACH OF THE NINETEEN\), NOT SET (\d+) ; PRINTABLE COPIES MADE (\d+), NOT MADE (\d+) ; THE COMPANIONS` COPIES REPLACED AND EQUAL (\d+) OF (\d+) ;', NB, 'the names')
    NL_ = NB.split(NL)
    recs = []
    for i, l in enumerate(NL_):
        m = re.match(r'^### record (\d\d), (\S+)$', l)
        if m:
            blk = NL_[i + 1:i + 7]
            dep = [x for x in blk if x.startswith('  the deposit copy: ')]
            pc = [x for x in blk if x.startswith('  THE PRINTABLE COPY ')]
            rd_ = [x for x in blk if x.startswith('    THE READ: ')]
            set_ = 'SET' if dep and 'NOT CHANGED' not in dep[0] and 'NOT SET' not in dep[0] else 'NOT SET'
            at = re.search(r'ADDED after it, at :(\d+) and :(\d+)', dep[0]) if dep else None
            lab = re.search(r'the laboratory`s line :(\d+)', dep[0]) if dep else None
            made = 'MADE' if pc and ': MADE ' in pc[0] else 'NOT MADE WITH ITS CAUSE'
            name = 'PRESENT' if rd_ and 'the name on its opening page PRESENT' in rd_[0] else 'ABSENT'
            pages = re.search(r'; (\d+) pages \(the copy it replaces (\d+)\)', pc[0]) if pc else None
            recs.append(dict(n=m.group(1), f=m.group(2), set=set_, lab=lab.group(1) if lab else None, at=at.groups() if at else None,
                             made=made, name=name, read=rd_[0][len('    THE READ: '):] if rd_ else 'NOT READ', pages=pages.groups() if pages else None))
    comp = [l for l in NL_ if 'EQUAL BY ITS BYTES TO THE FILE OF RECORD' in l]
    fl = [one(r'\(17\)\(a\) THE DRAFTS` FILES: DRAFTS (\d+) ; READ SAME (\d+) ; NOT AS WANTED (\d+) ;', C.rd('b858_drafts_files_%s.txt' % k), 'the drafts` files %s' % k) for k in PARTS]
    FL = [l for k in PARTS for l in lines_of('b858_drafts_files_%s.txt' % k) if re.match(r'^  \d\d: files replaced or sent', l)]
    pg = one(r'\(17\)\(b\) IN THE PAGE TEXTS: SET (\d+), THE KERNELS WITH A LICENCE FILE READ AND NOT CHANGED (\d+) ; \(17\)\(c\): THE SENTENCE ADDED (\d+) ;', C.rd('b858_pages.txt'), 'the page texts')
    mi = one(r'THE MIT LICENCE`S ID AS THE DRAFTS THAT CARRY IT READ: (\S+)\.\*\*', C.rd('b858_drafts_mitid.txt'), 'the MIT id')
    lc = one(r'\(17\)\(b\): KERNEL DRAFTS WITH NO LICENCE FILE (\d+) ; THE LICENCE SET AND READ SAME (\d+) ; NOT AS WANTED (\d+) ;', C.rd('b858_drafts_licences.txt'), 'the licences')
    LC = [l for l in lines_of('b858_drafts_licences.txt') if re.match(r'^  \d\d: the licence set ', l)]
    rl = one(r'THE RELATIONS: DRAFTS (\d+) SET, NOT SET (\d+) ; RELATIONS (\d+), TO SIDE-kernel`S RECORD FROM THE ROWS AT v1\.12 (\d+) ; LEFT OUT (\d+) ; THE SENTENCE SET ;', C.rd('b858_drafts_relations.txt'), 'the relations')
    sent = 'SET' if any(l.startswith('  11: SIDE-kernel`s description set from its page text with the sentence of (17)(c), status 200') for l in lines_of('b858_drafts_relations.txt')) else 'NOT SET'
    DT = C.rd('b858_drafts.txt')
    dr = one(r'\(17\)\(d\): RECORDS (\d+) ; DRAFTS READ (\d+), NOT READ (\d+) ; READ BACK SAME (\d+), DIFFERS (\d+) ; THE LICENCE AT ZENODO`S DEFAULT (\d+) ; EACH A DRAFT NOT PUBLISHED ; BESIDE b857`S BANK: LINES SAME (\d+), CHANGED (\d+), NEW (\d+) ;', DT, 'the read back')
    lo = jl0('b858_ledgerlines.json', {})
    mask_foot = foot_with('b858_hook_mask_control.txt', 'THE TWO CONTROLS')
    DR = DT.split(NL)
    addr = []
    for i, l in enumerate(DR):
        m = re.match(r'^### record (\d\d), (.*)$', l)
        if m:
            a = re.search(r'the draft`s address: (\S+) ;', DR[i + 1]) if i + 1 < len(DR) else None
            rb = [x for x in DR[i:i + 30] if x.startswith('  READ BACK: ')]
            st = [x for x in DR[i:i + 30] if x.startswith('  the state: ')]
            addr.append((m.group(1), m.group(2), a.group(1) if a else 'NOT READ', rb[0][13:17] if rb else 'NOT READ',
                         'A DRAFT NOT PUBLISHED' in (st[0] if st else '')))
    pp_commits = [x for x in C.gout(K.PP, 'log', '--format=%h', '%s..HEAD' % K.PRE_PP).split() if x]
    all3 = nm[0] == '20' and nm[3] == '0' and lc[1] == '14' and rl[3] == '18' and rl[4] == '0' and sent == 'SET'
    all_same = dr[3] == '39' and dr[4] == '0'
    recommended = ('the author reads the drafts and publishes each by the author`s own press, in the order this page gives, and a ruling follows '
                   'for the read back of what is published (recommended where each of the three mends is made and the thirty-nine read SAME, (14))') if all3 and all_same else (
                   'a short act for what this act carries, a mend not made or a DIFFERS of the read back, under its own ruling (recommended where one stands, (14))')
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
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 458da00a): amendment row 1 ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b858-preroot in the relay and the papers, each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R468)`s words, the W list banked from them'),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers in the scratch folder ; the folders in b857`s lasting place outside every repository'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push, in each capture ; the first relay push refused by it three times until the step rows were committed alone (defects (e)) ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED: read by the one-call tool at each commit, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, pushed and read back' % (', '.join(reversed(pp_commits)) or 'NONE')),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 458da00a), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d)'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST', 'as (R397)(2)(m)'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper to the gate ((6))'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: each mend of a tool a forward commit before its next run (c7de711d, 27e37db8) ; no pushed commit rewritten'),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question composed and banked before it was put (data/b858_put_<n>.json)'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS', 'KEPT at each tool run'),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m)'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R468)(2)(hf)'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'USED for (17)(a) alone: each file a draft took again removed from it before the new one was sent, 47 files in 20 drafts ; no draft deleted, no branch deleted'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: whole at %s and pushed at 01:53:28Z, before component 1`s first write (01:53:48Z)' % stepzero_end[11:]),
        ('(R468)(2)(he)', 'THE TOOLS', 'USED: the tool of the folders, the drafts tool with its door and its search, the ledger-lines tool and the close, carried by the standing carry under this act`s name, each committed before its run, the two last set at component 5 ; NOT RUN, each not carried: the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool'),
        ('(R468)(2)(hf)', 'THE PARTS BY (2)(af)', 'USED: the monograph`s files, the nineteen in four parts (20 to 24, 25 to 29, 30 to 34, 35 to 38), the licences, the relations, the read back, each with its bank committed, its step row and the relay pushed and read back before the next ; no summary met within a part'),
        ('(R468)(2)(hg)', 'THE REPEATS RESTATED ; THE ROOT BEFORE THE PAGE', 'USED: restated after the summaries at :25727 and :26953 ; the root`s question put through the composer before this page ; each summary with the call that followed it printed (data/b858_defects.txt)'),
        ('(R468)(3)(f)', 'THE HOOK, ITS TWO CONTROLS', 'USED at step zero: %s (data/b858_hook_mask_control.txt)' % ('AS WANTED' if 'AS WANTED' in mask_foot and 'NOT AS WANTED' not in mask_foot else 'NOT AS WANTED')),
    )
    waits_line = ' ; '.join('%s asked %s, answered %s, %s' % (w['header'], (w['ask'] or 'NOT ASKED')[11:], (w['end'] or 'NONE')[11:],
                                                             '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-') for w in W) or 'NONE'
    mono = [r for r in recs if r['n'] == '39']
    nine = [r for r in recs if r['n'] != '39']
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R468)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b858_close.py closing)' % (ACT, now), '',
         '### The ruling (R468), one file: the ruling with its ferry and its texts, 55,247 bytes, sha256 0101ab27a251a67f (data/b858_ferry.txt ; its texts data/b858_texts.txt) ; '
         'no part 2 ; two pages for (17)(a), A_Place_to_Stand_v7_39_PAGE_FOR_THE_PRINTABLE_COPY.html 413,924 bytes, sha256 7bab0ec05f6af396, and '
         'THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_20_PAGE_FOR_THE_PRINTABLE_COPY.html 60,084 bytes, sha256 581e8a7512c28ac1, each found at its digest and banked in no repository.',
         '### The opening row relay 4c36870e at %s ; the ceiling %.2f h by (3)(b), to %s, the root`s wait apart ; (17)(a) by hour %.2f, %s ; the close priced to begin by hour %.2f, %s.' % (
             OPENING, CEIL_H, at_h(CEIL_H)[11:], A_BY_H, at_h(A_BY_H)[11:], CLOSE_BY_H, at_h(CLOSE_BY_H)[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the waits set apart ; PAUSED 0.00.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS: step zero whole at %s (hour %.2f) ; (17)(a) begun at %s (hour %.2f), %s ; component 1 committed from %s ; the close begun at %s (hour %.2f), %s.' % (
             stepzero_end[11:], C.hours(OPENING, stepzero_end), A_AT[11:], a_h, 'KEPT' if a_h <= A_BY_H else 'PASSED', c1[0][11:] if c1 else 'NONE',
             begun[11:], close_h, 'KEPT' if close_kept else 'PASSED'),
         '### THE WAITS, EACH COUNTED ONCE AND SET APART: %s' % waits_line, '',
         '## (1) b857 AT ITS WEIGHT AND THE CORRIGENDUM (data/b858_corrigendum.txt)', '  ' + foot0('b858_corrigendum.txt'), '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE LEFTOVERS OF b857 BY (1): its last push capture, its bank hashes and the appends to this act`s scan bank, each TAKEN at the opening row (relay 4c36870e)',
         '  THE PAGES OF THE DELIVERY: each FOUND AT ITS DIGEST ; A Place to Stand`s holds each mark twice, The Instructions` each once (N1)',
         '  THE TOKEN: FOUND IN ITS PLACE, no character of it read by the seat or printed',
         '  THE SEARCH OF THE DRAFTS TOOL FOR A CALL THAT NAMES AN ACTION ((2)(he)): CALLS 15, A CALL THAT NAMES AN ACTION 0, A STRING THAT NAMES ONE 0, the planted call found ; the door refusing every action, its three controls as wanted',
         '  THE MONOGRAPH`S DEPOSIT COPY, THE FOUR LINES ((17)(a)): %s' % ('; '.join(':%s SET' % x for x in ('9', '10', '2373', '2374')) if mono and mono[0]['set'] == 'SET' else 'NOT SET'),
         '  THE NINETEEN, THE TWO LINES EACH ((17)(a)), by the line they follow: ' + ' ; '.join('%s ADDED after :%s' % (r['n'], int(r['lab']) + 1) if r['set'] == 'SET' else '%s NOT ADDED' % r['n'] for r in nine),
         '  THE TWENTY PRINTABLE COPIES ((17)(a)), each by Microsoft Edge in its headless print mode, no page header and no page footer, and its read:']
    G += ['    %s %s: %s, %s pages (the copy it replaces %s) ; %s' % (r['n'], r['f'][:-3] + '.pdf', r['made'], *(r['pages'] or ('-', '-')), r['read']) for r in recs]
    G += ['  THE COMPANIONS` COPIES IN THE MONOGRAPH`S FOLDER: %d of %s EQUAL BY THEIR BYTES to the file of their paper`s own folder' % (len(comp), nm[5]),
          '  THE TWENTY DRAFTS OF PAPERS, THEIR FILES REPLACED ((17)(a), data/b858_drafts_files_*.txt): %d of %d read SAME ; ' % (sum(int(x[1]) for x in fl), sum(int(x[0]) for x in fl))
          + ' ; '.join(l.strip() for l in FL),
          '  THE FOURTEEN DRAFTS OF KERNELS, THE LICENCE ((17)(b), data/b858_drafts_licences.txt): the MIT id read as %s from the drafts that carry it ; ' % mi
          + ' ; '.join(l.strip() for l in LC) + ' ; the five with a licence file read and not changed (%s) ; the page texts set alike (%s)' % (pg[1], pg[0]),
          '  THE DESCRIPTION OF SIDE-kernel`S DRAFT, ITS SENTENCE ((17)(c)): ADDED (the page text %s, the draft %s)' % ('SET' if pg[2] == '1' else 'NOT SET', sent),
          '  THE EIGHTEEN RELATIONS ((17)(c), data/b858_drafts_relations.txt): %s SET of 18, %s left out ; %s relations on %s drafts in all' % (rl[3], rl[4], rl[2], rl[0]),
          '  THE READ BACK OF THE THIRTY-NINE ((17)(d), data/b858_drafts.txt): ' + foot0('b858_drafts.txt'),
          '    each, files and fields, and its state: ' + ' ; '.join('%s %s%s' % (n, s, '' if p else ' NOT A DRAFT') for n, _t, _a, s, p in addr),
          '  THIS ACT`S LEDGER LINE ((9)): %s' % (' ; '.join('[%s] ENTERED, OPEN_TRAILS.md :%d' % (r['key'], r['ot_line']) for r in lo.get('rows', [])) or 'NOT ENTERED: ' + foot0('b858_ledgerlines.txt')),
          '  NO LINE OF ERRATA, NO REGISTRY ROW, NO LINE OF FINDINGS ((9)): none written at this act',
          '  THE CORRIGENDUM LINES (mb) TO (mf): ENTERED in data/b858_corrigendum.txt, as (1) above',
          '  THE ENTRIES OF [W]: banked at data/b858_author_words.txt before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b858_writes_after_lock.txt, banked at step zero',
          '  THE TOOLS NAMED NOT RUN ((2)(he)): the keys tool, the registry tool, the builder, the re-pin reader, the gate read, the entry tool, the tool for ERRATA, the records tool -- NOT RUN',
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
          '  events %d (data/b858_events.txt) ; defects %d (data/b858_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'NONE'),
          '  the misses: data/b858_misses.txt', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) HOLDS -- each page found at its digest ; A Place to Stand`s holds each mark twice and The Instructions` each once',
          '  (N2) %s -- Microsoft Edge on the host prints each page ; printable copies made %s of 20, not made %s ; a mark standing in none ; the name PRESENT on the opening page of %d of 20 ; the pages counted 107 against 118 and 14 against 16 for the two from the delivery, as (N2) foresees' % (
              'HOLDS' if nm[2] == '20' and sum(1 for r in recs if r['name'] == 'PRESENT') == 20 else 'DOES NOT HOLD', nm[2], nm[3], sum(1 for r in recs if r['name'] == 'PRESENT')),
          '  (N3) %s -- each of the nineteen holds its laboratory`s line once with an empty line after it (%d of 19 set) ; the twenty drafts of papers take their files and read SAME (%d of 20)' % (
              'HOLDS' if sum(1 for r in nine if r['set'] == 'SET') == 19 and sum(int(x[1]) for x in fl) == 20 else 'DOES NOT HOLD', sum(1 for r in nine if r['set'] == 'SET'), sum(int(x[1]) for x in fl)),
          '  (N4) %s -- the licence taken by %s of 14 drafts' % ('HOLDS' if lc[1] == '14' else 'DOES NOT HOLD', lc[1]),
          '  (N5) %s -- %s of 18 relations set, %s left out' % ('HOLDS' if rl[3] == '18' and rl[4] == '0' else 'DOES NOT HOLD', rl[3], rl[4]),
          '  (N6) DOES NOT HOLD -- after each summary the chain read and the restatement the next two calls: %s' % CHAIN_READS,
          '  (N7) %s -- the read back %s SAME of %s, DIFFERS %s, each a draft not published' % ('HOLDS' if all_same and all(p for *_x, p in addr) else 'DOES NOT HOLD', dr[3], dr[0], dr[4]), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE'] + ['  ' + x for x in LEFT]
    G += ['', '## WHAT THE AUTHOR THEN DOES ((17)(f)), IN PLAIN STEPS, EACH WITH WHAT IT DOES ; THE SEAT PUBLISHES NONE',
          '  1. Sign in at Zenodo. The addresses below open each draft`s own page; a draft is seen by you alone until you publish it.',
          '  2. Go in this order: the nineteen kernels (records 01 to 19), then the nineteen papers (20 to 38), then the monograph (39). The kernels go first because each paper`s record points to the kernels it cites, and the monograph last because it points to all of them; publishing in this order means every link a record makes points to a record that is already public.',
          '  3. On each draft, before you press anything, look at: the title and the version; the creator (your name and identifier) and the affiliation SIDE Door research laboratory; the licence (MIT on each kernel but SIDE-explicit-formula, which carries Apache 2.0 ; the papers as their page gives) ; the files listed, against the names below ; for a paper, open its PDF and see your name and identifier under the laboratory`s line on its first page ; for SIDE-kernel, the last sentence of its description, on v1.13 beside v1.12.',
          '  4. The Publish button is in the panel at the right of each draft`s page, below Save draft and Preview. Pressing it makes the record public, fixes its files and registers its DOI. IT CANNOT BE UNDONE: a published record`s files are fixed for good, and a later change is a new version beside it, never an edit of it.',
          '  5. If anything on a draft looks wrong, do not publish it: leave it as a draft and say so to the navigator; a draft can still be mended.',
          '  6. After the last record is published, delete the token at Zenodo (your account, Applications, Personal access tokens) and the file it is kept in on this machine; an act that touches the records again asks for a new one.']
    G += ['  %s %-70s %s' % (n, t[:70], a) for n, t, a, _s, _p in addr]
    G += ['', '## THE ROOT ((14))', '  recommended: %s' % recommended, '  the root`s answer: %s' % root_line, '  the act root: ' + act_root(), '',
          '### ### **b858 CLOSED AS A RECORD CLOSE: (17)(a) DEPOSIT COPIES SET %s OF 20, PRINTABLE COPIES MADE %s, DRAFTS OF PAPERS SAME %d OF 20 ; (17)(b) LICENCES SET %s OF 14 ; (17)(c) RELATIONS SET %s OF 18, THE SENTENCE %s ; (17)(d) READ BACK SAME %s OF %s, DIFFERS %s ; NOTHING PUBLISHED ; LEDGER LINES %d ; THE PAGE AT HOUR %.2f OF %.2f WITH THE WAITS APART.**' % (
              nm[0], nm[2], sum(int(x[1]) for x in fl), lc[1], rl[3], sent, dr[3], dr[0], dr[4], len(lo.get('rows', [])), run_h, CEIL_H)]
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
