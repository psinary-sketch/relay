# -*- coding: utf-8 -*-
"""tools/b777_close.py -- b777, (R387)(2): THE RECORD CLOSE. b776's close tool (tools/b776_close.py, read whole at 05:15Z) renamed for this
act and set to (R387); written by the Write tool at Component 4 and committed before any run.

(2): "THE CLOSE is b776's: a record act. It builds no Lean, dispatches nothing and deposits nothing; its commits are read back at each remote;
each edition's digest is set beside part 2's; each ledger's old bytes are a prefix of its new; the address scan, the ferry scan and the
identifier scan run over every commit and bank of the act; and one closing page, data/b777_closing.txt, prints each item (10) counts with its
disposition, the hours by step with the waits apart, and the root's answer. No face is composed, no pass in an earlier act's mode runs, no
score reader runs, and the pre-push suite runs at the deposit act."

  python -X utf8 -u tools/b777_close.py scans dry|bank
        the ferry scan (tools/ferry_scan.py's own pass, its struck clauses and stems read from their owners) and the identifier scan (the
        gate's kinds, tools/b777_gate.py ids_hit, the host's folders by tools/standing/hostmask.py, the profile's folder by its name read from
        the environment) over every bank the act writes (data/b777_*, data/act_current.json), each with a planted control; by place, line and
        kind alone, never a line's text or a value; `bank` writes data/b777_close_scans.txt and .json (the scans bank itself not scanned).
        The address scan is its own tool's (tools/b777_address_scan.py scan --bank).
  python -X utf8 -u tools/b777_close.py closing dry|write
        the page: every commit of the act read back at its remote (one ls-remote per repository), each edition's digest beside part 2's,
        each ledger's old bytes a prefix of its new, the scans' verdicts and the scans run again over the banks written since, the count of
        (10) item by item with its disposition, the hours by step from the step rows with the waits apart (each wait read from the
        transcript's answer record and its push capture or put bank, beside the events bank's figure), the ceiling, the root and the root's
        answer, N1 to N6, (11)'s carried lines, the four orders [O] carries, the lines of (6)(a) for v7.0 and for the author's read, the list
        of (8)(c), the defects and the misses; the page scanned before it is written and refused on any identifier kind. `write` writes
        data/b777_closing.txt; it refuses with no act root.
"""
import datetime
import glob
import hashlib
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
import b777_worklist as K   # noqa: E402
import b777_gate as GT      # noqa: E402
import b777_keys as KT      # noqa: E402
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b777'
NL = '\n'
PP = K.PP
GATED = K.GATED_DIR
OPENING = '2026-12-03T23:23:48Z'   # ### the opening row, step 1 (data/b777_steps.json row 1, relay c8c62aad), the ceiling's start ((R387)(3))
CEILING_H = 12
BEGIN_BY_H = 6
SCANS = 'b777_close_scans'
CLOSING = 'b777_closing.txt'
ROOT_HEADER = 'Next act'
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md')
LEDGERS_RELAY = ('data/act_roots.txt', 'data/b675_corrigenda.txt')
ORDER6 = (('PATHS', 'Paths to the Critical Line'), ('SURR', 'The Unconditional Surround of \u03be'), ('RES', 'The Residue of the Riemann Hypothesis'))
B776_ROOT = '572fbb82'
# ### (R387)(10) as written (ferry :29): the figures it gives; the [SRC-N] files, the reference lines of [MAP] and the entries of [W] it counts
# ### with no figure, each printed with its block's own count beside it
COUNT10 = dict(keys=84, src=26, frame=3, orders=8, carried=4, facts=7, corrigendum=7, registry=1, papers=3)
# ### (R387)(11), ferry :31, one line each as the ruling names them; what (R386)(8) left two of the acts is quoted from b776's closing
CARRIED = (
    ('the act for the six Day 1 companions', '[F3] (its fact item at OPEN_TRAILS :%(F3)s); the frame paragraphs for those six; and their gates ((R387)(11); the author`s paste of 16:48, its (5), its order amended by the author`s answer at this act`s root: the act after the next, when the re-cut of The Third Identity Element of Arithmetic is settled, data/b777_author_words_preseal.txt :18)'),
    ('the Lean act`s second cut, under its own ruling', 'what (R386)(8) left it (b776`s closing: %(lean)s); the plan act for the family of Epstein zeta functions under W-ORD-ZQ-FAMILY, by the author`s word of 3 December 14:29; W-ORD-PNT-CHI, W-ORD-KEIPER-FACE, W-ORD-DETECTION-DUAL, W-ORD-LI-WEIL-BRIDGE, W-ORD-MOVES-BY-LOCUS; and the premise that a nontrivial zero exists in the strip, to be joined with the compiled zero ((R387)(11))'),
    ('the act that computes and banks', 'what (R386)(8) left it (b776`s closing: %(comp)s); and the run W-ORD-RANDOM-DIRICHLET-RUN names, whose condition has passed ((R387)(11))'),
    ('the monograph`s next edition, v7.0', '[F6] (its fact item at OPEN_TRAILS :%(F6)s) and the lines of (6)(a), listed above by paper ((R387)(11); the author`s paste of 16:40)'),
    ('the deposit act', 'the pre-push suite; the kernel named in each paper by its title, tag and DOI once the cited tags are deposited, by the author`s word of 16:12; the identifier lines ((R387)(11))'),
    ('the author`s hand (HELD)', 'the identifier lines at their markers; whether anything is done about the pushed history of (8)(c), listed above by bank and commit ((R387)(11))'),
)
# ### beyond (11), from this act's own banks, one line each
CARRIED_OWN = (
    ('the next act, by the author`s answer at this act`s root', 'the next editions of Paths to the Critical Line and The Residue of the Riemann Hypothesis from the fact items carried at their gates in this act (Paths (b)-1, (c)-1 and (e)-1 at OPEN_TRAILS :20459-:20463 ; the Residue (a)-1, (c)-1 and (e)-1 at :20467-:20471), each put to the gate, "with the one line owed to Balance and Positivity at its section 6" (data/b777_author_words_preseal.txt :18); the Lean act`s second cut and the act that computes and banks keeping their places after these, as (11) carries them'),
    ('the next act that edits tools', 'the intake`s five needle shapes (data/b777_misses.txt (1), as b776 carried them); the census of host forms in the relay`s tracked tools, 1,785 of 4,500 files (data/b777_misses.txt (2)), the worklists among them; b776`s line to that act stands, (8)(a) having edited the two tools its last two items name (data/b777_machine_path.txt :6-:21); the checks template`s three standing names a record act does not write (data/b777_standing_figures.txt, data/b777_report.txt, data/b777_kernels_face.json), in G-ACTROOT-BANKED`s rendered list and among neither b776`s root items nor this act`s, for the deposit act`s suite (data/b777_events.txt (51))'),
    ('each paper at its next edition', 'the items of the author`s words on questions 1 to 3, seven fact items at OPEN_TRAILS :20459-:20471; W-ORD-SIGN-SECTORS, W-ORD-MIDDLE-CUT-PAPER-ROWS and W-ORD-ANNEX-D-SINGLE-ZERO carried by (4)(e) (data/b777_ledgers.txt), the last named for the navigator, its place Annex D of the v0.7 file alone; W-ORD-NOVEMBER-RIDERS standing for its note 2'),
    ('the navigator', 'the Residue`s :309 (Davenport and Heilbronn), whose line names the survey of Bombieri and Ghosh as its carrier where part 3`s [MAP] names none: (7) AGREES on its items, the reading both ways DIFFERS (data/b777_refcompare.txt)'),
)
W_EXPECT = ('14:21, by paste: GRH Cascade', '14:35, by paste:', '16:21, by paste:', '16:40, by paste:', '16:48, by paste, six questions:',
            '17:22, by paste:', '17:39, by paste:', 'Voronin 1976 is cited through Lee', 'The reads act is the act after b776')


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.returncode, r.stdout, r.stderr


def gout(repo, *a):
    return git(repo, *a)[1].decode('utf-8', 'replace').strip()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def ts(s):
    return datetime.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S').replace(tzinfo=datetime.timezone.utc)


def hours(a, b):
    return (ts(b) - ts(a)).total_seconds() / 3600.0


def jl(name):
    return json.load(io.open(os.path.join(D, name), encoding='utf-8'))


def rd(name):
    return io.open(os.path.join(D, name), encoding='utf-8').read()


def sha(b):
    return hashlib.sha256(b).hexdigest()


# ### ------------------------------------------------------------------ THE SCANS
def banks(exclude=()):
    out = sorted('data/' + f for f in os.listdir(D) if f.startswith(ACT + '_') and os.path.isfile(os.path.join(D, f))
                 and not f.endswith(('.gz', '.png')) and f not in exclude)
    return out + ['data/act_current.json']


def profile_name():
    return os.path.basename(os.path.expanduser('~'))


def id_kinds(text):
    k = sorted(set(GT.ids_hit(text)))
    h = HM.count(text)
    p = text.lower().count(profile_name().lower()) if profile_name() else 0
    return k, h, p


def ferry_pass(text, path, struck, stl):
    ch, sh, exs = FS._scan_both(text, struck, stl, path)
    return ([(lbl, i, c) for lbl, i, c, _l in ch], [(lbl, i, c) for lbl, i, c, _l in sh], len(exs))


def scan_controls(struck, stl):
    import banned_terms as BT
    out = []
    ok_fix = FS.self_test(verbose=False)[0] and FS.deprecated_self_test(verbose=False) and FS.r81_self_test()
    out.append(('the ferry scan`s own fixtures (self-test, deprecated arm, (R81) arm) pass', ok_fix))
    stem = [s for s in BT.STEMS if isinstance(s, str) and s.isalpha()]
    planted = ('x ' + stem[0] + 's y') if stem else ''
    c, s, _e = ferry_pass('a line.' + NL + planted + NL, 'planted', struck, stl) if planted else ([], [], 0)
    out.append(('PLANTED: a line carrying the first of banned_terms` stems found by the stem arm (the stem never printed)', bool(s)))
    c0, s0, _e0 = ferry_pass('a clean line of the record.' + NL, 'planted', struck, stl)
    out.append(('a clean line: no struck clause and no stem', not c0 and not s0))
    out.append(('the struck clauses read from data/STRUCK_CLAUSES.md (%d) and the stems from their owners (%d)' % (len(struck), len(stl)),
                len(struck) > 0 and len(stl) > 0))
    ids = KT.ids()
    k1, _h1, _p1 = id_kinds('x %s y' % ids[0]) if ids else ([], 0, 0)
    out.append(('PLANTED: a line carrying the first identifier the keys tool reads finds a kind (the value never printed)', bool(k1)))
    f0 = HM.forms(HM.paths()[0])[0]   # ### the papers' folder in its longest spelling, read from the host mask's own paths(); never printed
    _k2, h2, _p2 = id_kinds('x %s y' % f0) if f0 else ([], 0, 0)
    out.append(('PLANTED: a line carrying a form of the papers` folder counted by the host mask (the form never printed)', h2 >= 1))
    _k3, _h3, p3 = id_kinds('x Users/%s/y' % profile_name())
    out.append(('PLANTED: a line carrying the profile`s folder name counted (the name never printed)', p3 == 1))
    k4, h4, p4 = id_kinds('a clean line of the record, with the short form ECHOCH~1 alone.')
    out.append(('a clean line: no kind, no host form, no profile name', not k4 and not h4 and not p4))
    return out


def run_scans(names, struck, stl):
    rows, hits = [], []
    for p in names:
        b = open(os.path.join(RELAY, *p.split('/')), 'rb').read()
        t = b.decode('utf-8', 'replace')
        c, s, e = ferry_pass(t, p, struck, stl)
        k, h, pr = id_kinds(t)
        rows.append(dict(bank=p, bytes=len(b), sha256=sha(b), lines=t.count(NL), struck=len(c), stems=len(s), excepted=e, kinds=k, host=h, profile=pr))
        hits += [(p, i, col, lbl) for lbl, i, col in c + s]
    return rows, hits


def scans(mode):
    t0 = time.time()
    struck, _un = FS.parse_record()
    stl = FS.stems()
    ctl = scan_controls(struck, stl)
    names = banks(exclude=(SCANS + '.txt', SCANS + '.json'))
    rows, hits = run_scans(names, struck, stl)
    nk = [r for r in rows if r['kinds'] or r['host'] or r['profile']]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R387)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b777_close.py scans)' % (ACT, utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s'
         % ACT, '### own pass (_scan_both: the struck clauses of data/STRUCK_CLAUSES.md and the stems read from their owners, each excepted use apart); the',
         '### identifier scan by the gate`s kinds (tools/b777_gate.py ids_hit: the author`s name, ORCID, previous address and user name, the account), the',
         '### host`s folders by tools/standing/hostmask.py`s count and the profile`s folder by its name read from the environment. By place, line and kind',
         '### alone: no line`s text and no value printed. A ferry hit is a string, not a fault; the reader rules each (data/b777_events.txt).', '',
         '## THE CONTROLS FIRST']
    L += ['  %-140s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED') for w, v in ctl]
    L += ['', '## THE BANKS: bank | bytes | lines | struck | stems | excepted | identifier kinds | host forms | profile name']
    L += ['  %-52s %9d %6d | %d | %d | %d | %s | %d | %d' % (r['bank'], r['bytes'], r['lines'], r['struck'], r['stems'], r['excepted'],
                                                             ','.join(r['kinds']) or '-', r['host'], r['profile']) for r in rows]
    L += ['', '## THE FERRY HITS, BY PLACE (bank :line col, the label; each read by hand, its ruling in the events bank)']
    L += ['  %s :%d col %d  %s' % h for h in hits] or ['  NONE']
    L += ['', '## THE BANKS WITH AN IDENTIFIER KIND, A HOST FORM OR THE PROFILE NAME: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile']) for r in nk) or 'NONE')]
    v = '### ### **THE SCANS: BANKS %d ; FERRY HITS %d (STRUCK %d, STEMS %d ; EXCEPTED USES %d) ; IDENTIFIER KINDS %d BANKS ; HOST FORMS %d ; PROFILE NAME %d ; CONTROLS %d OF %d AS WANTED ; %d s ; %s.**' % (
        len(rows), len(hits), sum(r['struck'] for r in rows), sum(r['stems'] for r in rows), sum(r['excepted'] for r in rows),
        sum(1 for r in rows if r['kinds']), sum(r['host'] for r in rows), sum(r['profile'] for r in rows), sum(1 for _w, x in ctl if x), len(ctl),
        int(time.time() - t0), ('WRITTEN' if mode == 'bank' else 'DRY, NOTHING WRITTEN') if ok else 'A CONTROL NOT AS WANTED, NOTHING WRITTEN')
    L += ['', v]
    text = NL.join(L) + NL
    k, h, p = id_kinds(text)
    if k or h or p:
        sys.exit('### THE SCANS BANK WOULD CARRY AN IDENTIFIER KIND, A HOST FORM OR THE PROFILE NAME -- NOTHING PRINTED OR WRITTEN')
    print(text)
    if mode != 'bank' or not ok:
        return 0 if ok else 1
    with open(os.path.join(D, SCANS + '.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    with open(os.path.join(D, SCANS + '.json'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), controls=[dict(what=w, ok=x) for w, x in ctl], rows=rows,
                                hits=[dict(bank=a, line=b, col=c, label=d) for a, b, c, d in hits], verdict=v), indent=1, ensure_ascii=False) + NL)
    print('written data/%s.txt and .json' % SCANS)
    return 0


# ### ------------------------------------------------------------------ THE CLOSING'S READS
def remote_main(repo):
    r = subprocess.run(['git', '-C', repo, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        return None, 'FAILED exit %d' % r.returncode
    return ((r.stdout.split() or [''])[0] or None), 'read'


def read_backs():
    # ### every commit of the act in each repository: git rev-list from the act's start (the relay's f1112be9, the papers' 034df3d4, the gated
    # ### repository's f8201ff7, the first entry's parent) to HEAD -- the step rows' commits and the rows commits alike; each step row's commit checked among them
    steps = jl('%s_steps.json' % ACT)['rows']
    safe = jl('%s_safe.json' % ACT)['entries']
    repos = (('relay', RELAY, K.PRE_RELAY, 'relay'), ('PLACE-papers', PP, K.PRE_PP, 'pp'),
             ('Leveled-Foundations-Safe', GATED, safe[ORDER6[0][0]]['commit']['parent'], None))
    out = []
    for name, repo, base, key in repos:
        commits = gout(repo, 'rev-list', '--reverse', '%s..HEAD' % base).split()
        rowc = [r['commit'] for r in steps if r['repo'] == key] if key else [safe[k]['commit']['sha'] for k, _t in ORDER6]
        rm, how = remote_main(repo)
        rows = []
        for c in commits:
            if rm is None:
                rows.append((c, 'UNREAD'))
                continue
            rc = subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', c, rm], capture_output=True).returncode
            rows.append((c, 'AT THE REMOTE MAIN' if c == rm else ('AN ANCESTOR OF THE REMOTE MAIN' if rc == 0 else 'NOT AT THE REMOTE')))
        out.append(dict(repo=name, remote=rm, how=how, head=gout(repo, 'rev-parse', 'HEAD'), rows=rows, base=base,
                        step_rows=len(rowc), step_rows_in=all(any(c.startswith(x[:8]) or x.startswith(c[:8]) for c in commits) for x in rowc)))
    return out


def editions():
    e = jl('%s_editions.json' % ACT)
    out = []
    for p in e['papers']:
        rc, b, _e = git(PP, 'show', 'HEAD:%s' % p['edition'])
        src = git(PP, 'show', '%s:%s' % (K.PRE_PP, p['source']))[1]
        srch = git(PP, 'show', 'HEAD:%s' % p['source'])[1]
        out.append(dict(edition=p['edition'], source=p['source'], part2=p['want_sha'], comp=p['comp_sha'], verdict=p['verdict'],
                        returned=list(p.get('returned_d') or []), keys=p['keys'], head=sha(b) if rc == 0 else None, src_same=src == srch and bool(src)))
    return out


def ledgers():
    out = []
    for f in LEDGERS_PP:
        old = git(PP, 'show', '%s:%s' % (K.PRE_PP, f))[1]
        new = git(PP, 'show', 'HEAD:%s' % f)[1]
        out.append(('PLACE-papers', f, len(old), len(new), new.startswith(old) and len(new) >= len(old), new.count(b'\n') - old.count(b'\n')))
    for f in LEDGERS_RELAY:
        old = git(RELAY, 'show', '%s:%s' % (K.PRE_RELAY, f))[1]
        new = open(os.path.join(RELAY, *f.split('/')), 'rb').read()
        out.append(('relay', f, len(old), len(new), new.startswith(old) and len(new) >= len(old), new.count(b'\n') - old.count(b'\n')))
    return out


def pp_changes():
    st = gout(PP, 'diff', '--name-status', K.PRE_PP, 'HEAD').split(NL)
    return [l.split('\t') for l in st if l.strip()]


# ### ------------------------------------------------------------------ THE TRANSCRIPT'S ANSWERS
def transcript():
    return os.path.join(os.path.expanduser('~'), '.claude', 'projects', 'D--', K.SESSION_ID + '.jsonl')


def answers_by_question():
    out = []
    with io.open(transcript(), encoding='utf-8', errors='replace') as fh:
        for raw in fh:
            if '"answers"' not in raw or '"toolUseResult"' not in raw:
                continue
            try:
                o = json.loads(raw)
            except ValueError:
                continue
            tur = o.get('toolUseResult')
            ans = tur.get('answers') if isinstance(tur, dict) else None
            if isinstance(ans, dict):
                for q, a in ans.items():
                    out.append((o.get('timestamp') or '', q, a))
    return out


def puts():
    out = []
    for p in sorted(glob.glob(os.path.join(D, '%s_put_*.json' % ACT)), key=lambda x: int(re.search(r'_put_(\d+)\.json$', x).group(1))):
        j = json.load(io.open(p, encoding='utf-8'))
        out.append((int(re.search(r'_put_(\d+)\.json$', p).group(1)), j))
    return out


def push_captures():
    t = rd('%s_relay_push-b777-preroot_push_out.txt' % ACT)
    return re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', t)


WAIT_RX = r'THE WAIT, apart from the hours(?:, from the (?:push|put)[^:]*)?: (\d\d:\d\d:\d\dZ) to (\d\d:\d\d:\d\dZ), ([\d.]+) h'


def waits():
    A = answers_by_question()
    caps = push_captures()
    ev = re.findall(WAIT_RX, rd('%s_events.txt' % ACT))
    out = []
    for k, j in puts():
        q = j['questions'][0]
        hits = [(t, a) for t, qq, a in A if qq.strip()[:120] == q['question'].strip()[:120]]
        end = hits[0][0][:19] + 'Z' if hits else None
        if q['header'] != ROOT_HEADER and len(caps) >= k:
            start, how = caps[k - 1], 'from the relay`s push, as (6)(c) and b776`s word on question 3 order it'
        else:
            start, how = j['at'], 'from the put bank'
        e_ = ev[k - 1] if k - 1 < len(ev) else None
        out.append(dict(k=k, header=q['header'], start=start, end=end, how=how, hours=round(hours(start, end), 2) if end else None,
                        answer=hits[0][1] if hits else None, answers=len(set(a for _t, a in hits)), events=e_))
    return out


# ### ------------------------------------------------------------------ THE COUNT OF (10)
def keys_naming(rx):
    out = []
    for l in rd('%s_keys.txt' % ACT).split(NL):
        if l.startswith('KEY '):
            c = l.split(' | ')
            if len(c) > 2 and re.search(rx, c[2]):
                out.append(c[0][4:])
    return out


def ot_head():
    return git(PP, 'show', 'HEAD:OPEN_TRAILS.md')[1].decode('utf-8').split(NL)


def count10():
    e = jl('%s_editions.json' % ACT)
    keys = []
    for p in e['papers']:
        for r in p['rows']:
            keys.append((p['edition'].split('/')[-1], r['id'], r['kind'], r['verdict'] + ((' at :%s' % r['line']) if r.get('line') not in (None, '', '-') else '')))
    sj = jl('%s_sources.json' % ACT)
    src = []
    for r in sj['rows']:
        if r.get('held'):
            d_ = 'FOUND, %s bytes, sha256 %s, read again %s ; a work BIBLIOGRAPHY.md holds (at :%s), its read of 3 December by a dated line at :%s, no earlier line rewritten' % (
                format(r['size'], ','), r['sha256'][:16], r.get('reread'), ', :'.join(str(x) for x in r.get('held_lines') or []) or '?', r.get('bib_line'))
        else:
            d_ = 'FOUND, %s bytes, sha256 %s, read again %s ; a row of BIBLIOGRAPHY.md`s section 9 at :%s under `%s`' % (
                format(r['size'], ','), r['sha256'][:16], r.get('reread'), r.get('bib_line'), r['key'])
        src.append((r['row'], d_))
    srcn = []
    for l in rd('%s_sources_find.txt' % ACT).split(NL):
        m = re.match(r'^  (N\d+)\s+\| file (\d+) \| ([\d,]+) bytes \| ([0-9a-f]{16}) \| RECEIVED', l)
        if m:
            srcn.append(('%s file %s' % (m.group(1), m.group(2)), '%s bytes, sha256 %s, RECEIVED by its size and digest and not used: in neither data/b777_sources.txt nor BIBLIOGRAPHY.md ((5))' % (m.group(3), m.group(4))))
    # ### the reference lines: (7)'s rows by paper, and part 3's [MAP] entries by paper
    rc = rd('%s_refcompare.txt' % ACT).split(NL)
    maprows, sec, heads = [], None, {}
    for l in rc:
        m = re.match(r'^## (PATHS|RESIDUE|SURROUND) v[\d.]+ .*ROWS (\d+) ; AGREES (\d+) ; DIFFERS (\d+)', l)
        if m:
            sec = m.group(1)
            heads[sec] = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
            continue
        if l.startswith('## '):
            sec = None
            continue
        m = re.match(r'^  :(\d+) (.*?) \| MAP (.*?) \| (.*?) \| THE LINE: (.*?) \| (AGREES|DIFFERS)\s*$', l)
        if m and sec:
            maprows.append((sec, int(m.group(1)), m.group(2), m.group(3), m.group(4), m.group(5), m.group(6)))
    tx = rd('%s_texts.txt' % ACT).split(NL)
    mapblk = {}
    for l in tx[41:44]:
        m = re.match(r'^  (PATHS|RESIDUE|SURROUND) v[\d.]+: (.*)$', l)
        if m:
            mapblk[m.group(1)] = [x for x in m.group(2).split(' ; ') if x.strip()]
    # ### the frame paragraphs: part 3 :47, :49, :51, each banked in its gate bank's line (d) and printed in no paper
    frames = []
    for (k, _t), ln in zip(ORDER6, (47, 49, 51)):
        m = re.match(r'^  (FP-\d+), (.*?): "(.*)$', tx[ln - 1])
        gb = rd('%s_gate_%s.txt' % (ACT, k)).split(NL)
        dl = [i for i, l in enumerate(gb, 1) if l.startswith('## (d) THE FRAME: %s, part 3 :%d' % (m.group(1) if m else '?', ln))]
        opening = m.group(3)[:80] if m else ''
        in_gate = bool(opening) and opening in NL.join(gb)
        in_paper = []
        for x in jl('%s_editions.json' % ACT)['papers']:
            if opening and opening in git(PP, 'show', 'HEAD:%s' % x['edition'])[1].decode('utf-8', 'replace'):
                in_paper.append(x['edition'])
        for f in gout(GATED, 'ls-tree', '-r', '--name-only', 'HEAD').split(NL):
            if f.endswith('.md') and opening and opening in git(GATED, 'show', 'HEAD:%s' % f)[1].decode('utf-8', 'replace'):
                in_paper.append('the gated repository`s ' + f)
        frames.append((m.group(1) if m else '?', k, ln, dl, in_gate, in_paper))
    lc = jl('%s_ledgers_c4.json' % ACT)
    ot = ot_head()
    orders = [(o['name'], o['entry'], o['part3_line'], o['disposition'], o['line'], o['place'], o['line'] and o['name'] in ot[o['line'] - 1]) for o in lc['orders']]
    carried = [(c['name'], c['entry'], c['line']) for c in lc['carried']]
    facts = [(f['key'], f['line'], f['text'], ot[f['line'] - 1] == f['text']) for f in lc['fact_items']]
    cj = jl('%s_corrigendum.json' % ACT)
    corr = [(c['item'], c.get('source') or '', c.get('as_source_holds_it'), c.get('read') or '') for c in cj['corrigendum']]
    reg = git(PP, 'show', 'HEAD:REGISTRY.md')[1].decode('utf-8').split(NL)
    tag = [i for i, l in enumerate(reg, 1) if l.startswith('<!-- b777 (R387)(9) ROW UPDATE, 2026-12-03, [G]')]
    # ### b775's form opens and closes its block with the same tag (REGISTRY :2051 and :2059 at the papers' 55fb0177), the block's last line
    # ### the "*Appended by b777." line after the closing tag: a pair of tags is one block
    blocks = (len(tag) // 2) if (tag and len(tag) % 2 == 0) else len(tag)
    end = next((i for i in range(tag[-1] + 1, len(reg) + 1) if reg[i - 1].startswith('*Appended by b777.')), None) if tag else None
    registry = dict(row=lc['registry']['row'], note=lc['registry']['note'], block=lc['registry']['block_sha256'], tag=tag, blocks=blocks,
                    span=('REGISTRY :%d-:%d (its tag at :%s, b775`s form)' % (tag[0], end or tag[-1], ' and :'.join(str(x) for x in tag))) if tag else 'NOT FOUND',
                    cascade_same=git(PP, 'show', '%s:phase1.5/spectral/GRH_CASCADE.md' % K.PRE_PP)[1] == git(PP, 'show', 'HEAD:phase1.5/spectral/GRH_CASCADE.md')[1])
    sf = jl('%s_safe.json' % ACT)['entries']
    pre = rd('%s_author_words_preseal.txt' % ACT)
    papers = []
    for n, (k, t) in enumerate(ORDER6, 1):
        m = re.search(r'The answers to data/b777_put_%d\.json, as the composer.s prompt returned them:\n"(\w+)" = "([^"]+)"' % n, pre)
        papers.append((k, t, sf[k]['commit']['sha'][:8], sf[k]['commit']['parent'][:8], sf[k]['readback'].get('remote_main', '')[:8],
                       sf[k]['readback'].get('private'), sf[k]['readback'].get('as_wanted'), n, m.group(2) if m else None))
    return dict(keys=keys, src=src, srcn=srcn, maprows=maprows, mapheads=heads, mapblk=mapblk, frames=frames, orders=orders, carried=carried,
                facts=facts, corr=corr, registry=registry, papers=papers, w=w_entries(lc, registry))


def w_entries(lc, registry):
    aw = rd('%s_author_words.txt' % ACT).split(NL)
    ent = [(i, l.strip()) for i, l in enumerate(aw, 1) if l.startswith('  ') and i > 2]
    fl = dict((f['key'], f['line']) for f in lc['fact_items'])
    ol = dict((o['name'], o['line']) for o in lc['orders'])
    q1, q3 = keys_naming(r'question 1\b'), keys_naming(r'question 3\b')
    k1722, k1739, kvor = keys_naming(r'17:22'), keys_naming(r'17:39'), keys_naming(r'^Voronin')
    disp = [
        'APPLIED by [G]: the dated note of row 1.5d-4 (REGISTRY :%s), its block at %s at the papers` HEAD; phase1.5/spectral/GRH_CASCADE.md not edited (its bytes at HEAD the act`s start`s: %s)' % (
            registry['row'], registry['span'], registry['cascade_same']),
        'APPLIED by [O] (part 3 :59, :61): W-ORD-ANNEX-D-UNIFORMITY CLOSED at OPEN_TRAILS :%s, and W-ORD-NOVEMBER-RIDERS` line at :%s, the order standing for its note 2' % (
            ol.get('W-ORD-ANNEX-D-UNIFORMITY'), ol.get('W-ORD-NOVEMBER-RIDERS')),
        'APPLIED by (8): tools/act_root.py at relay a0371505 and the carry template at abb29bdc, each committed before its next run; the pushed history not rewritten and no push forced; its list under (8)(c) below, held to the author`s hand by (11)',
        'ENTERED by [F6] at OPEN_TRAILS :%s; carried to the monograph`s next edition, v7.0, by (11)' % fl.get('[F6]'),
        'APPLIED: (1) by keys %s, each reference saying it was read in translation ; (2) the three editions written at (4) and each put to the gate at (6) with its sources read, [SRC] 26 of 26 FOUND ; (3) by keys %s ; (4) read at each gate under (6)(b), no paper clean, each put to the author by questions 1 to 3 ; (5) the root question`s recommended option and (11)`s line to that act, its order amended by the author`s answer at this act`s root, the six going together in the act after the next (data/b777_author_words_preseal.txt :18) ; (6) [F2] at OPEN_TRAILS :%s' % (
            ', '.join(q1) or 'NONE', ', '.join(q3) or 'NONE', fl.get('[F2]')),
        'APPLIED by the keys naming the paste of 17:22, %s, and corrigendum line (ag)`s keys RD-P35, RD-P36, RD-R19 and RD-R22 (part 3 :80)' % (', '.join(k1722) or 'NONE'),
        'APPLIED by key %s' % (', '.join(k1739) or 'NONE'),
        'INFERRED, PRINTED AS INFERRED ((9)): applied by key %s, whose item reads "Voronin through Lee (SRC-4); carried as recommended"' % (', '.join(kvor) or 'NONE'),
        'THIS ACT, (R387), by the author`s answer at b776`s root (data/b776_closing.txt)',
    ]
    ok = len(ent) == len(W_EXPECT) and all(t.startswith(w) for (_i, t), w in zip(ent, W_EXPECT))
    return dict(rows=[(i, t, disp[n] if ok else 'NOT READ: the entry is not the one the tool expects') for n, (i, t) in enumerate(ent)], ok=ok,
                keys=dict(q1=q1, q3=q3, k1722=k1722, k1739=k1739, kvor=kvor))


def read_items(k, rx):
    L = rd('%s_gate_read_%s.txt' % (ACT, k)).split(NL)
    out = []
    for i, l in enumerate(L):
        if re.match(rx, l):
            ind = len(l) - len(l.lstrip())
            j = i + 1
            while j < len(L) and L[j].strip() and (len(L[j]) - len(L[j].lstrip())) > ind:
                j += 1
            out.append((i + 1, j, ' '.join(x.strip() for x in L[i:j])))
    return out


def b776_carried(to):
    t = [l for l in rd('b776_closing.txt').split(NL) if l.startswith('  TO %s: ' % to)]
    return t


# ### ------------------------------------------------------------------ THE PAGE
def counts_of(bank, rx):
    return re.findall(rx, rd(bank), re.M)


def tags(bank):
    t = rd(bank)
    return dict(claim=len(re.findall(r'\[CLAIM ;', t)), close=len(re.findall(r'\[CLOSE ;', t)), repeat=len(re.findall(r'; REPEAT ', t)),
                new=len(re.findall(r'; NEW\]', t)))


def closing(mode):
    t0 = time.time()
    root_p = os.path.join(D, '%s_act_root.json' % ACT)
    root = json.load(io.open(root_p, encoding='utf-8')) if os.path.isfile(root_p) else None
    rb = read_backs()
    eds = editions()
    leds = ledgers()
    chg = pp_changes()
    W = waits()
    C = count10()
    lc = jl('%s_ledgers_c4.json' % ACT)
    steps = jl('%s_steps.json' % ACT)['rows']
    sc = jl(SCANS + '.json') if os.path.isfile(os.path.join(D, SCANS + '.json')) else None
    struck, _un = FS.parse_record()
    stl = FS.stems()
    after = [p for p in banks(exclude=(CLOSING, SCANS + '.txt', SCANS + '.json'))
             if sc is None or p not in set(r['bank'] for r in sc['rows'])
             or sha(open(os.path.join(RELAY, *p.split('/')), 'rb').read()) != sc_sha(sc, p)]
    arows, ahits = run_scans(after, struck, stl)
    addr = rd('%s_address_scan.txt' % ACT).rstrip(NL).split(NL)[-1] if os.path.isfile(os.path.join(D, '%s_address_scan.txt' % ACT)) else 'ABSENT'
    percommit = counts_of('%s_address_scan_commits.txt' % ACT, r'\*\*PREVIOUS ADDRESS: (\d+) ; THE AUTHOR`S NAME: (\d+) ; PREVIOUS NAME: (\d+) ; THE ORCID: (\d+) ;')
    ev = counts_of('%s_events.txt' % ACT, r'^    \((\d+)\) ')
    dfl = [l for l in rd('%s_defects.txt' % ACT).split(NL) if re.match(r"^    \(([a-z]'?)\) ", l)]
    df = [re.match(r"^    \(([a-z]'?)\) ", l).group(1) for l in dfl]
    tev, tdf = tags('%s_events.txt' % ACT), tags('%s_defects.txt' % ACT)
    misses = [l for l in rd('%s_misses.txt' % ACT).split(NL) if re.match(r'^  \(\d+\) ', l)]
    now = utc()
    gates = sorted(os.path.basename(p) for p in glob.glob(os.path.join(D, '%s_gate_*.txt' % ACT)))
    face = glob.glob(os.path.join(D, '%s_registration_*' % ACT)) + glob.glob(os.path.join(D, '%s_face*' % ACT))
    scores = glob.glob(os.path.join(D, '%s_scores*' % ACT))
    prev = glob.glob(os.path.join(D, '%s_prev*' % ACT)) + glob.glob(os.path.join(D, '%s_*prevmode*' % ACT))
    rootq = [(k, j) for k, j in puts() if j['questions'][0]['header'] == ROOT_HEADER]
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    fl = dict((f[0], f[1]) for f in C['facts'])
    L = ['%s -- THE CLOSING RECORD, UNDER (R387): THE RULING OF THE READS, A RECORD ACT (%s; tools/b777_close.py closing)' % (ACT, now), '']
    L += ['### (R387)(2): the commits read back at each remote; each edition`s digest beside part 2`s; each ledger`s old bytes a prefix of its new; the address,',
          '### ferry and identifier scans over every commit and bank; the count of (10) with each item`s disposition; the hours by step with the waits apart; the',
          '### root`s answer. No face composed, no pass in an earlier act`s mode run, no score reader run; the pre-push suite runs at the deposit act.',
          'COUNTER: EVENTS %d ; DEFECTS %d ; CLAIM %d, CLOSE %d ; REPEAT %d, NEW %d (the events and defects banks, read now)' % (
              len(ev), len(df), tev['claim'] + tdf['claim'], tev['close'] + tdf['close'], tev['repeat'] + tdf['repeat'], tev['new'] + tdf['new']), '']
    # ### the commits
    L += ['## (2), N6: THE COMMITS, READ BACK AT EACH REMOTE (one ls-remote per repository, each commit an ancestor of or equal to the remote`s main)']
    for r in rb:
        nat = [c for c, v in r['rows'] if v not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
        L.append('  %s: the remote main %s (%s), HEAD %s ; commits from %s %d (the step rows` %d among them: %s) ; read back at the remote %d ; not at the remote %s' % (
            r['repo'], (r['remote'] or 'NONE')[:8], r['how'], r['head'][:8], r['base'][:8], len(r['rows']), r['step_rows'], 'ALL' if r['step_rows_in'] else 'NOT ALL',
            len(r['rows']) - len(nat), ', '.join(c[:8] for c in nat) or 'NONE'))
        L += ['      %s %s' % (c[:8], v) for c, v in r['rows']]
    L += ['  the commits after this page (the closing commit and its step row) are pushed after it and read back in the closing message', '']
    # ### editions
    L += ['## (2), (4), N1: THE EDITIONS, EACH COMPOSITION`S DIGEST BESIDE PART 2`S, AND THE BLOB AT THE PAPERS` HEAD']
    for x in eds:
        L.append('  %-52s keys %d ; part 2 %s ; composed %s ; %s ; returned under (4)(d) %s ; at HEAD %s %s ; its source at HEAD its bytes at the act`s start %s' % (
            x['edition'], x['keys'], x['part2'][:16], x['comp'][:16], x['verdict'], ', '.join(x['returned']) or 'NONE', (x['head'] or 'ABSENT')[:16],
            'EQUAL' if x['head'] == x['comp'] == x['part2'] else 'DIFFERS', x['src_same']))
    L += ['  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join('%s %s' % (s_, p_) for s_, p_ in chg)), '']
    # ### ledgers
    L += ['## (2): THE LEDGERS, EACH ONE`S OLD BYTES A PREFIX OF ITS NEW (the papers` from %s to HEAD, the relay`s from %s to the working file)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-26s %10d to %10d bytes ; a prefix %s ; lines added %d' % l for l in leds]
    L += ['']
    # ### scans
    L += ['## (2): THE SCANS',
          '  the address scan over the act`s commits and banks (data/b777_address_scan.txt, its foot): %s' % addr,
          '  the per-commit scans (data/b777_address_scan_commits.txt): %d rows, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the gated repository`s three commits: not among the address scan`s places; each screened at its stage by the entry tool`s identifier kinds, no placing (data/b777_safe.txt)',
          '  the ferry and identifier scans over every bank (data/b777_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
          '  the same scans over the %d banks written or changed since that bank: ferry hits %d ; identifier kinds %d banks ; host forms %d ; profile name %d%s' % (
              len(arows), len(ahits), sum(1 for r in arows if r['kinds']), sum(r['host'] for r in arows), sum(r['profile'] for r in arows),
              (' -- ' + '; '.join('%s :%d col %d %s' % h for h in ahits)) if ahits else '')]
    hb_ = [r for r in arows if r['host']]
    L += ['  the host forms among them, by bank: %s' % ('; '.join('%s %d' % (r['bank'], r['host']) for r in hb_) if hb_ else 'NONE'), '']
    # ### the count of (10)
    c = dict(keys=len(C['keys']), src=len(C['src']), srcn=len(C['srcn']), map=len(C['maprows']), frame=len(C['frames']), orders=len(C['orders']),
             carried=len(C['carried']), facts=sum(1 for f in C['facts'] if f[0].startswith('[F')), corrigendum=len(C['corr']),
             registry=C['registry']['blocks'], w=len(C['w']['rows']), papers=len(C['papers']))
    mapn = dict((s_, len(v_)) for s_, v_ in C['mapblk'].items())
    L += ['## (10) THE COUNT, ONE DISPOSITION EACH, NONE SILENT: keys %d ; [SRC] rows %d and [SRC-N] files %d ; reference lines of [MAP] %d ; frame paragraphs %d ; orders of [O] %d with %d carried ; fact items %d ; corrigendum lines %d ; the REGISTRY line %d ; entries of [W] %d ; papers of (6) %d' % (
        c['keys'], c['src'], c['srcn'], c['map'], c['frame'], c['orders'], c['carried'], c['facts'], c['corrigendum'], c['registry'], c['w'], c['papers'])]
    L += ['### (a) THE KEYS OF PART 2 IN THREE PAPERS (data/b777_editions.json) -- edition | key | kind | disposition']
    L += ['  %-38s %-22s %-14s %s' % k for k in C['keys']]
    L += ['### (b) THE ROWS OF PART 3`S BLOCK [SRC] (data/b777_sources.txt and .json)']
    L += ['  %-8s %s' % s_ for s_ in C['src']]
    L += ['### (b`) THE FILES OF [SRC-N] (data/b777_sources_find.txt), RECEIVED AND NOT USED, NAMED ONCE ((5)): %d files on 7 lines of part 3 (:33-:39), its fourth line naming two' % len(C['srcn'])]
    L += ['  %-10s %s' % s_ for s_ in C['srcn']]
    L += ['### (c) THE REFERENCE LINES OF BLOCK [MAP], EACH SET BESIDE THE SOURCE BANK BY (7) (data/b777_refcompare.txt): paper | edition line | the line`s opening words | the map | the row | the line | verdict ; part 3`s [MAP] entries by paper %s' % (
        ', '.join('%s %d' % (s_, mapn.get(s_, 0)) for s_ in ('PATHS', 'RESIDUE', 'SURROUND')))]
    L += ['  %-8s :%-4d %-60s | %s | %s | %s | %s' % (r[0], r[1], r[2][:60], r[3], r[4], r[5], r[6]) for r in C['maprows']]
    L += ['### (d) THE THREE FRAME PARAGRAPHS OF [FP], EACH BANKED WITH ITS PAPER`S GATE BANK AND PRINTED IN NO PAPER']
    L += ['  %s (part 3 :%d) for %s: banked at data/b777_gate_%s.txt :%s, its text there %s ; its opening words in no edition at the papers` HEAD and no paper of the gated repository: %s' % (
        f[0], f[2], f[1], f[1], ', :'.join(str(x) for x in f[3]) or 'NOT FOUND', 'FOUND' if f[4] else 'NOT FOUND', 'HOLDS' if not f[5] else ('FOUND IN ' + ', '.join(f[5]))) for f in C['frames']]
    L += ['### (e) THE EIGHT ORDERS OF [O] AT THEIR PLACES (data/b777_ledgers_c4.txt and .json): order | entry | part 3 | disposition | OPEN_TRAILS line | the place read']
    L += ['  %-28s :%-6d part 3 :%d | %s at :%s%s | %s' % (o[0], o[1], o[2], o[3], o[4], '' if o[6] else ' (THE LINE NOT NAMING THE ORDER)', o[5]) for o in C['orders']]
    L += ['### (e`) THE FOUR [O] CARRIES, ONE LINE EACH, BY part 3 :62 (in the bank, none in OPEN_TRAILS)']
    L += ['  ' + x[2] for x in C['carried']]
    L += ['### (f) THE SEVEN FACT ITEMS [F1] TO [F7], EACH ONE LINE OF OPEN_TRAILS AT THE EDITION IT NAMES (the papers` HEAD)']
    L += ['  %-5s OPEN_TRAILS :%d %s ; %s' % (f[0], f[1], 'EQUAL TO THE BANK' if f[3] else 'DIFFERS FROM THE BANK', f[2].split(', entered at b777')[0]) for f in C['facts'] if f[0].startswith('[F')]
    L += ['  beyond (10)`s seven, the items of the author`s words on questions 1 to 3, each one fact item: %s' % (
        ' ; '.join('%s :%d %s' % (f[0], f[1], 'EQUAL' if f[3] else 'DIFFERS') for f in C['facts'] if not f[0].startswith('[F')))]
    L += ['### (g) THE CORRIGENDUM, (aa) TO (ag) (data/b777_corrigendum.txt and .json): each line entered, each open to the author`s strike']
    L += ['  %-4s %s, as the source holds it %s ; read: %s' % x for x in C['corr']]
    rg = C['registry']
    L += ['### (h) THE REGISTRY LINE [G]: the dated note of row 1.5d-4 (REGISTRY :%s), one block, at %s at the papers` HEAD, sha256 %s ; no row rewritten ; phase1.5/spectral/GRH_CASCADE.md its bytes at the act`s start %s' % (
        rg['row'], rg['span'], rg['block'][:16], rg['cascade_same'])]
    L += ['  ' + rg['note'][:400]]
    L += ['### (i) THE ENTRIES OF [W] (data/b777_author_words.txt, under its head at :2; part 3 :84-:93): %d entries, each with its disposition%s' % (
        c['w'], '' if C['w']['ok'] else ' -- THE ENTRIES NOT AS THE TOOL EXPECTS')]
    for i, t, d_ in C['w']['rows']:
        L += ['  :%d %s' % (i, t), '      %s' % d_]
    L += ['### (j) THE THREE PAPERS OF (6), IN ITS ORDER: each put to the gate, none clean, each entered on the author`s word to its question (data/b777_safe.txt and .json)']
    L += ['  %s %s: the gated repository`s commit %s on %s, the remote main read back %s, private %s, as wanted %s ; question %d, the author`s answer "%s"' % p_ for p_ in C['papers']]
    L += ['']
    # ### (6)(a)'s lines, (8), carried
    L += ['## (6)(a), (11): THE LINES FOR THE MONOGRAPH`S NEXT EDITION, v7.0, AND THE LINES FOR THE AUTHOR`S READ, FROM THE SEAT`S READ BANKS (data/b777_gate_read_<KEY>.txt)']
    for k, t in ORDER6:
        for a, b, x in read_items(k, r'^\s+FOR v7\.0'):
            L.append('  %s :%d-:%d %s' % (k, a, b, x))
    for k, t in ORDER6:
        for a, b, x in read_items(k, r"^\s+FOR THE AUTHOR'S READ"):
            L.append('  %s :%d-:%d %s' % (k, a, b, x))
    L += ['']
    mp = rd('%s_machine_path.txt' % ACT).split(NL)
    mrows = [l for l in mp if re.match(r'^  data/\S+\s+forms \d+ at HEAD', l)]
    L += ['## (8) THE MACHINE PATH (data/b777_machine_path.txt, its foot): %s' % (mp[294] if len(mp) > 294 else 'ABSENT'),
          '### (8)(c) THE PUSHED HISTORY, NOT REWRITTEN AND NO PUSH FORCED: the %d banks holding a form, by bank and commit, no form printed (data/b777_machine_path.txt :49-:293)' % len(mrows)]
    L += mrows
    L += ['  the census beside it (data/b777_misses.txt (2)): a host form in 1,785 of the relay`s 4,500 tracked tool files, on 2,698 lines; the worklists among them, carried', '']
    lean_, comp_ = b776_carried('the Lean act`s second cut'), b776_carried('the act that computes and banks')
    sub = {'F3': fl.get('[F3]'), 'F6': fl.get('[F6]'),
           'lean': (lean_[0][len('  TO the Lean act`s second cut: '):] if len(lean_) == 1 else 'NOT FOUND ONCE'),
           'comp': (comp_[0][len('  TO the act that computes and banks: '):] if len(comp_) == 1 else 'NOT FOUND ONCE')}
    L += ['## (11) CARRIED TO THE ACTS AFTER, ONE LINE EACH']
    L += ['  TO %s: %s' % (a, b % sub) for a, b in CARRIED]
    L += ['### beyond (11), from this act`s own banks']
    L += ['  TO %s: %s' % x for x in CARRIED_OWN]
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b777_steps.json), THE WAITS APART']
    L += ['### row | repository | commit | at | phase | hours since the row before | of which a wait']
    spans = []
    prev_at = OPENING
    for n, r in enumerate(steps, 1):
        a_, b_ = prev_at, r['at']
        wv = sum(max(0.0, (min(ts(b_), ts(w['end'])) - max(ts(a_), ts(w['start']))).total_seconds()) for w in W if w['end']) / 3600.0
        h_ = hours(a_, b_) if n > 1 else 0.0
        spans.append((r['phase'], h_, wv if n > 1 else 0.0))
        L.append('  %3d %-6s %s %s %-12s %5.2f %5.2f' % (n, r['repo'], r['commit'][:8], r['at'][11:19], r['phase'], h_, wv if n > 1 else 0.0))
        prev_at = r['at']
    order = []
    for q_, _h, _w in spans:
        if q_ not in order:
            order.append(q_)
    ph = []
    for p_ in order:
        g_ = [(h_, w_) for q_, h_, w_ in spans if q_ == p_]
        ph.append((p_, len(g_), sum(h_ for h_, _w in g_), sum(w_ for _h, w_ in g_)))
    L += ['### by phase: phase | rows | hours | of which waits | hours less the waits']
    L += ['  %-12s %3d %6.2f %6.2f %6.2f' % (p_, n_, h_, w_, h_ - w_) for p_, n_, h_, w_ in ph]
    tot_h, tot_w = sum(x[2] for x in ph), sum(x[3] for x in ph)
    L += ['  %-12s %3d %6.2f %6.2f %6.2f   (the opening row %s to the last row %s)' % ('all', len(steps), tot_h, tot_w, tot_h - tot_w, OPENING[11:19], steps[-1]['at'][11:19])]
    L += ['### THE WAITS FOR THE AUTHOR`S WORD: question | header | from | to | hours | how the start is read | the events bank`s figure']
    for w in W:
        e_ = w['events']
        L.append('  q%d %-10s %s to %s %5s h ; %s ; events: %s' % (w['k'], w['header'], w['start'][11:19], (w['end'] or 'UNANSWERED')[11:19],
                                                                  ('%.2f' % w['hours']) if w['hours'] is not None else '-', w['how'],
                                                                  ('%s to %s, %s h, %s' % (e_[0], e_[1], e_[2], 'AGREES' if (e_[0] == w['start'][11:19] + 'Z' and w['end'] and e_[1] == w['end'][11:19] + 'Z') else 'DIFFERS')) if e_ else 'NONE'))
    # ### the total from the times themselves (the hours table's figure); the sum of the four figures as printed, each rounded, beside it
    secs_ = sum((ts(w['end']) - ts(w['start'])).total_seconds() for w in W if w['end'])
    L += ['  all waits %.2f h (%d s, from the times) ; the figures as printed, each rounded to the hundredth, sum to %.2f h' % (
        secs_ / 3600.0, secs_, sum(w['hours'] or 0 for w in W))]
    used = hours(OPENING, now)
    ed_at = jl('%s_editions.json' % ACT)['at']
    L += ['## THE CEILING ((R387)(3)): %d hours from the opening row %s, ending 2026-12-04T11:23:48Z ; at this page %.2f h, within by %.2f h ; (4)`s three editions written in one run at %s (data/b777_editions.json), hour %.2f, before hour %d (05:23:48Z) ; nothing dropped by (3)`s default (data/b777_price.txt)' % (
        CEILING_H, OPENING, used, CEILING_H - used, ed_at[11:19], hours(OPENING, ed_at), BEGIN_BY_H), '']
    # ### root
    L += ['## (13) THE ROOT AND THE ROOT`S ANSWER']
    if root:
        last = [l for l in rd('act_roots.txt').split(NL) if l.strip()][-1].split()
        L += ['  the act root %s, chained from %s (%s) over %d items ; data/act_roots.txt`s last line names %s %s ; at %s' % (
            root['root'], root['previous'][:8], root.get('previous_act'), len(root['items']), last[0], last[1][:8], root.get('at'))]
        jt_ = git(RELAY, 'ls-files', '--error-unmatch', 'data/%s_act_root.json' % ACT)[0] == 0
        rc_ = gout(RELAY, 'log', '-n', '1', '--format=%h', '--', 'data/%s_act_root.txt' % ACT)[:8]
        L += ['  the root committed in data/act_roots.txt and data/%s_act_root.txt at relay %s ; its json data/%s_act_root.json %s, host forms %d' % (
            ACT, rc_ or 'NONE', ACT, 'TRACKED' if jt_ else 'UNTRACKED', HM.count(open(root_p, encoding='utf-8').read()))]
    else:
        L += ['  ### NO ACT ROOT BANKED (data/b777_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b777_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s, %d distinct text(s)): %s' % (w['end'] or 'NONE', w['answers'], w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED']
    L += ['']
    # ### N1-N6
    n1 = all(x['verdict'] == 'EQUAL' and not x['returned'] and x['head'] == x['comp'] == x['part2'] and x['src_same'] for x in eds)
    rch = C['mapheads']
    n2 = all(rch.get(s_, (0, -1, 1))[0] == rch.get(s_, (0, -1, 1))[1] and rch.get(s_, (0, -1, 1))[2] == 0 for s_ in ('RESIDUE', 'SURROUND')) and all(
        r[6] == 'AGREES' for r in C['maprows'] if r[0] in ('RESIDUE', 'SURROUND'))
    figs = dict(keys=c['keys'], src=c['src'], frame=c['frame'], orders=c['orders'], carried=c['carried'], facts=c['facts'], corrigendum=c['corrigendum'],
                registry=c['registry'], papers=c['papers'])
    n3 = figs == COUNT10 and c['map'] == sum(mapn.values()) and c['w'] == 9 and c['srcn'] == 8
    gate_keys = [g_ for g_ in gates if re.match(r'^b777_gate_(PATHS|SURR|RES)\.txt$', g_)]
    other = [g_ for g_ in gates if g_ not in gate_keys and not g_.startswith('b777_gate_read_')]
    times = []
    for k, _t in ORDER6:
        g_ = '%s_gate_%s.txt' % (ACT, k)
        m_ = re.search(r', FOR (\w+) \(.*?\) at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)', rd(g_).split(NL)[0])
        times.append((m_.group(1), m_.group(2)) if m_ else (None, None))
    in_order = [t_[0] for t_ in times] == [k for k, _t in ORDER6] and all(t_[1] for t_ in times) and sorted(t_[1] for t_ in times) == [t_[1] for t_ in times]
    host_banks = (sum(r['host'] for r in sc['rows']) if sc else None, sum(r['host'] for r in arows))
    b776r = json.load(io.open(os.path.join(D, 'b776_act_root.json'), encoding='utf-8')).get('root', '')
    b776l = [l.split() for l in rd('act_roots.txt').split(NL) if l.startswith('b776 ')]
    n5 = sc is not None and host_banks == (0, 0) and b776r.startswith(B776_ROOT) and len(b776l) == 1 and b776l[0][1].startswith(B776_ROOT) and (
        root is None or HM.count(open(root_p, encoding='utf-8').read()) == 0)
    rb_ok = all(v in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN') for r in rb for _c, v in r['rows'])
    L += ['## THE NAVIGATOR`S EXPECTATIONS (ferry :69), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- each edition`s composition equal to part 2`s expected digest and its blob at the papers` HEAD the same, its source unchanged; its arm "or differs from it by reference keys returned under (4)(d) alone" VACUOUS, no row of [SRC] reading NOT ENTERED (data/b777_misses.txt (4)), so N1 tested the anchors and the compositions alone' % ('HOLDS' if n1 else 'DOES NOT HOLD'),
          '  (N2) %s -- (7)`s rows for the Residue %s of %s AGREES and for the Surround %s of %s AGREES, DIFFERS 0 in each; the predicate able to fire (planted DIFFERS among (7)`s controls); read with the carrier both ways the Residue`s :309 would DIFFER, the map lacking the carrier (carried to the navigator above)' % (
              'HOLDS ON (7)`S ITEMS' if n2 else 'DOES NOT HOLD', rch.get('RESIDUE', ('?', '?'))[1], rch.get('RESIDUE', ('?',))[0], rch.get('SURROUND', ('?', '?'))[1], rch.get('SURROUND', ('?',))[0]),
          '  (N3) %s -- (10)`s figures %s ; the count %s ; with no figure in (10): the [SRC-N] files %d (eight on seven lines, data/b777_misses.txt (5)), the reference lines of [MAP] %d (part 3`s entries %d), the entries of [W] %d (part 3 :85-:93)' % (
              'HOLDS' if n3 else 'DOES NOT HOLD', ', '.join('%s %d' % kv for kv in sorted(COUNT10.items())), ', '.join('%s %d' % kv for kv in sorted(figs.items())),
              c['srcn'], c['map'], sum(mapn.values()), c['w']),
          '  (N4) %s -- the gate banks` heads in their order and times: %s ; no other paper put to it (other gate banks: %s) ; the events bank`s (43) gives Paths 02:18:28Z, the flags` read before the bank, its head 02:18:36Z' % (
              'HOLDS' if (not other and in_order) else 'DOES NOT HOLD', ' ; '.join('%s at %s' % (k_ or '?', (t_ or '?')[11:19]) for k_, t_ in times), ', '.join(other) or 'NONE'),
          '  (N5) %s -- host forms in the act`s banks at the scans bank %s and in the banks since %d; the act`s root json %s; b776`s root json reads %s and data/act_roots.txt`s b776 line %s after (8)' % (
              'HOLDS TO THIS PAGE' if n5 else 'DOES NOT HOLD', host_banks[0], host_banks[1], ('host forms %d' % HM.count(open(root_p, encoding='utf-8').read())) if root else 'NOT YET WRITTEN',
              b776r[:8], b776l[0][1][:8] if len(b776l) == 1 else 'NOT FOUND ONCE'),
          '  (N6) %s -- every commit before this page read back at its remote (%s); no face composed (%s); no score reader run (%s); no pass in an earlier act`s mode run (%s); the closing commit and its row read back in the closing message' % (
              'HOLDS TO THIS PAGE' if (not face and not scores and not prev and rb_ok) else 'DOES NOT HOLD', 'ALL' if rb_ok else 'NOT ALL',
              'no face bank' if not face else ', '.join(os.path.basename(x) for x in face), 'no scores bank' if not scores else ', '.join(os.path.basename(x) for x in scores),
              'no such bank' if not prev else ', '.join(os.path.basename(x) for x in prev)), '']
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b777_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS (data/b777_defects.txt), EACH BY ITS HEAD']
    L += ['  ' + (re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l).group(1) if re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l) else l.strip()[:160]) for l in dfl]
    L += ['## THE EVENTS: (1) to (%s) (data/b777_events.txt) ; the hook`s refusals in its own bank, never staged' % (ev[-1] if ev else '0')]
    v = '### ### **b777 CLOSED AS A RECORD ACT: COMMITS READ BACK %s ; EDITIONS 3, N1 %s ; N2 %s ; LEDGERS %d, EACH A PREFIX %s ; THE COUNT %s (KEYS %d, [SRC] %d, [SRC-N] %d, [MAP] %d, FRAMES %d, ORDERS %d WITH %d CARRIED, FACT ITEMS %d, CORRIGENDUM %d, REGISTRY %d, [W] %d, PAPERS %d) ; N4 %s ; N5 %s ; N6 %s ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', 'HOLDS' if n1 else 'DOES NOT HOLD', 'HOLDS' if n2 else 'DOES NOT HOLD', len(leds), 'ALL' if all(l[4] for l in leds) else 'NOT ALL',
        'EQUALS (10)`S' if n3 else 'DIFFERS', c['keys'], c['src'], c['srcn'], c['map'], c['frame'], c['orders'], c['carried'], c['facts'], c['corrigendum'], c['registry'],
        c['w'], c['papers'], 'HOLDS' if (not other and in_order) else 'DOES NOT HOLD', 'HOLDS' if n5 else 'DOES NOT HOLD',
        'HOLDS' if (not face and not scores and not prev and rb_ok) else 'DOES NOT HOLD', root['root'][:8] if root else 'NONE',
        'GIVEN' if rootw and rootw[-1]['answer'] else 'NONE', tot_h, tot_w, 'WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN')
    L += ['', v]
    text = NL.join(L) + NL
    k, h, p = id_kinds(text)
    fc, fs, fe = ferry_pass(text, CLOSING, struck, stl)
    print(text)
    print('### THE PAGE SCANNED BEFORE IT IS WRITTEN: identifier kinds %s ; host forms %d ; profile name %d ; ferry hits %d (struck %d, stems %d ; excepted %d)%s ; %d s' % (
        ','.join(k) or 'NONE', h, p, len(fc) + len(fs), len(fc), len(fs), fe, (' at ' + '; '.join(':%d col %d %s' % (i, cc, lb) for lb, i, cc in fc + fs)) if (fc or fs) else '',
        int(time.time() - t0)))
    if k or h or p:
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM OR THE PROFILE NAME -- NOTHING WRITTEN')
    if mode != 'write':
        return 0
    if not root:
        sys.exit('### NO ACT ROOT -- THE PAGE IS WRITTEN AFTER THE ROOT -- NOTHING WRITTEN')
    with open(os.path.join(D, CLOSING), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('written data/%s: %d lines, sha256 %s' % (CLOSING, text.count(NL), sha(text.encode('utf-8'))[:16]))
    return 0


def sc_sha(sc, p):
    # ### the digest the scans bank recorded for bank p; a bank whose bytes differ from it now is scanned again at the closing
    for r in sc['rows']:
        if r['bank'] == p:
            return r.get('sha256')
    return None


if __name__ == '__main__':
    if len(sys.argv) != 3 or (sys.argv[1], sys.argv[2]) not in (('scans', 'dry'), ('scans', 'bank'), ('closing', 'dry'), ('closing', 'write')):
        sys.exit(__doc__)
    sys.exit((scans if sys.argv[1] == 'scans' else closing)(sys.argv[2]))
