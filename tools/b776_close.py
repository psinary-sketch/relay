# -*- coding: utf-8 -*-
"""tools/b776_close.py -- b776, (R386)(2): THE RECORD CLOSE. Written by the Write tool at Component 4 and committed before any run.

(2): "closes as a record act: its commits read back at each remote; the files it names compared with what it wrote (each edition's digest
with part 2's expected one, each ledger's old bytes a prefix of its new); the scans run (the address scan over the act's commits and banks,
the ferry scan and the identifier scan over every bank the act writes); and one closing page, data/b776_closing.txt, which prints each item
(9) counts with its disposition, the hours by step from the step rows with the waits apart, and the root's answer. No face is composed, no
pass in the previous act's mode is run, no score reader runs". The seat's readings of it: data/b776_misses.txt (22).

  python -X utf8 -u tools/b776_close.py scans dry|bank
        the ferry scan (tools/ferry_scan.py's own pass, its struck clauses and stems read from their owners) and the identifier scan (the
        gate's kinds, tools/b776_gate.py ids_hit, the host's folders by tools/standing/hostmask.py, the profile's folder by its name read from
        the environment) over every bank the act writes (data/b776_*, data/act_current.json), each with a planted control; by place, line and
        kind alone, never a line's text or a value; `bank` writes data/b776_close_scans.txt and .json (the scans bank itself not scanned).
        The address scan is its own tool's (tools/b776_address_scan.py scan --bank).
  python -X utf8 -u tools/b776_close.py closing dry|write
        the page: every commit of the act read back at its remote (one ls-remote per repository), each edition's digest beside part 2's and
        its amendment's, each ledger's old bytes a prefix of its new, the scans' verdicts and the scans run again over the banks written
        since, the count of (9) item by item with its disposition, the hours by step from the step rows with the waits apart (each wait read
        from the transcript's answer record and its put bank or push capture, beside the events bank's figure), the ceiling, the root and
        the root's answer, N1 to N5, (8)'s carried lines, the fifteen tranches of (6)(d), the fact items, the misses once more; the page
        scanned before it is written and refused on any identifier kind. `write` writes data/b776_closing.txt; it refuses with no act root.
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
import b776_worklist as K   # noqa: E402
import b776_gate as GT      # noqa: E402
import b776_keys as KT      # noqa: E402
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b776'
NL = '\n'
PP = K.PP
GATED = K.GATED_DIR
OPENING = '2026-12-03T12:40:07Z'   # ### the opening row, step 1 (data/b776_steps.json row 1), the ceiling's start ((R386)(3))
CEILING_H = 14
SCANS = 'b776_close_scans'
CLOSING = 'b776_closing.txt'
ROOT_HEADER = 'Next act'
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md')
ORDER6 = (('CRIT', 'Weil Positivity Is Equivalent to the Riemann Hypothesis'), ('CTRL', 'The Epstein Control Object at Discriminant \u221223'),
          ('APTS', 'A Place to Stand'))
# ### (R386)(9) as written (ferry :27) and as the amendments have it (amendment 1 (iv), data/b776_author_words_preseal.txt :28; amendment 2,
# ### the seat's reading, data/b776_misses.txt (21)): keys, queued items, source rows, orders, ERRATA entries, corrigendum lines, papers
COUNT9 = dict(keys=163, items=40, src=50, orders=3, errata=2, corrigendum=25, papers=3)
COUNT9_AMENDED = dict(keys=166, items=40, src=51, orders=3, errata=2, corrigendum=26, papers=3)
# ### (R386)(8), ferry :25, one line each, carried; and the lines the act's own banks carry to the acts after
CARRIED = (
    ('the Lean act`s second cut', 'rows 8 and 10 to 14 as (R384)(9) lists them; the pointer in SIDE-kernel, (L)(o) and (p); the proposed row on the barrier at zeta and the Epstein zeta function; a print at their tags of the cited names b775`s reach bank found not printed there (data/b775_reach.txt, 121 names, 5 with no print record), among them B321.h2_sign and classK; the tag for SIDE-fano-darkness`s commit 0f6ce5b; W-ORD-FINITE-RANGE-PREMISE; the docstring line [D] ((R386)(8), ferry :25)'),
    ('the act that computes and banks', 'the three quantities and the search (R384)(9) names; the certified enclosure for the short stretch of heights; the priced re-run of W-ORD-B518-FLOAT; [F6], a figure to compute and no figure to enter ((R386)(8), ferry :25)'),
    ('the ruling of the reads', 'the reads as (R384)(9) lists them, and the references b775`s literature bank printed NOT READ that no key of part 2 settles ((R386)(8), ferry :25)'),
    ('the next act that edits tools', 'the masking tool`s role; the concordance by result generated at each close; the word reader taking every record the host writes a word into (b775 defect (h)); widening G-DELETE-FREE; b775`s defects (h) and (k`); the three rows of the terminal table (T)(3) names ((R386)(8), ferry :25); the intake`s and handoff`s needles of data/b776_misses.txt (1); the reach reader of data/b776_defects.txt (g) and line (c)`s matcher of data/b776_misses.txt (17); the fold`s carry route to write a carried tool`s diff through the host mask (data/b776_defects.txt (i)); the root tool to write its json through the host mask`s shared writer, as b770 set the other writers (data/b776_defects.txt (j))'),
    ('the deposit act', 'the pre-push suite, check 29`s run by the suite (data/b776_misses.txt (5), (8)) and G-ACTROOT-BANKED with it, this act`s root json untracked (data/b776_defects.txt (j)); the four runs the author`s word of 2026-12-01 moved there (the pass in the previous act`s mode, the post-push suite, the mirror and the Project set); A Place to Stand v6.1 :64 looked at again before any deposit (the author`s word on question 5, its 6., data/b776_author_words_preseal.txt :52)'),
    ('the author`s hand', 'the identifier lines at their markers, as b775`s closing lists them ((R386)(8), ferry :25); A Place to Stand v6.1 :64 stands as the author`s own placing for the private repository (data/b776_author_words_preseal.txt :52, :56); the host folder in the carry banks b774 to b776 wrote, committed and pushed (data/b776_defects.txt (i)), which no act rewrites and no push forces; the papers` repository`s path as a key of the map lsr in the root jsons of b768, b769 and b771 to b775, tracked and pushed, and in this act`s, untracked, its commit the author`s word (data/b776_defects.txt (j))'),
    ('each paper at its next edition', 'W-ORD-STANDING-IN-ONE-PLACE for the seven papers outside One Page (data/b776_ledgers.txt, C13; data/b776_misses.txt (11)); the five fact items of the author`s words on questions 4 and 5 (OPEN_TRAILS :20407-:20415); the Lean map builder`s note on A Place to Stand`s row :1900 (data/b776_events.txt (49))'),
)
CONTROL_WAITS = 6   # ### questions 1 to 6, each wait banked in the events bank ((9), (17), (29), (35), (43), (48))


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
    L = ['%s -- (R386)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b776_close.py scans)' % (ACT, utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s'
         % ACT, '### own pass (_scan_both: the struck clauses of data/STRUCK_CLAUSES.md and the stems read from their owners, each excepted use apart); the',
         '### identifier scan by the gate`s kinds (tools/b776_gate.py ids_hit: the author`s name, ORCID, previous address and user name, the account), the',
         '### host`s folders by tools/standing/hostmask.py`s count and the profile`s folder by its name read from the environment. By place, line and kind',
         '### alone: no line`s text and no value printed. A ferry hit is a string, not a fault; the reader rules each (data/b776_events.txt).', '',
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
    # ### every commit of the act in each repository: git rev-list from the act's start (the relay's 4c2afd3d, the papers' cb89d930, the gated
    # ### repository's seed, the first entry's parent) to HEAD -- the step rows' commits and the rows commits alike; each step row's commit checked among them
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
    a1, a2 = jl('%s_amend1.json' % ACT), jl('%s_amend2.json' % ACT)
    amended = {a1['edition']: a1, a2['edition']: a2}
    out = []
    for p in e['papers']:
        rc, b, _e = git(PP, 'show', 'HEAD:%s' % p['edition'])
        src = git(PP, 'show', '%s:%s' % (K.PRE_PP, p['source']))[1]
        srch = git(PP, 'show', 'HEAD:%s' % p['source'])[1]
        am = amended.get(p['edition'])
        out.append(dict(edition=p['edition'], source=p['source'], part2=p['want_sha'], comp=p['comp_sha'], verdict=p['verdict'],
                        returned=p['returned_d'], amended=(am['expected_sha'], am['comp_sha'], am['equal']) if am else None,
                        head=sha(b) if rc == 0 else None, src_same=src == srch and bool(src)))
    return out


def ledgers():
    out = []
    for f in LEDGERS_PP:
        old = git(PP, 'show', '%s:%s' % (K.PRE_PP, f))[1]
        new = git(PP, 'show', 'HEAD:%s' % f)[1]
        out.append(('PLACE-papers', f, len(old), len(new), new.startswith(old) and len(new) >= len(old), new.count(b'\n') - old.count(b'\n')))
    old = git(RELAY, 'show', '%s:data/act_roots.txt' % K.PRE_RELAY)[1]
    new = open(os.path.join(D, 'act_roots.txt'), 'rb').read()
    out.append(('relay', 'data/act_roots.txt', len(old), len(new), new.startswith(old), new.count(b'\n') - old.count(b'\n')))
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
    t = rd('%s_relay_push-b776-preroot_push_out.txt' % ACT)
    return re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', t)


def waits():
    A = answers_by_question()
    caps = push_captures()
    ev = re.findall(r'THE WAIT, apart from the hours(?:, from the push(?: as the author.s word on question 3 orders)?)?: (\d\d:\d\d:\d\dZ) to (\d\d:\d\d:\d\dZ), ([\d.]+) h', rd('%s_events.txt' % ACT))
    out = []
    for k, j in puts():
        q = j['questions'][0]
        hits = [(t, a) for t, qq, a in A if qq.strip()[:120] == q['question'].strip()[:120]]
        end = hits[0][0][:19] + 'Z' if hits else None
        if 4 <= k <= 6 and len(caps) >= k - 3:
            start, how = caps[k - 4], 'from the relay`s push, the author`s word on question 3 (its 3.)'
        else:
            start, how = j['at'], 'from the put bank'
        e_ = ev[k - 1] if k - 1 < len(ev) else None
        out.append(dict(k=k, header=q['header'], start=start, end=end, how=how, hours=round(hours(start, end), 2) if end else None,
                        answer=hits[0][1] if hits else None, answers=len(set(a for _t, a in hits)), events=e_))
    return out


# ### ------------------------------------------------------------------ THE COUNT OF (9)
def count9():
    e = jl('%s_editions.json' % ACT)
    a1, a2 = jl('%s_amend1.json' % ACT), jl('%s_amend2.json' % ACT)
    keys = []
    for p in e['papers']:
        for r in p['rows']:
            keys.append((p['edition'].split('/')[-1], r['id'], r['kind'], r['verdict'] + ((' at :%s' % r['line']) if r.get('line') not in (None, '', '-') else '')))
    keys.append((a1['edition'].split('/')[-1], a1['key']['id'], a1['key']['kind'], 'APPLIED by amendment 1 at S13.1`s place, the composition %s equal to the amendment`s %s' % (
        a1['comp_sha'][:16], a1['expected_sha'][:16])))
    for k in a2['applied']:
        keys.append((a2['edition'].split('/')[-1], k['id'], k['kind'], 'APPLIED by amendment 2 at :%s, the composition %s equal to the amendment`s %s' % (
            k['line'], a2['comp_sha'][:16], a2['expected_sha'][:16])))
    lt = rd('%s_ledgers.txt' % ACT).split(NL)
    a, z = [i for i, l in enumerate(lt) if l.startswith('## (7) THE ITEMS OF PART 3')][0], None
    z = next(i for i in range(a + 1, len(lt)) if lt[i].startswith('## '))
    items = [re.match(r'^  (\[\w+\])\s+(.*)$', l).groups() for l in lt[a + 1:z] if re.match(r'^  \[\w+\]\s', l)]
    sj = jl('%s_sources.json' % ACT)
    src = {}
    for r in sj['rows']:
        src.setdefault(r['row'], []).append(r)
    a1s = sj['amendment_1']
    srcl = []
    for row in sorted(src, key=lambda x: int(x.split('-')[1])):
        rs = src[row]
        if all(r.get('file') is None and r.get('bank') is None for r in rs):
            d_ = 'NO FILE: entered by its BIBLIOGRAPHY row, no new row (data/b776_misses.txt (3))'
        else:
            d_ = '; '.join(('bank row %s' % (', '.join(r['bank']) if isinstance(r['bank'], list) else r['bank'])) if r.get('bank') else ('FOUND, %s bytes, sha256 %s, BIBLIOGRAPHY :%s under %s%s' % (
                r['size'], (r.get('sha256') or '')[:16], r['bib_line'], r['key'], ', a key held above' if str(r.get('held')) == 'True' else '')) for r in rs)
        srcl.append((row, d_))
    srcl.append((a1s['row'], 'FOUND by amendment 1, %s bytes, sha256 %s, BIBLIOGRAPHY :%s under %s, a key held above at :%s' % (
        a1s['bytes'], a1s['sha256'][:16], a1s['bib_line'], a1s['key'], a1s['held_at'])))
    bo = rd('%s_block_o.txt' % ACT).split(NL)
    orders = [l.strip() for l in bo if re.match(r'^  \[O\d[^\]]*\] \| :\d+ \| [0-9a-f]{16}$', l)]   # ### the ledger's four lines (O1, O2's entry, O2, O3)
    over = [l for l in bo if l.startswith('### ### **[O]')]
    lj = jl('%s_ledgers.json' % ACT)
    errata = [('[E1]', lj['errata'][0], 'the control paper, part 4 :86-:92'), ('[E2]', lj['errata'][1], 'A Place to Stand, part 4 :96-:102')]
    cj = jl('%s_corrigendum.json' % ACT)
    corr = [(c['item'], c.get('source') or '', c.get('read') or '') for c in cj['corrigendum']]
    sf = jl('%s_safe.json' % ACT)['entries']
    papers = [(k, t, sf[k]['commit']['sha'][:8], sf[k]['readback']['remote_main'][:8] if sf[k]['readback'].get('remote_main') else None,
               sf[k]['readback'].get('private'), sf[k]['readback'].get('as_wanted')) for k, t in ORDER6]
    return dict(keys=keys, items=items, src=srcl, orders=orders, orders_verdict=over, errata=errata, corr=corr, papers=papers)


# ### ------------------------------------------------------------------ THE PAGE
def fmt9(d):
    return ', '.join('%s %d' % (w, d[k]) for k, w in (('keys', 'keys'), ('items', 'queued items'), ('src', 'source rows'), ('orders', 'orders'),
                                                      ('errata', 'ERRATA entries'), ('corrigendum', 'corrigendum lines'), ('papers', 'papers')))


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
    df = counts_of('%s_defects.txt' % ACT, r"^    \(([a-z]'?)\) ")
    tev, tdf = tags('%s_events.txt' % ACT), tags('%s_defects.txt' % ACT)
    misses = [l for l in rd('%s_misses.txt' % ACT).split(NL) if re.match(r'^  \(\d+\) ', l)]
    now = utc()
    gates = sorted(os.path.basename(p) for p in glob.glob(os.path.join(D, '%s_gate_*.txt' % ACT)))
    face = glob.glob(os.path.join(D, '%s_registration_*' % ACT)) + glob.glob(os.path.join(D, '%s_face*' % ACT))
    scores = glob.glob(os.path.join(D, '%s_scores*' % ACT))
    prev = glob.glob(os.path.join(D, '%s_prev*' % ACT)) + glob.glob(os.path.join(D, '%s_*prevmode*' % ACT))
    rootq = [(k, j) for k, j in puts() if j['questions'][0]['header'] == ROOT_HEADER]
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    L = ['%s -- THE CLOSING RECORD, UNDER (R386): THE ACT THAT APPLIES THE TEXTS QUEUED ON 2 DECEMBER, A RECORD ACT (%s; tools/b776_close.py closing)' % (ACT, now), '']
    L += ['### (R386)(2): the commits read back at each remote; the editions` digests beside part 2`s; each ledger`s old bytes a prefix of its new; the address,',
          '### ferry and identifier scans; the count of (9) with each item`s disposition; the hours by step with the waits apart; the root`s answer. No face',
          '### composed, no pass in the previous act`s mode run, no score reader run; the pre-push suite runs at the deposit act. The seat`s readings: data/b776_misses.txt.',
          'COUNTER: EVENTS %d ; DEFECTS %d ; CLAIM %d, CLOSE %d ; REPEAT %d, NEW %d (the events and defects banks, read now)' % (
              len(ev), len(df), tev['claim'] + tdf['claim'], tev['close'] + tdf['close'], tev['repeat'] + tdf['repeat'], tev['new'] + tdf['new']), '']
    # ### the commits
    L += ['## (2) THE COMMITS, READ BACK AT EACH REMOTE (one ls-remote per repository, each commit an ancestor of or equal to the remote`s main)']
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
        line = '  %-58s part 2 %s ; composed %s ; %s%s' % (x['edition'], x['part2'][:16], x['comp'][:16], x['verdict'],
                                                         (' (returned under (4)(d): %s)' % ', '.join(x['returned'])) if x['returned'] else '')
        if x['amended']:
            line += ' ; composed again by its amendment: wanted %s, composed %s, %s' % (x['amended'][0][:16], x['amended'][1][:16], 'EQUAL' if x['amended'][2] else 'DIFFERS')
        want = x['amended'][1] if x['amended'] else x['comp']
        line += ' ; at HEAD %s %s ; its source at HEAD equal to the act`s start %s' % ((x['head'] or 'ABSENT')[:16], 'EQUAL' if x['head'] == want else 'DIFFERS', x['src_same'])
        L.append(line)
    L += ['  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join('%s %s' % (s_, p_) for s_, p_ in chg)), '']
    # ### ledgers
    L += ['## (2): THE LEDGERS, EACH ONE`S OLD BYTES A PREFIX OF ITS NEW (the papers` from %s, the relay`s from %s)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-22s %10d to %10d bytes ; a prefix %s ; lines added %d' % l for l in leds]
    L += ['']
    # ### scans
    L += ['## (2): THE SCANS',
          '  the address scan over the act`s commits and banks (data/b776_address_scan.txt, its foot): %s' % addr,
          '  the per-commit scans (data/b776_address_scan_commits.txt): %d commits scanned, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the gated repository`s three commits: not among the address scan`s places; each screened at its stage by the entry tool`s identifier kinds, A Place to Stand v6.1 :64 alone placed by the author`s word (data/b776_safe.txt)',
          '  the ferry and identifier scans over every bank (data/b776_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
          '  each read by hand (data/b776_events.txt (57)): the stem hit at data/b776_watkins_read.txt :25 a title in a bibliography (Watkins`s reference [41], Stark 1969), no fault; the host form at data/b776_carry_worklist.txt :210 defect (i), carried',
          '  the same scans over the %d banks written or changed since that bank: ferry hits %d ; identifier kinds %d banks ; host forms %d ; profile name %d%s' % (
              len(arows), len(ahits), sum(1 for r in arows if r['kinds']), sum(r['host'] for r in arows), sum(r['profile'] for r in arows),
              (' -- ' + '; '.join('%s :%d col %d %s' % h for h in ahits)) if ahits else '')]
    hb_ = [r for r in arows if r['host']]
    L += ['  the host forms among them, by bank: %s' % ('; '.join('%s %d' % (r['bank'], r['host']) for r in hb_) if hb_ else 'NONE')]
    if any(r['bank'] == 'data/%s_act_root.json' % ACT for r in hb_):
        L += ['  read by hand (data/b776_events.txt (63)): the form in data/%s_act_root.json is the key of its map lsr naming the papers` repository by its path, as tools/act_root.py writes it; defect (j), the json withheld from every commit' % ACT]
    L += ['']
    # ### the count of (9)
    c = dict(keys=len(C['keys']), items=sum(1 for i, _d in C['items'] if i not in ('[K1]', '[K2]')), src=len(C['src']), orders=3, errata=len(C['errata']),
             corrigendum=len(C['corr']), papers=len(C['papers']))
    L += ['## (9) THE COUNT, ONE DISPOSITION EACH: keys %d ; queued items %d with [K1] and [K2] ; source rows %d ; orders %d ; ERRATA entries %d ; corrigendum lines %d ; papers %d' % (
        c['keys'], c['items'], c['src'], c['orders'], c['errata'], c['corrigendum'], c['papers'])]
    L += ['### (a) THE KEYS: part 2`s %d in eight papers, amendment 1`s S13.2 and amendment 2`s A2.1 and A2.2 -- edition | key | kind | disposition' % (len(C['keys']) - 3)]
    L += ['  %-44s %-12s %-14s %s' % k for k in C['keys']]
    L += ['### (b) THE QUEUED ITEMS OF PART 3 (data/b776_ledgers.txt (7), as written there)']
    L += ['  %-6s %s' % i for i in C['items']]
    L += ['### (c) THE ROWS OF PART 4`S BLOCK [SRC], WITH AMENDMENT 1`S SRC-51 (data/b776_sources.txt and .json)']
    L += ['  %-7s %s' % s_ for s_ in C['src']]
    L += ['### (d) THE THREE ORDERS OF BLOCK [O] (data/b776_block_o.txt): their lines in OPEN_TRAILS, and the bank`s verdict']
    L += ['  ' + o for o in C['orders']] + ['  ' + v_ for v_ in C['orders_verdict']]
    L += ['### (e) THE ERRATA ENTRIES [E1] AND [E2] (data/b776_ledgers.txt (4)(h)): each entered, its search run first, NONE FOUND']
    L += ['  %s %s, %s' % e_ for e_ in C['errata']]
    L += ['### (f) THE CORRIGENDUM, (a) TO (z) (data/b776_corrigendum.txt and .json): each line entered, each open to the author`s strike']
    L += ['  %-4s %s ; read: %s' % x for x in C['corr']]
    L += ['### (g) THE THREE PAPERS OF (6), IN ITS ORDER: each put to the gate, each entered by the author`s word (data/b776_safe.txt and .json)']
    L += ['  %s %s: entered at %s, the remote main read back %s, private %s, as wanted %s' % p_ for p_ in C['papers']]
    L += ['']
    # ### tranches, fact items, carried
    b75 = jl('b775_lines.json')['rows']
    mine = dict((x['source'], x['edition']) for x in eds)
    L += ['## (6)(d) THE FIFTEEN TRANCHES TO FOLLOW: b775`s wave of eighteen (data/b775_lines.json) less the three papers of (6), each at its edition current at the record']
    tr = [(k, b75[k]['edition']) for k in sorted(b75, key=lambda x: int(x[1:])) if b75[k]['edition'] not in [x['source'] for x in eds[:3]]]
    L += ['  %-4s %s%s' % (k, mine.get(e_, e_), (' (this act`s edition; b775`s %s)' % e_) if e_ in mine else '') for k, e_ in tr]
    L += ['', '## THE FACT ITEMS OF THE AUTHOR`S WORDS ON QUESTIONS 4 AND 5, ENTERED (OPEN_TRAILS at the papers` %s)' % gout(PP, 'rev-parse', 'HEAD')[:8]]
    ot = git(PP, 'show', 'HEAD:OPEN_TRAILS.md')[1].decode('utf-8').split(NL)
    for i, l in enumerate(ot, 1):
        if l.startswith('A FACT ITEM FOR THE NEXT EDITION OF') and "the author's word on question" in l and 'entered at b776' in l:
            m = re.match(r'A FACT ITEM FOR THE NEXT EDITION OF (\S+), .*?\(relay `data/b776_author_words_preseal.txt` :(\d+)\)', l)
            L.append('  OPEN_TRAILS :%d  %s, the word at :%s' % (i, m.group(1) if m else '?', m.group(2) if m else '?'))
    L += ['  carried by this line, for A Place to Stand`s next edition: the Lean map builder`s note, the book`s row :1900 (K5) not stating :21, the line of',
          '  Bridge/ConservationBridge.lean where ConservationBridge.ConservationHypothesis is declared (data/b776_events.txt (49)); it refused nothing', '']
    L += ['## (8) CARRIED TO THE ACTS AFTER, ONE LINE EACH; NO EDITION DROPPED BY (3)`S DEFAULT (the price table: NONE DROPPED)']
    L += ['  TO %s: %s' % x for x in CARRIED]
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b776_steps.json), THE WAITS APART']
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
    ph = []
    for p_ in ('step zero', 'component 1', 'component 2', 'component 3', 'component 4', 'pre-root', 'root', 'record', 'closing'):
        g_ = [(h_, w_) for q_, h_, w_ in spans if q_ == p_]
        if g_:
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
    L += ['  all waits %.2f h' % sum(w['hours'] or 0 for w in W)]
    used = hours(OPENING, now)
    ed_at = jl('%s_editions.json' % ACT)['at']
    L += ['## THE CEILING ((R386)(3)): 14 hours from the opening row %s, ending 2026-12-04T02:40:07Z ; at this page %.2f h, within by %.2f h ; (4)`s eight editions written in one run at %s (data/b776_editions.json), hour %.2f, before hour 9 (21:40:07Z)' % (
        OPENING, used, CEILING_H - used, ed_at[11:19], hours(OPENING, ed_at)), '']
    # ### root
    L += ['## (11) THE ROOT AND THE ROOT`S ANSWER']
    if root:
        last = [l for l in rd('act_roots.txt').split(NL) if l.strip()][-1].split()
        L += ['  the act root %s, chained from %s (%s) over %d items ; data/act_roots.txt`s last line names %s %s ; at %s' % (
            root['root'], root['previous'][:8], root.get('previous_act'), len(root['items']), last[0], last[1][:8], root.get('at'))]
        jt_ = git(RELAY, 'ls-files', '--error-unmatch', 'data/%s_act_root.json' % ACT)[0] == 0
        rc_ = gout(RELAY, 'log', '-n', '1', '--format=%h', '--', 'data/%s_act_root.txt' % ACT)[:8]
        L += ['  the root committed in data/act_roots.txt and data/%s_act_root.txt at relay %s ; its json data/%s_act_root.json %s' % (
            ACT, rc_ or 'NONE', ACT, 'TRACKED' if jt_ else 'UNTRACKED, withheld by (R386)(12), the papers` repository`s path a key of its map lsr (data/b776_defects.txt (j))')]
    else:
        L += ['  ### NO ACT ROOT BANKED (data/b776_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b776_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s, %d distinct text(s)): %s' % (w['end'] or 'NONE', w['answers'], w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED']
    L += ['']
    # ### N1-N5
    n1 = all((x['verdict'] == 'EQUAL' and not x['returned']) or (x['returned'] == ['S13.1']) for x in eds) and all(
        x['amended'][2] for x in eds if x['amended']) and all(x['head'] == (x['amended'][1] if x['amended'] else x['comp']) for x in eds)
    no_ne = 'NOT ENTERED 0' in rd('%s_sources_find_2.txt' % ACT) and re.search(r'NOT ENTERED 2', rd('%s_sources_find.txt' % ACT)) is not None
    n3 = c == COUNT9_AMENDED
    gate_keys = [g_ for g_ in gates if re.match(r'^b776_gate_(CRIT|CTRL|APTS|APTS_2)\.txt$', g_)]
    other = [g_ for g_ in gates if g_ not in gate_keys and not g_.startswith('b776_gate_reach_')]
    times = []
    for g_ in ('%s_gate_CRIT.txt' % ACT, '%s_gate_CTRL.txt' % ACT, '%s_gate_APTS.txt' % ACT, '%s_gate_APTS_2.txt' % ACT):
        m_ = re.search(r', FOR (\w+) \(.*?\) at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)', rd(g_).split(NL)[0])
        times.append('%s at %s (data/%s)' % (m_.group(1), m_.group(2)[11:19], g_) if m_ else 'NOT READ (data/%s)' % g_)
    in_order = [t_.split(' ')[0] for t_ in times] == ['CRIT', 'CTRL', 'APTS', 'APTS'] and sorted(t_.split(' ')[2] for t_ in times) == [t_.split(' ')[2] for t_ in times]
    rb_ok = all(v in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN') for r in rb for _c, v in r['rows'])
    L += ['## THE NAVIGATOR`S EXPECTATIONS (ferry :66), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- each edition`s composition at part 2`s digest, the control paper`s at (4)`s writing apart by S13.1 alone, returned under (4)(d); the control paper and A Place to Stand composed again by amendments 1 and 2, each equal to its amendment`s digest; every edition`s blob at the papers` HEAD the last composition' % ('HOLDS' if n1 else 'DOES NOT HOLD'),
          '  (N2) %s: no row of part 4`s block [SRC] reads NOT ENTERED (the first find`s foot NOT ENTERED 2, data/b776_sources_find.txt; the second find`s, on those two files, NOT ENTERED 0, data/b776_sources_find_2.txt), so no reference line of the three papers can say "read" or "cited through" of such a source, and the expectation tests nothing at this act' % (
              'HOLDS, VACUOUS' if no_ne else 'NOT SETTLED BY THE TWO FEET AS READ'),
          '  (N3) %s -- the count printed above, %s ; (9) as written, %s ; as the amendments have it, %s ; the difference from (9) as written is the amendments` items alone: S13.2, A2.1, A2.2, SRC-51 and corrigendum (z)' % (
              'HOLDS' if n3 else 'DOES NOT HOLD', fmt9(c), fmt9(COUNT9), fmt9(COUNT9_AMENDED)),
          '  (N4) %s -- the gate banks` heads in their order and times: %s ; A Place to Stand put again under amendment 2 its fourth; no other paper put to it (other gate banks: %s)' % (
              'HOLDS' if (not other and in_order) else 'DOES NOT HOLD', ' ; '.join(times), ', '.join(other) or 'NONE'),
          '  (N5) %s -- no face composed (%s), no pass in the previous act`s mode run (%s), no score reader run (%s); every commit before this page read back at its remote (%s); the closing commit and its row read back in the closing message' % (
              'HOLDS TO THIS PAGE' if (not face and not scores and not prev and rb_ok) else 'DOES NOT HOLD', 'no face bank' if not face else ', '.join(os.path.basename(x) for x in face),
              'no such bank' if not prev else ', '.join(os.path.basename(x) for x in prev), 'no scores bank' if not scores else ', '.join(os.path.basename(x) for x in scores),
              'ALL' if rb_ok else 'NOT ALL'), '']
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b776_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS AND THE EVENTS: defects %s (data/b776_defects.txt) ; events (1) to (%s) (data/b776_events.txt) ; the hook`s refusals in its own bank, never staged' % (
        ', '.join('(%s)' % d_ for d_ in df), ev[-1] if ev else '0')]
    v = '### ### **b776 CLOSED AS A RECORD ACT: COMMITS READ BACK %s ; EDITIONS 8, N1 %s ; LEDGERS %d, EACH A PREFIX %s ; THE COUNT %s (KEYS %d, ITEMS %d, SOURCE ROWS %d, ORDERS %d, ERRATA %d, CORRIGENDUM %d, PAPERS %d) ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', 'HOLDS' if n1 else 'DOES NOT HOLD', len(leds), 'ALL' if all(l[4] for l in leds) else 'NOT ALL', 'AS AMENDED' if n3 else 'DIFFERS',
        c['keys'], c['items'], c['src'], c['orders'], c['errata'], c['corrigendum'], c['papers'], root['root'][:8] if root else 'NONE',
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
