# -*- coding: utf-8 -*-
"""tools/b788_close.py -- b788, (R398)(2): THE RECORD CLOSE. b786's close tool (tools/b786_close.py, read whole at 05:17Z-05:20Z on
2026-12-09) under this act's name by scratch mk_close788.py ((R398)(2)(o)): its scans carried unchanged in what they read; its page cut to
this act's seven compositions, editions, builder checks and gates, the three questions of (6)(c) (one answered by a word the author typed
after the menu returned none), the five source rows of (4), the three corrigendum lines, the seven entries of [W], the clauses of (2), the
waiting items of (3)(d), the six lists of (6)(d), the two titles and b787's two fact items for The Residue; the count of (8); the
expectations (N1) to (N5); what (9) leaves to the acts after, each by one line. Committed before any run.

(2): "Its close is a record close in the words of (R390)(2), as b786's was, with this act's banks in G-ACTROOT-BANKED's list and
data/b788_closing.txt as its one closing page. It builds no Lean, computes nothing, dispatches nothing and deposits nothing."

What this tool changes from b786's: the transcripts of both sessions read (ba598b90 to the restart, 2d86005d after it); the two questions
of step zero on the restart flag read apart from (6)(c)'s; the joint question's word read from the author-words bank where its menu
returned none; [D]'s words in both forms ("[D] " and "(R396)[D] "); BIBLIOGRAPHY.md read as its old bytes with the two rows of (4)
inserted; the corrigendum read from its text bank (no json); no residue read; the order's lists of (6)(d) and the served json's order lines.

  python -X utf8 -u tools/b788_close.py scans dry|bank
  python -X utf8 -u tools/b788_close.py closing dry|write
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
import b788_worklist as K   # noqa: E402
import b779_gate as GT      # noqa: E402   ### ids_hit, the kinds the gate reads
import b788_keys as KT      # noqa: E402
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b788'
NL = '\n'
PP = K.PP
GATED = K.GATED_DIR
OPENING = '2026-12-09T01:33:14Z'   # ### the opening row, step 1 (relay 848418ea), the ceiling's start ((R398)(3)(a))
CEILING_H = 6
CEILING_END = '2026-12-09T07:33:14Z'
ED_BY, GATE_BY, CLOSE_BY = '2026-12-09T03:33:14Z', '2026-12-09T05:33:14Z', '2026-12-09T06:29:38Z'   # ### (3)(b) and the price table
SCANS = 'b788_close_scans'
CLOSING = 'b788_closing.txt'
ROOT_HEADER = 'Next act'
JOINT_HEADER = 'No-item eds'
STEPZERO_HEADERS = ('(xxi) flag', '(xxi) again')   # ### put 1 and put 2, the restart flag at step zero (data/b788_events.txt (4))
TYPED_AT = '2026-12-09T04:52:02.189Z'   # ### the author's typed word on the joint question, 2d86005d :4489
TYPED_BANK = 'b788_author_words.txt'
HOOK_BANK = 'data/b788_hook_refusals.txt'      # ### the hook's own bank, appended by the hook alone and never staged
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md', 'EMERGING_RESEARCH_PROGRAMMES.md')
LEDGERS_RELAY = ('data/act_roots.txt', 'data/b675_corrigenda.txt')
GATED_AT = '6aee826732578cd0ed70e2e1cffe7d718ad04027'   # ### the gated repository's main at the act's start (b786's last entry; b787 wrote none)
ORDER = ('EPS', 'WSC', 'RES', 'PATHS', 'SMC', 'EE', 'APTS')   # ### (6)'s order
JOINT = ('EPS', 'RES', 'PATHS', 'SMC', 'EE')
WAIT_KEY = dict(EPS='epstein', WSC='which', RES='residue', PATHS='paths', SMC='instructions', EE='exhaustive', APTS='place')
TITLES = {
    'EPS': 'The Control at Discriminant −23 v1.4',
    'WSC': 'Which Structure Confines the Zeros? v3.1.3',
    'RES': 'The Residue of the Riemann Hypothesis v2.7',
    'PATHS': 'Paths to the Critical Line v1.7',
    'SMC': 'The Instructions in the Specification of ξ(s), Stage by Stage v5.2',
    'EE': 'Exhaustive Enumeration v3.3',
    'APTS': 'A Place to Stand v7.3',
}
OTHER_TITLES = {'US': 'The Unconditional Surround v1.4', 'INV': 'Invariance Barriers in Analytic Number Theory v2.4'}
EDITION_NAMES = {
    'EPS': 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_4.md',
    'WSC': 'day1/Which_Structure_Confines_v3_1_3.md',
    'RES': 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_7.md',
    'PATHS': 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_7.md',
    'SMC': 'day1/Seven_Mechanism_Classes_v5_2.md',
    'EE': 'day1/Exhaustive_Enumeration_v3_3.md',
    'APTS': 'day1/A_Place_to_Stand_v7_3.md',
}
# ### the author's word at each gate, by the words the answer must hold, and the disposition it gives: WSC's option; APTS's own words at
# ### 04:30:33Z; the five by the word typed at 04:52:02Z (data/b788_author_words.txt :11-:20)
TYPED_NEEDLE = "all five enter, each in its predecessor's place"
WORDS = {
    'EPS': (TYPED_NEEDLE, 'ENTERS'),
    'WSC': ('Enter v3.1.3 (Recommended)', 'ENTERS'),
    'RES': (TYPED_NEEDLE, 'ENTERS'),
    'PATHS': (TYPED_NEEDLE, 'ENTERS'),
    'SMC': (TYPED_NEEDLE, 'ENTERS'),
    'EE': (TYPED_NEEDLE, 'ENTERS'),
    'APTS': ('Enter v7.3 in the place of v7.2, as option 1 does, with two changes', 'ENTERS'),
}
# ### (8)'s count as the ruling gives it: 106 keys in seven papers; seven compositions, editions, builder checks and gates; the questions of
# ### (6)(c), three (two of one edition, one after the last gate for five), seven editions entered; the five rows of (4); the three
# ### corrigendum lines; the seven entries of [W]; the twelve clauses of (2); the list of (3)(c); the six lists of (6)(d); the two titles;
# ### b787's two fact items for The Residue
COUNT8 = dict(keys=106, compositions=7, editions=7, builder_checks=7, gates=7, items=2, questions=3, entered=7, rows4=5, corrigendum=3,
              w=7, clauses=12, list=1, lists6d=6, titles=2, facts787=2)
ITEMS_WANT = dict(EPS=0, WSC=1, RES=0, PATHS=0, SMC=0, EE=0, APTS=1)   # ### each read's "## THE ITEMS: N"
# ### (R396)(2)(a) to (h), (R397)(2)(l) and (m) and (R398)(2)(n) and (o), each with the step at which it was used or the words NOT USED
CLAUSES = (
    ('a', 'THE FOUR RUNS', 'USED at step 4 (relay d621e5ef): amendment row 1, the pass in the previous act`s mode, the post-push suite, the mirror '
          'and the Project set moved to the deposit act ; data/b788_remote_heads.txt read in the post-push suite`s place (below)'),
    ('b', 'THE RELAY`S LATER PUSHES', 'NOT USED AS A DELETE: at each later push the stage branch (push-b788-preroot at the relay and the papers, '
          'push-b788-safe in the gated clone) was moved forward to HEAD by the one-call tool`s forward, an ancestor of HEAD, no branch deleted ; each push an event'),
    ('c', 'THE ARMS FOLLOW THE WORDS', 'NOT USED: no amendment row after row 1 and no standing repair added at any answer, so no arm was set again ; '
          'a record close takes no lock'),
    ('d', 'PROBE OUTPUT', 'BROKEN at the question after the last gate: the builder`s second run for the five editions with no item banked in the relay '
          '(data/b788_builder_check_joint_<paper>.txt), committed at 859d075e and pushed, where b786 kept the like run in the scratch folder by this '
          'clause (data/b788_defects.txt (n)) ; no probe of the act module'),
    ('e', 'BEFORE THE LOCK', 'IN PART: a record close takes no lock ; the push check read CLEAR before each push sent ; it refused twice and nothing '
          'was pushed at either: a pushed bank rewritten at step zero (03:01:05Z, data/b788_events.txt (18)) and an uncommitted step row (05:07Z)'),
    ('f', 'A ROW APPENDED AFTER THE SEAL', 'NOT USED: a record close takes no seal ; every row of the events and defects banks carries its actor and '
          'its tag in the counter`s form, counted on this page'),
    ('g', 'A REFUSAL AT THE CLOSE', 'NOT USED to this page: no tool refused a step of the close'),
    ('h', 'THE HOST`S RESTART FLAG', 'USED at step zero: the flag read set at 01:37:01Z after the opening row, the record route refused, put 1 and put 2 '
          'answered and the machine restarted on the author`s word, the act going on in session 2d86005d (data/b788_events.txt (4) to (6)) ; read at '
          'every route and commit after it, never set'),
    ('l', 'THE PAPERS` COMMITS', 'USED: the papers` commits of Components 2, 1 and 4 each pushed and read back at the end of its component (cacdbf04 '
          'at 03:16:05Z, c6d97cdc at Component 1`s end, 2fd8539f at 05:15:33Z), each push`s step row committed before it'),
    ('m', 'AFTER A SUMMARY', 'BROKEN THREE TIMES: reads before the chain read after the summaries of 02:52:35Z and 03:30:10Z, and writes before it '
          'after that of 04:55:20Z (data/b788_defects.txt (d), (g), (l)) ; kept after the summary of 03:56:47Z'),
    ('n', 'THE DELETE, NAMED', 'NOT USED: no branch deleted at this act ; the stage branches moved forward by the one-call tool'),
    ('o', 'THE TOOLS OF b786', 'USED: the keys, waiting-items, sources, ledgers, registry, gate, reference, entry, served and close tools, each b786`s, '
          'and b787`s remote-heads reader, under this act`s name, counts set to seven papers and 106 keys, each committed before its run'),
)
# ### the lines each read lists for the monograph's next edition: (paper, the read's line, the line in one clause)
MONOGRAPH = (
    ('APTS', 60, 'the Status lines b786`s gates carried, each standing by (5)(d) and none served by a key: K4 beside Paths §1 (`ch_iff_rh`), I2 '
                 'beside Paths S1, T9 beside Paths R9, S3a beside Paths N4 and the Residue`s T4, T8 beside Paths R10 (`none_produce`), T10 beside '
                 'The Third Identity Element`s I3b'),
)
# ### (6)(d): the lines the order's reading returns and block [O]'s list leaves out, unclassed, carried to the navigator's seat by line number
UNCLASSED = {'RES': (150, 223, 229, 326, 327), 'PATHS': (379, 401), 'APTS': (41, 1405, 1460, 2069, 2278, 2292)}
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


# ### ------------------------------------------------------------------ THE SCANS (b784's, this act's names)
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
    L = ['%s -- (R398)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b788_close.py scans)' % (ACT, utc()), '',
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
    r = subprocess.run(['git', '-C', repo, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True, text=True, encoding='utf-8', errors='replace')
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
    after = gout(GATED, 'rev-list', '--reverse', '%s..HEAD' % GATED_AT).split()
    grows = []
    for c in after:
        rc = subprocess.run(['git', '-C', GATED, 'merge-base', '--is-ancestor', c, grm], capture_output=True).returncode if grm else 1
        grows.append((c, 'AT THE REMOTE MAIN' if c == grm else ('AN ANCESTOR OF THE REMOTE MAIN' if rc == 0 else 'NOT AT THE REMOTE')))
    gated = dict(remote=grm, how=ghow, head=gout(GATED, 'rev-parse', 'HEAD'), branch=gout(GATED, 'rev-parse', '--abbrev-ref', 'HEAD'),
                 clean=gout(GATED, 'status', '--porcelain') == '', after=after, rows=grows,
                 tree=gout(GATED, 'ls-tree', '--name-only', grm or 'HEAD').split(NL))
    return out, gated


def editions():
    e = jl('%s_editions.json' % ACT)
    byed = dict((p['edition'], p) for p in e['papers'])
    out = []
    for k in ORDER:
        p = byed.get(EDITION_NAMES[k])
        if p is None:
            out.append(dict(key=k, edition=EDITION_NAMES[k], missing=True))
            continue
        ed, src = p['edition'], p['source']
        rc, b, _e = git(PP, 'show', 'HEAD:%s' % ed)
        first = gout(PP, 'log', '--reverse', '--format=%H', '%s..HEAD' % K.PRE_PP, '--', ed).split()
        at_first = git(PP, 'show', '%s:%s' % (first[0], ed))[1] if first else b''
        s0, s1 = git(PP, 'show', '%s:%s' % (K.PRE_PP, src))[1], git(PP, 'show', 'HEAD:%s' % src)[1]
        unv = re.sub(r'_v\d+(?:_\d+)*\.md$', '.md', src)
        u0 = git(PP, 'show', '%s:%s' % (K.PRE_PP, unv))
        if u0[0] == 0 and unv != src:
            unv_state = 'UNCHANGED' if u0[1] == git(PP, 'show', 'HEAD:%s' % unv)[1] else 'CHANGED'
        else:
            unv_state = 'NONE AT THE ACT`S START'
        returned = [str(x) for x in (p.get('returned') or []) + (p.get('returned_d') or []) + (p.get('returned_b') or []) + (p.get('full_returned') or [])]
        s_keys = [r['id'] for r in p['rows'] if r['id'].startswith('S-')]
        out.append(dict(key=k, edition=ed, source=src, keys=p['keys'], part2=p['want_sha'], comp=p['comp_sha'], bytes=p['comp_bytes'], lines=p['comp_lines'],
                        verdict=p['verdict'], returned=returned, read_back=p.get('read_back'), version_ok=p.get('version_ok'), s_keys=s_keys,
                        head=sha(b) if rc == 0 else None, commits=first, unaltered=bool(first) and len(first) == 1 and b == at_first,
                        src_same=bool(s0) and s0 == s1, unv=unv, unv_state=unv_state, rows=p['rows'], missing=False))
    return e, out


def ledgers():
    out = []
    lj = jl('%s_ledgers.json' % ACT)
    bib_rows = [x for x in lj['lines'] if x['file'] == 'BIBLIOGRAPHY.md']
    for f in LEDGERS_PP:
        old = git(PP, 'show', '%s:%s' % (K.PRE_PP, f))[1]
        new = git(PP, 'show', 'HEAD:%s' % f)[1]
        pre = new.startswith(old) and len(new) >= len(old)
        how = 'A PREFIX' if pre else 'NOT A PREFIX'
        if not pre and f == 'BIBLIOGRAPHY.md' and bib_rows:
            nl_ = new.split(b'\n')
            ix = set(x['line'] - 1 for x in bib_rows)
            okr = all(0 <= x['line'] - 1 < len(nl_) and sha(nl_[x['line'] - 1]) == x['sha256'] for x in bib_rows)
            if okr and b'\n'.join(l_ for j_, l_ in enumerate(nl_) if j_ not in ix) == old:
                pre, how = True, 'THE OLD BYTES WITH %d ROWS INSERTED AT %s, THE ROWS OF (4) (data/b788_ledgers.json)' % (
                    len(ix), ', '.join(':%d' % (j_ + 1) for j_ in sorted(ix)))
        out.append(('PLACE-papers', f, len(old), len(new), pre, new.count(b'\n') - old.count(b'\n'), how))
    for f in LEDGERS_RELAY:
        old = git(RELAY, 'show', '%s:%s' % (K.PRE_RELAY, f))[1]
        new = open(os.path.join(RELAY, *f.split('/')), 'rb').read()
        pre = new.startswith(old) and len(new) >= len(old)
        out.append(('relay', f, len(old), len(new), pre, new.count(b'\n') - old.count(b'\n'), 'A PREFIX' if pre else 'NOT A PREFIX'))
    return out


def pp_changes():
    st = gout(PP, 'diff', '--name-status', K.PRE_PP, 'HEAD').split(NL)
    return [l.split('\t') for l in st if l.strip()]


# ### ------------------------------------------------------------------ THE TRANSCRIPT'S QUESTIONS AND ANSWERS (b784's)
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
                        calls[b.get('id')] = (t_, (qs[0].get('question') or '') if qs else '', qs[0].get('header') if qs else None)
                    elif b.get('type') == 'tool_result' and b.get('tool_use_id') in calls:
                        a_t, q, h = calls.pop(b['tool_use_id'])
                        done.add(b['tool_use_id'])
                        tur = o.get('toolUseResult')
                        ans = tur.get('answers') if isinstance(tur, dict) else None
                        out.append(dict(ask=a_t, end=t_, question=q, header=h, answers=ans if isinstance(ans, dict) else {}))
    # ### a question asked and not yet answered (the root's, while this page is dry) printed with no end
    out += [dict(ask=a_t, end=None, question=q, header=h, answers={}) for a_t, q, h in calls.values()]
    return out


def typed_word():
    # ### the author's typed word on the joint question, whole, its line breaks read as spaces (data/b788_author_words.txt :13-:20)
    L_ = rd(TYPED_BANK).split(NL)
    i = [j for j, l in enumerate(L_) if l.startswith("---- THE AUTHOR'S WORD ON THE JOINT QUESTION")]
    if len(i) != 1:
        return None
    body = []
    for l in L_[i[0] + 1:]:
        if not l.strip():
            break
        body.append(l.strip())
    return ' '.join(body)


def puts():
    out = []
    for p in sorted(glob.glob(os.path.join(D, '%s_put_*.json' % ACT)), key=lambda x: int(re.search(r'_put_(\d+)\.json$', x).group(1))):
        out.append((int(re.search(r'_put_(\d+)\.json$', p).group(1)), json.load(io.open(p, encoding='utf-8'))))
    return out


def push_captures():
    t = rd('%s_relay_push-b788-preroot_push_out.txt' % ACT)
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
        typed = False
        if q['header'] == JOINT_HEADER and not ans and ask:
            ans, end, typed = typed_word(), TYPED_AT, True
        fq = secs(ask, end) if (ask and end) else None
        keys = list(JOINT) if q['header'] == JOINT_HEADER else ([] if q['header'] in (ROOT_HEADER,) + STEPZERO_HEADERS else [q['header'].split()[0]])
        out.append(dict(k=k, header=q['header'], keys=keys, put=j['at'], ask=ask, push=push, last_row=last, start=(ask or j['at']), end=end,
                        wait=fq, answer=ans, asked=len(hits), typed=typed))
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


def items_of(k):
    # ### the read's own "## THE ITEMS: N -- ..." line and its continuation lines ("##     ..."), whole
    n = '%s_gate_read_%s.txt' % (ACT, k)
    if not os.path.isfile(os.path.join(D, n)):
        return None, None, ''
    gr = rd(n).split(NL)
    il = [i for i, l in enumerate(gr) if re.match(r'^## THE ITEMS: (\d+)\b', l)]
    if len(il) != 1:
        return None, None, 'THE READ HOLDS %d LINES "## THE ITEMS: N"' % len(il)
    i = il[0]
    txt = [gr[i][3:]]
    j = i + 1
    while j < len(gr) and gr[j].startswith('##     '):
        txt.append(gr[j][7:])
        j += 1
    return int(re.match(r'^## THE ITEMS: (\d+)\b', gr[i]).group(1)), i + 1, ' '.join(t.strip() for t in txt)


def cited(rx):
    out = []
    for k in ORDER:
        n = '%s_gate_read_%s.txt' % (ACT, k)
        if not os.path.isfile(os.path.join(D, n)):
            continue
        for i, l in enumerate(rd(n).split(NL), 1):
            if re.search(rx, l) and not l.startswith('#'):
                out.append((k, n, i, l.strip()))
    return out


def monograph_lines():
    out = []
    for k, ln, words in MONOGRAPH:
        gr = rd('%s_gate_read_%s.txt' % (ACT, k)).split(NL)
        here = ' '.join(gr[ln - 1:ln + 1]) if 0 < ln <= len(gr) else ''
        out.append((k, ln, words, 'monograph' in here.lower()))
    return out


def residue_lines():
    # ### data/b788_residue_read.txt: each entry "  :<line> ... CARRIED|BORNE OUT -- ..." under its paper's head "## <title> -- N: ..."
    out = []
    paper = None
    for i, l in enumerate(rd('%s_residue_read.txt' % ACT).split(NL), 1):
        m = re.match(r'^## (.+?) -- \d+: ', l)
        if m:
            paper = m.group(1)
            continue
        m = re.match(r'^  ((?:ERRATA )?:\d+(?: :\d+)*) (CARRIED|BORNE OUT) -- (.*)$', l)
        if m and paper:
            out.append((paper, i, m.group(1), m.group(2), m.group(3).strip()))
    return out


def count8(ED):
    keys = [(x['key'], r['id'], r['kind'], r['verdict'] + ((' at :%s' % r['line']) if r.get('line') not in (None, '', '-') else ''))
            for x in ED if not x['missing'] for r in x['rows']]
    checks = []
    for k in ORDER:
        n = '%s_builder_check_%s.txt' % (ACT, k)
        p = os.path.join(D, n)
        checks.append((k, first_ts(rd(n).split(NL)[0]) if os.path.isfile(p) else None, foot(n)))
    gates = []
    for k in ORDER:
        n_read, ln, txt = items_of(k)
        gh = rd('%s_gate_%s.txt' % (ACT, k)).split(NL)[0] if os.path.isfile(os.path.join(D, '%s_gate_%s.txt' % (ACT, k))) else ''
        gates.append(dict(key=k, n_read=n_read, line=ln, text=txt, gate_at=first_ts(gh)))
    led = []
    lj = jl('%s_ledgers.json' % ACT)
    for x in lj['lines']:
        L_ = git(PP, 'show', 'HEAD:%s' % x['file'])[1].decode('utf-8').split(NL)
        line = L_[x['line'] - 1] if 0 < x['line'] <= len(L_) else ''
        led.append((x['key'], x['file'], x['line'], sha(line.encode('utf-8')) == x['sha256']))
    sj = jl('%s_sources.json' % ACT)
    rows4 = [(r['row'], 'ENTERED as a second row under `%s` at BIBLIOGRAPHY.md :%d' % (r['key'], r['bib_line'])) for r in sj['rows']]
    nf = re.findall(r'^  (SR-\d+) \| NOT FOUND', rd('%s_sources.txt' % ACT), re.M)
    rows4 += [(r, 'NOT FOUND, CARRIED by one line below (data/b788_sources.txt ; its json`s carried list names %s)' % (', '.join(sj['carried']) or 'none'))
              for r in nf]
    sv = jl('%s_served.json' % ACT) if os.path.isfile(os.path.join(D, '%s_served.json' % ACT)) else None
    served = []
    if sv:
        L_ = git(PP, 'show', 'HEAD:OPEN_TRAILS.md')[1].decode('utf-8').split(NL)
        for x in sv['lines']:
            line = L_[x['line'] - 1] if 0 < x['line'] <= len(L_) else ''
            served.append((x['paper'], x['item'], x['keys'], x['line'], sha(line.encode('utf-8')) == x['sha256']))
    cj = None
    corr = [(m_.group(1), i_) for i_, l_ in enumerate(rd('%s_corrigendum.txt' % ACT).split(NL), 1) for m_ in [re.match(r'^  \((c[pqr])\) ', l_)] if m_]
    aw = rd('%s_author_words.txt' % ACT).split(NL)
    w = [(i, l.strip()) for i, l in enumerate(aw, 1) if l.startswith('[W')]
    wj = jl('%s_waiting.json' % ACT)
    wait = []
    for k in ORDER:
        P = wj['papers'][WAIT_KEY[k]]
        its = P['items']
        dis = [(it.get('disposition') or '') for it in its]
        wait.append(dict(key=k, n=len(its), served=sum(1 for d in dis if d.startswith('SERVED BY KEY')),
                         d=sum(1 for d in dis if d.startswith(('[D] ', '(R396)[D] '))), carried=sum(1 for d in dis if d == 'CARRIED'),
                         closed=len(P['closed']), residue=len(P['residue']),
                         carried_lines=[('O' if it['file'] == 'OPEN_TRAILS.md' else 'E', it['line']) for it in its if it.get('disposition') == 'CARRIED'],
                         d_lines=[(re.sub(r'^(?:\(R396\))?\[D\] ', '', it.get('disposition')), 'O' if it['file'] == 'OPEN_TRAILS.md' else 'E', it['line']) for it in its
                                  if (it.get('disposition') or '').startswith(('[D] ', '(R396)[D] '))]))
    return dict(keys=keys, checks=checks, gates=gates, led=led, rows4=rows4, served=served, sv=sv, corr=corr, cj=cj, w=w, wait=wait, wj=wj)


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
    EJ, ED = editions()
    leds = ledgers()
    chg = pp_changes()
    W, A = waits()
    C = count8(ED)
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
        if len(c_) > 2 and re.match(r'^\d{4}-\d\d-\d\dT', c_[0]):
            hk[c_[1].strip()] = hk.get(c_[1].strip(), 0) + 1
    hk_rows = len([l for l in hraw if l.strip()])
    now = utc()
    gate_banks = sorted(os.path.basename(p) for p in glob.glob(os.path.join(D, '%s_gate_*.txt' % ACT)))
    safe = jl('%s_safe.json' % ACT)
    rootq = [(k, j) for k, j in puts() if j['questions'][0]['header'] == ROOT_HEADER]
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    gw = {}
    for w in W:
        for k in w['keys']:
            gw[k] = w
    rh = foot('%s_remote_heads.txt' % ACT)
    L = ['%s -- THE CLOSING RECORD, UNDER (R398): SEVEN PAPERS INSIDE THE GATED REPOSITORY TAKE THE EDITIONS THE GATES OF b786 CALLED FOR, BY 106 KEYS, EACH CHECKED BY THE LEAN MAP BUILDER, PUT TO THE GATE AND TO THE AUTHOR; FIVE SOURCE ROWS; THE ORDER ON THE STANDING READ AT ITS PAPERS; A RECORD CLOSE; STAGE ONE (%s; tools/b788_close.py closing)' % (ACT, now), '']
    L += ['### (R398)(2): a record close in the words of (R390)(2), as b786`s was. It builds no Lean, computes nothing, dispatches nothing and deposits',
          '### nothing. The commits read back at each remote; each composition against part 2`s digest and each edition`s blob at the papers` HEAD; each',
          '### ledger`s old bytes a prefix of its new (BIBLIOGRAPHY.md`s with the two rows of (4) inserted); the address, ferry and identifier scans over',
          '### every commit and bank; the count of (8) with each item`s disposition; the hours by step with the waits apart; the root`s answer.',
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
    ent = [(k, safe['entries'][k]) for k in ORDER if k in safe['entries']]
    L += ['  Leveled-Foundations-Safe (private): the remote main %s (%s), the clone`s HEAD %s on %s, clean %s ; commits after the act`s start %s: %d, read back at the remote %d, not at the remote %s ; the entries` commits %s (data/b788_safe.json)' % (
        (gated['remote'] or 'NONE')[:8], gated['how'], gated['head'][:8], gated['branch'], gated['clean'], GATED_AT[:8], len(gated['after']),
        len(gated['after']) - len(gnat), ', '.join(c[:8] for c in gnat) or 'NONE', ', '.join('%s %s' % (k, e_['commit']['sha'][:8]) for k, e_ in ent))]
    L += ['      %s %s' % (c[:8], v) for c, v in gated['rows']]
    L += ['  (2)(a): the remote heads in the post-push suite`s place (data/b788_remote_heads.txt): %s' % rh,
          '  the commits after this page (the closing commit and its step row) are pushed after it and read back in the closing message', '']
    # ### (1)
    L += ['## (1): b787 AT ITS WEIGHT AND THE CORRIGENDUM (data/b788_corrigendum.txt ; data/b788_events.txt (16))',
          '  the corrigendum bank`s foot: %s' % foot('%s_corrigendum.txt' % ACT),
          '  the corrigendum lines (cp) to (cr), each entered in this act`s corrigendum bank and each open to the author`s strike: %s' % (
              ' ; '.join('(%s) at the bank :%d' % (a_, i_) for a_, i_ in C['corr'])),
          '  b787`s two fact items for The Residue of the Riemann Hypothesis (OPEN_TRAILS :20808, :20810), each served by its keys with its closing line under (3)(d) below', '']
    L += ['## (4): THE SOURCE ROWS [SR-4] TO [SR-8] (data/b788_sources.txt, .json ; data/b788_ledgers.txt, .json)']
    L += ['  [%s] %s' % r_ for r_ in C['rows4']]
    L += ['  the ledger lines at the papers` HEAD: %s' % ' ; '.join('%s %s :%d %s' % (x[0], x[1], x[2], 'EQUAL TO THE BANK' if x[3] else 'DIFFERS FROM THE BANK') for x in C['led']),
          '  the ledgers tool`s foot: %s' % foot('%s_ledgers.txt' % ACT), '']
    # ### (5), (6)
    L += ['## (5): THE SEVEN COMPOSITIONS AND EDITIONS, BY (6)`S ORDER (data/b788_editions.json, written %s ; the REGISTRY blocks, data/b788_registry.json)' % EJ['at']]
    for x in ED:
        if x['missing']:
            L.append('  %-5s %s: NOT IN THE EDITIONS BANK' % (x['key'], x['edition']))
            continue
        L.append('  %-5s %s: keys %d (Status-cell keys of (5)(d) %d) ; part 2 %s ; the composition %s, %s bytes, %s lines, %s ; returned %s ; read back %s ; version keys %s' % (
            x['key'], x['edition'], x['keys'], len(x['s_keys']), x['part2'][:16], x['comp'][:16], format(x['bytes'], ','), x['lines'],
            'EQUAL' if x['comp'] == x['part2'] and x['verdict'] == 'EQUAL' else 'DIFFERS', ', '.join(x['returned']) or 'NONE', x['read_back'], 'OK' if x['version_ok'] else 'NOT OK'))
        L.append('        at HEAD %s ; written by %s, unaltered since %s ; its source %s %s ; its unversioned file %s %s' % (
            'EQUAL' if x['head'] == x['comp'] else 'DIFFERS', ', '.join(c[:8] for c in x['commits']) or 'NONE', x['unaltered'],
            x['source'].split('/')[-1], 'AT THE ACT`S START BYTES' if x['src_same'] else 'CHANGED OR ABSENT', x['unv'].split('/')[-1], x['unv_state']))
    L += ['  (5), the keys tool`s foot (data/b788_editions.txt): %s' % foot('%s_editions.txt' % ACT),
          '  (5)(f), the REGISTRY blocks: %s' % ' ; '.join('[%d] %s at REGISTRY :%s, %s, keys %d' % (b_['n'], b_['id'], b_['row'], b_['version'], b_['keys']) for b_ in jl('%s_registry.json' % ACT)['blocks']),
          '  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join(' '.join(x) for x in chg)), '']
    # ### (3)(d)
    L += ['## (3)(d): THE WAITING ITEMS BY PAPER (data/b788_waiting.txt by tools/b788_waiting.py ; the served lines, data/b788_served.txt)']
    for x in C['wait']:
        L.append('  %-5s items %d: served by a key %d, worded by [D] %d, carried %d ; set apart on a closing word %d ; residue %d' % (
            x['key'], x['n'], x['served'], x['d'], x['carried'], x['closed'], x['residue']))
    tot = dict((f_, sum(x[f_] for x in C['wait'])) for f_ in ('n', 'served', 'd', 'carried', 'closed', 'residue'))
    L.append('  all: items %d, served %d, [D] %d, carried %d ; set apart %d ; residue %d' % (tot['n'], tot['served'], tot['d'], tot['carried'], tot['closed'], tot['residue']))
    L.append('  THE SERVED LINES AND THE ORDER LINES OF (6)(d), one closing line each at OPEN_TRAILS (data/b788_served.txt, its foot: %s): %s' % (
        foot('%s_served.txt' % ACT), ' ; '.join('%s :%d %s -> :%d %s' % (p_, i_, k_, l_, 'EQUAL TO THE BANK' if e_ else 'DIFFERS') for p_, i_, k_, l_, e_ in C['served']) or 'NONE'))
    L.append('  THE LINES [D] WORDS, printed with [D]`s word for the author to strike or carry, no closing line written for them at this act ((3)(d)):')
    for x in C['wait']:
        if x['d_lines']:
            byw = {}
            for wd, f_, l_ in x['d_lines']:
                byw.setdefault(wd, []).append('%s :%d' % (f_, l_))
            L.append('    %-5s %s' % (x['key'], ' ; '.join('%s: %s' % (wd, ', '.join(v_)) for wd, v_ in sorted(byw.items()))))
    L += ['']
    # ### (6)(d), the two titles, b787's two fact items
    od = [k_ for k_ in ('EPS', 'RES', 'PATHS', 'APTS') if os.path.isfile(os.path.join(D, '%s_order_list_%s.txt' % (ACT, k_)))]
    ob_ = os.path.isfile(os.path.join(D, '%s_order_O_US_INV.txt' % ACT))
    L += ['## (6)(d): THE ORDER W-ORD-STANDING-IN-ONE-PLACE, READ AT ITS FOUR PAPERS OF THIS ACT AND BANKED FOR TWO (data/b788_order_list_<paper>.txt ; data/b788_order_O_US_INV.txt ; data/b788_order_readings.txt)']
    L += ['  %-5s %s' % (k_, foot('%s_order_list_%s.txt' % (ACT, k_))) for k_ in od]
    L += ['  US, INV: %s' % foot('%s_order_O_US_INV.txt' % ACT),
          '  which reading gives block [O]: %s' % foot('%s_order_readings.txt' % ACT),
          '  the author`s word on the lists: at A Place to Stand in the author`s own words (04:30:33Z), the condition not declared met and its six lines carried unclassed to the navigator`s seat by line number ; at the control paper, its list at [O]`s classes, met ; at The Residue and Paths not declared met, their lines carried the same way, as the joint question`s options gave it and the author`s typed word took (04:52:02Z)',
          '  the order lines at OPEN_TRAILS: %s' % (' ; '.join('%s -> :%d %s' % (p_, l_, 'EQUAL TO THE BANK' if e_ else 'DIFFERS') for p_, i_, k_, l_, e_ in C['served'] if k_ == 'ORDER') or 'NONE'), '']
    rj = jl('%s_registry.json' % ACT)
    L += ['## (5)(i): THE TWO TITLES, EACH WITH ITS REGISTRY BLOCK AND ITS ROW IN THE LAYER OF RATIFIED TITLES (data/b788_registry.txt, .json ; [W7])']
    for t_ in rj['titles']:
        bl = [b_ for b_ in rj['blocks'] if b_['edition'] == t_['edition']]
        L.append('  %s (%s): "%s" ; its block %s ; the layer`s row resting on [W7]' % (
            t_['edition'].split('/')[-1], t_['id'], t_['title'], ('[%d] at REGISTRY :%s' % (bl[0]['n'], bl[0]['row'])) if bl else 'NONE'))
    L += ['  the registry tool`s foot: %s' % rj['verdict'], '']
    f787 = [x for x in C['served'] if x[1] in (20808, 20810)]
    # ### ledgers
    L += ['## (13): THE LEDGERS, NO DATED LINE REWRITTEN (the papers` from %s to HEAD, the relay`s from %s to the working file)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-34s %10d to %10d bytes ; lines added %d ; %s' % (l[0], l[1], l[2], l[3], l[5], l[6]) for l in leds]
    L += ['']
    # ### scans
    L += ['## (2), N5: THE SCANS',
          '  the per-commit scans (data/b788_address_scan_commits.txt): %d rows, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the gated repository: seven entries of (6) (data/b788_safe.txt, its foot): %s' % foot('%s_safe.txt' % ACT),
          '  the ferry and identifier scans over every bank (data/b788_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
          '  the same scans over the %d banks written or changed since that bank: ferry hits %d ; identifier kinds %d banks ; host forms %d ; profile name %d ; profile paths %d%s' % (
              len(arows), len(ahits), sum(1 for r in arows if r['kinds']), sum(r['host'] for r in arows), sum(r['profile'] for r in arows),
              sum(r['ppath'] for r in arows), (' -- ' + '; '.join('%s :%d col %d %s' % h for h in ahits)) if ahits else '')]
    allrows = dict((r['bank'], r) for r in (sc['rows'] if sc else []))
    allrows.update(dict((r['bank'], r) for r in arows))
    fb = [r for b_, r in sorted(allrows.items()) if flagged(r)]
    L += ['  the banks holding an identifier kind, a host form, the profile name or a profile path, by bank, no form printed: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in fb) if fb else 'NONE'), '']
    # ### the count of (8)
    nitems = sum(g['n_read'] or 0 for g in C['gates'])
    gate_w = [w for w in W if w['header'] != ROOT_HEADER and w['header'] not in STEPZERO_HEADERS]
    answered = [w for w in gate_w if w['answer']]
    entered = [k for k in ORDER if k in safe['entries'] and safe['entries'][k]['readback'].get('as_wanted') and safe['entries'][k]['stage']['name'] in gated['tree']]
    c = dict(keys=len(C['keys']), compositions=len([x for x in ED if not x['missing'] and x['comp'] == x['part2'] and x['verdict'] == 'EQUAL']),
             editions=len([x for x in ED if not x['missing'] and x['head'] == x['comp']]),
             builder_checks=len([x for x in C['checks'] if 'THE EDITION REFUSED 0' in x[2]]), gates=len([g for g in C['gates'] if g['n_read'] is not None]),
             items=nitems, questions=len(answered), entered=len(entered), rows4=len(C['rows4']), corrigendum=len(C['corr']), w=len(C['w']),
             clauses=len(CLAUSES), list=1 if os.path.isfile(os.path.join(D, '%s_writes_after_lock.txt' % ACT)) else 0,
             lists6d=len(od) + (2 if ob_ else 0), titles=len(rj['titles']), facts787=len([x for x in f787 if x[4]]))
    count_ok = c == COUNT8
    L += ['## (8) THE COUNT, ONE DISPOSITION EACH, NONE SILENT: keys %d ; compositions %d ; editions %d ; builder checks %d ; gates %d, with %d items ; questions answered %d, entering %d editions ; the rows of (4) %d ; corrigendum lines %d ; entries of [W] %d ; clauses of (2) %d ; the list of (3)(c) %d ; the lists of (6)(d) %d ; the titles %d ; b787`s fact items with their closing lines %d ; the waiting items by paper under (3)(d) above -- %s (8)`S' % (
        c['keys'], c['compositions'], c['editions'], c['builder_checks'], c['gates'], c['items'], c['questions'], c['entered'], c['rows4'], c['corrigendum'], c['w'],
        c['clauses'], c['list'], c['lists6d'], c['titles'], c['facts787'], 'EQUALS' if count_ok else 'DIFFERS FROM')]
    L += ['### (a) THE 106 KEYS OF PART 2 IN SEVEN PAPERS (data/b788_editions.json) -- paper | key | kind | disposition (at the line of the composition it applies at)']
    L += ['  %-5s %-12s %-14s %s' % k for k in C['keys']]
    L += ['### (b) THE SEVEN COMPOSITIONS against part 2`s digests, and (c) THE SEVEN EDITIONS: under (5) above, each WRITTEN as a new file beside its source']
    L += ['### (d) THE SEVEN BUILDER CHECKS OF (6)(a), EACH BEFORE ITS QUESTION (data/b788_builder_check_<paper>.txt, its run time and its foot)']
    L += ['  %-5s %s %s' % (k, (t_ or '?')[11:19], f_) for k, t_, f_ in C['checks']]
    L += ['  the five editions with no item checked again over the clone as it stood after the last gate`s entry (3a732624), each banked in the relay against (2)(d) (data/b788_defects.txt (n)): %s' % (
        ' ; '.join('%s %s' % (k_, foot('%s_builder_check_joint_%s.txt' % (ACT, k_))) for k_ in JOINT))]
    L += ['### (e) THE SEVEN GATES OF (6)(b), EACH WITH ITS ITEMS, the read`s own "## THE ITEMS: N" line whole (data/b788_gate_<paper>.txt ; the seat`s read data/b788_gate_read_<paper>.txt)']
    for g in C['gates']:
        L.append('  %-5s the gate bank at %s ; THE ITEMS %s (the read :%s ; wanted %d, %s): %s' % (
            g['key'], (g['gate_at'] or '?')[11:19], g['n_read'], g['line'] or '?', ITEMS_WANT[g['key']], 'EQUAL' if g['n_read'] == ITEMS_WANT[g['key']] else 'DIFFERS', g['text']))
    L += ['### (f) THE QUESTIONS OF (6)(c) AND THEIR ANSWERS (data/b788_put_<n>.json ; data/b788_author_answers.txt ; the transcript`s answer record), each edition with its time and the disposition the word gives']
    for k in ORDER:
        w = gw.get(k)
        want, disp = WORDS[k]
        ok = bool(w and w['answer'] and want in w['answer'])
        L.append('  %-5s q%s (%s) put %s, asked %s, answered %s ; the wait %s from the question (the relay pushed at %s, after its last row at %s) ; %s on the author`s word %s' % (
            k, w['k'] if w else '?', w['header'] if w else '?', (w['put'] if w else '?')[11:19], ((w['ask'] or '?') if w else '?')[11:19],
            ((w['end'] or 'UNANSWERED') if w else '?')[11:19], ms(w['wait']) if w else '-', ((w['push'][11:19] if w['push'] else 'NONE') if w else '?'),
            ((w['last_row'] or 'none') if w else '?')[11:19], disp if ok else 'THE WORD NOT AS THIS TOOL READS IT', 'READ' if ok else 'NOT READ'))
        L.append('        THE ANSWER%s: "%s"' % ((' (TYPED AS A MESSAGE AT %s, THE MENU REJECTED AT ITS CALL AND RETURNING NONE ; data/b788_author_words.txt :11-:20)' % TYPED_AT[11:19]) if (w and w.get('typed')) else '',
                                                (w['answer'] if w else None) or 'NONE'))
        e_ = safe['entries'].get(k)
        if disp == 'ENTERS' and e_:
            pin = e_['readback'].get('papers_inside') or []
            L.append('        ENTERED: the commit %s at %s (its parent %s), the maps rebuilt by the builders (%s), read back at %s: the remote main %s, equal %s, %d papers inside, private %s, as wanted %s ; the name in the gated tree now %s' % (
                e_['commit']['sha'][:8], e_['commit']['at'], e_['commit']['parent'][:8], ' ; '.join('%s exit %s' % (b_['builder'], b_['rc']) for b_ in e_['stage'].get('builders') or []),
                e_['readback']['at'], (e_['readback'].get('remote_main') or '?')[:8], e_['readback'].get('equal'), len(pin), e_['readback'].get('private'),
                e_['readback'].get('as_wanted'), 'YES' if e_['stage']['name'] in gated['tree'] else 'NO'))
        else:
            L.append('        ### NO ENTRY READ FOR AN EDITION THE WORD ENTERS')
    L += ['### (g) THE FIVE ROWS OF (4): under (4) above ; (h) THE THREE CORRIGENDUM LINES (cp) TO (cr): under (1) above, each entered and open to the author`s strike']
    L += ['### (i) THE SEVEN ENTRIES OF [W] (data/b788_author_words.txt, banked at 01:32:01Z before any clause resting on one): the entry, whole']
    L += ['  :%d %s' % (i_, short(t_, 300)) for i_, t_ in C['w']]
    L += ['### (j) THE CLAUSES (2)(a) TO (2)(h), (l), (m), (n) AND (o), EACH WITH THE STEP AT WHICH IT WAS USED OR THE WORDS NOT USED']
    L += ['  (%s) %s: %s' % cl_ for cl_ in CLAUSES]
    L += ['### (k) THE LIST OF (3)(c): data/b788_writes_after_lock.txt, %s ; a record close takes no lock, the span read from the root commit to the closing commit' % (
              'WRITTEN AND COMMITTED' if c['list'] else 'ABSENT'),
          '### (l) THE SIX LISTS OF (6)(d), FOUR PRINTED AT A GATE AND TWO BANKED: under (6)(d) above ; (m) THE TWO TITLES: under (5)(i) above ; (n) b787`S TWO FACT ITEMS FOR THE RESIDUE, EACH WITH ITS CLOSING LINE: %s' % (
              ' ; '.join(':%d -> :%d %s' % (x[1], x[3], 'EQUAL TO THE BANK' if x[4] else 'DIFFERS') for x in f787) or 'NONE'), '']
    # ### refcompare
    L += ['## (6)(b): tools/b788_refcompare.py run at each gate (data/b788_refcompare.txt, its foot): %s' % foot('%s_refcompare.txt' % ACT), '']
    # ### (9): carried
    ledk = dict((x[0], x) for x in C['led'])
    L += ['## (9) WHAT THIS ACT LEAVES TO THE ACTS AFTER, ONE LINE EACH']
    L.append('  TO a later Lean act, under its own ruling: what (R395)(4)(h) names ; the seven rows of (4)(c) not decided ; Part 2 of (4)(e)`s order')
    L.append('  TO the navigator`s seat: the sense of "independent" pair by pair ([W3]), nothing of it entered at this act')
    for x in C['wait']:
        op = [('%s :%d' % (f_, l_)) for wd, f_, l_ in x['d_lines'] if wd.startswith('OPEN')]
        if op:
            L.append('  TO the navigator`s seat: the lines [D] reads OPEN for %s: %s' % (TITLES[x['key']].rsplit(' v', 1)[0], ', '.join(op)))
    L.append('  TO the navigator`s seat: the names and the citations of the former title left for the editions after, as part 3`s block [N] lists them')
    L.append('  TO the navigator`s seat: the two cases of rank 3 behind [P1] and the keys for the three Trivium papers (OPEN_TRAILS :20802 to :20806)')
    L.append('  TO the navigator`s seat: the certificate at the root near height 651, not run')
    L.append('  TO the navigator`s seat: Kahane`s line in Which Structure Confines the Zeros?, not read (its gate`s ITEM 1)')
    for k_, ls_ in UNCLASSED.items():
        L.append('  TO the navigator`s seat, by line number and unclassed: the lines of %s that the order`s reading returns and block [O]`s list leaves out: %s (data/b788_order_list_%s.txt)' % (
            TITLES[k_], ', '.join(':%d' % x for x in ls_), k_))
    L.append('  TO the navigator`s seat: block [O]`s stated reading, WORD, reproduces 1 of its 6 lists (data/b788_order_readings.txt)')
    for x in C['wait']:
        ac = [('%s :%d' % (f_, l_)) for wd, f_, l_ in x['d_lines'] if wd.startswith('ACT')]
        if ac:
            L.append('  TO the act or order each names: the lines [D] reads ACT for %s: %s' % (TITLES[x['key']].rsplit(' v', 1)[0], ', '.join(ac)))
    L.append('  TO the navigator`s seat: the lines [D] reads BORNE OUT or PAST, above under (3)(d), each for the author to strike or carry')
    L.append('  TO the next act that edits tools: what b786`s closing carries to it, unchanged (data/b786_closing.txt (9))')
    L.append('  TO the next act that edits tools: the gate tool`s heading of line (c), the entry tool`s title of the control paper, the answers route`s rows of the harness (data/b788_defects.txt (i), (k), (j))')
    L.append('  TO the second stage: [K7] and choice 5A ; nothing of the keystone on the archive of November 2026 entered at this act')
    L.append('  TO the author`s hand: [SR-4], [SR-5] and [SR-6], not found where the author`s fetches land (data/b788_sources.txt) ; nothing written from them and nothing waiting on them ; b786`s gate 8 ITEM 1 (The Third Identity Element of Arithmetic) and gate 3 ITEM 1 (Invariance Barriers) stay open')
    for x in C['wait']:
        if x['carried_lines']:
            L.append('  TO the next edition of %s: the %d items (3)(d) lists as carried: %s' % (
                TITLES[x['key']].rsplit(' v', 1)[0], x['carried'], ', '.join('%s :%d' % fl_ for fl_ in x['carried_lines'])))
    for g in C['gates']:
        if g['n_read']:
            L.append('  TO the next edition of %s, and to the navigator`s seat ((9)): the items of its gate (data/b788_gate_read_%s.txt :%s): %s' % (
                TITLES[g['key']].rsplit(' v', 1)[0], g['key'], g['line'], short(g['text'], 400)))
    for k_, t_ in OTHER_TITLES.items():
        L.append('  TO the next edition of %s: W-ORD-STANDING-IN-ONE-PLACE`s condition, block [O]`s classing banked at this act (data/b788_order_O_US_INV.txt ; OPEN_TRAILS :19781, :20375)' % t_.rsplit(' v', 1)[0])
    for k, ln_, words, ok_ in monograph_lines():
        L.append('  TO the monograph`s next edition: %s (data/b788_gate_read_%s.txt :%d%s)' % (words, k, ln_, '' if ok_ else ', THE READ LINE NOT FOUND NAMING THE MONOGRAPH'))
    for k, n_, ln_, l_ in cited(r"FOR THE AUTHOR'S (READ|RULING)"):
        L.append('  TO the author`s hand: data/%s :%d: %s' % (n_, ln_, short(l_)))
    L.append('  TO the deposit act: the four runs of (2)(a) ; nothing deposited at this act')
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b788_steps.json), THE WAITS APART']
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
    L += ['  all waits %.2f h (%d s) ; the restart at step zero (data/b788_events.txt (4) to (6)) counted inside the ceiling, its two questions among the waits ; no host stop' % (
        secs_ / 3600.0, secs_)]
    used = hours(OPENING, now)
    lastgate = [x for x in C['checks'] if x[0] == ORDER[-1]][0][1]
    c4 = [r['at'] for r in steps if r['phase'] == 'component 4']
    L += ['## THE CEILING ((R398)(3)): %d hours from the opening row %s, the waits inside them, ending %s ; at this page %.2f h, within by %.2f h ; the seven editions written at %s (data/b788_editions.json), before %s, the hour 2 ; the last gate begun at %s (its builder check, data/b788_builder_check_APTS.txt :1), before %s, the hour 4 ; the close begun at %s (the first row of component 4), before %s, the hour the price table prints ; nothing carried by (3)(b)`s default (data/b788_price.txt, its foot: %s)' % (
        CEILING_H, OPENING, CEILING_END, used, CEILING_H - used, EJ['at'][11:19], ED_BY[11:19], (lastgate or '?')[11:19], GATE_BY[11:19], (c4[0] if c4 else '?')[11:19], CLOSE_BY[11:19], foot('%s_price.txt' % ACT)), '']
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
        L += ['  ### NO ACT ROOT BANKED (data/b788_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b788_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s): %s' % (w['end'] or 'NONE', w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED ; by (10), where the root`s answer is not ready at the closing, the recommended option']
    L += ['']
    # ### N1-N5 (the ferry :67)
    n1_rows = [(x['key'], x['verdict'] == 'EQUAL' and not x['returned'] and x['comp'] == x['part2']) for x in ED if not x['missing']]
    n1 = len(n1_rows) == 7 and all(v for _k, v in n1_rows)
    n2_rows = [(k, 'THE EDITION REFUSED 0' in f_ and 'PREDECESSOR`S PLACE REFUSED 0' in f_) for k, _t, f_ in C['checks']]
    n2 = len(n2_rows) == 7 and all(v for _k, v in n2_rows)
    put_headers = set(j['questions'][0]['header'] for _k, j in puts())
    other_q = [a['header'] for a in A if a['header'] not in put_headers]
    reasked = [w['header'] for w in W if w['asked'] != 1]
    gate_qs = [w for w in W if w['header'] != ROOT_HEADER and w['header'] not in STEPZERO_HEADERS]
    n3 = not other_q and not reasked and all(len(w['keys']) == 1 and ITEMS_WANT[w['keys'][0]] > 0 for w in gate_qs if w['header'] != JOINT_HEADER) \
        and sorted(sum((w['keys'] for w in gate_qs if w['header'] == JOINT_HEADER), [])) == sorted(k for k in ORDER if ITEMS_WANT[k] == 0) \
        and len([w for w in W if w['header'] == ROOT_HEADER]) <= 1
    words_ok = all(gw.get(k) and gw[k]['answer'] and WORDS[k][0] in gw[k]['answer'] and gw[k]['end'] for k in ORDER)
    other_banks = [g_ for g_ in gate_banks if not any(re.match(r'^%s_gate_(?:read_)?%s\.txt$' % (ACT, k), g_) for k in ORDER)]
    last_ent = safe['entries'][max(entered, key=lambda k: safe['entries'][k]['commit']['at'])]['commit']['sha'] if entered else None
    n4 = count_ok and words_ok and len(entered) == 7 and not other_banks and (gated['remote'] or '') == last_ent and gated['clean'] \
        and all(g['n_read'] == ITEMS_WANT[g['key']] for g in C['gates'])
    actb = [r for b_, r in sorted(allrows.items()) if b_ not in (HOOK_BANK,)]
    hb = allrows.get(HOOK_BANK)
    bad_act = [r for r in actb if r['host'] or r['profile'] or r['ppath'] or r['kinds']]
    rb_ok = all(v in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN') for r in rb for _c, v in r['rows']) and not gnat
    root_clean = root is None or (HM.count(open(root_p, encoding='utf-8').read()) == 0 and path_forms(open(root_p, encoding='utf-8').read()) == 0)
    addr_ok = all(int(x[0]) == 0 and int(x[1]) == 0 for x in percommit)
    n5 = sc is not None and rb_ok and not bad_act and root_clean and addr_ok
    L += ['## THE NAVIGATOR`S EXPECTATIONS (the ferry :67), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- each of the seven compositions equal to part 2`s expected digest with no key returned: %s' % (
              'HOLDS' if n1 else 'DOES NOT HOLD', ' ; '.join('%s %s' % (k, 'AS WANTED' if v else 'NOT AS WANTED') for k, v in n1_rows)),
          '  (N2) %s -- the builder in its check mode refusing no row of any of the seven (the edition added, and in its predecessor`s place): %s' % (
              'HOLDS' if n2 else 'DOES NOT HOLD', ' ; '.join('%s %s' % (k, 'REFUSED 0' if v else 'NOT READ AS REFUSED 0') for k, v in n2_rows)),
          '  (N3) %s -- the close puts no question but those of (6)(c) and the root`s: questions asked %d, each a banked put asked once (other headers: %s ; asked more than once: %s) ; one for each edition with items, one for the %d with none, the root`s %d ; the two of step zero on the restart flag (%s), before any component, apart' % (
              'HOLDS' if n3 else 'DOES NOT HOLD', len(A), ', '.join(other_q) or 'NONE', ', '.join(reasked) or 'NONE',
              len(sum((w['keys'] for w in gate_qs if w['header'] == JOINT_HEADER), [])), len([w for w in W if w['header'] == ROOT_HEADER]),
              ', '.join('q%d %s answered %s' % (w['k'], w['header'], (w['end'] or 'NONE')[11:19]) for w in W if w['header'] in STEPZERO_HEADERS)),
          '  (N4) %s -- (8)`s figures %s ; the count %s, %s ; each edition enters on the author`s word read with its time (%s) ; other gate banks %s ; the gated repository`s remote main %s, the last entry`s commit %s, the clone clean %s' % (
              'HOLDS' if n4 else 'DOES NOT HOLD', ', '.join('%s %d' % kv for kv in sorted(COUNT8.items())), ', '.join('%s %d' % kv for kv in sorted(c.items())),
              'EQUAL' if count_ok else 'DIFFERS', '; '.join('%s %s at %s' % (k, WORDS[k][1], (gw[k]['end'] or '?')[11:19] if gw.get(k) else '?') for k in ORDER),
              ', '.join(other_banks) or 'NONE', (gated['remote'] or 'NONE')[:8], (last_ent or 'NONE')[:8], gated['clean']),
          '  (N5) %s -- every commit before this page read back at its remote (%s) ; the per-commit address scans, each previous address 0 and the author`s name 0: %s ; the act`s banks holding an identifier kind, a host form, the profile name or a profile path: %s ; the hook`s own bank (%s, appended by the hook alone and never staged): host %s, profile %s, paths %s ; the act`s root json %s ; the closing commit and its row read back in the closing message' % (
              'HOLDS TO THIS PAGE' if n5 else 'DOES NOT HOLD', 'ALL' if rb_ok else 'NOT ALL', 'ALL %d' % len(percommit) if addr_ok else 'NOT ALL',
              '; '.join('%s (%s ; host %d, profile %d, paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in bad_act) or 'NONE',
              HOOK_BANK, hb['host'] if hb else '?', hb['profile'] if hb else '?', hb['ppath'] if hb else '?',
              ('host forms %d, profile paths %d' % (HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))) if root else 'NOT YET WRITTEN'), '']
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b788_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS (data/b788_defects.txt), EACH BY ITS HEAD']
    HEAD_RX = r"^    (\([a-z]'?\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)"
    L += ['  ' + (re.match(HEAD_RX, l).group(1) if re.match(HEAD_RX, l) else l.strip()[:160]) for l in dfl]
    L += ['## THE EVENTS: (1) to (%s) (data/b788_events.txt) ; the hook`s refusals in its own bank, never staged, %d rows, by kind: %s' % (
        ev[-1] if ev else '0', hk_rows, ', '.join('%s %d' % kv for kv in sorted(hk.items())) or 'NONE')]
    # ### the rows after the root, in data/b788_events_postseal.txt by tools/standing/append.py (data/b788_writes_after_lock.txt :55-:56), each by its head
    ps_p = os.path.join(D, '%s_events_postseal.txt' % ACT)
    psl = [l for l in rd('%s_events_postseal.txt' % ACT).split(NL) if re.match(r'^    \((\d+|[a-z]{1,2})\) ', l)] if os.path.isfile(ps_p) else []   # ### an event numbered or a defect lettered
    pst = tags('%s_events_postseal.txt' % ACT) if psl else dict(claim=0, close=0, repeat=0, new=0)
    L += ['## THE ROWS AFTER THE ROOT (data/b788_events_postseal.txt, by tools/standing/append.py): %d ; CLAIM %d, CLOSE %d ; REPEAT %d, NEW %d' % (
        len(psl), pst['claim'], pst['close'], pst['repeat'], pst['new'])]
    L += ['  ' + (re.match(r"^    (\(\d+\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)", l).group(1) if re.match(r"^    (\(\d+\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)", l) else l.strip()[:160]) for l in psl]
    v = '### ### **b788 CLOSED AS A RECORD CLOSE: COMMITS READ BACK %s ; SEVEN COMPOSITIONS AT PART 2`S DIGESTS, N1 %s ; BUILDER CHECKS REFUSING NO ROW %d OF 7, N2 %s ; QUESTIONS %d, N3 %s ; GATES %d WITH %d ITEMS, EACH CARRIED ; ENTERED %d OF 7 ; THE COUNT %s, N4 %s ; WAITING ITEMS %d, SERVED %d, [D] %d, CARRIED %d ; ROWS OF (4) %d ; LEDGERS %d, NO DATED LINE REWRITTEN %s ; N5 %s ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f APART ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', 'HOLDS' if n1 else 'DOES NOT HOLD', sum(1 for _k, x in n2_rows if x), 'HOLDS' if n2 else 'DOES NOT HOLD',
        len(A), 'HOLDS' if n3 else 'DOES NOT HOLD', c['gates'], nitems, len(entered), 'EQUALS (8)`S' if count_ok else 'DIFFERS', 'HOLDS' if n4 else 'DOES NOT HOLD',
        tot['n'], tot['served'], tot['d'], tot['carried'], c['rows4'], len(leds), 'ALL' if all(l[4] for l in leds) else 'NOT ALL',
        'HOLDS' if n5 else 'DOES NOT HOLD', root['root'][:8] if root else 'NONE', 'GIVEN' if rootw and rootw[-1]['answer'] else 'NONE', tot_h, tot_w,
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
