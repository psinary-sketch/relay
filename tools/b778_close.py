# -*- coding: utf-8 -*-
"""tools/b778_close.py -- b778, (R388)(2): THE RECORD CLOSE. b777's close tool (tools/b777_close.py, read whole at 18:51Z) renamed for this
act and set to (R388); written by the Write tool at Component 4 and committed before any run.

(2): "THE CLOSE is b777's: a record act. It builds no Lean, dispatches nothing and deposits nothing; its commits are read back at each remote;
each edition's digest is set beside part 2's; each ledger's old bytes are a prefix of its new; the address scan, the ferry scan and the
identifier scan run over every commit and bank of the act; and one closing page, data/b778_closing.txt, prints each item (9) counts with its
disposition, the hours by step with the waits apart, and the root's answer. No face is composed, no pass in an earlier act's mode runs, no
score reader runs, and the pre-push suite runs at the deposit act."

  python -X utf8 -u tools/b778_close.py scans dry|bank
        the ferry scan (tools/ferry_scan.py's own pass, its struck clauses and stems read from their owners) and the identifier scan (the
        gate's kinds, tools/b778_gate.py ids_hit, the host's folders by tools/standing/hostmask.py, the profile's folder by its name read from
        the environment, and a profile path in its drive or shell form, the short name included -- the arm b777's tool lacked, data/b778_defects.txt
        (e) and (f)) over every bank the act writes (data/b778_*, data/act_current.json), each with a planted control; by place, line and kind
        alone, never a line's text or a value; `bank` writes data/b778_close_scans.txt and .json (the scans bank itself not scanned). The
        address scan is its own tool's (tools/b778_address_scan.py scan --bank).
  python -X utf8 -u tools/b778_close.py closing dry|write
        the page: every commit of the act read back at its remote (one ls-remote per repository), each edition's digest beside part 2's,
        each ledger's old bytes a prefix of its new, the scans' verdicts and the scans run again over the banks written since, the count of
        (9) item by item with its disposition, the hours by step from the step rows with the waits apart (each wait read from the
        transcript's answer record and its push capture or put bank, beside the events bank's figure), the ceiling, the root and the root's
        answer, N1 to N5, (10)'s carried lines, the lines of (6)(a) for v7.0 and for the author's read, the defects and the misses; the page
        scanned before it is written and refused on any identifier kind, host form, profile name or profile path. `write` writes
        data/b778_closing.txt; it refuses with no act root.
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
import b778_worklist as K   # noqa: E402
import b778_gate as GT      # noqa: E402
import b778_keys as KT      # noqa: E402
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b778'
NL = '\n'
PP = K.PP
GATED = K.GATED_DIR
OPENING = '2026-12-04T15:55:18Z'   # ### the opening row, step 1 (data/b778_steps.json row 1, relay d2178106), the ceiling's start ((R388)(3))
CEILING_H = 8
BEGIN_BY_H = 3
CEILING_END, BEGIN_BY_AT = '2026-12-04T23:55:18Z', '2026-12-04T18:55:18Z'
SCANS = 'b778_close_scans'
CLOSING = 'b778_closing.txt'
ROOT_HEADER = 'Next act'
HOOK_BANK = 'data/b778_hook_refusals.txt'   # ### the hook's own bank, appended by the hook alone and never staged (data/b778_defects.txt (e))
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md')
LEDGERS_RELAY = ('data/act_roots.txt', 'data/b675_corrigenda.txt')
ORDER6 = (('PATHS', 'Paths to the Critical Line'), ('RES', 'The Residue of the Riemann Hypothesis'), ('SURR', 'The Unconditional Surround of \u03be'))
QUESTION = {'PATHS': 1, 'RES': 2, 'SURR': None}   # ### (6)(c): questions 1 and 2 ; the Surround clean by (6)(b), entered on the word of 16:48
B777_ROOT = 'cde8cfb0'
# ### (R388)(9) as written (ferry :27): the figures it gives; the [SRC-N] files, the reference lines of [MAP] and the entries of [W] it counts
# ### with no figure, each printed with its block's own count beside it
COUNT9 = dict(keys=31, src=3, frame=3, orders=8, carried=4, facts=7, corrigendum=6, papers=3)
FRAME_LN = {'PATHS': 47, 'SURR': 49, 'RES': 51}   # ### part 3 of (R387) (data/b777_texts.txt), standing by (R388)'s [FP] (data/b778_texts.txt :21)
MAP_LNS = (17, 18, 19)                            # ### part 3's [MAP], the lines the keys add or change (data/b778_texts.txt :17-:19)
PATH_RX = re.compile(r'(?i:[A-Z]:[\\/]+Users[\\/]+)|(?i:/[a-z]/Users/)')   # ### scratch acct778.py's pattern, less the name
# ### (R388)(10), ferry :29, one line each as the ruling names them; what b777's closing carries is quoted from it (:610, :611, :613, :614, :617)
CARRIED = (
    ('the act for the six Day 1 companions', 'b777`s [F3] (its fact item at OPEN_TRAILS :%(b777F3)s); the frame paragraphs for those six and their gates; and this act`s [F2], [F3] and [F4] (OPEN_TRAILS :%(F2)s, :%(F3)s and :%(F4)s) ((R388)(10)) ; and, by the author`s answer at this act`s root (data/b778_author_words_preseal.txt :28), in the same act the next editions of Paths to the Critical Line and The Residue of the Riemann Hypothesis from the items carried at this act`s gates (OPEN_TRAILS :%(g)s), the re-cut of The Third Identity Element of Arithmetic being with the navigator, its keys coming with the ruling'),
    ('the Lean act`s second cut, under its own ruling', 'what b777`s closing carries to it, as its :610 words it: "%(lean)s"'),
    ('the act that computes and banks', 'what b777`s closing carries to it, as its :611 words it: "%(comp)s" ; and this act`s [F6] (OPEN_TRAILS :%(F6)s) ((R388)(10))'),
    ('the monograph`s next edition, v7.0', '[F7] (OPEN_TRAILS :%(F7)s; b777`s fact item at :20455 standing until v7.0 is delivered) and the lines of (6)(a), listed above by paper ((R388)(10))'),
    ('the next act that edits tools', 'what b777`s closing carries to it, as its :617 words it: "%(tools)s"'),
    ('the deposit act', 'what b777`s closing carries to it, as its :613 words it: "%(dep)s"'),
    ('the author`s hand (HELD)', 'what b777`s closing carries to it, as its :614 words it: "%(hand)s"'),
)
# ### beyond (10), from this act's own banks, one line each
CARRIED_OWN = (
    ('each paper at its next edition', 'the five items of the author`s words on questions 1 and 2 (Paths (c)-1, (f)-1 and the claim in its row T4 ; the Residue (b)-1 and (e)-1), at OPEN_TRAILS :%(g)s, those for R1, the heading of section 8, the lead-in, Paths` T4 and the Residue`s line 97 in the author`s wording (data/b778_author_words_preseal.txt :19-:24) ; W-ORD-SIGN-SECTORS, W-ORD-MIDDLE-CUT-PAPER-ROWS, W-ORD-ANNEX-D-SINGLE-ZERO and W-ORD-NOVEMBER-RIDERS as b777`s closing carries them (data/b778_ledgers.txt)'),
    ('the next act that edits tools', 'the hook`s mask, which writes a refused command with the profile`s folder in it to the refusals bank (data/b778_defects.txt (e)) ; the checks template`s line naming a folder under the profile (tools/standing/fold/checks.tpl :218, data/b778_defects.txt (g)) ; the worklist`s SP line, the scratch folder under the profile in its short form (tools/b778_worklist.py :65, data/b778_defects.txt (f)) ; the intake`s five needle shapes (data/b778_misses.txt (1))'),
    ('the monograph`s next edition, v7.0', 'the Lean builder`s NOTE on the monograph`s row K5, a declaration at a line its row does not state, three times in the entry bank (data/b778_safe.json; data/b778_events.txt (28))'),
)
W_EXPECT = ('3 Dec 20:27, by paste:', '3 Dec 23:59, typed:', '4 Dec 00:26, by paste:', '4 Dec 00:33, by paste:', '4 Dec 00:49, at b777',
            '4 Dec 00:55, typed:', '4 Dec 01:25, typed:', "The author's word for a clean gate, of 3 December 16:48")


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


def path_forms(text):
    return len(PATH_RX.findall(text))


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
    pd = 'x ' + 'C:' + '/' + 'Us' + 'ers/ABCDEF~1/AppData/y'
    out.append(('PLANTED: a line carrying a profile path in its drive form with a short name counted by the path arm (the scratch folder`s shape, data/b778_defects.txt (f))',
                path_forms(pd) == 1))
    pz = 'x ' + '/c' + '/Us' + 'ers/abc/y'
    out.append(('PLANTED: a line carrying a profile path in its shell form counted by the path arm', path_forms(pz) == 1))
    cl = 'a clean line of the record, with the short form ECHOCH~1 alone.'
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
    names = banks(exclude=(SCANS + '.txt', SCANS + '.json'))
    rows, hits = run_scans(names, struck, stl)
    nk = [r for r in rows if flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R388)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b778_close.py scans)' % (ACT, utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s'
         % ACT, '### own pass (_scan_both: the struck clauses of data/STRUCK_CLAUSES.md and the stems read from their owners, each excepted use apart); the',
         '### identifier scan by the gate`s kinds (tools/b778_gate.py ids_hit: the author`s name, ORCID, previous address and user name, the account), the',
         '### host`s folders by tools/standing/hostmask.py`s count, the profile`s folder by its name read from the environment, and a profile path in',
         '### its drive or shell form, the short name included (data/b778_defects.txt (e), (f)). By place, line and kind alone: no line`s text and no',
         '### value printed. A ferry hit is a string, not a fault; the reader rules each (data/b778_events.txt). The hook`s own bank (%s) is' % HOOK_BANK,
         '### among the banks, counted as any other, and named apart under N5 on the closing page.', '',
         '## THE CONTROLS FIRST']
    L += ['  %-150s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED') for w, v in ctl]
    L += ['', '## THE BANKS: bank | bytes | lines | struck | stems | excepted | identifier kinds | host forms | profile name | profile paths']
    L += ['  %-52s %9d %6d | %d | %d | %d | %s | %d | %d | %d' % (r['bank'], r['bytes'], r['lines'], r['struck'], r['stems'], r['excepted'],
                                                                  ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in rows]
    L += ['', '## THE FERRY HITS, BY PLACE (bank :line col, the label; each read by hand, its ruling in the events bank)']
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
    r = subprocess.run(['git', '-C', repo, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        return None, 'FAILED exit %d' % r.returncode
    return ((r.stdout.split() or [''])[0] or None), 'read'


def read_backs():
    # ### every commit of the act in each repository: git rev-list from the act's start (the relay's c794e20d, the papers' 55fb0177, the gated
    # ### repository's 42383bc1, the first entry's parent) to HEAD -- the step rows' commits and the rows commits alike; each step row's commit checked among them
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
        ret = [str(x) for x in (p.get('returned_d') or [])] + [str(x) for x in (p.get('returned') or [])]
        out.append(dict(edition=p['edition'], source=p['source'], part2=p['want_sha'], comp=p['comp_sha'], verdict=p['verdict'],
                        returned=ret, keys=p['keys'], head=sha(b) if rc == 0 else None, src_same=src == srch and bool(src)))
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
    t = rd('%s_relay_push-b778-preroot_push_out.txt' % ACT)
    return re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', t)


# ### this act's events bank words each wait "THE WAIT: from the push 17:28:44Z to the answer 17:36:54Z, 0.14 h" (events (24), (26))
WAIT_RX = r'THE WAIT: from the (?:push|put)[^:]*? (\d\d:\d\d:\d\dZ) to the answer (\d\d:\d\d:\d\dZ), ([\d.]+) h'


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
            start, how = caps[k - 1], 'from the relay`s push, as (6)(c) orders it'
        else:
            start, how = j['at'], 'from the put bank'
        e_ = ev[k - 1] if k - 1 < len(ev) else None
        out.append(dict(k=k, header=q['header'], start=start, end=end, how=how, hours=round(hours(start, end), 2) if end else None,
                        answer=hits[0][1] if hits else None, answers=len(set(a for _t, a in hits)), events=e_))
    return out


# ### ------------------------------------------------------------------ THE COUNT OF (9)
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


def count9():
    e = jl('%s_editions.json' % ACT)
    keys = []
    for p in e['papers']:
        for r in p['rows']:
            keys.append((p['edition'].split('/')[-1], r['id'], r['kind'], r['verdict'] + ((' at :%s' % r['line']) if r.get('line') not in (None, '', '-') else '')))
    sj = jl('%s_sources.json' % ACT)
    src = []
    for r in sj['rows']:
        if r.get('held'):
            d_ = 'FOUND, %s bytes, sha256 %s, read again %s ; a work BIBLIOGRAPHY.md holds (at :%s), its read of %s by a dated line at :%s, no earlier line rewritten' % (
                format(int(r['size']), ','), r['sha256'][:16], r.get('reread'), ', :'.join(str(x) for x in r.get('held_lines') or []) or '?',
                ', '.join(r.get('dates') or []) or '?', r.get('bib_line'))
        else:
            d_ = 'FOUND, %s bytes, sha256 %s, read again %s ; a row of BIBLIOGRAPHY.md`s section 10 at :%s under `%s`' % (
                format(int(r['size']), ','), r['sha256'][:16], r.get('reread'), r.get('bib_line'), r['key'])
        src.append((r['row'], d_))
    srcn = []
    for l in rd('%s_sources_find.txt' % ACT).split(NL):
        m = re.match(r'^  (N\d+)\s+\| file (\d+) \| ([\d,]+) bytes \| ([0-9a-f]{16}) \| RECEIVED', l)
        if m:
            srcn.append(('%s file %s' % (m.group(1), m.group(2)), '%s bytes, sha256 %s, RECEIVED by its size and digest and not used: in neither data/b778_sources.txt nor BIBLIOGRAPHY.md ((5))' % (m.group(3), m.group(4))))
    # ### the reference lines: (7)'s rows by paper, part 3's [MAP] entries by paper, and the map laid over part 3 of (R387)'s
    rc = rd('%s_refcompare.txt' % ACT).split(NL)
    maprows, sec, heads, laid = [], None, {}, {}
    for l in rc:
        m = re.match(r'^  (PATHS|RESIDUE|SURROUND) v[\d.]+ \| data/b778_texts\.txt :(\d+) \| (.*?) \| (\d+) \| (.*?) \| (.*)$', l)
        if m:
            laid[m.group(1)] = (int(m.group(4)), m.group(5), m.group(6))
            continue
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
    bodyw = re.findall(r'BODY WORKS WITH NO REFERENCE LINE (\d+)', rc[-2] if len(rc) > 1 else '') or re.findall(r'BODY WORKS WITH NO REFERENCE LINE (\d+)', NL.join(rc))
    tx = rd('%s_texts.txt' % ACT).split(NL)
    mapblk = {}
    for ln in MAP_LNS:
        m = re.match(r'^  (PATHS|RESIDUE|SURROUND) v[\d.]+: (.*)$', tx[ln - 1])
        if m:
            mapblk[m.group(1)] = [x.strip().rstrip('.') for x in m.group(2).split(' ; ') if x.strip()]
    # ### the frame paragraphs: part 3 of (R387) :47, :49, :51 by paper, standing by (R388)'s [FP]; each banked in its gate bank's line (d) and printed in no paper
    b7 = rd('b777_texts.txt').split(NL)
    frames = []
    for k, _t in ORDER6:
        ln = FRAME_LN[k]
        m = re.match(r'^  (FP-\d+), (.*?): "(.*)$', b7[ln - 1])
        gb = rd('%s_gate_%s.txt' % (ACT, k)).split(NL)
        dl = [i for i, l in enumerate(gb, 1) if l.startswith('## (d) THE FRAME: %s, part 3 of (R387) :%d' % (m.group(1) if m else '?', ln))]
        opening = m.group(3)[:80] if m else ''
        in_gate = bool(opening) and opening in NL.join(gb)
        in_paper = []
        for x in e['papers']:
            if opening and opening in git(PP, 'show', 'HEAD:%s' % x['edition'])[1].decode('utf-8', 'replace'):
                in_paper.append(x['edition'])
        for f in gout(GATED, 'ls-tree', '-r', '--name-only', 'HEAD').split(NL):
            if f.endswith('.md') and opening and opening in git(GATED, 'show', 'HEAD:%s' % f)[1].decode('utf-8', 'replace'):
                in_paper.append('the gated repository`s ' + f)
        frames.append((m.group(1) if m else '?', k, ln, dl, in_gate, in_paper))
    lc = jl('%s_ledgers.json' % ACT)
    ot = ot_head()
    orders = []
    for f in lc['fact_items']:
        o_ = int(f['ot'])
        cl = [i for i, l in enumerate(ot, 1) if l.startswith('THE FACT ITEM AT OPEN_TRAILS :%d CLOSED at b778' % o_)]
        orders.append((o_, int(f['part3']), f['words'], ', '.join(f.get('keys') or []) or 'NO KEY', bool(f.get('keys_ok')), cl))
    carried = [(c['name'], int(c['entry'])) for c in lc['carried']]
    fj = jl('%s_facts.json' % ACT)
    facts = [(f['key'], int(f['line']), f['text'], ot[int(f['line']) - 1] == f['text']) for f in fj['fact_items']]
    cj = jl('%s_corrigendum.json' % ACT)
    # ### each line's read cited by its line in the corrigendum bank and not printed: the read of (am) carries a word the ferry scan's stem arm
    # ### counts (the first dry's page :232; data/b778_events.txt (30), (31))
    cl_ = dict((m.group(1), i) for i, l in enumerate(rd('%s_corrigendum.txt' % ACT).split(NL), 1) for m in [re.match(r'^  \(([a-z]{2})\)', l)] if m)
    corr = [(c['item'], c.get('source') or '', c.get('as_source_holds_it'), cl_.get(c['item'].strip('()'), 'NOT FOUND')) for c in cj['corrigendum']]
    reg = git(PP, 'show', 'HEAD:REGISTRY.md')[1].decode('utf-8').split(NL)
    regs = []
    for r in lc['registry']:
        hit = [i for i, l in enumerate(reg, 1) if l.startswith('| `REGISTRY.md:%d` | %s |' % (int(r['row']), r['id'])) and ('(`%s`)' % r['edition']) in l]
        regs.append((r['code'], r['id'], int(r['row']), r['edition'], hit))
    sf = jl('%s_safe.json' % ACT)['entries']
    pre = rd('%s_author_words_preseal.txt' % ACT)
    papers = []
    for k, t in ORDER6:
        q = QUESTION[k]
        m = re.search(r'The answers to data/b778_put_%d\.json, as the composer.s prompt returned them:\n"(\w+)" = "([^"]+)"' % q, pre) if q else None
        rbk = sf[k]['readback']
        pin = rbk.get('papers_inside')
        papers.append((k, t, sf[k]['commit']['sha'][:8], sf[k]['commit']['parent'][:8], (rbk.get('remote_main') or '')[:8], rbk.get('private'),
                       rbk.get('as_wanted'), len(pin) if isinstance(pin, (list, tuple, dict)) else pin, q, m.group(2) if m else None))
    fl = dict((f[0], f[1]) for f in facts)
    return dict(keys=keys, src=src, srcn=srcn, maprows=maprows, mapheads=heads, mapblk=mapblk, laid=laid, bodyw=int(bodyw[-1]) if bodyw else None,
                frames=frames, orders=orders, carried=carried, facts=facts, corr=corr, regs=regs, errata=lc.get('errata'), papers=papers,
                w=w_entries(fl, sf['SURR']['commit']['sha'][:8]))


def w_entries(fl, surr_commit):
    aw = rd('%s_author_words.txt' % ACT).split(NL)
    ent = [(i, l.strip()) for i, l in enumerate(aw, 1) if l.startswith('  ') and i > 2]
    kc, kh = keys_naming(r'for a character'), keys_naming(r'ruling')
    km = keys_naming(r'common definition|^section 1, the same$')
    k125, kinf = keys_naming(r'01:25'), keys_naming(r'the same word')
    disp = [
        'APPLIED by key %s in the Residue v2.3 (the wording settled for a character), and ENTERED by [F1] at OPEN_TRAILS :%s for Balance and Positivity, the line owed to it ((8))' % (
            ', '.join(kc) or 'NONE', fl.get('[F1]')),
        'APPLIED by keys %s (the headings of Paths` section 8 and the Residue`s section 2), read at each edition`s gate under (6)(f) ; Paths` heading of section 1 carried as its item (f)-1 at OPEN_TRAILS :%s ; ENTERED for every paper by [F5] at :%s' % (
            ', '.join(kh) or 'NONE', fl.get('PATHS its item (f)-1'), fl.get('[F5]')),
        'APPLIED by keys %s in Paths v1.3 (part 3`s [O] for OPEN_TRAILS :20463, closed), the Surround`s own definition standing as the common one ([O] for :20465, closed) ; at the gates the criterion paper`s definition listed for the author`s read and the monograph`s for v7.0 (data/b778_gate_read_PATHS.txt, data/b778_gate_read_SURR.txt)' % (
            ', '.join(km) or 'NONE'),
        'THIS ACT, (R388): the next editions of Paths and the Residue and [F1] ; the six Day 1 companions and v7.0 carried by (10) below ; the root question of (12), whose answer puts the next editions of Paths and the Residue from the items carried at this act`s gates in the act for the six Day 1 companions (data/b778_author_words_preseal.txt :28)',
        'THIS ACT, (R388), by the author`s answer at b777`s root (data/b777_author_words_preseal.txt :18)',
        'ENTERED by [F4] at OPEN_TRAILS :%s ; carried to the act for the six Day 1 companions by (10)' % fl.get('[F4]'),
        'APPLIED by key %s (the summary`s lead-in) ; INFERRED, PRINTED AS INFERRED ((8)): the navigator`s extension to the paper`s other places carrying a count, by keys %s, each naming "the same word"' % (
            ', '.join(k125) or 'NONE', ', '.join(kinf) or 'NONE'),
        'APPLIED at (6)(b): The Unconditional Surround of \u03be entered on it at the gated %s, no question put and no wait ; Paths and the Residue, their gates not clean, each put to the author by questions 1 and 2' % surr_commit,
    ]
    ok = len(ent) == len(W_EXPECT) and all(t.startswith(w) for (_i, t), w in zip(ent, W_EXPECT))
    return dict(rows=[(i, t, disp[n] if ok else 'NOT READ: the entry is not the one the tool expects') for n, (i, t) in enumerate(ent)], ok=ok,
                keys=dict(kc=kc, kh=kh, km=km, k125=k125, kinf=kinf))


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


def b777_carried(to):
    return [l for l in rd('b777_closing.txt').split(NL) if l.startswith('  TO %s: ' % to)]


def quoted(to):
    t = b777_carried(to)
    return t[0][len('  TO %s: ' % to):] if len(t) == 1 else 'NOT FOUND ONCE'


# ### ------------------------------------------------------------------ THE PAGE
def counts_of(bank, rx):
    return re.findall(rx, rd(bank), re.M)


def tags(bank):
    t = rd(bank)
    return dict(claim=len(re.findall(r'\[CLAIM ;', t)), close=len(re.findall(r'\[CLOSE ;', t)), repeat=len(re.findall(r'; REPEAT ', t)),
                new=len(re.findall(r'; NEW\]', t)))


def foot(name):
    p = os.path.join(D, name)
    if not os.path.isfile(p):
        return 'ABSENT'
    L = [l for l in rd(name).split(NL) if l.startswith('### ###')]
    return L[-1] if L else 'NO VERDICT LINE'


def closing(mode):
    t0 = time.time()
    root_p = os.path.join(D, '%s_act_root.json' % ACT)
    root = json.load(io.open(root_p, encoding='utf-8')) if os.path.isfile(root_p) else None
    rb = read_backs()
    eds = editions()
    leds = ledgers()
    chg = pp_changes()
    W = waits()
    C = count9()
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
    L = ['%s -- THE CLOSING RECORD, UNDER (R388): THE RULING OF THE CARRIED ITEMS, A RECORD ACT (%s; tools/b778_close.py closing)' % (ACT, now), '']
    L += ['### (R388)(2): the commits read back at each remote; each edition`s digest beside part 2`s; each ledger`s old bytes a prefix of its new; the address,',
          '### ferry and identifier scans over every commit and bank; the count of (9) with each item`s disposition; the hours by step with the waits apart; the',
          '### root`s answer. No face composed, no pass in an earlier act`s mode run, no score reader run; the pre-push suite runs at the deposit act.',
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
    L += ['  the commits after this page (the closing commit and its step row) are pushed after it and read back in the closing message', '']
    # ### editions
    L += ['## (2), (4), N1: THE EDITIONS, EACH COMPOSITION`S DIGEST BESIDE PART 2`S, AND THE BLOB AT THE PAPERS` HEAD']
    for x in eds:
        L.append('  %-52s keys %d ; part 2 %s ; composed %s ; %s ; returned under (4)(b), (4)(d) or (4)(e) %s ; at HEAD %s %s ; its source at HEAD its bytes at the act`s start %s' % (
            x['edition'], x['keys'], x['part2'][:16], x['comp'][:16], x['verdict'], ', '.join(x['returned']) or 'NONE', (x['head'] or 'ABSENT')[:16],
            'EQUAL' if x['head'] == x['comp'] == x['part2'] else 'DIFFERS', x['src_same']))
    L += ['  (4)(e), the two declarations read at their tags (data/b778_declarations.txt, its foot): %s' % foot('%s_declarations.txt' % ACT)]
    L += ['  (4)(f), the REGISTRY blocks, each naming its edition the copy of record (data/b778_ledgers.txt): %s' % ' ; '.join(
        '%s %s (row :%d) %s at REGISTRY :%s' % (g[0], g[1], g[2], g[3].split('/')[-1], ', :'.join(str(i) for i in g[4]) or 'NOT FOUND') for g in C['regs'])]
    L += ['  (4)(f), the ERRATA lines, one for each edition, each saying the paper has no deposited edition: %s (data/b778_ledgers.txt)' % C['errata']]
    L += ['  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join('%s %s' % (s_, p_) for s_, p_ in chg)), '']
    # ### ledgers
    L += ['## (2): THE LEDGERS, EACH ONE`S OLD BYTES A PREFIX OF ITS NEW (the papers` from %s to HEAD, the relay`s from %s to the working file)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-26s %10d to %10d bytes ; a prefix %s ; lines added %d' % l for l in leds]
    L += ['']
    # ### scans
    L += ['## (2): THE SCANS',
          '  the address scan over the act`s commits and banks (data/b778_address_scan.txt, its foot): %s' % addr,
          '  the per-commit scans (data/b778_address_scan_commits.txt): %d rows, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the gated repository`s three commits: not among the address scan`s places; each screened at its stage by the entry tool`s identifier kinds, no placing (data/b778_safe.txt)',
          '  the ferry and identifier scans over every bank (data/b778_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
          '  the same scans over the %d banks written or changed since that bank: ferry hits %d ; identifier kinds %d banks ; host forms %d ; profile name %d ; profile paths %d%s' % (
              len(arows), len(ahits), sum(1 for r in arows if r['kinds']), sum(r['host'] for r in arows), sum(r['profile'] for r in arows),
              sum(r['ppath'] for r in arows), (' -- ' + '; '.join('%s :%d col %d %s' % h for h in ahits)) if ahits else '')]
    allrows = dict((r['bank'], r) for r in (sc['rows'] if sc else []))
    allrows.update(dict((r['bank'], r) for r in arows))
    fb = [r for b_, r in sorted(allrows.items()) if flagged(r)]
    L += ['  the banks holding a host form, the profile name or a profile path, by bank, no form printed: %s' % (
        '; '.join('%s (host %d ; profile %d ; paths %d)' % (r['bank'], r['host'], r['profile'], r['ppath']) for r in fb) if fb else 'NONE'), '']
    # ### the count of (9)
    c = dict(keys=len(C['keys']), src=len(C['src']), srcn=len(C['srcn']), map=len(C['maprows']), frame=len(C['frames']), orders=len(C['orders']),
             carried=len(C['carried']), facts=sum(1 for f in C['facts'] if f[0].startswith('[F')), corrigendum=len(C['corr']),
             w=len(C['w']['rows']), papers=len(C['papers']))
    mapn = dict((s_, len(v_)) for s_, v_ in C['mapblk'].items())
    L += ['## (9) THE COUNT, ONE DISPOSITION EACH, NONE SILENT: keys %d ; [SRC] rows %d and [SRC-N] files %d ; reference lines of [MAP] %d ; frame paragraphs %d ; fact items of [O] served %d and orders carried %d ; fact items of [F] %d ; corrigendum lines %d ; entries of [W] %d ; editions of (6) %d' % (
        c['keys'], c['src'], c['srcn'], c['map'], c['frame'], c['orders'], c['carried'], c['facts'], c['corrigendum'], c['w'], c['papers'])]
    L += ['### (a) THE 31 KEYS OF PART 2 IN THREE PAPERS (data/b778_editions.json) -- edition | key | kind | disposition']
    L += ['  %-38s %-10s %-14s %s' % k for k in C['keys']]
    L += ['### (b) THE ROWS OF PART 3`S BLOCK [SRC] (data/b778_sources.txt and .json)']
    L += ['  %-8s %s' % s_ for s_ in C['src']]
    L += ['### (b`) THE FILES OF [SRC-N] (data/b778_sources_find.txt), RECEIVED AND NOT USED, NAMED ONCE ((5)): %d files on 5 lines of part 3 (:10-:14), its fifth line naming two' % len(C['srcn'])]
    L += ['  %-10s %s' % s_ for s_ in C['srcn']]
    L += ['### (c) THE REFERENCE LINES OF BLOCK [MAP], EACH SET BESIDE THE SOURCE BANK BY (7) (data/b778_refcompare.txt): paper | edition line | the line`s opening words | the map | the row | the line | verdict',
          '  part 3`s [MAP] entries by paper, the lines the keys add or change (data/b778_texts.txt :17-:19): %s ; laid over part 3 of (R387)`s (data/b778_refcompare.txt): %s' % (
              ', '.join('%s %d' % (s_, mapn.get(s_, 0)) for s_ in ('PATHS', 'RESIDUE', 'SURROUND')),
              ' ; '.join('%s %d entries, replaced %s, added %s' % (s_, v_[0], v_[1], v_[2]) for s_, v_ in sorted(C['laid'].items())) or 'NOT READ')]
    L += ['  %-8s :%-4d %-60s | %s | %s | %s | %s' % (r[0], r[1], r[2][:60], r[3], r[4], r[5], r[6]) for r in C['maprows']]
    L += ['### (d) THE THREE FRAME PARAGRAPHS OF [FP], STANDING AS PART 3 OF (R387) GIVES THEM, EACH BANKED WITH ITS PAPER`S GATE BANK AND PRINTED IN NO PAPER']
    L += ['  %s (part 3 of (R387) :%d) for %s: banked at data/b778_gate_%s.txt :%s, its text there %s ; its opening words in no edition at the papers` HEAD and no paper of the gated repository: %s' % (
        f[0], f[2], f[1], f[1], ', :'.join(str(x) for x in f[3]) or 'NOT FOUND', 'FOUND' if f[4] else 'NOT FOUND', 'HOLDS' if not f[5] else ('FOUND IN ' + ', '.join(f[5]))) for f in C['frames']]
    L += ['### (e) THE EIGHT FACT ITEMS OF [O] SERVED, EACH CLOSED BY ONE LINE OF OPEN_TRAILS IN THE BLOCK`S WORDS (data/b778_ledgers.txt and .json): the item`s line | part 3 | its words | the keys it names, each applied | the closing line']
    L += ['  OPEN_TRAILS :%d part 3 :%d | %s | %s %s | %s' % (o[0], o[1], o[2], o[3], 'APPLIED' if o[4] else 'NOT ALL APPLIED',
                                                            ('CLOSED at :' + ', :'.join(str(x) for x in o[5])) if len(o[5]) == 1 else 'THE CLOSING LINE FOUND %d TIMES' % len(o[5])) for o in C['orders']]
    L += ['### (e`) THE FOUR ORDERS [O] CARRIES, ONE LINE EACH, BY part 3 :32, AS b777`S CLOSING CARRIES THEM (in data/b778_ledgers.txt, none in OPEN_TRAILS)']
    L += ['  %s (its entry OPEN_TRAILS :%d): CARRIED, standing as b777`s closing carries it' % x for x in C['carried']]
    L += ['### (f) THE SEVEN FACT ITEMS [F1] TO [F7], EACH ONE LINE OF OPEN_TRAILS AT THE EDITION IT NAMES (the papers` HEAD; data/b778_facts.txt)']
    L += ['  %-5s OPEN_TRAILS :%d %s ; %s' % (f[0], f[1], 'EQUAL TO THE BANK' if f[3] else 'DIFFERS FROM THE BANK', f[2].split(', entered at b778')[0]) for f in C['facts'] if f[0].startswith('[F')]
    L += ['  beyond (9)`s seven, the five items of the author`s words on questions 1 and 2, each one fact item: %s' % (
        ' ; '.join('%s :%d %s' % (f[0], f[1], 'EQUAL' if f[3] else 'DIFFERS') for f in C['facts'] if not f[0].startswith('[F')))]
    L += ['### (g) THE CORRIGENDUM, (ah) TO (am) (data/b778_corrigendum.txt and .json): each line entered, each open to the author`s strike, its read cited by its line in the bank']
    L += ['  %-4s %s, as the source holds it %s ; ENTERED ; its read at data/b778_corrigendum.txt :%s' % x for x in C['corr']]
    L += ['### (h) THE ENTRIES OF [W] (data/b778_author_words.txt, under its head at :2; part 3 :52-:59): %d entries, each with its disposition%s' % (
        c['w'], '' if C['w']['ok'] else ' -- THE ENTRIES NOT AS THE TOOL EXPECTS')]
    for i, t, d_ in C['w']['rows']:
        L += ['  :%d %s' % (i, t), '      %s' % d_]
    L += ['### (i) THE THREE EDITIONS OF (6), IN ITS ORDER (data/b778_safe.txt and .json)']
    for p_ in C['papers']:
        L.append('  %s %s: the gated repository`s commit %s on %s, the remote main read back %s, private %s, as wanted %s, papers inside %s ; %s' % (
            p_[0], p_[1], p_[2], p_[3], p_[4], p_[5], p_[6], p_[7],
            ('question %d, the author`s answer "%s"' % (p_[8], p_[9])) if p_[8] else 'the gate clean by (6)(b), entered on the author`s word of 3 December 16:48, no question put'))
    L += ['']
    # ### (6)(a)'s lines, carried
    L += ['## (6)(a), (10): THE LINES FOR THE MONOGRAPH`S NEXT EDITION, v7.0, AND THE LINES FOR THE AUTHOR`S READ, FROM THE SEAT`S READ BANKS (data/b778_gate_read_<KEY>.txt)']
    for k, t in ORDER6:
        for a, b, x in read_items(k, r'^\s+FOR v7\.0'):
            L.append('  %s :%d-:%d %s' % (k, a, b, x))
    for k, t in ORDER6:
        for a, b, x in read_items(k, r"^\s+FOR THE AUTHOR'S READ"):
            L.append('  %s :%d-:%d %s' % (k, a, b, x))
    L += ['']
    gl = [f[1] for f in C['facts'] if not f[0].startswith('[F')]
    ob = [l for l in ot_head() if l.startswith('A FACT ITEM FOR THE ACT AFTER b777, THE ACT FOR THE SIX DAY 1 COMPANIONS') and 'part 3\'s [F3]' in l]
    b777f3 = [i for i, l in enumerate(ot_head(), 1) if l in ob]
    sub = {'b777F3': ', :'.join(str(i) for i in b777f3) or 'NOT FOUND', 'F2': fl.get('[F2]'), 'F3': fl.get('[F3]'), 'F4': fl.get('[F4]'),
           'F6': fl.get('[F6]'), 'F7': fl.get('[F7]'), 'lean': quoted('the Lean act`s second cut, under its own ruling'),
           'comp': quoted('the act that computes and banks'), 'tools': quoted('the next act that edits tools'), 'dep': quoted('the deposit act'),
           'hand': quoted('the author`s hand (HELD)'), 'g': ('%d-:%d' % (min(gl), max(gl))) if gl else 'NONE'}
    L += ['## (10) CARRIED TO THE ACTS AFTER, ONE LINE EACH']
    L += ['  TO %s: %s' % (a, b % sub) for a, b in CARRIED]
    L += ['### beyond (10), from this act`s own banks']
    L += ['  TO %s: %s' % (a, b % sub) for a, b in CARRIED_OWN]
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b778_steps.json), THE WAITS APART']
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
    L += ['### THE WAITS FOR THE AUTHOR`S WORD: question | header | from | to | hours | how the start is read | the events bank`s figure ; the Surround`s gate clean by (6)(b), no question and no wait']
    for w in W:
        e_ = w['events']
        L.append('  q%d %-10s %s to %s %5s h ; %s ; events: %s' % (w['k'], w['header'], w['start'][11:19], (w['end'] or 'UNANSWERED')[11:19],
                                                                  ('%.2f' % w['hours']) if w['hours'] is not None else '-', w['how'],
                                                                  ('%s to %s, %s h, %s' % (e_[0], e_[1], e_[2], 'AGREES' if (e_[0] == w['start'][11:19] + 'Z' and w['end'] and e_[1] == w['end'][11:19] + 'Z') else 'DIFFERS')) if e_ else 'NONE'))
    secs_ = sum((ts(w['end']) - ts(w['start'])).total_seconds() for w in W if w['end'])
    L += ['  all waits %.2f h (%d s, from the times) ; the figures as printed, each rounded to the hundredth, sum to %.2f h' % (
        secs_ / 3600.0, secs_, sum(w['hours'] or 0 for w in W))]
    used = hours(OPENING, now)
    ed_at = jl('%s_editions.json' % ACT)['at']
    L += ['## THE CEILING ((R388)(3)): %d hours from the opening row %s, ending %s, the waits inside them ; at this page %.2f h, within by %.2f h ; (4)`s three editions written in one run at %s (data/b778_editions.json), hour %.2f, before hour %d (%s) ; nothing dropped by (3)`s default (data/b778_price.txt)' % (
        CEILING_H, OPENING, CEILING_END, used, CEILING_H - used, ed_at[11:19], hours(OPENING, ed_at), BEGIN_BY_H, BEGIN_BY_AT[11:19]), '']
    # ### root
    L += ['## (12) THE ROOT AND THE ROOT`S ANSWER']
    L += ['  (12)`s read of the author`s fetches for the re-cut of The Third Identity Element of Arithmetic (data/b778_recut_read.txt, its foot): %s' % foot('%s_recut_read.txt' % ACT)]
    if root:
        last = [l for l in rd('act_roots.txt').split(NL) if l.strip()][-1].split()
        L += ['  the act root %s, chained from %s (%s) over %d items ; data/act_roots.txt`s last line names %s %s ; at %s' % (
            root['root'], root['previous'][:8], root.get('previous_act'), len(root['items']), last[0], last[1][:8], root.get('at'))]
        jt_ = git(RELAY, 'ls-files', '--error-unmatch', 'data/%s_act_root.json' % ACT)[0] == 0
        rc_ = gout(RELAY, 'log', '-n', '1', '--format=%h', '--', 'data/%s_act_root.txt' % ACT)[:8]
        L += ['  the root committed in data/act_roots.txt and data/%s_act_root.txt at relay %s ; its json data/%s_act_root.json %s, host forms %d, profile paths %d' % (
            ACT, rc_ or 'NONE', ACT, 'TRACKED' if jt_ else 'UNTRACKED', HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))]
    else:
        L += ['  ### NO ACT ROOT BANKED (data/b778_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b778_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s, %d distinct text(s)): %s' % (w['end'] or 'NONE', w['answers'], w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED']
    L += ['']
    # ### N1-N5
    n1 = all(x['verdict'] == 'EQUAL' and not x['returned'] and x['head'] == x['comp'] == x['part2'] and x['src_same'] for x in eds)
    rch = C['mapheads']
    arm1 = all(rch.get(s_, (0, -1, 1))[0] == rch.get(s_, (0, -1, 1))[1] and rch.get(s_, (0, -1, 1))[2] == 0 for s_ in ('PATHS', 'RESIDUE', 'SURROUND')) and all(
        r[6] == 'AGREES' for r in C['maprows']) and len(C['maprows']) > 0
    arm2 = C['bodyw'] == 0
    n2 = arm1 and arm2
    figs = dict(keys=c['keys'], src=c['src'], frame=c['frame'], orders=c['orders'], carried=c['carried'], facts=c['facts'], corrigendum=c['corrigendum'],
                papers=c['papers'])
    n3 = figs == COUNT9 and c['w'] == 8 and c['srcn'] == 6 and c['map'] == sum(v_[0] for v_ in C['laid'].values())
    gate_keys = [g_ for g_ in gates if re.match(r'^b778_gate_(PATHS|SURR|RES)\.txt$', g_)]
    other = [g_ for g_ in gates if g_ not in gate_keys and not g_.startswith('b778_gate_read_')]
    times = []
    for k, _t in ORDER6:
        g_ = '%s_gate_%s.txt' % (ACT, k)
        m_ = re.search(r', FOR (\w+) \(.*?\) at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)', rd(g_).split(NL)[0])
        times.append((m_.group(1), m_.group(2)) if m_ else (None, None))
    in_order = [t_[0] for t_ in times] == [k for k, _t in ORDER6] and all(t_[1] for t_ in times) and sorted(t_[1] for t_ in times) == [t_[1] for t_ in times]
    last_p = C['papers'][-1]
    gated_rm = [r['remote'] for r in rb if r['repo'] == 'Leveled-Foundations-Safe']
    six = last_p[7] == 6 and bool(gated_rm) and (gated_rm[0] or '').startswith(last_p[2])
    n4 = in_order and not other and six
    actb = [r for b_, r in sorted(allrows.items()) if b_ != HOOK_BANK]
    hb = allrows.get(HOOK_BANK)
    bad_act = [r for r in actb if r['host'] or r['profile'] or r['ppath']]
    rb_ok = all(v in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN') for r in rb for _c, v in r['rows'])
    root_clean = root is None or (HM.count(open(root_p, encoding='utf-8').read()) == 0 and path_forms(open(root_p, encoding='utf-8').read()) == 0)
    n5 = sc is not None and rb_ok and not bad_act and root_clean and not face and not scores and not prev
    L += ['## THE NAVIGATOR`S EXPECTATIONS (ferry :67), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- each edition`s composition equal to part 2`s expected digest and its blob at the papers` HEAD the same, its source unchanged ; its arm "or differs from it by a key returned under (4)(d) or (4)(e) alone" VACUOUS, every row of [SRC] FOUND and both declarations found as the keys give them (data/b778_misses.txt (4), (5)), so N1 tested the anchors and the compositions alone' % (
              'HOLDS' if n1 else 'DOES NOT HOLD'),
          '  (N2) %s -- its first arm %s: (7)`s rows %s ; its second arm %s: the kept tool prints %s work(s) named in a body with no reference line (data/b778_refcompare.txt, its foot; data/b778_events.txt (22) names them), each an item at its paper`s gate under (7) and (6)(c) with the seat`s read beside (Paths` carried as its fact item (c)-1 at OPEN_TRAILS :%s ; the Residue`s standing by its carrier at its :310 under the author`s word of 16:48 (2), STANDS by that word, data/b778_gate_read_RES.txt :52-:55)' % (
              'HOLDS' if n2 else 'DOES NOT HOLD AS PRINTED', 'HOLDS' if arm1 else 'DOES NOT HOLD',
              ' ; '.join('%s %d of %d AGREES, DIFFERS %d' % (s_, v_[1], v_[0], v_[2]) for s_, v_ in sorted(rch.items())), 'HOLDS' if arm2 else 'DOES NOT HOLD',
              C['bodyw'], fl.get('PATHS its item (c)-1')),
          '  (N3) %s -- (9)`s figures %s ; the count %s ; with no figure in (9): the [SRC-N] files %d (six on five lines, data/b778_misses.txt (7)), the reference lines of [MAP] %d (part 3`s entries %d, laid over part 3 of (R387)`s to %d), the entries of [W] %d (part 3 :52-:59)' % (
              'HOLDS' if n3 else 'DOES NOT HOLD', ', '.join('%s %d' % kv for kv in sorted(COUNT9.items())), ', '.join('%s %d' % kv for kv in sorted(figs.items())),
              c['srcn'], c['map'], sum(mapn.values()), sum(v_[0] for v_ in C['laid'].values()), c['w']),
          '  (N4) %s -- the gate banks` heads in their order and times: %s ; no other paper put to it (other gate banks: %s) ; after the last entry the gated repository holds %s papers, its remote main %s read back %s' % (
              'HOLDS' if n4 else 'DOES NOT HOLD', ' ; '.join('%s at %s' % (k_ or '?', (t_ or '?')[11:19]) for k_, t_ in times), ', '.join(other) or 'NONE',
              last_p[7], last_p[2], (gated_rm[0] or 'NONE')[:8] if gated_rm else 'NONE'),
          '  (N5) %s -- every commit before this page read back at its remote (%s) ; the act`s banks holding a host form, the profile name or a profile path: %s ; the hook`s own bank (%s, appended by the hook alone and never staged, data/b778_defects.txt (e)): host %s, profile %s, paths %s ; the act`s root json %s ; no face composed (%s) ; no score reader run (%s) ; no pass in an earlier act`s mode run (%s) ; the closing commit and its row read back in the closing message' % (
              'HOLDS TO THIS PAGE' if n5 else 'DOES NOT HOLD', 'ALL' if rb_ok else 'NOT ALL',
              '; '.join('%s (host %d, profile %d, paths %d)' % (r['bank'], r['host'], r['profile'], r['ppath']) for r in bad_act) or 'NONE',
              HOOK_BANK, hb['host'] if hb else '?', hb['profile'] if hb else '?', hb['ppath'] if hb else '?',
              ('host forms %d, profile paths %d' % (HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))) if root else 'NOT YET WRITTEN',
              'no face bank' if not face else ', '.join(os.path.basename(x) for x in face), 'no scores bank' if not scores else ', '.join(os.path.basename(x) for x in scores),
              'no such bank' if not prev else ', '.join(os.path.basename(x) for x in prev)), '']
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b778_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS (data/b778_defects.txt), EACH BY ITS HEAD']
    L += ['  ' + (re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l).group(1) if re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l) else l.strip()[:160]) for l in dfl]
    L += ['## THE EVENTS: (1) to (%s) (data/b778_events.txt) ; the hook`s refusals in its own bank, never staged' % (ev[-1] if ev else '0')]
    v = '### ### **b778 CLOSED AS A RECORD ACT: COMMITS READ BACK %s ; EDITIONS 3, N1 %s ; N2 %s ; LEDGERS %d, EACH A PREFIX %s ; THE COUNT %s (KEYS %d, [SRC] %d, [SRC-N] %d, [MAP] %d, FRAMES %d, [O] %d WITH %d CARRIED, [F] %d, CORRIGENDUM %d, [W] %d, EDITIONS OF (6) %d) ; N4 %s ; N5 %s ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', 'HOLDS' if n1 else 'DOES NOT HOLD', 'HOLDS' if n2 else 'DOES NOT HOLD AS PRINTED', len(leds), 'ALL' if all(l[4] for l in leds) else 'NOT ALL',
        'EQUALS (9)`S' if n3 else 'DIFFERS', c['keys'], c['src'], c['srcn'], c['map'], c['frame'], c['orders'], c['carried'], c['facts'], c['corrigendum'],
        c['w'], c['papers'], 'HOLDS' if n4 else 'DOES NOT HOLD', 'HOLDS' if n5 else 'DOES NOT HOLD',
        root['root'][:8] if root else 'NONE', 'GIVEN' if rootw and rootw[-1]['answer'] else 'NONE', tot_h, tot_w, 'WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN')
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
