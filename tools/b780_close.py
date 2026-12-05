# -*- coding: utf-8 -*-
"""tools/b780_close.py -- b780, (R390)(2): THE RECORD CLOSE. b779's close tool (tools/b779_close.py, read whole after the summary of
10:00:47Z) set to (R390): its scans carried with this act's names, its page cut to this act's one edition, its count of (10) and its
carried lines of (11); written by the Write tool at Component 4 and committed before any run.

(2): "THE CLOSE is b779's: a record act. It builds no Lean, dispatches nothing and deposits nothing; its commits are read back at each remote;
the edition's digest is set beside part 2's; each ledger's old bytes are a prefix of its new; the address scan, the ferry scan and the
identifier scan run over every commit and bank of the act; and one closing page, data/b780_closing.txt, prints each item (10) counts with its
disposition, the hours by step with the waits apart, and the root's answer. No face is composed, no pass in an earlier act's mode runs, no
score reader runs, and the pre-push suite runs at the deposit act."

What this tool changes from b779's: one edition, which stays out of the gated repository on the author's word at the halt ((6)(d)'s second
branch), so the gated repository takes no commit and the page prints the five items the word withholds on; the count of (10) in place of
(11); the carried lines of (11), each quoting what b779's closing carries where (11) names it; the four pins rows of (4)(e); each entry of
[W] set beside a needle in the edition, its yield in v7.0 and in v6.1 printed (scratch wneedle780.py read each needle's yield first); the
stop on the memory hold printed apart with the waits (the author's word of 07:46:35Z).

  python -X utf8 -u tools/b780_close.py scans dry|bank
        the ferry scan (tools/ferry_scan.py's own pass) and the identifier scan (the gate's kinds, tools/b779_gate.py ids_hit as tools/b780_gate.py
        reads them; the host's folders by tools/standing/hostmask.py; the profile's folder by its long and short names read from the system; a
        profile path in its drive or shell form) over every bank the act writes (data/b780_*, data/act_current.json), each arm with a planted
        control; by place, line and kind alone, never a line's text or a value; `bank` writes data/b780_close_scans.txt and .json. The address
        scan is its own tool's (tools/b780_address_scan.py).
  python -X utf8 -u tools/b780_close.py closing dry|write
        the page; scanned before it is written and refused on any identifier kind, host form, profile name or profile path. `write` writes
        data/b780_closing.txt (mode x); it refuses with no act root.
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
import b780_worklist as K   # noqa: E402
import b779_gate as GT      # noqa: E402   ### ids_hit, the kinds tools/b780_gate.py reads (its :289)
import b780_keys as KT      # noqa: E402
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b780'
NL = '\n'
PP = K.PP
GATED = K.GATED_DIR
OPENING = '2026-12-05T07:21:19Z'   # ### the opening row, step 1 (data/b780_steps.json row 1, relay 48ce3c6d), the ceiling's start ((R390)(3))
STOP = ('2026-12-05T07:22:58Z', '2026-12-05T07:46:35Z')   # ### the stop on the memory hold, not counted (data/b780_author_words_preseal.txt :5)
CEILING_H = 6
CEILING_END, ED_BY_AT, GATE_BY_AT = '2026-12-05T13:44:56Z', '2026-12-05T09:44:56Z', '2026-12-05T11:44:56Z'   # ### data/b780_price.txt, the stop added
SCANS = 'b780_close_scans'
CLOSING = 'b780_closing.txt'
ROOT_HEADER = 'Next act'
HOOK_BANK = 'data/b780_hook_refusals.txt'      # ### the hook's own bank, appended by the hook alone and never staged (data/b780_defects.txt (b))
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md')
LEDGERS_RELAY = ('data/act_roots.txt', 'data/b675_corrigenda.txt')
EDITION, SOURCE, UNVERSIONED = 'day1/A_Place_to_Stand_v7_0.md', 'day1/A_Place_to_Stand_v6_1.md', 'day1/A_Place_to_Stand.md'
GATED_AT = '75ae72564c208a0048f5cf9d451345caa3c0223e'   # ### the gated repository's main by b779's closing; data/b780_safe.json
STAY_OUT = 'Stay out at this act (Recommended)'
COUNT10 = dict(keys=270, src=10, map=21, frame=1, o=6, l=6, f=11, corrigendum=12, w=19, pins=4, edition=1)   # ### (R390)(10), ferry :29
PATH_RX = re.compile(r'(?i:[A-Z]:[\\/]+Users[\\/]+)|(?i:/[a-z]/Users/)')
# ### each entry of [W] (data/b780_author_words.txt :4-:22): the needles set beside it in v7.0 (each needle's yield read first by scratch
# ### wneedle780.py) and the disposition; a needle's count in v7.0 and in v6.1 is printed, the line numbers in v7.0 beside it
W_NEEDLES = {
    4: (('assumed and since derived', 'one fundamental upgrade'), 'APPLIED in the front matter (the first needle) ; the phrase the entry finds too sweeping (the second) gone from v7.0'),
    5: (('s-dark', 'third interface'), 'APPLIED: "s-dark" stands ; the third interface named in Chapter 14 (:697 on) as well as before it'),
    6: (('same reflection', '\u00a79.3'), 'APPLIED: the five paths, three by the same reflection ; \u00a79.3 names the compiled statements bearing on Independence'),
    7: (('**Enumeration**', 'claims no completeness'), 'APPLIED: the glossary`s new entry Enumeration'),
    8: (('Bruijn',), 'READ BY ITS NEEDLE ALONE: the lines naming the de Bruijn family are printed ; the paragraph`s place in the introduction of Part IV is not tested by this tool'),
    9: (('Knuth',), 'READ: the epigraph of Part V stands as in v6.1, its source read at the author`s file (SRC-V4, data/b780_sources.txt) ; the two small corrections of Part V not tested by a needle'),
    10: (('SIDESystem',), 'APPLIED: Appendix D names the structure ; the last sentence of \u00a727.2 not tested by a needle'),
    11: ((), 'NO NEEDLE: a word on the closing paragraph`s wording, read into the composition by the navigator ; the composition at part 2`s digest (N1)'),
    12: (('to that question', 'toward it', '11 August'), 'APPLIED: the sentence reads "to that question" ; the paper of 11 August cited ; "toward it" printed where it stands'),
    13: (("each open to the reader's own check",), 'APPLIED in the closing'),
    14: (('| Sealing', 'dark.'), 'READ BY ITS NEEDLE ALONE: the row on Sealing Spectra stands in v7.0 as in v6.1 ; what the entry set beside it is not isolated by a needle'),
    15: (('A verdict would be a single bit',), 'APPLIED in the closing'),
    16: (('Closure corollary',), 'APPLIED: the Closure corollary in its own statement'),
    17: (('ring structure of', 'ring classification'), 'READ BY ITS NEEDLE: the entry says four places ; the needles` counts are printed, "ring classification" gone from v7.0'),
    18: (('domain Ostrowski',), 'READ BY ITS NEEDLE ALONE: the re-cut of the glossary entry is not isolated by a needle ; the lines naming the domain Ostrowski are counted'),
    19: (('certificate', 'workspace'), 'READ: the glossary`s Enumeration names a certificate ; no line of v7.0 says "workspace" ; the writing of the certificate is the later sitting the entry names'),
    20: ((), 'NO NEEDLE: the author`s word on the composed text, which part 2`s keys write at part 2`s digest (N1)'),
    21: ((), 'THIS ACT: (R390), the monograph as v7.0, written ; it stays out of the gated repository on the author`s word at the halt'),
    22: (('## Appendix R', '**Instruction', '**Mechanism class', 'SIDE-meta', 'level curve', 'level-curve'),
         'RETURNED UNSTRUCK, CARRIED BY THAT ROUTE ((8)): the four the entry names, each printed with the lines its needles find'),
}
# ### (R390)(11), ferry :31, one line each as the ruling names them; what b779's closing carries is quoted from it whole
B779_TO = (('the act that computes and banks', 'the act that computes and banks'),
           ('the Lean act`s second cut', 'the Lean act`s second cut, under its own ruling'),
           ('the next act that edits tools', 'the next act that edits tools'),
           ('the deposit act', 'the deposit act'),
           ('the author`s hand', 'the author`s hand (HELD)'),
           ('the author`s hand', 'the author`s hand'))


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


# ### ------------------------------------------------------------------ THE SCANS (b779's, this act's names)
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
    L = ['%s -- (R390)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b780_close.py scans)' % (ACT, utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s'
         % ACT, '### own pass (_scan_both: the struck clauses of data/STRUCK_CLAUSES.md and the stems read from their owners, each excepted use apart); the',
         '### identifier scan by the gate`s kinds (tools/b779_gate.py ids_hit, as tools/b780_gate.py reads them), the host`s folders by',
         '### tools/standing/hostmask.py`s count, the profile`s folder by its long and short names read from the system, and a profile path in its drive or',
         '### shell form. By place, line and kind alone: no line`s text and no value printed. A ferry hit is a string, not a fault; the reader rules each',
         '### (data/b780_events.txt). The hook`s own bank (%s) is among the banks, counted as any other, and named apart under N5 on the closing page.' % HOOK_BANK, '',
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
    # ### every commit of the act in the relay and the papers: git rev-list from the act's start (the relay's aea3e725, the papers' e74fd5be)
    # ### to HEAD; the gated repository read for no commit of the act (its HEAD and its remote's main both b779's 75ae7256)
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
    gated = dict(remote=grm, how=ghow, head=gout(GATED, 'rev-parse', 'HEAD'), branch=gout(GATED, 'rev-parse', '--abbrev-ref', 'HEAD'),
                 clean=gout(GATED, 'status', '--porcelain') == '', after=gout(GATED, 'rev-list', '%s..HEAD' % GATED_AT).split())
    return out, gated


def edition():
    e = jl('%s_editions.json' % ACT)
    p = e['papers'][0]
    rc, b, _e = git(PP, 'show', 'HEAD:%s' % EDITION)
    first = gout(PP, 'log', '--reverse', '--format=%H', '%s..HEAD' % K.PRE_PP, '--', EDITION).split()
    at_first = git(PP, 'show', '%s:%s' % (first[0], EDITION))[1] if first else b''
    src0, src1 = git(PP, 'show', '%s:%s' % (K.PRE_PP, SOURCE))[1], git(PP, 'show', 'HEAD:%s' % SOURCE)[1]
    un0, un1 = git(PP, 'show', '%s:%s' % (K.PRE_PP, UNVERSIONED))[1], git(PP, 'show', 'HEAD:%s' % UNVERSIONED)[1]
    return dict(keys=p['keys'], part2=p['want_sha'], comp=p['comp_sha'], bytes=p['comp_bytes'], lines=p['comp_lines'], verdict=p['verdict'],
                returned=[str(x) for x in (p.get('returned') or []) + (p.get('returned_d') or []) + (p.get('returned_b') or [])],
                head=sha(b) if rc == 0 else None, commits=first, unaltered=bool(first) and b == at_first and len(first) == 1,
                src_same=bool(src0) and src0 == src1, un_same=bool(un0) and un0 == un1, rows=p['rows'], at=e['at'],
                ids=(p.get('ids_src'), p.get('ids_comp'), p.get('ids_risen')), screens=(p.get('screens_src'), p.get('screens_comp')))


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


# ### ------------------------------------------------------------------ THE TRANSCRIPT'S QUESTIONS AND ANSWERS (b779's)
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
    t = rd('%s_relay_push-b780-preroot_push_out.txt' % ACT)
    return re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', t)


def events_waits():
    # ### the events bank's figure for each question it times: "Put by the composer (data/b780_put_N.json) at ..., THE WAIT: from the push
    # ### of HH:MM:SSZ to HH:MM:SSZ, M min S s" (events (29), (34)) and the root's in the same form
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


# ### ------------------------------------------------------------------ THE COUNT OF (10)
def ot_head():
    return git(PP, 'show', 'HEAD:OPEN_TRAILS.md')[1].decode('utf-8').split(NL)


def block(lines, start_rx, end_rx):
    # ### the entries between a header line and an end line: an entry opens at four spaces, its continuation lines deeper
    i0 = [i for i, l in enumerate(lines) if re.search(start_rx, l)]
    if not i0:
        return []
    out, cur = [], None
    for i in range(i0[0] + 1, len(lines)):
        l = lines[i]
        if re.search(end_rx, l):
            break
        if re.match(r'^    \S', l):
            cur = [i + 1, l.strip()]
            out.append(cur)
        elif re.match(r'^      \S', l) and cur:
            cur[1] += ' ' + l.strip()
    return out


def count10(E):
    gr = rd('%s_gate_read_APTS.txt' % ACT).split(NL)
    keys = [(r['id'], r['kind'], r['verdict'] + ((' at :%s' % r['line']) if r.get('line') not in (None, '', '-') else '')) for r in E['rows']]
    sj = jl('%s_sources.json' % ACT)
    src = []
    for r in sj['rows']:
        if r.get('held'):
            d_ = 'FOUND, %s bytes, sha256 %s, read again %s ; a work BIBLIOGRAPHY.md holds (at :%s), its read by a dated line at :%s' % (
                format(int(r['size']), ','), r['sha256'][:16], r.get('reread'), ', :'.join(str(x) for x in r.get('held_lines') or []) or '?', r.get('bib_line'))
        else:
            d_ = 'FOUND, %s bytes, sha256 %s, read again %s ; a row of BIBLIOGRAPHY.md`s section 12 at :%s under `%s`' % (
                format(int(r['size']), ','), r['sha256'][:16], r.get('reread'), r.get('bib_line'), r['key'])
        src.append((r['row'], d_))
    mp = block(gr, r"^  PART 3'S \[MAP\], 21 ENTRIES", r'^    \[MAP\]: ')
    mapent = []
    for ln, t in mp:
        vs = re.findall(r'(AGREES WITH THE WORK\'S ROWS|AGREES IN ITS SENTENCE|AGREES|NO LINE IN v7\.0)', t)
        mapent.append((ln, t, vs[0] if vs else 'NO VERDICT READ'))
    msum = [(i + 1, l.strip()) for i, l in enumerate(gr) if l.startswith('    [MAP]: ')]
    fr = [(i + 1, l.strip()) for i, l in enumerate(gr) if l.startswith('## (d) THE FRAME: FP-3')]
    fr_t = [(i + 1, l.strip()) for i, l in enumerate(gr) if l.strip().startswith('The 21 places: BORNE OUT')]
    lc = jl('%s_ledgers.json' % ACT)
    ot = ot_head()
    orders = []
    for o in lc['o_items']:
        lab = o.get('label') or 'THE FACT ITEM AT OPEN_TRAILS :%s' % o['ot']
        cl = [i for i, l in enumerate(ot, 1) if l.startswith(lab + ' CLOSED at b780 under')]
        orders.append((o['part3'], o['ot'], lab, o['closed'], cl, o.get('read') or ''))
    lines_l = []
    for i, l in enumerate(gr):
        m = re.match(r'^  \[(L\d)\] ', l)
        if m:
            j = i + 1
            while j < len(gr) and gr[j].startswith('       '):
                j += 1
            whole = ' '.join(x.strip() for x in gr[i:j])
            lines_l.append((m.group(1), i + 1, j, 'ANSWERS' if whole.rstrip(')').rstrip().endswith('ANSWERS') or '-- ANSWERS' in whole else 'NOT READ AS ANSWERED', whole))
    fj = jl('%s_facts.json' % ACT)
    facts = [(f['key'], int(f['line']), f['text'], ot[int(f['line']) - 1] == f['text']) for f in fj['fact_items']]
    corr = [(m.group(1), i, l.strip()) for i, l in enumerate(rd('%s_corrigendum.txt' % ACT).split(NL), 1) for m in [re.match(r'^  \(([a-z]{2})\) ', l)] if m]
    c99 = [i for i, l in enumerate(open(os.path.join(D, 'b675_corrigenda.txt'), encoding='utf-8').read().split(NL), 1) if l.lstrip().startswith('(99)')]
    pins = []
    pl = rd('%s_pins.txt' % ACT).split(NL)
    for i, l in enumerate(pl):
        m = re.match(r'^## (SIDE-\S+) \(keys :(\d+): (.*?)\), read ', l)
        if m:
            j = i + 1
            while j < len(pl) and not pl[j].startswith(('## ', '### ###')):
                j += 1
            v = [x.strip() for x in pl[i:j] if x.strip().startswith('->')]
            pins.append((m.group(1), int(m.group(2)), m.group(3), i + 1, v[0] if v else 'NO VERDICT READ'))
    items = [(i + 1, l.strip()) for i, l in enumerate(gr) if re.match(r'^  ITEM \d \(', l)]
    sixb = [(i + 1, l.strip()) for i, l in enumerate(gr) if l.startswith('  None of the five') or l.startswith('  (6)(b) holds') or l.startswith('  "Mechanism class"')]
    return dict(keys=keys, src=src, mapent=mapent, msum=msum, frame=fr, frame_t=fr_t, orders=orders, lines_l=lines_l, facts=facts, corr=corr, c99=c99,
                pins=pins, items=items, sixb=sixb, fj=fj, lc=lc, w=w_entries())


def w_entries():
    aw = rd('%s_author_words.txt' % ACT).split(NL)
    new = git(PP, 'show', 'HEAD:%s' % EDITION)[1].decode('utf-8').split(NL)
    old = git(PP, 'show', 'HEAD:%s' % SOURCE)[1].decode('utf-8').split(NL)
    rows = []
    for i, l in enumerate(aw, 1):
        if not (l.startswith('  ') and 4 <= i <= 22):
            continue
        nd, disp = W_NEEDLES.get(i, ((), 'NOT SET BY THIS TOOL'))
        found = []
        for n in nd:
            a = [k for k, x in enumerate(new, 1) if n in x]
            b = [k for k, x in enumerate(old, 1) if n in x]
            found.append('"%s" v7.0 %d%s, v6.1 %d' % (n, len(a), (' (:' + ', :'.join(str(x) for x in a[:8]) + (' ...' if len(a) > 8 else '') + ')') if a else '', len(b)))
        rows.append((i, l.strip(), disp, found))
    return rows


def b779_lines(to):
    return [(i, l[len('  TO %s: ' % to):]) for i, l in enumerate(rd('b779_closing.txt').split(NL), 1) if l.startswith('  TO %s: ' % to)]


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
    C = count10(E)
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
    for l in open(os.path.join(RELAY, *HOOK_BANK.split('/')), encoding='utf-8', errors='replace').read().split(NL):
        c_ = l.split(' | ')
        if len(c_) > 2 and re.match(r'^\d{4}-\d\d-\d\dT', c_[0]):
            hk[c_[1].strip()] = hk.get(c_[1].strip(), 0) + 1
    hk_rows = len([l for l in open(os.path.join(RELAY, *HOOK_BANK.split('/')), encoding='utf-8', errors='replace').read().split(NL) if l.strip()])
    now = utc()
    gates = sorted(os.path.basename(p) for p in glob.glob(os.path.join(D, '%s_gate_*.txt' % ACT)))
    face = glob.glob(os.path.join(D, '%s_registration_*' % ACT)) + glob.glob(os.path.join(D, '%s_face*' % ACT))
    scores = glob.glob(os.path.join(D, '%s_scores*' % ACT))
    prev = glob.glob(os.path.join(D, '%s_prev*' % ACT)) + glob.glob(os.path.join(D, '%s_*prevmode*' % ACT))
    refc = glob.glob(os.path.join(D, '%s_refcompare*' % ACT))
    safe = jl('%s_safe.json' % ACT)
    rootq = [(k, j) for k, j in puts() if j['questions'][0]['header'] == ROOT_HEADER]
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    halt = [w for w in W if w['header'] == 'Halt']
    fl = dict((f[0], f[1]) for f in C['facts'])
    L = ['%s -- THE CLOSING RECORD, UNDER (R390): THE RULING OF THE MONOGRAPH AS v7.0, A RECORD ACT (%s; tools/b780_close.py closing)' % (ACT, now), '']
    L += ['### (R390)(2): the commits read back at each remote; the edition`s digest beside part 2`s; each ledger`s old bytes a prefix of its new; the address,',
          '### ferry and identifier scans over every commit and bank; the count of (10) with each item`s disposition; the hours by step with the waits apart; the',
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
    L += ['  Leveled-Foundations-Safe (private): NO COMMIT OF THE ACT -- the remote main %s (%s), the clone`s HEAD %s on %s, clean %s, commits after b779`s %s: %d ; the entry tool`s entries %s, its branch made at %s and its one restore at %s (data/b780_safe.json)' % (
        (gated['remote'] or 'NONE')[:8], gated['how'], gated['head'][:8], gated['branch'], gated['clean'], GATED_AT[:8], len(gated['after']),
        len(safe.get('entries') or {}), (safe.get('branch') or {}).get('at'), ', '.join(x.get('at', '?') for x in safe.get('restores') or []) or 'NONE'),
          '  the commits after this page (the closing commit and its step row) are pushed after it and read back in the closing message', '']
    # ### the edition
    L += ['## (2), (4), N1: THE EDITION, ITS COMPOSITION`S DIGEST BESIDE PART 2`S, AND ITS BLOB AT THE PAPERS` HEAD',
          '  %s: keys %d ; part 2 %s ; composed %s ; %s ; returned under (4)(b) %s ; at HEAD %s %s ; %s bytes, %s lines ; written at %s by one commit (%s), the blob at HEAD the same bytes as at that commit %s (not altered, (6)(d)) ; its source %s at HEAD the bytes of the act`s start %s ; %s not edited %s' % (
              EDITION, E['keys'], E['part2'][:16], E['comp'][:16], E['verdict'], ', '.join(E['returned']) or 'NONE', (E['head'] or 'ABSENT')[:16],
              'EQUAL' if E['head'] == E['comp'] == E['part2'] else 'DIFFERS', format(E['bytes'], ','), E['lines'], E['at'], ', '.join(c[:8] for c in E['commits']) or 'NONE',
              E['unaltered'], SOURCE, E['src_same'], UNVERSIONED, E['un_same']),
          '  (4)(d), the controls of the keys tool: identifiers in the source %s, in the edition %s, risen %s ; the card`s screens flagging %s lines in the source and %s in the edition' % (
              E['ids'][0], E['ids'][1], E['ids'][2], E['screens'][0], E['screens'][1]),
          '  (4)(a)-(c), the keys tool`s verdicts (data/b780_editions.txt, its feet): %s' % ' '.join(l for l in rd('%s_editions.txt' % ACT).split(NL) if l.startswith('### ###')),
          '  (4)(f), the REGISTRY block (data/b780_ledgers.txt): row %s at REGISTRY :%s naming %s the copy of record (%s), with the sentence that the edition stays out of the gated repository at this act' % (
              C['lc']['registry']['id'], C['lc']['registry']['row'], C['lc']['registry']['copy_of_record'], C['lc']['registry']['version']),
          '  (4)(f), the ERRATA line: the deposited edition %s, named at the edition`s :%s and REGISTRY :%s' % (
              C['lc']['errata']['deposited'], C['lc']['errata']['line'], C['lc']['errata']['registry_row']),
          '  (4)(f), the ledgers tool`s foot: %s' % (C['lc'].get('verdict') or 'NONE'),
          '  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join(' '.join(x) for x in chg)), '']
    # ### ledgers
    L += ['## (2): THE LEDGERS, EACH ONE`S OLD BYTES A PREFIX OF ITS NEW (the papers` from %s to HEAD, the relay`s from %s to the working file)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-26s %10d to %10d bytes ; a prefix %s ; lines added %d' % l for l in leds]
    L += ['']
    # ### scans
    L += ['## (2): THE SCANS',
          '  the address scan over the act`s commits and banks (data/b780_address_scan.txt, its foot): %s' % addr,
          '  the per-commit scans (data/b780_address_scan_commits.txt): %d rows, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the gated repository: no commit of the act ; v7.0 written into the clone at the stage and removed at the restore, never staged (data/b780_halt.txt :7-:12)',
          '  the ferry and identifier scans over every bank (data/b780_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
          '  the same scans over the %d banks written or changed since that bank: ferry hits %d ; identifier kinds %d banks ; host forms %d ; profile name %d ; profile paths %d%s' % (
              len(arows), len(ahits), sum(1 for r in arows if r['kinds']), sum(r['host'] for r in arows), sum(r['profile'] for r in arows),
              sum(r['ppath'] for r in arows), (' -- ' + '; '.join('%s :%d col %d %s' % h for h in ahits)) if ahits else '')]
    allrows = dict((r['bank'], r) for r in (sc['rows'] if sc else []))
    allrows.update(dict((r['bank'], r) for r in arows))
    fb = [r for b_, r in sorted(allrows.items()) if flagged(r)]
    L += ['  the banks holding an identifier kind, a host form, the profile name or a profile path, by bank, no form printed: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in fb) if fb else 'NONE'), '']
    # ### the count of (10)
    agree = [m_ for m_ in C['mapent'] if m_[2] != 'NO LINE IN v7.0' and m_[2] != 'NO VERDICT READ']
    c = dict(keys=len(C['keys']), src=len(C['src']), map=len(C['mapent']), frame=len(C['frame']), o=len(C['orders']), l=len(C['lines_l']),
             f=sum(1 for f in C['facts'] if re.match(r'^\[H\d+\]$', f[0])), corrigendum=len(C['corr']), w=len(C['w']), pins=len(C['pins']), edition=1)
    struck_n = re.findall(r'STRUCK (\d+)', C['frame_t'][0][1]) if C['frame_t'] else []
    L += ['## (10) THE COUNT, ONE DISPOSITION EACH, NONE SILENT: keys %d ; [SRC] rows %d ; [MAP] entries %d ; the frame paragraph %d, pointers struck %s ; fact items of [O] %d ; lines of [L] %d ; fact items of [F] %d ; corrigendum lines %d ; entries of [W] %d ; pins rows %d ; editions %d' % (
        c['keys'], c['src'], c['map'], c['frame'], struck_n[0] if struck_n else '?', c['o'], c['l'], c['f'], c['corrigendum'], c['w'], c['pins'], c['edition'])]
    L += ['### (a) THE 270 KEYS OF PART 2 (data/b780_editions.json) -- key | kind | disposition (at the line of the edition it applies at)']
    L += ['  %-8s %-13s %s' % k for k in C['keys']]
    L += ['### (b) THE TEN ROWS OF PART 3`S BLOCK [SRC] (data/b780_sources.txt and .json)']
    L += ['  %-8s %s' % s_ for s_ in C['src']]
    L += ['### (c) THE ENTRIES OF BLOCK [MAP] (data/b780_texts.txt :17-:18), EACH BESIDE THE ROW THE BLOCK NAMES, BY THE SEAT`S HAND (refcompare.py not run, (7)): the read bank`s line | the entry as read | its disposition']
    L += ['  :%d %s | %s' % (ln, t[:260] + (' ...' if len(t) > 260 else ''), v_) for ln, t, v_ in C['mapent']]
    L += ['  the read`s own sum: %s' % ('; '.join(':%d %s' % x for x in C['msum']) or 'NOT FOUND')]
    L += ['### (d) THE FRAME PARAGRAPH, FP-3 AS PART 3`S BLOCK [FP] GIVES IT: %s ; %s ; disposition: STANDS, NO POINTER STRUCK, banked with the gate and printed in no paper' % (
        '; '.join(':%d %s' % x for x in C['frame']) or 'NOT FOUND', '; '.join(':%d %s' % x for x in C['frame_t']) or 'NOT FOUND')]
    L += ['### (e) THE SIX FACT ITEMS OF [O] (data/b780_ledgers.txt and .json), EACH READ AGAINST THE EDITION: part 3 | the item | disposition | the closing line']
    for p3, o_, lab, closed, cl, rd_ in C['orders']:
        # ### (repaired after the first dry: the standing item's read printed whole, and its line named without a clause it does not rest on;
        # ### the :532 item's closure printed with defect (f) beside it)
        L.append('  part 3 :%d | %s | %s | %s%s' % (p3, lab, 'CLOSED' if closed else 'STANDS, READ OTHERWISE IN PART: ' + rd_,
                                                   ('OPEN_TRAILS :' + ', :'.join(str(x) for x in cl)) if cl else ('NO CLOSING LINE' if closed else 'NO CLOSING LINE WRITTEN: the item stands, the seat`s read of the edition not bearing it out whole (data/b780_ledgers.txt, [O])'),
                                                   (' ; closed by (9)`s letter, "where the edition is written", the edition staying out ; the gate read and the question of (6)(c) said "if v7.0 enters", a condition (9) does not give (data/b780_defects.txt (f))' if ':532' in lab else '')))
    L += ['### (f) THE SIX LINES OF [L] (data/b780_texts.txt :31-:36), EACH ANSWERED AT A NAMED PLACE OF v7.0 (data/b780_gate_read_APTS.txt)']
    L += ['  %s :%d-:%d %s -- %s' % (k_, a_, b_, v_, w_[:300] + (' ...' if len(w_) > 300 else '')) for k_, a_, b_, v_, w_ in C['lines_l']]
    L += ['### (g) THE ELEVEN FACT ITEMS [H1] TO [H11] OF [F], EACH ONE LINE OF OPEN_TRAILS AT THE EDITION OR ACT IT NAMES (data/b780_facts.txt)']
    L += ['  %-5s OPEN_TRAILS :%d %s ; %s' % (f[0], f[1], 'ENTERED, EQUAL TO THE BANK' if f[3] else 'DIFFERS FROM THE BANK', f[2][:200]) for f in C['facts']]
    L += ['### (h) THE CORRIGENDUM, (aw) TO (bh) (data/b780_corrigendum.txt; row (99) of data/b675_corrigenda.txt at :%s): each line ENTERED, each open to the author`s strike' % (
        ', :'.join(str(x) for x in C['c99']) or 'NOT FOUND')]
    L += ['  (%s) ENTERED at data/b780_corrigendum.txt :%d -- %s' % (a_, i_, t_[5:200] + (' ...' if len(t_) > 200 else '')) for a_, i_, t_ in C['corr']]
    L += ['### (i) THE NINETEEN ENTRIES OF [W] (data/b780_author_words.txt :4-:22, banked at 08:18:06Z, before the keys at 08:32:48Z): the entry | its disposition | its needles in v7.0 and v6.1']
    for i_, t_, d_, f_ in C['w']:
        L += ['  :%d %s' % (i_, t_[:240] + (' ...' if len(t_) > 240 else '')), '      %s%s' % (d_, (' ; ' + ' ; '.join(f_)) if f_ else '')]
    L += ['### (j) THE FOUR PINS ROWS OF (4)(e) (data/b780_pins.txt), EACH READ AT ITS REMOTE, IN ITS CLONE AND IN REGISTRY.md']
    L += ['  %-15s keys :%d (%s) at the bank :%d %s' % x for x in C['pins']]
    L += ['  the bank`s foot: %s' % foot('%s_pins.txt' % ACT)]
    hw = halt[-1] if halt else None
    L += ['### (k) THE ONE EDITION OF (6): A Place to Stand v7.0 -- STAYS OUT of the gated repository on the author`s word at the halt, "%s" (answered %s), under (6)(d)`s second branch: written in the papers` repository and not altered, v6.1 inside' % (
        (hw['answer'] if hw else 'NOT FOUND'), (hw['end'] if hw else 'NOT FOUND'))]
    q1 = [w for w in W if w['k'] == 1]
    L += ['  the question of (6)(c) (data/b780_put_1.json) answered %s "%s" ; the stage refused at the clone`s Lean map builder (data/b780_halt.txt, events (32), defect (d)) ; the halt put (data/b780_put_2.json) and answered as above' % (
        (q1[0]['end'] if q1 else '?'), (q1[0]['answer'] if q1 else '?')), '']
    # ### (6)(d): the items the word withholds on
    L += ['## (6)(d): THE ITEMS THE WORD WITHHOLDS ON, :1883 FIRST, EACH CARRIED TO THE MONOGRAPH`S NEXT EDITION BY THIS LINE (data/b780_gate_read_APTS.txt)']
    L += ['  :%d %s' % x for x in C['items']]
    L += ['## (6)(b): THE LINES OF THE SWEEP LISTED FOR THE PAPERS` NEXT EDITIONS, NONE HOLDING THE EDITION BACK']
    L += ['  :%d %s' % x for x in C['sixb']]
    L += ['## (7): tools/refcompare.py NOT RUN and no bank of it written (%s) ; [H11] carries the reason to the next act that edits tools (OPEN_TRAILS :%s)' % (
        'none found' if not refc else ', '.join(os.path.basename(x) for x in refc), fl.get('[H11]'))]
    L += ['## (8): THE ENTRIES OF [W] RETURNED UNSTRUCK, CARRIED BY THAT ROUTE: the four named at data/b780_author_words.txt :22 -- the readings of Appendix R keeping their place ; the glossary`s entries Instruction and Mechanism class ; the pins rows for four kernels ; the pointer of the level-curve computation ; each printed under (10)(i) above with its needles', '']
    # ### (11): carried
    L += ['## (11) CARRIED TO THE ACTS AFTER, ONE LINE EACH']
    for to_, lab in (('the act that computes and banks', 'the act that computes and banks'),):
        for i_, t_ in b779_lines(lab) + b779_lines('the act that computes and banks, standing as b778`s closing carries it'):
            L.append('  TO %s: what b779`s closing carries to it, as its :%d words it: "%s"' % (to_, i_, t_))
    for i_, t_ in b779_lines('the Lean act`s second cut, under its own ruling'):
        L.append('  TO the Lean act`s second cut: what b779`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    L.append('  TO the Lean act`s second cut: [H9] (OPEN_TRAILS :%s)' % fl.get('[H9]'))
    for f in C['facts']:
        m = re.match(r'^A FACT ITEM FOR (.*?), entered at b780', f[2])
        if f[0] in ('[H1]', '[H2]', '[H3]', '[H4]', '[H5]', '[H6]', '[H7]', '[H8]'):
            L.append('  TO each paper at its next edition: %s (OPEN_TRAILS :%d), for %s' % (f[0], f[1], m.group(1) if m else 'THE PAPER NOT READ FROM THE LINE'))
    L.append('  TO each paper at its next edition: the lines of (6)(b) listed above -- classK for Exhaustive Enumeration`s and The Silence of Foundations` next editions, Mechanism class for the criterion paper`s')
    L.append('  TO the monograph`s next edition, by (6)(d): the five items the word withholds on, :1883 first, listed above ; and the fact item at OPEN_TRAILS :20545, standing, read otherwise in part (data/b780_ledgers.txt)')
    for lab in ('the next act that edits tools', 'the next act that edits tools, standing as b778`s closing carries it', 'the next act that edits tools, from this act'):
        for i_, t_ in b779_lines(lab):
            L.append('  TO the next act that edits tools: what b779`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    L.append('  TO the next act that edits tools: [H11] (OPEN_TRAILS :%s), the reason refcompare.py reads none of the monograph`s reference lines' % fl.get('[H11]'))
    L.append('  TO the next act that edits tools, from this act: the gate tool`s count of reference lines, which takes the colophon`s 11 lines with the 61 entries (data/b780_defects.txt (c)) ; the Lean map builder`s reading of a namespace in backticks after "in" as a second declaration, route (iv) of data/b780_halt.txt, closed at this act ; the gate read`s line (b) read as a halt of the entry and not an item carried, before any question promises an entry (defect (d)) ; a step-rows commit takes the tool`s words alone, the papers` push refused at 10:02:55Z for an uncommitted row (events)')
    L.append('  TO the navigator`s seat: [H10] (OPEN_TRAILS :%s)' % fl.get('[H10]'))
    for i_, t_ in b779_lines('the deposit act'):
        L.append('  TO the deposit act: what b779`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    for lab in ('the author`s hand (HELD)', 'the author`s hand'):
        for i_, t_ in b779_lines(lab):
            L.append('  TO the author`s hand: what b779`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b780_steps.json), THE WAITS AND THE STOP APART']
    L += ['### row | repository | commit | at | phase | hours since the row before | of which a wait | of which the stop (each wait from the relay`s push capture before its question to the answer; the stop from the seat`s stop to the author`s word)']
    spans = []
    prev_at = OPENING
    for n, r in enumerate(steps, 1):
        a_, b_ = prev_at, r['at']
        wv = sum(max(0.0, (min(ts(b_), ts(w['end'])) - max(ts(a_), ts(w['start']))).total_seconds()) for w in W if w['end']) / 3600.0
        sv = max(0.0, (min(ts(b_), ts(STOP[1])) - max(ts(a_), ts(STOP[0]))).total_seconds()) / 3600.0
        h_ = hours(a_, b_) if n > 1 else 0.0
        spans.append((r['phase'], h_, wv if n > 1 else 0.0, sv if n > 1 else 0.0))
        L.append('  %3d %-6s %s %s %-12s %5.2f %5.2f %5.2f' % (n, r['repo'], r['commit'][:8], r['at'][11:19], r['phase'], h_, wv if n > 1 else 0.0, sv if n > 1 else 0.0))
        prev_at = r['at']
    order = []
    for q_, _h, _w, _s in spans:
        if q_ not in order:
            order.append(q_)
    ph = []
    for p_ in order:
        g_ = [(h_, w_, s_) for q_, h_, w_, s_ in spans if q_ == p_]
        ph.append((p_, len(g_), sum(x[0] for x in g_), sum(x[1] for x in g_), sum(x[2] for x in g_)))
    L += ['### by phase: phase | rows | hours | of which waits | of which the stop | hours less the waits and the stop']
    L += ['  %-12s %3d %6.2f %6.2f %6.2f %6.2f' % (p_, n_, h_, w_, s_, h_ - w_ - s_) for p_, n_, h_, w_, s_ in ph]
    tot_h, tot_w, tot_s = sum(x[2] for x in ph), sum(x[3] for x in ph), sum(x[4] for x in ph)
    L += ['  %-12s %3d %6.2f %6.2f %6.2f %6.2f   (the opening row %s to the last row %s)' % ('all', len(steps), tot_h, tot_w, tot_s, tot_h - tot_w - tot_s, OPENING[11:19], steps[-1]['at'][11:19])]
    L += ['### THE WAITS FOR THE AUTHOR`S WORD, AND THE STOP: question | header | the push`s capture | asked | answered | from the push | from the question | the events bank`s figure']
    for w in W:
        e_ = w['events']
        # ### the events bank took each wait from whole seconds, the answer's fraction cut; the page rounds from the transcript's time with its
        # ### fraction: a figure within one second of the exact difference is the bank's, labelled so (repaired after the first dry)
        prec = (tsf(w['end']) - tsf(w['push'])).total_seconds() if (w['push'] and w['end']) else None
        agree = ('%s to %s, %s, %s' % (e_[0], e_[1], ms(e_[2]), 'AGREES' if e_[2] == w['from_push'] else (
            'AGREES WITHIN THE SECOND, THE BANK CUTTING THE ANSWER`S FRACTION WHERE THIS PAGE ROUNDS' if prec is not None and abs(e_[2] - prec) < 1.0 else 'DIFFERS'))) if e_ else 'NO FIGURE IN THE BANK'
        L.append('  q%d %-9s %s %s %s %-14s %-14s ; events: %s' % (w['k'], w['header'], (w['push'] or 'none before it')[11:19] if w['push'] else 'none before it',
                                                                (w['ask'] or '?')[11:19], (w['end'] or 'UNANSWERED')[11:19], ms(w['from_push']), ms(w['from_q']), agree))
    secs_ = sum((tsf(w['end']) - tsf(w['start'])).total_seconds() for w in W if w['end'])
    stop_s = (ts(STOP[1]) - ts(STOP[0])).total_seconds()
    L += ['  all waits %.2f h (%d s) ; THE STOP on the memory hold %s to %s, %.2f h (%d s), not counted against the ceiling by the author`s word of 07:46:35Z (data/b780_author_words_preseal.txt :5)' % (
        secs_ / 3600.0, secs_, STOP[0][11:19], STOP[1][11:19], stop_s / 3600.0, stop_s)]
    used = hours(OPENING, now) - stop_s / 3600.0
    gh = rd('%s_gate_APTS.txt' % ACT).split(NL)[0]
    gt_ = re.findall(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', gh)
    L += ['## THE CEILING ((R390)(3)): %d hours from the opening row %s, the waits inside them and the stop set apart, ending %s ; at this page %.2f h, within by %.2f h ; the edition of (4) written at %s (data/b780_editions.json), before %s, the hour 2 ; the gate of (6) at %s (the gate bank`s :1), before %s, the hour 4 ; nothing dropped by (3)`s default (data/b780_price.txt, its foot)' % (
        CEILING_H, OPENING, CEILING_END, used, CEILING_H - used, E['at'][11:19], ED_BY_AT[11:19], (gt_[0][11:19] if gt_ else 'NOT READ FROM ITS HEAD'), GATE_BY_AT[11:19]), '']
    runs = []
    for n, r in enumerate(steps, 1):
        if runs and runs[-1][0] == r['phase']:
            runs[-1][2] = n
        else:
            runs.append([r['phase'], n, n])
    L += ['## THE ORDER TAKEN ((3) ; data/b780_misses.txt (3)), by the step rows` phases in their order: %s' % (
        ' ; '.join('%s, %s' % (p, ('row %d' % a) if a == b else 'rows %d-%d' % (a, b)) for p, a, b in runs)), '']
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
        L += ['  ### NO ACT ROOT BANKED (data/b780_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b780_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s): %s' % (w['end'] or 'NONE', w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED']
    L += ['']
    # ### N1-N5
    n1 = E['verdict'] == 'EQUAL' and not E['returned'] and E['head'] == E['comp'] == E['part2'] and E['src_same'] and E['un_same']
    pv = foot('%s_pins.txt' % ACT)
    n2 = len(C['pins']) == 4 and all(x[4].startswith('-> AS THE ROW GIVES IT') for x in C['pins']) and 'DIFFERING 0' in pv
    n3 = c == COUNT10
    other = [g_ for g_ in gates if g_ not in ('%s_gate_APTS.txt' % ACT, '%s_gate_read_APTS.txt' % ACT)]
    n4 = bool(hw) and hw['answer'] == STAY_OUT and bool(hw['end']) and not other and not (safe.get('entries') or {}) and not gated['after'] \
        and (gated['remote'] or '') == GATED_AT and gated['clean']
    actb = [r for b_, r in sorted(allrows.items()) if b_ not in (HOOK_BANK,)]
    hb = allrows.get(HOOK_BANK)
    bad_act = [r for r in actb if r['host'] or r['profile'] or r['ppath'] or r['kinds']]
    rb_ok = all(v in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN') for r in rb for _c, v in r['rows'])
    root_clean = root is None or (HM.count(open(root_p, encoding='utf-8').read()) == 0 and path_forms(open(root_p, encoding='utf-8').read()) == 0)
    n5 = sc is not None and rb_ok and not bad_act and root_clean and not face and not scores and not prev
    L += ['## THE NAVIGATOR`S EXPECTATIONS (ferry :69), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- the composition`s digest %s equal to part 2`s %s, no key returned, its blob at the papers` HEAD the same, its source and the unversioned file unchanged' % (
              'HOLDS' if n1 else 'DOES NOT HOLD', E['comp'][:16], E['part2'][:16]),
          '  (N2) %s -- the four tags each read at its remote as its row gives it (data/b780_pins.txt): %s' % (
              'HOLDS' if n2 else 'DOES NOT HOLD', ' ; '.join('%s %s' % (x[0], x[4]) for x in C['pins'])),
          '  (N3) %s -- (10)`s figures %s ; the count %s' % ('HOLDS' if n3 else 'DOES NOT HOLD', ', '.join('%s %d' % kv for kv in sorted(COUNT10.items())),
                                                          ', '.join('%s %d' % kv for kv in sorted(c.items()))),
          '  (N4) %s -- the edition stays out on the author`s word "%s" at %s ; no other paper put to the gate (other gate banks: %s) ; the gated repository`s entries %d, its remote main %s, b779`s %s, the clone clean %s' % (
              'HOLDS' if n4 else 'DOES NOT HOLD', hw['answer'] if hw else 'NOT FOUND', hw['end'] if hw else 'NOT FOUND', ', '.join(other) or 'NONE',
              len(safe.get('entries') or {}), (gated['remote'] or 'NONE')[:8], GATED_AT[:8], gated['clean']),
          '  (N5) %s -- every commit before this page read back at its remote (%s) ; the act`s banks holding an identifier kind, a host form, the profile name or a profile path: %s ; the hook`s own bank (%s, appended by the hook alone and never staged, data/b780_defects.txt (b)): host %s, profile %s, paths %s ; the act`s root json %s ; no face composed (%s) ; no score reader run (%s) ; no pass in an earlier act`s mode run (%s) ; the closing commit and its row read back in the closing message' % (
              'HOLDS TO THIS PAGE' if n5 else 'DOES NOT HOLD', 'ALL' if rb_ok else 'NOT ALL',
              '; '.join('%s (%s ; host %d, profile %d, paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in bad_act) or 'NONE',
              HOOK_BANK, hb['host'] if hb else '?', hb['profile'] if hb else '?', hb['ppath'] if hb else '?',
              ('host forms %d, profile paths %d' % (HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))) if root else 'NOT YET WRITTEN',
              'no face bank' if not face else ', '.join(os.path.basename(x) for x in face), 'no scores bank' if not scores else ', '.join(os.path.basename(x) for x in scores),
              'no such bank' if not prev else ', '.join(os.path.basename(x) for x in prev)), '']
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b780_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS (data/b780_defects.txt), EACH BY ITS HEAD']
    L += ['  ' + (re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l).group(1) if re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l) else l.strip()[:160]) for l in dfl]
    L += ['## THE EVENTS: (1) to (%s) (data/b780_events.txt) ; the hook`s refusals in its own bank, never staged, %d rows, by kind: %s' % (
        ev[-1] if ev else '0', hk_rows, ', '.join('%s %d' % kv for kv in sorted(hk.items())) or 'NONE')]
    v = '### ### **b780 CLOSED AS A RECORD ACT: COMMITS READ BACK %s ; THE EDITION v7.0 WRITTEN, N1 %s ; N2 %s ; LEDGERS %d, EACH A PREFIX %s ; THE COUNT %s (KEYS %d, [SRC] %d, [MAP] %d, FRAME %d STRUCK %s, [O] %d, [L] %d, [F] %d, CORRIGENDUM %d, [W] %d, PINS %d, EDITION %d) ; THE EDITION STAYS OUT, N4 %s ; N5 %s ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f, THE STOP %.2f APART ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', 'HOLDS' if n1 else 'DOES NOT HOLD', 'HOLDS' if n2 else 'DOES NOT HOLD', len(leds), 'ALL' if all(l[4] for l in leds) else 'NOT ALL',
        'EQUALS (10)`S' if n3 else 'DIFFERS', c['keys'], c['src'], c['map'], c['frame'], struck_n[0] if struck_n else '?', c['o'], c['l'], c['f'], c['corrigendum'], c['w'], c['pins'], c['edition'],
        'HOLDS' if n4 else 'DOES NOT HOLD', 'HOLDS' if n5 else 'DOES NOT HOLD', root['root'][:8] if root else 'NONE',
        'GIVEN' if rootw and rootw[-1]['answer'] else 'NONE', tot_h, tot_w, tot_s, 'WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN')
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
