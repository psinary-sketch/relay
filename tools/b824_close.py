# -*- coding: utf-8 -*-
"""tools/b824_close.py -- b824, (R434)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

Written whole for this act by the Write tool in b823's form (tools/b823_close.py): b790's close (tools/b790_close.py) read as a module, its
helpers and its scan arms used unchanged in what they read, with its act-level names set to this act's at import. The scans() route is
b823's unchanged, its words (R434). The closing page is this act's own: (R434)(10)'s count read from the banks of (4) to (7) and (9), each
from its json or its foot line, none typed; the questions, their answers and waits read from the transcript and the composer's banks
(C.waits()); the hours paused 0, no pause asked. Committed before any run.

  python -X utf8 -u tools/b824_close.py scans dry|bank
  python -X utf8 -u tools/b824_close.py closing dry|write
"""
import io
import json
import os
import re
import subprocess
import sys
import time
from collections import OrderedDict

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b824_worklist as K   # noqa: E402
import b824_plan as PL      # noqa: E402  (the identifiers, for the planted control: KT is the plan's keys module)
import b790_close as C      # noqa: E402

ACT = 'b824'
NL = '\n'
OPENING = '2026-12-17T00:45:22Z'        # ### the opening row, step 1 (relay f3b954fb)
CEILING_END = '2026-12-17T04:45:22Z'    # ### 4.00 h by (3)(a), the root's wait apart (data/b824_price.txt)
LAST_TABLE_BY, CLOSE_BY = '2026-12-17T03:45:22Z', '2026-12-17T04:06:22Z'   # ### data/b824_price.txt: hours 3.00 and 3.35
SCANS = 'b824_close_scans'
CLOSING = 'b824_closing.txt'
HOOK_BANK = 'data/b824_hook_refusals.txt'
GATED_AT = '2dd3b097'   # ### the gated repository's main at the act's start ((R434)'s scope read); the act writes nothing there
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, PL.KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.PP = K.PP
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
CAP_RX = r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)'
RELAY_CAP = 'b824_relay_push-b824-preroot_push_out.txt'
PP_CAP = 'b824_PLACE-papers_push-b824-preroot_push_out.txt'
C.push_captures = lambda: re.findall(CAP_RX, C.rd(RELAY_CAP))
C.QKEYS = {ROOT_HEADER: []}

NOT_TAKEN = (
    'Any record at Zenodo, its draft, its identifier or its files ((12)) ; nothing deposited, no identifier reserved, no file sent.',
    'The text a reader meets on each record`s page and on the community`s page beyond the paper`s own summary, which waits on several readers` separate '
    'reads of the gated set and their comparison ([W4], (12)).',
    'Any edition of a paper ; any kernel, tag, build or print ((12), (15)).',
    'The path of a host in the relay`s history, which (6)(e) locates and no clause changes ((12)).',
    'What (R425)(7), (R426)(7), (R427)(12), (R430)(12), (R431)(12), (R432)(12) and (R433)(12) name as not taken up, each as it says there ((12)).',
)
LEFT = (
    'To the navigator`s seat: each cell NOT READ (the README head lines of SIDE-fano-darkness and SIDE-li-map, neither tree holding a README at its tag) ; '
    'each DIFFERS of (6)(a): NONE ; each ABSENT of (4)(b) and (6)(b): NONE ; each hit of (6)(c): in seven kernel trees, none in a paper, a file it calls for, '
    'ERRATA.md or the list, each by file, line and kind in data/b824_checks.txt ; and the matters with the author`s answers as they come.',
    'To the author`s read: the banks of (4) to (7), data/b824_records.txt, data/b824_relations.txt and data/b824_checks.txt, with the two figures for the '
    'author`s read at (Q1) and (Q5) and the two matters the seat added.',
    'To the author`s word: each deposit ([W5]) ; the path of a host in the relay`s history, and the tree that holds the host`s own folder by name today ((Q5)).',
    'To the act that opens the records, under its own ruling and on the author`s word for it: the order of (5)(b) as the author leaves it.',
    'THE CONTENT OF THE WAVE`S PAPERS AFTER THIS ACT: the papers inside the gate change after it by a short papers act for what this act`s checks carry alone, '
    'and research that comes after is collected apart under the author`s rubric for work after this wave, until the author says otherwise.',
    'To later Lean acts and to the next act that edits tools: what b818`s to b823`s closings leave to each, as they say there ; and from this act: the plan '
    'tool`s scan of four slots read against five identifiers (events (22)), the history`s path named in the words "the host" (events (23)), and the mended '
    'records tool run before its commit (defects (a)).',
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', None),
    ('the papers` captures', 'staged after a masked read', 'USED: each push capture read masked by the Read tool before its add'),
    ('over the ceiling', 'the order of (3)(c)', None),
    ('a page of Zenodo that does not answer', 'NOT READ with its cause, no other route', 'NOT USED: each page read answered HTTP 200'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop ; the word not given again'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED: the card`s ritual NOT CLEAR after the summaries of :69735, :70339 and :71593, '
     'the restatement NOT FOUND, each entered as an event (events (16), (20), (26)), the act going on'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: no NOT CLEAR named [U3]'),
    ('the host`s restart flag', 'an event, the act going on ([W6])', 'NOT USED: the flag read at each commit, none set'),
)
CHAIN_READS = ':69076, :69735 and :70339, the next call each time ; at :71593 the second call, the composer`s usage printed first (defects (b))'


def done_captures(name):
    t = C.rd(name) if os.path.isfile(os.path.join(D, name)) else ''
    out = []
    for blk in t.split('push_gated: capture on -> ')[1:]:
        m = re.match(r'\S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', blk)
        if m and 'push_gated: DONE' in blk:
            out.append(m.group(1))
    return out


def pushchecks(name):
    t = C.rd(name) if os.path.isfile(os.path.join(D, name)) else ''
    return t.count('pushcheck CLEAR'), len(re.findall(r'\(pushcheck exit \d+\)', t)), len(done_captures(name))


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R434)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b824_close.py scans)' % (ACT, C.utc()), '',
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


def deletions(f):
    out = C.gout(K.PP, 'diff', '--numstat', K.PRE_PP, 'HEAD', '--', f).split()
    return (int(out[0]), int(out[1])) if len(out) >= 2 and out[0].isdigit() else (0, 0)


def act_root():
    r = [l for l in lines_of('act_roots.txt') if re.match(r'^\S*\s*%s\b' % ACT, l) or (' %s ' % ACT) in l[:40]]
    return r[-1].strip() if r else 'NOT YET MADE'


def feet(name):
    return [l for l in lines_of(name) if l.startswith('### ###')]


def foot_with(name, needle):
    f = [l for l in feet(name) if needle in l]
    return f[-1] if f else 'NO LINE WITH %s IN data/%s' % (needle, name)


def typed_root_answer():
    L = lines_of('b824_author_answers.txt')
    at = [i for i, l in enumerate(L) if l.startswith('### PROMPT') and ('(%s)' % ROOT_HEADER) in l]
    if not at:
        return None, None
    msgs = [re.match(r'^### THE AUTHOR`S MESSAGE \(transcript line (\d+)\), verbatim: (.*)$', l) for l in L[at[-1]:]]
    msgs = [m for m in msgs if m and not m.group(2).startswith('[Request interrupted')]
    if not msgs:
        return None, None
    n, text = int(msgs[-1].group(1)), msgs[-1].group(2).strip()
    tline = ''
    with io.open(C.transcripts()[0], encoding='utf-8', errors='replace') as fh:
        for i, raw in enumerate(fh, 1):
            if i == n:
                tline = raw
                break
    m = re.search(r'"timestamp":\s*"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?Z)"', tline)
    return text, (m.group(1) if m else None)


def jl(name):
    return json.load(io.open(os.path.join(D, name), encoding='utf-8'))


def step_at(needle):
    """the time of the step row whose subject holds the needle (the first), or None"""
    for r in C.jl('b824_steps.json')['rows']:
        if needle in r.get('subject', ''):
            return r['at']
    return None


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    for w in W:
        if w['header'] == ROOT_HEADER and not w['answer']:
            ta, tt = typed_root_answer()
            if ta and tt:
                w['answer'], w['end'], w['wait'] = '%s (typed after the call was declined)' % ta, tt, C.secs(w['ask'], tt)
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b824_remote_heads.txt')
    ev = tagged(('b824_events.txt',), r'^    \((\d+)\) ')
    df = tagged(('b824_defects.txt',), r'^    \(([a-z]+)\) ')
    steps = C.jl('b824_steps.json')['rows']
    sz = [r['at'] for r in steps if r.get('phase') == 'step zero']
    stepzero_end = sz[-1] if sz else OPENING
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rw = rootw[-1] if rootw else None
    rans = rw['answer'] if rw else None
    asked = [a for a in A if a['headers']]
    qasked = [a for a in asked if ROOT_HEADER not in a['headers']]
    nq = sum(len(a['headers']) for a in qasked)
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    rh_commits = [r['commit'][:8] for r in C.jl('b824_steps.json')['rows'] if 'the remote heads read after the act-root push' in r.get('subject', '')]
    led = [(f,) + deletions(f) for f in ('REGISTRY.md', 'OPEN_TRAILS.md', 'BIBLIOGRAPHY.md', 'FINDINGS.md', 'ERRATA.md')]
    wait = rw['wait'] if rw and rw['wait'] else 0.0
    ask = rw['ask'] if rw else None
    added = C.gout(RELAY, 'log', '--format=%ct %h', '--', 'tools/b824_close.py').split(NL)
    added = [x.split() for x in added if x.strip()]
    begun = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(int(added[-1][0]))) if added else now
    mends = len(added) - 1 if added else 0
    repairs = ['%s %s' % (r['repo'], r['commit'][:8]) for r in steps if re.search(r'records tool mended\b', r.get('subject', ''))]
    KR = jl('b824_records_kernels.json')['rows']
    PR = jl('b824_records_papers.json')['rows']
    MR = jl('b824_records_monograph.json')['row']
    RL = jl('b824_relations.json')
    CK = jl('b824_checks.json')
    llj = jl('b824_ledgerline.json')
    amend = jl('b824_amendments.json')
    n_amend = len(amend.get('rows') or [])
    pcr = OrderedDict((n, pushchecks(f)) for n, f in (('relay', RELAY_CAP), ('papers', PP_CAP)))
    pp_commits = [c[:8] for b in backs if b['repo'] == 'PLACE-papers' for c, _s in b['rows']]
    rlcap, ppcap = done_captures(RELAY_CAP), done_captures(PP_CAP)
    ctl_foot = [l for l in lines_of('b824_records.txt') if l.startswith('### ### **THE RECORDS TOOL`S CONTROLS')]
    fa = foot_with('b824_records.txt', '(4)(a) THE KERNELS')
    fb = foot_with('b824_records.txt', '(4)(b) THE PAPERS')
    fc = foot_with('b824_records.txt', '(4)(c) THE MONOGRAPH')
    fm = foot_with('b824_records.txt', '(7) THE MATTERS')
    r5a = foot_with('b824_relations.txt', '(5)(a) RELATIONS')
    r5b = foot_with('b824_relations.txt', '(5)(b) THE ORDER')
    c6 = dict((k, foot_with('b824_checks.txt', '(6)(%s)' % k)) for k in 'abcde')
    seat = [l.strip() for l in lines_of('b824_records.txt') if re.match(r'^  \(S\d\) THE SEAT`S', l)]
    nsame = sum(1 for r in KR if (r.get('archive') or {}).get('same'))
    ntag = sum(1 for r in KR if r.get('remote_commit') and r['remote_commit'].startswith(r.get('map_commit') or 'x'))
    calls = [(r['title'], c) for r in PR for c in (r.get('calls_for') or [])]
    rel_by = OrderedDict()
    for x in RL['relations']:
        rel_by[(x['what'], x['kind'])] = rel_by.get((x['what'], x['kind']), 0) + 1
    run_h = C.hours(OPENING, now) - wait / 3600.0
    run_to_q = C.hours(OPENING, ask) if ask else C.hours(OPENING, now)
    t_k, t_p, t_m = step_at('the kernels of R434 4 a'), step_at('the papers of R434 4 b'), step_at('the monograph`s new version of R434 4 c') or step_at("the monograph's new version of R434 4 c")
    t_r, t_c, t_q = step_at('the relations and the order of R434 5'), step_at('the checks of R434 6'), step_at('the matters of R434 7')
    t_l = step_at('the ledger line L1 of R434 9')
    clean = CK['equal'] == 20 and CK['differs'] == 0 and not CK['absent'] and CK['paper_hits'] == 0 and CK['file_hits'] == 0 \
        and not any(c.get('present') is False for _t, c in calls)
    case_shown = ('BLOCKS 18 KERNELS, 20 PAPERS AND THE MONOGRAPH`S NEW VERSION ; CELLS NOT READ %d ; (6)(a) EQUAL %d, DIFFERS %d ; (6)(b) PRESENT %d, ABSENT %d ; '
                  '(6)(c) PAPERS WITH A HIT %d, FILES CALLED FOR WITH A HIT %d, ERRATA %s, KERNEL TREES WITH A HIT %d ; (6)(e) THE HOST`S OWN FOLDER IN %d FILES OF THE RELAY`S TREE ; '
                  'MATTERS 7 ANSWERED AHEAD, THE SEAT`S %d' % (
                      sum(r.get('not_read') or 0 for r in KR) + sum(r.get('not_read') or 0 for r in PR) + (MR.get('not_read') or 0), CK['equal'], CK['differs'],
                      CK['present'], len(CK['absent']), CK['paper_hits'], CK['file_hits'], 'A HIT' if CK['errata_hit'] else 'NO HIT', CK['kernel_hits'],
                      len(CK.get('relay_own_files') or []), len(seat)))
    recommended = ('the author`s read of this act`s banks, and after it a ruling written from the author`s answers to the matters' if clean else
                   'a short papers act for what this act`s checks carry, under its own ruling')
    if rw and rw['end'] and rans:
        root_d, root_line = 'NOT USED: the root answered at %s ; read at (14)' % rw['end'][11:], '"%s"' % rans
    else:
        root_d, root_line = 'USED: the root not answered at this page', 'NOT READY at this page: the recommended option by (11), %s' % recommended
    over_d = ('NOT USED: the last table of (4) to (7) committed at %s (hour %.2f), before %s ; the close begun at %s (hour %.2f), before %s' % (
        (t_q or 'NONE')[11:], C.hours(OPENING, t_q) if t_q else -1.0, LAST_TABLE_BY[11:], begun[11:], C.hours(OPENING, begun), CLOSE_BY[11:]))
    defaults = [(a, b, c if c is not None else (root_d if a.startswith('the root') else over_d)) for a, b, c in DEFAULTS]
    clauses = (
        ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay cc001c96): amendment row 1 ; data/b824_remote_heads.txt read in the post-push suite`s place ; no mirror built at this act'),
        ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b824-preroot in the relay and the papers, each moved forward, nothing deleted'),
        ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R434)`s words, the W list banked from them ; amendment rows %d' % n_amend),
        ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the clones and archives in the scratch folder, each removed when its row was written ; nothing written to a tree but the named banks, the act`s tools and the ledger line'),
        ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: ' + ' ; '.join('%s CLEAR %d, REFUSED %d, DONE %d' % (n, a, b, c) for n, (a, b, c) in pcr.items())
         + ' ; a record close takes no lock'),
        ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
        ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
        ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: read by the one-call tool, none set'),
        ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers %s, pushed and read back ; the step rows committed before the push (the first push refused for an uncommitted row, nothing pushed)' % ', '.join(pp_commits)),
        ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'USED at %s ; writes lost 0 at each' % CHAIN_READS),
        ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay cc001c96), straight after the opening row'),
        ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
        ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'as (R397)(2)(m) above'),
        ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper put to the gate'),
        ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the records tool mended forward at %s, each before the run that writes ; this close tool mended forward %d time(s) ; no pushed commit rewritten' % (
            ', '.join(repairs) or 'NONE', mends)),
        ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question put as banked ; no other question'),
        ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'KEPT: the ledger-line tool`s needles each counted in its bank at its dry run, %s' % (
            (re.search(r'CONTROLS (\d+ OF \d+)', C.foot('b824_ledgerline.txt')) or re.search('(.*)', 'UNREAD')).group(1))),
        ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'as (R397)(2)(m) above'),
        ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: no paper`s line quoted in any bank ; this page screened for the figures'),
        ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; the card read at step zero and after each summary ; no letter withdrawn'),
        ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the word not given again'),
        ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED: as (R434)(2)(dk) below'),
        ('(R404)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the push branches moved forward by the one-call tool'),
        ('(R405)(2)(ah)', 'STEP ZERO WHOLE', 'USED: committed by %s and pushed, before component 1' % stepzero_end[11:]),
        ('(R434)(2)(dj)', 'THE TOOLS', 'USED: the plan tool carried as a library (its write routes refused) ; the records tool new, committed before any run at relay b0b4b2b3, its controls planted (a host folder, '
         'an address and an identifier among them, none real), 8 of 8 at its last run ; the keys, registry, gate, entry and re-pin tools not run ; the ledger-line, remote-heads and close tools committed before their runs'),
        ('(R434)(2)(dk)', 'THE PARTS', 'USED: (4)(a) at %s, (4)(b) at %s, (4)(c) at %s, (5) at %s, (6) at %s, (7) at %s, each committed, its step row written, the relay pushed and read back before the next ; '
         '(9) at %s, the papers pushed and read back ; relay captures DONE %d, papers %d' % tuple([(x or 'NONE')[11:] for x in (t_k, t_p, t_m, t_r, t_c, t_q, t_l)] + [len(rlcap), len(ppcap)])),
        ('(R434)(2)(dl)', 'THE REPEATS RESTATED ; THE TURN NOT ENDED AT A RESTATEMENT ; THE ROOT BEFORE THE PAGE', 'USED in the restatement at step zero and after each summary, each followed in the same turn by the next write ; '
         'met again in kind: a tool run before its commit (defects (a)) and the chain read the second call after a summary (defects (b)) ; the root`s question put through the composer before this page'),
    )
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R434)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b824_close.py closing)' % (ACT, now), '',
         '### The ruling (R434), delivered as one file: the ruling with its ferry and its texts, 43,062 bytes, sha256 b51b30b87d6ab53a (data/b824_ferry.txt ; its texts data/b824_texts.txt).',
         '### The opening row relay f3b954fb at %s ; the ceiling 4.00 h by (3)(a), to %s, the root`s wait apart ; the last table begun by %s ; the close priced to begin by %s ;' % (
             OPENING, CEILING_END[11:], LAST_TABLE_BY[11:], CLOSE_BY[11:]),
         '### this page at %s, hour %.2f of the clock, %.2f with the root`s wait set apart.' % (now, C.hours(OPENING, now), run_h),
         '### THE HOURS ((3)(a), (10)): run to the root`s question %.2f ; PAUSED 0.00 (no pause asked) ; step zero whole at %s (hour %.2f) ; the parts committed at %s ; '
         'the close begun at %s (hour %.2f), the commit that added the close tool, before any run of it ; the close`s hour %s.' % (
             run_to_q, stepzero_end[11:], C.hours(OPENING, stepzero_end),
             ', '.join('%s %s (hour %.2f)' % (n, x[11:], C.hours(OPENING, x)) for n, x in (('(4)(a)', t_k), ('(4)(b)', t_p), ('(4)(c)', t_m), ('(5)', t_r), ('(6)', t_c), ('(7)', t_q), ('(9)', t_l)) if x),
             begun[11:], C.hours(OPENING, begun), 'KEPT' if C.ts(begun) <= C.ts(CLOSE_BY) else 'PASSED'),
         '### THE WAITS: the root`s, apart from the ceiling: %s.' % (
             ('asked %s (hour %.2f), answered %s, %.0f s (%.2f h)' % (rw['ask'][11:], C.hours(OPENING, rw['ask']), rw['end'][11:], wait, wait / 3600.0))
             if rw and rw['ask'] and rw['end'] else ('asked %s, NOT ANSWERED at this page' % rw['ask'][11:] if rw and rw['ask'] else 'NOT ASKED at this page')), '',
         '## (1) b823 AT ITS WEIGHT AND THE CORRIGENDUM (data/b824_corrigendum.txt)', '  ' + C.foot('b824_corrigendum.txt'),
         '  the line (gc) entered in this act`s corrigendum bank, as its banks read it, with corrigenda row (141) ; in no ledger of the papers ; open to the author`s strike ; '
         'b823`s leftovers committed at relay fb01823e and 20afb4af (events (3))', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT',
         '  THE RECORDS TOOL`S CONTROLS, run before each part: ' + (ctl_foot[-1] if ctl_foot else 'UNREAD') + ' (seven at the first parts, eight from (6) on, the forms of a host folder added)',
         '  THE BLOCKS OF (4):',
         '    ' + fa, '    ' + fb, '    ' + fc,
         '    the cells NOT READ by block: %s ; every other block 0' % (' ; '.join('%s %d' % (r['kernel'], r['not_read']) for r in KR if r.get('not_read')) or 'NONE'),
         '  THE ARCHIVES, EACH THE SAME AT TWO MAKINGS OR NOT: the same %d of %d ; the tags at the remote naming the map`s commit %d of %d' % (nsame, len(KR), ntag, len(KR))]
    G += ['    %s %s: %s, %s bytes, md5 %s, %s' % (r['kernel'], r.get('tag'), (r.get('archive') or {}).get('name', 'NOT READ'), (r.get('archive') or {}).get('size', '-'),
                                               (r.get('archive') or {}).get('md5', '-'), 'THE SAME' if (r.get('archive') or {}).get('same') else 'NOT THE SAME OR NOT READ') for r in KR]
    G += ['  THE FILES A PAPER CALLS FOR, EACH PRESENT OR ABSENT: %d' % len(calls)]
    G += ['    %s :%d %s -- %s' % (t, c['line'], c['path'], 'PRESENT' if c['present'] else ('ABSENT' if c['present'] is False else 'NOT READ')) for t, c in calls]
    G += ['  THE FILES OF THE NEWEST PUBLIC VERSION, EACH WITH ITS READING: %d' % len(MR.get('public_files') or [])]
    G += ['    %s -- %s%s' % (p['key'], p['reading'], (' ' + p['by']) if p.get('by') else '') for p in MR.get('public_files') or []]
    G += ['  THE RELATIONS BY KIND AND COUNT: ' + r5a]
    G += ['    %s, %s: %d' % (w, k, n) for (w, k), n in rel_by.items()]
    G += ['  THE ORDER OF OPENING: ' + r5b]
    G += ['  THE CHECKS OF (6):'] + ['    ' + c6[k] for k in 'abcde']
    G += ['  THE MATTERS: ' + fm] + ['    ' + s for s in seat]
    G += ['  THE LEDGER LINE [L1]: ENTERED at OPEN_TRAILS :%s, papers %s -- %s' % (llj['ot_line'], ', '.join(pp_commits) or 'NONE', C.foot('b824_ledgerline.txt')),
          '  THE LINES OF ERRATA AND THE ROWS OF REGISTRY: NONE WRITTEN ((9))',
          '  THE CORRIGENDUM LINE (gc): ENTERED, as (1) above',
          '  THE ENTRIES OF [W]: [W1] to [W8] BANKED at data/b824_author_words.txt :3 to :10 by tools/standing/append.py at 00:44:50Z, before any clause resting on one ; none struck ; '
          '[W6] read for the restart flag, none set ; [W7] read at (7) ; [W8] no part of this act, the seat ran no reader',
          '  THE LIST OF (3)(d): data/b824_writes_after_lock.txt, banked at step zero ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in clauses]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED']
    G += ['  %-48s -> %-44s %s' % d for d in defaults]
    G += ['', '## WHAT (12) NAMES AS NOT TAKEN UP, EACH BY ONE LINE']
    G += ['  ' + x for x in NOT_TAKEN]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %d (the act writes nothing there, (15))' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, len(gated['rows'])))
    G += ['  the remote heads: ' + rh, '  the papers` ledgers, lines added and deleted since %s: %s' % (K.PRE_PP[:8], ' ; '.join('%s +%d -%d' % x for x in led)),
          '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b824_events.txt) ; defects %d (data/b824_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df) or 'NONE'),
          '  the misses: data/b824_misses.txt, none found at step zero, none after', '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) %s -- (6)(a) EQUAL %d, DIFFERS %d of 20' % ('HOLDS' if CK['equal'] == 20 and CK['differs'] == 0 else 'DOES NOT HOLD', CK['equal'], CK['differs']),
          '  (N2) %s -- (6)(c) papers with a hit %d, files called for with a hit %d, ERRATA.md %s, the bylines apart' % (
              'HOLDS' if not CK['paper_hits'] and not CK['file_hits'] and not CK['errata_hit'] else 'DOES NOT HOLD', CK['paper_hits'], CK['file_hits'], 'A HIT' if CK['errata_hit'] else 'NO HIT'),
          '  (N3) %s -- tags at the remote naming the map`s commit %d of 18 ; archives the same at two makings %d of 18' % ('HOLDS' if ntag == 18 and nsame == 18 else 'DOES NOT HOLD', ntag, nsame),
          '  (N4) %s -- relay paths cited present %d, absent %d ; files a paper calls for present %d of %d' % (
              'HOLDS' if not CK['absent'] and all(c['present'] for _t, c in calls) else 'DOES NOT HOLD', CK['present'], len(CK['absent']),
              sum(1 for _t, c in calls if c['present']), len(calls)),
          '  (N5) %s -- questions put before the root %d ; tables NOT READ by (3)(c) 0 ; commits not at their remote: %s ; the scans: %s' % (
              'HOLDS TO THIS PAGE' if all(c in rh_commits for _r, c, _s in bad_rows) and nq == 0 and 'HOST FORMS 0' in sc and 'PROFILE PATHS 0' in sc else 'READ BELOW', nq,
              (', '.join('%s %s %s' % x for x in bad_rows) + ' (after the act-root push: the remote heads` commit, which goes to the remote with this page`s closing push)')
              if bad_rows else 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))',
          '  the case the banks show, said in the question: %s ; recommended: %s' % (case_shown, recommended),
          '  the root`s answer: %s' % root_line,
          '  the act root: ' + act_root(), '',
          '### ### **b824 CLOSED AS A RECORD CLOSE: BLOCKS 18 KERNELS, 20 PAPERS AND THE MONOGRAPH`S NEW VERSION ; ARCHIVES THE SAME %d OF 18 ; (6)(a) EQUAL %d OF 20 ; '
          'RELAY PATHS PRESENT %d OF %d ; HITS IN A PAPER %d, IN KERNEL TREES %d ; THE HOST`S OWN FOLDER IN %d FILES OF THE RELAY`S TREE ; RELATIONS %d ; MATTERS 7 AND THE SEAT`S %d ; '
          'LEDGER LINES 1 ; NO RECORD OPENED, NOTHING DEPOSITED ; QUESTIONS BUT THE ROOT`S %d ; THE PAGE AT HOUR %.2f OF 4.00 WITH THE ROOT`S WAIT APART.**' % (
              nsame, CK['equal'], CK['present'], CK['relay_paths'], CK['paper_hits'], CK['kernel_hits'], len(CK.get('relay_own_files') or []), len(RL['relations']),
              len(seat), nq, run_h)]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN')
    if re.search(r'\d+\.\d{5,}', text):
        sys.exit('### THE PAGE WOULD CARRY A FIGURE OF FIVE OR MORE PLACES -- NOTHING WRITTEN')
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
