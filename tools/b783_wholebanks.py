# -*- coding: utf-8 -*-
"""b783, (R393) as the author's answer of 2026-12-06T21:30:23.648Z amends it (data/b783_amendments.json row 3, condition one): THE BANKS OF
THE ACT THAT THEIR OWN TOOLS WRITE WHOLE BEFORE THE LOCK, TAKEN FROM THE TOOLS' ROUTES. "v1.40.7 reads apart, while the face carries no lock
block, every bank of the act that its own tools write whole before the lock. Take that list from the tools' routes, not from the seven banks
that refused, and bank the list. The append-only banks (events, defects, author answers) stay under the rule, and a planted rewrite of one of
them is shown refused."

Each tracked text bank of the act (git ls-files data/b783_*.txt at HEAD), with the two untracked banks the lock writes, takes one row: its
route (the file that writes it), the needles that show the write's mode in that file as committed at HEAD (git show HEAD:<route>), and the
mode read from them:
  WHOLE           the route writes the bank whole at each run (an open in 'w' or 'wb', a temporary file replaced, put_txt), so a run after a
                  push rewrites the pushed form;
  ONCE            the route writes the bank once and refuses where it stands (an open in 'x', a stop on os.path.exists, run_clock's next
                  number), so no run rewrites it;
  APPEND          the route keeps the bank's prior bytes and writes beneath them (tee -a, prior + new, a prefix check);
  HAND            no tool writes it: the Write or Edit tool or a scratch script, named by the events bank; no write call of a tool names it;
  UNDER THE RULE  the three banks the author's word keeps under the rule (events, defects, author answers), whatever their writer.
The list is the WHOLE rows. Refused, nothing written: a tracked bank with no row; a needle not found at HEAD; a HAND bank that a write call
of a tool names; a row of the three under the rule given any other mode. Three planted controls run first, each wanted refused: the events bank
planted as WHOLE, a planted bank with no row, a planted needle absent from its route. A control not as wanted refuses the run.

  python -X utf8 -u tools/b783_wholebanks.py dry       the table, the controls and the list printed; nothing written
  python -X utf8 -u tools/b783_wholebanks.py bank      the same, and data/b783_whole_banks.txt and .json written once ('x': refused where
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
ACT = 'b783'
OUT_T, OUT_J = 'data/b783_whole_banks.txt', 'data/b783_whole_banks.json'
EV = 'data/b783_events.txt'
UNDER_THE_RULE = ('data/b783_events.txt', 'data/b783_defects.txt', 'data/b783_author_answers.txt')
REC = 'tools/standing/fold/record.tpl'
CIT = 'tools/standing/fold/citation.tpl'
PUSH_CAPTURE = re.compile(r'^data/b783_.+_push_out\.txt$')

# ### (bank, mode, [(route, needle)], note). A needle is a substring the route holds at HEAD; the first pair names the route.
ROWS = [
    # ---------------------------------------------------------------- WHOLE
    ('data/b783_address_scan.txt', 'WHOLE', [('tools/b783_address_scan.py', "nm = SA.scan_bank_name(ACT, locked)"),
                                             ('tools/b783_address_scan.py', "if locked else text + NL")], 'before the lock the run written whole; after it, the post-lock bank appended'),
    ('data/b783_card.txt', 'WHOLE', [('tools/standing/card.py', "p = os.path.join(d, '%s_card.txt' % act)"),
                                     ('tools/standing/card.py', "os.replace(p + '.tmp', p)")], ''),
    ('data/b783_carry_address_scan.txt', 'WHOLE', [('tools/standing/carry.py', "p = os.path.join(D, '%s_carry_%s.txt' % (act, name))"),
                                                   ('tools/standing/carry.py', "os.replace(path + '.tmp', path)")], ''),
    ('data/b783_carry_prepaths.txt', 'WHOLE', [('tools/standing/carry.py', "p = os.path.join(D, '%s_carry_%s.txt' % (act, name))"),
                                               ('tools/standing/carry.py', "os.replace(path + '.tmp', path)")], ''),
    ('data/b783_carry_worklist.txt', 'WHOLE', [('tools/standing/carry.py', "p = os.path.join(D, '%s_carry_%s.txt' % (act, name))"),
                                               ('tools/standing/carry.py', "os.replace(path + '.tmp', path)")], ''),
    ('data/b783_census_stepzero.txt', 'WHOLE', [(REC, "('b307_handoff_census.py', '%s_census_stepzero.txt' % ACT)"), (REC, "os.replace(p + '.tmp', p)")], 'runb'),
    ('data/b783_faces_census_stepzero.txt', 'WHOLE', [(REC, "('b327_faces_census.py', '%s_faces_census_stepzero.txt' % ACT)"), (REC, "os.replace(p + '.tmp', p)")], 'runb'),
    ('data/b783_pins_stepzero.txt', 'WHOLE', [(REC, "('b303_pins.py', '%s_pins_stepzero.txt' % ACT)"), (REC, "os.replace(p + '.tmp', p)")], 'runb'),
    ('data/b783_reg_termscan.txt', 'WHOLE', [(REC, "'%s_reg_termscan.txt' % ACT)"), (REC, "os.replace(p + '.tmp', p)")], 'runb'),
    ('data/b783_regspec_run.txt', 'WHOLE', [(REC, "'%s_regspec_run.txt' % ACT)"), (REC, "os.replace(p + '.tmp', p)")], 'runb'),
    ('data/b783_root_banks_dry.txt', 'WHOLE', [(REC, "put_txt('%s_root_banks_dry.txt' % ACT, L)")], 'put_txt'),
    ('data/b783_scores_dry.txt', 'WHOLE', [(REC, "put_txt('%s_scores_dry.txt' % ACT, L)")], 'put_txt'),
    ('data/b783_guard_dry.txt', 'WHOLE', [(REC, "put_txt('%s_guard_dry.txt' % ACT, L)")], 'put_txt'),
    ('data/b783_standing_figures.txt', 'WHOLE', [(REC, "put_txt('%s_standing_figures.txt' % ACT, L)")], 'put_txt'),
    ('data/b783_commands.txt', 'WHOLE', [('tools/acts/b783.py', "put_txt('%s_commands.txt' % ACT"), (REC, "put_txt('%s_commands.txt' % ACT")], 'put_txt, the act module`s override'),
    ('data/b783_citation_check.txt', 'WHOLE', [(CIT, "for name, data in (('⟪ACT⟫_citation_check.txt'"), (CIT, "os.replace(q + '.tmp', q)")], ''),
    ('data/b783_ferry_scan.txt', 'WHOLE', [(CIT, "s = os.path.join(D, '⟪ACT⟫_ferry_scan.txt')")], ''),
    ('data/b783_closing_dry.txt', 'WHOLE', [('tools/standing/fold/closing.tpl', "p = os.path.join(D, '⟪ACT⟫_closing_dry.txt') if DRY"),
                                            ('tools/standing/fold/closing.tpl', "os.replace(p + '.tmp', p)")], ''),
    ('data/b783_reg_gate.txt', 'WHOLE', [('tools/standing/fold/reg_gate.tpl', "OUT = os.path.join(D, '⟪ACT⟫_reg_gate.txt')"),
                                         ('tools/standing/fold/reg_gate.tpl', "with io.open(OUT, 'w'")], ''),
    ('data/b783_prelock.txt', 'WHOLE', [('tools/standing/prelock.py', "with open(os.path.join(D, '%s_prelock.txt' % act), 'w'")], ''),
    ('data/b783_report_dry.txt', 'WHOLE', [('tools/standing/reportdry.py', "p = os.path.join(A.D, '%s_report_dry.txt' % act)"),
                                           ('tools/standing/reportdry.py', "with open(p + '.tmp', 'wb') as fh:")], ''),
    ('data/b783_readfirst.txt', 'WHOLE', [('tools/standing/readfirst.py', "p = os.path.join(A.D, '%s_readfirst.txt' % act)"),
                                          ('tools/standing/readfirst.py', "with open(p + '.tmp', 'wb') as f:")], ''),
    ('data/b783_intake.txt', 'WHOLE', [('tools/standing/intake.py', "_write('data/%s_intake.txt' % argv[1], txt)"),
                                       ('tools/standing/intake.py', "with open(p + '.tmp', 'wb') as fh:")], ''),
    ('data/b783_orders.txt', 'WHOLE', [('tools/standing/orders.py', "_bank('%s_orders.txt' % act()['act'], L)"),
                                       ('tools/standing/orders.py', "with open(p + '.tmp', 'wb') as f:")], ''),
    ('data/b783_hook_control.txt', 'WHOLE', [('tools/standing/hook.py', "bank = os.path.join(RELAY, 'data', '%s_hook_control.txt' % act)"),
                                             ('tools/standing/hook.py', "os.replace(bank + '.tmp', bank)")], ''),
    ('data/b783_pathrefusal.txt', 'WHOLE', [('tools/b783_prepaths.py', "BANK = os.path.join(ROOT, 'data', 'b783_pathrefusal.txt')"),
                                            ('tools/b783_prepaths.py', "with open(BANK, 'w', encoding='utf-8', newline='\\n') as f:")], ''),
    ('data/b783_fano_prints.txt', 'WHOLE', [('tools/b783_fano.py', "BANK = RELAY + '/data/b783_fano_prints.txt'"), ('tools/b783_fano.py', "os.replace(tmp, BANK)")], ''),
    ('data/b783_pole_values.txt', 'WHOLE', [('tools/b783_pole_values.py', "BANK = RELAY + '/data/b783_pole_values.txt'"),
                                            ('tools/b783_pole_values.py', "os.replace(tmp, BANK)")], ''),
    ('data/b783_reproduce.txt', 'WHOLE', [('tools/research/reproduce.py', "p = os.path.join(ROOT, bank + ext)"),
                                          ('tools/research/reproduce.py', "os.replace(p + '.tmp', p)"), (EV, "run --bank data/b783_reproduce")], 'the bank named by the run`s argument'),
    ('data/b783_registration_2026-12-05.txt', 'WHOLE', [('tools/b783_face.py', "with open(tmp, 'w', encoding='utf-8', newline='') as f:"),
                                                        ('tools/b783_face.py', "os.replace(tmp, NEW)")], 'the face; read apart before its lock since v1.40.6 (face_apart)'),
    # ---------------------------------------------------------------- ONCE
    ('data/b783_axiom_prints.txt', 'ONCE', [('tools/b783_prints.py', "with io.open(BANK, 'x'")], ''),
    ('data/b783_cells.txt', 'ONCE', [('tools/b783_cells.py', "with io.open(BANK, 'x'")], ''),
    ('data/b783_closeline.txt', 'ONCE', [('tools/b783_closeline.py', "with open(CBANK, 'x'")], ''),
    ('data/b783_ledgers.txt', 'ONCE', [('tools/b783_ledgers.py', "with open(LBANK, 'x'")], ''),
    ('data/b783_print_names.txt', 'ONCE', [('tools/b783_printnames.py', "with io.open(BANK_T, 'x'")], ''),
    ('data/b783_sources.txt', 'ONCE', [('tools/b783_sources.py', "with io.open(SBANK, 'x'")], ''),
    ('data/b783_sources_find.txt', 'ONCE', [('tools/b783_sources.py', "with io.open(BANK, 'x'")], ''),
    ('data/b783_price.txt', 'ONCE', [('tools/b783_price.py', "sys.exit('### %s STANDS -- NOTHING WRITTEN' % p_)")], ''),
    ('data/b783_whole_banks.txt', 'ONCE', [('tools/b783_wholebanks.py', "with io.open(os.path.join(ROOT, p_), 'x'")], 'this tool`s own bank'),
    ('data/b783_lockgate_notes.txt', 'ONCE', [('tools/b378_lockgate.py', "run_clock.write(D, '%s_lockgate_notes' % act, LINES)"),
                                              ('tools/run_clock.py', "while os.path.exists(p):")], 'untracked until the lock; run_clock takes the next number'),
    # ---------------------------------------------------------------- APPEND
    ('data/b783_address_scan_commits.txt', 'APPEND', [('tools/standing/act.py', "return '%s_address_scan_commits.txt' % act"),
                                                      ('tools/standing/act.py', "def scan_append(prior, stamp, text):")], 'read apart already (post_lock_appended)'),
    ('data/b783_author_words_preseal.txt', 'APPEND', [('tools/standing/append.py', "if not new.startswith(prior.rstrip('\\n')):")], 'read apart already (post_lock_appended)'),
    ('data/b783_ceiling.txt', 'APPEND', [('tools/b783_ceiling.py', "if not f_ok or not HMK.mask(text).startswith(raw1):")], 'the first reading kept as pushed, or nothing written'),
    ('data/b783_controls_control.txt', 'APPEND', [('tools/b783_controls.py', "fh.write(prior.rstrip(NL) + NL + NL + NL.join(L) + NL)")], ''),
    ('data/b783_needle_calls.txt', 'APPEND', [('tools/standing/needle.py', "fh.write(prior.rstrip(NL) + NL + NL + NL.join([head] + L) + NL)")], ''),
    ('data/b783_repair_controls.txt', 'APPEND', [('tools/b783_repair_controls.py', "fh.write(prior.rstrip(NL) + NL + NL + NL.join(L))")],
     'the act`s own tool; the template`s three record routes writing the name whole (record.tpl put_txt) are other acts` controls, not run at this act'),
    ('data/b783_standing_dry.txt', 'APPEND', [('tools/standing/standingdry.py', "b = appended(prior, (NL.join(L) + NL).encode('utf-8'))")], 'since v1.40.6'),
    # ---------------------------------------------------------------- HAND
    ('data/b783_ferry.txt', 'HAND', [(EV, "scratch bank783.py, dry and then written (22:49:56Z): data/b783_ferry.txt")], ''),
    ('data/b783_texts.txt', 'HAND', [(EV, "Scratch bank783b.py, dry (23:06:21Z) and written (23:06:27Z)")], ''),
    ('data/b783_misses.txt', 'HAND', [(EV, "data/b783_misses.txt, five items, by the Write tool")], ''),
    ('data/b783_stepzero.txt', 'HAND', [(EV, "by the Write tool (2026-12-06T00:01:30Z); then the step-zero bank")], ''),
    ('data/b783_corrigendum.txt', 'HAND', [(EV, "data/b783_corrigendum.txt by the Write tool")], ''),
    ('data/b783_touch.txt', 'HAND', [(EV, "data/b783_touch.txt by the Write tool")], ''),
    ('data/b783_second_cut.txt', 'HAND', [(EV, "data/b783_second_cut.txt (4)(a).")], 'its lines written by the seat at each part`s read'),
    # ---------------------------------------------------------------- UNDER THE RULE
    ('data/b783_events.txt', 'UNDER THE RULE', [(EV, "    (1) ")], 'the author`s word'),
    ('data/b783_defects.txt', 'UNDER THE RULE', [('data/b783_defects.txt', "    (a) ")], 'the author`s word'),
    ('data/b783_author_answers.txt', 'UNDER THE RULE', [('tools/standing/rootprompt.py', "with open(tp, 'w', encoding='utf-8', newline='\\n') as fh:"),
                                                        ('data/b783_author_answers.txt', "## APPENDED BY `record answers` AT")], 'the author`s word'),
]
UNTRACKED_OK = ('data/b783_whole_banks.txt', 'data/b783_lockgate_notes.txt')
WRITE_CALL = re.compile(r"put_txt\(|run_clock\.write\(|_write\(|open\([^)]*['\"](w|wb|a|ab|x)['\"]|\.write\(|write_text\(|tee -a")
SOURCES = ('tools/standing/*.py', 'tools/standing/fold/*.tpl', 'tools/acts/b783.py', 'tools/b783_*.py', 'tools/b378_lockgate.py', 'tools/push_gated.sh',
           'tools/research/reproduce.py')


def git(*a):
    return subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')


_BLOBS = {}


def at_head(path):
    if path not in _BLOBS:
        r = git('show', 'HEAD:%s' % path)
        _BLOBS[path] = r.stdout if r.returncode == 0 else None
    return _BLOBS[path]


def tracked():
    return sorted(f for f in git('ls-files', '--', 'data/b783_*.txt').stdout.split(NL) if f)


def write_sites(bank):
    """lines of the tools at HEAD naming the bank's file in a write call (comments set aside): for a HAND bank, wanted none."""
    name = bank[len('data/'):]
    stem = name[len('b783'):]
    pats = [name, '%s' + stem, '⟪ACT⟫' + stem]
    out = []
    for s in sorted(set(f for f in git('ls-files', '--', *SOURCES).stdout.split(NL) if f)):
        t = at_head(s) or ''
        for i, ln in enumerate(t.split(NL), 1):
            if ln.lstrip().startswith('#') or not any(p in ln for p in pats):
                continue
            if WRITE_CALL.search(ln):
                out.append('%s :%d' % (s, i))
    return out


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
        L.append('  %-46s %-15s %-34s needles %s%s%s' % (bank, mode, needles[0][0], '/'.join(str(n) for n in found), extra, (' -- ' + note) if note else ''))
    caps = [b for b in banks if PUSH_CAPTURE.match(b)]
    sh = at_head('tools/push_gated.sh') or ''
    if caps:
        n = sh.count('tee -a "$cap"')
        L.append('  %d push captures (data/b783_<repository>_<branch>_push_out.txt) APPEND by tools/push_gated.sh, needle `tee -a "$cap"` %d' % (len(caps), n))
        if n < 1:
            bad.append('A NEEDLE NOT FOUND AT HEAD: tee -a "$cap" in tools/push_gated.sh')
    whole = sorted(r[0] for r in rows if r[1] == 'WHOLE')
    return L, bad, whole


def controls(banks):
    out = []
    r1 = [r for r in ROWS if r[0] != EV] + [(EV, 'WHOLE', [(EV, '    (1) ')], 'planted')]
    _l, b1, w1 = judge(r1, banks)
    out.append(('the events bank planted as WHOLE: refused', any('UNDER THE RULE GIVEN THE MODE WHOLE' in x for x in b1)))
    _l, b2, _w = judge(ROWS, banks + ['data/b783_planted_bank.txt'])
    out.append(('a planted bank with no row: refused', any('data/b783_planted_bank.txt' in x for x in b2)))
    r3 = list(ROWS) + [('data/b783_planted_needle.txt', 'WHOLE', [('tools/b783_wholebanks.py', 'a needle no file holds' + '\x00')], 'planted')]
    _l, b3, _w = judge(r3, banks)
    out.append(('a planted needle absent from its route: refused', any('A NEEDLE NOT FOUND AT HEAD' in x and 'tools/b783_wholebanks.py' in x for x in b3)))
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
    T = ['b783 -- THE BANKS THE ACT`S OWN TOOLS WRITE WHOLE BEFORE THE LOCK, TAKEN FROM THE TOOLS` ROUTES (data/b783_amendments.json row 3, condition one), '
         'written by tools/b783_wholebanks.py at relay %s (%s)' % (head[:8], time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '### each tracked text bank of the act at HEAD (%d), with the two the lock writes untracked, read at its route: the needles counted in the route as'
         ' committed at HEAD; WHOLE a write over the bank at each run, ONCE a write refused where the bank stands, APPEND the prior bytes kept, HAND no'
         ' tool`s write (the events bank names the hand), UNDER THE RULE the three the author`s word keeps under it.' % len(banks), '',
         '## THE CONTROLS, each wanted refused']
    T += ['  %s : %s' % (c, 'AS WANTED' if ok else '### NOT AS WANTED') for c, ok in ctl]
    T += ['', '## THE TABLE: bank | mode | route | needles found at HEAD'] + L
    T += ['', '## THE REFUSALS'] + (['  ' + b for b in bad] or ['  NONE'])
    T += ['', '## THE LIST: the WHOLE rows, read apart by tools/standing/pushcheck.py v1.40.7 while the face carries no lock block'] + ['  ' + w for w in whole]
    T += ['  the three under the rule, never read apart: ' + ', '.join(UNDER_THE_RULE)]
    cok = all(ok for _c, ok in ctl)
    T += ['', '### ### **ROWS %d (%s) ; PUSH CAPTURES %d ; TRACKED BANKS %d ; THE LIST %d ; REFUSALS %d ; CONTROLS %d OF %d AS WANTED.**' % (
        len(ROWS), ', '.join('%s %d' % (k, modes[k]) for k in ('WHOLE', 'ONCE', 'APPEND', 'HAND', 'UNDER THE RULE')), sum(1 for b in banks if PUSH_CAPTURE.match(b)),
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
