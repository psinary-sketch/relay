# -*- coding: utf-8 -*-
"""tools/b789_close.py -- b789, (R399)(2): THE RECORD CLOSE. b787's close tool (tools/b787_close.py, read whole at 09:41Z-09:44Z on
2026-12-09, an act that computes and closes by record) set to (R399): its scans carried unchanged in what they read, with this act's names;
its read-backs of the relay and the papers, and the gated repository read as taking no commit at this act ((13)); its page cut to this
act's two registrations and two tools, the controls (C-1) to (C-5) and (K-a) to (K-c), the thirteen fields, the scores (i) and (iii) with
the check (ii), the certificate with its radius, the lines written to PLACE-papers, the three editions of (6), the four corrigendum lines,
the five entries of [W] and the clauses of (2): the count of (8); the expectations of the ferry (N1) to (N5); what (9) leaves to the acts
after, each by one line. Written by the Write tool at Component 5 and committed before any run.

(2): "Its close is a record close in the words of (R390)(2), with this act's banks in G-ACTROOT-BANKED's list and data/b789_closing.txt
as its one closing page."

  python -X utf8 -u tools/b789_close.py scans dry|bank
        the ferry scan and the identifier scan over every bank the act writes (data/b789_*, data/act_current.json), each arm with a planted
        control; by place, line and kind alone; `bank` writes data/b789_close_scans.txt and .json.
  python -X utf8 -u tools/b789_close.py closing dry|write
        the page; scanned before it is written and refused on any identifier kind, host form, profile name or profile path. `write` writes
        data/b789_closing.txt (mode x); it refuses with no act root.
No value of a zero of the control or of a test field's form is printed ((13)): heights to the unit and real parts to four places, read from
the banks' own lines.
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
import b789_worklist as K   # noqa: E402
import b779_gate as GT      # noqa: E402   ### ids_hit, the kinds the gate reads
import b786_keys as KT      # noqa: E402   ### ids(), imported unedited
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b789'
NL = '\n'
PP = K.PP
GATED = K.GATED_DIR
GATED_AT = '6af1cae0'   # ### the gated repository's main at the act's start, b788's last entry; no commit at this act ((13))
OPENING = '2026-12-09T07:14:11Z'   # ### the opening row, step 1 (relay 4ef3a6f9) ((R399)(3)(a))
CEILING_H = 7
CEILING_END = '2026-12-09T14:14:11Z'
CLOSE_BY = '2026-12-09T12:50:47Z'   # ### data/b789_price.txt: the close begun by hour 5.61
C3_BY = '2026-12-09T09:14:11Z'      # ### (3)(b): (4), Component 3, begun by hour 2
K_SHARE_H = 0.5                     # ### (3)(b): (5) half an hour
SCANS = 'b789_close_scans'
CLOSING = 'b789_closing.txt'
ROOT_HEADER = 'Next act'
HOOK_BANK = 'data/b789_hook_refusals.txt'
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md', 'EMERGING_RESEARCH_PROGRAMMES.md')
LEDGERS_RELAY = ('data/act_roots.txt', 'data/b675_corrigenda.txt')
# ### the two registrations: (name, clause, file, its commit, the tool, the tool's commit, the opening run's bank, the commit that banks it)
REGS = (('[K]', '(5)', 'data/b789_registration_certificate_651.txt', '46c9d201', 'tools/b789_certificate.py', 'f64915c1', 'data/b789_certificate.txt', '96f8a89f'),
        ('[H]', '(4)', 'data/b789_registration_lowest_pair_c3.txt', '7b3298b1', 'tools/b789_lowest_pair.py', '70b45b69', 'data/b789_lowest_pair_controls.txt', '72f371ac'))
# ### the other tools of the act, each committed before its first run: (tool, its first commit, the bank of its first run, that bank's first stamped line)
OTHER_TOOLS = (('tools/b789_price.py', 'e7ee09fd', 'data/b789_price.txt'),
               ('tools/b789_ledgers.py', '9cfac55a', 'data/b789_ledgers_c2-3-4.txt'),
               ('tools/b789_remote_heads.py', None, 'data/b789_remote_heads.txt'),
               ('tools/b789_close.py', None, 'data/b789_close_scans.txt'))
CL_ = 'b789_lowest_pair_controls.txt'
CK_ = 'b789_certificate_controls.txt'
CB_ = 'b789_certificate.txt'
VERDICT = 'b789_certificate_verdict.txt'
FIELDS = 'b789_lowest_pair.txt'
SCORE = 'b789_lowest_pair_score.txt'
ORDER = 'b789_order_read.txt'
# ### the controls of (8): (name, bank, the needles, each to be found in a line of the bank)
CONTROLS = (('(C-1)', CL_, (r'^## \(C-1\) AS WANTED',)),
            ('(C-2)', CL_, (r'\(C-2\) -59 AS WANTED$', r'\(C-2\) -31 AS WANTED$')),
            ('(C-3)', CL_, (r'^## \(C-3\) AS WANTED',)),
            ('(C-4)', CL_, (r'\(C-4\) AS WANTED$',)),
            ('(C-5)', CL_, (r'^## \(C-5\) AS WANTED$',)),
            ('(K-a)', CK_, (r'^## \(K-a\): .*\(K-a\) AS WANTED$',)),
            ('(K-b)', CK_, (r'^## \(K-b\): wanted NOT CERTIFIED: AS WANTED$',)),
            ('(K-c)', CB_, (r'^\s+t = 1000: .*: YES$', r'^\s+t = 10000: .*: YES$', r'^\s+t = 100000: .*: YES$')))
SCORES = (('(i)', r'^## \(i\) THE HEIGHT: '), ('(iii)', r'^## \(iii\) THE PARENTS: '))
CHECK = ('(ii)', r'^## \(ii\) THE ORDER, NO TEST: ')
TEST_FIELDS = (83, 107, 139, 211, 283, 307, 331, 379, 499, 547, 643, 883, 907)
EDITIONS = (('RES', 'The Residue of the Riemann Hypothesis v2.7'), ('PATHS', 'Paths to the Critical Line v1.7'), ('APTS', 'A Place to Stand v7.3'))
COUNT8 = dict(registrations=2, tools=2, controls=8, fields=13, scores=2, check=1, certificate=1, lines=6, editions=3, corrigendum=4, w=5, clauses=16)
# ### the clauses of (2): (R396)(2)(a) to (h), (R397)(2)(i), (j), (l), (m) and (R399)(2)(p) to (s), each with the step at which it was used or
# ### the words NOT USED, the seat's reading of the record
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 2aa844af): amendment row 1, the pass in the previous act`s mode, the post-push '
     'suite, the mirror and the Project set moved to the deposit act ; data/b789_remote_heads.txt read in the post-push suite`s place (below)'),
    ('(R396)(2)(b)', 'THE RELAY`S LATER PUSHES', 'USED in the form (R399)(2)(q) gives it: push-b789-preroot made at HEAD for the first push (07:17:22Z) and moved '
     'forward by the one-call tool for every relay push after it, nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R399)`s words (DELETE empty, the comparative arm`s three banks '
     'named ; data/b789_events.txt (8)) ; no answer of the author`s before the root, so no arm set again'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s probes (scratch chiprobe789.py, ltime789.py, chain789.py, the timing of the '
     'dips) wrote nothing to the tree ; the lowest-pair tool`s band units (data/b789_lp_units_*.jsonl) stand untracked, committed by nothing'),
    ('(R396)(2)(e)', 'BANKS PUSHED BEFORE THE LOCK, THE PUSH CHECK READ BEFORE EACH PUSH', 'IN PART: a record close takes no lock ; the push check read '
     'CLEAR before each push of the relay and the papers ; one push refused by its own check for a step row not committed (data/b789_defects.txt (k))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor '
     'and its tag in the counter`s form, counted on this page ; the rows after the root in data/b789_events_postseal.txt by append.py, below'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every route and commit: the flag read, never set, no stop (scratch flagnow788.py)'),
    ('(R397)(2)(i)', 'A LONG RUN IS A BANK THAT GROWS BY APPENDING', 'USED at (4) PART D: data/b789_lowest_pair.txt appended and committed at each field, '
     'relay 1294c240 (step 18) to ac4e8b07 (step 31)'),
    ('(R397)(2)(j)', 'NO QUESTION INSIDE A RUN', 'NOT USED: each part started and finished inside its share ; no question put inside a run'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED at component 4 (pp 59efd74f: the lines of components 2, 3 and 4) and component 5 (the corrigendum`s line): lines '
     'of FINDINGS, one fact item and closing lines alone, each pushed and read back at its component`s end, the step row of each push committed before it'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'USED at the summaries of 07:08:06Z, 07:31:57Z, 07:59:05Z and 09:31:31Z, the chain read the '
     'first call after each (data/b789_events.txt (7), (16), (22), (34))'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 2aa844af, 07:16:13Z), straight after the opening row ; the hold`s one form of the restart '
     'rule printed in the row`s clause (data/b789_stepzero.txt, THE AMENDMENT ROW) ; no flag read set at any read'),
    ('(R399)(2)(q)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the one-call tool moved push-b789-preroot forward at each relay push after the first ; '
     'in the papers push-b789-preroot made once at HEAD (09:37:39Z)'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above ; no check run a second time into the tree'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST AFTER A SUMMARY, THE OPENING LINE OF THE PROGRESS NOTE', 'USED at each summary, as (R397)(2)(m) above ; the progress '
     'note written at the close opens with the chain read`s command'),
)
PATH_RX = re.compile(r'(?i:[A-Z]:[\\/]+Users[\\/]+)|(?i:/[a-z]/Users/)')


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


def commit_utc(repo, c):
    iso = gout(repo, 'log', '-1', '--format=%cI', c)
    return datetime.datetime.fromisoformat(iso).astimezone(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ') if iso else None


# ### ------------------------------------------------------------------ THE SCANS (b787's, this act's names)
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
    L = ['%s -- (R399)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b789_close.py scans)' % (ACT, utc()), '',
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
def remote_main(repo):
    r = subprocess.run(['git', '-C', repo, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True, text=True, encoding='utf-8', errors='replace',
                       env=dict(os.environ, GIT_TERMINAL_PROMPT='0', GCM_INTERACTIVE='never'))
    if r.returncode:
        return None, 'FAILED exit %d' % r.returncode
    return ((r.stdout.split() or [''])[0] or None), 'read'


def read_backs():
    steps = jl('%s_steps.json' % ACT)['rows']
    out = []
    for name, repo, base, key in (('relay', RELAY, K.PRE_RELAY, 'relay'), ('PLACE-papers', PP, K.PRE_PP, 'pp')):
        commits = gout(repo, 'rev-list', '--reverse', '%s..HEAD' % base).split()
        rowc = [r['commit'] for r in steps if r['repo'] == key]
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
    grm, ghow = remote_main(GATED)
    ghead = gout(GATED, 'rev-parse', 'HEAD')
    gated = dict(remote=grm, how=ghow, head=ghead, branch=gout(GATED, 'rev-parse', '--abbrev-ref', 'HEAD'),
                 clean=gout(GATED, 'status', '--porcelain') == '', after=gout(GATED, 'rev-list', '%s..HEAD' % GATED_AT).split())
    return out, gated


def line_of(lines, text):
    return [i for i, l in enumerate(lines, 1) if l == text]


def lines_written():
    lj = jl('%s_ledger_lines.json' % ACT)
    cache, out = {}, []
    for x in lj['lines']:
        f = x['file']
        if f not in cache:
            cache[f] = git(PP, 'show', 'HEAD:%s' % f)[1].decode('utf-8').split(NL)
        h = line_of(cache[f], x['text'])
        kind = 'FINDINGS' if f == 'FINDINGS.md' else ('CLOSING LINE' if x['key'].startswith('CL-') else 'FACT ITEM')
        out.append(dict(comp=x['component'], key=x['key'], file=f, kind=kind, lines=h, head=x['text'][:150]))
    return out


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


def pp_changes():
    st = gout(PP, 'diff', '--name-status', K.PRE_PP, 'HEAD').split(NL)
    return [l.split('\t') for l in st if l.strip()]


# ### ------------------------------------------------------------------ THE TRANSCRIPT'S QUESTIONS AND ANSWERS (b787's)
def transcript():
    return os.path.join(os.path.expanduser('~'), '.claude', 'projects', 'D--', K.SESSION_ID + '.jsonl')


def asks():
    calls, out = {}, []
    with io.open(transcript(), encoding='utf-8', errors='replace') as fh:
        for raw in fh:
            if 'AskUserQuestion' not in raw and not ('"answers"' in raw and '"toolUseResult"' in raw):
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
                if b.get('type') == 'tool_use' and b.get('name') == 'AskUserQuestion':
                    qs = (b.get('input') or {}).get('questions') or []
                    calls[b.get('id')] = (t_, (qs[0].get('question') or '') if qs else '', qs[0].get('header') if qs else None)
                elif b.get('type') == 'tool_result' and b.get('tool_use_id') in calls:
                    a_t, q, h = calls.pop(b['tool_use_id'])
                    tur = o.get('toolUseResult')
                    ans = tur.get('answers') if isinstance(tur, dict) else None
                    out.append(dict(ask=a_t, end=t_, question=q, header=h, answers=ans if isinstance(ans, dict) else {}))
    out += [dict(ask=a_t, end=None, question=q, header=h, answers={}) for a_t, q, h in calls.values()]
    return out


def puts():
    out = []
    for p in sorted(glob.glob(os.path.join(D, '%s_put_*.json' % ACT)), key=lambda x: int(re.search(r'_put_(\d+)\.json$', x).group(1))):
        out.append((int(re.search(r'_put_(\d+)\.json$', p).group(1)), json.load(io.open(p, encoding='utf-8'))))
    return out


def push_captures():
    p = os.path.join(D, '%s_relay_push-b789-preroot_push_out.txt' % ACT)
    t = io.open(p, encoding='utf-8').read() if os.path.isfile(p) else ''
    return re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', t)


def waits():
    A = asks()
    caps = push_captures()
    relay_rows = [r['at'] for r in jl('%s_steps.json' % ACT)['rows'] if r['repo'] == 'relay']
    out = []
    for k, j in puts():
        q = j['questions'][0]
        hits = [a for a in A if a['question'].strip()[:120] == (q.get('question') or '').strip()[:120]]
        h = hits[-1] if hits else None
        ask, end = (h['ask'], h['end']) if h else (None, None)
        last = max([r for r in relay_rows if ask and ts(r) <= ts(ask)], key=ts) if ask and any(ts(r) <= ts(ask) for r in relay_rows) else None
        prior = [c for c in caps if ask and ts(c) <= ts(ask) and (last is None or ts(c) >= ts(last))]
        push = prior[-1] if prior else None
        ans = list(h['answers'].values())[0] if h and h['answers'] else None
        fq = secs(ask, end) if (ask and end) else None
        out.append(dict(k=k, header=q['header'], put=j['at'], ask=ask, push=push, last_row=last, start=(ask or j['at']), end=end,
                        wait=fq, answer=ans, asked=len(hits)))
    return out, A


# ### ------------------------------------------------------------------ THE COUNT OF (8)
def first_ts(line):
    m = re.findall(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', line)
    return m[0] if m else None


def foot(name):
    p = os.path.join(D, name)
    if not os.path.isfile(p):
        return 'ABSENT'
    L = [l for l in rd(name).split(NL) if l.startswith('### ###')]
    return L[-1] if L else 'NO VERDICT LINE'


def find_line(name, rx):
    for i, l in enumerate(rd(name).split(NL), 1):
        if re.search(rx, l):
            return i, l.strip()
    return None, ''


def registrations():
    out = []
    for nm, cl, f, rc_, tool, tc, bank, bc in REGS:
        files = [x for x in gout(RELAY, 'show', '--name-only', '--format=', rc_).split(NL) if x.strip()]
        alone = files == [f]
        r_before_t = git(RELAY, 'merge-base', '--is-ancestor', rc_, tc)[0] == 0
        t_before_b = git(RELAY, 'merge-base', '--is-ancestor', tc, bc)[0] == 0
        tool_at = commit_utc(RELAY, tc)
        b0 = git(RELAY, 'show', '%s:%s' % (bc, bank))[1].decode('utf-8', 'replace').split(NL)
        run_at = next((first_ts(l) for l in b0[:4] if first_ts(l)), None)
        tool_before_run = bool(tool_at and run_at and ts(tool_at) <= ts(run_at))
        mends = [m for m in gout(RELAY, 'log', '--reverse', '--format=%h', '%s..HEAD' % K.PRE_RELAY, '--', tool).split(NL) if m.strip()]
        out.append(dict(name=nm, clause=cl, file=f, commit=rc_, files=files, alone=alone, tool=tool, tool_commit=tc, tool_at=tool_at, bank=bank,
                        bank_commit=bc, run_at=run_at, r_before_t=r_before_t, t_before_b=t_before_b, tool_before_run=tool_before_run,
                        mends=['%s %s' % (m[:8], commit_utc(RELAY, m)) for m in mends]))
    return out


def other_tools():
    out = []
    for tool, _c, bank in OTHER_TOOLS:
        first = [m for m in gout(RELAY, 'log', '--reverse', '--format=%h', '%s..HEAD' % K.PRE_RELAY, '--', tool).split(NL) if m.strip()]
        tc = first[0] if first else None
        t_at = commit_utc(RELAY, tc) if tc else None
        bp = os.path.join(RELAY, *bank.split('/'))
        run_at = None
        if os.path.isfile(bp):
            head = io.open(bp, encoding='utf-8', errors='replace').read().split(NL)[:4]
            run_at = next((first_ts(l) for l in head if first_ts(l)), None)
        out.append(dict(tool=tool, commit=tc, at=t_at, bank=bank, run_at=run_at,
                        before=bool(t_at and run_at and ts(t_at) <= ts(run_at)) if run_at else None))
    return out


def controls():
    cs = []
    for nm, bank, needles in CONTROLS:
        found = [find_line(bank, rx) for rx in needles]
        ok = all(i for i, _l in found)
        cs.append((nm, bank, [i for i, _l in found], 'AS WANTED' if ok else 'NOT AS PRINTED', ' | '.join(l for _i, l in found)))
    return cs


def scores():
    sc = []
    for nm, rx in SCORES:
        i, l = find_line(SCORE, rx)
        m = re.search(r':\s*(HELD|REFUTED)\s*$', l)
        sc.append((nm, i, m.group(1) if m else 'NOT RUN', l))
    i, l = find_line(SCORE, CHECK[1])
    m = re.search(r'the rank correlation of h_D with \|D\| over the (\d+) fields finished: ([-+0-9.]+)', l)
    return sc, (CHECK[0], i, ('PRINTED, %s over %s fields' % (m.group(2), m.group(1))) if m else 'NOT PRINTED', l)


def fields():
    rows = {}
    for i, l in enumerate(rd(FIELDS).split(NL), 1):
        m = re.match(r'^field -(\d+) \| (FINISHED|BEYOND REACH|NOT REACHED) \| (.*)$', l)
        if m:
            rows[int(m.group(1))] = (i, m.group(2), m.group(3))
    return [(dq,) + (rows[dq] if dq in rows else (None, 'NOT REACHED', 'no row in the bank')) for dq in TEST_FIELDS]


def certificate():
    i, l = find_line(VERDICT, r'^## -23: VERDICT ')
    m = re.search(r'VERDICT (CERTIFIED|NOT CERTIFIED)', l)
    _ir, lr = find_line(VERDICT, r'^\s+r = ')
    i1, l1 = find_line(VERDICT, r'^b789 -- ')
    i4, l4 = find_line(VERDICT, r'upper \|Z\(z0\)\| \+ M2 r\^2/2 = ')
    zp = os.path.isfile(os.path.join(D, 'b789_right_of_1_zeros.txt'))
    return dict(word=m.group(1) if m else 'NOT RUN', line=i, r=lr.split('=', 1)[1].strip() if lr else '?', at=first_ts(l1), ineq=l4, zeros=zp)


def editions():
    t = rd(ORDER)
    m = re.search(r'THE ORDER AT THREE EDITIONS: (.*?)\.\*\*', t)
    got = dict(re.findall(r'\b(RES|PATHS|APTS) (MET|CARRIED)\b', m.group(1))) if m else {}
    diff, cur = {}, None
    for l in t.split(NL):
        if l.startswith('## '):
            cur = next((k for k, n in EDITIONS if l.startswith('## %s:' % n)), None)
        mm = re.match(r'^   ### CARRIED: the line numbers differ by ([^;]+);', l)
        if mm and cur:
            diff[cur] = mm.group(1)
    return [(k, n, got.get(k, 'NOT READ'), diff.get(k)) for k, n in EDITIONS]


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
    chg = pp_changes()
    W, A = waits()
    REG = registrations()
    OT = other_tools()
    CS = controls()
    SC, CHK = scores()
    FL = fields()
    CERT = certificate()
    ED = editions()
    LW = lines_written()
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
    hp = os.path.join(RELAY, *HOOK_BANK.split('/'))
    hraw = open(hp, encoding='utf-8', errors='replace').read().split(NL) if os.path.isfile(hp) else []
    for l in hraw:
        c_ = l.split(' | ')
        if len(c_) > 2 and re.match(r'^\d{4}-\d\d-\d\dT', c_[0]):
            hk[c_[1].strip()] = hk.get(c_[1].strip(), 0) + 1
    hk_rows = len([l for l in hraw if l.strip()])
    now = utc()
    rootq = [(k, j) for k, j in puts() if j['questions'][0]['header'] == ROOT_HEADER]
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rh = foot('%s_remote_heads.txt' % ACT)
    L = ['%s -- THE CLOSING RECORD, UNDER (R399): A SHORT COMPUTING ACT -- THE CONTROL`S ROOT NEAR HEIGHT 651 CERTIFIED BY ROUCHÉ`S THEOREM, H-LOWEST-PAIR-C3 AT THE THIRTEEN FIELDS OF CLASS NUMBER 3, THE ORDER ON THE STANDING AT THREE EDITIONS -- AND A RECORD CLOSE (%s; tools/b789_close.py closing)' % (ACT, now), '']
    L += ['### (R399)(2): a record close in the words of (R390)(2). It builds no Lean, edits no paper, writes no edition, dispatches nothing and deposits',
          '### nothing. The commits read back at each remote; each registration and tool against the commit of its run; each control and score by its',
          '### printed line; each line written to PLACE-papers at the papers` HEAD; each ledger`s old bytes a prefix of its new; the address, ferry and',
          '### identifier scans over every commit and bank; the count of (8) with each item`s disposition; the hours by step with the waits apart; the root.',
          '### No value of a zero of the control or of a test field`s form is printed: heights to the unit and real parts to four places, as the banks` own lines give them.',
          'COUNTER: EVENTS %d ; DEFECTS %d ; CLAIM %d, CLOSE %d ; REPEAT %d, NEW %d (the events and defects banks, read now)' % (
              len(ev), len(df), tev['claim'] + tdf['claim'], tev['close'] + tdf['close'], tev['repeat'] + tdf['repeat'], tev['new'] + tdf['new']), '']
    # ### the commits
    L += ['## (2), N5: THE COMMITS, READ BACK AT EACH REMOTE (one ls-remote per repository, each commit an ancestor of or equal to the remote`s main)']
    for r in rb:
        nat = [c for c, v in r['rows'] if v not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
        L.append('  %s: the remote main %s (%s), HEAD %s ; commits from %s %d (the step rows` %d among them: %s) ; read back at the remote %d ; not at the remote %s' % (
            r['repo'], (r['remote'] or 'NONE')[:8], r['how'], r['head'][:8], r['base'][:8], len(r['rows']), r['step_rows'], 'ALL' if r['step_rows_in'] else 'NOT ALL',
            len(r['rows']) - len(nat), ', '.join(c[:8] for c in nat) or 'NONE'))
        L += ['      %s %s' % (c[:8], v) for c, v in r['rows']]
    g_ok = (gated['remote'] or '').startswith(GATED_AT) and not gated['after'] and gated['clean']
    L += ['  the gated repository (private): the remote main %s (%s), the clone`s HEAD %s on %s, clean %s ; commits after %s: %d ; %s ((13): the gated repository takes no commit)' % (
        (gated['remote'] or 'NONE')[:8], gated['how'], gated['head'][:8], gated['branch'], gated['clean'], GATED_AT, len(gated['after']),
        'NO COMMIT AT THIS ACT' if g_ok else '### NOT AS WANTED')]
    L += ['  (R396)(2)(a): the remote heads in the post-push suite`s place (data/b789_remote_heads.txt): %s' % rh,
          '  the commits after this page (the closing commit and its step row) are pushed after it and read back in the closing message', '']
    # ### (1)
    corr = rd('%s_corrigendum.txt' % ACT)
    texts = rd('%s_texts.txt' % ACT).split(NL)
    cl_rows = []
    for i in range(56, 60):
        t_ = texts[i - 1]
        tag = re.match(r'^\((c[s-v])\)', t_)
        cl_rows.append((tag.group(1) if tag else '?', i, t_ in corr))
    L += ['## (1): b788 AT ITS WEIGHT AND THE CORRIGENDUM (data/b789_corrigendum.txt ; data/b789_events.txt (19) ; FINDINGS, the line of component 5)',
          '  the corrigendum bank`s foot: %s' % foot('%s_corrigendum.txt' % ACT),
          '  the corrigendum lines (cs) to (cv), each from part 2 (data/b789_texts.txt) byte for byte in this act`s corrigendum bank and each open to the author`s strike: %s' % (
              ' ; '.join('(%s) at part 2 :%d %s' % (a_, i_, 'EQUAL TO PART 2' if e_ else 'NOT FOUND BYTE FOR BYTE') for a_, i_, e_ in cl_rows)), '']
    # ### the registrations and tools
    L += ['## (3)(c), (8), N1: THE TWO REGISTRATIONS, EACH COMMITTED ALONE, AND THE TWO TOOLS, EACH COMMITTED BEFORE ITS RUN']
    for r in REG:
        L.append('  %s %s: %s committed at relay %s, the commit`s files %s (%s) ; its tool %s committed at %s (%s), %s the registration`s commit ; its opening run`s bank %s at %s (the run at %s), %s the tool`s commit ; the tool before its run %s' % (
            r['name'], r['clause'], r['file'], r['commit'], ', '.join(r['files']), 'ALONE' if r['alone'] else 'NOT ALONE', r['tool'], r['tool_commit'], r['tool_at'],
            'AFTER' if r['r_before_t'] else '### NOT AFTER', r['bank'], r['bank_commit'], r['run_at'] or '?', 'AFTER' if r['t_before_b'] else '### NOT AFTER',
            'YES' if r['tool_before_run'] else '### NO'))
        L.append('        the tool`s commits in this act, each a mend committed before the run after it: %s' % ' ; '.join(r['mends']))
    L += ['  the act`s other tools, each by its first commit in this act against the first stamped line of the bank of its first run:']
    L += ['    %s first committed at %s (%s) ; %s first stamped %s ; %s' % (o['tool'], (o['commit'] or 'NOT COMMITTED')[:8], o['at'] or '-', o['bank'], o['run_at'] or 'NOT YET RUN',
                                                                         'BEFORE ITS RUN' if o['before'] else ('NOT YET RUN' if o['before'] is None else '### NOT BEFORE ITS RUN')) for o in OT]
    L += ['']
    # ### controls, fields, scores, the certificate
    L += ['## (8): THE CONTROLS (C-1) TO (C-5) AND (K-a) TO (K-c), EACH WITH ITS PRINTED RESULT (the bank :lines ; the lines, cut at 300 characters)']
    L += ['  %-6s %s :%s %s -- %s' % (nm, 'data/' + b_, ','.join(str(x) for x in i_ if x) or '?', w_, short(l_, 300)) for nm, b_, i_, w_, l_ in CS]
    L += ['## (8): THE THIRTEEN FIELDS, EACH FINISHED, NOT REACHED OR BEYOND REACH AS [H] DEFINES IT (data/b789_lowest_pair.txt :line ; the row)']
    L += ['  -%-4d :%s %-12s %s' % (dq, i_ or '-', w_, short(t_, 230)) for dq, i_, w_, t_ in FL]
    L += ['## (8): THE SCORES (i) AND (iii), EACH HELD, REFUTED OR NOT RUN, AND THE CHECK (ii) (data/b789_lowest_pair_score.txt :line ; the line)']
    L += ['  %-6s :%s %s -- %s' % (nm, i_ or '?', w_, short(l_, 300)) for nm, i_, w_, l_ in SC]
    L += ['  %-6s :%s %s -- %s' % (CHK[0], CHK[1] or '?', CHK[2], short(CHK[3], 300))]
    L += ['## (8): THE CERTIFICATE ([K]) -- %s, its radius %s (data/b789_certificate_verdict.txt :%s, the evaluation at %s) ; %s ; the certified zero`s bank data/b789_right_of_1_zeros.txt %s' % (
        CERT['word'], CERT['r'], CERT['line'] or '?', CERT['at'] or '?', CERT['ineq'], 'WRITTEN' if CERT['zeros'] else 'NOT WRITTEN'),
          '  beyond reach, as [K] orders: one point at the first by height of the eleven roots above 5,000 timed, no certificate run there (data/b789_point_5000.txt): %s' % (
              short(find_line('b789_point_5000.txt', r'one evaluation of the record')[1], 220)), '']
    # ### lines written
    L += ['## (2), (R397)(2)(l), (8): EACH LINE WRITTEN TO PLACE-papers, AT THE PAPERS` HEAD (data/b789_ledger_lines.json ; data/b789_ledgers_c2-3-4.txt, _c5.txt)']
    L += ['  c%d %-14s %-18s %s :%s -- %s' % (x['comp'], x['kind'], x['key'], x['file'], ','.join(str(n) for n in x['lines']) or '### NOT FOUND AT HEAD',
                                             short(x['head'], 120)) for x in LW]
    L += ['  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join(' '.join(x) for x in chg)), '']
    # ### (6)
    L += ['## (6), (8): THE ORDER ON THE STANDING AT THREE EDITIONS, EACH MET OR CARRIED (data/b789_order_read.txt ; part 2`s [O] at data/b789_order_O.txt ; [W4])']
    L += ['  %-6s %-46s %s%s' % (k, n, w, (' -- the line numbers differ by %s' % d.strip()) if d else '') for k, n, w, d in ED]
    L += ['']
    # ### ledgers
    L += ['## (13): THE LEDGERS, NO DATED LINE REWRITTEN (the papers` from %s to HEAD, the relay`s from %s to the working file)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-34s %10d to %10d bytes ; lines added %d ; %s' % (l[0], l[1], l[2], l[3], l[5], l[6]) for l in leds]
    L += ['']
    # ### scans
    L += ['## (2), N5: THE SCANS',
          '  the per-commit scans (data/b789_address_scan_commits.txt): %d rows, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the ferry and identifier scans over every bank (data/b789_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
          '  THE HIT RULED BY THE READER (data/b789_events.txt (37), data/b789_defects.txt (l)): data/b789_defects.txt :11 col 336, a banned stem in defect (e)`s own prose, the word in its plain sense in the seat`s row on its matcher, no claim of the record and no term of a paper ; A STRING, NOT A FAULT ; the row stands at its pushed bytes, a pushed bank taking appends alone',
          '  the same scans over the %d banks written or changed since that bank: ferry hits %d ; identifier kinds %d banks ; host forms %d ; profile name %d ; profile paths %d%s' % (
              len(arows), len(ahits), sum(1 for r in arows if r['kinds']), sum(r['host'] for r in arows), sum(r['profile'] for r in arows),
              sum(r['ppath'] for r in arows), (' -- ' + '; '.join('%s :%d col %d %s' % h for h in ahits)) if ahits else '')]
    allrows = dict((r['bank'], r) for r in (sc['rows'] if sc else []))
    allrows.update(dict((r['bank'], r) for r in arows))
    fb = [r for b_, r in sorted(allrows.items()) if flagged(r)]
    L += ['  the banks holding an identifier kind, a host form, the profile name or a profile path, by bank, no form printed: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in fb) if fb else 'NONE'), '']
    # ### the count of (8)
    aw = rd('%s_author_words.txt' % ACT).split(NL)
    wl = [(i, l.strip()) for i, l in enumerate(aw, 1) if l.startswith('[W')]
    c = dict(registrations=len([r for r in REG if r['alone'] and r['r_before_t']]), tools=len([r for r in REG if r['tool_before_run'] and r['t_before_b']]),
             controls=len([x for x in CS if x[3] == 'AS WANTED']), fields=len([x for x in FL if x[2] in ('FINISHED', 'BEYOND REACH', 'NOT REACHED')]),
             scores=len([x for x in SC if x[2] != 'NOT RUN']), check=1 if CHK[2].startswith('PRINTED') else 0, certificate=1 if CERT['word'] != 'NOT RUN' else 0,
             lines=len([x for x in LW if x['lines']]), editions=len([x for x in ED if x[2] in ('MET', 'CARRIED')]), corrigendum=len([x for x in cl_rows if x[2]]),
             w=len(wl), clauses=len(CLAUSES))
    count_ok = c == COUNT8
    L += ['## (8) THE COUNT, ONE DISPOSITION EACH, NONE SILENT: registrations %d ; tools %d ; controls %d ; fields %d ; scores %d ; the check %d ; the certificate %d ; lines written %d ; editions of (6) %d ; corrigendum lines %d ; entries of [W] %d ; clauses of (2) %d -- %s THE FIGURES (8) NAMES (%s)' % (
        c['registrations'], c['tools'], c['controls'], c['fields'], c['scores'], c['check'], c['certificate'], c['lines'], c['editions'], c['corrigendum'], c['w'], c['clauses'],
        'EQUAL TO' if count_ok else 'DIFFERS FROM', ', '.join('%s %d' % kv for kv in sorted(COUNT8.items())))]
    L += ['### (a) THE TWO REGISTRATIONS AND (b) THE TWO TOOLS: under (3)(c) above ; (c) THE CONTROLS, (d) THE FIELDS, (e) THE SCORES AND THE CHECK, (f) THE CERTIFICATE: under (8) above, each by its line ;',
          '### (g) EACH LINE WRITTEN: under (R397)(2)(l) above ; (h) THE THREE EDITIONS: under (6) above ; (i) THE FOUR CORRIGENDUM LINES: under (1) above']
    L += ['### (j) THE FIVE ENTRIES OF [W] (data/b789_author_words.txt, banked at 07:13:00Z before any clause resting on one): the entry, whole']
    L += ['  :%d %s' % (i_, short(t_, 300)) for i_, t_ in wl]
    L += ['### (k) THE CLAUSES OF (2), EACH WITH THE STEP AT WHICH IT WAS USED OR THE WORDS NOT USED']
    L += ['  %s %s: %s' % cl_ for cl_ in CLAUSES]
    L += ['### the list of (3)(e): data/b789_writes_after_lock.txt, %s ; a record close takes no lock, the span read from the root commit to the closing commit' % (
              'WRITTEN AND COMMITTED' if os.path.isfile(os.path.join(D, '%s_writes_after_lock.txt' % ACT)) else 'ABSENT'), '']
    # ### (9): carried
    fi = ['%s :%s (%s)' % (x['file'], ','.join(str(n) for n in x['lines']) or '?', x['key']) for x in LW if x['kind'] == 'FACT ITEM']
    carried = [(k, n, d) for k, n, w, d in ED if w == 'CARRIED']
    L += ['## (9) WHAT THIS ACT LEAVES TO THE ACTS AFTER, ONE LINE EACH, EACH CARRIED']
    L.append('  TO the next papers act, from the navigator`s keys: the papers of Phase 1 to 1.5 next to enter the gated repository')
    L.append('  TO the next papers act: the two gate items b788 carried, Kahane`s line in Which Structure Confines the Zeros? and A Place to Stand :1035')
    L.append('  TO the next papers act: the names and the former titles in the papers b788 did not write')
    L.append('  TO the next papers act: the fact items this act writes, each for its paper`s next edition: %s' % (' ; '.join(fi) or 'NONE'))
    L.append('  TO the next papers act: the source row and the sentence on Serre`s note for the control paper')
    L.append('  TO the next papers act: the waiting items whose (R396) word reads KEYED to b786`s keys (data/b788_misses.txt (1))')
    for k, n, d in carried:
        L.append('  TO the next papers act and the navigator`s seat: THE ORDER ON THE STANDING CARRIED AT %s -- the line numbers differ by %s: b788`s list (data/b788_order_list_%s.txt) holds it beyond (R398)`s [O] and part 2`s [O] does not class it ; b788`s closing line on the paper (OPEN_TRAILS :20834) reads it at [O]`s class, changed in place by a title key ; the seat classes no line' % (
            n, (d or '?').strip(), k))
    L.append('  TO the author`s hand: [SR-4], [SR-5] and [SR-6]')
    L.append('  TO the next act that edits tools: what b788`s closing carries to it, unchanged ; this act edits no standing tool')
    L.append('  TO a later computing act: the four predictions of 20 November that keep a test set, waiting on a tool for a general member of the family')
    L.append('  TO a later computing act: the eleven roots of the prime sum above height 5,000, none certified ; one evaluation at the first of them took 903 s at 16,309 bits and its ball contains 0 (data/b789_point_5000.txt)')
    L.append('  TO a later computing act: -379`s NO DIP in (-2, 0) below height 64 read on the tool`s scan of the quotient at a step of 0.1 in height ; a finer scan not run (data/b789_events.txt)')
    L.append('  TO a later Lean act: what (R395)(4)(h) names')
    L.append('  TO the second stage: [K7] and choice 5A')
    L.append('  TO the deposit act: the four runs of (R396)(2)(a) ; nothing deposited at this act')
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b789_steps.json), THE WAITS APART']
    L += ['### row | repository | commit | at | phase | hours since the row before | of which a wait (each wait from its question to its answer)']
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
        ph.append((p_, len(g_), sum(x[0] for x in g_), sum(x[1] for x in g_)))
    L += ['### by phase: phase | rows | hours | of which waits | hours less the waits']
    L += ['  %-12s %3d %6.2f %6.2f %6.2f' % (p_, n_, h_, w_, h_ - w_) for p_, n_, h_, w_ in ph]
    tot_h, tot_w = sum(x[2] for x in ph), sum(x[3] for x in ph)
    L += ['  %-12s %3d %6.2f %6.2f %6.2f   (the opening row %s to the last row %s)' % ('all', len(steps), tot_h, tot_w, tot_h - tot_w, OPENING[11:19], steps[-1]['at'][11:19])]
    L += ['### THE WAITS FOR THE AUTHOR`S WORD: question | header | the last relay row before it | the relay`s push after that row | asked | answered | the wait, from the question']
    for w in W:
        L.append('  q%d %-11s %s %s %s %s %s' % (w['k'], w['header'], (w['last_row'] or 'none')[11:19], (w['push'] or 'NONE')[11:19] if w['push'] else 'NONE',
                                                 (w['ask'] or '?')[11:19], (w['end'] or 'UNANSWERED')[11:19], ms(w['wait'])))
    secs_ = sum((tsf(w['end']) - tsf(w['start'])).total_seconds() for w in W if w['end'])
    L += ['  all waits %.2f h (%d s) ; no host stop' % (secs_ / 3600.0, secs_)]
    used = hours(OPENING, now)
    c1 = [r for r in steps if r['phase'] == 'component 1']
    c2 = [r for r in steps if r['phase'] == 'component 2']
    c3 = [r for r in steps if r['phase'] == 'component 3']
    c5 = [r for r in steps if r['phase'] == 'component 5']
    k_start = c1[-1]['at'] if c1 else None
    k_h = hours(k_start, CERT['at']) if (k_start and CERT['at']) else None
    L += ['## THE CEILING AND THE SHARES ((R399)(3)): %d hours from the opening row %s, the waits inside them, ending %s ; at this page %.2f h, within by %.2f h ; (5) from the last row of component 1 (%s) to the certifying evaluation (%s), %s h of its %.1f ; (4) begun at %s (its first row), before %s, the hour 2 ; its last row (the score and its push`s step row) at %s ; the close begun at %s (its first row), before %s, the hour the price table prints ; (3)(d)`s default not used: the thirteen fields reached inside the share (data/b789_price.txt, its foot: %s)' % (
        CEILING_H, OPENING, CEILING_END, used, CEILING_H - used, (k_start or '?')[11:19], (CERT['at'] or '?')[11:19], ('%.2f' % k_h) if k_h is not None else '?', K_SHARE_H,
        (c3[0]['at'] if c3 else '?')[11:19], C3_BY[11:19], (c3[-1]['at'] if c3 else '?')[11:19], (c5[0]['at'] if c5 else '?')[11:19], CLOSE_BY[11:19], foot('%s_price.txt' % ACT)), '']
    runs_ = []
    for n, r in enumerate(steps, 1):
        if runs_ and runs_[-1][0] == r['phase']:
            runs_[-1][2] = n
        else:
            runs_.append([r['phase'], n, n])
    L += ['## THE ORDER TAKEN, by the step rows` phases in their order: %s' % (
        ' ; '.join('%s, %s' % (p, ('row %d' % a) if a == b else 'rows %d-%d' % (a, b)) for p, a, b in runs_)), '']
    # ### root
    L += ['## (12) THE ROOT AND THE ROOT`S ANSWER']
    if root:
        last = [l for l in rd('act_roots.txt').split(NL) if l.strip()][-1].split()
        L += ['  the act root %s, chained from %s (%s) over %d items ; data/act_roots.txt`s last line names %s %s ; at %s' % (
            root['root'], root['previous'][:8], root.get('previous_act'), len(root['items']), last[0], last[1][:8], root.get('at'))]
        jt_ = git(RELAY, 'ls-files', '--error-unmatch', 'data/%s_act_root.json' % ACT)[0] == 0
        rc_ = gout(RELAY, 'log', '-n', '1', '--format=%h', '--', 'data/%s_act_root.txt' % ACT)[:8]
        L += ['  the root committed in data/act_roots.txt and data/%s_act_root.txt at relay %s ; its json data/%s_act_root.json %s, host forms %d, profile paths %d' % (
            ACT, rc_ or 'NONE', ACT, 'TRACKED' if jt_ else 'UNTRACKED', HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))]
    else:
        L += ['  ### NO ACT ROOT BANKED (data/b789_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b789_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s): %s' % (w['end'] or 'NONE', w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE, BY (10) THE RECOMMENDED OPTION')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED ; by (10), where the root`s answer is not ready at the closing, the recommended option']
    L += ['']
    # ### N1-N5 (the ferry :72)
    n1 = all(r['alone'] and r['r_before_t'] and r['t_before_b'] and r['tool_before_run'] for r in REG) and all(o['before'] is not False for o in OT)
    n2 = all(x[3] == 'AS WANTED' for x in CS)
    n3 = CERT['word'] == 'CERTIFIED' and k_h is not None and k_h <= K_SHARE_H
    put_headers = set(j['questions'][0]['header'] for _k, j in puts())
    other_q = [a['header'] for a in A if a['header'] not in put_headers or a['header'] != ROOT_HEADER]
    reasked = [w['header'] for w in W if w['asked'] != 1]
    n4 = not other_q and not reasked and len(rootw) <= 1
    actb = [r for b_, r in sorted(allrows.items()) if b_ not in (HOOK_BANK,)]
    hb = allrows.get(HOOK_BANK)
    bad_act = [r for r in actb if r['host'] or r['profile'] or r['ppath'] or r['kinds']]
    rb_ok = all(v in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN') for r in rb for _c, v in r['rows'])
    root_clean = root is None or (HM.count(open(root_p, encoding='utf-8').read()) == 0 and path_forms(open(root_p, encoding='utf-8').read()) == 0)
    addr_ok = all(int(x[0]) == 0 and int(x[1]) == 0 for x in percommit)
    n5 = sc is not None and rb_ok and not bad_act and root_clean and addr_ok and g_ok
    L += ['## THE NAVIGATOR`S EXPECTATIONS (the ferry :72), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- each registration`s commit alone and before the commit of its opening run, each tool`s commit before its run: %s ; the other tools: %s' % (
              'HOLDS' if n1 else 'DOES NOT HOLD', ' ; '.join('%s %s, %s, tool %s before its run %s' % (r['name'], r['commit'], 'alone' if r['alone'] else 'NOT ALONE', r['tool_commit'],
                                                                                                         'YES' if r['tool_before_run'] and r['t_before_b'] else 'NO') for r in REG),
              ' ; '.join('%s %s' % (o['tool'], 'BEFORE ITS RUN' if o['before'] else ('NOT YET RUN' if o['before'] is None else 'NOT BEFORE')) for o in OT)),
          '  (N2) %s -- the controls (C-1) to (C-5) and (K-a) to (K-c) return what the banks hold: %s' % ('HOLDS' if n2 else 'DOES NOT HOLD', ' ; '.join('%s %s' % (x[0], x[3]) for x in CS)),
          '  (N3) %s -- the test of [K] certifies the root near height 651 inside its half hour: %s, %s h from component 1`s last row to the certifying evaluation ; data/b789_right_of_1_zeros.txt %s' % (
              'HOLDS' if n3 else 'DOES NOT HOLD', CERT['word'], ('%.2f' % k_h) if k_h is not None else '?', 'WRITTEN' if CERT['zeros'] else 'NOT WRITTEN'),
          '  (N4) %s -- the close puts no question to the author but the root`s: questions asked since the opening row %d (other headers: %s ; asked more than once: %s) ; the root`s %d' % (
              'HOLDS' if n4 else 'DOES NOT HOLD', len(A), ', '.join(str(x) for x in other_q) or 'NONE', ', '.join(reasked) or 'NONE', len(rootw)),
          '  (N5) %s -- every commit before this page read back at its remote (%s) ; the gated repository with no commit (%s) ; the per-commit address scans, each previous address 0 and the author`s name 0: %s ; the act`s banks holding an identifier kind, a host form, the profile name or a profile path: %s ; the hook`s own bank (%s): host %s, profile %s, paths %s ; the act`s root json %s ; the closing commit and its row read back in the closing message' % (
              'HOLDS TO THIS PAGE' if n5 else 'DOES NOT HOLD', 'ALL' if rb_ok else 'NOT ALL', 'YES' if g_ok else 'NO', 'ALL %d' % len(percommit) if addr_ok else 'NOT ALL',
              '; '.join('%s (%s ; host %d, profile %d, paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in bad_act) or 'NONE',
              HOOK_BANK, hb['host'] if hb else '?', hb['profile'] if hb else '?', hb['ppath'] if hb else '?',
              ('host forms %d, profile paths %d' % (HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))) if root else 'NOT YET WRITTEN'), '']
    nheld = sum(1 for x in (n1, n2, n3, n4, n5) if x)
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b789_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS (data/b789_defects.txt), EACH BY ITS HEAD']
    HEAD_RX = r"^    (\([a-z]'?\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)"
    L += ['  ' + (re.match(HEAD_RX, l).group(1) if re.match(HEAD_RX, l) else l.strip()[:160]) for l in dfl]
    L += ['## THE EVENTS: (1) to (%s) (data/b789_events.txt) ; the hook`s refusals in its own bank, %d rows, by kind: %s' % (
        ev[-1] if ev else '0', hk_rows, ', '.join('%s %d' % kv for kv in sorted(hk.items())) or 'NONE')]
    ps_p = os.path.join(D, '%s_events_postseal.txt' % ACT)
    row_rx = r"^    \((\d+|[a-z]'?)\) "
    psl = [l for l in rd('%s_events_postseal.txt' % ACT).split(NL) if re.match(row_rx, l)] if os.path.isfile(ps_p) else []
    pst = tags('%s_events_postseal.txt' % ACT) if psl else dict(claim=0, close=0, repeat=0, new=0)
    L += ['## THE ROWS AFTER THE ROOT (data/b789_events_postseal.txt, by tools/standing/append.py): %d ; CLAIM %d, CLOSE %d ; REPEAT %d, NEW %d' % (
        len(psl), pst['claim'], pst['close'], pst['repeat'], pst['new'])]
    PS_RX = r"^    (\((?:\d+|[a-z]'?)\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)"
    L += ['  ' + (re.match(PS_RX, l).group(1) if re.match(PS_RX, l) else l.strip()[:160]) for l in psl]
    sw = dict((x[0], x[2]) for x in SC)
    nfin = len([x for x in FL if x[2] == 'FINISHED'])
    nbey = len([x for x in FL if x[2] == 'BEYOND REACH'])
    v = '### ### **b789 CLOSED AS A RECORD CLOSE: COMMITS READ BACK %s ; REGISTRATIONS 2 EACH ALONE BEFORE ITS RUN, N1 %s ; CONTROLS %d OF 8 AS WANTED, N2 %s ; THE ROOT NEAR 651 %s AT RADIUS %s, N3 %s ; FIELDS FINISHED %d, BEYOND REACH %d ; (i) %s (ii) %s (iii) %s ; LINES TO PLACE-papers %d ; THE ORDER %s ; THE COUNT %s ; N4 %s ; N5 %s ; EXPECTATIONS %d OF 5 ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f APART ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', 'HOLDS' if n1 else 'DOES NOT HOLD', len([x for x in CS if x[3] == 'AS WANTED']), 'HOLDS' if n2 else 'DOES NOT HOLD',
        CERT['word'], CERT['r'], 'HOLDS' if n3 else 'DOES NOT HOLD', nfin, nbey, sw.get('(i)'), CHK[2].split(',')[1].strip().split()[0] if ',' in CHK[2] else CHK[2], sw.get('(iii)'),
        len([x for x in LW if x['lines']]), ' '.join('%s %s' % (k, w) for k, _n, w, _d in ED), 'EQUALS (8)`S' if count_ok else 'DIFFERS',
        'HOLDS' if n4 else 'DOES NOT HOLD', 'HOLDS' if n5 else 'DOES NOT HOLD', nheld,
        root['root'][:8] if root else 'NONE', 'GIVEN' if rootw and rootw[-1]['answer'] else 'NONE', tot_h, tot_w,
        'WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN')
    L += ['', v]
    text = NL.join(L) + NL
    k, h, p = id_kinds(text)
    pp_ = path_forms(text)
    fc, fs, fe = ferry_pass(text, CLOSING, struck, stl)
    print(text)
    print('### THE PAGE SCANNED BEFORE IT IS WRITTEN: identifier kinds %s ; host forms %d ; profile name %d ; profile paths %d ; ferry hits %d (struck %d, stems %d ; excepted %d)%s ; %d s' % (
        ','.join(k) or 'NONE', h, p, pp_, len(fc) + len(fs), len(fc), len(fs), fe, (' at ' + '; '.join(':%d col %d %s' % (i, cc, lb) for lb, i, cc in fc + fs)) if (fc or fs) else '',
        int(time.time() - t0)))
    if k or h or p or pp_:
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME OR A PROFILE PATH -- NOTHING WRITTEN')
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
    sys.exit((scans if sys.argv[1] == 'scans' else closing)(sys.argv[2]))
