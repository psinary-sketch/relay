# -*- coding: utf-8 -*-
"""b785, (R395) as the author's answers of 2026-12-08T02:27:51.440Z and 02:36:50.738Z amend it (data/b785_amendments.json row 2; defect (t)):
THE BANKS OF THE ACT THAT THEIR OWN TOOLS WRITE WHOLE BEFORE THE LOCK, TAKEN FROM THE TOOLS' ROUTES, so that tools/standing/pushcheck.py
v1.40.7 reads them apart while no face carries the lock block. Carried from tools/b783_wholebanks.py (b783, amendment row 3, condition one):
its frame whole (git, at_head, tracked, write_sites, judge, controls, main), its table set to b785's tracked banks, each needle read at HEAD
before this tool was written (scratch needles785wb.py, read only).

Each tracked text bank of the act (git ls-files data/b785_*.txt at HEAD), with the banks the lock and the face write untracked, takes one
row: its route (the file that writes it), the needles that show the write's mode in that file as committed at HEAD (git show HEAD:<route>),
and the mode read from them:
  WHOLE           the route writes the bank whole at each run (an open in 'w' or 'wb', a temporary file replaced, put_txt), so a run after a
                  push rewrites the pushed form;
  ONCE            the route writes the bank once and refuses where it stands (an open in 'x', a stop on os.path.exists, run_clock's next
                  number), so no run rewrites it;
  APPEND          the route keeps the bank's prior bytes and writes beneath them (tee -a, prior + new, a prefix check);
  HAND            no tool writes it: the Write or Edit tool or a scratch script, named by the events or step-zero bank; no write call of a
                  tool names it;
  UNDER THE RULE  the three banks the author's word at b783 kept under the rule (events, defects, author answers), whatever their writer.
The list is the WHOLE rows. Refused, nothing written: a tracked bank with no row; a needle not found at HEAD; a HAND bank that a write call
of a tool names; a row of the three under the rule given any other mode. Three planted controls run first, each wanted refused: the events bank
planted as WHOLE, a planted bank with no row, a planted needle absent from its route; and at b785 a fourth, the sources bank (which the
ledgers tool writes) planted as HAND. One write line that names a HAND bank's file without writing it is read apart by name (SITES_APART,
its needle found once at HEAD, printed beside its row). A control not as wanted refuses the run.

  python -X utf8 -u tools/b785_wholebanks.py dry       the table, the controls and the list printed; nothing written
  python -X utf8 -u tools/b785_wholebanks.py bank      the same, and data/b785_whole_banks.txt and .json written once ('x': refused where
                                                       either stands)

Read-only over the relay but for the two banks; no path outside it printed; committed before its first run.
"""
import io
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
ACT = 'b785'
OUT_T, OUT_J = 'data/b785_whole_banks.txt', 'data/b785_whole_banks.json'
EV = 'data/b785_events.txt'
SZ = 'data/b785_stepzero.txt'
UNDER_THE_RULE = ('data/b785_events.txt', 'data/b785_defects.txt', 'data/b785_author_answers.txt')
REC = 'tools/standing/fold/record.tpl'
CIT = 'tools/standing/fold/citation.tpl'
PUSH_CAPTURE = re.compile(r'^data/b785_.+_push_out\.txt$')

# ### (bank, mode, [(route, needle)], note). A needle is a substring the route holds at HEAD; the first pair names the route.
ROWS = [
    # ---------------------------------------------------------------- WHOLE
    ('data/b785_address_scan.txt', 'WHOLE', [('tools/b785_address_scan.py', "nm = SA.scan_bank_name(ACT, locked)"),
                                             ('tools/b785_address_scan.py', "if locked else text + NL")], 'before the lock the run written whole; after it, the post-lock bank appended'),
    ('data/b785_card.txt', 'WHOLE', [('tools/standing/card.py', "p = os.path.join(d, '%s_card.txt' % act)"),
                                     ('tools/standing/card.py', "os.replace(p + '.tmp', p)")], ''),
    ('data/b785_carry_address_scan.txt', 'WHOLE', [('tools/standing/carry.py', "p = os.path.join(D, '%s_carry_%s.txt' % (act, name))"),
                                                   ('tools/standing/carry.py', "os.replace(path + '.tmp', path)")], ''),
    ('data/b785_carry_prepaths.txt', 'WHOLE', [('tools/standing/carry.py', "p = os.path.join(D, '%s_carry_%s.txt' % (act, name))"),
                                               ('tools/standing/carry.py', "os.replace(path + '.tmp', path)")], ''),
    ('data/b785_carry_worklist.txt', 'WHOLE', [('tools/standing/carry.py', "p = os.path.join(D, '%s_carry_%s.txt' % (act, name))"),
                                               ('tools/standing/carry.py', "os.replace(path + '.tmp', path)")], ''),
    ('data/b785_census_stepzero.txt', 'WHOLE', [(REC, "('b307_handoff_census.py', '%s_census_stepzero.txt' % ACT)"), (REC, "os.replace(p + '.tmp', p)")], 'runb'),
    ('data/b785_faces_census_stepzero.txt', 'WHOLE', [(REC, "('b327_faces_census.py', '%s_faces_census_stepzero.txt' % ACT)"), (REC, "os.replace(p + '.tmp', p)")], 'runb'),
    ('data/b785_pins_stepzero.txt', 'WHOLE', [(REC, "('b303_pins.py', '%s_pins_stepzero.txt' % ACT)"), (REC, "os.replace(p + '.tmp', p)")], 'runb'),
    ('data/b785_reg_termscan.txt', 'WHOLE', [(REC, "'%s_reg_termscan.txt' % ACT)"), (REC, "os.replace(p + '.tmp', p)")], 'runb'),
    ('data/b785_regspec_run.txt', 'WHOLE', [(REC, "'%s_regspec_run.txt' % ACT)"), (REC, "os.replace(p + '.tmp', p)")], 'runb'),
    ('data/b785_root_banks_dry.txt', 'WHOLE', [(REC, "put_txt('%s_root_banks_dry.txt' % ACT, L)")], 'put_txt'),
    ('data/b785_scores_dry.txt', 'WHOLE', [(REC, "put_txt('%s_scores_dry.txt' % ACT, L)")], 'put_txt; untracked at this reading'),
    ('data/b785_guard_dry.txt', 'WHOLE', [(REC, "put_txt('%s_guard_dry.txt' % ACT, L)")], 'put_txt'),
    ('data/b785_standing_figures.txt', 'WHOLE', [(REC, "put_txt('%s_standing_figures.txt' % ACT, L)")], 'put_txt'),
    ('data/b785_commands.txt', 'WHOLE', [('tools/acts/b785.py', "put_txt('%s_commands.txt' % ACT"), (REC, "put_txt('%s_commands.txt' % ACT")], 'put_txt, the act module`s override'),
    ('data/b785_citation_check.txt', 'WHOLE', [(CIT, "for name, data in (('⟪ACT⟫_citation_check.txt'"), (CIT, "os.replace(q + '.tmp', q)")], ''),
    ('data/b785_ferry_scan.txt', 'WHOLE', [(CIT, "s = os.path.join(D, '⟪ACT⟫_ferry_scan.txt')")], ''),
    ('data/b785_closing_dry.txt', 'WHOLE', [('tools/standing/fold/closing.tpl', "p = os.path.join(D, '⟪ACT⟫_closing_dry.txt') if DRY"),
                                            ('tools/standing/fold/closing.tpl', "os.replace(p + '.tmp', p)")], 'pushed at efcd5622 and written again by the gate`s runs (defect (t))'),
    ('data/b785_reg_gate.txt', 'WHOLE', [('tools/standing/fold/reg_gate.tpl', "OUT = os.path.join(D, '⟪ACT⟫_reg_gate.txt')"),
                                         ('tools/standing/fold/reg_gate.tpl', "with io.open(OUT, 'w'")], ''),
    ('data/b785_prelock.txt', 'WHOLE', [('tools/standing/prelock.py', "with open(os.path.join(D, '%s_prelock.txt' % act), 'w'")], ''),
    ('data/b785_report_dry.txt', 'WHOLE', [('tools/standing/reportdry.py', "p = os.path.join(A.D, '%s_report_dry.txt' % act)"),
                                           ('tools/standing/reportdry.py', "with open(p + '.tmp', 'wb') as fh:")], ''),
    ('data/b785_readfirst.txt', 'WHOLE', [('tools/standing/readfirst.py', "p = os.path.join(A.D, '%s_readfirst.txt' % act)"),
                                          ('tools/standing/readfirst.py', "with open(p + '.tmp', 'wb') as f:")], ''),
    ('data/b785_intake.txt', 'WHOLE', [('tools/standing/intake.py', "_write('data/%s_intake.txt' % argv[1], txt)"),
                                       ('tools/standing/intake.py', "with open(p + '.tmp', 'wb') as fh:")], ''),
    ('data/b785_orders.txt', 'WHOLE', [('tools/standing/orders.py', "_bank('%s_orders.txt' % act()['act'], L)"),
                                       ('tools/standing/orders.py', "with open(p + '.tmp', 'wb') as f:")], ''),
    ('data/b785_hook_control.txt', 'WHOLE', [('tools/standing/hook.py', "bank = os.path.join(RELAY, 'data', '%s_hook_control.txt' % act)"),
                                             ('tools/standing/hook.py', "os.replace(bank + '.tmp', bank)")], ''),
    ('data/b785_pathrefusal.txt', 'WHOLE', [('tools/b785_prepaths.py', "BANK = os.path.join(ROOT, 'data', 'b785_pathrefusal.txt')"),
                                            ('tools/b785_prepaths.py', "with open(BANK, 'w', encoding='utf-8', newline='\\n') as f:")], ''),
    ('data/b785_registration_2026-12-07.txt', 'WHOLE', [('tools/b785_face.py', "with open(tmp, 'w', encoding='utf-8', newline='') as f:"),
                                                        ('tools/b785_face.py', "os.replace(tmp, NEW)")], 'the face; read apart before its lock since v1.40.6 (face_apart); untracked at this reading'),
    # ---------------------------------------------------------------- ONCE
    ('data/b785_axiom_prints.txt', 'ONCE', [('tools/b785_prints.py', "with io.open(BANK, 'x'")], ''),
    ('data/b785_cells.txt', 'ONCE', [('tools/b785_cells.py', "with io.open(BANK, 'x'")], ''),
    ('data/b785_closeline.txt', 'ONCE', [('tools/b785_closeline.py', "with open(CBANK, 'x'")], ''),
    ('data/b785_ledgers.txt', 'ONCE', [('tools/b785_ledgers.py', "with open(LBANK, 'x'")], ''),
    ('data/b785_ledgers_readback.txt', 'ONCE', [('tools/b785_ledgers.py', "with open(RBANK, 'x'")], ''),
    ('data/b785_sources.txt', 'ONCE', [('tools/b785_ledgers.py', "with open(SBANK, 'x'")], 'written by the ledgers tool with the ledger lines'),
    ('data/b785_sources_find.txt', 'ONCE', [('tools/b785_sources.py', "with io.open(BANK, 'x'")], ''),
    ('data/b785_price.txt', 'ONCE', [('tools/b785_price.py', "sys.exit('### %s STANDS -- NOTHING WRITTEN' % p_)")], ''),
    ('data/b785_ceiling.txt', 'ONCE', [('tools/b785_ceiling.py', "with open(BANK, 'x'")], ''),
    ('data/b785_whole_banks.txt', 'ONCE', [('tools/b785_wholebanks.py', "with io.open(os.path.join(ROOT, p_), 'x'")], 'this tool`s own bank'),
    ('data/b785_lockgate_notes.txt', 'ONCE', [('tools/b378_lockgate.py', "run_clock.write(D, '%s_lockgate_notes' % act, LINES)"),
                                              ('tools/run_clock.py', "while os.path.exists(p):")], 'untracked until the lock; run_clock takes the next number'),
    # ---------------------------------------------------------------- APPEND
    ('data/b785_address_scan_commits.txt', 'APPEND', [('tools/standing/act.py', "return '%s_address_scan_commits.txt' % act"),
                                                      ('tools/standing/act.py', "def scan_append(prior, stamp, text):")], 'read apart already (post_lock_appended)'),
    ('data/b785_author_words_preseal.txt', 'APPEND', [('tools/standing/append.py', "if not new.startswith(prior.rstrip('\\n')):")], 'read apart already (post_lock_appended)'),
    ('data/b785_author_words.txt', 'APPEND', [('tools/standing/append.py', "if not new.startswith(prior.rstrip('\\n')):"),
                                              (SZ, "data/b785_author_words.txt :1-:7: block [W]")], 'block [W] appended at step zero'),
    ('data/b785_controls_control.txt', 'APPEND', [('tools/b785_controls.py', "fh.write(prior.rstrip(NL) + NL + NL + NL.join(L) + NL)")], ''),
    ('data/b785_needle_calls.txt', 'APPEND', [('tools/standing/needle.py', "fh.write(prior.rstrip(NL) + NL + NL + NL.join([head] + L) + NL)")], ''),
    ('data/b785_repair_controls.txt', 'APPEND', [('tools/b785_repair_controls.py', "fh.write(prior.rstrip(NL) + NL + NL + NL.join(L))")], ''),
    ('data/b785_standing_dry.txt', 'APPEND', [('tools/standing/standingdry.py', "b = appended(prior, (NL.join(L) + NL).encode('utf-8'))")], 'since v1.40.6'),
    # ---------------------------------------------------------------- HAND
    ('data/b785_ferry.txt', 'HAND', [(EV, "the part banked whole as data/b785_ferry.txt")], ''),
    ('data/b785_texts.txt', 'HAND', [(EV, "[O], [W] as data/b785_texts.txt (15:37:52Z)")], ''),
    ('data/b785_misses.txt', 'HAND', [(EV, "Then the misses (eight items), this bank, the defects and the stepzero bank.")], ''),
    ('data/b785_stepzero.txt', 'HAND', [(EV, "Then the misses (eight items), this bank, the defects and the stepzero bank.")], ''),
    ('data/b785_corrigendum.txt', 'HAND', [(EV, "data/b785_corrigendum.txt written by the Write tool")], ''),
    ('data/b785_touch.txt', 'HAND', [(EV, "data/b785_touch.txt written by the Write tool")], ''),
    ('data/b785_third_cut.txt', 'HAND', [(EV, "data/b785_third_cut.txt by the Write tool")], ''),
    ('data/b785_docstring.txt', 'HAND', [(EV, "nothing written to the kernel (data/b785_docstring.txt)")], ''),
    ('data/b785_drops_table.txt', 'HAND', [(EV, "The table banked at data/b785_drops_table.txt")], ''),
    ('data/b785_writes_after_lock.txt', 'HAND', [(EV, "data/b785_writes_after_lock.txt written by scratch wal785b.py")], 'its amendment row appended by the Edit tool'),
    # ---------------------------------------------------------------- UNDER THE RULE
    ('data/b785_events.txt', 'UNDER THE RULE', [(EV, "    (1) ")], 'the author`s word at b783, kept'),
    ('data/b785_defects.txt', 'UNDER THE RULE', [('data/b785_defects.txt', "    (a) ")], 'the author`s word at b783, kept'),
    ('data/b785_author_answers.txt', 'UNDER THE RULE', [('tools/standing/rootprompt.py', "with open(tp, 'w', encoding='utf-8', newline='\\n') as fh:"),
                                                        ('data/b785_author_answers.txt', "## APPENDED BY `record answers` AT")], 'the author`s word at b783, kept'),
]
UNTRACKED_OK = ('data/b785_whole_banks.txt', 'data/b785_lockgate_notes.txt', 'data/b785_scores_dry.txt', 'data/b785_registration_2026-12-07.txt')
WRITE_CALL = re.compile(r"put_txt\(|run_clock\.write\(|_write\(|open\([^)]*['\"](w|wb|a|ab|x)['\"]|\.write\(|write_text\(|tee -a")
SOURCES = ('tools/standing/*.py', 'tools/standing/fold/*.tpl', 'tools/acts/b785.py', 'tools/b785_*.py', 'tools/b378_lockgate.py', 'tools/push_gated.sh')
# ### b785: one write line naming a HAND bank's file that does not write it, each read at HEAD before this tool was written (scratch
# ### wbcheck785.py, read only): (bank, route, needle of the line, why). The line is printed beside its row as read apart; any other site refuses.
SITES_APART = (('data/b785_texts.txt', 'tools/b785_ledgers.py', "S[S.index('## THE ROWS OF BLOCK [S] (data/b785_texts.txt :7-:10), EACH ENTERED OR WAITING'):]",
                'the line writes data/b785_sources.txt (SBANK, :44); the texts bank`s name stands in the heading it quotes'),)


def git(*a):
    return subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')


_BLOBS = {}


def at_head(path):
    if path not in _BLOBS:
        r = git('show', 'HEAD:%s' % path)
        _BLOBS[path] = r.stdout if r.returncode == 0 else None
    return _BLOBS[path]


def tracked():
    return sorted(f for f in git('ls-files', '--', 'data/b785_*.txt').stdout.split(NL) if f)


def write_sites(bank):
    """lines of the tools at HEAD naming the bank's file in a write call (comments set aside): for a HAND bank, wanted none."""
    name = bank[len('data/'):]
    stem = name[len('b785'):]
    pats = [name, '%s' + stem, '⟪ACT⟫' + stem]
    out = []
    for s in sorted(set(f for f in git('ls-files', '--', *SOURCES).stdout.split(NL) if f)):
        t = at_head(s) or ''
        for i, ln in enumerate(t.split(NL), 1):
            if ln.lstrip().startswith('#') or not any(p in ln for p in pats):
                continue
            if any(b_ == bank and r_ == s and nd_ in ln for b_, r_, nd_, _w in SITES_APART):
                continue
            if WRITE_CALL.search(ln):
                out.append('%s :%d' % (s, i))
    return out


def sites_apart(bank):
    """the SITES_APART rows of `bank`, each with the count of its needle at HEAD in its route (wanted 1)."""
    return [(r_, (at_head(r_) or '').count(nd_), w_) for b_, r_, nd_, w_ in SITES_APART if b_ == bank]


def judge(rows, banks):
    """(lines, refusals, whole) for the table `rows` over the banks `banks`. Pure but for the reads at HEAD."""
    L, bad = [], []
    by = dict((r[0], r) for r in rows)
    for b in banks:
        if b not in by and not PUSH_CAPTURE.match(b):
            bad.append('A TRACKED BANK WITH NO ROW: %s' % b)
    for b in UNDER_THE_RULE:
        if b in by and by[b][1] != 'UNDER THE RULE':
            bad.append('A BANK THE AUTHOR KEEPS UNDER THE RULE GIVEN THE MODE %s: %s' % (by[b][1], b))
    for bank, mode, needles, note in rows:
        found = []
        for route, nd in needles:
            t = at_head(route)
            n = 0 if t is None else t.count(nd)
            found.append(n)
            if n < 1:
                bad.append('A NEEDLE NOT FOUND AT HEAD: %s in %s' % (nd[:60], route))
        extra = ''
        if mode == 'HAND':
            ws = write_sites(bank)
            extra = ' ; write calls of a tool naming it %d%s' % (len(ws), (' (' + ', '.join(ws[:4]) + ')') if ws else '')
            if ws:
                bad.append('A HAND BANK A TOOL WRITES: %s at %s' % (bank, ', '.join(ws[:4])))
            for r_, n_, w_ in sites_apart(bank):
                extra += ' ; a site read apart in %s (needle %d): %s' % (r_, n_, w_)
                if n_ != 1:
                    bad.append('A SITE READ APART WHOSE NEEDLE IS NOT FOUND ONCE AT HEAD: %s in %s (%d)' % (bank, r_, n_))
        L.append('  %-46s %-15s %-34s needles %s%s%s' % (bank, mode, needles[0][0], '/'.join(str(n) for n in found), extra, (' -- ' + note) if note else ''))
    caps = [b for b in banks if PUSH_CAPTURE.match(b)]
    sh = at_head('tools/push_gated.sh') or ''
    if caps:
        n = sh.count('tee -a "$cap"')
        L.append('  %d push captures (data/b785_<repository>_<branch>_push_out.txt) APPEND by tools/push_gated.sh, needle `tee -a "$cap"` %d' % (len(caps), n))
        if n < 1:
            bad.append('A NEEDLE NOT FOUND AT HEAD: tee -a "$cap" in tools/push_gated.sh')
    whole = sorted(r[0] for r in rows if r[1] == 'WHOLE')
    return L, bad, whole


def controls(banks):
    out = []
    r1 = [r for r in ROWS if r[0] != EV] + [(EV, 'WHOLE', [(EV, '    (1) ')], 'planted')]
    _l, b1, w1 = judge(r1, banks)
    out.append(('the events bank planted as WHOLE: refused', any('UNDER THE RULE GIVEN THE MODE WHOLE' in x for x in b1)))
    _l, b2, _w = judge(ROWS, banks + ['data/b785_planted_bank.txt'])
    out.append(('a planted bank with no row: refused', any('data/b785_planted_bank.txt' in x for x in b2)))
    r3 = list(ROWS) + [('data/b785_planted_needle.txt', 'WHOLE', [('tools/b785_wholebanks.py', 'a needle no file holds' + '\x00')], 'planted')]
    _l, b3, _w = judge(r3, banks)
    out.append(('a planted needle absent from its route: refused', any('A NEEDLE NOT FOUND AT HEAD' in x and 'tools/b785_wholebanks.py' in x for x in b3)))
    r4 = [r for r in ROWS if r[0] != 'data/b785_sources.txt'] + [('data/b785_sources.txt', 'HAND', [(EV, '    (1) ')], 'planted')]   # ### b785: the HAND screen beside SITES_APART
    _l, b4, _w = judge(r4, banks)
    out.append(('the sources bank, which the ledgers tool writes, planted as HAND: refused', any('A HAND BANK A TOOL WRITES: data/b785_sources.txt' in x for x in b4)))
    return out


def main(argv):
    if argv[1:] not in (['dry'], ['bank']):
        sys.exit(__doc__)
    head = git('rev-parse', 'HEAD').stdout.strip()
    banks = tracked()
    ctl = controls(banks)
    L, bad, whole = judge(ROWS, banks)
    modes = {}
    for r in ROWS:
        modes[r[1]] = modes.get(r[1], 0) + 1
    T = ['b785 -- THE BANKS THE ACT`S OWN TOOLS WRITE WHOLE BEFORE THE LOCK, TAKEN FROM THE TOOLS` ROUTES (data/b785_amendments.json row 2), '
         'written by tools/b785_wholebanks.py at relay %s (%s)' % (head[:8], time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '### each tracked text bank of the act at HEAD (%d), with those the lock and the face write untracked, read at its route: the needles counted'
         ' in the route as committed at HEAD; WHOLE a write over the bank at each run, ONCE a write refused where the bank stands, APPEND the prior'
         ' bytes kept, HAND no tool`s write (the events or step-zero bank names the hand), UNDER THE RULE the three the author`s word keeps under it.' % len(banks), '',
         '## THE CONTROLS, each wanted refused']
    T += ['  %s : %s' % (c, 'AS WANTED' if ok else '### NOT AS WANTED') for c, ok in ctl]
    T += ['', '## THE TABLE: bank | mode | route | needles found at HEAD'] + L
    T += ['', '## THE REFUSALS'] + (['  ' + b for b in bad] or ['  NONE'])
    T += ['', '## THE LIST: the WHOLE rows, read apart by tools/standing/pushcheck.py v1.40.7 while the face carries no lock block'] + ['  ' + w for w in whole]
    T += ['  the three under the rule, never read apart: ' + ', '.join(UNDER_THE_RULE)]
    cok = all(ok for _c, ok in ctl)
    T += ['', '### ### **ROWS %d (%s) ; PUSH CAPTURES %d ; TRACKED BANKS %d ; THE LIST %d ; REFUSALS %d ; CONTROLS %d OF %d AS WANTED.**' % (
        len(ROWS), ', '.join('%s %d' % (k, modes.get(k, 0)) for k in ('WHOLE', 'ONCE', 'APPEND', 'HAND', 'UNDER THE RULE')), sum(1 for b in banks if PUSH_CAPTURE.match(b)),
        len(banks), len(whole), len(bad), sum(1 for _c, ok in ctl if ok), len(ctl))]
    text = NL.join(T) + NL
    print(text, end='')
    if bad or not cok:
        print('### REFUSED: %s -- NOTHING WRITTEN' % ('A REFUSAL ABOVE' if bad else 'A CONTROL NOT AS WANTED'))
        return 3
    if argv[1] != 'bank':
        print('### DRY: NOTHING WRITTEN')
        return 0
    for p_ in (OUT_T, OUT_J):
        if os.path.exists(os.path.join(ROOT, p_)):
            print('### %s STANDS -- NOTHING WRITTEN' % p_)
            return 3
    js = json.dumps(dict(act=ACT, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), head=head, whole=whole, under_the_rule=list(UNDER_THE_RULE),
                         rows=[dict(bank=r[0], mode=r[1], route=r[2][0][0], note=r[3]) for r in ROWS]), indent=1, ensure_ascii=False) + NL
    for p_, s_ in ((OUT_J, js), (OUT_T, text)):
        with io.open(os.path.join(ROOT, p_), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(s_)
    print('### WRITTEN: %s and %s' % (OUT_T, OUT_J))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
