# -*- coding: utf-8 -*-
"""tools/b791_close.py -- b791, (R401)(2) on the author's answer of 2026-12-10T00:38:03Z ("Close by the record close"): THE RECORD CLOSE.
b790's close tool (tools/b790_close.py, read whole at this act's Component 4) under this act's name: its helpers, its scans, its read-backs,
its transcript reader and its hours carried unchanged in what they read; its page cut to this act's objects -- the census of (4)(a), the
three design points of (4)(b), the statement of (4)(c) with its instance, the tag of (5), the prints of (6), the plan of (4)(d), the order's
line of (7), the four corrigendum lines (da) to (dd), the four entries of [W], the clauses of (2), the list of (3)(d); the count of (9);
the expectations (N1) to (N5) of the ferry :67; what (11) leaves to the acts after, each by one line. Committed before any run.

(2): "Its close is the close of a Lean act as b785's was where (4)(c) compiles and (5) cuts a tag; where no Lean compiles, a record close
in the words of (R390)(2), with this act's banks in G-ACTROOT-BANKED's list and data/b791_closing.txt as its one closing page."
(4)(c) compiled and (5) cut v0.50; the Lean close's registration gate read NOT CLEAR on [U3] alone, and the author answered at the halt
(data/b791_put_1.json ; data/b791_events.txt (47)): the record close, no lock and no pre-run, the gate's NOT CLEAR and the eight letters
carried to the next act.

What this tool changes from b790's: three repositories read back (the relay, the papers and SIDE-explicit-formula), the gated repository
read for no commit after the act's start ((14)); no editions, gates or entries; the count of (9) in place of (8); the expectations of
(R401)'s ferry :67, read from the census, the plan, the prints and the scans; the carries of (11).

  python -X utf8 -u tools/b791_close.py scans dry|bank
  python -X utf8 -u tools/b791_close.py closing dry|write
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
import b791_worklist as K   # noqa: E402
import b779_gate as GT      # noqa: E402   ### ids_hit, the kinds the gate reads
import b790_keys as KT      # noqa: E402   ### ids(), the identifiers the scans plant (never printed)
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b791'
PREV = 'b790'
NL = '\n'
PP = K.PP
EF = K.EF_DIR
GATED = K.GATED_DIR
OPENING = '2026-12-09T18:22:30Z'   # ### the opening row, step 1 (relay 3837a53c), the ceiling's start ((R401)(3)(a))
CEILING_H = 8
CEILING_END = '2026-12-10T02:22:30Z'
PLAN_BY = '2026-12-09T22:53:06Z'   # ### (3)(b)-(c): the plan begun by hour 4.51 (data/b791_price.txt), the hour the close must begin
SCANS = 'b791_close_scans'
CLOSING = 'b791_closing.txt'
ROOT_HEADER = 'Next act'
HOOK_BANK = 'data/b791_hook_refusals.txt'      # ### the hook's own bank, appended by the hook alone and never staged
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md', 'EMERGING_RESEARCH_PROGRAMMES.md')
LEDGERS_RELAY = ('data/act_roots.txt', 'data/b675_corrigenda.txt')
GATED_AT = 'd14b7b09'   # ### the gated repository's main at the act's start ((R401) scope line); (14): it takes no file at this act
FAMILY_FILE = 'SIDEExplicitFormula/Schema/ZQ/Family.lean'
U3_LETTERS = ('c', 'd', 'e', 'i', 'j', 'l', 'p', 't')   # ### data/b791_events.txt (47): the letters [U3] refuses, carried on the author's word
TEXT_QUESTIONS = ()     # ### no question put in a message's text at this act
HOST_STOPS = ()         # ### no stop of the host at this act; the harness's moves of the probes are events (28), (34), (42)
# ### (9)'s count as the ruling gives it: one disposition each
COUNT9 = dict(modules=19, classes=4, design_points=3, statement=1, tag=1, prints=1, plan=1, order_line=1, corrigendum=4, w=4, clauses=19, list=1)
# ### the clauses of (2): (R396)(2)(a) to (h), (R397)(2)(l) and (m), (R399)(2)(p), (r) and (s), and (R401)(2)(t), (w), (x), (y), (z) and (aa),
# ### each with the step at which it was used or the words NOT USED, the seat's reading of the record
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay ad16955e, 18:24:06Z): amendment row 1, the four runs moved to '
     'the deposit act ; data/b791_remote_heads.txt read in the post-push suite`s place (below) ; data/b791_events.txt (7)'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b791-preroot made at HEAD in the relay for its first push (step rows at 1f36c5d6, 18:25:01Z) and in '
     'the papers for 6d765113, push-b791-family in SIDE-explicit-formula for a0202fa4, each moved forward for every later push, nothing deleted '
     '(the captures data/b791_<repository>_push-b791-*_push_out.txt)'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R401)`s words (data/b791_events.txt (4)) ; no '
     'amendment row after row 1 and no standing repair at an answer, so no arm set again'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the probes of the standing parts and the act part run with their output outside '
     'the tracked tree (data/b791_events.txt (28), (34), (42)) ; the seat`s readers in the scratch folder wrote nothing to the tree'),
    ('(R396)(2)(e)', 'BANKS PUSHED BEFORE THE LOCK, THE PUSH CHECK READ BEFORE EACH PUSH', 'IN PART: the record close takes no lock ; each push by '
     'the one-call tool with its step row committed before it, its capture banked'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries '
     'its actor and its tag in the counter`s form, counted on this page ; the rows after the root in data/b791_events_postseal.txt by append.py, below'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'USED at the registration gate`s NOT CLEAR on [U3] (00:27:02Z): every route read, the '
     'mend in the act`s own module found unable to reach what [U3] reads, the positive control read, the question put through the composer '
     '(data/b791_put_1.json) and answered at 00:38:03Z, "Close by the record close" (data/b791_events.txt (47))'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every route and commit: the flag read, never set, no restart (scratch flagnow791.py)'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: pp 6d765113 (19:50:59Z, step 30), the order line [O] at OPEN_TRAILS :20868, pushed and read back '
     '1 OF 1 EQUAL (data/b791_ledgers_readback.txt) ; its step row committed before the push'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'BROKEN ONCE: a Read before it after the summary of 20:39:14Z (data/b791_defects.txt '
     '(k)) ; kept after the summaries of 18:34:39Z, 19:10:41Z, 19:46:46Z, 21:05:59Z, 21:28:21Z, 21:55:29Z, 23:56:44Z and 00:43:04Z'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay ad16955e, 18:24:06Z), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above ; no check run a second time into the tree'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST AFTER A SUMMARY, THE OPENING LINE OF THE PROGRESS NOTE', 'BROKEN ONCE as (R397)(2)(m) above ; the '
     'progress note written at the close opens with the chain read`s command'),
    ('(R401)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the stage branches moved forward by the one-call tool'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT, AND NO QUESTION', 'USED at each dry that found a tool wrong, each mend a new commit before the '
     'run and an event: the price tool 07d3730c ; the census tool f103439f, 8396e472, a7b12fe7 ; the design-point tool 8659ac28 ; the dispatch tool '
     'e83a3530 ; the plan tool 64dd429b, a28634eb ; the ledger tool 9ccf8060 ; the act module a81d4645, cfbea27b, 0bbc7b54 ; no question put for one'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the [U3] halt (data/b791_put_1.json) and the root`s question, each banked by '
     'rootprompt.py put and asked as banked ; no question in a message`s text'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY', 'USED at the dry of each tool that writes: the price, census, design-point, '
     'plan, ledger, prints and ceiling tools, the face, and this page (its dry before its write)'),
    ('(R401)(2)(z)', 'THE CHAIN READ THE NEXT CALL AFTER A SUMMARY', 'BROKEN ONCE as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE OF AN EDITION HOLDING A ZERO`S FIGURE QUOTED', 'KEPT: no line of a paper`s edition quoted in a report of this act ; this '
     'page refuses the located zero`s figures before it is written'),
)
PATH_RX = re.compile(r'(?i:[A-Z]:[\\/]+Users[\\/]+)|(?i:/[a-z]/Users/)')
ZERO_RX = re.compile(r'16\.2\d|0\.953')   # ### (14): the located zero's figures past the unit, refused on the page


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


def tsf(s):
    s = s.rstrip('Z')
    return datetime.datetime.strptime(s, '%Y-%m-%dT%H:%M:%S.%f' if '.' in s else '%Y-%m-%dT%H:%M:%S').replace(tzinfo=datetime.timezone.utc)


def secs(a, b):
    return int(round((tsf(b) - tsf(a)).total_seconds()))


def ms(n):
    return '%d min %d s' % (n // 60, n % 60) if n is not None else '-'


def jl(name):
    return json.load(io.open(os.path.join(D, name), encoding='utf-8'))


def rd(name):
    return io.open(os.path.join(D, name), encoding='utf-8').read()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def short(t, n=260):
    return t[:n] + (' ...' if len(t) > n else '')


# ### ------------------------------------------------------------------ THE SCANS (b790's, this act's names)
def banks(exclude=()):
    out = sorted('data/' + f for f in os.listdir(D) if f.startswith(ACT + '_') and os.path.isfile(os.path.join(D, f))
                 and not f.endswith(('.gz', '.png')) and f not in exclude)
    return out + ['data/act_current.json']


def profile_name():
    return os.path.basename(os.path.expanduser('~'))


def profile_short():
    try:
        import ctypes
        home = os.path.expanduser('~')
        buf = ctypes.create_unicode_buffer(1024)
        n = ctypes.windll.kernel32.GetShortPathNameW(home, buf, 1024)
        s = os.path.basename(buf.value) if n else ''
        return s if s and s.lower() != os.path.basename(home).lower() else ''
    except Exception:
        return ''


def path_forms(text):
    return len(PATH_RX.findall(text))


def id_kinds(text):
    k = sorted(set(GT.ids_hit(text)))
    h = HM.count(text)
    low = text.lower()
    p = (low.count(profile_name().lower()) if profile_name() else 0) + (low.count(profile_short().lower()) if profile_short() else 0)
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
    _c, s, _e = ferry_pass('a line.' + NL + planted + NL, 'planted', struck, stl) if planted else ([], [], 0)
    out.append(('PLANTED: a line carrying the first of banned_terms` stems found by the stem arm (the stem never printed)', bool(s)))
    c0, s0, _e0 = ferry_pass('a clean line of the record.' + NL, 'planted', struck, stl)
    out.append(('a clean line: no struck clause and no stem', not c0 and not s0))
    out.append(('the struck clauses read from data/STRUCK_CLAUSES.md (%d) and the stems from their owners (%d)' % (len(struck), len(stl)),
                len(struck) > 0 and len(stl) > 0))
    ids = KT.ids()
    k1, _h1, _p1 = id_kinds('x %s y' % ids[0]) if ids else ([], 0, 0)
    out.append(('PLANTED: a line carrying the first identifier the keys tool reads finds a kind (the value never printed)', bool(k1)))
    f0 = HM.forms(HM.paths()[0])[0]
    _k2, h2, _p2 = id_kinds('x %s y' % f0) if f0 else ([], 0, 0)
    out.append(('PLANTED: a line carrying a form of the papers` folder counted by the host mask (the form never printed)', h2 >= 1))
    _k3, _h3, p3 = id_kinds('x Users/%s/y' % profile_name())
    out.append(('PLANTED: a line carrying the profile`s folder name counted (the name never printed)', p3 == 1))
    sn = profile_short()
    out.append(('the profile folder`s short name read from the system (never printed)', bool(sn)))
    _k5, _h5, p5 = id_kinds('x %s y' % sn) if sn else ([], 0, 0)
    out.append(('PLANTED: a line carrying the profile folder`s short name alone counted (the name never printed)', p5 == 1))
    pd = 'x ' + 'C:' + '/' + 'Us' + 'ers/ABCDEF~1/AppData/y'
    out.append(('PLANTED: a line carrying a profile path in its drive form with a short name counted by the path arm', path_forms(pd) == 1))
    pz = 'x ' + '/c' + '/Us' + 'ers/abc/y'
    out.append(('PLANTED: a line carrying a profile path in its shell form counted by the path arm', path_forms(pz) == 1))
    cl = 'a clean line of the record, with a made-up short form ABCDEF~1 alone.'
    k4, h4, p4 = id_kinds(cl)
    out.append(('a clean line: no kind, no host form, no profile name, no profile path', not k4 and not h4 and not p4 and path_forms(cl) == 0))
    return out


def run_scans(names, struck, stl):
    rows, hits = [], []
    for p in names:
        b = open(os.path.join(RELAY, *p.split('/')), 'rb').read()
        t = b.decode('utf-8', 'replace')
        c, s, e = ferry_pass(t, p, struck, stl)
        k, h, pr = id_kinds(t)
        rows.append(dict(bank=p, bytes=len(b), sha256=sha(b), lines=t.count(NL), struck=len(c), stems=len(s), excepted=e, kinds=k, host=h, profile=pr,
                         ppath=path_forms(t)))
        hits += [(p, i, col, lbl) for lbl, i, col in c + s]
    return rows, hits


def flagged(r):
    return bool(r['kinds'] or r['host'] or r['profile'] or r.get('ppath'))


def scans(mode):
    t0 = time.time()
    struck, _un = FS.parse_record()
    stl = FS.stems()
    ctl = scan_controls(struck, stl)
    names = banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = run_scans(names, struck, stl)
    nk = [r for r in rows if flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R401)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b791_close.py scans)' % (ACT, utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s'
         % ACT, '### own pass (_scan_both: the struck clauses of data/STRUCK_CLAUSES.md and the stems read from their owners, each excepted use apart); the',
         '### identifier scan by the gate`s kinds (tools/b779_gate.py ids_hit), the host`s folders by tools/standing/hostmask.py`s count, the profile`s',
         '### folder by its long and short names read from the system, and a profile path in its drive or shell form. By place, line and kind alone: no',
         '### line`s text and no value printed. A ferry hit is a string, not a fault; the reader rules each. The hook`s own bank (%s) is among the' % HOOK_BANK,
         '### banks, counted as any other, and named apart under N5 on the closing page.', '',
         '## THE CONTROLS FIRST']
    L += ['  %-150s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED') for w, v in ctl]
    L += ['', '## THE BANKS: bank | bytes | lines | struck | stems | excepted | identifier kinds | host forms | profile name | profile paths']
    L += ['  %-56s %9d %6d | %d | %d | %d | %s | %d | %d | %d' % (r['bank'], r['bytes'], r['lines'], r['struck'], r['stems'], r['excepted'],
                                                                  ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in rows]
    L += ['', '## THE FERRY HITS, BY PLACE (bank :line col, the label; each read by hand)']
    L += ['  %s :%d col %d  %s' % h for h in hits] or ['  NONE']
    L += ['', '## THE BANKS WITH AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME OR A PROFILE PATH: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in nk) or 'NONE')]
    v = '### ### **THE SCANS: BANKS %d ; FERRY HITS %d (STRUCK %d, STEMS %d ; EXCEPTED USES %d) ; IDENTIFIER KINDS %d BANKS ; HOST FORMS %d ; PROFILE NAME %d ; PROFILE PATHS %d IN %d BANKS ; CONTROLS %d OF %d AS WANTED ; %d s ; %s.**' % (
        len(rows), len(hits), sum(r['struck'] for r in rows), sum(r['stems'] for r in rows), sum(r['excepted'] for r in rows),
        sum(1 for r in rows if r['kinds']), sum(r['host'] for r in rows), sum(r['profile'] for r in rows), sum(r['ppath'] for r in rows),
        sum(1 for r in rows if r['ppath']), sum(1 for _w, x in ctl if x), len(ctl),
        int(time.time() - t0), ('WRITTEN' if mode == 'bank' else 'DRY, NOTHING WRITTEN') if ok else 'A CONTROL NOT AS WANTED, NOTHING WRITTEN')
    L += ['', v]
    text = NL.join(L) + NL
    k, h, p = id_kinds(text)
    if k or h or p or path_forms(text):
        sys.exit('### THE SCANS BANK WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME OR A PROFILE PATH -- NOTHING PRINTED OR WRITTEN')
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
def remote_ref(repo, ref='refs/heads/main'):
    r = subprocess.run(['git', '-C', repo, 'ls-remote', 'origin', ref], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        return None, 'FAILED exit %d' % r.returncode
    return ((r.stdout.split() or [''])[0] or None), 'read'


def remote_tag(repo, tag):
    """the tag's peeled commit at the remote, by one ls-remote of the tag's two refs"""
    r = subprocess.run(['git', '-C', repo, 'ls-remote', 'origin', 'refs/tags/%s' % tag, 'refs/tags/%s^{}' % tag], capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    if r.returncode:
        return None, None, 'FAILED exit %d' % r.returncode
    obj, peeled = None, None
    for l in r.stdout.split(NL):
        c = l.split()
        if len(c) == 2:
            if c[1].endswith('^{}'):
                peeled = c[0]
            else:
                obj = c[0]
    return obj, peeled or obj, 'read'


def read_backs():
    steps = jl('%s_steps.json' % ACT)['rows']
    out = []
    for name, repo, base, key in (('relay', RELAY, K.PRE_RELAY, 'relay'), ('PLACE-papers', PP, K.PRE_PP, 'pp'),
                                  ('SIDE-explicit-formula', EF, K.EF_BASE, 'SIDE-explicit-formula')):
        commits = gout(repo, 'rev-list', '--reverse', '%s..HEAD' % base).split()
        rowc = [r['commit'] for r in steps if r['repo'] == key]
        rm, how = remote_ref(repo)
        rows = []
        for c in commits:
            if rm is None:
                rows.append((c, 'UNREAD'))
                continue
            rc = subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', c, rm], capture_output=True).returncode
            rows.append((c, 'AT THE REMOTE MAIN' if c == rm else ('AN ANCESTOR OF THE REMOTE MAIN' if rc == 0 else 'NOT AT THE REMOTE')))
        out.append(dict(repo=name, remote=rm, how=how, head=gout(repo, 'rev-parse', 'HEAD'), rows=rows, base=base,
                        step_rows=len(rowc), step_rows_in=all(any(c.startswith(x[:8]) or x.startswith(c[:8]) for c in commits) for x in rowc)))
    grm, ghow = remote_ref(GATED)
    gat = gout(GATED, 'rev-parse', GATED_AT)
    gated = dict(remote=grm, how=ghow, at=gat, head=gout(GATED, 'rev-parse', 'HEAD'), clean=gout(GATED, 'status', '--porcelain') == '',
                 after=gout(GATED, 'rev-list', '%s..HEAD' % gat).split() if gat else ['?'])
    return out, gated


def ledgers():
    out = []
    for f in LEDGERS_PP:
        old = git(PP, 'show', '%s:%s' % (K.PRE_PP, f))[1]
        new = git(PP, 'show', 'HEAD:%s' % f)[1]
        pre = new.startswith(old) and len(new) >= len(old)
        out.append(('PLACE-papers', f, len(old), len(new), pre, new.count(b'\n') - old.count(b'\n'), 'A PREFIX' if pre else 'NOT A PREFIX'))
    for f in LEDGERS_RELAY:
        old = git(RELAY, 'show', '%s:%s' % (K.PRE_RELAY, f))[1]
        new = open(os.path.join(RELAY, *f.split('/')), 'rb').read()
        pre = new.startswith(old) and len(new) >= len(old)
        out.append(('relay', f, len(old), len(new), pre, new.count(b'\n') - old.count(b'\n'), 'A PREFIX' if pre else 'NOT A PREFIX'))
    return out


def changes(repo, base):
    st = gout(repo, 'diff', '--name-status', base, 'HEAD').split(NL)
    return [l.split('\t') for l in st if l.strip()]


# ### ------------------------------------------------------------------ THE TRANSCRIPT'S QUESTIONS AND ANSWERS, QUESTION BY QUESTION
def transcripts():
    return [os.path.join(os.path.expanduser('~'), '.claude', 'projects', 'D--', x + '.jsonl') for x in [K.SESSION_ID] + [y[0] for y in K.SESSIONS_AFTER]]


def asks():
    calls, out, done = {}, [], set()
    for path in transcripts():
        with io.open(path, encoding='utf-8', errors='replace') as fh:
            for raw in fh:
                if 'AskUserQuestion' not in raw and not ('"answers"' in raw and '"toolUseResult"' in raw) and '"tool_result"' not in raw:
                    continue
                try:
                    o = json.loads(raw)
                except ValueError:
                    continue
                t_ = o.get('timestamp')
                if not t_ or o.get('type') not in ('assistant', 'user') or t_ < OPENING:
                    continue
                c = (o.get('message') or {}).get('content')
                if not isinstance(c, list):
                    continue
                for b in c:
                    if not isinstance(b, dict):
                        continue
                    if b.get('type') == 'tool_use' and b.get('name') == 'AskUserQuestion' and b.get('id') not in done:
                        qs = (b.get('input') or {}).get('questions') or []
                        calls[b.get('id')] = (t_, [(q.get('question') or '') for q in qs], [q.get('header') for q in qs])
                    elif b.get('type') == 'tool_result' and b.get('tool_use_id') in calls:
                        a_t, qs, hs = calls.pop(b['tool_use_id'])
                        done.add(b['tool_use_id'])
                        tur = o.get('toolUseResult')
                        ans = tur.get('answers') if isinstance(tur, dict) else None
                        out.append(dict(ask=a_t, end=t_, questions=qs, headers=hs, answers=ans if isinstance(ans, dict) else {}))
    out += [dict(ask=a_t, end=None, questions=qs, headers=hs, answers={}) for a_t, qs, hs in calls.values()]
    return out


def puts():
    out = []
    for p in sorted(glob.glob(os.path.join(D, '%s_put_*.json' % ACT)), key=lambda x: int(re.search(r'_put_(\d+)\.json$', x).group(1))):
        out.append((int(re.search(r'_put_(\d+)\.json$', p).group(1)), json.load(io.open(p, encoding='utf-8'))))
    return out


def push_captures():
    t = rd('%s_relay_push-b791-preroot_push_out.txt' % ACT)
    return re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', t)


def answer_of(h, q):
    a = h['answers']
    if q in a:
        return a[q]
    m = [v for k_, v in a.items() if k_.strip()[:120] == q.strip()[:120]]
    return m[0] if len(m) == 1 else None


def waits():
    A = asks()
    caps = push_captures()
    relay_rows = [r['at'] for r in jl('%s_steps.json' % ACT)['rows'] if r['repo'] == 'relay']
    out = []
    for k, j in puts():
        for qi, q in enumerate(j['questions']):
            qt = (q.get('question') or '').strip()
            hits = [a for a in A if any(x.strip()[:120] == qt[:120] for x in a['questions'])]
            h = hits[-1] if hits else None
            ask, end = (h['ask'], h['end']) if h else (None, None)
            last = max([r for r in relay_rows if ask and ts(r) <= ts(ask)], key=ts) if ask and any(ts(r) <= ts(ask) for r in relay_rows) else None
            prior = [c for c in caps if ask and ts(c) <= ts(ask) and (last is None or ts(c) >= ts(last))]
            push = prior[-1] if prior else None
            ans = answer_of(h, q.get('question') or '') if h else None
            fq = secs(ask, end) if (ask and end) else None
            out.append(dict(k=k, qi=qi + 1, header=q['header'], put=j['at'], ask=ask, push=push, last_row=last,
                            start=(ask or j['at']), end=end, wait=fq, answer=ans, asked=len(hits), call_q=len(j['questions'])))
    return out, A


# ### ------------------------------------------------------------------ THE OBJECTS OF (4) TO (7), EACH FROM ITS BANK
def foot(name, lead='### ###'):
    p = os.path.join(D, name)
    if not os.path.isfile(p):
        return 'ABSENT'
    L = [l for l in rd(name).split(NL) if l.startswith(lead)]
    return L[-1] if L else 'NO VERDICT LINE'


MOD_RX = re.compile(r'^  (\S+\.lean)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$')
CLASS_RX = re.compile(r'^  (FORM-FREE|BY THE DISCRIMINANT|BY THE FORM\'S SHAPE|BY A BOUND AT -23): (\d+) declarations, (\d+) lines\s*$')


def census():
    t = rd('%s_family_census.txt' % ACT).split(NL)
    mods = [m.groups() for m in (MOD_RX.match(l) for l in t) if m]
    cls = [m.groups() for m in (CLASS_RX.match(l) for l in t) if m]
    half = [l.strip() for l in t if l.startswith('  FORM-FREE OR BY THE DISCRIMINANT: ')]
    rows = jl('%s_census_rows.json' % ACT)['rows']
    per = {}
    for r in rows:
        per[r['file']] = per.get(r['file'], 0) + 1
    hm = re.search(r'(\d+) of all (\d+) lines \(([\d.]+)%\)', half[0]) if half else None
    return dict(mods=mods, cls=cls, half=half[0] if half else '', per=per, nrows=len(rows), ff_disc=int(hm.group(1)) if hm else None,
                all_lines=int(hm.group(2)) if hm else None, outside=[l.strip() for l in t if l.startswith('  OUTSIDE THE CENSUS BY [P](2)') or
                                                                  l.startswith('  stated for any sequence') or l.startswith('  ZQ/CeilingWitness.lean')])


def plan():
    t = rd('%s_family_plan.txt' % ACT).split(NL)
    pts = [l.strip() for l in t if re.match(r'^  (ONE|TWO|THREE): ', l)]
    acts = [l.strip() for l in t if re.match(r'^  (T\d-[a-e]|T\d)\s+\d\s', l)]
    t1 = [l for l in t if l.startswith('  TIER 1: ') and ' lines, ' in l]
    all3 = [l for l in t if l.startswith('  THE THREE TIERS TOGETHER: ')]
    nav = [l for l in t if l.startswith('  THE NAVIGATOR`S FIGURE: ')]
    opening = [l.strip() for l in t if l.startswith('  THE OPENING ACT: ')]
    stmt = [l.strip() for l in t if l.startswith('  "The statement of the family')]
    reads = [l.strip() for l in t if re.match(r'^  read \d: ', l)]
    t1n = int(re.match(r'^  TIER 1: (\d+) lines', t1[0]).group(1)) if t1 else None
    alln = int(re.match(r'^  THE THREE TIERS TOGETHER: (\d+) lines', all3[0]).group(1)) if all3 else None
    return dict(pts=pts, acts=acts, t1=t1[0].strip() if t1 else '', all3=all3[0].strip() if all3 else '', nav=nav[0].strip() if nav else '',
                t1n=t1n, alln=alln, opening=opening[0] if opening else '', stmt=stmt[0] if stmt else '', reads=reads,
                noleft=any(l.startswith('  NO POINT IS LEFT FOR THE BUILD`S OPENING STEP') for l in t), foot=foot('%s_family_plan.txt' % ACT))


def prints():
    t = rd('%s_axiom_prints.txt' % ACT).split(NL)
    c = [l for l in t if l.startswith('## THE COUNT: ')]
    line = c[-1] if c else ''
    m = re.search(r'names (\d+) ; printed (\d+) ; within \[propext, Classical\.choice, Quot\.sound\] (\d+) ; none (\d+) ; outside or sorryAx (\d+) ; absent (\d+)', line)
    return dict(line=line, names=int(m.group(1)) if m else None, printed=int(m.group(2)) if m else None,
                within=(int(m.group(3)) + int(m.group(4))) if m else None, outside=int(m.group(5)) if m else None,
                tag_yes='at the clone and at the remote: YES' in line)


def corrigendum():
    t = rd('%s_corrigendum.txt' % ACT).split(NL)
    return [(m_.group(1), i_) for i_, l_ in enumerate(t, 1) for m_ in [re.match(r'^  \((d[a-d])\) ', l_)] if m_]


def wentries():
    aw = rd('%s_author_words.txt' % ACT).split(NL)
    return [(i, l.strip()) for i, l in enumerate(aw, 1) if re.match(r'^\[W\d+\]', l)]


def counts_of(bank, rx):
    return re.findall(rx, rd(bank), re.M)


def tags(bank):
    t = rd(bank)
    return dict(claim=len(re.findall(r'\[CLAIM ;', t)), close=len(re.findall(r'\[CLOSE ;', t)), repeat=len(re.findall(r'; REPEAT ', t)),
                new=len(re.findall(r'; NEW\]', t)))


def sc_sha(sc, p):
    for r in sc['rows']:
        if r['bank'] == p:
            return r.get('sha256')
    return None


# ### ------------------------------------------------------------------ THE PAGE
def closing(mode):
    t0 = time.time()
    root_p = os.path.join(D, '%s_act_root.json' % ACT)
    root = json.load(io.open(root_p, encoding='utf-8')) if os.path.isfile(root_p) else None
    rb, gated = read_backs()
    leds = ledgers()
    W, A = waits()
    CE, PL, PR = census(), plan(), prints()
    corr, wl = corrigendum(), wentries()
    steps = jl('%s_steps.json' % ACT)['rows']
    sc = jl(SCANS + '.json') if os.path.isfile(os.path.join(D, SCANS + '.json')) else None
    struck, _un = FS.parse_record()
    stl = FS.stems()
    after = [p for p in banks(exclude=(CLOSING, SCANS + '.txt', SCANS + '.json'))
             if sc is None or p not in set(r['bank'] for r in sc['rows'])
             or sha(open(os.path.join(RELAY, *p.split('/')), 'rb').read()) != sc_sha(sc, p)]
    arows, ahits = run_scans(after, struck, stl)
    percommit = counts_of('%s_address_scan_commits.txt' % ACT, r'\*\*PREVIOUS ADDRESS: (\d+) ; THE AUTHOR`S NAME: (\d+) ; PREVIOUS NAME: (\d+) ; THE ORCID: (\d+) ;')
    ev = counts_of('%s_events.txt' % ACT, r'^    \((\d+)\) ')
    dfl = [l for l in rd('%s_defects.txt' % ACT).split(NL) if re.match(r"^    \(([a-z]'?)\) ", l)]
    df = [re.match(r"^    \(([a-z]'?)\) ", l).group(1) for l in dfl]
    tev, tdf = tags('%s_events.txt' % ACT), tags('%s_defects.txt' % ACT)
    misses = [l for l in rd('%s_misses.txt' % ACT).split(NL) if re.match(r'^\s+\(\d+\) ', l)]
    hk = {}
    hraw = open(os.path.join(RELAY, *HOOK_BANK.split('/')), encoding='utf-8', errors='replace').read().split(NL) if os.path.isfile(os.path.join(RELAY, *HOOK_BANK.split('/'))) else []
    for l in hraw:
        c_ = l.split(' | ')
        if len(c_) > 2 and re.match(r'^\s*\d{4}-\d\d-\d\dT', c_[0]):
            hk[c_[1].strip()] = hk.get(c_[1].strip(), 0) + 1
    hk_rows = len([l for l in hraw if l.strip()])
    now = utc()
    rootq = [(k, j) for k, j in puts() if j['questions'][0]['header'] == ROOT_HEADER]
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    otherw = [w for w in W if w['header'] != ROOT_HEADER]
    rh = foot('%s_remote_heads.txt' % ACT)
    tobj, tpeel, thow = remote_tag(EF, K.WEIL_TAG[0])
    tag_ok = tpeel == K.WEIL_TAG[2] and tobj == K.WEIL_TAG[1]
    fam_at = git(EF, 'cat-file', '-e', '%s:%s' % (K.WEIL_TAG[2], FAMILY_FILE))[0] == 0
    fam_lines = git(EF, 'show', '%s:%s' % (K.WEIL_TAG[2], FAMILY_FILE))[1].count(b'\n') if fam_at else 0
    efchg = changes(EF, K.EF_BASE)
    lj = jl('%s_ledgers.json' % ACT)
    oline = []
    for x in lj['lines']:
        L_ = git(PP, 'show', 'HEAD:%s' % x['file'])[1].split(b'\n')
        ln_ = L_[x['line'] - 1] if 0 < x['line'] <= len(L_) else b''
        oline.append((x['key'], x['file'], x['line'], sha(ln_) == x['sha256']))
    L = ['%s -- THE CLOSING RECORD, UNDER (R401): THE PLAN ACT FOR THE CONTROL`S FAMILY AS ONE THEOREM, UNDER W-ORD-ZQ-FAMILY: A CENSUS OF NINETEEN MODULES, THREE DESIGN POINTS ANSWERED, THE STATEMENT COMPILED AS A DEFINITION WITH ITS INSTANCE AT THE CONTROL, THE TAG v0.50, THE BUILD PRICED AND CUT INTO EIGHT ACTS ; NOTHING OF THE BUILD BEGUN ; A RECORD CLOSE ON THE AUTHOR`S WORD (%s; tools/b791_close.py closing)' % (ACT, now), '']
    L += ['### (R401)(2): the close of a Lean act as b785`s where (4)(c) compiles and (5) cuts a tag. (4)(c) compiled and (5) cut v0.50; the Lean close`s',
          '### registration gate read NOT CLEAR on [U3] alone, and on the author`s answer at that halt (2026-12-10T00:38:03Z, "Close by the record close")',
          '### this close is a record close in the words of (R390)(2): no lock and no pre-run, the gate`s NOT CLEAR and the eight letters carried to the',
          '### next act. The commits read back at each remote; the tag at the kernel`s remote; the ledgers` old bytes a prefix of their new; the address,',
          '### ferry and identifier scans over every commit and bank; the count of (9) with each item`s disposition; the hours by step with the waits',
          '### apart; the root`s answer. No value of a zero of the control is printed on this page beyond the height to the unit and the real part to',
          '### four places ((14)).',
          'COUNTER: EVENTS %d ; DEFECTS %d ; CLAIM %d, CLOSE %d ; REPEAT %d, NEW %d (the events and defects banks, read now)' % (
              len(ev), len(df), tev['claim'] + tdf['claim'], tev['close'] + tdf['close'], tev['repeat'] + tdf['repeat'], tev['new'] + tdf['new']), '']
    # ### the commits
    L += ['## (N5): THE COMMITS, READ BACK AT EACH REMOTE (one ls-remote per repository, each commit an ancestor of or equal to the remote`s main)']
    for r in rb:
        nat = [c for c, v in r['rows'] if v not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
        L.append('  %s: the remote main %s (%s), HEAD %s ; commits from %s %d (the step rows` %d among them: %s) ; read back at the remote %d ; not at the remote %s' % (
            r['repo'], (r['remote'] or 'NONE')[:8], r['how'], r['head'][:8], r['base'][:8], len(r['rows']), r['step_rows'], 'ALL' if r['step_rows_in'] else 'NOT ALL',
            len(r['rows']) - len(nat), ', '.join(c[:8] for c in nat) or 'NONE'))
        L += ['      %s %s' % (c[:8], v) for c, v in r['rows']]
    L += ['  Leveled-Foundations-Safe ((14): it takes no file at this act): the remote main %s (%s), the act`s start %s, the clone`s HEAD %s, clean %s ; commits after the act`s start %d' % (
        (gated['remote'] or 'NONE')[:8], gated['how'], (gated['at'] or '?')[:8], gated['head'][:8], gated['clean'], len(gated['after']))]
    L += ['  (2)(a): the remote heads in the post-push suite`s place (data/b791_remote_heads.txt): %s' % rh,
          '  the commits after this page (the closing commit and its step row) are pushed after it and read back in the closing message', '']
    # ### (1)
    L += ['## (1): b790 AT ITS WEIGHT AND THE CORRIGENDUM (data/b791_corrigendum.txt ; data/b791_events.txt (16))',
          '  the corrigendum bank`s foot: %s' % foot('%s_corrigendum.txt' % ACT),
          '  the corrigendum lines (da) to (dd), each entered in this act`s corrigendum bank and each open to the author`s strike: %s' % (
              ' ; '.join('(%s) at the bank :%d' % (a_, i_) for a_, i_ in corr)), '']
    # ### (4)(a)
    L += ['## (4)(a): THE CENSUS OF THE NINETEEN MODULES AT v0.49 (data/b791_family_census.txt, by tools/b791_census.py ; the rows data/b791_census_rows.json)',
          '### module | declarations | FORM-FREE | BY THE DISCRIMINANT | BY THE FORM`S SHAPE | BY A BOUND AT -23 | OUTSIDE A DECLARATION | lines']
    for m in CE['mods']:
        nd = CE['per'].get(m[0], sum(v for f_, v in CE['per'].items() if f_.endswith('/' + m[0]) or f_ == m[0]))
        L.append('  %-22s %4d   %5s %5s %5s %5s %5s %6s   COUNTED AND CLASSED' % ((m[0], nd) + m[1:]))
    L += ['  the four classes: %s' % ' ; '.join('%s %s declarations, %s lines' % c_ for c_ in CE['cls']),
          '  %s' % CE['half']]
    L += ['  %s' % l_ for l_ in CE['outside']]
    L += ['  the census`s foot: %s' % foot('%s_family_census.txt' % ACT), '']
    # ### (4)(b)
    L += ['## (4)(b): THE THREE DESIGN POINTS, EACH ANSWERED IN THE PLAN BY ONE SENTENCE BESIDE ITS READ (data/b791_family_plan.txt (2) ; data/b791_design_points.txt)']
    L += ['  %s' % short(p_, 420) for p_ in PL['pts']]
    L += ['  %s' % ('NO POINT LEFT FOR THE BUILD`S OPENING STEP (the plan`s own line)' if PL['noleft'] else '### A POINT PRICED AS AN OPENING STEP'), '']
    # ### (4)(c), (5), (6)
    L += ['## (4)(c), (5), (6): THE STATEMENT, THE TAG AND THE PRINTS (data/b791_family_plan.txt (9) ; data/b791_dispatch_rows.json ; data/b791_axiom_prints.txt)',
          '  the new file %s at SIDE-explicit-formula %s: %s, %d lines ; the kernel`s files changed from %s to HEAD: %s' % (
              FAMILY_FILE, K.WEIL_TAG[2][:8], 'PRESENT' if fam_at else 'ABSENT', fam_lines, K.EF_BASE[:8], ' ; '.join(' '.join(x) for x in efchg) or 'NONE')]
    L += ['  %s' % r_ for r_ in PL['reads']]
    L += ['  [P](7)`S SENTENCE: %s' % PL['stmt'],
          '  (5) THE TAG %s at the kernel`s remote (%s): its object %s, peeled %s ; wanted %s peeled %s ; %s' % (
              K.WEIL_TAG[0], thow, (tobj or 'NONE')[:8], (tpeel or 'NONE')[:8], K.WEIL_TAG[1][:8], K.WEIL_TAG[2][:8], 'CUT, EQUAL AT THE REMOTE' if tag_ok else 'NOT AS WANTED'),
          '  (6) THE PRINTS AT THE TAG: %s' % PR['line'], '']
    # ### (4)(d)
    L += ['## (4)(d): THE PLAN AND ITS PRICE (data/b791_family_plan.txt)']
    L += ['  %s' % a_ for a_ in PL['acts']]
    L += ['  %s' % PL['opening'], '  %s' % PL['t1'], '  %s' % PL['all3'], '  %s' % PL['nav'], '  the plan`s foot: %s' % PL['foot'], '']
    # ### (7)
    L += ['## (7): THE ORDER`S LINE [O] AND THE CORRIGENDUM [C] (data/b791_ledgers.json ; data/b791_ledgers_readback.txt)']
    L += ['  [%s] %s :%d at the papers` HEAD: %s' % (k_, f_, l_, 'EQUAL TO THE BANK' if e_ else 'DIFFERS FROM THE BANK') for k_, f_, l_, e_ in oline]
    L += ['  the read-back`s foot: %s' % foot('%s_ledgers_readback.txt' % ACT),
          '  [C]: the four lines (da) to (dd) in this act`s corrigendum bank, under (1) above', '']
    # ### ledgers
    L += ['## (14): THE LEDGERS, NO DATED LINE REWRITTEN (the papers` from %s to HEAD, the relay`s from %s to the working file)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-34s %10d to %10d bytes ; lines added %d ; %s' % (l[0], l[1], l[2], l[3], l[5], l[6]) for l in leds]
    L += ['  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join(' '.join(x) for x in changes(PP, K.PRE_PP)) or 'NONE'), '']
    # ### scans
    L += ['## (N5): THE SCANS',
          '  the per-commit scans (data/b791_address_scan_commits.txt): %d rows, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the ferry and identifier scans over every bank (data/b791_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
          '  the same scans over the %d banks written or changed since that bank: ferry hits %d ; identifier kinds %d banks ; host forms %d ; profile name %d ; profile paths %d%s' % (
              len(arows), len(ahits), sum(1 for r in arows if r['kinds']), sum(r['host'] for r in arows), sum(r['profile'] for r in arows),
              sum(r['ppath'] for r in arows), (' -- ' + '; '.join('%s :%d col %d %s' % h for h in ahits)) if ahits else '')]
    allrows = dict((r['bank'], r) for r in (sc['rows'] if sc else []))
    allrows.update(dict((r['bank'], r) for r in arows))
    fb = [r for b_, r in sorted(allrows.items()) if flagged(r)]
    L += ['  the banks holding an identifier kind, a host form, the profile name or a profile path, by bank, no form printed: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in fb) if fb else 'NONE'), '']
    # ### the count of (9)
    stmt_ok = bool(PL['stmt']) and fam_at and any('build exit 0, verdict KERNEL, sorry warnings 0' in r_ for r_ in PL['reads'])
    c = dict(modules=len([m for m in CE['mods'] if m[0] != 'ALL']), classes=len(CE['cls']),
             design_points=len(PL['pts']) if PL['noleft'] else 0, statement=1 if stmt_ok else 0, tag=1 if tag_ok else 0,
             prints=1 if (PR['names'] and PR['printed'] == PR['names'] and PR['within'] == PR['names'] and PR['outside'] == 0) else 0,
             plan=1 if PL['foot'].startswith('### ### **THE PLAN: ') else 0, order_line=len([x for x in oline if x[3]]), corrigendum=len(corr),
             w=len(wl), clauses=len(CLAUSES), list=1 if os.path.isfile(os.path.join(D, '%s_writes_after_lock.txt' % ACT)) else 0)
    count_ok = c == COUNT9
    L += ['## (9) THE COUNT, ONE DISPOSITION EACH, NONE SILENT: modules %d ; classes %d ; design points answered %d ; the statement %d ; the tag %d ; the prints %d ; the plan %d ; the order`s line %d ; corrigendum lines %d ; entries of [W] %d ; clauses of (2) %d ; the list of (3)(d) %d -- %s (9)`S' % (
        c['modules'], c['classes'], c['design_points'], c['statement'], c['tag'], c['prints'], c['plan'], c['order_line'], c['corrigendum'], c['w'],
        c['clauses'], c['list'], 'EQUALS' if count_ok else 'DIFFERS FROM')]
    L += ['### (a) THE NINETEEN MODULES, EACH COUNTED AND CLASSED: under (4)(a) above, one row each ; (b) THE FOUR CLASSES WITH THEIR LINES: under (4)(a) above',
          '### (c) THE THREE DESIGN POINTS: each ANSWERED, none priced as an opening step, under (4)(b) above',
          '### (d) THE STATEMENT: %s, with [P](7)`s sentence under (4)(c) above' % ('COMPILED WITH ITS INSTANCE AT THE CONTROL' if stmt_ok else 'NOT READ AS COMPILED'),
          '### (e) THE TAG OF (5): %s ; (f) THE PRINTS OF (6): %s' % ('CUT, v0.50 at a0202fa4' if tag_ok else 'NOT AS WANTED',
                                                                      'PRINTED, %s of %s within the three' % (PR['within'], PR['names'])),
          '### (g) THE PLAN: WRITTEN, its tiers, its eight acts and both sums under (4)(d) above',
          '### (h) THE ORDER`S LINE: APPENDED AND READ BACK, under (7) above ; (i) THE FOUR CORRIGENDUM LINES (da) TO (dd): each ENTERED, under (1) above',
          '### (j) THE FOUR ENTRIES OF [W] (data/b791_author_words.txt, banked at step zero before any clause resting on one): the entry, whole']
    L += ['  :%d %s' % (i_, short(t_, 300)) for i_, t_ in wl]
    L += ['### (k) THE CLAUSES OF (2), EACH WITH THE STEP AT WHICH IT WAS USED OR THE WORDS NOT USED']
    L += ['  %s %s: %s' % cl_ for cl_ in CLAUSES]
    L += ['### (l) THE LIST OF (3)(d): data/b791_writes_after_lock.txt, %s ; its foot: %s ; a record close takes no lock' % (
        'WRITTEN AND COMMITTED' if c['list'] else 'ABSENT', short(foot('%s_writes_after_lock.txt' % ACT), 200)), '']
    # ### (11): carried
    L += ['## (11) WHAT THIS ACT LEAVES TO THE ACTS AFTER, ONE LINE EACH']
    L.append('  TO the build, on the author`s word on the plan: the acts the plan names, %s' % ' ; '.join(a_.split()[0] for a_ in PL['acts']))
    L.append('  TO a later Lean act, one statement each, in the order of [W2] (data/b791_author_words.txt :6): W-ORD-DETECTION-DUAL')
    L.append('  TO a later Lean act, after it ([W2]): the two properties of the barrier`s list not yet compiled')
    L.append('  TO a later Lean act, after them ([W2]): the seven hypotheses of the criterion over configurations not yet decided')
    L.append('  TO the acts (R395)(4)(h) names, each by name as it stands there (data/b785_ferry.txt): row 8 at a larger N than 1 ; W-ORD-PNT-CHI ; '
             'W-ORD-KEIPER-FACE ; W-ORD-OUTPUT-STAGE-TWO ; W-ORD-TRANSFORMATION-STAGE-THREE ; the search for a zero of the control to the right of 1, to '
             'an act of its own that commits its registration before any datum ; the computing item [M2] ; Part 2 of (4)(e)`s order ; the plan act '
             'under W-ORD-ZQ-FAMILY taken up at this act')
    L.append('  TO a later computing act: what b789`s closing carries to it, unchanged (data/b789_closing.txt (9))')
    L.append('  TO the navigator`s seat and the next papers act: what b790`s closing carries to them, unchanged (data/b790_closing.txt (9))')
    L.append('  TO the second stage: [K7] and choice 5A ; nothing of either entered at this act')
    L.append('  TO the next act, on the author`s word of 00:38:03Z: the registration gate`s NOT CLEAR on [U3] and the eight letters it refuses, %s '
             '(data/b791_defects.txt ; data/b791_events.txt (47)) ; no letter withdrawn and no pushed row changed' % ', '.join('(%s)' % x for x in U3_LETTERS))
    L.append('  TO the author`s hand: the seat`s misses (data/b791_misses.txt (1) and (2)), each open to the author`s word')
    L.append('  TO the deposit act: the four runs of (2)(a) (amendment row 1) ; nothing deposited at this act')
    L.append('  TO the next act`s step zero: the capture of the closing push and the last append to the address-scan bank, each uncommitted at this page')
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b791_steps.json), THE WAITS APART']
    L += ['### row | repository | commit | at | phase | hours since the row before | of which a wait (each wait from its question to its answer)']
    WT = [dict(start=a_, end=b_) for a_, b_ in sorted(set((w['start'], w['end']) for w in W if w['end']) | set((a_, b_) for a_, b_, _w in TEXT_QUESTIONS))]
    spans = []
    prev_at = OPENING
    for n, r in enumerate(steps, 1):
        a_, b_ = prev_at, r['at']
        wv = sum(max(0.0, (min(ts(b_), ts(w['end'])) - max(ts(a_), ts(w['start']))).total_seconds()) for w in WT) / 3600.0
        h_ = hours(a_, b_) if n > 1 else 0.0
        spans.append((r['phase'], h_, wv if n > 1 else 0.0))
        L.append('  %3d %-6s %s %s %-12s %5.2f %5.2f' % (n, r['repo'][:6], r['commit'][:8], r['at'][11:19], r['phase'], h_, wv if n > 1 else 0.0))
        prev_at = r['at']
    order = []
    for q_, _h, _w in spans:
        if q_ not in order:
            order.append(q_)
    ph = []
    for p_ in order:
        g_ = [(h_, w_) for q_, h_, w_ in spans if q_ == p_]
        ph.append((p_, len(g_), sum(x[0] for x in g_), sum(x[1] for x in g_)))
    L += ['### by phase: phase | rows | hours | of which waits | hours less the waits']
    L += ['  %-12s %3d %6.2f %6.2f %6.2f' % (p_, n_, h_, w_, h_ - w_) for p_, n_, h_, w_ in ph]
    tot_h, tot_w = sum(x[2] for x in ph), sum(x[3] for x in ph)
    L += ['  %-12s %3d %6.2f %6.2f %6.2f   (the opening row %s to the last row %s)' % ('all', len(steps), tot_h, tot_w, tot_h - tot_w, OPENING[11:19], steps[-1]['at'][11:19])]
    L += ['### THE WAITS FOR THE AUTHOR`S WORD: put and question | header | the last relay row before it | the relay`s push after that row | asked | answered | the wait, from the question']
    for w in W:
        L.append('  q%d.%d %-14s %s %s %s %s %s' % (w['k'], w['qi'], w['header'], (w['last_row'] or 'none')[11:19], (w['push'] or 'NONE')[11:19] if w['push'] else 'NONE',
                                                  (w['ask'] or '?')[11:19], (w['end'] or 'UNANSWERED')[11:19], ms(w['wait'])))
    calls_ = {}
    for w in W:
        if w['end'] and w['ask']:
            calls_[(w['ask'], w['end'])] = 1
    secs_ = sum((tsf(e) - tsf(s)).total_seconds() for s, e in calls_)
    L += ['  all waits %.2f h (%d s), each call counted once ; the host stops, not waits: %s' % (secs_ / 3600.0, secs_, 'NONE')]
    used = hours(OPENING, now)
    c3 = [r['at'] for r in steps if r['phase'] == 'component 3']
    c4 = [r['at'] for r in steps if r['phase'] == 'component 4']
    L += ['## THE CEILING ((R401)(3)(a)): %d hours from the opening row %s, the waits inside them, ending %s ; at this page %.2f h, %s %.2f h ; the plan begun at %s (the first row of component 3), %s %s, the hour (3)(b) and the price table print ; the close begun at %s (the first row of component 4) ; the ceiling bank`s foot: %s' % (
        CEILING_H, OPENING, CEILING_END, used, 'within by' if used <= CEILING_H else 'PAST THE CEILING BY', abs(CEILING_H - used),
        (c3[0] if c3 else '?')[11:19], 'before' if c3 and ts(c3[0]) <= ts(PLAN_BY) else 'NOT before', PLAN_BY[11:19], (c4[0] if c4 else '?')[11:19],
        short(foot('%s_ceiling.txt' % ACT), 300)), '']
    runs_ = []
    for n, r in enumerate(steps, 1):
        if runs_ and runs_[-1][0] == r['phase']:
            runs_[-1][2] = n
        else:
            runs_.append([r['phase'], n, n])
    L += ['## THE ORDER TAKEN, by the step rows` phases in their order: %s' % (
        ' ; '.join('%s, %s' % (p, ('row %d' % a) if a == b else 'rows %d-%d' % (a, b)) for p, a, b in runs_)), '']
    # ### root
    L += ['## (13) THE ROOT AND THE ROOT`S ANSWER']
    if root:
        last = [l for l in rd('act_roots.txt').split(NL) if l.strip()][-1].split()
        L += ['  the act root %s, chained from %s (%s) over %d items ; data/act_roots.txt`s last line names %s %s ; at %s' % (
            root['root'], root['previous'][:8], root.get('previous_act'), len(root['items']), last[0], last[1][:8], root.get('at'))]
        jt_ = git(RELAY, 'ls-files', '--error-unmatch', 'data/%s_act_root.json' % ACT)[0] == 0
        rc_ = gout(RELAY, 'log', '-n', '1', '--format=%h', '--', 'data/%s_act_root.txt' % ACT)[:8]
        L += ['  the root committed in data/act_roots.txt and data/%s_act_root.txt at relay %s ; its json data/%s_act_root.json %s, host forms %d, profile paths %d' % (
            ACT, rc_ or 'NONE', ACT, 'TRACKED' if jt_ else 'UNTRACKED', HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))]
    else:
        L += ['  ### NO ACT ROOT BANKED (data/b791_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b791_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s): %s' % (w['end'] or 'NONE', w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED ; by (10), where the root`s answer is not ready at the closing, the recommended option']
    L += ['']
    # ### N1-N5 (the ferry :67)
    n1 = CE['ff_disc'] is not None and CE['all_lines'] and 2 * CE['ff_disc'] > CE['all_lines']
    p1 = [p_ for p_ in PL['pts'] if p_.startswith('ONE: ')]
    p2 = [p_ for p_ in PL['pts'] if p_.startswith('TWO: ')]
    n2 = bool(p1 and 'for the forms that represent 1' in p1[0] and p2 and 'a half-plane that depends on the form' in p2[0])
    n3 = stmt_ok and c['prints'] == 1
    n4 = PL['t1n'] is not None and PL['alln'] is not None and PL['t1n'] < 3000 and PL['alln'] > 8000
    actb = [r for b_, r in sorted(allrows.items()) if b_ not in (HOOK_BANK,)]
    hb = allrows.get(HOOK_BANK)
    bad_act = [r for r in actb if r['host'] or r['profile'] or r['ppath'] or r['kinds']]
    hb_bad = bool(hb and (hb['host'] or hb['profile'] or hb['ppath'] or hb['kinds']))
    rb_ok = all(v in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN') for r in rb for _c, v in r['rows'])
    root_clean = root is None or (HM.count(open(root_p, encoding='utf-8').read()) == 0 and path_forms(open(root_p, encoding='utf-8').read()) == 0)
    addr_ok = all(int(x[0]) == 0 and int(x[1]) == 0 for x in percommit)
    reasked = ['%s q%d' % (w['header'], w['k']) for w in W if w['asked'] != 1]
    put_q = set(q['question'].strip()[:120] for _k, j in puts() for q in j['questions'])
    other_q = [h_ for a in A for q_, h_ in zip(a['questions'], a['headers']) if q_.strip()[:120] not in put_q]
    q_ok = not otherw and not other_q and not reasked and not TEXT_QUESTIONS and len(rootw) <= 1
    n5 = sc is not None and q_ok and rb_ok and not bad_act and not hb_bad and root_clean and addr_ok
    L += ['## THE NAVIGATOR`S EXPECTATIONS (the ferry :67), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- the census classes more than half the lines of the nineteen modules as FORM-FREE or BY THE DISCRIMINANT: %s of %s lines (data/b791_family_census.txt: %s)' % (
              'HOLDS' if n1 else 'DOES NOT HOLD', CE['ff_disc'], CE['all_lines'], CE['half']),
          '  (N2) %s -- design point one answered by the statement for forms that represent 1, and two by a half-plane that depends on the form: the plan`s (2), ONE %s, TWO %s' % (
              'HOLDS' if n2 else 'DOES NOT HOLD', 'SO' if p1 and 'for the forms that represent 1' in p1[0] else 'NOT SO',
              'SO' if p2 and 'a half-plane that depends on the form' in p2[0] else 'NOT SO'),
          '  (N3) %s -- the statement compiles with its instance at the control inside its share, each new statement printing the three standard axioms or fewer: the statement %s ; %s' % (
              'HOLDS' if n3 else 'DOES NOT HOLD', 'COMPILED' if stmt_ok else 'NOT READ AS COMPILED', PR['line']),
          '  (N4) %s -- the plan`s sum for Tier 1 below 3000 lines (it reads %s) and its sum for the three tiers above the 8000 of :17716 (it reads %s): %s ; %s' % (
              'HOLDS' if n4 else 'DOES NOT HOLD', PL['t1n'], PL['alln'], 'TIER 1 BELOW' if (PL['t1n'] or 0) < 3000 else 'TIER 1 NOT BELOW',
              'THE THREE ABOVE' if (PL['alln'] or 0) > 8000 else 'THE THREE NOT ABOVE'),
          '  (N5) %s -- the close puts no question to the author but the root`s: questions other than the root`s %s ; every commit of the act read back at its remote (%s) ; the per-commit address scans, each previous address 0 and the author`s name 0: %s ; the act`s banks holding an identifier kind, a host form, the profile name or a profile path: %s ; the hook`s own bank (%s): host %s, profile %s, paths %s (data/b791_defects.txt (t)) ; the act`s root json %s' % (
              'HOLDS TO THIS PAGE' if n5 else 'DOES NOT HOLD',
              (', '.join('%s (data/b791_put_%d.json, answered %s)' % (w['header'], w['k'], (w['end'] or 'UNANSWERED')[11:19]) for w in otherw) + (' ; ' if otherw and (other_q or reasked) else '')
               + ', '.join(other_q + reasked)) or 'NONE',
              'ALL' if rb_ok else 'NOT ALL', 'ALL %d' % len(percommit) if addr_ok else 'NOT ALL',
              '; '.join('%s (%s ; host %d, profile %d, paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in bad_act) or 'NONE',
              HOOK_BANK, hb['host'] if hb else '?', hb['profile'] if hb else '?', hb['ppath'] if hb else '?',
              ('host forms %d, profile paths %d' % (HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))) if root else 'NOT YET WRITTEN'), '']
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b791_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS (data/b791_defects.txt), EACH BY ITS HEAD']
    HEAD_RX = r"^    (\([a-z]'?\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)"
    L += ['  ' + (re.match(HEAD_RX, l).group(1) if re.match(HEAD_RX, l) else l.strip()[:160]) for l in dfl]
    L += ['## THE EVENTS: (1) to (%s) (data/b791_events.txt) ; the hook`s refusals in its own bank, never staged, %d rows, by kind: %s' % (
        ev[-1] if ev else '0', hk_rows, ', '.join('%s %d' % kv for kv in sorted(hk.items())) or 'NONE')]
    ps_p = os.path.join(D, '%s_events_postseal.txt' % ACT)
    psl = [l for l in rd('%s_events_postseal.txt' % ACT).split(NL) if re.match(r'^    \((\d+|[a-z]{1,2})\) ', l)] if os.path.isfile(ps_p) else []
    pst = tags('%s_events_postseal.txt' % ACT) if psl else dict(claim=0, close=0, repeat=0, new=0)
    L += ['## THE ROWS AFTER THE ROOT (data/b791_events_postseal.txt, by tools/standing/append.py): %d ; CLAIM %d, CLOSE %d ; REPEAT %d, NEW %d' % (
        len(psl), pst['claim'], pst['close'], pst['repeat'], pst['new'])]
    L += ['  ' + (re.match(r"^    (\((?:\d+|[a-z]{1,2})\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)", l).group(1) if re.match(r"^    (\((?:\d+|[a-z]{1,2})\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)", l) else l.strip()[:160]) for l in psl]
    v = '### ### **b791 CLOSED AS A RECORD CLOSE ON THE AUTHOR`S WORD: COMMITS READ BACK %s ; THE CENSUS 19 MODULES, %d DECLARATIONS, N1 %s ; THREE DESIGN POINTS ANSWERED, N2 %s ; THE STATEMENT %s WITH ITS INSTANCE, PRINTS %s OF %s WITHIN THE THREE, N3 %s ; THE TAG v0.50 %s ; THE PLAN 8 ACTS, TIER 1 %s LINES, THE THREE TIERS %s, N4 %s ; THE ORDER`S LINE %s ; THE COUNT %s ; N5 %s ; [U3] NOT CLEAR, %d LETTERS CARRIED ; LEDGERS %d, NO DATED LINE REWRITTEN %s ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f APART ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', CE['nrows'], 'HOLDS' if n1 else 'DOES NOT HOLD', 'HOLDS' if n2 else 'DOES NOT HOLD',
        'COMPILED' if stmt_ok else 'NOT READ AS COMPILED', PR['within'], PR['names'], 'HOLDS' if n3 else 'DOES NOT HOLD', 'CUT' if tag_ok else 'NOT AS WANTED',
        PL['t1n'], PL['alln'], 'HOLDS' if n4 else 'DOES NOT HOLD', 'READ BACK EQUAL' if all(x[3] for x in oline) else 'NOT EQUAL',
        'EQUALS (9)`S' if count_ok else 'DIFFERS', 'HOLDS' if n5 else 'DOES NOT HOLD', len(U3_LETTERS), len(leds), 'ALL' if all(l[4] for l in leds) else 'NOT ALL',
        root['root'][:8] if root else 'NONE', 'GIVEN' if rootw and rootw[-1]['answer'] else 'NONE', tot_h, tot_w,
        'WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN')
    L += ['', v]
    text = NL.join(L) + NL
    k, h, p = id_kinds(text)
    pp_ = path_forms(text)
    zf = len(ZERO_RX.findall(text))
    fc, fs, fe = ferry_pass(text, CLOSING, struck, stl)
    print(text)
    print('### THE PAGE SCANNED BEFORE IT IS WRITTEN: identifier kinds %s ; host forms %d ; profile name %d ; profile paths %d ; the located zero`s figures past (14)`s unit %d ; ferry hits %d (struck %d, stems %d ; excepted %d)%s ; %d s' % (
        ','.join(k) or 'NONE', h, p, pp_, zf, len(fc) + len(fs), len(fc), len(fs), fe, (' at ' + '; '.join(':%d col %d %s' % (i, cc, lb) for lb, i, cc in fc + fs)) if (fc or fs) else '',
        int(time.time() - t0)))
    if k or h or p or pp_ or zf:
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR THE ZERO`S FIGURES -- NOTHING WRITTEN')
    if mode != 'write':
        return 0
    if not root:
        sys.exit('### NO ACT ROOT -- THE PAGE IS WRITTEN AFTER THE ROOT -- NOTHING WRITTEN')
    with open(os.path.join(D, CLOSING), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('written data/%s: %d lines, sha256 %s' % (CLOSING, text.count(NL), sha(text.encode('utf-8'))[:16]))
    return 0


if __name__ == '__main__':
    if len(sys.argv) != 3 or (sys.argv[1], sys.argv[2]) not in (('scans', 'dry'), ('scans', 'bank'), ('closing', 'dry'), ('closing', 'write')):
        sys.exit(__doc__)
    sys.exit(scans(sys.argv[2]) if sys.argv[1] == 'scans' else closing(sys.argv[2]))
