# -*- coding: utf-8 -*-
"""tools/b779_close.py -- b779, (R389)(2): THE RECORD CLOSE. b778's close tool (tools/b778_close.py, read whole after the twenty-sixth
summary) renamed for this act and set to (R389); written by the Write tool at Component 4 and committed before any run.

(2): "THE CLOSE is b778's: a record act. It builds no Lean, dispatches nothing and deposits nothing; its commits are read back at each remote;
each edition's digest is set beside part 2's; each ledger's old bytes are a prefix of its new; the address scan, the ferry scan and the
identifier scan run over every commit and bank of the act; and one closing page, data/b779_closing.txt, prints each item (11) counts with its
disposition, the hours by step with the waits apart, and the root's answer. No face is composed, no pass in an earlier act's mode runs, no
score reader runs, and the pre-push suite runs at the deposit act."

What this tool changes from b778's: (R389)'s eight papers in (7)'s order and its questions 2 to 9 (question 1 the order of (4), at step
zero); the count of (11) in place of (9); (12)'s carried lines, each quoting what b778's closing carries where (12) names it; the
registration of (4) and the two reads of (9) on the page; each wait read from the transcript's question and answer and from the relay's push
capture before the question, both beside the events bank's two figures; and the profile's folder counted by its short name beside its long
one, an arm b778's tool lacked (its clean-line control, tools/b778_close.py :180, carried the short form itself; this tool plants one made up).

  python -X utf8 -u tools/b779_close.py scans dry|bank
        the ferry scan (tools/ferry_scan.py's own pass) and the identifier scan (the gate's kinds, tools/b779_gate.py ids_hit; the host's
        folders by tools/standing/hostmask.py; the profile's folder by its long and short names read from the system; a profile path in its
        drive or shell form) over every bank the act writes (data/b779_*, data/act_current.json), each arm with a planted control; by place,
        line and kind alone, never a line's text or a value; `bank` writes data/b779_close_scans.txt and .json. The address scan is its own
        tool's (tools/b779_address_scan.py scan --bank).
  python -X utf8 -u tools/b779_close.py closing dry|write
        the page: every commit read back at its remote (one ls-remote per repository), each edition's digest beside part 2's, each ledger's
        old bytes a prefix of its new, the registration of (4), the scans and the scans run again over the banks written since, the count of
        (11) item by item with its disposition, the items at each gate, the lines for v7.0 and for the author's read, (12)'s carried lines,
        the hours by step from the step rows with the waits apart, the ceiling, the root and the root's answer, N1 to N5, the misses, the
        defects and the events; the page scanned before it is written and refused on any identifier kind, host form, profile name or
        profile path. `write` writes data/b779_closing.txt (mode x); it refuses with no act root.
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
import b779_worklist as K   # noqa: E402
import b779_gate as GT      # noqa: E402
import b779_keys as KT      # noqa: E402
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b779'
NL = '\n'
PP = K.PP
GATED = K.GATED_DIR
OPENING = '2026-12-04T22:20:00Z'   # ### the opening row, step 1 (data/b779_steps.json row 1, relay e5295927), the ceiling's start ((R389)(3); data/b779_misses.txt (2))
CEILING_H, ED_BY_H, GATE_BY_H = 12, 4, 9
CEILING_END, ED_BY_AT, GATE_BY_AT = '2026-12-05T10:20:00Z', '2026-12-05T02:20:00Z', '2026-12-05T07:20:00Z'
SCANS = 'b779_close_scans'
CLOSING = 'b779_closing.txt'
ROOT_HEADER = 'Next act'
HOOK_BANK = 'data/b779_hook_refusals.txt'      # ### the hook's own bank, appended by the hook alone and never staged (data/b779_defects.txt (h))
CARRY_BANK = 'data/b779_carry_worklist.txt'    # ### the carry route's bank, never staged (data/b779_defects.txt (h))
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md')
LEDGERS_RELAY = ('data/act_roots.txt', 'data/b675_corrigenda.txt')
ORDER7 = (('PATHS', 'Paths to the Critical Line'), ('RES', 'The Residue of the Riemann Hypothesis'),
          ('INSTR', 'The Instructions in the Specification of \u03be(s), Stage by Stage'), ('SPEC', 'Spectral Inertness of the Product Formula'),
          ('WHICH', 'Which Structure Confines the Zeros?'), ('EXH', 'Exhaustive Enumeration as a Mathematical Method'),
          ('SIL', 'The Silence of Foundations'), ('THIRD', 'The Third Identity Element of Arithmetic'))
QUESTION = dict(PATHS=2, RES=3, INSTR=4, SPEC=5, WHICH=6, EXH=7, SIL=8, THIRD=9)
COMPANIONS = ('INSTR', 'SPEC', 'WHICH', 'EXH', 'SIL', 'THIRD')
B778_ROOT = '077fb4c1'
REG_FILE, REG_COMMIT, REG_SHA = 'data/b779_registrations.txt', 'e5295927', '2e6c76ebabe75630'   # ### data/b779_stepzero.txt :20
# ### (R389)(11) as written (ferry :31): the figures it gives; the [SRC-N] files, the reference lines of [MAP], the fact items of [O] and the
# ### entries of [W] it counts with no figure, each printed with its block's own count beside it
COUNT11 = dict(keys=161, src=18, frame=6, facts=8, registration=1, corrigendum=9, reads=2, papers=8)
# ### the frame paragraphs: FP-10 and FP-13 stand as part 3 of (R387) gives them (data/b777_texts.txt :47, :51); the six of [FP] are new (data/b779_texts.txt :41-:46)
FRAMES = (('FP-10', 'PATHS', 'b777_texts.txt', 47, False), ('FP-13', 'RES', 'b777_texts.txt', 51, False),
          ('FP-5', 'INSTR', 'b779_texts.txt', 42, True), ('FP-6', 'SPEC', 'b779_texts.txt', 43, True), ('FP-7', 'WHICH', 'b779_texts.txt', 44, True),
          ('FP-8', 'EXH', 'b779_texts.txt', 45, True), ('FP-9', 'SIL', 'b779_texts.txt', 46, True), ('FP-4', 'THIRD', 'b779_texts.txt', 41, True))
MAP_LN = {32: 'PATHS', 33: 'THIRD', 34: 'INSTR', 35: 'SPEC', 36: 'WHICH', 37: 'EXH', 38: 'SIL'}   # ### part 3's [MAP] (data/b779_texts.txt :32-:38); the Residue's keys add no line
MAP_WORD = dict(PATHS='PATHS', THIRD='THIRD IDENTITY', INSTR='INSTRUCTIONS', SPEC='SPECTRAL', WHICH='WHICH STRUCTURE', EXH='EXHAUSTIVE', SIL='SILENCE')
REF_SEC = {'PATHS_TO_THE_CRITICAL_LINE': 'PATHS', 'THE_RESIDUE_OF_RH': 'RES', 'Third_Identity_Element': 'THIRD', 'Seven_Mechanism_Classes': 'INSTR',
           'Spectral_Inertness': 'SPEC', 'Which_Structure_Confines': 'WHICH', 'Exhaustive_Enumeration': 'EXH', 'Silence_of_Foundations': 'SIL'}
SRCN_LN_NOSIZE = 29   # ### part 3 :29, the four files named by a digest's opening alone (data/b779_misses.txt (7); data/b779_defects.txt (f))
# ### the answers' branches and placings, each read from the events bank where the seat composed or placed it
BRANCH = {
    'INSTR': ('the answer`s second branch: the tools cannot take an amendment at the gate, so v5.0 entered as it stands and the four edits are carried; the amended text composed in memory only, 31,324 bytes, sha256 %s (data/b779_events.txt (32))',
              '2346eee965d20556fdb9b3316d6fa1fbb7732047fe43f0849fb1b2521eb8fbd2'),
    'SPEC': ('entered on the author`s placing of the account`s identifier at the edition`s :61, the entry tool`s refusal lifted there alone (tools/b779_safe.py PLACED ; data/b779_events.txt (33)) %s', ''),
    'EXH': ('the answer`s second branch, as at question 4: v3.1 entered as it stands and its classK replacement carried; the amended text composed in memory only, 23,815 bytes, sha256 %s (data/b779_events.txt (35))',
            '19dc161a6d007ea1f969c1a07fccd7c39288d68e4193c7ec178f4c4ece06bad7'),
    'SIL': ('the classK row at :218 carried under question 7`s (2), its replacement composed in memory only, 31,539 bytes, sha256 %s, and not put as a separate question (data/b779_events.txt (35), (36))',
            'cf357eb4dda3b33bdd5eec557db1bf708e4bb92147a8416f7b871792f3136fa7'),
}
PATH_RX = re.compile(r'(?i:[A-Z]:[\\/]+Users[\\/]+)|(?i:/[a-z]/Users/)')
# ### (R389)(12), ferry :33, one line each as the ruling names them; what b778's closing carries is quoted from it
CARRIED = (
    ('the act that computes and banks', 'the registration of (4), %(regf)s, committed alone at relay %(regc)s, sha256 %(regsha)s, its gate`s verdict PASS, no figure of it computed by this act ; [G5] (OPEN_TRAILS :%(G5)s) ; and b778`s [F6] (OPEN_TRAILS :%(F6)s) ((R389)(12))'),
    ('the Lean act`s second cut, under its own ruling', 'what b778`s closing carries to it, as its :%(lean_ln)s words it: "%(lean)s"'),
    ('the monograph`s next edition, v7.0', '[G2] (OPEN_TRAILS :%(G2)s) ; b778`s [F7] (OPEN_TRAILS :%(F7)s) ; and the lines of (7)(a), listed above by paper ((R389)(12))'),
    ('the next act that edits tools', '[G7] (OPEN_TRAILS :%(G7)s), entered as part 3 writes it ; the seat`s reading of its citation: %(g7r)s ((R389)(12))'),
    ('the deposit act', 'what b778`s closing carries to it, as its :%(dep_ln)s words it: "%(dep)s"'),
    ('the author`s hand (HELD)', 'what b778`s closing carries to it, as its :%(hand_ln)s words it: "%(hand)s"'),
)
# ### beyond (12), from this act's own banks and from what b778's closing carries that (12) does not name, one line each
CARRIED_OWN = (
    ('this act, as b778`s closing carries to it, and SERVED', 'its :%(s6_ln)s whole: "%(s6)s" -- served: the six companions and the next editions of Paths and the Residue entered ((11)(k)) ; b777`s [F3] (OPEN_TRAILS :20449) and b778`s [F2], [F3] and [F4] closed ((11)(e)) ; the six frames banked with their gates ((11)(d)) ; the re-cut of The Third Identity Element entered as v4.0 by its 29 keys'),
    ('each paper at its next edition, as b778`s closing carries it', 'its :%(ep_ln)s whole: "%(ep)s" -- the five items SERVED at this act, their fact items closed (OPEN_TRAILS :20507-:20515, (11)(e)) ; the four orders CARRIED as b778`s closing carries them ((11)(e`))'),
    ('each paper at its next edition', 'the items printed at its gate above, each carried by the author`s answer to its question (data/b779_author_words_preseal.txt) ; the Instructions` four edits of the answer to question 4 and Exhaustive Enumeration`s replacement of the answer to question 7 (1), each printed whole above with the amended text`s size and digest ; The Silence of Foundations` classK row under question 7`s (2) ; the four-colour reads of Exhaustive Enumeration (:188, :195) under question 7`s (3), the next ruling bringing the rows ; The Third Identity Element`s pointer to the monograph`s Appendix R (:128, key T40-12) and its Lehmer row (:256)'),
    ('Spectral Inertness of the Product Formula and the monograph, the fact item of (9)', '"The two merged contributions are not used by a kernel of the programme at its newest tag" (data/b779_mathlib.txt :%(ml)s)'),
    ('the act that computes and banks, standing as b778`s closing carries it', 'its :%(comp_ln)s whole: "%(comp)s"'),
    ('the next act that edits tools, standing as b778`s closing carries it', '%(tools8)s'),
    ('the next act that edits tools, from this act', 'the hook`s mask, which writes a refused command with the profile`s folder in it to the refusals bank, and the carry route`s copy of b778`s SP line (data/b779_defects.txt (h)) ; the card`s needle for the holds (g) ; the finder`s no-size matcher (f) ; the comparative reader`s noun rule, whose halt the citation check banks (i) ; the gate tool`s mode x on a second check of one paper (data/b779_events.txt (32)) ; the intake`s five needle shapes (data/b779_misses.txt (1)) ; b778`s close tool`s clean-line control, which carries the profile`s short name (tools/b778_close.py :180, a pushed file, not rewritten)'),
    ('the monograph`s next edition, v7.0, standing as b778`s closing carries it', 'its :%(k5a_ln)s whole, [F7] being named by (12) above: "%(k5a)s" ; its :%(k5_ln)s whole: "%(k5)s" ; the builder`s NOTE printed again at this act`s entries (data/b779_events.txt (33), (34), (36))'),
    ('the author`s hand', 'the entries of [W] returned unstruck (data/b779_author_words.txt :5, :13, :14, :16), each printed above as carried by that route ((10)) ; the citation check standing HALTED on one comparative, its halt read at data/b779_defects.txt (i)'),
)
W_EXPECT = ('13:09, at b778', '13:43, returned unstruck', '14:06, by paste', '14:18, by paste', '14:32, typed', '14:43, by paste', "At b778's root",
            '15:15, by paste', '15:32, typed', '15:58, returned unstruck', '16:07, returned unstruck', '16:17 and 16:20, typed', '16:33, returned unstruck',
            "The author's word for a clean gate, of 3 December 16:48")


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
    # ### a time with its fraction of a second where it carries one (the transcript's), so a wait is rounded once from the whole times
    # ### (repaired after the first dry, whose seconds were cut before the difference and stood a second off the events bank at five waits)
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


# ### ------------------------------------------------------------------ THE SCANS
def banks(exclude=()):
    out = sorted('data/' + f for f in os.listdir(D) if f.startswith(ACT + '_') and os.path.isfile(os.path.join(D, f))
                 and not f.endswith(('.gz', '.png')) and f not in exclude)
    return out + ['data/act_current.json']


def profile_name():
    return os.path.basename(os.path.expanduser('~'))


def profile_short():
    # ### the profile folder's short name, read from the system (never printed); empty where the system gives none or the long name itself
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
    sn = profile_short()
    out.append(('the profile folder`s short name read from the system (never printed)', bool(sn)))
    _k5, _h5, p5 = id_kinds('x %s y' % sn) if sn else ([], 0, 0)
    out.append(('PLANTED: a line carrying the profile folder`s short name alone counted (the arm b778`s tool lacked; the name never printed)', p5 == 1))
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
    L = ['%s -- (R389)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b779_close.py scans)' % (ACT, utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s'
         % ACT, '### own pass (_scan_both: the struck clauses of data/STRUCK_CLAUSES.md and the stems read from their owners, each excepted use apart); the',
         '### identifier scan by the gate`s kinds (tools/b779_gate.py ids_hit: the author`s name, ORCID, previous address and user name, the account), the',
         '### host`s folders by tools/standing/hostmask.py`s count, the profile`s folder by its long and short names read from the system (the short name',
         '### the arm b778`s tool lacked), and a profile path in its drive or shell form. By place, line and kind alone: no line`s text and no value printed.',
         '### A ferry hit is a string, not a fault; the reader rules each (data/b779_events.txt). The hook`s own bank (%s) and the carry' % HOOK_BANK,
         '### route`s bank (%s) are among the banks, counted as any other, and named apart under N5 on the closing page.' % CARRY_BANK, '',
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
    # ### every commit of the act in each repository: git rev-list from the act's start (the relay's f9cfaa73, the papers' dc2053ec, the gated
    # ### repository's 4804cde1, the first entry's parent) to HEAD -- the step rows' commits and the rows commits alike
    steps = jl('%s_steps.json' % ACT)['rows']
    safe = jl('%s_safe.json' % ACT)['entries']
    repos = (('relay', RELAY, K.PRE_RELAY, 'relay'), ('PLACE-papers', PP, K.PRE_PP, 'pp'),
             ('Leveled-Foundations-Safe', GATED, safe[ORDER7[0][0]]['commit']['parent'], None))
    out = []
    for name, repo, base, key in repos:
        commits = gout(repo, 'rev-list', '--reverse', '%s..HEAD' % base).split()
        rowc = [r['commit'] for r in steps if r['repo'] == key] if key else [safe[k]['commit']['sha'] for k, _t in ORDER7]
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


def registration():
    # ### (4) and N2: the block committed alone, the act's first commit, its blob's digest, the same bytes at HEAD and on disk; read only
    full = gout(RELAY, 'rev-parse', REG_COMMIT)
    files = gout(RELAY, 'show', '--name-only', '--format=', full).split()
    first = (gout(RELAY, 'rev-list', '--reverse', '%s..HEAD' % K.PRE_RELAY).split() or [''])[0]
    blob = git(RELAY, 'show', '%s:%s' % (full, REG_FILE))[1]
    head = git(RELAY, 'show', 'HEAD:%s' % REG_FILE)[1]
    disk = open(os.path.join(RELAY, *REG_FILE.split('/')), 'rb').read()
    ev = rd('%s_events.txt' % ACT).split(NL)
    pass_ln = [i for i, l in enumerate(ev, 1) if l.startswith('    (5) ') and 'VERDICT PASS' in l]
    readers = sorted(os.path.basename(p) for p in glob.glob(os.path.join(T, 'b779_*.py'))
                     if os.path.basename(p) != 'b779_close.py' and 'b779_registrations' in io.open(p, encoding='utf-8', errors='replace').read())
    tools_ = sorted(os.path.basename(p) for p in glob.glob(os.path.join(T, 'b779_*.py')))
    comp = [n for n in tools_ + [os.path.basename(b) for b in banks()] if re.search(r'(?i)weil|q0|zeta_?k|compute', n)]
    return dict(full=full, files=files, first=first == full, parent=gout(RELAY, 'rev-parse', full + '^'), sha=sha(blob), lines=blob.count(b'\n'),
                same=blob == head == disk and bool(blob), pass_ln=pass_ln, readers=readers, tools=len(tools_), comp=comp)


# ### ------------------------------------------------------------------ THE TRANSCRIPT'S QUESTIONS AND ANSWERS
def transcript():
    return os.path.join(os.path.expanduser('~'), '.claude', 'projects', 'D--', K.SESSION_ID + '.jsonl')


def asks():
    # ### each AskUserQuestion call with a time (the request copies carry none), its first question's text and header, its result's time and answers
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
        j = json.load(io.open(p, encoding='utf-8'))
        out.append((int(re.search(r'_put_(\d+)\.json$', p).group(1)), j))
    return out


def push_captures():
    t = rd('%s_relay_push-b779-preroot_push_out.txt' % ACT)
    return re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', t)


def events_waits():
    # ### the events bank's two figures for each question it times: from the push's capture or read-back to the answer, and from the question
    t = rd('%s_events.txt' % ACT)
    out = {}
    for m in re.finditer(r"Question (\d+) put as banked at (\d\d:\d\d:\d\dZ)[^\n]*?THE WAIT (\d+) min (\d+) s from the push's (?:read-back|capture) to the answer[^,\n]*, (\d+) min (\d+) s from the question", t):
        out[int(m.group(1))] = (int(m.group(3)) * 60 + int(m.group(4)), int(m.group(5)) * 60 + int(m.group(6)))
    for m in re.finditer(r"question (\d+) at (\d\d:\d\d:\d\dZ) \(:\d+\), answered at (\d\d:\d\d:\d\dZ) \(:\d+\), (\d+) min (\d+) s from the push's read-back \((\d\d:\d\d:\d\dZ)\) and (\d+) min (\d+) s from the question", t):
        out[int(m.group(1))] = (int(m.group(4)) * 60 + int(m.group(5)), int(m.group(7)) * 60 + int(m.group(8)))
    # ### the root question's form in (39), which names the question by its bank and header, not by its number (the fifth dry, after the root)
    for m in re.finditer(r'data/%s_put_(\d+)\.json, header "[^"]+"[^\n]*?THE WAIT (\d+) min (\d+) s from the push\'s (?:read-back|capture)(?: \(\d\d:\d\d:\d\dZ\))? to the answer, (\d+) min (\d+) s from the question' % ACT, t):
        out.setdefault(int(m.group(1)), (int(m.group(2)) * 60 + int(m.group(3)), int(m.group(4)) * 60 + int(m.group(5))))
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
        push = prior[-1] if (prior and q['header'] != 'Register') else None
        start = push or ask or j['at']
        ans = list(h['answers'].values())[0] if h and h['answers'] else None
        out.append(dict(k=k, header=q['header'], put=j['at'], ask=ask, push=push, start=start, end=end,
                        from_push=secs(push, end) if (push and end) else None, from_q=secs(ask, end) if (ask and end) else None,
                        prec_push=(tsf(end) - tsf(push)).total_seconds() if (push and end) else None,
                        prec_q=(tsf(end) - tsf(ask)).total_seconds() if (ask and end) else None,
                        hours=round(hours(start, end), 2) if end else None, answer=ans, asked=len(hits), events=evs.get(k)))
    return out


# ### ------------------------------------------------------------------ THE COUNT OF (11)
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


def preseal_answer(q):
    # ### the block tools/standing/append.py wrote for question q: its head's time and digest, its lines in the bank, and the answer's text whole
    L = rd('%s_author_words_preseal.txt' % ACT).split(NL)
    heads = [i for i, l in enumerate(L) if l.startswith('## APPENDED BY tools/standing/append.py AT ')]
    for n, i in enumerate(heads):
        m = re.match(r'^## APPENDED BY tools/standing/append\.py AT (\S+) FROM b779_word_q%d\.txt \(sha256 ([0-9a-f]+)\), VERBATIM:$' % q, L[i])
        if not m:
            continue
        j = heads[n + 1] if n + 1 < len(heads) else len(L)
        body = NL.join(L[i + 1:j]).rstrip(NL)
        a = re.search(r'" = "(.*)"$', body, re.S)
        last = i + 1 + body.count(NL)
        return dict(at=m.group(1), sha=m.group(2), lines='%d-:%d' % (i + 1, last + 1), text=a.group(1) if a else None)
    return None


def count11():
    e = jl('%s_editions.json' % ACT)
    keys = []
    for p in e['papers']:
        for r in p['rows']:
            keys.append((p['edition'].split('/')[-1], r['id'], r['kind'], r['verdict'] + ((' at :%s' % r['line']) if r.get('line') not in (None, '', '-') else '')))
    sj = jl('%s_sources.json' % ACT)
    src = []
    for r in sj['rows']:
        if r.get('held'):
            d_ = 'FOUND, %s bytes, sha256 %s, read again %s ; a work BIBLIOGRAPHY.md holds (at :%s), its read by a dated line at :%s' % (
                format(int(r['size']), ','), r['sha256'][:16], r.get('reread'), ', :'.join(str(x) for x in r.get('held_lines') or []) or '?', r.get('bib_line'))
        else:
            d_ = 'FOUND, %s bytes, sha256 %s, read again %s ; a row of BIBLIOGRAPHY.md`s section 11 at :%s under `%s`' % (
                format(int(r['size']), ','), r['sha256'][:16], r.get('reread'), r.get('bib_line'), r['key'])
        src.append((r['row'], d_))
    srcn = []
    for l in rd('%s_sources_find.txt' % ACT).split(NL):
        m = re.match(r'^  (N\d+)\s+\| file (\d+) \| ([\d,]+) bytes \| ([0-9a-f]{8,16}) \| RECEIVED', l)
        if m:
            srcn.append(('%s file %s' % (m.group(1), m.group(2)), '%s bytes, sha256 %s, RECEIVED by its size and digest and not used: in neither data/b779_sources.txt nor BIBLIOGRAPHY.md ((6))' % (m.group(3), m.group(4))))
    tx = rd('%s_texts.txt' % ACT).split(NL)
    nosize = re.findall(r'\b([0-9a-f]{8})\b', tx[SRCN_LN_NOSIZE - 1])
    # ### the reference lines: (8)'s rows by paper, and each entry of part 3's [MAP] beside the row that carries it
    rc = rd('%s_refcompare.txt' % ACT).split(NL)
    rows, sec, heads, bodyw = [], None, {}, {}
    for l in rc:
        m = re.match(r'^## (\S+) (?:v[\d.]+|\?) \(.*?\): ROWS (\d+) ; AGREES (\d+) ; DIFFERS (\d+) ; NOT IN THE MAP (\d+)', l)
        if m and m.group(1) in REF_SEC:
            sec = REF_SEC[m.group(1)]
            heads[sec] = tuple(int(m.group(i)) for i in (2, 3, 4, 5))
            continue
        if l.startswith('## '):
            sec = None
            continue
        m = re.match(r'^\s+(\S+): BODY WORKS WITH NO REFERENCE LINE (\d+), BESIDE (\d+)', l)
        if m and m.group(1) in REF_SEC:
            bodyw[REF_SEC[m.group(1)]] = (int(m.group(2)), int(m.group(3)))
        m = re.match(r'^  :(\d+) (.*?) \| MAP (.*?) \| (.*?) \| THE LINE: (.*?) \| (AGREES|DIFFERS.*|NOT IN THE MAP)\s*$', l)
        if m and sec:
            rows.append(dict(paper=sec, line=int(m.group(1)), opening=m.group(2), map=m.group(3).strip(), row=m.group(4), read=m.group(5), verdict=m.group(6)))
    foot_rc = [l for l in rc if l.startswith('### ### **REFCOMPARE:')]
    bw_tot = re.findall(r'BODY WORKS WITH NO REFERENCE LINE (\d+)', foot_rc[-1]) if foot_rc else []
    sec7 = [(i, l) for i, l in enumerate(rc, 1) if l.startswith('## (7) BY PART 3 :22:')]
    mapent = []
    for ln, code in sorted(MAP_LN.items()):
        m = re.match(r'^  (.+?) v[\d.]+: (.*)$', tx[ln - 1])
        if not m or MAP_WORD[code] not in m.group(1).upper():
            mapent.append((code, ln, 'THE LINE NOT READ AS THIS PAPER`S MAP', []))
            continue
        for ent in [x.strip().rstrip('.').strip() for x in m.group(2).split(' ; ') if x.strip()]:
            got = [r for r in rows if r['paper'] == code and r['map'] == ent]
            mapent.append((code, ln, ent, got))
    # ### the frame paragraphs: each banked in its gate bank's line (d), its read's line (d), and printed in no paper
    frames = []
    for fp, k, tf, ln, new in FRAMES:
        tl = rd(tf).split(NL)
        m = re.match(r'^  (FP-\d+), (.*?): "(.*)$', tl[ln - 1])
        gb = rd('%s_gate_%s.txt' % (ACT, k)).split(NL)
        dl = [i for i, l in enumerate(gb, 1) if l.startswith('## (d) THE FRAME: %s, relay data/%s :%d' % (fp, tf, ln))]
        gv = [l for l in gb if l.startswith('### ###')]
        pn = re.findall(r'\(d\) THE FRAME %s BANKED HERE, POINTERS (\d+)' % fp, gv[-1]) if gv else []   # ### the gate verdict's own wording (repaired after the first dry)
        gr = rd('%s_gate_read_%s.txt' % (ACT, k)).split(NL)
        di = [i for i, l in enumerate(gr) if l.startswith('## (d)')]
        sect = []
        if di:
            j = di[0] + 1
            while j < len(gr) and not gr[j].startswith('## '):
                j += 1
            sect = gr[di[0]:j]
        st = NL.join(sect)
        none_struck = ('NO POINTER STRUCK' in st) or ('No pointer struck' in st)
        struck_ln = [di[0] + 1 + n for n, l in enumerate(sect) if re.search(r'\bSTRUCK\b', l) and 'NOT STRUCK' not in l and 'NO POINTER STRUCK' not in l and 'No pointer struck' not in l]
        opening = m.group(3)[:80] if m else ''
        in_gate = bool(opening) and opening in NL.join(gb)
        in_paper = []
        for x in e['papers']:
            if opening and opening in git(PP, 'show', 'HEAD:%s' % x['edition'])[1].decode('utf-8', 'replace'):
                in_paper.append(x['edition'])
        for f in gout(GATED, 'ls-tree', '-r', '--name-only', 'HEAD').split(NL):
            if f.endswith('.md') and opening and opening in git(GATED, 'show', 'HEAD:%s' % f)[1].decode('utf-8', 'replace'):
                in_paper.append('the gated repository`s ' + f)
        frames.append(dict(fp=fp, k=k, tf=tf, ln=ln, new=new, found=bool(m) and m.group(1) == fp, dl=dl, pointers=pn[0] if pn else '?', read_ln=(di[0] + 1) if di else None,
                           none_struck=none_struck, struck_ln=struck_ln, in_gate=in_gate, in_paper=in_paper))
    lc = jl('%s_ledgers.json' % ACT)
    ot = ot_head()
    orders = []
    for f in lc['fact_items']:
        o_ = int(f['ot'])
        cl = [i for i, l in enumerate(ot, 1) if l.startswith('THE FACT ITEM AT OPEN_TRAILS :%d ' % o_) and ' at b779 under' in l]
        how = 'CLOSED' if cl and 'CLOSED at b779' in ot[cl[0] - 1] else ('SERVED IN THE EIGHT EDITIONS AND LEFT STANDING' if cl and 'SERVED IN THE EIGHT EDITIONS' in ot[cl[0] - 1] else 'NO CLOSING LINE')
        orders.append((o_, int(f['part3']), f['words'], ', '.join(f.get('keys') or []) or 'NO KEY', bool(f.get('keys_ok')), cl, how))
    carried = [(c['name'], int(c['entry'])) for c in lc['carried']]
    fj = jl('%s_facts.json' % ACT)
    facts = [(f['key'], int(f['line']), f['text'], ot[int(f['line']) - 1] == f['text']) for f in fj['fact_items']]
    cj = jl('%s_corrigendum.json' % ACT)
    cl_ = dict((m.group(1), i) for i, l in enumerate(rd('%s_corrigendum.txt' % ACT).split(NL), 1) for m in [re.match(r'^  \(([a-z]{2})\)', l)] if m)
    corr = [(c['item'], c.get('source') or '', c.get('as_source_holds_it'), cl_.get(c['item'].strip('()'), 'NOT FOUND')) for c in cj['corrigendum']]
    c98 = [i for i, l in enumerate(open(os.path.join(D, 'b675_corrigenda.txt'), encoding='utf-8').read().split(NL), 1) if l.lstrip().startswith('(98)')]
    reg = git(PP, 'show', 'HEAD:REGISTRY.md')[1].decode('utf-8').split(NL)
    regs = []
    for r in lc['registry']:
        hit = [i for i, l in enumerate(reg, 1) if l.startswith('| `REGISTRY.md:%d` | %s |' % (int(r['row']), r['id'])) and ('(`%s`)' % r['edition']) in l]
        regs.append((r['code'], r['id'], int(r['row']), r['edition'], hit))
    sf = jl('%s_safe.json' % ACT)['entries']
    papers = []
    for k, t in ORDER7:
        q = QUESTION[k]
        a = preseal_answer(q)
        rbk = sf[k]['readback']
        pin = rbk.get('papers_inside')
        papers.append(dict(k=k, title=t, commit=sf[k]['commit']['sha'], parent=sf[k]['commit']['parent'], at=sf[k]['commit']['at'], remote=rbk.get('remote_main') or '',
                           private=rbk.get('private'), as_wanted=rbk.get('as_wanted'), inside=len(pin) if isinstance(pin, (list, tuple, dict)) else pin, q=q, a=a))
    fl = dict((f[0], f[1]) for f in facts)
    return dict(keys=keys, src=src, srcn=srcn, nosize=nosize, rows=rows, heads=heads, bodyw=bodyw, bw_tot=int(bw_tot[-1]) if bw_tot else None, sec7=sec7,
                mapent=mapent, frames=frames, orders=orders, carried=carried, facts=facts, corr=corr, c98=c98, regs=regs, errata=lc.get('errata'),
                led_verdict=lc.get('verdict'), papers=papers, fj=fj, w=w_entries(fl))


def w_entries(fl):
    aw = rd('%s_author_words.txt' % ACT).split(NL)
    ent = [(i, l.strip()) for i, l in enumerate(aw, 1) if l.startswith('  ') and i > 3]
    pv = git(PP, 'show', 'HEAD:phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_4.md')[1].decode('utf-8', 'replace').split(NL)
    l13 = [i for i, l in enumerate(pv, 1) if 'Dirichlet, Linnik, Bombieri and A. I. Vinogradov' in l]
    l13b = [i for i, l in enumerate(pv, 1) if re.search(r"large sieve is Linnik", l)]
    j = lambda x: ', '.join(x) or 'NONE'
    disp = [
        'b778`s, as its closing prints them ; served at this act in Paths v1.4 and the Residue v2.4, the fact items of b778`s gates closed (OPEN_TRAILS :20507-:20515, part 3 :55), by keys %s' % j(keys_naming(r'b778 gate item|b778 defect')),
        'RETURNED UNSTRUCK, printed as carried by that route ((10)) ; in Paths v1.4 at :%s ("Dirichlet, Linnik, Bombieri and A. I. Vinogradov") and :%s (the large sieve Linnik`s), by keys %s' % (
            ', :'.join(str(x) for x in l13) or 'NOT FOUND', ', :'.join(str(x) for x in l13b) or 'NOT FOUND', j(keys_naming(r'sieve'))),
        'APPLIED by key %s in The Third Identity Element v4.0' % j(keys_naming(r'14:06')),
        'APPLIED by the 29 keys of The Third Identity Element v4.0 (T40-01 to T40-29), its fact item at OPEN_TRAILS :20499 closed (part 3 :53) ; the keys naming the author`s mark: %s' % j(keys_naming(r"author's mark")),
        'APPLIED by key %s' % j(keys_naming(r'14:32')),
        'APPLIED by keys %s (the count under its rule) and %s (the two senses of exhaustive)' % (j(keys_naming(r'14:43')), j(keys_naming(r'two senses of exhaustive'))),
        'THIS ACT, (R389): the six Day 1 companions and the next editions of Paths and the Residue, all eight entered ; the re-cut of The Third Identity Element as v4.0 by its 29 keys',
        'APPLIED by key %s: the companion retitled, its REGISTRY block giving both titles ((5)(g), data/b779_ledgers.txt) ; [G1] (OPEN_TRAILS :%s) carries the title to each citing paper`s next edition' % (j(keys_naming(r'15:15')), fl.get('[G1]')),
        'APPLIED by keys %s (the Mathlib sentence and the four contributions in the back matter) ; the question read by (9): data/b779_mathlib.txt, NAMES FOUND AND NOT USED' % j(keys_naming(r'Mathlib')),
        'RETURNED UNSTRUCK, printed as carried by that route ((10)) ; the registration committed alone at relay %s ((4)), [G5] (OPEN_TRAILS :%s) carrying it to the act that computes and banks' % (REG_COMMIT, fl.get('[G5]')),
        'RETURNED UNSTRUCK, printed as carried by that route ((10)) ; the margin stands in the registration as committed, nothing of it computed by this act',
        'APPLIED by key %s (the paper names the theorem certifying the condition)' % j(keys_naming(r'certif')),
        'RETURNED UNSTRUCK, printed as carried by that route ((10)) ; applied by keys %s in The Silence of Foundations v3.1' % j(keys_naming(r'genetic code|60/64|0\.08|as the score|proteome')),
        'APPLIED at (7)(b) for Paths and the Residue alone ; neither gate clean, each put to the author (questions 2 and 3) ; the six companions each on its own question by (7)(c)',
    ]
    ok = len(ent) == len(W_EXPECT) and all(t.startswith(w) for (_i, t), w in zip(ent, W_EXPECT))
    return dict(rows=[(i, t, disp[n] if ok else 'NOT READ: the entry is not the one the tool expects') for n, (i, t) in enumerate(ent)], ok=ok)


ITEM_MARK = re.compile(r"^(ITEM \(|FOR v7\.0|FOR THE AUTHOR'S READ|THE KEPT PRINT'S|\([ivx]+\) |\([a-z]\) |AGAINST |STAND|## )")


def read_items(k, rx):
    # ### an item's lines: every more indented line after it, and a line at its own indentation while the line before ends inside a sentence
    # ### and the line opens with no marker (repaired after the first closing dry, which cut five items at their first line: scratch
    # ### items779.py, 83 items, this rule wider than the first at those five alone)
    L = rd('%s_gate_read_%s.txt' % (ACT, k)).split(NL)
    out = []
    for i, l in enumerate(L):
        if re.match(rx, l):
            ind = len(l) - len(l.lstrip())
            j = i + 1
            while j < len(L) and L[j].strip():
                lj = len(L[j]) - len(L[j].lstrip())
                if lj > ind or (lj == ind and not L[j - 1].rstrip().endswith(('.', '."', '.)', '.**')) and not ITEM_MARK.match(L[j].lstrip())):
                    j += 1
                    continue
                break
            out.append((i + 1, j, ' '.join(x.strip() for x in L[i:j])))
    return out


def seat_verdict(k):
    L = rd('%s_gate_read_%s.txt' % (ACT, k)).split(NL)
    i = [n for n, l in enumerate(L) if l.startswith("## THE SEAT'S VERDICT")]
    if not i:
        return None, 'NO VERDICT SECTION'
    j = i[0] + 1
    out = []
    while j < len(L) and L[j].strip() and not L[j].startswith('## '):
        out.append(L[j].strip())
        j += 1
    return i[0] + 1, ' '.join(out)


def b778_lines(to):
    return [(i, l[len('  TO %s: ' % to):]) for i, l in enumerate(rd('b778_closing.txt').split(NL), 1) if l.startswith('  TO %s: ' % to)]


def quoted(to, n=0):
    t = b778_lines(to)
    return t[n] if len(t) > n else ('?', 'NOT FOUND')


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


def gate_head(k):
    g = rd('%s_gate_%s.txt' % (ACT, k)).split(NL)
    m = re.search(r', FOR (\w+) \(.*?\) at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)', g[0])
    v = [l for l in g if l.startswith('### ###')]
    apts = re.findall(r'AGAINST A PLACE TO STAND QUOTED, (\d+) LINES', v[-1]) if v else []   # ### the gate verdict's own wording (repaired after the first dry)
    return (m.group(1), m.group(2)) if m else (None, None), (v[-1] if v else 'NO VERDICT LINE'), (apts[0] if apts else '?')


def closing(mode):
    t0 = time.time()
    root_p = os.path.join(D, '%s_act_root.json' % ACT)
    root = json.load(io.open(root_p, encoding='utf-8')) if os.path.isfile(root_p) else None
    rb = read_backs()
    eds = editions()
    leds = ledgers()
    chg = pp_changes()
    RG = registration()
    W = waits()
    C = count11()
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
    now = utc()
    gates = sorted(os.path.basename(p) for p in glob.glob(os.path.join(D, '%s_gate_*.txt' % ACT)))
    face = glob.glob(os.path.join(D, '%s_registration_*' % ACT)) + glob.glob(os.path.join(D, '%s_face*' % ACT))
    scores = glob.glob(os.path.join(D, '%s_scores*' % ACT))
    prev = glob.glob(os.path.join(D, '%s_prev*' % ACT)) + glob.glob(os.path.join(D, '%s_*prevmode*' % ACT))
    rootq = [(k, j) for k, j in puts() if j['questions'][0]['header'] == ROOT_HEADER]
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    fl = dict((f[0], f[1]) for f in C['facts'])
    L = ['%s -- THE CLOSING RECORD, UNDER (R389): THE RULING OF THE SIX DAY 1 COMPANIONS, A RECORD ACT (%s; tools/b779_close.py closing)' % (ACT, now), '']
    L += ['### (R389)(2): the commits read back at each remote; each edition`s digest beside part 2`s; each ledger`s old bytes a prefix of its new; the address,',
          '### ferry and identifier scans over every commit and bank; the count of (11) with each item`s disposition; the hours by step with the waits apart; the',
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
    L += ['## (2), (5), N1: THE EDITIONS, EACH COMPOSITION`S DIGEST BESIDE PART 2`S, AND THE BLOB AT THE PAPERS` HEAD']
    for x in eds:
        L.append('  %-56s keys %d ; part 2 %s ; composed %s ; %s ; returned under (5)(b), (5)(d) or (5)(e) %s ; at HEAD %s %s ; its source at HEAD its bytes at the act`s start %s' % (
            x['edition'], x['keys'], x['part2'][:16], x['comp'][:16], x['verdict'], ', '.join(x['returned']) or 'NONE', (x['head'] or 'ABSENT')[:16],
            'EQUAL' if x['head'] == x['comp'] == x['part2'] else 'DIFFERS', x['src_same']))
    L += ['  (5)(a)-(c), the keys tool`s verdicts (data/b779_editions.txt, its two feet): %s' % ' '.join(l for l in rd('%s_editions.txt' % ACT).split(NL) if l.startswith('### ###'))]
    L += ['  (5)(e), the declarations read at their tags (data/b779_declarations.txt, its foot): %s' % foot('%s_declarations.txt' % ACT)]
    L += ['  (5)(f), the REGISTRY blocks, each naming its edition the copy of record (data/b779_ledgers.txt): %s' % ' ; '.join(
        '%s %s (row :%d) %s at REGISTRY :%s' % (g[0], g[1], g[2], g[3].split('/')[-1], ', :'.join(str(i) for i in g[4]) or 'NOT FOUND') for g in C['regs'])]
    L += ['  (5)(f), the ERRATA lines, one for each edition: %s (data/b779_ledgers.txt)' % ' ; '.join(
        '%s %s%s' % (x['code'], x['kind'], (' %s of %s' % (x['facts'].get('version'), x['facts'].get('date'))) if x['kind'] == 'DEPOSITED' else '') for x in (C['errata'] or []))]
    L += ['  (5)(f), (g), the ledgers tool`s foot: %s' % (C['led_verdict'] or 'NONE')]
    L += ['  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join('%s %s' % (s_, p_) for s_, p_ in chg)), '']
    # ### the registration
    L += ['## (4), N2: THE REGISTRATION OF PART 3`S BLOCK [REG], COMMITTED ALONE BEFORE ITS DATA',
          '  %s at relay %s, its parent %s (the act`s start %s) ; the files the commit takes: %s ; the act`s first commit %s ; %d lines, sha256 %s (wanted %s) %s ; the same bytes at HEAD and on disk %s ; read back at the relay`s remote above' % (
              REG_FILE, RG['full'][:8], RG['parent'][:8], K.PRE_RELAY[:8], ', '.join(RG['files']), RG['first'], RG['lines'], RG['sha'][:16], REG_SHA,
              'EQUAL' if RG['sha'].startswith(REG_SHA) else 'DIFFERS', RG['same']),
          '  tools/registration_gate.py`s verdict over it: PASS, as data/b779_events.txt :%s and data/b779_stepzero.txt :20 bank it ; the order of its commit after the ferry`s bank on disk, uncommitted, a departure from (4)`s letter on the author`s word to question 1 (data/b779_author_words_preseal.txt :4-:6 ; data/b779_events.txt (4))' % (
              ', :'.join(str(x) for x in RG['pass_ln']) or 'NOT FOUND'),
          '  no figure of Q0 or zeta_K on its family computed by this act: the act`s tools naming the registration`s bank %s (the facts tool reads its blob and its adding commit for [G5] ; the worklist holds its commit as a constant) ; the act`s %d tools and its banks by name, none a computation of it: %s -- read by name and by what reads the bank, not by every line' % (
              ', '.join(RG['readers']) or 'NONE', RG['tools'], ', '.join(RG['comp']) or 'NONE'),
          '  [G5] carries it to the act that computes and banks (OPEN_TRAILS :%s)' % fl.get('[G5]'), '']
    # ### ledgers
    L += ['## (2): THE LEDGERS, EACH ONE`S OLD BYTES A PREFIX OF ITS NEW (the papers` from %s to HEAD, the relay`s from %s to the working file)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-26s %10d to %10d bytes ; a prefix %s ; lines added %d' % l for l in leds]
    L += ['']
    # ### scans
    L += ['## (2): THE SCANS',
          '  the address scan over the act`s commits and banks (data/b779_address_scan.txt, its foot): %s' % addr,
          '  the per-commit scans (data/b779_address_scan_commits.txt): %d rows, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the gated repository`s eight commits: not among the address scan`s places; each screened at its stage by the entry tool`s identifier kinds, one placing (Spectral Inertness :61, the author`s answer to question 5) (data/b779_safe.txt)',
          '  the ferry and identifier scans over every bank (data/b779_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
          '  the same scans over the %d banks written or changed since that bank: ferry hits %d ; identifier kinds %d banks ; host forms %d ; profile name %d ; profile paths %d%s' % (
              len(arows), len(ahits), sum(1 for r in arows if r['kinds']), sum(r['host'] for r in arows), sum(r['profile'] for r in arows),
              sum(r['ppath'] for r in arows), (' -- ' + '; '.join('%s :%d col %d %s' % h for h in ahits)) if ahits else '')]
    allrows = dict((r['bank'], r) for r in (sc['rows'] if sc else []))
    allrows.update(dict((r['bank'], r) for r in arows))
    fb = [r for b_, r in sorted(allrows.items()) if flagged(r)]
    L += ['  the banks holding an identifier kind, a host form, the profile name or a profile path, by bank, no form printed: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in fb) if fb else 'NONE'), '']
    # ### the count of (11)
    nmap = len([m_ for m_ in C['mapent'] if m_[2] != 'THE LINE NOT READ AS THIS PAPER`S MAP'])
    c = dict(keys=len(C['keys']), src=len(C['src']), srcn=len(C['srcn']), map=nmap, frame=sum(1 for f in C['frames'] if f['new']),
             orders=len(C['orders']), closed=sum(1 for o in C['orders'] if o[6] == 'CLOSED'), carried=len(C['carried']),
             facts=sum(1 for f in C['facts'] if re.match(r'^\[G\d\]$', f[0])), registration=1 if RG['first'] and RG['files'] == [REG_FILE] else 0,
             corrigendum=len(C['corr']), w=len(C['w']['rows']), reads=2 if foot('%s_mathlib.txt' % ACT).startswith('### ### **THE READS ON MATHLIB') else 0,
             papers=len(C['papers']))
    L += ['## (11) THE COUNT, ONE DISPOSITION EACH, NONE SILENT: keys %d ; [SRC] rows %d and [SRC-N] files %d (%d received, %d named by a digest`s opening alone and not asked) ; reference lines of [MAP] %d ; frame paragraphs of [FP] %d ; fact items of [O] served %d (closed %d) and items carried %d ; fact items of [F] %d ; the registration %d ; corrigendum lines %d ; entries of [W] %d ; reads of (9) %d ; editions of (7) %d' % (
        c['keys'], c['src'], c['srcn'] + len(C['nosize']), c['srcn'], len(C['nosize']), c['map'], c['frame'], c['orders'], c['closed'], c['carried'], c['facts'],
        c['registration'], c['corrigendum'], c['w'], c['reads'], c['papers'])]
    L += ['### (a) THE 161 KEYS OF PART 2 IN EIGHT PAPERS (data/b779_editions.json) -- edition | key | kind | disposition']
    L += ['  %-38s %-8s %-14s %s' % k for k in C['keys']]
    L += ['### (b) THE EIGHTEEN ROWS OF PART 3`S BLOCK [SRC] (data/b779_sources.txt and .json)']
    L += ['  %-8s %s' % s_ for s_ in C['src']]
    L += ['### (b`) THE FILES OF [SRC-N] (data/b779_sources_find.txt), RECEIVED AND NOT USED, NAMED ONCE ((6)): %d files with a size on four lines of part 3 (:25-:28), each RECEIVED ; and %d named on its :29 by a digest`s opening alone (%s), not asked by the finder, neither confirmed nor read, in neither bank (data/b779_misses.txt (7) ; the finder`s count 5 for these, data/b779_defects.txt (f))' % (
        len(C['srcn']), len(C['nosize']), ', '.join(C['nosize']))]
    L += ['  %-10s %s' % s_ for s_ in C['srcn']]
    L += ['### (c) THE REFERENCE LINES OF BLOCK [MAP] (data/b779_texts.txt :32-:38), EACH ENTRY BESIDE THE ROW (8)`s TOOL SETS IT BY (data/b779_refcompare.txt): paper | entry | its line in the edition and the tool`s verdict']
    for code, ln, ent, got in C['mapent']:
        L.append('  %-6s :%d %-60s | %s' % (code, ln, ent[:60], ' ; '.join(':%d %s' % (r['line'], r['verdict'][:70]) for r in got) or 'NO LINE'))
    L += ['  (8) by paper (rows | agrees | differs | not in the map ; body works with no reference line, the kept tool and the run beside): %s' % ' ; '.join(
        '%s %d | %d | %d | %d ; %s' % (k, C['heads'].get(k, (0, 0, 0, 0))[0], C['heads'].get(k, (0, 0, 0, 0))[1], C['heads'].get(k, (0, 0, 0, 0))[2], C['heads'].get(k, (0, 0, 0, 0))[3],
                                        '%d, %d' % C['bodyw'][k] if k in C['bodyw'] else '?') for k, _t in ORDER7)]
    L += ['  the lines no laid map holds, each read by part 3 :22: %s (data/b779_refcompare.txt :%s, each line`s disposition there) ; each DIFFERS row and each body work with no line an item at its paper`s gate ((8)), listed under (7) below' % (
        C['sec7'][0][1][3:] if C['sec7'] else 'NOT FOUND', C['sec7'][0][0] if C['sec7'] else '?')]
    L += ['### (d) THE FRAME PARAGRAPHS: THE SIX OF [FP] (FP-4 TO FP-9) AND THE TWO STANDING BESIDE THEM (FP-10, FP-13), EACH BANKED WITH ITS PAPER`S GATE BANK AND PRINTED IN NO PAPER, EACH POINTER READ']
    for f in C['frames']:
        L.append('  %s for %s (%s, data/%s :%d)%s: banked at data/b779_gate_%s.txt :%s, its text there %s ; pointers listed %s ; the seat`s read at data/b779_gate_read_%s.txt :%s, %s ; its opening words in no edition at the papers` HEAD and no paper of the gated repository: %s' % (
            f['fp'], f['k'], 'one of the six' if f['new'] else 'standing, not counted in the six', f['tf'], f['ln'], '' if f['found'] else ' -- THE LINE NOT FOUND',
            f['k'], ', :'.join(str(x) for x in f['dl']) or 'NOT FOUND', 'FOUND' if f['in_gate'] else 'NOT FOUND', f['pointers'], f['k'], f['read_ln'] or '?',
            ('NO POINTER STRUCK' if f['none_struck'] and not f['struck_ln'] else ('STRUCK at :' + ', :'.join(str(x) for x in f['struck_ln']))),
            'HOLDS' if not f['in_paper'] else ('FOUND IN ' + ', '.join(f['in_paper']))))
    L += ['### (e) THE FACT ITEMS OF [O] SERVED, EACH BY ONE LINE OF OPEN_TRAILS IN THE BLOCK`S WORDS (data/b779_ledgers.txt and .json): the item`s line | part 3 | its words | the keys it names, each applied | the line']
    L += ['  OPEN_TRAILS :%d part 3 :%d | %s | %s %s | %s' % (o[0], o[1], o[2], o[3], 'APPLIED' if o[4] else 'NOT ALL APPLIED',
                                                            ('%s, the line at :%s' % (o[6], ', :'.join(str(x) for x in o[5]))) if len(o[5]) == 1 else 'THE LINE FOUND %d TIMES' % len(o[5])) for o in C['orders']]
    L += ['### (e`) THE ITEMS [O] CARRIES, ONE LINE EACH, AS b778`S CLOSING CARRIES THEM (in data/b779_ledgers.txt, none written to OPEN_TRAILS)']
    L += ['  %s (its entry OPEN_TRAILS :%d): CARRIED, standing as b778`s closing carries it' % x for x in C['carried']]
    L += ['### (f) THE EIGHT FACT ITEMS [G1] TO [G8] OF [F], EACH ONE LINE OF OPEN_TRAILS AT THE EDITION IT NAMES (the papers` HEAD; data/b779_facts.txt)']
    L += ['  %-5s OPEN_TRAILS :%d %s ; %s' % (f[0], f[1], 'EQUAL TO THE BANK' if f[3] else 'DIFFERS FROM THE BANK', f[2][:220]) for f in C['facts']]
    L += ['  the seat`s reading of [G7]`s citation (data/b779_facts.json): %s' % (C['fj'].get('reading_g7') or 'NONE')]
    L += ['### (g) THE REGISTRATION OF (4): %s, committed alone at relay %s, sha256 %s ; [G5] at OPEN_TRAILS :%s ; disposition: COMMITTED ALONE AND READ BACK, CARRIED to the act that computes and banks' % (
        REG_FILE, RG['full'][:8], RG['sha'][:16], fl.get('[G5]'))]
    L += ['### (h) THE CORRIGENDUM, (an) TO (av) (data/b779_corrigendum.txt and .json; row (98) of data/b675_corrigenda.txt at :%s): each line entered, each open to the author`s strike, its read cited by its line in the bank' % (
        ', :'.join(str(x) for x in C['c98']) or 'NOT FOUND')]
    L += ['  %-4s %s, as the source holds it %s ; ENTERED ; its read at data/b779_corrigendum.txt :%s' % x for x in C['corr']]
    L += ['### (i) THE ENTRIES OF [W] (data/b779_author_words.txt, under its head at :2; part 3 :145-:159): %d entries, each with its disposition%s' % (
        c['w'], '' if C['w']['ok'] else ' -- THE ENTRIES NOT AS THE TOOL EXPECTS')]
    for i, t, d_ in C['w']['rows']:
        L += ['  :%d %s' % (i, t), '      %s' % d_]
    ml = [i for i, l in enumerate(rd('%s_mathlib.txt' % ACT).split(NL), 1) if 'The two merged contributions are not used by a kernel' in l]
    L += ['### (j) THE TWO READS OF (9) (data/b779_mathlib.txt): (a) the four requests REGISTRY :108 names, read ; (b) each declaration of the merged requests searched in each kernel at its newest tag ; its foot: %s ; (9)`s sentence at :%s, CARRIED as a fact item for Spectral Inertness and the monograph by a line of (12) below' % (
        foot('%s_mathlib.txt' % ACT), ', :'.join(str(x) for x in ml) or 'NOT FOUND')]
    L += ['### (k) THE EIGHT EDITIONS OF (7), IN ITS ORDER, EACH AT THE GATE AND EACH ON THE AUTHOR`S WORD (data/b779_gate_<KEY>.txt, data/b779_gate_read_<KEY>.txt, data/b779_safe.txt and .json)']
    wq = dict((w['k'], w) for w in W)
    for p_ in C['papers']:
        (gk, gt), gv, apts = gate_head(p_['k'])
        sv_ln, sv = seat_verdict(p_['k'])
        w = wq.get(p_['q'])
        a = p_['a'] or {}
        L.append('  %s %s: the gate begun %s (its bank :1), its verdict: %s' % (p_['k'], p_['title'], (gt or '?')[11:19], gv))
        L.append('      the seat`s read, its verdict at :%s: %s' % (sv_ln or '?', sv[:600] + (' ... (the verdict whole in the read bank)' if len(sv) > 600 else '')))
        L.append('      question %d (data/b779_put_%d.json) asked %s, answered %s ; the answer banked at data/b779_author_words_preseal.txt :%s (%s, sha256 %s): "%s"' % (
            p_['q'], p_['q'], (w['ask'] or '?')[11:19] if w else '?', (w['end'] or 'UNANSWERED')[11:19] if w else '?', a.get('lines', '?'), a.get('at', '?'), a.get('sha', '?'),
            (a.get('text') or 'NOT FOUND').replace(NL, ' / ')[:180] + ('...' if a.get('text') and len(a['text']) > 180 else '')))
        br = BRANCH.get(p_['k'])
        if br:
            okd = (not br[1]) or (br[1] in rd('%s_events.txt' % ACT))
            L.append('      %s%s' % (br[0] % br[1], '' if okd else ' -- THE DIGEST NOT FOUND IN THE EVENTS BANK'))
        L.append('      entered: the gated repository`s commit %s on %s at %s, after the answer %s ; the remote main read back %s ; private %s ; as wanted %s ; papers inside %s ; lines of the sweep against A Place to Stand %s' % (
            p_['commit'][:8], p_['parent'][:8], p_['at'][11:19], (w and w['end'] and ts(p_['at']) > ts(w['end'])) or False, p_['remote'][:8], p_['private'], p_['as_wanted'], p_['inside'], apts))
    L += ['']
    # ### (7)(a), (c): the items at each gate, the answers of questions 4 and 7 whole, the lines for v7.0 and for the author's read
    L += ['## (7)(c), (8): THE ITEMS AT EACH GATE, EACH CARRIED TO ITS PAPER`S NEXT EDITION BY THE AUTHOR`S ANSWER (data/b779_gate_read_<KEY>.txt)']
    for k, _t in ORDER7:
        for a_, b_, x in read_items(k, r"^\s+(ITEM \([a-z]\)-\d+[,:]|THE KEPT PRINT'S ITEMS?,)"):
            L.append('  %s :%d-:%d %s' % (k, a_, b_, x))
    L += ['### THE AUTHOR`S TYPED ANSWERS AT OPTION 3, WHOLE (questions 4 and 7), THE EDITS CARRIED AS THE SECOND BRANCHES SAY']
    for k, q in (('INSTR', 4), ('EXH', 7)):
        a = preseal_answer(q) or {}
        L.append('  question %d, data/b779_author_words_preseal.txt :%s: "%s"' % (q, a.get('lines', '?'), (a.get('text') or 'NOT FOUND').replace(NL, ' / ')))
    L += ['', '## (7)(a), (12): THE LINES FOR THE MONOGRAPH`S NEXT EDITION, v7.0, AND THE LINES FOR THE AUTHOR`S READ, FROM THE SEAT`S READ BANKS']
    for k, t in ORDER7:
        for a_, b_, x in read_items(k, r'^\s+FOR v7\.0'):
            L.append('  %s :%d-:%d %s' % (k, a_, b_, x))
    for k, t in ORDER7:
        for a_, b_, x in read_items(k, r"^\s+FOR THE AUTHOR'S READ"):
            L.append('  %s :%d-:%d %s' % (k, a_, b_, x))
    L += ['']
    lean_ln, lean = quoted('the Lean act`s second cut, under its own ruling')
    comp_ln, comp = quoted('the act that computes and banks')
    dep_ln, dep = quoted('the deposit act')
    hand_ln, hand = quoted('the author`s hand (HELD)')
    k5_ln, k5 = quoted('the monograph`s next edition, v7.0', 1)
    k5a_ln, k5a = quoted('the monograph`s next edition, v7.0', 0)
    s6_ln, s6 = quoted('the act for the six Day 1 companions')
    ep_ln, ep = quoted('each paper at its next edition')
    tools8 = ' ; '.join('its :%s whole: "%s"' % (i, t) for i, t in b778_lines('the next act that edits tools')) or 'NOT FOUND'
    car = dict((n, e_) for n, e_ in C['carried'])
    sub = dict(regf=REG_FILE, regc=RG['full'][:8], regsha=RG['sha'][:16], G5=fl.get('[G5]'), F6=car.get('[F6]'), G2=fl.get('[G2]'), F7=car.get('[F7]'),
               G7=fl.get('[G7]'), g7r=C['fj'].get('reading_g7') or 'NONE', lean_ln=lean_ln, lean=lean, comp_ln=comp_ln, comp=comp, dep_ln=dep_ln, dep=dep,
               hand_ln=hand_ln, hand=hand, k5_ln=k5_ln, k5=k5, k5a_ln=k5a_ln, k5a=k5a, s6_ln=s6_ln, s6=s6, ep_ln=ep_ln, ep=ep, tools8=tools8, ml=', :'.join(str(x) for x in ml) or 'NOT FOUND')
    L += ['## (12) CARRIED TO THE ACTS AFTER, ONE LINE EACH']
    L += ['  TO %s: %s' % (a, b % sub) for a, b in CARRIED]
    L += ['### beyond (12), from this act`s own banks and from what b778`s closing carries that (12) does not name']
    L += ['  TO %s: %s' % (a, b % sub) for a, b in CARRIED_OWN]
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b779_steps.json), THE WAITS APART']
    L += ['### row | repository | commit | at | phase | hours since the row before | of which a wait (each wait from the relay`s push capture before its question, or from the question where none, to the answer)']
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
    L += ['### by phase: phase | rows | hours | of which waits | hours less the waits (under (7)(c) the seat ran the next gate while a question waited, so the hours less the waits understate the work)']
    L += ['  %-12s %3d %6.2f %6.2f %6.2f' % (p_, n_, h_, w_, h_ - w_) for p_, n_, h_, w_ in ph]
    tot_h, tot_w = sum(x[2] for x in ph), sum(x[3] for x in ph)
    L += ['  %-12s %3d %6.2f %6.2f %6.2f   (the opening row %s to the last row %s)' % ('all', len(steps), tot_h, tot_w, tot_h - tot_w, OPENING[11:19], steps[-1]['at'][11:19])]
    L += ['### THE WAITS FOR THE AUTHOR`S WORD: question | header | the push`s capture | asked | answered | from the push | from the question | the events bank`s two figures']
    for w in W:
        e_ = w['events']
        # ### the events bank took its waits to the second, some cut and some rounded (the second and third dries): a figure within one
        # ### second of the wait from the whole times is the bank's, and the label says where the bank cut where this page rounds
        if e_ and e_[0] == w['from_push'] and e_[1] == w['from_q']:
            agree = 'AGREES'
        elif e_ and w['prec_push'] is not None and abs(e_[0] - w['prec_push']) < 1.0 and abs(e_[1] - w['prec_q']) < 1.0:
            agree = 'AGREES WITHIN THE SECOND, THE BANK CUTTING %s WHERE THIS PAGE ROUNDS' % ' AND '.join(
                x for x, y in (('THE FIRST', e_[0] != w['from_push']), ('THE SECOND', e_[1] != w['from_q'])) if y)
        else:
            agree = 'DIFFERS'
        L.append('  q%d %-12s %s %s %s %-14s %-14s ; events: %s' % (w['k'], w['header'], (w['push'] or 'none before it')[11:19] if w['push'] else 'none before it',
                                                                  (w['ask'] or '?')[11:19], (w['end'] or 'UNANSWERED')[11:19], ms(w['from_push']), ms(w['from_q']),
                                                                  ('%s, %s, %s' % (ms(e_[0]), ms(e_[1]), agree)) if e_ else 'NO FIGURE IN THE BANK'))
    secs_ = sum((tsf(w['end']) - tsf(w['start'])).total_seconds() for w in W if w['end'])
    span_a, span_b = tsf(OPENING), tsf(steps[-1]['at'])
    inside = sum(max(0.0, (min(span_b, tsf(w['end'])) - max(span_a, tsf(w['start']))).total_seconds()) for w in W if w['end'])
    before = ['q%d (%s, %s to %s)' % (w['k'], w['header'], w['start'][11:19], w['end'][11:19]) for w in W if w['end'] and tsf(w['end']) <= span_a]
    L += ['  all waits %.2f h (%d s, from the times, each from its start as above) ; inside the step rows` span from the opening row %s to the last row %.2f h (%d s), the figure of the hours by step ; before the opening row, outside that span: %s ; the figures as rounded to the hundredth sum to %.2f h' % (
        secs_ / 3600.0, secs_, OPENING[11:19], inside / 3600.0, inside, ', '.join(before) or 'NONE', sum(w['hours'] or 0 for w in W))]
    used = hours(OPENING, now)
    ed_at = jl('%s_editions.json' % ACT)['at']
    last_gate = max(gate_head(k)[0][1] or OPENING for k, _t in ORDER7)
    L += ['## THE CEILING ((R389)(3)): %d hours from the opening row %s, ending %s, the waits inside them ; at this page %.2f h, within by %.2f h ; (5)`s eight editions written in one run at %s (data/b779_editions.json), hour %.2f, before hour %d (%s) ; the last of (7)`s gates begun at %s, hour %.2f, before hour %d (%s) ; nothing dropped by (3)`s default (data/b779_price.txt, its foot)' % (
        CEILING_H, OPENING, CEILING_END, used, CEILING_H - used, ed_at[11:19], hours(OPENING, ed_at), ED_BY_H, ED_BY_AT[11:19], last_gate[11:19],
        hours(OPENING, last_gate), GATE_BY_H, GATE_BY_AT[11:19]), '']
    # ### the order taken, as data/b779_misses.txt (3) says the closing prints it (added after the first dry)
    runs = []
    for n, r in enumerate(steps, 1):
        if runs and runs[-1][0] == r['phase']:
            runs[-1][2] = n
        else:
            runs.append([r['phase'], n, n])
    L += ['## THE ORDER TAKEN ((3) ; data/b779_misses.txt (3)), by the step rows` phases in their order: %s ; the declarations of (5)(e) (Component 1`s first part), the keys tool with the eight editions and the ledgers of (5)(f) and (g) came directly after step zero, and the corrigendum of (1) and the sources of (6) after them' % (
        ' ; '.join('%s, %s' % (p, ('row %d' % a) if a == b else 'rows %d-%d' % (a, b)) for p, a, b in runs)), '']
    # ### root
    L += ['## (14) THE ROOT AND THE ROOT`S ANSWER']
    if root:
        last = [l for l in rd('act_roots.txt').split(NL) if l.strip()][-1].split()
        L += ['  the act root %s, chained from %s (%s) over %d items ; data/act_roots.txt`s last line names %s %s ; at %s' % (
            root['root'], root['previous'][:8], root.get('previous_act'), len(root['items']), last[0], last[1][:8], root.get('at'))]
        jt_ = git(RELAY, 'ls-files', '--error-unmatch', 'data/%s_act_root.json' % ACT)[0] == 0
        rc_ = gout(RELAY, 'log', '-n', '1', '--format=%h', '--', 'data/%s_act_root.txt' % ACT)[:8]
        L += ['  the root committed in data/act_roots.txt and data/%s_act_root.txt at relay %s ; its json data/%s_act_root.json %s, host forms %d, profile paths %d' % (
            ACT, rc_ or 'NONE', ACT, 'TRACKED' if jt_ else 'UNTRACKED', HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))]
    else:
        L += ['  ### NO ACT ROOT BANKED (data/b779_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b779_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s): %s' % (w['end'] or 'NONE', w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED']
    L += ['']
    # ### N1-N5
    n1 = all(x['verdict'] == 'EQUAL' and not x['returned'] and x['head'] == x['comp'] == x['part2'] and x['src_same'] for x in eds)
    n2 = RG['first'] and RG['files'] == [REG_FILE] and RG['sha'].startswith(REG_SHA) and RG['same'] and bool(RG['pass_ln']) and not RG['comp']
    figs = dict(keys=c['keys'], src=c['src'], frame=c['frame'], facts=c['facts'], registration=c['registration'], corrigendum=c['corrigendum'], reads=c['reads'], papers=c['papers'])
    n3 = figs == COUNT11 and c['w'] == len(W_EXPECT) and C['w']['ok'] and c['srcn'] == 7 and len(C['nosize']) == 4 and all(m_[3] for m_ in C['mapent'])
    gate_keys = ['%s_gate_%s.txt' % (ACT, k) for k, _t in ORDER7]
    other = [g_ for g_ in gates if g_ not in gate_keys and not g_.startswith('%s_gate_read_' % ACT)]
    times = [gate_head(k)[0] for k, _t in ORDER7]
    in_order = [t_[0] for t_ in times] == [k for k, _t in ORDER7] and all(t_[1] for t_ in times) and sorted(t_[1] for t_ in times) == [t_[1] for t_ in times]
    entries_order = [p_['at'] for p_ in C['papers']] == sorted(p_['at'] for p_ in C['papers'])
    words = [(p_['k'], wq.get(p_['q'])) for p_ in C['papers']]
    worded = all(w and w['end'] and ts(p_['at']) > ts(w['end']) for (k_, w), p_ in zip(words, C['papers']))
    last_p = C['papers'][-1]
    gated_rm = [r['remote'] for r in rb if r['repo'] == 'Leveled-Foundations-Safe']
    twelve = last_p['inside'] == 12 and bool(gated_rm) and (gated_rm[0] or '') == last_p['commit']
    n4 = in_order and entries_order and worded and not other and twelve
    actb = [r for b_, r in sorted(allrows.items()) if b_ not in (HOOK_BANK,)]
    hb = allrows.get(HOOK_BANK)
    bad_act = [r for r in actb if r['host'] or r['profile'] or r['ppath'] or r['kinds']]
    rb_ok = all(v in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN') for r in rb for _c, v in r['rows'])
    root_clean = root is None or (HM.count(open(root_p, encoding='utf-8').read()) == 0 and path_forms(open(root_p, encoding='utf-8').read()) == 0)
    n5 = sc is not None and rb_ok and not bad_act and root_clean and not face and not scores and not prev
    L += ['## THE NAVIGATOR`S EXPECTATIONS (ferry :71), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- each edition`s composition equal to part 2`s expected digest and its blob at the papers` HEAD the same, its source unchanged ; its arm "or differs from it by a key returned under (5)(d) or (5)(e) alone" VACUOUS, every row of [SRC] FOUND and the three keys of (5)(e) found as they give it (data/b779_misses.txt (4), (5)), so N1 tested the anchors and the compositions alone' % (
              'HOLDS' if n1 else 'DOES NOT HOLD'),
          '  (N2) %s -- the registration committed alone (%s), the act`s first commit (%s), its sha256 %s, the same bytes at HEAD and on disk (%s), read back at the relay`s remote (above), before every other bank of the act, the gate`s verdict PASS at its banking ; no figure of Q0 or zeta_K computed: no tool or bank of the act by name a computation of it, the tools naming its bank (%s) reading its blob and its commit for [G5] or holding the commit -- a reading by name and by reader, not a proof that no line computes' % (
              'HOLDS' if n2 else 'DOES NOT HOLD', ', '.join(RG['files']), RG['first'], RG['sha'][:16], RG['same'], ', '.join(RG['readers']) or 'NONE'),
          '  (N3) %s -- (11)`s figures %s ; the count %s ; with no figure in (11): the [SRC-N] files %d received (and %d named by a digest`s opening alone), the reference lines of [MAP] %d (each with its row: %s), the fact items of [O] served %d and carried %d, the entries of [W] %d' % (
              'HOLDS' if n3 else 'DOES NOT HOLD', ', '.join('%s %d' % kv for kv in sorted(COUNT11.items())), ', '.join('%s %d' % kv for kv in sorted(figs.items())),
              c['srcn'], len(C['nosize']), c['map'], 'ALL' if all(m_[3] for m_ in C['mapent']) else 'NOT ALL', c['orders'], c['carried'], c['w']),
          '  (N4) %s -- the gate banks` heads in (7)`s order and times: %s ; the entries in the same order %s ; each edition entered after the author`s answer to its question, printed with its time (%s) ; no other paper put to it (other gate banks: %s) ; after the last entry the gated repository holds %s papers, its remote main %s read back %s' % (
              'HOLDS' if n4 else 'DOES NOT HOLD', ' ; '.join('%s at %s' % (k_ or '?', (t_ or '?')[11:19]) for k_, t_ in times), entries_order,
              ' ; '.join('%s q%d answered %s, entered %s' % (p_['k'], p_['q'], ((w['end'] or '?')[11:19]) if w else '?', p_['at'][11:19]) for (k_, w), p_ in zip(words, C['papers'])),
              ', '.join(other) or 'NONE', last_p['inside'], last_p['commit'][:8], (gated_rm[0] or 'NONE')[:8] if gated_rm else 'NONE'),
          '  (N5) %s -- every commit before this page read back at its remote (%s) ; the act`s banks holding an identifier kind, a host form, the profile name or a profile path: %s (the carry worklist untracked, never staged, declared so in tools/b779_worklist.py`s head and out of the root`s items, data/b779_events.txt (40)) ; the hook`s own bank (%s, appended by the hook alone and never staged, data/b779_defects.txt (h)): host %s, profile %s, paths %s ; the act`s root json %s ; no face composed (%s) ; no score reader run (%s) ; no pass in an earlier act`s mode run (%s) ; the closing commit and its row read back in the closing message' % (
              'HOLDS TO THIS PAGE' if n5 else 'DOES NOT HOLD', 'ALL' if rb_ok else 'NOT ALL',
              '; '.join('%s (%s ; host %d, profile %d, paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in bad_act) or 'NONE',
              HOOK_BANK, hb['host'] if hb else '?', hb['profile'] if hb else '?', hb['ppath'] if hb else '?',
              ('host forms %d, profile paths %d' % (HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))) if root else 'NOT YET WRITTEN',
              'no face bank' if not face else ', '.join(os.path.basename(x) for x in face), 'no scores bank' if not scores else ', '.join(os.path.basename(x) for x in scores),
              'no such bank' if not prev else ', '.join(os.path.basename(x) for x in prev)), '']
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b779_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS (data/b779_defects.txt), EACH BY ITS HEAD ; (l) withdrawn by (m)']
    L += ['  ' + (re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l).group(1) if re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l) else l.strip()[:160]) for l in dfl]
    L += ['## THE EVENTS: (1) to (%s) (data/b779_events.txt) ; the hook`s refusals in its own bank, never staged, by kind: %s' % (
        ev[-1] if ev else '0', ', '.join('%s %d' % kv for kv in sorted(hk.items())) or 'NONE')]
    v = '### ### **b779 CLOSED AS A RECORD ACT: COMMITS READ BACK %s ; EDITIONS 8, N1 %s ; N2 %s ; LEDGERS %d, EACH A PREFIX %s ; THE COUNT %s (KEYS %d, [SRC] %d, [SRC-N] %d (%d RECEIVED, %d NOT ASKED), [MAP] %d, FRAMES %d, [O] %d WITH %d CARRIED, [F] %d, THE REGISTRATION %d, CORRIGENDUM %d, [W] %d, READS %d, EDITIONS OF (7) %d) ; N4 %s ; N5 %s ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', 'HOLDS' if n1 else 'DOES NOT HOLD', 'HOLDS' if n2 else 'DOES NOT HOLD', len(leds), 'ALL' if all(l[4] for l in leds) else 'NOT ALL',
        'EQUALS (11)`S' if n3 else 'DIFFERS', c['keys'], c['src'], c['srcn'] + len(C['nosize']), c['srcn'], len(C['nosize']), c['map'], c['frame'], c['orders'], c['carried'], c['facts'], c['registration'], c['corrigendum'],
        c['w'], c['reads'], c['papers'], 'HOLDS' if n4 else 'DOES NOT HOLD', 'HOLDS' if n5 else 'DOES NOT HOLD',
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
