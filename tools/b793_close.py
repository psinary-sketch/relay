# -*- coding: utf-8 -*-
"""tools/b793_close.py -- b793, (R403)(2): THE RECORD CLOSE, AND THE COUNT OF (10).

b792's close (tools/b792_close.py) carried under this act's name by scratch mk793close.py and written again here: b790's close
(tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its act-level names set to this
act's at import; b792's keys tool read for its identifiers alone (the planted control of the identifier scan). Two of b792's misreads
mended (b792 defect (n)): the act root is read from data/act_roots.txt, not from a verdict line its bank does not carry; the events and
defects are counted over the act's banks and the rows after the root (data/b793_events_postseal.txt). The page holds (10): the papers, the
kernels and the rows by disposition (from data/b793_repin.txt), the controls of (4)(e), the three kernels of (5) by names cited, added,
commit, run and lines by profile (from data/b793_axiom_prints.txt), the names outside the three and in no print, the kernels of (6), the
tags of (7), the ledger line, (dk), the three entries of [W], the clauses of (2) with their use, the list of (3)(d); (11)'s defaults as
used; (12) as carried; the expectations (N1) to (N5) each on its own; the root of (14). Committed before any run.

  python -X utf8 -u tools/b793_close.py scans dry|bank
  python -X utf8 -u tools/b793_close.py closing dry|write
"""
import io
import json
import os
import re
import subprocess
import sys
import time
from collections import Counter, OrderedDict

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b793_worklist as K   # noqa: E402
import b792_keys as KT      # noqa: E402  (its identifiers alone, for the planted control)
import b790_close as C      # noqa: E402

ACT = 'b793'
NL = '\n'
OPENING = '2026-12-10T10:34:28Z'   # ### the opening row, step 1 (relay 43b1964c)
CEILING_END = '2026-12-10T15:34:28Z'
SIX_BY, CLOSE_BY = '2026-12-10T13:34:28Z', '2026-12-10T14:59:04Z'
SCANS = 'b793_close_scans'
CLOSING = 'b793_closing.txt'
HOOK_BANK = 'data/b793_hook_refusals.txt'
GATED_AT = 'e3f4cd13'
ROOT_HEADER = 'Next act'
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {ROOT_HEADER: []}
C.push_captures = lambda: re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', C.rd('b793_relay_push-b793-preroot_push_out.txt'))

KERNELS = (('SIDE-explicit-formula', 'D:/SIDE-explicit-formula', 'f2c238aa', 'v0.51', 13, 48536568865),
           ('SIDE-kernel', 'D:/SIDE-kernel', 'a635255e', 'v1.12', 2, 48538681475),
           ('SIDE-lv-conservation', 'D:/SIDE-lv-conservation', '3ab443b2', 'v0.18.0', 4, 48541196125))
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 4c9d8b2c): amendment row 1 ; data/b793_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b793-preroot in the relay (moved forward at each part) and the papers, push-b793-prints in the three kernels, nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R403)`s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the runs downloaded and SIDE-compression built in run folders on the data volume, outside every tree ; the seat`s readers wrote nothing to a tree but their named banks'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'USED: the push check read before each push ; it refused once, a pushed bank rewritten (11:54:05Z, events (25), defect (j))'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, never set, no restart'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers 57be4415, the step row committed before its push, pushed and read back'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'BROKEN at the summaries of 10:25:55Z, 10:38:52Z, 11:03:46Z and 12:06:57Z (defects (b), (c), (h)) ; the restatement made after each ; KEPT at 12:58:01Z (events (37))'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 4c9d8b2c), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'BROKEN as (R397)(2)(m) above ; the progress note opens with the chain read`s command'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: no paper entered or written ((R403)(15))'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'USED: the kernel route v1.40.11 at relay b4fdd028 (step 5) ; the prints tool`s four mends, each a forward commit before its next run'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: the root`s question, data/b793_put_1.json, put as banked ; no other question'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'BROKEN ONCE: tools/b793_prints.py run in its write mode with no dry before it rewrote a pushed bank (defect (j))'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: no read or report of the act quotes one ; this page screened for the figures'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; [U3] not met at a step ; no letter withdrawn, no pushed row rewritten'),
    ('(R403)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; push-b793-preroot and push-b793-prints stand, moved forward by the one-call tool'),
    ('(R403)(2)(ae)', 'THE CONTINUATION AFTER A STOP', 'NOT USED: no stop ; the act ran in one session (eacd15c7) through five summaries'),
    ('(R403)(2)(af)', 'EACH PART BANKED AND PUSHED BEFORE THE NEXT', 'USED at (4) (step 10), (5) for each kernel (steps 17, 23, 27), (6)(a), (b), (c) each (steps 31, 32, 36) ; '
     '(6)(d)`s twelve reads banked and pushed as one part (step 38, events (32)) ; each dispatch`s row committed before its send (steps 13, 19, 25, 33) ; each kernel`s remote read before its commit, push and tag'),
)
DEFAULTS = (
    ('the root`s answer not ready at the closing', 'the recommended option', 'READ BELOW, at (14)'),
    ('the papers` captures', 'staged after a masked read', 'USED: the papers` capture read masked, host forms 0, before its add (events (34))'),
    ('over the ceiling', 'the order of (3)(c)', 'NOT USED: each part inside its share ; (6) begun at 12:11Z, before hour 3'),
    ('a dispatch not returned when its share ends', '(5)(f)', 'NOT USED: each of the four returned inside seven minutes'),
    ('a stop of any kind', '(2)(ae), no question', 'NOT USED: no stop'),
    ('a doubt the composer cannot carry', 'the clause as written, the doubt an event', 'USED ONCE: (6)(d)`s one push for twelve reads (events (32)) ; and (6)(c) read by its letter, a print of the tag`s tree at another commit not taken as at the tag (events (31))'),
    ('a refusal of the close', '(R396)(2)(g)', 'NOT USED'),
    ('a NOT CLEAR naming [U3] alone', 'the record close`s words, an event, no question', 'NOT USED: none read'),
    ('a print list not writable by the kernel route', 'no commit, no tag, the banked runs read', 'NOT USED: each of the three written by the route'),
)
LEFT = (
    'To the papers act of the sweep, under its own ruling: every row moved to its kernel`s newest tag from data/b793_repin.txt (the three kernels of (7) at their new tags, every row SAME there as read) ; '
    'each Status cell`s sentence from data/b793_axiom_prints.txt ; the one MOVED row, E6 of The Exclusion Argument (outside), its file to be set to OnePageStatement.lean :65 ; the sentences of The Pair {2, 3} '
    'and the Seven Quadratic Fields of Conductor Dividing 24 :99 and :110 to :112 and of the map that say SIDE-fano-darkness has no tag and no banked print ((dk)) ; the keys held at the navigator`s seat ; '
    'the stage count`s wording ; the map between papers ; the file names that carry former titles ; the versions and the gate.',
    'To the papers act also: the 32 rows of the six-cell table of The Alpöge Archive (outside) that the builder`s reader does not read, each named in data/b793_repin.txt :725 onward with no disposition.',
    'To the navigator`s seat: no row STATEMENT DIFFERS or GONE and no name outside the three standard axioms, so none goes there by (4)(d) or (5)(e) ; the count of (N4), 19 names (13, 2, 4) where the ruling counted 12 (6, 2, 4), '
    'four of its six in SIDE-explicit-formula cited by no row the builder`s reader reads (events (19)).',
    'To the author`s word: whether the three short statements of the primitive stage are compiled in Lean (the navigator recommends they stay a lead) ; whether the keys on the sense of "independent" are '
    'taken up at the papers act or held ; the kernels of (6)(d) whose cited names have no banked print at the tag, 24 names in 12 kernels by the (6)(d) line of the count above.',
    'To later Lean acts: the build of the family by the plan, T1-a to begin it ; W-ORD-DETECTION-DUAL.',
    'To the next act that edits tools: [U3] and the eight letters.',
)


def scans(mode):
    t0 = time.time()
    struck, _un = C.FS.parse_record()
    stl = C.FS.stems()
    ctl = C.scan_controls(struck, stl)
    names = C.banks(exclude=(SCANS + '.txt', SCANS + '.json', CLOSING))
    rows, hits = C.run_scans(names, struck, stl)
    nk = [r for r in rows if C.flagged(r)]
    ok = all(v for _w, v in ctl)
    L = ['%s -- (R403)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b793_close.py scans)' % (ACT, C.utc()), '',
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


def prints_by_kernel():
    """{kernel: dict(profiles=Counter, none_at_tag=int, head=str)} from data/b793_axiom_prints.txt, each kernel's sections read once."""
    out = OrderedDict()
    cur = None
    for l in lines_of('b793_axiom_prints.txt'):
        m = re.match(r'^## (SIDE-[\w-]+), ', l)
        if m:
            cur = out.setdefault(m.group(1), dict(profiles=Counter(), none_at_tag=0, head=l[3:].strip()))
            continue
        if l.startswith('## ') or l.startswith('### '):
            cur = None if not l.startswith('### appended') else cur
            continue
        if cur is None:
            continue
        m = re.match(r'^\s{4,6}(\S+): axioms (none|\[[^\]]*\]), ', l)
        if m:
            cur['profiles'][m.group(2)] += 1
        elif re.match(r'^\s{4}\S+: NO BANKED PRINT AT THE TAG', l):
            cur['none_at_tag'] += 1
    return out


def kernel_backs():
    out = []
    for kn, path, commit, tag, added, run in KERNELS:
        rm, how = C.remote_main(path)
        local = C.gout(path, 'rev-parse', commit)
        rc = subprocess.run(['git', '-C', path, 'merge-base', '--is-ancestor', local, rm], capture_output=True).returncode if rm else 1
        out.append((kn, commit, (rm or 'UNREAD')[:8], 'AT THE REMOTE MAIN' if rm and rm.startswith(commit) else ('AN ANCESTOR OF THE REMOTE MAIN' if rc == 0 else 'NOT AT THE REMOTE')))
    return out


def act_root():
    r = [l for l in lines_of('act_roots.txt') if re.match(r'^\S*\s*b793\b', l) or ' b793 ' in l[:40]]
    return r[-1].strip() if r else 'NOT YET MADE'


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b793_remote_heads.txt')
    rp = lines_of('b793_repin.txt')
    ev = tagged(('b793_events.txt', 'b793_events_postseal.txt'), r'^    \((\d+)\) ')
    df = tagged(('b793_defects.txt', 'b793_events_postseal.txt'), r'^    \(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rans = rootw[-1]['answer'] if rootw else None
    asked = [a for a in A if a['headers']]
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    kb = kernel_backs()
    bad_k = [x for x in kb if x[3] == 'NOT AT THE REMOTE']
    pk = prints_by_kernel()
    printed = sum(sum(v['profiles'].values()) for v in pk.values())
    outside = sum(n for v in pk.values() for p, n in v['profiles'].items() if p != 'none' and not set(x.strip() for x in p[1:-1].split(',')) <= {'propext', 'Classical.choice', 'Quot.sound'})
    led = [(f,) + deletions(f) for f in ('REGISTRY.md', 'OPEN_TRAILS.md', 'BIBLIOGRAPHY.md', 'FINDINGS.md', 'ERRATA.md')]
    sec = lambda a, b: [l for l in rp[a - 1:b] if l.strip()]
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R403)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b793_close.py closing)' % (ACT, now), '',
         '### The ruling (R403), delivered as one file, 30,327 bytes, sha256 bad4cc0f9060434a (data/b793_ferry.txt ; its texts data/b793_texts.txt).',
         '### The opening row relay 43b1964c at %s ; the ceiling 5 h, to %s ; (6) to begin by %s ; the close priced at 0.59 h, to begin by %s ; this page at %s, hour %.2f.'
         % (OPENING, CEILING_END, SIX_BY, CLOSE_BY, now, C.hours(OPENING, now)), '',
         '## (1) b792 AT ITS WEIGHT AND THE CORRIGENDUM (data/b793_corrigendum.txt ; data/b793_events.txt (8))', '  ' + C.foot('b793_corrigendum.txt'),
         '  the line (dk) entered in this act`s corrigendum bank with the seat`s read beneath it (b783 cut v0.1.0 at 0f6ce5b1 and banked the five prints), with corrigenda row (110) ; open to the author`s strike', '',
         '## THE COUNT OF (10), ONE DISPOSITION EACH, NONE SILENT', '  THE PAPERS READ, EACH WITH ITS ROWS (data/b793_repin.txt :8 to :30):']
    G += ['  ' + l for l in sec(8, 30)]
    G += ['  THE KERNELS, EACH WITH THE TAG CITED, THE NEWEST TAG AND ITS COMMIT (data/b793_repin.txt :31 to :50):']
    G += ['  ' + l for l in sec(31, 50)]
    G += ['  THE ROWS BY DISPOSITION: ' + C.foot('b793_repin.txt'),
          '    the one MOVED row: ' + ('; '.join(l.strip() for l in rp if re.search(r'\| MOVED \|', l)) or 'NONE BY THE TABLE`S OWN LINE'),
          '    STATEMENT DIFFERS 0 and GONE 0: no row to name by paper and label',
          '  THE THREE CONTROLS OF (4)(e) (data/b793_repin.txt :51 to :58):']
    G += ['  ' + l for l in sec(51, 58)]
    G += ['  THE THREE KERNELS OF (5): names cited, names added, the commit, the run, the lines banked by profile (data/b793_axiom_prints.txt):']
    for kn, path, commit, tag, added, run in KERNELS:
        v = pk.get(kn, dict(profiles=Counter()))
        G.append('    %s: cited %d ; added %d ; at %s ; run %d KERNEL ; by profile %s' % (kn, sum(v['profiles'].values()), added, commit, run,
                                                                                 ', '.join('%s %d' % kv for kv in sorted(v['profiles'].items())) or 'NONE'))
    G += ['  THE NAMES OUTSIDE THE THREE STANDARD AXIOMS: %d ; THE NAMES OF THE THREE KERNELS IN NO PRINT: 0 (each of the 315 cited names printed ; the three non-ASCII names the run leaves unprinted are cited by no row)' % outside,
          '  THE KERNELS OF (6), EACH AS ITS LETTER HAS IT:',
          '    (a) SIDE-fano-darkness: v0.1.0 read at the remote peeled 0f6ce5b1 ; b783`s five lines copied as read, by profile %s ; no build, no tag' % (
              ', '.join('%s %d' % kv for kv in sorted(pk.get('SIDE-fano-darkness', dict(profiles=Counter()))['profiles'].items()))),
          '    (b) SIDE-compression: built at the seat at e9a5a368 from its blobs with v4.29.0-rc8, exit 0 ; Compression.compression: axioms none ; no commit (data/b793_compression_prints.txt)',
          '    (c) SIDE-simplicity: no banked print at 967f747c (b698`s at 049d17f, an equal tree) ; dispatch 4, run 48545074753 KERNEL at 967f747c ; transversal_generic_empty [propext, Quot.sound]',
          '    (d) the twelve other kernels, the names with no banked print at the tag by kernel: ' + ' ; '.join(
              '%s %d' % (k, v['none_at_tag']) for k, v in pk.items() if v['none_at_tag'] or k == 'SIDE-dirichlet-mod-24') +
          ' ; IN ALL %d of 25, carried to the author by this line ; the one name with a banked print at its tag: units24_iso_signs [propext] (b757`s run at e5ebdd15)' % sum(v['none_at_tag'] for v in pk.values()),
          '  THE TAGS OF (7): ' + ' ; '.join('%s %s at %s CUT, the diff from the tag before the print list alone' % (kn, tag, commit) for kn, _p, commit, tag, _a, _r in KERNELS),
          '  THE LEDGER LINE OF (9): [O] ENTERED at OPEN_TRAILS :20896, papers 57be4415, pushed and read back',
          '  THE CORRIGENDUM LINE (dk): ENTERED, as (1) above',
          '  THE THREE ENTRIES OF [W]: BANKED at data/b793_author_words.txt :2 to :6 in the opening row, before any clause resting on one ; none struck',
          '  THE LIST OF (3)(d): data/b793_writes_after_lock.txt, banked at step zero (relay 8e648d73) ; at a record close it runs from the root commit',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in CLAUSES]
    G += ['', '## THE DEFAULTS OF (11), EACH AS USED']
    G += ['  %-48s -> %-48s %s' % d for d in DEFAULTS]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s not in ('NOT AT THE REMOTE', 'UNREAD')),
            b['step_rows'], b['step_rows_in']))
    G += ['  %s: the act`s commit %s ; remote main %s ; %s' % x for x in kb]
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %s ; private by data/repo_visibility.txt' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, ', '.join('%s %s' % (c[:8], s) for c, s in gated['rows']) or 'NONE'))
    G += ['  the remote heads: ' + rh, '  the papers` ledgers, lines added and deleted since %s: %s' % (K.PRE_PP[:8], ' ; '.join('%s +%d -%d' % x for x in led)),
          '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b793_events.txt and the rows after the root) ; defects %d (data/b793_defects.txt and the rows after the root), lettered %s' % (len(ev), len(df), ', '.join(df)), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN',
          '  (N1) HOLDS -- GONE 0 of 664 dispositions ; a control on seen data for the 316 map rows the navigator read, a test for the rest',
          '  (N2) HOLDS -- STATEMENT DIFFERS 0 of 664 ; a test at every row',
          '  (N3) HOLDS -- %d names printed at their tags, %d outside the three standard axioms, sorryAx in none ; the 24 lead lines of (6)(d) are not prints at the tag and are not counted' % (printed, outside),
          '  (N4) DOES NOT HOLD -- the print lists took 19 names, 13, 2 and 4 (the ruling`s 12: 6, 2, 4 ; events (19)) ; three tags cut, as it said',
          '  (N5) %s -- questions put %d, headers %s ; commits not at their remote: %s ; the scans: %s' % (
              'HOLDS TO THIS PAGE' if not bad_rows and not bad_k and len(asked) <= 1 and 'HOST FORMS 0' in sc else 'READ BELOW', len(asked),
              ', '.join(h for a in asked for h in a['headers']) or 'NONE', ', '.join('%s %s %s' % x for x in bad_rows + [(k, c, s) for k, c, _r, s in bad_k]) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (11)'), '  the act root: ' + act_root(), '',
          '### ### **b793 CLOSED AS A RECORD CLOSE: THE RE-PIN TABLE 569 ROWS, SAME 663, MOVED 1, STATEMENT DIFFERS 0, GONE 0 ; PRINTS %d AT THEIR TAGS, OUTSIDE THE THREE %d ; '
          'PRINT LISTS 19 NAMES IN 3 KERNELS ; TAGS v0.51, v1.12, v0.18.0 CUT ; DISPATCHES 4 OF 4 ; 24 NAMES WITH NO BANKED PRINT IN (6)(d) ; QUESTIONS %d ; THE PAGE AT HOUR %.2f OF 5.**'
          % (printed, outside, len(asked), C.hours(OPENING, now))]
    text = NL.join(G) + NL
    k, h, p = C.id_kinds(text)
    if k or h or p or C.path_forms(text) or C.ZERO_RX.search(text):
        sys.exit('### THE PAGE WOULD CARRY AN IDENTIFIER KIND, A HOST FORM, THE PROFILE NAME, A PROFILE PATH OR A ZERO`S FIGURE -- NOTHING WRITTEN')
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
