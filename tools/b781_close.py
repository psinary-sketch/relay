# -*- coding: utf-8 -*-
"""tools/b781_close.py -- b781, (R391)(2): THE RECORD CLOSE. b780's close tool (tools/b780_close.py, read whole at 16:15Z-16:20Z) set to
(R391): its scans carried with this act's names; its page cut to this act's one computation and one edition; the count of (9) in place of
b780's (10); the carried lines of (10), each quoting what b780's closing carries where (10) names it; written by the Write tool at Component 5
and committed before any run.

(2): "THE CLOSE is b780's, a record close in the words of (R390)(2), with this act's banks in G-ACTROOT-BANKED's list and data/b781_closing.txt
as its one closing page. It builds no Lean, dispatches nothing and deposits nothing. It differs from b780's in one thing: it computes, by the
one tool of (4), and the closing prints that tool's controls and its reading whole."

What this tool changes from b780's: the controls bank and the reading bank of tools/b781_ladder.py printed whole, with the seat's reading by
hand (data/b781_ladder_hand.txt) whole beside them; the 68 runs of (4)(e) each with its disposition from the units file; the two hypotheses
and the sentences of (4)(g) from the facts bank; one edition, which ENTERS the gated repository on the author's word ((6)(e)), so the gated
repository takes one commit of the act and the page reads it back; [O]'s five entries each set beside its needles in v7.1 and v7.0 with the
keys of part 2 that mend it; [W]'s seven entries each with its disposition; no stop on a hold (none at this act).

  python -X utf8 -u tools/b781_close.py scans dry|bank
        the ferry scan (tools/ferry_scan.py's own pass) and the identifier scan (the gate's kinds, tools/b779_gate.py ids_hit; the host's
        folders by tools/standing/hostmask.py; the profile's folder by its long and short names read from the system; a profile path in its
        drive or shell form) over every bank the act writes (data/b781_*, data/act_current.json), each arm with a planted control; by place,
        line and kind alone, never a line's text or a value; `bank` writes data/b781_close_scans.txt and .json. The address scan is its own
        tool's (tools/b781_address_scan.py).
  python -X utf8 -u tools/b781_close.py closing dry|write
        the page; scanned before it is written and refused on any identifier kind, host form, profile name or profile path. `write` writes
        data/b781_closing.txt (mode x); it refuses with no act root.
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
import b781_worklist as K   # noqa: E402
import b779_gate as GT      # noqa: E402   ### ids_hit, the kinds tools/b781_gate.py reads
import b781_keys as KT      # noqa: E402
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b781'
NL = '\n'
PP = K.PP
GATED = K.GATED_DIR
OPENING = '2026-12-05T14:01:53Z'   # ### the opening row, step 1 (data/b781_steps.json row 1, relay 5923910e), the ceiling's start ((R391)(3))
CEILING_H = 10
CEILING_END = '2026-12-06T00:01:53Z'
TOOL_BY, CTL_BY, ED_BY, GATE_BY = '2026-12-05T16:01:53Z', '2026-12-05T17:01:53Z', '2026-12-05T17:01:53Z', '2026-12-05T22:01:53Z'   # ### (3): hours 2, 3, 3, 8
SCANS = 'b781_close_scans'
CLOSING = 'b781_closing.txt'
ROOT_HEADER = 'Next act'
HOOK_BANK = 'data/b781_hook_refusals.txt'      # ### the hook's own bank, appended by the hook alone and never staged (data/b781_defects.txt (d), (e))
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md')
LEDGERS_RELAY = ('data/act_roots.txt', 'data/b675_corrigenda.txt')
EDITION, SOURCE, V61, UNVERSIONED = ('day1/A_Place_to_Stand_v7_1.md', 'day1/A_Place_to_Stand_v7_0.md', 'day1/A_Place_to_Stand_v6_1.md',
                                     'day1/A_Place_to_Stand.md')
GATED_AT = '75ae72564c208a0048f5cf9d451345caa3c0223e'   # ### the gated repository's main by b780's closing (data/b780_safe.json)
ENTER = 'Enter v7.1 (Recommended)'
COUNT9 = dict(controls=3, hypotheses=2, keys=9, o=5, corrigendum=6, f=3, w=7, edition=1)   # ### (R391)(9), ferry :27, the figures it gives
COUNT_WINDOWS = (5, 9, 13, 22, 24, 28, 32, 36, 40, 50)       # ### the registration :32
SIGN_WINDOWS = (100, 150, 200, 300, 500, 700, 900, 1024)      # ### the registration :32-:33; 1024 is (C3)'s window ((4)(c))
RUNS_WANT = len(COUNT_WINDOWS) * 3 * 2 + len(SIGN_WINDOWS)   # ### (4)(e): ten windows, three objects, two N ; eight sign windows at Q0, N = 240
PATH_RX = re.compile(r'(?i:[A-Z]:[\\/]+Users[\\/]+)|(?i:/[a-z]/Users/)')
# ### [O] (part 3 :4-:8): each entry, the keys of part 2 that mend it (data/b781_keys.txt), and its needles with the change each should show
# ### from v7.0 to v7.1: NEW (absent from v7.0, present in v7.1), GONE (present in v7.0, absent from v7.1), SAME (the same count), MORE
O_ENTRIES = {
    1: (('B71-003',), (('`SIDEExplicitFormula.Schema.Family.family_theorem`', 'NEW'), ('`family_theorem` (in `SIDEExplicitFormula.Schema.Family`)', 'GONE'))),
    2: ((), (('Hilbert', 'SAME'),)),
    3: (('B71-007',), (('698d2b68 at SIDE-trivium v0.1.2', 'NEW'), ('5450b53e at SIDE-cosmo v0.3.1', 'NEW'))),
    4: (('B71-002', 'B71-004', 'B71-005', 'B71-006'), (('ENCODES-CONCLUSION', 'MORE'), ('Voice7Witness.hadamard_does_not_enforce_online', 'NEW'))),
    5: (('B71-001',), (('Discriminant \u221223*, \u00a71).', 'NEW'), ('Discriminant \u221223*, \u00a75).', 'GONE'))),
}
# ### [W] (data/b781_author_words.txt :4-:10): needles counted in v7.1 and v7.0, and the disposition
W_ENTRIES = {
    4: ((), 'THIS ACT: v7.1 ENTERED the gated repository in place of v6.1 on the author`s word of (6)(d) ((6)(e), data/b781_safe.txt)'),
    5: (('the programme',), 'BANKED (8): no key of part 2 rests on it and no clause of (R391) edits a paper on it at this act ; its needle counted in v7.1 and v7.0'),
    6: (('Alp\u00f6ge archive', 'Alpoge archive'), 'BANKED (8): the criterion paper`s sentence carried by [J1] to that paper`s next edition ; its needles counted in v7.1 and v7.0'),
    7: ((), 'BANKED (8): cited by [J3] ; the root`s second option of (13), an act of re-cut papers of phases 1.2 to 1.5 for the gated repository'),
    8: (('ENCODES-CONCLUSION', 'Voice7Witness.hadamard_does_not_enforce_online'), 'APPLIED by part 2`s keys B71-002, B71-004, B71-005 and B71-006 ([O4])'),
    9: ((), 'THIS ACT: the registration computed (Component 3) and the monograph as v7.1, no other computing item ; [J2] carries the others'),
    10: ((), 'PRINTED AS MARKED BY THE NAVIGATOR ((8)): the entry whole above ; no paper edited on [W3] beyond the criterion paper`s item, [J1]'),
}
# ### this act's items for the next act that edits tools, each with the bank that holds it
TOOLS_FROM_THIS_ACT = (
    'the carry`s act-name substitution reaching kernel branch names in the worklist`s KERNEL_REFS_LEFT, its refusal reading module names alone (data/b781_defects.txt (k))',
    'tools/standing/hook.py control writing data/<act>_hook_control.txt for the act data/act_current.json names, so a control run before act_current moves rewrites the previous act`s tracked bank (data/b781_defects.txt (f))',
    'tools/standing/commit.py`s phase list holding no phase for a commit of step rows alone (data/b781_events.txt (51))',
    'tools/standing/commit.py composing a subject whose words name a step row the commit does not carry, no check of the words against the staged set (data/b781_defects.txt (p))',
)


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


# ### ------------------------------------------------------------------ THE SCANS (b780's, this act's names)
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
    L = ['%s -- (R391)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b781_close.py scans)' % (ACT, utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s'
         % ACT, '### own pass (_scan_both: the struck clauses of data/STRUCK_CLAUSES.md and the stems read from their owners, each excepted use apart); the',
         '### identifier scan by the gate`s kinds (tools/b779_gate.py ids_hit, as tools/b781_gate.py reads them), the host`s folders by',
         '### tools/standing/hostmask.py`s count, the profile`s folder by its long and short names read from the system, and a profile path in its drive or',
         '### shell form. By place, line and kind alone: no line`s text and no value printed. A ferry hit is a string, not a fault; the reader rules each',
         '### (data/b781_events.txt). The hook`s own bank (%s) is among the banks, counted as any other, and named apart under N5 on the closing page.' % HOOK_BANK, '',
         '## THE CONTROLS FIRST']
    L += ['  %-150s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED') for w, v in ctl]
    L += ['', '## THE BANKS: bank | bytes | lines | struck | stems | excepted | identifier kinds | host forms | profile name | profile paths']
    L += ['  %-56s %9d %6d | %d | %d | %d | %s | %d | %d | %d' % (r['bank'], r['bytes'], r['lines'], r['struck'], r['stems'], r['excepted'],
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
    # ### every commit of the act in the relay and the papers: git rev-list from the act's start (the relay's 91327723, the papers' 4f20461b)
    # ### to HEAD; the gated repository's commits after b780's 75ae7256, each read at its remote's main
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
    after = gout(GATED, 'rev-list', '--reverse', '%s..HEAD' % GATED_AT).split()
    grows = []
    for c in after:
        rc = subprocess.run(['git', '-C', GATED, 'merge-base', '--is-ancestor', c, grm], capture_output=True).returncode if grm else 1
        grows.append((c, 'AT THE REMOTE MAIN' if c == grm else ('AN ANCESTOR OF THE REMOTE MAIN' if rc == 0 else 'NOT AT THE REMOTE')))
    gated = dict(remote=grm, how=ghow, head=gout(GATED, 'rev-parse', 'HEAD'), branch=gout(GATED, 'rev-parse', '--abbrev-ref', 'HEAD'),
                 clean=gout(GATED, 'status', '--porcelain') == '', after=after, rows=grows)
    return out, gated


def edition():
    e = jl('%s_editions.json' % ACT)
    p = e['papers'][0]
    rc, b, _e = git(PP, 'show', 'HEAD:%s' % EDITION)
    first = gout(PP, 'log', '--reverse', '--format=%H', '%s..HEAD' % K.PRE_PP, '--', EDITION).split()
    at_first = git(PP, 'show', '%s:%s' % (first[0], EDITION))[1] if first else b''
    same = {}
    for f in (SOURCE, V61, UNVERSIONED):
        a0, a1 = git(PP, 'show', '%s:%s' % (K.PRE_PP, f))[1], git(PP, 'show', 'HEAD:%s' % f)[1]
        same[f] = bool(a0) and a0 == a1
    return dict(keys=p['keys'], part2=p['want_sha'], comp=p['comp_sha'], bytes=p['comp_bytes'], lines=p['comp_lines'], verdict=p['verdict'],
                returned=[str(x) for x in (p.get('returned') or []) + (p.get('returned_d') or []) + (p.get('returned_b') or [])],
                head=sha(b) if rc == 0 else None, commits=first, unaltered=bool(first) and b == at_first and len(first) == 1,
                same=same, rows=p['rows'], at=e['at'], ids=(p.get('ids_src'), p.get('ids_comp'), p.get('ids_risen')),
                screens=(p.get('screens_src'), p.get('screens_comp')))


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


# ### ------------------------------------------------------------------ THE TRANSCRIPT'S QUESTIONS AND ANSWERS (b780's)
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
            if not t_ or o.get('type') not in ('assistant', 'user'):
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
    return out


def puts():
    out = []
    for p in sorted(glob.glob(os.path.join(D, '%s_put_*.json' % ACT)), key=lambda x: int(re.search(r'_put_(\d+)\.json$', x).group(1))):
        out.append((int(re.search(r'_put_(\d+)\.json$', p).group(1)), json.load(io.open(p, encoding='utf-8'))))
    return out


def push_captures():
    t = rd('%s_relay_push-b781-preroot_push_out.txt' % ACT)
    return re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', t)


def events_waits():
    # ### the events bank's figure for each question it times: "... (data/b781_put_N.json) ... THE WAIT: from the push of HH:MM:SSZ to HH:MM:SSZ,
    # ### M min S s" (events (53)) and the root's in the same form
    out = {}
    for l in rd('%s_events.txt' % ACT).split(NL):
        m = re.search(r'data/%s_put_(\d+)\.json\).*?THE WAIT: from the push of (\d\d:\d\d:\d\dZ) to (\d\d:\d\d:\d\dZ), (\d+) min (\d+) s' % ACT, l)
        if m:
            out[int(m.group(1))] = (m.group(2), m.group(3), int(m.group(4)) * 60 + int(m.group(5)))
    return out


def waits():
    A = asks()
    caps = push_captures()
    evs = events_waits()
    out = []
    for k, j in puts():
        q = j['questions'][0]
        hits = [a for a in A if a['question'].strip()[:120] == (q.get('question') or '').strip()[:120]]
        h = hits[-1] if hits else None
        ask, end = (h['ask'], h['end']) if h else (None, None)
        prior = [c for c in caps if ask and ts(c) <= ts(ask)]
        push = prior[-1] if prior else None
        start = push or ask or j['at']
        ans = list(h['answers'].values())[0] if h and h['answers'] else None
        out.append(dict(k=k, header=q['header'], put=j['at'], ask=ask, push=push, start=start, end=end,
                        from_push=secs(push, end) if (push and end) else None, from_q=secs(ask, end) if (ask and end) else None,
                        hours=round(hours(start, end), 2) if end else None, answer=ans, asked=len(hits), events=evs.get(k)))
    return out


# ### ------------------------------------------------------------------ THE COUNT OF (9)
def ot_head():
    return git(PP, 'show', 'HEAD:OPEN_TRAILS.md')[1].decode('utf-8').split(NL)


def fi_head():
    return git(PP, 'show', 'HEAD:FINDINGS.md')[1].decode('utf-8').split(NL)


def units():
    U, allu = {}, []
    for l in io.open(os.path.join(D, '%s_ladder_units.jsonl' % ACT), encoding='utf-8'):
        if l.strip():
            u = json.loads(l)
            allu.append(u)
            U[tuple(u['key'])] = u
    return U, allu


def best(U, obj, l2, N):
    ks = [k for k in U if k[0] == 'run' and k[1] == obj and k[2] == l2 and k[3] == N and U[k].get('rev', 1) == 2]
    return U[max(ks, key=lambda k: k[4])] if ks else None, sorted(k[4] for k in ks)


def sec_words(u):
    return ' ; '.join('%s count %s, negative %s, undecided %s' % (s, u['sectors'][s]['count'], u['sectors'][s]['neg'], u['sectors'][s]['und'])
                      for s in ('even', 'odd'))


def control_sections():
    """the controls bank's sections (C1) to (C3): each its lines and its verdict line"""
    L = rd('%s_ladder_controls.txt' % ACT).split(NL)
    out = {}
    for c in ('C1', 'C2', 'C3'):
        i0 = [i for i, l in enumerate(L) if l.startswith('## (%s)' % c)]
        if not i0:
            out[c] = (None, 'NOT FOUND')
            continue
        j = i0[0] + 1
        while j < len(L) and not L[j].startswith('## '):
            j += 1
        sec = L[i0[0]:j]
        vl = [l.strip() for l in sec if l.strip().startswith('(%s) ' % c)]
        out[c] = (i0[0] + 1, vl[-1] if vl else 'NO VERDICT LINE')
    return out


def count9(E):
    U, allu = units()
    # ### (a) the three controls, each read at rev 2 before any figure of Q0 or zeta_K at rev 2; and at rev 1 before rev 1's
    cs = control_sections()
    order = []
    for rev in (1, 2):
        ctl_at = {c: [u['at'] for u in allu if u['key'] == ['control', c] and u.get('rev', 1) == rev and u.get('ok')] for c in ('C1', 'C2')}
        first_q = sorted(u['at'] for u in allu if u['key'][0] == 'run' and u['key'][1] in ('q0', 'zetak') and u.get('rev', 1) == rev)
        okr = all(ctl_at[c] for c in ctl_at) and bool(first_q) and all(min(ctl_at[c]) < first_q[0] for c in ctl_at)
        order.append((rev, okr, {c: (min(v) if v else None) for c, v in ctl_at.items()}, first_q[0] if first_q else None))
    controls = [(c, cs[c][0], cs[c][1]) for c in ('C1', 'C2', 'C3')]
    # ### (b) the runs of (4)(e), each run or NOT RUN
    runs = []
    for N in (240, 480):
        for obj in ('q0', 'zetak', 'zeta'):
            for l2 in COUNT_WINDOWS:
                u, precs = best(U, obj, l2, N)
                runs.append(('%s lambda^2 %d N %d' % (obj, l2, N), ('RUN at prec %s%s: %s' % (precs[-1], (' (precisions %s)' % ', '.join(str(p) for p in precs)) if len(precs) > 1 else '',
                                                                                        sec_words(u))) if u else 'NOT RUN'))
    for l2 in SIGN_WINDOWS:
        u, precs = best(U, 'q0', l2, 240)
        runs.append(('q0 lambda^2 %d N 240 (sign)%s' % (l2, ', (C3)`s window' if l2 == 1024 else ''), ('RUN at prec %s: %s' % (precs[-1], sec_words(u))) if u else 'NOT RUN'))
    # ### (c) the two hypotheses and (d) the sentences of (4)(g): the facts bank and the reading bank
    fj = jl('%s_facts.json' % ACT)
    ot, fi = ot_head(), fi_head()
    rl = [l for l in rd('%s_ladder_reading.txt' % ACT).split(NL) if l.startswith('  H-LADDER, by the tool') or l.startswith('  H-ONSET-FULL, by the tool')]
    ho = fj['reading']['hand'][1]
    hyp = [('H-LADDER', '%s at N = 240, %s at N = 480' % (fj['reading']['h_ladder'], fj['reading']['h_ladder_480']), fj['reading']['hand'][0]),
           ('H-ONSET-FULL', '%s%s (at N = 240 %s ; at N = 480 %s)' % (fj['reading']['h_onset'], (' from lambda^2 = %s' % fj['reading']['window']) if fj['reading']['window'] else '',
                                                                       fj['reading']['at_240'], fj['reading']['at_480']),
            ('HELD from lambda^2 = %s' % ho) if ho.isdigit() else ho)]
    sents = [(f['key'], 'OPEN_TRAILS', int(f['line']), ot[int(f['line']) - 1] == f['text'], f['text']) for f in fj['fact_items'] if f['key'].startswith('(4)(g)')]
    sents += [(f['key'], 'FINDINGS', int(f['line']), fi[int(f['line']) - 1] == f['text'], f['text']) for f in fj['findings']]
    facts = [(f['key'], int(f['line']), f['text'], ot[int(f['line']) - 1] == f['text']) for f in fj['fact_items'] if re.match(r'^\[J\d\]$', f['key'])]
    # ### (e) the nine keys
    keys = [(r['id'], r['kind'], r['verdict'] + ((' at :%s' % r['line']) if r.get('line') not in (None, '', '-') else '')) for r in E['rows']]
    # ### (f) the five entries of [O]
    new = git(PP, 'show', 'HEAD:%s' % EDITION)[1].decode('utf-8')
    old = git(PP, 'show', 'HEAD:%s' % SOURCE)[1].decode('utf-8')
    p3 = rd('%s_texts.txt' % ACT).split(NL)
    gr = rd('%s_gate_read_APTS.txt' % ACT).split(NL)
    ans = dict((int(m.group(1)), (i + 1, l.strip())) for i, l in enumerate(gr) for m in [re.match(r'^  ITEM (\d), ', l)] if m)
    o_rows = []
    for n, (ks, nd) in O_ENTRIES.items():
        line = [(i + 1, l) for i, l in enumerate(p3) if l.startswith('[O%d] ' % n)]
        fd, ok_all = [], True
        for needle, want in nd:
            a, b = new.count(needle), old.count(needle)
            ok = {'NEW': a >= 1 and b == 0, 'GONE': a == 0 and b >= 1, 'SAME': a == b, 'MORE': a > b}[want]
            ok_all &= ok
            fd.append('"%s" v7.1 %d, v7.0 %d, %s %s' % (needle, a, b, want, 'AS WANTED' if ok else 'NOT AS WANTED'))
        kv = [r for r in E['rows'] if r['id'] in ks]
        o_rows.append(('[O%d]' % n, line[0][0] if line else None, ', '.join('%s %s' % (r['id'], r['verdict']) for r in kv) or 'NO KEY ([O%d] names no change)' % n,
                       fd, ok_all and all(r['verdict'] == 'APPLIED' for r in kv), ans.get(n)))
    # ### (g) the six corrigendum lines
    corr = [(m.group(1), i, l.strip()) for i, l in enumerate(rd('%s_corrigendum.txt' % ACT).split(NL), 1) for m in [re.match(r'^  \(([a-z]{2})\) ', l)] if m]
    p3c = dict((m.group(1), l) for l in p3 for m in [re.match(r'^\(([a-z]{2})\) ', l)] if m)
    # ### the bank's line is part 3's line, then " -- READ: " and the seat's read (data/b781_corrigendum.txt :19): part 3's line compared with the part before
    corr = [(a_, i_, t_, p3c.get(a_) == t_.split(' -- READ: ')[0] and ' -- READ: ' in t_) for a_, i_, t_ in corr]
    # ### (h) the seven entries of [W]
    aw = rd('%s_author_words.txt' % ACT).split(NL)
    w = []
    for i, l in enumerate(aw, 1):
        if not (l.startswith('[W') and 4 <= i <= 10):
            continue
        nd, disp = W_ENTRIES.get(i, ((), 'NOT SET BY THIS TOOL'))
        found = ['"%s" v7.1 %d, v7.0 %d' % (n, new.count(n), old.count(n)) for n in nd]
        w.append((i, l.strip(), disp, found))
    items = [(i + 1, ' '.join(x.strip() for x in gr[i:i + 2])) for i, l in enumerate(gr) if re.match(r'^  ITEM \d \(a\): ', l)]
    carry_pp = [(i + 1, l.strip()) for i, l in enumerate(gr) if l.startswith('  The closing carries, as b780`s did') or l.startswith("  The closing carries, as b780's did")]
    return dict(controls=controls, order=order, runs=runs, hyp=hyp, rl=rl, sents=sents, facts=facts, keys=keys, o=o_rows, corr=corr, w=w,
                items=items, carry_pp=carry_pp, fj=fj, lc=jl('%s_ledgers.json' % ACT))


def b780_lines(to):
    return [(i, l[len('  TO %s: ' % to):]) for i, l in enumerate(rd('b780_closing.txt').split(NL), 1) if l.startswith('  TO %s: ' % to)]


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


def sc_sha(sc, p):
    for r in sc['rows']:
        if r['bank'] == p:
            return r.get('sha256')
    return None


def whole(name):
    p = os.path.join(D, name)
    return ['    ' + l for l in rd(name).rstrip(NL).split(NL)] if os.path.isfile(p) else ['    ### %s ABSENT' % name]


# ### ------------------------------------------------------------------ THE PAGE
def closing(mode):
    t0 = time.time()
    root_p = os.path.join(D, '%s_act_root.json' % ACT)
    root = json.load(io.open(root_p, encoding='utf-8')) if os.path.isfile(root_p) else None
    rb, gated = read_backs()
    E = edition()
    leds = ledgers()
    chg = pp_changes()
    W = waits()
    C = count9(E)
    steps = jl('%s_steps.json' % ACT)['rows']
    sc = jl(SCANS + '.json') if os.path.isfile(os.path.join(D, SCANS + '.json')) else None
    struck, _un = FS.parse_record()
    stl = FS.stems()
    after = [p for p in banks(exclude=(CLOSING, SCANS + '.txt', SCANS + '.json'))
             if sc is None or p not in set(r['bank'] for r in sc['rows'])
             or sha(open(os.path.join(RELAY, *p.split('/')), 'rb').read()) != sc_sha(sc, p)]
    arows, ahits = run_scans(after, struck, stl)
    addr = foot('%s_address_scan.txt' % ACT)
    percommit = counts_of('%s_address_scan_commits.txt' % ACT, r'\*\*PREVIOUS ADDRESS: (\d+) ; THE AUTHOR`S NAME: (\d+) ; PREVIOUS NAME: (\d+) ; THE ORCID: (\d+) ;')
    ev = counts_of('%s_events.txt' % ACT, r'^    \((\d+)\) ')
    dfl = [l for l in rd('%s_defects.txt' % ACT).split(NL) if re.match(r"^    \(([a-z]'?)\) ", l)]
    df = [re.match(r"^    \(([a-z]'?)\) ", l).group(1) for l in dfl]
    tev, tdf = tags('%s_events.txt' % ACT), tags('%s_defects.txt' % ACT)
    misses = [l for l in rd('%s_misses.txt' % ACT).split(NL) if re.match(r'^  \(\d+\) ', l)]
    hk = {}
    hraw = open(os.path.join(RELAY, *HOOK_BANK.split('/')), encoding='utf-8', errors='replace').read().split(NL)
    for l in hraw:
        c_ = l.split(' | ')
        if len(c_) > 2 and re.match(r'^\d{4}-\d\d-\d\dT', c_[0]):
            hk[c_[1].strip()] = hk.get(c_[1].strip(), 0) + 1
    hk_rows = len([l for l in hraw if l.strip()])
    now = utc()
    gates = sorted(os.path.basename(p) for p in glob.glob(os.path.join(D, '%s_gate_*.txt' % ACT)))
    face = glob.glob(os.path.join(D, '%s_registration_*' % ACT)) + glob.glob(os.path.join(D, '%s_face*' % ACT))
    scores = glob.glob(os.path.join(D, '%s_scores*' % ACT))
    prev = glob.glob(os.path.join(D, '%s_prev*' % ACT)) + glob.glob(os.path.join(D, '%s_*prevmode*' % ACT))
    refc = glob.glob(os.path.join(D, '%s_refcompare*' % ACT))
    safe = jl('%s_safe.json' % ACT)
    sa = safe['entries']['APTS']
    rootq = [(k, j) for k, j in puts() if j['questions'][0]['header'] == ROOT_HEADER]
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    entw = [w for w in W if w['header'] != ROOT_HEADER]
    fl = dict((f[0], f[1]) for f in C['facts'])
    L = ['%s -- THE CLOSING RECORD, UNDER (R391): THE REGISTRATION OF THE WEIL FORM OF THE EPSTEIN CONTROL ON A WINDOW COMPUTED, AND THE MONOGRAPH AS v7.1, A RECORD CLOSE (%s; tools/b781_close.py closing)' % (ACT, now), '']
    L += ['### (R391)(2): b780`s close, a record close; it differs in one thing, that it computes by the one tool of (4), and this page prints that tool`s',
          '### controls and its reading whole. The commits read back at each remote; the edition`s digest beside part 2`s; each ledger`s old bytes a prefix of its',
          '### new; the address, ferry and identifier scans over every commit and bank; the count of (9) with each item`s disposition; the hours by step with the',
          '### waits apart; the root`s answer. No face composed, no pass in an earlier act`s mode run, no score reader run; the pre-push suite runs at the deposit act.',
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
    gnat = [c for c, v in gated['rows'] if v not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    L += ['  Leveled-Foundations-Safe (private): the remote main %s (%s), the clone`s HEAD %s on %s, clean %s ; commits after b780`s %s: %d, read back at the remote %d, not at the remote %s ; the entry`s commit %s at %s, read back %s (data/b781_safe.json)' % (
        (gated['remote'] or 'NONE')[:8], gated['how'], gated['head'][:8], gated['branch'], gated['clean'], GATED_AT[:8], len(gated['after']),
        len(gated['after']) - len(gnat), ', '.join(c[:8] for c in gnat) or 'NONE', sa['commit']['sha'][:8], sa['commit']['at'], sa['readback']['at'])]
    L += ['      %s %s' % (c[:8], v) for c, v in gated['rows']]
    L += ['  the commits after this page (the closing commit and its step row) are pushed after it and read back in the closing message', '']
    # ### the computation, (4): the controls and the reading whole
    L += ['## (2), (4)(c), N3: THE CONTROLS OF THE REGISTRATION, THE TOOL`S BANK WHOLE (data/b781_ladder_controls.txt)']
    L += whole('%s_ladder_controls.txt' % ACT)
    L += ['  THE ORDER, from the units file (data/b781_ladder_units.jsonl): at each revision of the tool, (C1) and (C2) AS WANTED before its first unit of Q0 or zeta_K']
    L += ['    rev %d: (C1) at %s ; (C2) at %s ; the first unit of Q0 or zeta_K at %s ; %s' % (rev, a['C1'], a['C2'], fq, 'AS WANTED' if okr else 'NOT AS WANTED')
          for rev, okr, a, fq in C['order']]
    L += ['', '## (2), (4)(f): THE READING BY THE TOOL, ITS BANK WHOLE (data/b781_ladder_reading.txt)']
    L += whole('%s_ladder_reading.txt' % ACT)
    L += ['', '## (4)(f): THE SEAT`S READING BY HAND FROM THE BANK (data/b781_ladder_hand.txt), WHOLE']
    L += whole('%s_ladder_hand.txt' % ACT)
    L += ['', '## (4)(h): THE RUNS` BANK (data/b781_ladder.txt), ITS FOOT AND ITS LINES COUNTED: %d lines ; its rows by object and window under (9)(b) below' % (
        rd('%s_ladder.txt' % ACT).count(NL)), '']
    # ### the edition
    L += ['## (2), (5), N1: THE EDITION, ITS COMPOSITION`S DIGEST BESIDE PART 2`S, AND ITS BLOB AT THE PAPERS` HEAD',
          '  %s: keys %d ; part 2 %s ; composed %s ; %s ; returned under (5)(b) %s ; at HEAD %s %s ; %s bytes, %s lines ; written at %s by one commit (%s), the blob at HEAD the same bytes as at that commit %s ; %s' % (
              EDITION, E['keys'], E['part2'][:16], E['comp'][:16], E['verdict'], ', '.join(E['returned']) or 'NONE', (E['head'] or 'ABSENT')[:16],
              'EQUAL' if E['head'] == E['comp'] == E['part2'] else 'DIFFERS', format(E['bytes'], ','), E['lines'], E['at'], ', '.join(c[:8] for c in E['commits']) or 'NONE',
              E['unaltered'], ' ; '.join('%s at HEAD the bytes of the act`s start %s' % (f, v) for f, v in E['same'].items())),
          '  the controls of the keys tool: identifiers in the source %s, in the edition %s, risen %s ; the card`s screens flagging %s lines in the source and %s in the edition' % (
              E['ids'][0], E['ids'][1], E['ids'][2], E['screens'][0], E['screens'][1]),
          '  (5)(a)-(c), the keys tool`s verdicts (data/b781_editions.txt, its feet): %s' % ' '.join(l for l in rd('%s_editions.txt' % ACT).split(NL) if l.startswith('### ###')),
          '  (5)(f), the REGISTRY block (data/b781_ledgers.txt): row %s at REGISTRY :%s naming %s the copy of record (%s)' % (
              C['lc']['registry']['id'], C['lc']['registry']['row'], C['lc']['registry']['copy_of_record'], C['lc']['registry']['version']),
          '  (5)(f), the ERRATA line: the grade word at the edition`s :%s (definition) and its rows :%s, the row taken at :%s, the pointer at :%s' % (
              C['lc']['errata']['definition'], ', :'.join(str(x) for x in C['lc']['errata']['rows_v71']), C['lc']['errata']['row_taken'], C['lc']['errata']['pointer']),
          '  (5)(f), the ledgers tool`s foot: %s' % (C['lc'].get('verdict') or 'NONE'),
          '  (6)(a), the builder in its check mode (data/b781_builder_check.txt, its foot): %s' % foot('%s_builder_check.txt' % ACT),
          '  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join(' '.join(x) for x in chg)), '']
    # ### ledgers
    L += ['## (2): THE LEDGERS, EACH ONE`S OLD BYTES A PREFIX OF ITS NEW (the papers` from %s to HEAD, the relay`s from %s to the working file)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-26s %10d to %10d bytes ; a prefix %s ; lines added %d' % l for l in leds]
    L += ['']
    # ### scans
    L += ['## (2): THE SCANS',
          '  the address scan over the act`s commits and banks (data/b781_address_scan.txt, its foot): %s' % addr,
          '  the per-commit scans (data/b781_address_scan_commits.txt): %d rows, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the gated repository: one commit of the act, the entry of (6)(e) (data/b781_safe.txt, its foot): %s' % foot('%s_safe.txt' % ACT),
          '  the ferry and identifier scans over every bank (data/b781_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
          '  the same scans over the %d banks written or changed since that bank: ferry hits %d ; identifier kinds %d banks ; host forms %d ; profile name %d ; profile paths %d%s' % (
              len(arows), len(ahits), sum(1 for r in arows if r['kinds']), sum(r['host'] for r in arows), sum(r['profile'] for r in arows),
              sum(r['ppath'] for r in arows), (' -- ' + '; '.join('%s :%d col %d %s' % h for h in ahits)) if ahits else '')]
    allrows = dict((r['bank'], r) for r in (sc['rows'] if sc else []))
    allrows.update(dict((r['bank'], r) for r in arows))
    fb = [r for b_, r in sorted(allrows.items()) if flagged(r)]
    L += ['  the banks holding an identifier kind, a host form, the profile name or a profile path, by bank, no form printed: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in fb) if fb else 'NONE'), '']
    # ### the count of (9)
    c = dict(controls=len(C['controls']), hypotheses=len(C['hyp']), keys=len(C['keys']), o=len(C['o']), corrigendum=len(C['corr']), f=len(C['facts']),
             w=len(C['w']), edition=1)
    nruns = len(C['runs'])
    notrun = [r for r in C['runs'] if r[1] == 'NOT RUN']
    nsent = len(C['sents'])
    L += ['## (9) THE COUNT, ONE DISPOSITION EACH, NONE SILENT: controls %d ; runs %d (run %d, NOT RUN %d) ; hypotheses %d ; sentences of (4)(g) entered %d ; keys %d ; entries of [O] %d ; corrigendum lines %d ; fact items of [F] %d ; entries of [W] %d ; editions %d' % (
        c['controls'], nruns, nruns - len(notrun), len(notrun), c['hypotheses'], nsent, c['keys'], c['o'], c['corrigendum'], c['f'], c['w'], c['edition'])]
    L += ['### (a) THE THREE CONTROLS OF (4)(c) (data/b781_ladder_controls.txt, printed whole above): control | its section`s line | its verdict line']
    L += ['  (%s) :%s %s' % (c_, ln if ln else '-', v_) for c_, ln, v_ in C['controls']]
    L += ['### (b) THE RUNS OF (4)(e), %d BY ITS LIST (ten count windows at Q0, zeta_K and zeta at N = 240 and N = 480 ; eight sign windows at Q0 at N = 240), each from its unit at rev 2 at the highest precision run: run | disposition' % RUNS_WANT]
    L += ['  %-34s %s' % r for r in C['runs']]
    L += ['### (c) THE TWO HYPOTHESES, EACH WITH ITS READING: the tool`s (data/b781_ladder_reading.txt) and the seat`s by hand (data/b781_ladder_hand.txt ; data/b781_facts.json)']
    L += ['  %-13s by the tool %s ; by the seat`s hand %s' % h for h in C['hyp']]
    L += ['  the reading`s lines: %s' % ' || '.join(l.strip() for l in C['rl'])]
    L += ['### (d) THE SENTENCES OF (4)(g) ENTERED (data/b781_facts.txt): the item | the ledger and line | equal to the bank at the papers` HEAD | the line']
    L += ['  %-22s %s :%d %s ; %s' % (k_, f_, n_, 'ENTERED, EQUAL TO THE BANK' if e_ else 'DIFFERS FROM THE BANK', t_[:300] + (' ...' if len(t_) > 300 else '')) for k_, f_, n_, e_, t_ in C['sents']]
    L += ['### (e) THE NINE KEYS OF PART 2 (data/b781_editions.json) -- key | kind | disposition (at the line of the edition it applies at)']
    L += ['  %-8s %-13s %s' % k for k in C['keys']]
    L += ['### (f) THE FIVE ENTRIES OF [O] (part 3 :4-:8), EACH SET BESIDE ITS KEYS AND ITS NEEDLES IN v7.1 AND v7.0, WITH THE GATE READ`S ANSWER (data/b781_gate_read_APTS.txt)']
    for k_, ln, kv, fd, ok, an in C['o']:
        L += ['  %s part 3 :%s | %s | %s' % (k_, ln, kv, 'BORNE OUT IN v7.1' if ok else 'NOT BORNE OUT BY ITS NEEDLES'),
              '      %s' % ' ; '.join(fd), '      the gate read :%s %s' % an if an else '      the gate read: NO ANSWER LINE FOUND']
    L += ['### (g) THE SIX CORRIGENDUM LINES (bi) TO (bn) (data/b781_corrigendum.txt): each ENTERED and each open to the author`s strike']
    L += ['  (%s) %s at data/b781_corrigendum.txt :%d, %s -- %s' % (a_, 'ENTERED', i_, 'ITS TEXT BEFORE " -- READ:" EQUAL TO PART 3 BYTE FOR BYTE' if e_ else 'DIFFERS FROM PART 3',
                                                                 t_.split(' -- READ: ')[0][5:200] + (' ...' if len(t_.split(' -- READ: ')[0]) > 200 else ''))
          for a_, i_, t_, e_ in C['corr']]
    L += ['### (h) THE THREE FACT ITEMS [J1] TO [J3] OF [F], EACH ONE LINE OF OPEN_TRAILS AT THE EDITION OR ACT IT NAMES (data/b781_facts.txt)']
    L += ['  %-5s OPEN_TRAILS :%d %s ; %s' % (f[0], f[1], 'ENTERED, EQUAL TO THE BANK' if f[3] else 'DIFFERS FROM THE BANK', f[2][:220]) for f in C['facts']]
    L += ['### (i) THE SEVEN ENTRIES OF [W] (data/b781_author_words.txt :4-:10, banked at 14:16:55Z): the entry | its disposition | its needles in v7.1 and v7.0']
    for i_, t_, d_, f_ in C['w']:
        L += ['  :%d %s' % (i_, t_ if i_ == 10 else (t_[:240] + (' ...' if len(t_) > 240 else ''))), '      %s%s' % (d_, (' ; ' + ' ; '.join(f_)) if f_ else '')]
    ew = entw[-1] if entw else None
    rm_ = sa['stage'].get('removed') or {}
    pin_ = sa['readback'].get('papers_inside') or []
    L += ['### (j) THE ONE EDITION OF (6): A Place to Stand v7.1 -- ENTERED the gated repository on the author`s word "%s" (answered %s), in place of v6.1 (%s, %s bytes, sha256 %s, removed) ; the commit %s ; the remote`s main read back %s, equal %s, %d papers inside, private %s' % (
        (ew['answer'] if ew else 'NOT FOUND'), (ew['end'] if ew else 'NOT FOUND'), rm_.get('name', '?'), format(int(rm_.get('bytes', 0)), ','),
        (rm_.get('sha256') or '?')[:16], sa['commit']['sha'][:8], (sa['readback'].get('remote_main') or '?')[:8], sa['readback'].get('equal'),
        len(pin_), sa['readback'].get('private'))]
    L += ['  the question of (6)(d) (data/b781_put_1.json), the builder having refused no row before it was put (data/b781_builder_check.txt)', '']
    # ### (6)(e): the items carried
    L += ['## (6)(e): EACH ITEM PRINTED AT THE GATE, CARRIED TO THE MONOGRAPH`S NEXT EDITION BY THIS LINE (data/b781_gate_read_APTS.txt)']
    L += ['  :%d %s' % x for x in C['items']] or ['  NONE']
    L += ['  the fact item at OPEN_TRAILS :20545, read again against v7.1 (data/b781_trail_20545.txt, its foot): %s' % foot('%s_trail_20545.txt' % ACT)]
    L += ['## (6)(c): THE LINES OF THE SWEEP LISTED FOR THE PAPERS` NEXT EDITIONS, NONE HOLDING THE EDITION BACK']
    L += ['  :%d %s' % x for x in C['carry_pp']] or ['  NONE']
    L += ['## (7): tools/refcompare.py NOT RUN and no bank of it written (%s) ; [H11] stands (OPEN_TRAILS :20581)' % ('none found' if not refc else ', '.join(os.path.basename(x) for x in refc)), '']
    # ### (10): carried
    L += ['## (10) CARRIED TO THE ACTS AFTER, ONE LINE EACH']
    L.append('  TO the next act that computes: [J2] (OPEN_TRAILS :%s)' % fl.get('[J2]'))
    L.append('  TO the next act that computes: the runs of (4) printed NOT RUN: %s' % ('; '.join(r[0] for r in notrun) if notrun else 'NONE, every run of (4)(e) run'))
    for i_, t_ in b780_lines('the Lean act`s second cut'):
        L.append('  TO the Lean act`s second cut: what b780`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    for i_, t_ in b780_lines('each paper at its next edition'):
        L.append('  TO each paper at its next edition: what b780`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    L.append('  TO each paper at its next edition: [J1] (OPEN_TRAILS :%s), for the next edition of day1/ONE_PAGE_PROOF_v3_1.md' % fl.get('[J1]'))
    for k_, f_, n_, _e, _t in C['sents']:
        if f_ == 'OPEN_TRAILS':
            m = re.match(r'^A FACT ITEM FOR (.*?), entered at b781', _t)
            L.append('  TO each paper at its next edition: the fact item of %s (OPEN_TRAILS :%d), for %s' % (k_, n_, m.group(1) if m else 'THE PAPER NOT READ FROM THE LINE'))
    L.append('  TO the monograph`s next edition, by (6)(e): the item printed at its gate, v7.1 :2029, listed above ; and the fact item at OPEN_TRAILS :20545, standing, read otherwise in part (data/b781_trail_20545.txt)')
    for i_, t_ in b780_lines('the next act that edits tools') + b780_lines('the next act that edits tools, from this act'):
        L.append('  TO the next act that edits tools: what b780`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    for t_ in TOOLS_FROM_THIS_ACT:
        L.append('  TO the next act that edits tools, from this act: %s' % t_)
    for i_, t_ in b780_lines('the navigator`s seat'):
        L.append('  TO the navigator`s seat: what b780`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    L.append('  TO the navigator`s seat: [J3] (OPEN_TRAILS :%s)' % fl.get('[J3]'))
    for i_, t_ in b780_lines('the deposit act'):
        L.append('  TO the deposit act: what b780`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    for i_, t_ in b780_lines('the author`s hand'):
        L.append('  TO the author`s hand: what b780`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b781_steps.json), THE WAITS APART']
    L += ['### row | repository | commit | at | phase | hours since the row before | of which a wait (each wait from the relay`s push capture before its question to the answer)']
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
    L += ['### THE WAITS FOR THE AUTHOR`S WORD: question | header | the push`s capture | asked | answered | from the push | from the question | the events bank`s figure']
    for w in W:
        e_ = w['events']
        prec = (tsf(w['end']) - tsf(w['push'])).total_seconds() if (w['push'] and w['end']) else None
        agree = ('%s to %s, %s, %s' % (e_[0], e_[1], ms(e_[2]), 'AGREES' if e_[2] == w['from_push'] else (
            'AGREES WITHIN THE SECOND, THE BANK CUTTING THE ANSWER`S FRACTION WHERE THIS PAGE ROUNDS' if prec is not None and abs(e_[2] - prec) < 1.0 else 'DIFFERS'))) if e_ else 'NO FIGURE IN THE BANK'
        L.append('  q%d %-9s %s %s %s %-14s %-14s ; events: %s' % (w['k'], w['header'], (w['push'] or 'none before it')[11:19] if w['push'] else 'none before it',
                                                                (w['ask'] or '?')[11:19], (w['end'] or 'UNANSWERED')[11:19], ms(w['from_push']), ms(w['from_q']), agree))
    secs_ = sum((tsf(w['end']) - tsf(w['start'])).total_seconds() for w in W if w['end'])
    L += ['  all waits %.2f h (%d s) ; no stop on a hold at this act' % (secs_ / 3600.0, secs_)]
    used = hours(OPENING, now)
    gh = rd('%s_gate_APTS.txt' % ACT).split(NL)[0]
    gt_ = re.findall(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', gh)
    L += ['## THE CEILING ((R391)(3)): %d hours from the opening row %s, the waits inside them, ending %s ; at this page %.2f h, within by %.2f h ; the tool of (4) committed at relay cd04944d, 14:30:05Z (step 2), before %s, the hour 2 ; its controls read by 14:33:31Z (rev 2`s again by 14:56:07Z), before %s, the hour 3 ; the edition of (5) written at %s (data/b781_editions.json), before %s, the hour 3 ; the gate of (6) at %s (the gate bank`s :1), before %s, the hour 8 ; nothing dropped by (3)`s default (data/b781_price.txt, its foot ; the runs NOT RUN %d)' % (
        CEILING_H, OPENING, CEILING_END, used, CEILING_H - used, TOOL_BY[11:19], CTL_BY[11:19], E['at'][11:19], ED_BY[11:19],
        (gt_[0][11:19] if gt_ else 'NOT READ FROM ITS HEAD'), GATE_BY[11:19], len(notrun)), '']
    runs_ = []
    for n, r in enumerate(steps, 1):
        if runs_ and runs_[-1][0] == r['phase']:
            runs_[-1][2] = n
        else:
            runs_.append([r['phase'], n, n])
    L += ['## THE ORDER TAKEN ((3) ; data/b781_misses.txt (7) ; data/b781_defects.txt (g)), by the step rows` phases in their order: %s' % (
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
        L += ['  ### NO ACT ROOT BANKED (data/b781_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b781_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s): %s' % (w['end'] or 'NONE', w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED']
    L += ['']
    # ### N1-N5
    n1 = E['verdict'] == 'EQUAL' and not E['returned'] and E['head'] == E['comp'] == E['part2'] and all(E['same'].values())
    n2 = 'v7.1 REFUSED 0' in foot('%s_builder_check.txt' % ACT)
    c1c2 = [x for x in C['controls'] if x[0] in ('C1', 'C2')]
    n3 = all(x[2].endswith('AS WANTED') and 'NOT AS WANTED' not in x[2] for x in c1c2) and all(okr for _r, okr, _a, _f in C['order'])
    other = [g_ for g_ in gates if g_ not in ('%s_gate_APTS.txt' % ACT, '%s_gate_read_APTS.txt' % ACT)]
    count_ok = c == COUNT9 and nruns == RUNS_WANT
    n4 = count_ok and bool(ew) and ew['answer'] == ENTER and bool(ew['end']) and not other and bool(sa['readback'].get('as_wanted')) \
        and (gated['remote'] or '') == sa['commit']['sha'] and gated['clean']
    actb = [r for b_, r in sorted(allrows.items()) if b_ not in (HOOK_BANK,)]
    hb = allrows.get(HOOK_BANK)
    bad_act = [r for r in actb if r['host'] or r['profile'] or r['ppath'] or r['kinds']]
    rb_ok = all(v in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN') for r in rb for _c, v in r['rows']) and not gnat
    root_clean = root is None or (HM.count(open(root_p, encoding='utf-8').read()) == 0 and path_forms(open(root_p, encoding='utf-8').read()) == 0)
    n5 = sc is not None and rb_ok and not bad_act and root_clean and not face and not scores and not prev
    L += ['## THE NAVIGATOR`S EXPECTATIONS (ferry :70), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- the composition`s digest %s equal to part 2`s %s, no key returned, its blob at the papers` HEAD the same, v7.0, v6.1 and the unversioned file unchanged' % (
              'HOLDS' if n1 else 'DOES NOT HOLD', E['comp'][:16], E['part2'][:16]),
          '  (N2) %s -- the builder in its check mode (data/b781_builder_check.txt, its foot): %s' % ('HOLDS' if n2 else 'DOES NOT HOLD', foot('%s_builder_check.txt' % ACT)),
          '  (N3) %s -- (C1) and (C2) read AS WANTED before any figure of Q0 or zeta_K on the family, at each revision of the tool: %s' % (
              'HOLDS' if n3 else 'DOES NOT HOLD', ' ; '.join(x[2] for x in c1c2)),
          '  (N4) %s -- (9)`s figures %s, the runs %d by (4)(e)`s list ; the count %s, the runs %d ; the edition enters on the author`s word "%s" at %s ; no other paper put to the gate (other gate banks: %s) ; the gated repository`s remote main %s, the entry`s commit %s, the clone clean %s' % (
              'HOLDS' if n4 else 'DOES NOT HOLD', ', '.join('%s %d' % kv for kv in sorted(COUNT9.items())), RUNS_WANT, ', '.join('%s %d' % kv for kv in sorted(c.items())), nruns,
              ew['answer'] if ew else 'NOT FOUND', ew['end'] if ew else 'NOT FOUND', ', '.join(other) or 'NONE', (gated['remote'] or 'NONE')[:8], sa['commit']['sha'][:8], gated['clean']),
          '  (N5) %s -- every commit before this page read back at its remote (%s) ; the act`s banks holding an identifier kind, a host form, the profile name or a profile path: %s ; the hook`s own bank (%s, appended by the hook alone and never staged, data/b781_defects.txt (d), (e)): host %s, profile %s, paths %s ; the act`s root json %s ; no face composed (%s) ; no score reader run (%s) ; no pass in an earlier act`s mode run (%s) ; the closing commit and its row read back in the closing message' % (
              'HOLDS TO THIS PAGE' if n5 else 'DOES NOT HOLD', 'ALL' if rb_ok else 'NOT ALL',
              '; '.join('%s (%s ; host %d, profile %d, paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in bad_act) or 'NONE',
              HOOK_BANK, hb['host'] if hb else '?', hb['profile'] if hb else '?', hb['ppath'] if hb else '?',
              ('host forms %d, profile paths %d' % (HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))) if root else 'NOT YET WRITTEN',
              'no face bank' if not face else ', '.join(os.path.basename(x) for x in face), 'no scores bank' if not scores else ', '.join(os.path.basename(x) for x in scores),
              'no such bank' if not prev else ', '.join(os.path.basename(x) for x in prev)), '']
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b781_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS (data/b781_defects.txt), EACH BY ITS HEAD']
    L += ['  ' + (re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l).group(1) if re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l) else l.strip()[:160]) for l in dfl]
    L += ['## THE EVENTS: (1) to (%s) (data/b781_events.txt) ; the hook`s refusals in its own bank, never staged, %d rows, by kind: %s' % (
        ev[-1] if ev else '0', hk_rows, ', '.join('%s %d' % kv for kv in sorted(hk.items())) or 'NONE')]
    hl = C['hyp']
    v = '### ### **b781 CLOSED AS A RECORD CLOSE: COMMITS READ BACK %s ; THE CONTROLS C1-C3 %s, N3 %s ; THE RUNS %d OF %d, NOT RUN %d ; H-LADDER %s ; H-ONSET-FULL %s ; SENTENCES OF (4)(g) ENTERED %d ; THE EDITION v7.1 WRITTEN, N1 %s ; N2 %s ; LEDGERS %d, EACH A PREFIX %s ; THE COUNT %s (CONTROLS %d, HYPOTHESES %d, KEYS %d, [O] %d, CORRIGENDUM %d, [F] %d, [W] %d, EDITION %d) ; THE EDITION ENTERS, N4 %s ; N5 %s ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f APART ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', 'AS WANTED' if all('NOT AS WANTED' not in x[2] and x[2].endswith('AS WANTED') for x in C['controls']) else 'NOT ALL AS WANTED',
        'HOLDS' if n3 else 'DOES NOT HOLD', nruns - len(notrun), RUNS_WANT, len(notrun), hl[0][2], hl[1][2], nsent,
        'HOLDS' if n1 else 'DOES NOT HOLD', 'HOLDS' if n2 else 'DOES NOT HOLD', len(leds), 'ALL' if all(l[4] for l in leds) else 'NOT ALL',
        'EQUALS (9)`S' if count_ok else 'DIFFERS', c['controls'], c['hypotheses'], c['keys'], c['o'], c['corrigendum'], c['f'], c['w'], c['edition'],
        'HOLDS' if n4 else 'DOES NOT HOLD', 'HOLDS' if n5 else 'DOES NOT HOLD', root['root'][:8] if root else 'NONE',
        'GIVEN' if rootw and rootw[-1]['answer'] else 'NONE', tot_h, tot_w, 'WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN')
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
