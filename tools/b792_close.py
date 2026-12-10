# -*- coding: utf-8 -*-
"""tools/b792_close.py -- b792, (R402)(2): THE RECORD CLOSE, AND THE COUNT OF (11).

b790's close (tools/b790_close.py) read as a module, its helpers and its scan arms used unchanged in what they read, with its act-level
names set to this act's at import (the worklist, the keys tool, the act, the opening, the gated repository's start); its page and its
scans bank composed here under this act's name and clauses ((R402)(2)(u)). The page cut to (11): the 17 keys, the two compositions and
editions, the two files and two figures, the four builder checks and four gates (one run, three carried by (3)(b)), the questions and
their waits, the waiting items by paper, the eighteen source rows (the ruling's "nineteen" counts 18 by its own list, data/b792_defects.txt
(e)), the thirteen ledger lines, the registry rows and notes of (6), the corrigendum lines (de) to (dj), the eight entries of [W], the
clauses of (2), the two files of (2)(ab), the list of (3)(c); the expectations (N1) to (N5); what (12) leaves to the acts after. Committed
before any run.

  python -X utf8 -u tools/b792_close.py scans dry|bank
  python -X utf8 -u tools/b792_close.py closing dry|write
"""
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
import b792_worklist as K   # noqa: E402
import b792_keys as KT      # noqa: E402
import b790_close as C      # noqa: E402

ACT = 'b792'
NL = '\n'
OPENING = '2026-12-10T04:57:25Z'   # ### the opening row, step 1 (relay 0b25e424)
CEILING_END = '2026-12-10T10:57:25Z'
GATE_BY, CLOSE_BY = '2026-12-10T08:57:25Z', '2026-12-10T10:22:01Z'
SCANS = 'b792_close_scans'
CLOSING = 'b792_closing.txt'
HOOK_BANK = 'data/b792_hook_refusals.txt'
GATED_AT = 'd14b7b09'
ROOT_HEADER = 'Next act'
# ### b790's module set to this act at import: its reads take the act's name, worklist, opening and gated start from these
C.K, C.KT, C.ACT, C.OPENING, C.SCANS, C.CLOSING, C.HOOK_BANK = K, KT, ACT, OPENING, SCANS, CLOSING, HOOK_BANK
C.GATED = K.GATED_DIR
C.GATED_AT = subprocess.run(['git', '-C', K.GATED_DIR, 'rev-parse', GATED_AT], capture_output=True, text=True).stdout.strip()
C.QKEYS = {'Exclusion': ['EXCL'], 'IA v1.4': ['ARITY'], ROOT_HEADER: []}
C.push_captures = lambda: re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', C.rd('b792_relay_push-b792-preroot_push_out.txt'))

TITLES = dict(ARITY='Index Arity at the Critical Line v1.4', EPS='The Control at Discriminant −23 v1.6',
              EXCL='The Exclusion Argument for ξ(s), Step by Step v1.0', ALP='The Alpöge Archive Beside Weil`s Criterion and Its Control at Discriminant −23 v1.0')
ORDER = ('ARITY', 'EPS', 'EXCL', 'ALP')
CARRIED_GATE = ('the builder`s check and the gate not begun by hour 4 (08:57:25Z): carried to the next act by this line ((3)(b)), the paper written '
                'and unaltered in the papers` repository')
CLAUSES = (
    ('(R396)(2)(a)', 'THE FOUR RUNS MOVED TO THE DEPOSIT ACT', 'USED at step 2 (relay 09ebf3c3): amendment row 1 ; data/b792_remote_heads.txt read in the post-push suite`s place'),
    ('(R396)(2)(b)', 'THE LATER PUSHES', 'USED: push-b792-preroot in the relay and the papers, push-b792-safe in the gated clone, each moved forward, nothing deleted'),
    ('(R396)(2)(c)', 'THE ARMS FOLLOW THE WORDS', 'USED at step zero: the worklist`s arms set to (R402)`s words ; no amendment row after row 1'),
    ('(R396)(2)(d)', 'PROBE OUTPUT OUTSIDE THE TRACKED TREE', 'USED: the seat`s readers (scratch ctl792.py, read792_arity.py and others) wrote nothing to the tree but their named banks'),
    ('(R396)(2)(e)', 'BANKS PUSHED, THE PUSH CHECK READ BEFORE EACH PUSH', 'IN PART: a record close takes no lock ; the push check read CLEAR before each push'),
    ('(R396)(2)(f)', 'A ROW AFTER THE SEAL IN THE COUNTER`S FORM', 'a record close takes no seal ; every row of the events and defects banks carries its actor and tag'),
    ('(R396)(2)(g)', 'THE DEFAULT AT A REFUSAL OF THE CLOSE', 'NOT USED: no tool of the close refused to this page'),
    ('(R396)(2)(h)', 'THE HOST`S RESTART FLAG', 'USED at every commit: the flag read, never set, no restart (scratch flagnow792.py)'),
    ('(R397)(2)(l)', 'THE PAPERS` COMMITS', 'USED: papers 89341a7b, ac3195e6, 26abb2d7, d16e6db3 and db8fb6fb, each pushed and read back, the step row committed before each push'),
    ('(R397)(2)(m)', 'THE CHAIN READ FIRST AFTER A SUMMARY', 'BROKEN ONCE (data/b792_defects.txt (c), the summary of 05:27:50Z) ; kept after those of 05:11:30Z, 05:58:14Z and 09:41:15Z'),
    ('(R399)(2)(p)', 'THE AMENDMENT ROWS FIRST', 'USED at step 2 (relay 09ebf3c3), straight after the opening row'),
    ('(R399)(2)(r)', 'PROBE OUTPUT OUT OF THE TRACKED TREE', 'USED: as (R396)(2)(d) above'),
    ('(R399)(2)(s)', 'THE CHAIN READ FIRST, THE OPENING LINE OF THE PROGRESS NOTE', 'BROKEN as (R397)(2)(m) above ; the progress note opens with the chain read`s command'),
    ('(R400)(2)(v)', 'A PAPER WITH NO PREDECESSOR INSIDE', 'NOT USED: the two new entries` gates carried by (3)(b) ; the entry tool`s addition control (20) kept'),
    ('(R401)(2)(w)', 'A REPAIR IS A FORWARD COMMIT', 'NOT USED: no tool repaired ; the edition finder needed no mend ((6)(c), data/b792_events.txt (19))'),
    ('(R401)(2)(x)', 'A QUESTION THROUGH THE COMPOSER ALONE', 'USED: data/b792_put_1.json, _put_2.json and the root`s, each put as banked'),
    ('(R401)(2)(y)', 'A TOOL`S SENTENCES SET AGAINST THEIR BANKS AT ITS DRY RUN', 'BROKEN ONCE: tools/b792_sources.py`s heads say nineteen where its rows are 18 (data/b792_defects.txt (e))'),
    ('(R401)(2)(z)', 'AFTER A SUMMARY THE CHAIN READ IS THE NEXT CALL', 'BROKEN as (R397)(2)(m) above'),
    ('(R401)(2)(aa)', 'NO LINE QUOTED THAT HOLDS A ZERO`S FIGURE', 'KEPT: no read or report of the act quotes one ; this page screened for the figures'),
    ('(R402)(2)(t)', 'THE DELETE, NAMED', 'NOT USED: no branch deleted ; the stage branches moved forward by the one-call tool and the entry tool'),
    ('(R402)(2)(u)', 'THE TOOLS OF b790', 'USED: the keys, waiting-items, ledgers, registry, files, gate, reference, entry, remote-heads and close tools under this act`s name, each committed before its run'),
    ('(R402)(2)(ab)', 'WHAT b791 LEFT UNCOMMITTED', 'USED at step zero: relay 3ca78cf9, before any bank of this act'),
    ('(R402)(2)(ac)', '[U3] AND THE EIGHT LETTERS', 'USED: carried unchanged ; no standing tool edited, no letter withdrawn, no pushed row rewritten ; [U3] not met at a step'),
    ('(R402)(2)(ad)', 'A PAPER THAT ENTERS AS A FILE', 'USED at (6): the two papers and two figures written byte for byte ; no gate of either run, so no item to the author'),
)
LEFT = (
    'To the act of the sweep and the small last editions: every Correspondence row moved to its kernel`s newest tag, the two papers entered as files among them; the axiom prints of block [F]; the keys on "independent"; the keys for the output stage ([L12]); the former titles in the gated repository`s file names.',
    'To the next papers act, the three gates of (8) not begun by hour 4, in (8)`s order: The Control at Discriminant −23 v1.6, The Exclusion Argument v1.0 and the Alpöge keystone v1.0, each written and unaltered, each with its builder check, gate and question.',
    'To the next edition of Index Arity at the Critical Line: item B of its gate (:117 names Hashimoto`s Introduction as read, no row holding it) and its six waiting items.',
    'To the next edition of The Control at Discriminant −23: its waiting items (9 by the tool, 10 by hand with OPEN_TRAILS :20375).',
    'To the act that enters the Alpöge keystone: the fact item at OPEN_TRAILS :20601 and the line [K7] at :20703, which close only when the paper is inside.',
    'To the navigator`s seat: the orders on the transformation stage and the primitive stage; item B; the method keystone as an internal paper ([L13]).',
    'To a later Lean act: the build of the family by the plan, T1-a first; W-ORD-DETECTION-DUAL; what b791`s closing names after them.',
    'To a later computing act: what b789`s closing carries, unchanged, and the clause of block [J]. To an act that reads: the clause of block [I].',
    'To the next act that edits tools: [U3] and the eight letters (c), (d), (e), (i), (j), (l), (p), (t) of b791.',
    'To the author`s hand: the source rows not found ([SR-30], [SR-31], [SR-33]); the tag for SIDE-fano-darkness.',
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
    L = ['%s -- (R402)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b792_close.py scans)' % (ACT, C.utc()), '',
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


def tagged(name, rx):
    return [m.group(1) for m in (re.match(rx, l) for l in C.rd(name).split(NL)) if m]


def deletions(f):
    out = C.gout(K.PP, 'diff', '--numstat', K.PRE_PP, 'HEAD', '--', f).split()
    return (int(out[0]), int(out[1])) if len(out) >= 2 and out[0].isdigit() else (None, None)


def closing(mode):
    now = C.utc()
    backs, gated = C.read_backs()
    W, A = C.waits()
    sc = C.foot(SCANS + '.txt')
    rh = C.foot('b792_remote_heads.txt')
    root = C.foot('b792_act_root.txt')
    ev = tagged('b792_events.txt', r'^    \((\d+)\) ')
    df = tagged('b792_defects.txt', r'^    \(([a-z]+)\) ')
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    rans = rootw[-1]['answer'] if rootw else None
    asked = [a for a in A if a['headers']]
    heads_ok = all(set(a['headers']) <= set(C.QKEYS) for a in asked)
    bad_rows = [(b['repo'], c[:8], s) for b in backs for c, s in b['rows'] if s not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    led = [(f,) + deletions(f) for f in ('REGISTRY.md', 'OPEN_TRAILS.md', 'BIBLIOGRAPHY.md', 'FINDINGS.md', 'ERRATA.md')]
    G = ['%s -- THE CLOSING PAGE, A RECORD CLOSE ((R402)(2), (R390)(2)), THE ONE CLOSING PAGE OF THE ACT (%s ; tools/b792_close.py closing)' % (ACT, now), '',
         '### The ruling (R402), delivered as one zip of seven files (data/b792_ferry.txt, _keys.txt, _texts.txt; the four papers and figures in no relay bank).',
         '### The opening row relay 0b25e424 at %s ; the ceiling 6 h, to %s ; the last gate to begin by %s ; the close priced to begin by %s ; this page at %s, hour %.2f.'
         % (OPENING, CEILING_END, GATE_BY, CLOSE_BY, now, C.hours(OPENING, now)), '',
         '## (1) b791 AT ITS WEIGHT AND THE CORRIGENDUM (data/b792_corrigendum.txt ; data/b792_events.txt (22))',
         '  ' + C.foot('b792_corrigendum.txt'),
         '  the six lines (de) to (dj) entered in this act`s corrigendum bank at :16 to :26, as b790 entered its own, with corrigenda row (109) ; no papers ledger takes them, each open to the author`s strike', '',
         '## THE COUNT OF (11), ONE DISPOSITION EACH, NONE SILENT',
         '  THE 17 KEYS IN TWO PAPERS: APPLIED 17, RETURNED 0 -- ' + C.foot('b792_editions.txt'),
         '  THE TWO COMPOSITIONS: EACH EQUAL TO PART 2`S DIGEST (Index Arity v1.4 26,042 bytes 2c6eda04178d0db3 ; the Control v1.6 78,800 bytes d2053682a6f21d6b)',
         '  THE TWO EDITIONS: WRITTEN at papers ac3195e6, each a new file beside its source, each source unchanged ; their REGISTRY blocks at 26abb2d7',
         '  THE TWO PAPERS ENTERED AS FILES AND THE TWO FIGURES: WRITTEN at papers d16e6db3, byte for byte -- ' + C.foot('b792_files.txt'),
         '  THE FOUR BUILDER CHECKS: Index Arity RUN, REFUSED 0 of 16 rows, the firing control REFUSED 1 at :1883 K3 (data/b792_builder_check_ARITY.txt) ; '
         'the Control, The Exclusion Argument and the Alpöge keystone CARRIED, not run, by (3)(b)',
         '  THE FOUR GATES: gate 1, Index Arity v1.4, ITEMS 1 (item B), b790`s items A and 5 SERVED ; ENTERED on the author`s word in v1.3`s place at the gated repository`s e3f4cd13, '
         'read back, 18 papers, private (data/b792_safe.txt) ; gates 2 to 4 CARRIED by (3)(b): ' + CARRIED_GATE,
    ]
    G += ['  THE QUESTIONS AND THEIR ANSWERS (the transcript`s record, question by question):']
    for w in W:
        G.append('    put %d (%s): asked %s, answered %s, the wait %s ; the answer "%s"' % (w['k'], w['header'], w['ask'] or 'NOT ASKED', w['end'] or 'NONE',
                                                                                  '%.0f s (%.2f h)' % (w['wait'], w['wait'] / 3600.0) if w['wait'] else '-', w['answer'] or 'NONE'))
    tw = sum(w['wait'] or 0 for w in W)
    G += ['    the waits for the author, counted inside the ceiling ((3)(a)): %.0f s, %.2f h' % (tw, tw / 3600.0),
          '  THE WAITING ITEMS BY PAPER ((3)(d), data/b792_waiting.txt): Index Arity 6, the Control 9 by the tool and 10 by hand, The Exclusion Argument 0, '
          'the Alpöge keystone 0 ; none served by a key of part 2 ; each CARRIED to its paper`s next edition by this line',
          '  THE SOURCE ROWS (data/b792_ledgers.txt): 18 rows by (4)`s own list, the ruling`s "nineteen" read as 18 (defect (e)) -- ' + C.foot('b792_ledgers.txt'),
          '    ENTERED 12 ; ENTERED AS A ROW WITH NO FILE 2 ([SR-32], [SR-35]) ; ENTERED AS A DATED LINE 1 ([SR-28]) ; NOT FOUND 3 ([SR-30], [SR-31], [SR-33]), each to the author`s hand',
          '  THE THIRTEEN LEDGER LINES [L1] TO [L13]: ENTERED at OPEN_TRAILS :20870 to :20894, papers db8fb6fb, pushed and read back ; [L1] to [L3] with The Exclusion Argument written, '
          '[L11] entered as met -- ' + C.foot('b792_ledgerlines.txt'),
          '  THE REGISTRY ROWS AND NOTES OF (6): ENTERED at papers d16e6db3: the row update of 1.5a-9 naming the pair of file names, the dated notes at 1.5a-1, 1.5a-2 and The Four '
          'Presentations` row, the new row 1.5a-12 for the Alpöge keystone (5)',
          '  THE SIX CORRIGENDUM LINES (de) TO (dj): ENTERED, as (1) above',
          '  THE EIGHT ENTRIES OF [W]: BANKED at data/b792_author_words.txt :2-:17 before any clause resting on one ; [W4] used by (3)(e)`s answer alone, no inference',
          '  THE TWO FILES OF (2)(ab): COMMITTED at relay 3ca78cf9 at step zero',
          '  THE LIST OF (3)(c): data/b792_writes_after_lock.txt, banked at step zero (relay f3121b63) ; at a record close it runs from the root commit',
          '  THE FACT ITEM :20601 AND [K7] :20703: NOT CLOSED, the Alpöge keystone not inside the gated repository ((6)(b))',
          '', '## THE CLAUSES OF (2), EACH WITH ITS USE OR NOT USED']
    G += ['  %-14s %-62s %s' % c for c in CLAUSES]
    G += ['', '## THE READ-BACKS (each commit of the act against its remote`s main, read once per repository)']
    for b in backs:
        G.append('  %s: remote main %s (%s) ; commits %d ; at or under the remote %d ; step rows %d, each among the commits %s' % (
            b['repo'], (b['remote'] or 'UNREAD')[:8], b['how'], len(b['rows']), sum(1 for _c, s in b['rows'] if s != 'NOT AT THE REMOTE' and s != 'UNREAD'),
            b['step_rows'], b['step_rows_in']))
    G.append('  the gated repository: remote main %s ; the act`s commits after %s: %s ; private by data/repo_visibility.txt' % (
        (gated['remote'] or 'UNREAD')[:8], GATED_AT, ', '.join('%s %s' % (c[:8], s) for c, s in gated['rows']) or 'NONE'))
    G += ['  the remote heads: ' + rh, '  the papers` ledgers, lines added and deleted since %s: %s' % (K.PRE_PP[:8], ' ; '.join('%s +%s -%s' % x for x in led)),
          '  the scans: ' + sc, '', '## THE EVENTS AND DEFECTS',
          '  events %d (data/b792_events.txt and the rows after the root) ; defects %d (data/b792_defects.txt), lettered %s' % (len(ev), len(df), ', '.join(df)), '',
          '## THE NAVIGATOR`S EXPECTATIONS, EACH READ ON ITS OWN']
    G += ['  (N1) HOLDS -- each composition equal to part 2`s digest, no key returned (data/b792_editions.txt)',
          '  (N2) HOLDS FOR THE ONE PAPER CHECKED, Index Arity (REFUSED 0) ; NOT READ for the other three, their checks carried by (3)(b), the four rows at v0.50 among them',
          '  (N3) NOT READ -- no gate of the two new entries ran; VACUOUS here, not a pass',
          '  (N4) %s -- questions put %d, headers %s, each through the composer' % ('HOLDS' if heads_ok and len(asked) <= 3 else 'DOES NOT HOLD', len(asked),
                                                                                 ', '.join(h for a in asked for h in a['headers'])),
          '  (N5) %s -- commits not at their remote: %s ; the scans: %s' % ('HOLDS TO THIS PAGE' if not bad_rows and 'HOST FORMS 0' in sc and 'IDENTIFIER KINDS 0' in sc else 'READ BELOW',
                                                                            ', '.join('%s %s %s' % x for x in bad_rows) or 'NONE', sc), '',
          '## WHAT (12) LEAVES TO THE ACTS AFTER, EACH CARRIED BY ONE LINE']
    G += ['  ' + x for x in LEFT]
    G += ['', '## THE ROOT ((14))', '  the root`s answer: "%s"' % (rans or 'NOT READY: the recommended option by (10)'), '  the act root: ' + root, '',
          '### ### **b792 CLOSED AS A RECORD CLOSE: EDITIONS 2 WRITTEN, FILES 2 AND FIGURES 2 WRITTEN ; GATES 1 OF 4 RUN, INDEX ARITY v1.4 ENTERED, 3 CARRIED BY (3)(b) ; '
          'SOURCE ROWS 18 (12 ENTERED, 2 WITH NO FILE, 1 DATED LINE, 3 NOT FOUND) ; LEDGER LINES 13 ENTERED ; QUESTIONS %d ; WAITS %.2f h ; THE PAGE AT HOUR %.2f OF 6.**'
          % (len(asked), tw / 3600.0, C.hours(OPENING, now))]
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
