# -*- coding: utf-8 -*-
"""tools/b787_close.py -- b787, (R397)(2): THE RECORD CLOSE. b786's close tool (tools/b786_close.py, read whole at 23:2xZ on 2026-12-08)
set to (R397): its scans carried with this act's names, unchanged in what they read; its read-backs of the relay and the papers, and the
gated repository read as taking no commit at this act ((13)); its page cut to this act's three registrations, three tools, the controls
(K1) to (K7), (R-K1), (R-K2), [C1], [C2], the scores (Z1) to (Z3), (R1), (R2), [P1] to [P4], the H chosen and the height reached, the roots
of real part 1 or more above 445, the lines written to PLACE-papers, the four corrigendum lines, the five entries of [W] and the clauses
(2)(a) to (2)(m): the count of (8); the expectations of the ferry (N1) to (N5); what (9) leaves to the acts after, each by one line.
Written by the Write tool at Component 5 and committed before any run.

(2): "Its close is a record close in the words of (R390)(2), with this act's banks in G-ACTROOT-BANKED's list and data/b787_closing.txt
as its one closing page."

  python -X utf8 -u tools/b787_close.py scans dry|bank
        the ferry scan and the identifier scan over every bank the act writes (data/b787_*, data/act_current.json), each arm with a planted
        control; by place, line and kind alone; `bank` writes data/b787_close_scans.txt and .json.
  python -X utf8 -u tools/b787_close.py closing dry|write
        the page; scanned before it is written and refused on any identifier kind, host form, profile name or profile path. `write` writes
        data/b787_closing.txt (mode x); it refuses with no act root.
No value of a zero of the control is printed ((13)): heights to the unit and real parts to four places, read from the banks' own lines.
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
import b787_worklist as K   # noqa: E402
import b779_gate as GT      # noqa: E402   ### ids_hit, the kinds the gate reads
import b786_keys as KT      # noqa: E402   ### ids(), imported unedited
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b787'
NL = '\n'
PP = K.PP
GATED = K.GATED_DIR
GATED_AT = '6aee8267'   # ### the gated repository's main at the act's start, b786's last entry; no commit at this act ((13))
OPENING = '2026-12-08T19:25:13Z'   # ### the opening row, step 1 (relay 2b72f77a) ((R397)(3)(a))
CEILING_H = 12
CEILING_END = '2026-12-09T07:25:13Z'
CLOSE_BY = '2026-12-09T06:21:37Z'   # ### data/b787_price.txt: the close begun by hour 10.94
C4_BY = '2026-12-08T23:25:13Z'      # ### (3)(b): (4) begun by hour 4
SCANS = 'b787_close_scans'
CLOSING = 'b787_closing.txt'
ROOT_HEADER = 'Next act'
HOOK_BANK = 'data/b787_hook_refusals.txt'
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md', 'EMERGING_RESEARCH_PROGRAMMES.md')
LEDGERS_RELAY = ('data/act_roots.txt', 'data/b675_corrigenda.txt')
# ### the three registrations: (name, clause, file, its commit, the tool, the tool's commit, the opening run's bank, the commit that banks it)
REGS = (('[Z]', '(4)', 'data/b787_registration_right_of_1.txt', '945c32e5', 'tools/b787_right_of_1.py', '8e3f2988', 'data/b787_right_of_1_controls.txt', '4a4cc559'),
        ('[M]', '(5)', 'data/b787_registration_residue_table.txt', '9b726756', 'tools/b787_residue_table.py', 'd4851c0f', 'data/b787_residue_table.txt', '7fba31a1'),
        ('[T]', '(6)', 'data/b787_registration_trivium.txt', '70fcf1ee', 'tools/b787_trivium_ranks.py', 'b66f4745', 'data/b787_trivium_ranks.txt', 'f16648c8'))
CTL = 'b787_right_of_1_controls.txt'
RES = 'b787_residue_table_2.txt'
TRI = 'b787_trivium_ranks.txt'
SCORE = 'b787_right_of_1_score.txt'
# ### the controls and scores of (8): (name, bank, the needle of its printed line, the needle of its verdict in that line or the bank's foot)
CONTROLS = (('(K1)', CTL, r'^\s*\(K1\) ', r'\bPRINTED\b'),
            ('(K2)', CTL, r'^\s*\(K2\) ', r'; HOLDS$'),
            ('(K3)', CTL, r'^\s*\(K3\) ', r'; HOLDS$'),
            ('(K4)', CTL, r'^\s*\(K4\) ', r'HOLDS$'),
            ('(K5)', CTL, r'^\s*\(K5\) ', r'; HOLDS$'),
            ('(K6)', CTL, r'^\s*\(K6\) ', r'; HOLDS$'),
            ('(K7)', CTL, r'PART C, THE PRICE: ', r'DOES NOT FIT'),
            ('(R-K1)', RES, r'^## \(R-K1\) ', r'; HOLDS$'),
            ('(R-K2)', RES, r'^### ### \*\*R-K1 ', r'R-K2 HOLDS'),
            ('[C1]', TRI, r'\[C1\] (HOLDS|FAILS)', r'\[C1\] HOLDS'),
            ('[C2]', TRI, r'\[C2\] (HOLDS|FAILS)', r'\[C2\] HOLDS'))
SCORES = (('(Z1)', SCORE, r'^\s*\(Z1\) '), ('(Z2)', SCORE, r'^\s*\(Z2\) '), ('(Z3)', SCORE, r'^\s*\(Z3\) '),
          ('(R1)', RES, r'^## \(R1\) '), ('(R2)', RES, r'^### ### \*\*R-K1 '),
          ('[P1]', TRI, r'\[P1\] (HELD|REFUTED)'), ('[P2]', TRI, r'\[P2\] (HELD|REFUTED)'), ('[P3]', TRI, r'\[P3\] (HELD|REFUTED)'),
          ('[P4]', TRI, r'\[P4\] (HELD|REFUTED)'))
COUNT8 = dict(registrations=3, tools=3, controls=11, scores=9, h=1, roots=1, lines=10, corrigendum=4, w=5, clauses=13)   # ### scores: (Z1)-(Z3), (R1), (R2), [P1]-[P4], nine (the first dry`s ten was the seat`s slip)
# ### (2)(a) to (2)(m), each with the step at which it was used or the words NOT USED, the seat's reading of the record
CLAUSES = (
    ('a', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 4 (relay b60ecf64): amendment row 1, the pass in the previous act`s mode, the post-push suite, '
          'the mirror and the Project set moved to the deposit act ; data/b787_remote_heads.txt read in the post-push suite`s place (below)'),
    ('b', 'THE RELAY`S LATER PUSHES', 'USED at step zero`s last push (19:57:21Z, data/b787_events.txt (18)) and at the close`s relay pushes: the merged '
          'stage branch push-b787-preroot deleted by the one-call tool and made again at HEAD, each an event'),
    ('c', 'THE ARMS FOLLOW THE WORDS', 'USED at step 4: the three arms that read deletes set to (2)(k)`s words, their planted control 4 OF 4 (data/b787_events.txt '
          '(10)) ; no answer of the author`s before the root, so no arm set again'),
    ('d', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED at (4) PART C: the seat`s probes of the evaluator in balls (scratch zqprobe787.py, zqprobe787b.py, '
          'zqprobe787c.py) wrote nothing to the tree, the price then made by a mode committed before its run (data/b787_events.txt (31))'),
    ('e', 'BANKS PUSHED BEFORE THE LOCK, THE PUSH CHECK READ BEFORE EACH PUSH', 'IN PART: a record close takes no lock ; the push check read CLEAR before '
          'each push of the relay and the papers, none refused'),
    ('f', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and its '
          'tag in the counter`s form, counted on this page ; the rows after the root, if any, in data/b787_events_postseal.txt by append.py, below'),
    ('g', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page ; the holds inside components 2 to 4 (data/b787_defects.txt '
          '(i), (k), (l)) each mended, the mend committed before the rerun, no standing tool changed and no pushed bank rewritten'),
    ('h', 'THE HOST`S RESTART FLAG', 'USED at every route and commit: the flag read, never set, no stop ; its boot line stands as b786`s defect (d) and was not read again'),
    ('i', 'A LONG RUN IS A BANK THAT GROWS BY APPENDING', 'USED at (4) PART E: nineteen segments appended to data/b787_right_of_1_scan.txt and .jsonl, each '
          'committed before the next, relay e0bac7dc (step 28) to 9c0a41d1 (step 46)'),
    ('j', 'NO QUESTION INSIDE A RUN', 'USED at (4) PART C: the certificate did not fit its two hours, [Z]`s sentence for no certificate written and the clause '
          'went on to PART D, no question put'),
    ('k', 'THE DELETES, NAMED', 'USED: the act`s own merged stage branch push-b787-preroot deleted one at a command, each made again at HEAD and each an event: '
          'the relay at 19:57:21Z (events (18)) and at the close`s pushes ; the papers at 20:44:48Z (events (27)), 23:13:44Z (events (35)) and 23:22:30Z (events (37)) ; '
          'no other branch'),
    ('l', 'THE PAPERS` COMMITS', 'USED at components 2 (pp f8737cbf), 3 (7399acb1), 4 (4a52a26f) and 5 (183cfdc2): lines of FINDINGS, fact items and one '
          'closing line alone, each pushed and read back at its component`s end, the step row of each push committed before it'),
    ('m', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'USED at the summaries of 19:15:38Z (events (5)) and 23:14:59Z (events (36)) ; NOT FOLLOWED at 19:34:05Z '
          '(defect (d)) and at 19:52:32Z and 20:16:41Z (defect (n))'),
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


# ### ------------------------------------------------------------------ THE SCANS (b786's, this act's names)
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
    L = ['%s -- (R397)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b787_close.py scans)' % (ACT, utc()), '',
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
    hits = [i for i, l in enumerate(lines, 1) if l == text]
    return hits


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


# ### ------------------------------------------------------------------ THE TRANSCRIPT'S QUESTIONS AND ANSWERS (b786's)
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
    p = os.path.join(D, '%s_relay_push-b787-preroot_push_out.txt' % ACT)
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


def controls_scores():
    cs = []
    for nm, bank, rx, vx in CONTROLS:
        i, l = find_line(bank, rx)
        ok = bool(re.search(vx, l)) if l else False
        word = ('PRINTED' if nm == '(K1)' else ('NO CERTIFICATE: THE PRICE DOES NOT FIT THE TWO HOURS' if nm == '(K7)' else 'HOLDS')) if ok else 'NOT AS PRINTED'
        cs.append((nm, bank, i, word, l))
    sc = []
    for nm, bank, rx in SCORES:
        i, l = find_line(bank, rx)
        if nm == '(R2)':
            word = 'HELD' if 'R2 HOLDS' in l else ('REFUTED' if 'R2' in l else 'NOT RUN')
        elif nm == '(R1)':
            word = 'HELD' if 'HOLDS' in l else ('REFUTED' if l else 'NOT RUN')
        else:
            m = re.search(r'\b(HELD|REFUTED(?: LOW| HIGH)?)\b', l)
            word = m.group(1) if m else 'NOT RUN'
        sc.append((nm, bank, i, word, l))
    return cs, sc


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
    CS, SC = controls_scores()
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
    pdl = dict(re.findall(r'^([A-Z]+) = (\S+)$', rd('b787_right_of_1_partd.txt'), re.M))
    segs = [json.loads(l) for l in rd('b787_right_of_1_scan.jsonl').split(NL) if l.strip()]
    top = segs[-1]['H1'] if segs else None
    contiguous = bool(segs) and segs[0]['H0'] == 5000.0 and all(a['H1'] == b['H0'] for a, b in zip(segs, segs[1:]))
    above = [x for s in segs for x in s['roots'] if x['root'][0] >= 1]
    k5_line = [x for x in CS if x[0] == '(K5)'][0][4]
    k5_n = int(re.search(r'with real part 1 or more (\d+)', k5_line).group(1)) if re.search(r'with real part 1 or more (\d+)', k5_line) else None
    zero_banks = os.path.isfile(os.path.join(D, 'b787_right_of_1_zeros.txt'))
    L = ['%s -- THE CLOSING RECORD, UNDER (R397): THREE REGISTERED COMPUTATIONS -- THE CONTROL`S ZEROS TO THE RIGHT OF 1 ABOVE HEIGHT 5,000 WITH ITS ROOT NEAR HEIGHT 651, THE RESIDUE PAPER`S TABLE FROM A SCRIPT IN THE RELAY, THE RANKS OF THE TRIVIUM VECTOR -- AND A RECORD CLOSE (%s; tools/b787_close.py closing)' % (ACT, now), '']
    L += ['### (R397)(2): a record close in the words of (R390)(2). It builds no Lean, edits no paper, writes no edition, dispatches nothing and deposits',
          '### nothing. The commits read back at each remote; each registration and tool against the commit of its run; each control and score by its',
          '### printed line; each line written to PLACE-papers at the papers` HEAD; each ledger`s old bytes a prefix of its new; the address, ferry and',
          '### identifier scans over every commit and bank; the count of (8) with each item`s disposition; the hours by step with the waits apart; the root.',
          '### No value of a zero of the control is printed: heights to the unit and real parts to four places, as the banks` own lines give them.',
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
    L += ['  Leveled-Foundations-Safe (private): the remote main %s (%s), the clone`s HEAD %s on %s, clean %s ; commits after %s: %d ; %s ((13): the gated repository takes no commit)' % (
        (gated['remote'] or 'NONE')[:8], gated['how'], gated['head'][:8], gated['branch'], gated['clean'], GATED_AT, len(gated['after']),
        'NO COMMIT AT THIS ACT' if g_ok else '### NOT AS WANTED')]
    L += ['  (2)(a): the remote heads in the post-push suite`s place (data/b787_remote_heads.txt): %s' % rh,
          '  the commits after this page (the closing commit and its step row) are pushed after it and read back in the closing message', '']
    # ### (1)
    corr = rd('%s_corrigendum.txt' % ACT)
    texts = rd('%s_texts.txt' % ACT).split(NL)
    cl_rows = []
    for i in range(125, 129):
        t_ = texts[i - 1]
        tag = re.match(r'^\((c[l-o])\)', t_)
        cl_rows.append((tag.group(1) if tag else '?', i, ('  ' + t_) in corr))
    L += ['## (1): b786 AT ITS WEIGHT AND THE CORRIGENDUM (data/b787_corrigendum.txt ; data/b787_events.txt (13) ; FINDINGS, the line of component 5)',
          '  the corrigendum bank`s foot: %s' % foot('%s_corrigendum.txt' % ACT),
          '  the corrigendum lines (cl) to (co), each from part 2 (data/b787_texts.txt) byte for byte in this act`s corrigendum bank and each open to the author`s strike: %s' % (
              ' ; '.join('(%s) at part 2 :%d %s' % (a_, i_, 'EQUAL TO PART 2' if e_ else 'NOT FOUND BYTE FOR BYTE') for a_, i_, e_ in cl_rows)), '']
    # ### the registrations and tools
    L += ['## (3)(c), (8), N1: THE THREE REGISTRATIONS, EACH COMMITTED ALONE, AND THE THREE TOOLS, EACH COMMITTED BEFORE ITS RUN']
    for r in REG:
        L.append('  %s %s: %s committed at relay %s, the commit`s files %s (%s) ; its tool %s committed at %s (%s), %s the registration`s commit ; its opening run`s bank %s at %s (the run at %s), %s the tool`s commit ; the tool before its run %s' % (
            r['name'], r['clause'], r['file'], r['commit'], ', '.join(r['files']), 'ALONE' if r['alone'] else 'NOT ALONE', r['tool'], r['tool_commit'], r['tool_at'],
            'AFTER' if r['r_before_t'] else '### NOT AFTER', r['bank'], r['bank_commit'], r['run_at'] or '?', 'AFTER' if r['t_before_b'] else '### NOT AFTER',
            'YES' if r['tool_before_run'] else '### NO'))
        L.append('        the tool`s commits in this act, each a mend committed before the run after it: %s' % ' ; '.join(r['mends']))
    L += ['  the ledger tool tools/b787_ledgers.py, the score mode of (4) PART F and this close tool, each committed before its first run (data/b787_events.txt (21), (22), (33))', '']
    # ### controls and scores
    L += ['## (8): THE CONTROLS, EACH WITH ITS PRINTED RESULT (the bank :line ; the line, cut at 300 characters)']
    L += ['  %-7s %s :%s %s -- %s' % (nm, 'data/' + b_, i_ or '?', w_, short(l_, 300)) for nm, b_, i_, w_, l_ in CS]
    L += ['## (8): THE SCORES, EACH HELD, REFUTED OR NOT RUN (the bank :line ; the line)']
    L += ['  %-7s %s :%s %s -- %s' % (nm, 'data/' + b_, i_ or '?', w_, short(l_, 300)) for nm, b_, i_, w_, l_ in SC]
    L += ['  [Z]`s sentence for a count inside its range names zeros each certified, and none is: it is not entered ; the scores stand on roots of the prime sum (FINDINGS, the line of component 4)',
          '  [T](5) gives no sentence for [P1] failing below rank 4: none entered (FINDINGS, the line of component 2)',
          '  the argument principle on the rectangle from real part 1 to 1.3: NOT RUN, as the score`s own line says', '']
    L += ['## (8): THE H CHOSEN AND THE HEIGHT REACHED ; THE ROOTS OF REAL PART 1 OR MORE ABOVE 445',
          '  H chosen %s (data/b787_right_of_1_partd.txt, committed at relay 3a511234 before any height above 5,000) ; RADIUS %s ; the height reached %s, the segments %d, contiguous from 5,000 %s ; %s' % (
              pdl.get('H'), pdl.get('RADIUS'), top, len(segs), contiguous, 'THE SCAN REACHES H' if top is not None and str(int(top)) == pdl.get('H') else '### THE SCAN DOES NOT REACH H'),
          '  the roots of real part 1 or more above 445: %d -- from 445 to 5,000 %s ((K5), the root near height 651) and from 5,000 to %s %d ; certified 0 (data/b787_right_of_1_zeros.txt %s) ; uncertified, roots of the prime sum, %d' % (
              (k5_n or 0) + len(above), k5_n, top, len(above), 'NOT WRITTEN' if not zero_banks else '### WRITTEN', (k5_n or 0) + len(above)),
          '  the roots above 5,000 by height to the unit and real part to four places: %s' % ' ; '.join(
              '%d %.4f' % (round(x['root'][1]), x['root'][0]) for x in above), '']
    # ### lines written
    L += ['## (2)(l), (8): EACH LINE WRITTEN TO PLACE-papers, AT THE PAPERS` HEAD (data/b787_ledger_lines.json ; data/b787_ledgers_c2.txt to _c5.txt)']
    L += ['  c%d %-14s %-26s %s :%s -- %s' % (x['comp'], x['kind'], x['key'], x['file'], ','.join(str(n) for n in x['lines']) or '### NOT FOUND AT HEAD',
                                             short(x['head'], 120)) for x in LW]
    L += ['  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join(' '.join(x) for x in chg)), '']
    # ### ledgers
    L += ['## (13): THE LEDGERS, NO DATED LINE REWRITTEN (the papers` from %s to HEAD, the relay`s from %s to the working file)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-34s %10d to %10d bytes ; lines added %d ; %s' % (l[0], l[1], l[2], l[3], l[5], l[6]) for l in leds]
    L += ['']
    # ### scans
    L += ['## (2), N5: THE SCANS',
          '  the per-commit scans (data/b787_address_scan_commits.txt): %d rows, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the ferry and identifier scans over every bank (data/b787_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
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
             controls=len([x for x in CS if x[3] != 'NOT AS PRINTED']), scores=len([x for x in SC if x[3] != 'NOT RUN']),
             h=1 if pdl.get('H') else 0, roots=1 if segs else 0, lines=len([x for x in LW if x['lines']]), corrigendum=len([x for x in cl_rows if x[2]]),
             w=len(wl), clauses=len(CLAUSES))
    count_ok = c == COUNT8
    L += ['## (8) THE COUNT, ONE DISPOSITION EACH, NONE SILENT: registrations %d ; tools %d ; controls %d ; scores %d ; the H %d ; the roots line %d ; lines written %d ; corrigendum lines %d ; entries of [W] %d ; clauses of (2) %d -- %s THE FIGURES (8) NAMES (%s)' % (
        c['registrations'], c['tools'], c['controls'], c['scores'], c['h'], c['roots'], c['lines'], c['corrigendum'], c['w'], c['clauses'],
        'EQUAL TO' if count_ok else 'DIFFERS FROM', ', '.join('%s %d' % kv for kv in sorted(COUNT8.items())))]
    L += ['### (a) THE THREE REGISTRATIONS AND (b) THE THREE TOOLS: under (3)(c) above ; (c) THE CONTROLS AND (d) THE SCORES: under (8) above, each by its line ;',
          '### (e) THE H AND THE HEIGHT REACHED, (f) THE ROOTS BY COUNT: above ; (g) EACH LINE WRITTEN: under (2)(l) above ; (h) THE FOUR CORRIGENDUM LINES: under (1) above']
    L += ['### (i) THE FIVE ENTRIES OF [W] (data/b787_author_words.txt, banked at 19:24:17Z before any clause resting on one): the entry, whole']
    L += ['  :%d %s' % (i_, short(t_, 300)) for i_, t_ in wl]
    L += ['### (j) THE CLAUSES (2)(a) TO (2)(m), EACH WITH THE STEP AT WHICH IT WAS USED OR THE WORDS NOT USED']
    L += ['  (%s) %s: %s' % cl_ for cl_ in CLAUSES]
    L += ['### the list of (3)(e): data/b787_writes_after_lock.txt, %s ; a record close takes no lock, the span read from the root commit to the closing commit' % (
              'WRITTEN AND COMMITTED' if os.path.isfile(os.path.join(D, '%s_writes_after_lock.txt' % ACT)) else 'ABSENT'), '']
    # ### (9): carried
    fi = ['%s :%s (%s)' % (x['file'], ','.join(str(n) for n in x['lines']) or '?', x['key']) for x in LW if x['kind'] != 'FINDINGS']
    L += ['## (9) WHAT THIS ACT LEAVES TO THE ACTS AFTER, ONE LINE EACH, EACH CARRIED']
    L.append('  TO the next papers act, from the navigator`s keys: the items b786`s gates printed (data/b786_closing.txt :364-:376), each carried to its paper`s next edition')
    L.append('  TO the next papers act: the reference lines for Titchmarsh`s treatise in three papers (The Epstein Control Object, The Residue of the Riemann Hypothesis, Paths to the Critical Line ; corrigendum (cm))')
    L.append('  TO the next papers act: the sentences at the older standing of the stage count in The Instructions, Exhaustive Enumeration and A Place to Stand (corrigendum (cm) ; the navigator`s thirty-eight keys)')
    L.append('  TO the next papers act: the source rows [SR-4] to [SR-8], [SR-4]`s file by the author`s hand')
    L.append('  TO the next papers act: the condition of W-ORD-STANDING-IN-ONE-PLACE, read at the gates of the six papers b786`s closing names for it (OPEN_TRAILS :19781, :20375)')
    L.append('  TO the next papers act: the fact items this act writes, each for its paper`s next edition: %s' % ' ; '.join(fi))
    L.append('  TO the next act that edits tools: what b786`s closing carries to it, unchanged ; this act edits no standing tool')
    L.append('  TO a later Lean act: what (R395)(4)(h) names ; the seven rows of (4)(c) not decided ; Part 2 of (4)(e)`s order')
    L.append('  TO the navigator`s seat: the sense of "independent" pair by pair ([W4]), nothing of it entered at this act')
    L.append('  TO the navigator`s seat: the certificate at the root near height 651, priced at about 22,000 evaluations at 3,072 bits, 5.6 hours on four processes at best (data/b787_right_of_1_controls.txt, PART C), not run ; the eleven roots above 5,000 uncertified ; [Z]`s sentence for a count inside its range not entered for want of certified zeros')
    L.append('  TO the navigator`s seat: [P1] refuted below rank 4 at two cases (B3, delta 0.01), for which [T](5) gives no sentence ; no key cut for the three Trivium papers ((6))')
    L.append('  TO the navigator`s seat: (K1), the edge code on Bombieri and Ghosh`s Theorem 7, printed as the navigator`s figure and not rebuilt at this act')
    L.append('  TO the second stage: [K7] and choice 5A')
    L.append('  TO the deposit act: the four runs of (2)(a) ; nothing deposited at this act')
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b787_steps.json), THE WAITS APART']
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
    c4 = [r for r in steps if r['phase'] == 'component 4']
    c5 = [r for r in steps if r['phase'] == 'component 5']
    L += ['## THE CEILING ((R397)(3)): %d hours from the opening row %s, the waits inside them, ending %s ; at this page %.2f h, within by %.2f h ; (4) begun at %s (its first row), before %s, the hour 4 ; the close begun at %s (its first row), before %s, the hour the price table prints ; (3)(d)`s default not used: the scan reached its H before the close`s hour (data/b787_price.txt, its foot: %s)' % (
        CEILING_H, OPENING, CEILING_END, used, CEILING_H - used, (c4[0]['at'] if c4 else '?')[11:19], C4_BY[11:19], (c5[0]['at'] if c5 else '?')[11:19],
        CLOSE_BY[11:19], foot('%s_price.txt' % ACT)), '']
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
        L += ['  ### NO ACT ROOT BANKED (data/b787_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b787_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s): %s' % (w['end'] or 'NONE', w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE, BY (10) THE RECOMMENDED OPTION')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED ; by (10), where the root`s answer is not ready at the closing, the recommended option']
    L += ['']
    # ### N1-N5 (the ferry :73)
    n1 = all(r['alone'] and r['r_before_t'] and r['t_before_b'] and r['tool_before_run'] for r in REG)
    csd = dict((x[0], x) for x in CS)
    n2 = all(csd[k][3] == 'HOLDS' for k in ('(K2)', '(K3)', '(K5)'))
    n3 = zero_banks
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
    L += ['## THE NAVIGATOR`S EXPECTATIONS (the ferry :73), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- each registration`s commit alone and before the commit of its opening run, each tool`s commit before its run: %s' % (
              'HOLDS' if n1 else 'DOES NOT HOLD', ' ; '.join('%s %s, %s, tool %s before its run %s' % (r['name'], r['commit'], 'alone' if r['alone'] else 'NOT ALONE', r['tool_commit'],
                                                                                                         'YES' if r['tool_before_run'] and r['t_before_b'] else 'NO') for r in REG)),
          '  (N2) %s -- (K2), (K3) and (K5) return what the banks hold: %s' % ('HOLDS' if n2 else 'DOES NOT HOLD', ' ; '.join('%s %s' % (k, csd[k][3]) for k in ('(K2)', '(K3)', '(K5)'))),
          '  (N3) %s -- the evaluator in balls certifies the root near height 651 inside two hours: %s ; data/b787_right_of_1_zeros.txt %s' % (
              'HOLDS' if n3 else 'DOES NOT HOLD', csd['(K7)'][3], 'WRITTEN' if zero_banks else 'NOT WRITTEN'),
          '  (N4) %s -- the close puts no question to the author but the root`s: questions asked since the opening row %d (other headers: %s ; asked more than once: %s) ; the root`s %d' % (
              'HOLDS' if n4 else 'DOES NOT HOLD', len(A), ', '.join(str(x) for x in other_q) or 'NONE', ', '.join(reasked) or 'NONE', len(rootw)),
          '  (N5) %s -- every commit before this page read back at its remote (%s) ; the gated repository with no commit (%s) ; the per-commit address scans, each previous address 0 and the author`s name 0: %s ; the act`s banks holding an identifier kind, a host form, the profile name or a profile path: %s ; the hook`s own bank (%s): host %s, profile %s, paths %s ; the act`s root json %s ; the closing commit and its row read back in the closing message' % (
              'HOLDS TO THIS PAGE' if n5 else 'DOES NOT HOLD', 'ALL' if rb_ok else 'NOT ALL', 'YES' if g_ok else 'NO', 'ALL %d' % len(percommit) if addr_ok else 'NOT ALL',
              '; '.join('%s (%s ; host %d, profile %d, paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in bad_act) or 'NONE',
              HOOK_BANK, hb['host'] if hb else '?', hb['profile'] if hb else '?', hb['ppath'] if hb else '?',
              ('host forms %d, profile paths %d' % (HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))) if root else 'NOT YET WRITTEN'), '']
    nheld = sum(1 for x in (n1, n2, n3, n4, n5) if x)
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b787_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS (data/b787_defects.txt), EACH BY ITS HEAD']
    HEAD_RX = r"^    (\([a-z]'?\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)"
    L += ['  ' + (re.match(HEAD_RX, l).group(1) if re.match(HEAD_RX, l) else l.strip()[:160]) for l in dfl]
    L += ['## THE EVENTS: (1) to (%s) (data/b787_events.txt) ; the hook`s refusals in its own bank, %d rows, by kind: %s' % (
        ev[-1] if ev else '0', hk_rows, ', '.join('%s %d' % kv for kv in sorted(hk.items())) or 'NONE')]
    ps_p = os.path.join(D, '%s_events_postseal.txt' % ACT)
    psl = [l for l in rd('%s_events_postseal.txt' % ACT).split(NL) if re.match(r'^    \((\d+)\) ', l)] if os.path.isfile(ps_p) else []
    pst = tags('%s_events_postseal.txt' % ACT) if psl else dict(claim=0, close=0, repeat=0, new=0)
    L += ['## THE ROWS AFTER THE ROOT (data/b787_events_postseal.txt, by tools/standing/append.py): %d ; CLAIM %d, CLOSE %d ; REPEAT %d, NEW %d' % (
        len(psl), pst['claim'], pst['close'], pst['repeat'], pst['new'])]
    L += ['  ' + (re.match(r"^    (\(\d+\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)", l).group(1) if re.match(r"^    (\(\d+\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)", l) else l.strip()[:160]) for l in psl]
    sw = dict((x[0], x[3]) for x in SC)
    v = '### ### **b787 CLOSED AS A RECORD CLOSE: COMMITS READ BACK %s ; REGISTRATIONS 3 EACH ALONE BEFORE ITS RUN, N1 %s ; CONTROLS (K2) (K3) (K5) HOLD, N2 %s ; NO CERTIFICATE AT THE ROOT NEAR 651, N3 %s ; H %s REACHED %s, ROOTS ABOVE 445 OF REAL PART 1 OR MORE %d, CERTIFIED 0 ; (Z1) %s (Z2) %s (Z3) %s ; (R1) %s (R2) %s ; [P1] %s [P2] %s [P3] %s [P4] %s ; LINES TO PLACE-papers %d ; THE COUNT %s ; N4 %s ; N5 %s ; EXPECTATIONS %d OF 5 ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f APART ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', 'HOLDS' if n1 else 'DOES NOT HOLD', 'HOLDS' if n2 else 'DOES NOT HOLD', 'HOLDS' if n3 else 'DOES NOT HOLD',
        pdl.get('H'), int(top) if top else '-', (k5_n or 0) + len(above), sw['(Z1)'], sw['(Z2)'], sw['(Z3)'], sw['(R1)'], sw['(R2)'], sw['[P1]'], sw['[P2]'], sw['[P3]'], sw['[P4]'],
        len([x for x in LW if x['lines']]), 'EQUALS (8)`S' if count_ok else 'DIFFERS', 'HOLDS' if n4 else 'DOES NOT HOLD', 'HOLDS' if n5 else 'DOES NOT HOLD', nheld,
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
