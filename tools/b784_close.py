# -*- coding: utf-8 -*-
"""tools/b784_close.py -- b784, (R394)(2): THE RECORD CLOSE. b782's close tool (tools/b782_close.py, read whole at 09:40Z-09:44Z) set to
(R394): its scans carried with this act's names, unchanged in what they read; its page cut to this act's nine compositions, nine Status-cell
steps, nine editions, nine builder checks, nine gates, nine questions, the ledger lines of (4), the README of (8) and the waiting items of (3)(d);
the count of (10) in place of b782's (9); the carried lines of (11), each quoting what b783's closing carries where (11) names it; written by
the Write tool at Component 4 and committed before any run.

(2): "Its close is a record close in the words of (R390)(2), with this act's banks in G-ACTROOT-BANKED's list and data/b784_closing.txt as its
one closing page. It builds no Lean, computes nothing, dispatches nothing and deposits nothing."

What this tool changes from b782's: no annotation and no fact items of [F] as b782 had them; the editions read by their paths and not by
position (data/b784_editions.json stands in part 2's order, (7) in another); each paper's digest after (5) beside part 2's, the Status cells
changed beside the bank's lines, the names (6) returned, and the edition's own size and digest after (6); nine gates with the items their reads
print (37), each carried by one line; the reads' lines FOR THE MONOGRAPH and FOR THE AUTHOR'S READ OR RULING cited by bank and line; the waits
timed from the relay's push before each question, each push after the last relay row before it (data/b784_events.txt (32)).

  python -X utf8 -u tools/b784_close.py scans dry|bank
        the ferry scan and the identifier scan over every bank the act writes (data/b784_*, data/act_current.json), each arm with a planted
        control; by place, line and kind alone; `bank` writes data/b784_close_scans.txt and .json.
  python -X utf8 -u tools/b784_close.py closing dry|write
        the page; scanned before it is written and refused on any identifier kind, host form, profile name or profile path. `write` writes
        data/b784_closing.txt (mode x); it refuses with no act root.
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
import b784_worklist as K   # noqa: E402
import b779_gate as GT      # noqa: E402   ### ids_hit, the kinds the gate reads
import b784_keys as KT      # noqa: E402
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b784'
NL = '\n'
PP = K.PP
GATED = K.GATED_DIR
OPENING = '2026-12-07T04:33:26Z'   # ### the opening row, step 1 (data/b784_steps.json row 1, relay b591004f), the ceiling's start ((R394)(3))
CEILING_H = 10
CEILING_END = '2026-12-07T14:33:26Z'
ED_BY, GATE_BY = '2026-12-07T07:33:26Z', '2026-12-07T13:27:26Z'   # ### (3)(b): the nine editions by hour 3 ; the last gate begun by the hour the price table prints (8.90)
STOP = ('2026-12-07T07:17:59Z', '2026-12-07T07:32:01Z')            # ### the host's stop, entered on the author's word (data/b784_events.txt (21))
SCANS = 'b784_close_scans'
CLOSING = 'b784_closing.txt'
ROOT_HEADER = 'Next act'
HOOK_BANK = 'data/b784_hook_refusals.txt'      # ### the hook's own bank, appended by the hook alone and never staged
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md', 'EMERGING_RESEARCH_PROGRAMMES.md')
LEDGERS_RELAY = ('data/act_roots.txt', 'data/b675_corrigenda.txt')
SEED_LAST = 117   # ### [S]: Seed 18's last line at the act's start (data/b784_ledgers.txt :9), the two lines inserted after it (data/b784_misses.txt (6))
GATED_AT = '05d4568e225b96edc9db7b24885e7a22cde81b63'   # ### the gated repository's main at the act's start (b782's INV entry; b783 wrote none)
ORDER = ('OPP', 'EPS', 'INV', 'BAL', 'WSC', 'SIMP', 'RES', 'TIE', 'PATHS')   # ### (7)'s order
WAIT_KEY = dict(OPP='criterion', EPS='epstein', INV='barriers', BAL='balance', WSC='which', SIMP='simplicity', RES='residue', TIE='third', PATHS='paths')
TITLES = {
    'OPP': 'Weil Positivity Is Equivalent to the Riemann Hypothesis v3.2',
    'EPS': 'The Epstein Control Object at Discriminant \u221223 v1.2',
    'INV': 'Invariance Barriers in Analytic Number Theory v2.3',
    'BAL': 'Balance and Positivity v1.0.2',
    'WSC': 'Which Structure Confines the Zeros? v3.1.1',
    'SIMP': 'Simplicity of Riemann Zeros v2.0.2',
    'RES': 'The Residue of the Riemann Hypothesis v2.5',
    'TIE': 'The Third Identity Element of Arithmetic v4.1',
    'PATHS': 'Paths to the Critical Line v1.5',
}
EDITION_NAMES = {
    'OPP': 'day1/ONE_PAGE_PROOF_v3_2.md',
    'EPS': 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_2.md',
    'INV': 'phase1.5/method/INVARIANCE_BARRIERS_v2_3.md',
    'BAL': 'phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_2.md',
    'WSC': 'day1/Which_Structure_Confines_v3_1_1.md',
    'SIMP': 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_2.md',
    'RES': 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_5.md',
    'TIE': 'day1/Third_Identity_Element_v4_1.md',
    'PATHS': 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_5.md',
}
# ### the author's word at each gate, by its opening (data/b784_author_answers.txt), and the disposition it gives
WORDS = {
    'OPP': ('Enter v3.2 (Recommended)', 'ENTERS'),
    'EPS': ('Enter v1.2 (Recommended)', 'ENTERS'),
    'INV': ('Enter v2.3 (Recommended)', 'ENTERS'),
    'BAL': ('Enter v1.0.2 (Recommended)', 'ENTERS'),
    'WSC': ('Enter v3.1.1 (Recommended)', 'ENTERS'),
    'SIMP': ('Enter v2.0.2 (Recommended)', 'ENTERS'),
    'RES': ('Enter v2.5 (Recommended)', 'ENTERS'),
    'TIE': ('Enter v4.1 (Recommended)', 'ENTERS'),
    'PATHS': ('Enter v1.5 (Recommended)', 'ENTERS'),
}
COUNT10 = dict(keys=72, compositions=9, editions=9, builder_checks=9, gates=9, questions=9, s=2, p=10, f=4, corrigendum=8, w=12, readme=2, list=1)   # ### (R394)(10)
ITEMS_WANT = dict(OPP=0, EPS=3, INV=10, BAL=5, WSC=4, SIMP=5, RES=4, TIE=1, PATHS=5)   # ### each read's "## THE ITEMS: N" line, read again by this tool
# ### each item a gate printed: (n, the read's line that names "ITEM n", the item in one line); the words are the reads' and the questions'
ITEMS = {
    'OPP': (),
    'EPS': (
        (1, 41, 'Cassels and Fr\u00f6hlich`s line (:528) says read at text, and no record holds the read'),
        (2, 59, 'Hejhal`s figures at :281 (height 10\u00b9\u00b9, 68 to 81 percent) are not in the record of his paper`s read'),
        (3, 58, ':25 names Epstein`s theorem of 1903 with no reference line'),
    ),
    'INV': (
        (1, 15, 'the subtitle :3 names \u03be where the Theorem and \u00a73 name \u03b6 (b782`s ITEM 1, standing)'),
        (2, 22, 'the builder`s NOTE at :146 A2, carried by b782 and not served'),
        (3, 39, 'Bombieri and Hejhal`s line :207 states no read (b782`s ITEM 2, standing)'),
        (4, 41, 'Potter and Titchmarsh`s line :216 states no read (b782`s ITEM 3, standing)'),
        (5, 43, 'Voronin`s line :217 states no read (b782`s ITEM 4 in part, standing)'),
        (6, 45, 'Epstein`s line :211 gives a title no bank verifies and states no read (b782`s ITEM 5, standing)'),
        (7, 47, 'stated reads with no bibliography row: Lang, and Couveignes and Edixhoven (b782`s ITEM 6, standing for two of its three)'),
        (8, 63, ':123`s frame wording beside A Place to Stand v7.1 :291 (b782`s ITEM 8, standing)'),
        (9, 71, ':119 says The Epstein Control Object tabulates as compiled what that paper gives "by definition" (b782`s ITEM 10, standing)'),
        (10, 84, ':84 and :87 on the Beurling system, on a read no bank holds (b782`s ITEM 11, restated)'),
    ),
    'BAL': (
        (1, 34, 'the Rudnick line :190 says "Read whole", with no bibliography row and no bank of the notes (new, by part 2`s key K3)'),
        (2, 53, ':31`s frame wording ("each of which by its own condition singles out the line") beside A Place to Stand v7.1 (b782`s ITEM 1, standing)'),
        (3, 69, 'the heading :168, "The five registers", counts things it does not name (b782`s ITEM 2, standing)'),
        (4, 76, ':80 says what Voros`s work does not give, the line not saying read whole (b782`s ITEM 3, standing)'),
        (5, 79, ':102 says what Weil`s text lacks, the line not saying read whole (b782`s ITEM 4, standing)'),
    ),
    'WSC': (
        (1, 26, 'Kahane (:251) and Selberg (:255) not read and with no carrier, while :142 says what Selberg`s work does (b779`s ITEM (c)-1, standing)'),
        (2, 30, 'Baker and Stark have no reference line (:92, :169) (b779`s ITEM (c)-3, standing)'),
        (3, 32, ':177 says the Davenport\u2013Heilbronn originals were not read where :248 says their opening pages were (b779`s ITEM (c)-4, standing)'),
        (4, 54, 'E12`s grade cell (:171) names no grade word for C\u2086, where A Place to Stand v7.1`s T8 says DERIVES'),
    ),
    'SIMP': (
        (1, 32, 'Speiser`s line :173 states no read (b782`s ITEM 1, standing)'),
        (2, 34, 'Garunk\u0161tis`s line :174 states no read, and :138, :139 and :175 cite through it, Spira among them (b782`s ITEM 2, standing)'),
        (3, 37, ':142, "each source read at the pages its reference names", where the references give ranges and not the pages read (b782`s ITEM 3, standing)'),
        (4, 84, ':91 says what Mazur and Wiles leave undecided, the line not saying read whole (b782`s ITEM 4, standing)'),
        (5, 87, ':93 says Connes, Consani and Moscovici list the condition among their unproved steps, the place read not named (b782`s ITEM 5, standing)'),
    ),
    'RES': (
        (1, 50, 'Oesterl\u00e9 named at :132 and :262 with no reference line (b779`s ITEM (c)-1, standing)'),
        (2, 65, ':132 on what Lagarias lacks: b780`s record holds a whole read that bears the sentence, and the line has not taken it (b779`s ITEM (g)-1)'),
        (3, 70, ':132 on what Omar, Ouni and Mazhouda lack (b779`s ITEM (g)-2, standing)'),
        (4, 53, ':315 says the opening page of each note was read (pp. 181 and 307), where the record holds p. 181 alone (new, by part 2`s key D3)'),
    ),
    'TIE': (
        (1, 38, 'the Titchmarsh line :262 says \u00a74.12, Theorem 4.13 and \u00a74.16 were read at text, and no record holds that read (new, by part 2`s key T4)'),
    ),
    'PATHS': (
        (1, 47, 'Oesterl\u00e9 (:126, :231) named with no line (b779`s, standing)'),
        (2, 48, 'Shahidi (:149) with no line of the form "Not read; cited through Jacquet and Shalika" (b779`s, standing)'),
        (3, 49, 'N. Bulka`s library (:219) named with no line (b779`s, standing)'),
        (4, 50, 'Hooley`s proof credited at :49 "as Moree`s survey sketches it", with no line of the form "Not read; cited through Moree" (new, by part 2`s key P1)'),
        (5, 95, 'P5`s "not as an inequality" (:124) on Voros`s line, which names no place read (b779`s, standing)'),
    ),
}
P307 = ('OPP', 'EPS', 'INV', 'WSC')   # ### the entered editions carrying the p. 307 claim (data/b784_defects.txt (g))
STANDING8 = ('EPS', 'INV', 'BAL', 'WSC', 'SIMP', 'RES', 'TIE', 'PATHS')   # ### the order of the standing in one place, unread at their gates (defects (k))
RESIDUE_CARRIED = (
    ('OPP', 'OPEN_TRAILS :13605, W-ORD-LABEL-READER, an order on a reader of labels: to the next act that edits tools'),
    ('EPS', 'OPEN_TRAILS :20375, W-ORD-STANDING-IN-ONE-PLACE at the editions of b776, its condition unread at this act`s gate'),
    ('INV', 'OPEN_TRAILS :12851, (R231)(3)(iv)`s residue sentence at INVARIANCE_BARRIERS_v1_4.md :433, its words not in the line'),
    ('BAL', 'OPEN_TRAILS :12851, (R231)(3)(iv)`s residue sentence at BALANCE_AND_POSITIVITY_v0_9_5.md :272, its words not in the line'),
    ('SIMP', 'OPEN_TRAILS :12851, (R231)(3)(iv)`s residue sentences at SIMPLICITY_OF_RIEMANN_ZEROS_v1_1_3.md :26, :120, :323, :369'),
    ('SIMP', 'OPEN_TRAILS :19925, W-ORD-MIDDLE-CUT-PAPER-ROWS rows 2, 3 and 5, its condition the author`s ruling row by row before the paper act'),
    ('PATHS', 'OPEN_TRAILS :12851, (R231)(3)(iv)`s residue sentence at PATHS_TO_THE_CRITICAL_LINE_v0_7.md :99'),
)
# ### the lines each read lists for the monograph's next edition, read by hand (the phrase matcher of the first dry took the verdicts' summaries and
# ### the SERVED lines and missed :53 of the criterion paper's read and :82 of Which Structure's): (paper, the read's line, the line in one clause)
MONOGRAPH = (
    ('OPP', 52, 'v7.1`s K1 (:1879) beside C1 and C2, and K4 (:1884) beside C28, differing in the Status sentence alone, the edition`s the one b783`s print carries'),
    ('EPS', 80, 'v7.1`s K1 (:1879) beside classK and h2_sign (:362, :363), the same Status pair as at gate 1'),
    ('INV', 68, 'v7.1 :675`s sentence on the Beurling system (b782`s ITEM 9 of the paper, v7.1`s sentence, listed at b782 and again here)'),
    ('BAL', 57, 'v7.1`s glossary :2146, six of the seven classes singling out the line, beside the edition`s "each" (ITEM 2 of the paper)'),
    ('WSC', 82, 'v7.1`s T8, "DERIVES at the level of the model" for C₆, beside E12`s grade cell (ITEM 4 of the paper), the two grades to be made one'),
    ('SIMP', 62, 'v7.1`s P1 (:1961) and its pair beside M1 and M2, differing in the Status sentence alone'),
    ('RES', 93, 'v7.1`s S3a (:1946), `certifiedInput_not_zeroRealizing`, beside T4 (:225), carried from b779'),
    ('TIE', 77, 'v7.1`s T10, `Trivium.stormer_bound`, beside I3b, differing in the Status sentence'),
    ('PATHS', 65, 'four Status pairs: K4 (:1884) beside §1 :241, I2 (:1923) beside S1 :265, T9 (:1914) beside R9 :257, S3a (:1946) beside N4 :264'),
    ('PATHS', 69, '`none_produce`, T8 (:1905) graded class by class beside R10 :258`s "DERIVES of a model statement", carried from b778 and b779'),
)
RETURNED_NOTE = {'PATHS': 'the status tool found the name on 3 cells, the file name `ZeroActingPairing.lean` among them (data/b784_defects.txt (i))'}
W_ENTRIES = {
    3: 'APPLIED by part 2`s keys K1 to K5 at Balance and Positivity v1.0.2, entered ; Paths` :49 credits Hooley through Moree (its ITEM 4), and [W13]`s one home printed for the author`s read (data/b784_gate_read_PATHS.txt :82)',
    4: 'APPLIED by keys T1 to T4 at The Third Identity Element v4.1 and P1, P2 at Paths v1.5, both entered ; T4`s Titchmarsh line an item (TIE ITEM 1), P1`s Hooley line an item (PATHS ITEM 4)',
    5: 'CARRIED to the later Lean act ((11))',
    6: 'APPLIED: part 2`s 72 keys over the nine papers of [W23], the seven of the criterion and its control among them',
    7: 'APPLIED by [S] (S18-A and S18-B beneath Seed 18) and [P] ; the successor`s Lean order CARRIED to the later Lean act ; INFERRED, the author`s to strike',
    8: 'CARRIED to the later Lean act ((11))',
    9: 'APPLIED: the README by (8) at PLACE-papers ab9296a0, the earlier README kept whole in meta/ ; the waiting items listed by tools/b784_waiting.py, committed at relay 028e230b before its run and before any edition',
    10: 'THIS ACT is stage one: nothing of the keystone on the archive of November 2026 entered ; [K7] carried to the second stage',
    11: 'THIS ACT: the act that writes the papers, by the author`s answer at b783`s root',
    12: 'CARRIED to the later Lean act ((11))',
    13: 'APPLIED: nine papers written ; the six of [K5] carried to the act after this one that writes papers',
    14: 'APPLIED: no strike, the keys applied ; T3`s sentence naming the working document entered as written on the author`s answer at gate 8 ; INFERRED, the author`s to strike',
}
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


# ### ------------------------------------------------------------------ THE SCANS (b782's, this act's names)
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
    L = ['%s -- (R394)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b784_close.py scans)' % (ACT, utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s'
         % ACT, '### own pass (_scan_both: the struck clauses of data/STRUCK_CLAUSES.md and the stems read from their owners, each excepted use apart); the',
         '### identifier scan by the gate`s kinds (tools/b779_gate.py ids_hit), the host`s folders by tools/standing/hostmask.py`s count, the profile`s',
         '### folder by its long and short names read from the system, and a profile path in its drive or shell form. By place, line and kind alone: no',
         '### line`s text and no value printed. A ferry hit is a string, not a fault; the reader rules each. The hook`s own bank (%s) is among the' % HOOK_BANK,
         '### banks, counted as any other, and named apart under N6 on the closing page.', '',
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
        out.append(dict(key=k, edition=ed, source=src, keys=p['keys'], part2=p['want_sha'], comp5=p['comp5_sha'], comp5_bytes=p['comp5_bytes'],
                        comp=p['comp_sha'], bytes=p['comp_bytes'], lines=p['comp_lines'], verdict=p['verdict'], returned=returned,
                        bank_names=p['bank_names'], bank_lines=p['bank_lines'], changed=p['cells_changed'],
                        names_ret=[(x['name'], x['count'], x['line']) for x in (p.get('names_returned') or [])], status_verdict=p.get('status_verdict'),
                        head=sha(b) if rc == 0 else None, commits=first, unaltered=bool(first) and len(first) == 1 and b == at_first,
                        src_same=bool(s0) and s0 == s1, unv=unv, unv_state=unv_state, rows=p['rows'], missing=False))
    return e, out


def ledgers():
    out = []
    for f in LEDGERS_PP:
        old = git(PP, 'show', '%s:%s' % (K.PRE_PP, f))[1]
        new = git(PP, 'show', 'HEAD:%s' % f)[1]
        pre = new.startswith(old) and len(new) >= len(old)
        how = 'A PREFIX' if pre else 'NOT A PREFIX'
        if not pre and f == 'EMERGING_RESEARCH_PROGRAMMES.md':
            ol = old.split(b'\n')
            head_, tail_ = b'\n'.join(ol[:SEED_LAST]) + b'\n', b'\n'.join(ol[SEED_LAST:])
            if new.startswith(head_) and new.endswith(tail_):
                pre, how = True, 'THROUGH :%d A PREFIX AND AFTER IT A SUFFIX, [S] BETWEEN (data/b784_misses.txt (6))' % SEED_LAST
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


# ### ------------------------------------------------------------------ THE TRANSCRIPT'S QUESTIONS AND ANSWERS (b782's)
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
    t = rd('%s_relay_push-b784-preroot_push_out.txt' % ACT)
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
        fp = secs(push, end) if (push and end) else None
        fq = secs(ask, end) if (ask and end) else None
        out.append(dict(k=k, header=q['header'], put=j['at'], ask=ask, push=push, last_row=last, start=(ask or j['at']), end=end,
                        from_push=fp, from_q=fq, wait=fq, answer=ans, asked=len(hits)))
    return out


# ### ------------------------------------------------------------------ THE COUNT OF (10)
def first_ts(line):
    m = re.findall(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', line)
    return m[0] if m else None


def foot(name):
    p = os.path.join(D, name)
    if not os.path.isfile(p):
        return 'ABSENT'
    L = [l for l in rd(name).split(NL) if l.startswith('### ###')]
    return L[-1] if L else 'NO VERDICT LINE'


def feet(name):
    p = os.path.join(D, name)
    return [l for l in rd(name).split(NL) if l.startswith('### ###')] if os.path.isfile(p) else ['ABSENT']


def head_lines(f):
    return git(PP, 'show', 'HEAD:%s' % f)[1].decode('utf-8').split(NL)


def cited(rx):
    # ### each gate read's lines matching rx, by bank and line, cut short: the body of each read alone, before its verdict (the verdict repeats the
    # ### body), no head or summary line (opening '#'), and no line that reports the phrase SERVED
    out = []
    for k in ORDER:
        n = '%s_gate_read_%s.txt' % (ACT, k)
        if not os.path.isfile(os.path.join(D, n)):
            continue
        for i, l in enumerate(rd(n).split(NL), 1):
            if l.startswith("## THE SEAT'S VERDICT"):
                break
            if re.search(rx, l) and not l.startswith('#') and 'SERVED' not in l[:l.find(re.search(rx, l).group(0))]:
                out.append((k, n, i, l.strip()))
    return out


def monograph_lines():
    # ### the hand table, each line's read line read again: the line must hold "monograph" or "MONOGRAPH", or the line after it must
    out = []
    for k, ln, words in MONOGRAPH:
        gr = rd('%s_gate_read_%s.txt' % (ACT, k)).split(NL)
        here = ' '.join(gr[ln - 1:ln + 1]) if 0 < ln <= len(gr) else ''
        out.append((k, ln, words, 'monograph' in here.lower()))
    return out


def count10(ED):
    keys = [(x['key'], r['id'], r['kind'], r['verdict'] + ((' at :%s' % r['line']) if r.get('line') not in (None, '', '-') else '')) for x in ED if not x['missing'] for r in x['rows']]
    checks = [(k, first_ts(rd('%s_builder_check_%s.txt' % (ACT, k)).split(NL)[0]) if os.path.isfile(os.path.join(D, '%s_builder_check_%s.txt' % (ACT, k))) else None,
               foot('%s_builder_check_%s.txt' % (ACT, k))) for k in ORDER]
    gates = []
    for k in ORDER:
        gr = rd('%s_gate_read_%s.txt' % (ACT, k)).split(NL) if os.path.isfile(os.path.join(D, '%s_gate_read_%s.txt' % (ACT, k))) else []
        # ### the read's own count, in the first of three shapes the reads use: "## THE ITEMS: N" (seven reads); "ITEMS: N," under THE SEAT'S
        # ### VERDICT (Paths :103); else the distinct "ITEM n:" lines under THE SEAT'S VERDICT (the Third Identity Element :113). The shape printed.
        il = [(i + 1, l) for i, l in enumerate(gr) if re.match(r'^## THE ITEMS: (\d+) ', l)]
        shape = 'the line "## THE ITEMS: N"'
        n_read = int(re.match(r'^## THE ITEMS: (\d+) ', il[0][1]).group(1)) if il else None
        vd = [i for i, l in enumerate(gr) if l.startswith("## THE SEAT'S VERDICT")]
        if n_read is None and vd:
            tail = [(i + 1, l) for i, l in enumerate(gr) if i > vd[0]]
            m2 = [(i, l) for i, l in tail if re.search(r'\bITEMS: (\d+),', l)]
            if m2:
                il, shape = [m2[0]], 'the verdict`s "ITEMS: N,"'
                n_read = int(re.search(r'\bITEMS: (\d+),', m2[0][1]).group(1))
            else:
                m3 = [(i, l) for i, l in tail if re.match(r'^\s+ITEM (\d+): ', l)]
                if m3:
                    il, shape = [m3[0]], 'the verdict`s distinct "ITEM n:" lines'
                    n_read = len(set(re.match(r'^\s+ITEM (\d+): ', l).group(1) for _i, l in m3))
        rows = []
        for n, ln, words in ITEMS[k]:
            line = gr[ln - 1] if 0 < ln <= len(gr) else ''
            found = re.search(r'ITEMS? (?:\d+ and )?%d\b' % n, line) is not None or ('ITEM %d' % n) in line
            rows.append((n, ln, words, found))
        gh = rd('%s_gate_%s.txt' % (ACT, k)).split(NL)[0] if os.path.isfile(os.path.join(D, '%s_gate_%s.txt' % (ACT, k))) else ''
        gates.append(dict(key=k, items_line=il[0] if il else None, n_read=n_read, shape=shape if il else 'NONE FOUND', rows=rows, gate_at=first_ts(gh)))
    # ### the ledger lines of (4): [S], [P], [F], each at its line at the papers' HEAD against its bank's digest
    lj = jl('%s_ledgers.json' % ACT)
    cache = {}
    led = []
    for x in lj['lines']:
        if x['file'] not in cache:
            cache[x['file']] = head_lines(x['file'])
        L_ = cache[x['file']]
        line = L_[x['line'] - 1] if 0 < x['line'] <= len(L_) else ''
        grp = 'S' if x['key'].startswith('S18') else ('F' if re.match(r'^K\d', x['key']) else 'P')
        led.append((grp, x['key'], x['file'], x['line'], sha(line.encode('utf-8')) == x['sha256']))
    # ### the eight corrigendum lines
    cj = jl('%s_corrigendum.json' % ACT)
    corr = [(c_['item'], c_['texts_line'], c_['equal']) for c_ in cj['corrigendum']]
    # ### the twelve entries of [W]
    aw = rd('%s_author_words.txt' % ACT).split(NL)
    w = [(i, l.strip(), W_ENTRIES.get(i, 'NOT SET BY THIS TOOL')) for i, l in enumerate(aw, 1) if l.startswith('[W')]
    # ### the waiting items of (3)(d)
    wj = jl('%s_waiting.json' % ACT)
    wait = [(k, len(wj['papers'][WAIT_KEY[k]]['items']), sum(1 for it in wj['papers'][WAIT_KEY[k]]['items'] if it['key'] != 'CARRIED'),
             sum(1 for it in wj['papers'][WAIT_KEY[k]]['items'] if it['key'] == 'CARRIED'), len(wj['papers'][WAIT_KEY[k]]['closed']),
             len(wj['papers'][WAIT_KEY[k]]['residue']), [it['line'] for it in wj['papers'][WAIT_KEY[k]]['items'] if it['key'] == 'CARRIED'],
             [it['file'] for it in wj['papers'][WAIT_KEY[k]]['items'] if it['key'] == 'CARRIED']) for k in ORDER]
    return dict(keys=keys, checks=checks, gates=gates, led=led, orders=lj['orders_entered'], corr=corr, cj=cj, w=w, wait=wait, wj=wj)


def b783_lines():
    # ### b783's closing (c): each "CARRIED to" or "HELD TO" segment, by its line
    L = rd('b783_closing.txt').split(NL)
    return [(i, l.strip()) for i, l in enumerate(L, 1) if 718 <= i <= 729 and re.match(r'^\s+(CARRIED to|HELD TO)', l)]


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
    W = waits()
    C = count10(ED)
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
    misses = [l for l in rd('%s_misses.txt' % ACT).split(NL) if re.match(r'^  \(\d+\) ', l)]
    hk = {}
    hraw = open(os.path.join(RELAY, *HOOK_BANK.split('/')), encoding='utf-8', errors='replace').read().split(NL) if os.path.isfile(os.path.join(RELAY, *HOOK_BANK.split('/'))) else []
    for l in hraw:
        c_ = l.split(' | ')
        if len(c_) > 2 and re.match(r'^\d{4}-\d\d-\d\dT', c_[0]):
            hk[c_[1].strip()] = hk.get(c_[1].strip(), 0) + 1
    hk_rows = len([l for l in hraw if l.strip()])
    now = utc()
    gate_banks = sorted(os.path.basename(p) for p in glob.glob(os.path.join(D, '%s_gate_*.txt' % ACT)))
    face = glob.glob(os.path.join(D, '%s_registration_*' % ACT)) + glob.glob(os.path.join(D, '%s_face*' % ACT))
    scores = glob.glob(os.path.join(D, '%s_scores*' % ACT))
    safe = jl('%s_safe.json' % ACT)
    rootq = [(k, j) for k, j in puts() if j['questions'][0]['header'] == ROOT_HEADER]
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    gw = dict((w['header'].split()[0], w) for w in W if w['header'] != ROOT_HEADER)
    ledk = dict((x[1], x) for x in C['led'])
    L = ['%s -- THE CLOSING RECORD, UNDER (R394): NINE EDITIONS OF THE CRITERION PAPER, ITS CONTROL AND THEIR NEIGHBOURS BY 72 KEYS, THE STATUS CELLS FROM b783`S PRINTS, EACH EDITION CHECKED BY THE LEAN MAP BUILDER, PUT TO THE GATE AND TO THE AUTHOR; THE LEDGER LINES; THE README OF PLACE-papers; A RECORD CLOSE; STAGE ONE OF TWO (%s; tools/b784_close.py closing)' % (ACT, now), '']
    L += ['### (R394)(2): a record close in the words of (R390)(2). It builds no Lean, computes nothing, dispatches nothing and deposits nothing. The',
          '### commits read back at each remote; each paper`s digest after (5) beside part 2`s, its Status cells beside the bank`s lines, its edition`s own',
          '### digest; each ledger`s old bytes a prefix of its new; the address, ferry and identifier scans over every commit and bank; the count of (10)',
          '### with each item`s disposition; the hours by step with the waits apart; the root`s answer. No face composed and no score reader run.',
          'COUNTER: EVENTS %d ; DEFECTS %d ; CLAIM %d, CLOSE %d ; REPEAT %d, NEW %d (the events and defects banks, read now)' % (
              len(ev), len(df), tev['claim'] + tdf['claim'], tev['close'] + tdf['close'], tev['repeat'] + tdf['repeat'], tev['new'] + tdf['new']), '']
    # ### the commits
    L += ['## (2), N6: THE COMMITS, READ BACK AT EACH REMOTE (one ls-remote per repository, each commit an ancestor of or equal to the remote`s main)']
    for r in rb:
        nat = [c for c, v in r['rows'] if v not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
        L.append('  %s: the remote main %s (%s), HEAD %s ; commits from %s %d (the step rows` %d among them: %s) ; read back at the remote %d ; not at the remote %s' % (
            r['repo'], (r['remote'] or 'NONE')[:8], r['how'], r['head'][:8], r['base'][:8], len(r['rows']), r['step_rows'], 'ALL' if r['step_rows_in'] else 'NOT ALL',
            len(r['rows']) - len(nat), ', '.join(c[:8] for c in nat) or 'NONE'))
        L += ['      %s %s' % (c[:8], v) for c, v in r['rows']]
    gnat = [c for c, v in gated['rows'] if v not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    ent = [(k, safe['entries'][k]) for k in ORDER if k in safe['entries']]
    L += ['  Leveled-Foundations-Safe (private): the remote main %s (%s), the clone`s HEAD %s on %s, clean %s ; commits after the act`s start %s: %d, read back at the remote %d, not at the remote %s ; the entries` commits %s (data/b784_safe.json)' % (
        (gated['remote'] or 'NONE')[:8], gated['how'], gated['head'][:8], gated['branch'], gated['clean'], GATED_AT[:8], len(gated['after']),
        len(gated['after']) - len(gnat), ', '.join(c[:8] for c in gnat) or 'NONE', ', '.join('%s %s' % (k, e_['commit']['sha'][:8]) for k, e_ in ent))]
    L += ['      %s %s' % (c[:8], v) for c, v in gated['rows']]
    L += ['  the commits after this page (the closing commit and its step row) are pushed after it and read back in the closing message', '']
    # ### (1)
    wt = C['cj']['weight']
    L += ['## (1): b783 AT ITS WEIGHT AND THE CORRIGENDUM (data/b784_corrigendum.txt, .json)',
          '  b783`s closing page %d lines, sha256 %s, its closing %s and step row %s, its root %s chained from %s ; parts %d of %d, Theorem A %s (its price %.2f h against a share of %.2f h) ; the barrier %s ; the tags %s ; print lines %d, not printed %d ; ledger texts %d ; cells %d rows in %d papers ; fact items %d ; Status name-cites %d ; its scores %s' % (
              wt['closing_page_lines'], wt['closing_page_sha256'], wt['closing'], wt['step_row'], wt['root'], wt['root_chained_from'], wt['parts_done'], wt['parts'],
              wt['theorem_a'], wt['theorem_a_price_h'], wt['theorem_a_share_h'], wt['barrier'], ' ; '.join('%s %s' % kv for kv in wt['tags'].items()), wt['print_lines'],
              wt['not_printed'], wt['ledger_texts'], wt['cells_rows'], wt['cells_papers'], wt['fact_items'], wt['status_name_cites'], ', '.join('%s %s' % kv for kv in wt['scores'].items())),
          '  the corrigendum lines, each ENTERED in this act`s corrigendum bank and each open to the author`s strike: %s ; the corrigenda bank`s row %s' % (
              ' ; '.join('%s at part 3 :%d %s' % (a_, i_, 'EQUAL TO PART 3' if e_ else 'DIFFERS FROM PART 3') for a_, i_, e_ in C['corr']), C['cj'].get('corrigenda_row')), '']
    # ### (4)
    L += ['## (4): THE LEDGER LINES BY PART 3 (data/b784_ledgers.txt, .json ; read back, data/b784_ledgers_readback.txt)']
    for grp, title in (('S', '[S] beneath Seed 18'), ('P', '[P], the five fact items, the four orders and the seed'), ('F', '[F], [K4] to [K7]')):
        L.append('  %s: %s' % (title, ' ; '.join('%s %s :%d %s' % (x[1], x[2], x[3], 'AT HEAD EQUAL TO THE BANK' if x[4] else 'DIFFERS FROM THE BANK') for x in C['led'] if x[0] == grp)))
    L += ['  the orders entered by [P], each OPEN, no registration made: %s' % ', '.join(C['orders']),
          '  the ledgers tool`s foot: %s' % foot('%s_ledgers.txt' % ACT),
          '  read back at the papers` remote: %s' % foot('%s_ledgers_readback.txt' % ACT), '']
    # ### (5), (6)
    L += ['## (5), (6), N1, N2: THE NINE COMPOSITIONS AND EDITIONS, BY (7)`S ORDER (data/b784_editions.json, written %s ; data/b784_compositions.json)' % EJ['at']]
    for x in ED:
        if x['missing']:
            L.append('  %-5s %s: NOT IN THE EDITIONS BANK' % (x['key'], x['edition']))
            continue
        L.append('  %-5s %s: keys %d ; part 2 %s ; after (5) %s, %s bytes, %s ; returned %s' % (
            x['key'], x['edition'], x['keys'], x['part2'][:16], x['comp5'][:16], format(x['comp5_bytes'], ','), 'EQUAL' if x['comp5'] == x['part2'] else 'DIFFERS',
            ', '.join(x['returned']) or 'NONE'))
        L.append('        (6) the Status cells: the bank`s lines %d (names %d), changed %d, %s ; names returned %s ; the edition after (6) %s bytes, %s lines, sha256 %s ; at HEAD %s ; written by %s, unaltered since %s ; its source %s %s ; its unversioned file %s %s' % (
            x['bank_lines'], x['bank_names'], x['changed'], 'EQUAL' if x['changed'] == x['bank_lines'] else 'DIFFERS',
            ('; '.join('%s on %d cells at :%s' % n_ for n_ in x['names_ret']) + ((' -- ' + RETURNED_NOTE[x['key']]) if x['key'] in RETURNED_NOTE else '')) or 'NONE',
            format(x['bytes'], ','), x['lines'], x['comp'][:16], 'EQUAL' if x['head'] == x['comp'] else 'DIFFERS', ', '.join(c[:8] for c in x['commits']) or 'NONE', x['unaltered'],
            x['source'].split('/')[-1], 'AT THE ACT`S START BYTES' if x['src_same'] else 'CHANGED OR ABSENT', x['unv'].split('/')[-1], x['unv_state']))
    L += ['  (5), the keys tool`s foot (data/b784_compositions.txt): %s' % ' '.join(feet('%s_compositions.txt' % ACT)),
          '  (6), the status tool`s feet (data/b784_editions.txt): %s' % ' '.join(feet('%s_editions.txt' % ACT)),
          '  (5)(d), the REGISTRY blocks (data/b784_registry.json): %s' % ' ; '.join('[%d] %s at REGISTRY :%s, %s, keys %d' % (b_['n'], b_['id'], b_['row'], b_['version'], b_['keys']) for b_ in jl('%s_registry.json' % ACT)['blocks']),
          '  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join(' '.join(x) for x in chg)), '']
    # ### (8)
    L += ['## (8): THE README OF PLACE-papers (data/b784_readme.txt, by tools/b784_readme.py)']
    L += ['  %s' % l for l in feet('%s_readme.txt' % ACT)]
    L += ['']
    # ### (3)(d)
    L += ['## (3)(d), N4: THE WAITING ITEMS BY PAPER (data/b784_waiting.txt by tools/b784_waiting.py ; the hand read of the residue, data/b784_residue_read.txt)']
    for k, n_, sv_, ca_, cl_, re_, _ln, _fl in C['wait']:
        L.append('  %-5s items %d, served %d, carried %d ; set apart on a closing word %d ; residue %d' % (k, n_, sv_, ca_, cl_, re_))
    L += ['  the hand read of the residue: %s' % ' '.join(l.strip('# ') for l in rd('%s_residue_read.txt' % ACT).split(NL) if l.startswith('## THE TALLY') or l.startswith('##   CARRIED')),
          '  served by a key 0: no closing line owed to OPEN_TRAILS by (3)(d) ; the four BORNE OUT lines go to the navigator for a closing word (below)', '']
    # ### ledgers
    L += ['## (2): THE LEDGERS, EACH ONE`S OLD BYTES A PREFIX OF ITS NEW (the papers` from %s to HEAD, the relay`s from %s to the working file)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-34s %10d to %10d bytes ; lines added %d ; %s' % (l[0], l[1], l[2], l[3], l[5], l[6]) for l in leds]
    L += ['']
    # ### scans
    L += ['## (2), N6: THE SCANS',
          '  the per-commit scans (data/b784_address_scan_commits.txt): %d rows, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the gated repository: nine entries of (7)(b) (data/b784_safe.txt, its foot): %s' % foot('%s_safe.txt' % ACT),
          '  the ferry and identifier scans over every bank (data/b784_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
          '  the same scans over the %d banks written or changed since that bank: ferry hits %d ; identifier kinds %d banks ; host forms %d ; profile name %d ; profile paths %d%s' % (
              len(arows), len(ahits), sum(1 for r in arows if r['kinds']), sum(r['host'] for r in arows), sum(r['profile'] for r in arows),
              sum(r['ppath'] for r in arows), (' -- ' + '; '.join('%s :%d col %d %s' % h for h in ahits)) if ahits else '')]
    allrows = dict((r['bank'], r) for r in (sc['rows'] if sc else []))
    allrows.update(dict((r['bank'], r) for r in arows))
    fb = [r for b_, r in sorted(allrows.items()) if flagged(r)]
    L += ['  the banks holding an identifier kind, a host form, the profile name or a profile path, by bank, no form printed: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in fb) if fb else 'NONE'), '']
    # ### the count of (10)
    nitems = sum(len(g['rows']) for g in C['gates'])
    answered = [k for k in ORDER if gw.get(k) and gw[k]['answer']]
    readme_ok = 'READ BACK: EQUAL' in ' '.join(feet('%s_readme.txt' % ACT))
    c = dict(keys=len(C['keys']), compositions=len([x for x in ED if not x['missing']]), editions=len([x for x in ED if not x['missing'] and x['head']]),
             builder_checks=len([x for x in C['checks'] if x[2] != 'ABSENT']), gates=len([g for g in C['gates'] if g['n_read'] is not None]), questions=len(answered),
             s=len([x for x in C['led'] if x[0] == 'S']), p=len([x for x in C['led'] if x[0] == 'P']), f=len([x for x in C['led'] if x[0] == 'F']),
             corrigendum=len(C['corr']), w=len(C['w']), readme=2 if readme_ok else 0, list=1 if os.path.isfile(os.path.join(D, '%s_writes_after_lock.txt' % ACT)) else 0)
    L += ['## (10) THE COUNT, ONE DISPOSITION EACH, NONE SILENT: keys %d ; compositions %d ; editions %d ; builder checks %d ; gates %d, with %d items ; questions and answers %d ; lines of [S] %d ; of [P] %d ; of [F] %d ; corrigendum lines %d ; entries of [W] %d ; the README and its kept copy %d ; the list of (3)(c) %d ; the Status cells and the waiting items by paper below' % (
        c['keys'], c['compositions'], c['editions'], c['builder_checks'], c['gates'], nitems, c['questions'], c['s'], c['p'], c['f'], c['corrigendum'], c['w'], c['readme'], c['list'])]
    L += ['### (a) THE 72 KEYS OF PART 2 IN NINE PAPERS (data/b784_editions.json) -- paper | key | kind | disposition (at the line of the composition it applies at)']
    L += ['  %-5s %-8s %-14s %s' % k for k in C['keys']]
    L += ['### (b) THE NINE COMPOSITIONS against part 2`s digests, and (c) THE STATUS CELLS changed by paper against the bank`s lines: under (5), (6) above']
    L += ['  %-5s composition %s ; cells changed %d of the bank`s %d%s' % (x['key'], 'EQUAL' if x['comp5'] == x['part2'] else 'DIFFERS', x['changed'], x['bank_lines'],
                                                                      (' ; names returned %d, each carried by one line under (11)' % len(x['names_ret'])) if x['names_ret'] else '') for x in ED if not x['missing']]
    L += ['### (d) THE NINE EDITIONS: each WRITTEN as a new file beside its source, its line above under (5), (6) ; its gate`s disposition at (g)']
    L += ['  %-5s %s WRITTEN, %s' % (x['key'], x['edition'], 'ITS BLOB AT HEAD EQUAL TO THE EDITION AFTER (6)' if x['head'] == x['comp'] else 'ITS BLOB AT HEAD DIFFERS') for x in ED if not x['missing']]
    L += ['### (e) THE NINE BUILDER CHECKS OF (7)(a), EACH BEFORE ITS QUESTION (data/b784_builder_check_<paper>.txt, its run time and its foot)']
    L += ['  %-5s %s %s' % (k, (t_ or '?')[11:19], f_) for k, t_, f_ in C['checks']]
    L += ['### (f) THE NINE GATES OF (7)(b), EACH WITH ITS ITEMS (data/b784_gate_<paper>.txt and the seat`s read data/b784_gate_read_<paper>.txt): the read`s own count beside this tool`s table ; each item carried by its own line under (11)']
    for g in C['gates']:
        nf = [r for r in g['rows'] if not r[3]]
        L.append('  %-5s the gate bank at %s ; the read`s count %s (the read :%s, by %s) ; this tool`s table %d, %s ; each item`s read line naming its "ITEM n" %d of %d%s' % (
            g['key'], (g['gate_at'] or '?')[11:19], g['n_read'], g['items_line'][0] if g['items_line'] else '?', g['shape'], len(g['rows']),
            'EQUAL' if g['n_read'] == len(g['rows']) == ITEMS_WANT[g['key']] else 'DIFFERS', len(g['rows']) - len(nf), len(g['rows']),
            (' -- NOT FOUND AT: ' + ', '.join('ITEM %d :%d' % (r[0], r[1]) for r in nf)) if nf else ''))
    L += ['### (g) THE NINE QUESTIONS OF (7)(b) AND THEIR ANSWERS (data/b784_put_<n>.json ; data/b784_author_answers.txt ; the transcript`s answer record), each with its time and the disposition it gives']
    for k in ORDER:
        w = gw.get(k)
        want, disp = WORDS[k]
        ok = bool(w and w['answer'] and w['answer'].startswith(want))
        L.append('  %-5s q%s put %s, asked %s, answered %s ; the wait %s from the question (the relay pushed at %s, after its last row at %s) ; %s on the author`s word %s' % (
            k, w['k'] if w else '?', (w['put'] if w else '?')[11:19], ((w['ask'] or '?') if w else '?')[11:19], ((w['end'] or 'UNANSWERED') if w else '?')[11:19],
            ms(w['wait']) if w else '-', ((w['push'] or 'NONE') if w else '?')[11:19], ((w['last_row'] or 'none') if w else '?')[11:19],
            disp if ok else 'THE WORD NOT AS THIS TOOL READS IT', 'READ' if ok else 'NOT READ'))
        L.append('        THE ANSWER: "%s"' % ((w['answer'] if w else None) or 'NONE'))
        e_ = safe['entries'].get(k)
        if disp == 'ENTERS' and e_:
            pin = e_['readback'].get('papers_inside') or []
            L.append('        ENTERED: the commit %s at %s (its parent %s), the maps rebuilt whole by the builders (%s), read back at %s: the remote main %s, equal %s, %d papers inside, private %s, as wanted %s ; the name in the gated tree now %s' % (
                e_['commit']['sha'][:8], e_['commit']['at'], e_['commit']['parent'][:8], ' ; '.join('%s exit %s' % (b_['builder'], b_['rc']) for b_ in e_['stage'].get('builders') or []),
                e_['readback']['at'], (e_['readback'].get('remote_main') or '?')[:8], e_['readback'].get('equal'), len(pin), e_['readback'].get('private'),
                e_['readback'].get('as_wanted'), 'YES' if e_['stage']['name'] in gated['tree'] else 'NO'))
        else:
            L.append('        ### NO ENTRY READ FOR AN EDITION THE WORD ENTERS')
    L += ['### (h) THE TWO LINES OF [S], (i) THE TEN OF [P], (j) THE FOUR OF [F]: each ENTERED at the papers` HEAD equal to its bank, read back, under (4) above']
    L += ['  %s %s :%d %s' % (x[1], x[2], x[3], 'ENTERED, EQUAL TO THE BANK' if x[4] else 'DIFFERS FROM THE BANK') for x in C['led']]
    L += ['### (k) THE EIGHT CORRIGENDUM LINES (bv) TO (cc) (data/b784_corrigendum.txt): each ENTERED and each open to the author`s strike, under (1) above']
    L += ['### (l) THE TWELVE ENTRIES OF [W] (data/b784_author_words.txt :3-:14, banked at 04:29:25Z): the entry | its disposition']
    for i_, t_, d_ in C['w']:
        L += ['  :%d %s' % (i_, t_[:240] + (' ...' if len(t_) > 240 else '')), '      %s' % d_]
    L += ['### (m) THE README AND ITS KEPT COPY: %s, under (8) above' % ('EACH WRITTEN AND READ BACK EQUAL' if readme_ok else 'NOT READ BACK EQUAL'),
          '### (n) THE LIST OF (3)(c): data/b784_writes_after_lock.txt, %s ; a record close takes no lock, the span read from the root commit to the closing commit (data/b784_misses.txt (5))' % (
              'WRITTEN AND COMMITTED' if c['list'] else 'ABSENT'),
          '### (o) THE WAITING ITEMS BY PAPER, SERVED AND CARRIED: under (3)(d) above, each carried item to its paper`s next edition by one line under (11)', '']
    # ### (7) refcompare
    L += ['## (7)(b): tools/b784_refcompare.py run at each gate (data/b784_refcompare.txt, its foot): %s ; its DIFFERS at the Residue and Paths the tool`s own (data/b784_defects.txt (h))' % foot('%s_refcompare.txt' % ACT), '']
    # ### (11): carried
    L += ['## (11) CARRIED TO THE ACTS AFTER, ONE LINE EACH']
    for i_, t_ in b783_lines():
        if 'the next act that writes the papers' in t_:
            L.append('  TAKEN UP BY THIS ACT, NOT CARRIED, as b783`s closing :%d words it: "%s" -- by part 2`s keys and (6), each cell, fact item and Status cell at its edition above ; what (6) returned carried below' % (i_, t_))
        else:
            L.append('  WHAT b783`S CLOSING CARRIES, as its :%d words it: "%s"' % (i_, t_))
    L.append('  TO the later Lean act, under its own ruling: Theorem A with its price of 4.66 h against a share of 4.04 h, as b783`s closing carries it (its :724)')
    for cl_ in ('the barrier with its gamma factor confined to the two shapes the paper names ([W18])',
                'the multiplicative coefficients read from the logarithmic derivative',
                'the configuration of the field`s zeta function beside the control, Seed 18`s successor, which takes a Lean order ([W17])',
                'each hypothesis of the criterion dropped in turn ([W22])',
                'the fixed point of m \u21a6 x/m',
                'a synthesized understanding makes its Lean verification due ([W15])',
                'the sign component`s stale docstring in the kernel, which OPEN_TRAILS :12404 left for its next edition (data/b784_residue_read.txt)'):
        L.append('  TO the later Lean act, as the navigator`s clause for its ruling ((11)): %s' % cl_)
    L.append('  TO the next act that computes: the computing item [M2], and the search for a zero of the control to the right of 1, under its own registration')
    L.append('  TO the act after this one that writes papers: the six papers of [K5] (OPEN_TRAILS :%s), once read whole' % (ledk['K5'][3] if 'K5' in ledk else '?'))
    L.append('  TO each paper at its next edition: [K4] (OPEN_TRAILS :%s)' % (ledk['K4'][3] if 'K4' in ledk else '?'))
    for k, n_, sv_, ca_, cl_, re_, ln_, fl_ in C['wait']:
        L.append('  TO the next edition of %s: the %d items (3)(d) lists as carried: %s' % (TITLES[k].rsplit(' v', 1)[0], ca_, ', '.join('%s :%d' % (('O' if f_ == 'OPEN_TRAILS.md' else 'E'), l_) for f_, l_ in zip(fl_, ln_))))
    for k, words in RESIDUE_CARRIED:
        L.append('  TO the next edition of %s: from the hand read of the residue, %s' % (TITLES[k].rsplit(' v', 1)[0], words))
    for g in C['gates']:
        for n, ln, words, _f in g['rows']:
            L.append('  TO the next edition of %s: ITEM %d of its gate (data/b784_gate_read_%s.txt :%d): %s' % (TITLES[g['key']].rsplit(' v', 1)[0], n, g['key'], ln, words))
    for k in P307:
        L.append('  TO the next edition of %s: its Davenport and Heilbronn line claims the opening page of each note read (pp. 181 and 307), where the record holds p. 181 alone ; [F26] (OPEN_TRAILS :20337) gives the citation "of the notes themselves the opening page of the first is read" (gate 7`s correction, data/b784_gate_read_RES.txt ; data/b784_defects.txt (g))' % TITLES[k].rsplit(' v', 1)[0])
    for k in STANDING8:
        L.append('  TO the next edition of %s: W-ORD-STANDING-IN-ONE-PLACE`s condition, unread at this act`s gate, each sentence stating where the Hypothesis stands classed against One Page (OPEN_TRAILS :19781, :20375 ; data/b784_defects.txt (k))' % TITLES[k].rsplit(' v', 1)[0])
    for x in ED:
        if x['missing']:
            continue
        for nm, cnt, ln in x['names_ret']:
            L.append('  TO the next edition of %s: the name (6) returned, %s, found on %d cells at :%s, its cell standing ; the bank`s profile for it applied by hand at that edition' % (
                TITLES[x['key']].rsplit(' v', 1)[0], nm, cnt, ln))
    for k, ln_, words, ok_ in monograph_lines():
        L.append('  TO the monograph`s next edition: %s (data/b784_gate_read_%s.txt :%d%s)' % (words, k, ln_, '' if ok_ else ', THE READ LINE NOT FOUND NAMING THE MONOGRAPH'))
    L.append('  TO the monograph`s next edition: Invariance Barriers` ITEM 8, the frame wording beside v7.1 :291, with Balance and Positivity`s ITEM 2 one wording item settled once (as b782 carried it)')
    L.append('  TO the second stage: [K7] (OPEN_TRAILS :%s)' % (ledk['K7'][3] if 'K7' in ledk else '?'))
    L.append('  TO the navigator`s seat: [K6] (OPEN_TRAILS :%s), with the 97 waiting items carried and the 7 residue items above' % (ledk['K6'][3] if 'K6' in ledk else '?'))
    L.append('  TO the navigator`s seat: the four BORNE OUT residue lines for a closing word: OPEN_TRAILS :12404 (Balance), :18625 and :18701 (Which Structure Confines), :19743`s Paths sentence (data/b784_residue_read.txt)')
    L.append('  TO the navigator`s seat: W-ORD-RECUT-QUOTE-W9`s README line (OPEN_TRAILS :18707), README.md having taken (8)`s text and the line standing in meta/README_through_2026-12-06.md :108 alone')
    L.append('  TO the next act that edits tools: tools/b784_keys.py`s comment calling part 2`s order the gates` order (data/b784_defects.txt (f))')
    L.append('  TO the next act that edits tools: tools/b784_refcompare.py`s lookup of earlier acts` rows in this act`s bank and its parenthesis label (data/b784_defects.txt (h))')
    L.append('  TO the next act that edits tools: tools/b784_status.py`s name found inside a file name (data/b784_defects.txt (i))')
    L.append('  TO the next act that edits tools: tools/b784_waiting.py`s window of 200 characters and its paper names (data/b784_defects.txt (l))')
    L.append('  TO the next act that edits tools: the gate tool, which prints no open order on entry beside the paper it puts (W-ORD-STANDING-IN-ONE-PLACE ; data/b784_defects.txt (k)) ; and W-ORD-LABEL-READER (OPEN_TRAILS :13605)')
    for k, n_, ln_, l_ in cited(r"FOR THE AUTHOR'S (READ|RULING)"):
        L.append('  TO the author`s hand: data/%s :%d: %s' % (n_, ln_, l_[:260] + (' ...' if len(l_) > 260 else '')))
    L.append('  NOT CARRIED: The Third Identity Element`s sentence naming the working document (key T3), for the author`s ruling at gate 8, entered as written on the author`s answer "Enter v4.1 (Recommended)", whose option said so (data/b784_put_8.json)')
    L.append('  TO the deposit act: what b783`s closing moves to it (its :716), nothing deposited at this act')
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b784_steps.json), THE WAITS APART']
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
        L.append('  q%d %-10s %s %s %s %s %s' % (w['k'], w['header'], (w['last_row'] or 'none')[11:19], (w['push'] or 'NONE')[11:19] if w['push'] else 'NONE',
                                                 (w['ask'] or '?')[11:19], (w['end'] or 'UNANSWERED')[11:19], ms(w['wait'])))
    secs_ = sum((tsf(w['end']) - tsf(w['start'])).total_seconds() for w in W if w['end'])
    L += ['  all waits %.2f h (%d s) ; no stop on a hold of the record tool at this act ; the host`s stop of %s to %s (%s), entered on the author`s word (data/b784_events.txt (21)), counted inside the ceiling and not among the waits' % (
        secs_ / 3600.0, secs_, STOP[0][11:19], STOP[1][11:19], ms(secs(STOP[0], STOP[1])))]
    used = hours(OPENING, now)
    lastgate = [x for x in C['checks'] if x[0] == ORDER[-1]][0][1]
    L += ['## THE CEILING ((R394)(3)): %d hours from the opening row %s, the waits inside them, ending %s ; at this page %.2f h, within by %.2f h ; the nine editions written at %s (data/b784_editions.json), before %s, the hour 3 ; the last gate begun at %s (its builder check, data/b784_builder_check_PATHS.txt :1), before %s, the hour the price table prints ; nothing carried by (3)`s default (data/b784_price.txt, its foot: %s)' % (
        CEILING_H, OPENING, CEILING_END, used, CEILING_H - used, EJ['at'][11:19], ED_BY[11:19], (lastgate or '?')[11:19], GATE_BY[11:19], foot('%s_price.txt' % ACT)), '']
    runs_ = []
    for n, r in enumerate(steps, 1):
        if runs_ and runs_[-1][0] == r['phase']:
            runs_[-1][2] = n
        else:
            runs_.append([r['phase'], n, n])
    L += ['## THE ORDER TAKEN, by the step rows` phases in their order: %s' % (
        ' ; '.join('%s, %s' % (p, ('row %d' % a) if a == b else 'rows %d-%d' % (a, b)) for p, a, b in runs_)), '']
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
        L += ['  ### NO ACT ROOT BANKED (data/b784_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b784_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s): %s' % (w['end'] or 'NONE', w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED ; by (12), where the root`s answer is not ready at the closing, the recommended option']
    L += ['']
    # ### N1-N6
    n1_rows = [(x['key'], x['verdict'] == 'EQUAL' and not x['returned'] and x['comp5'] == x['part2']) for x in ED if not x['missing']]
    n1 = len(n1_rows) == 9 and all(v for _k, v in n1_rows)
    n2_rows = [(x['key'], x['changed'] == x['bank_lines'] and not x['names_ret']) for x in ED if not x['missing']]
    n2 = len(n2_rows) == 9 and all(v for _k, v in n2_rows)
    n3_rows = [(k, 'THE EDITION REFUSED 0' in f_) for k, _t, f_ in C['checks']]
    n3 = len(n3_rows) == 9 and all(v for _k, v in n3_rows)
    eps_w = [x for x in C['wait'] if x[0] == 'EPS'][0]
    n4 = eps_w[3] >= 1
    other = [g_ for g_ in gate_banks if not any(re.match(r'^%s_gate_(?:read_)?%s\.txt$' % (ACT, k), g_) for k in ORDER)]
    other_q = [w['header'] for w in W if w['header'] != ROOT_HEADER and w['header'].split()[0] not in ORDER]
    count_ok = c == COUNT10
    words_ok = all(gw.get(k) and gw[k]['answer'] and gw[k]['answer'].startswith(WORDS[k][0]) and gw[k]['end'] for k in ORDER)
    entered = [k for k in ORDER if WORDS[k][1] == 'ENTERS']
    ent_ok = all(k in safe['entries'] and safe['entries'][k]['readback'].get('as_wanted') and safe['entries'][k]['stage']['name'] in gated['tree'] for k in entered)
    last_ent = safe['entries'][entered[-1]]['commit']['sha'] if entered and entered[-1] in safe['entries'] else None
    n5 = count_ok and words_ok and ent_ok and not other and not other_q and (gated['remote'] or '') == last_ent and gated['clean'] \
        and all(g['n_read'] == len(g['rows']) == ITEMS_WANT[g['key']] and all(r[3] for r in g['rows']) for g in C['gates'])
    actb = [r for b_, r in sorted(allrows.items()) if b_ not in (HOOK_BANK,)]
    hb = allrows.get(HOOK_BANK)
    bad_act = [r for r in actb if r['host'] or r['profile'] or r['ppath'] or r['kinds']]
    rb_ok = all(v in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN') for r in rb for _c, v in r['rows']) and not gnat
    root_clean = root is None or (HM.count(open(root_p, encoding='utf-8').read()) == 0 and path_forms(open(root_p, encoding='utf-8').read()) == 0)
    addr_ok = all(int(x[0]) == 0 and int(x[1]) == 0 for x in percommit)
    n6 = sc is not None and rb_ok and not bad_act and root_clean and addr_ok
    L += ['## THE NAVIGATOR`S EXPECTATIONS (ferry :71), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- each composition after (5) equal to part 2`s digest, no key returned: %s' % (
              'HOLDS' if n1 else 'DOES NOT HOLD', ' ; '.join('%s %s' % (k, 'AS WANTED' if v else 'NOT AS WANTED') for k, v in n1_rows)),
          '  (N2) %s -- the Status cells changed equal to the bank`s lines for each paper, with no name returned: %s' % (
              'HOLDS' if n2 else 'DOES NOT HOLD', ' ; '.join('%s %d of %d%s' % (x['key'], x['changed'], x['bank_lines'], (', returned %d' % len(x['names_ret'])) if x['names_ret'] else '') for x in ED if not x['missing'])),
          '  (N3) %s -- the builder in its check mode refusing no row of each: %s' % ('HOLDS' if n3 else 'DOES NOT HOLD', ' ; '.join('%s %s' % (k, 'REFUSED 0' if v else 'NOT READ AS REFUSED 0') for k, v in n3_rows)),
          '  (N4) %s -- the waiting-items tool lists at least one carried item for The Epstein Control Object: %d carried (OPEN_TRAILS %s)' % (
              'HOLDS' if n4 else 'DOES NOT HOLD', eps_w[3], ', '.join(':%d' % l_ for l_ in eps_w[6])),
          '  (N5) %s -- (10)`s figures %s ; the count %s, %s ; each edition enters on the author`s word read with its time (%s) ; the entries read back %s ; no other paper put to the gate (other gate banks: %s ; other questions: %s) ; the gated repository`s remote main %s, the last entry`s commit %s, the clone clean %s ; each gate`s items equal to its read`s count %s' % (
              'HOLDS' if n5 else 'DOES NOT HOLD', ', '.join('%s %d' % kv for kv in sorted(COUNT10.items())), ', '.join('%s %d' % kv for kv in sorted(c.items())),
              'EQUAL' if count_ok else 'DIFFERS', '; '.join('%s %s at %s' % (k, WORDS[k][1], (gw[k]['end'] or '?')[11:19] if gw.get(k) else '?') for k in ORDER),
              'AS WANTED' if ent_ok else 'NOT AS WANTED', ', '.join(other) or 'NONE', ', '.join(other_q) or 'NONE', (gated['remote'] or 'NONE')[:8], (last_ent or 'NONE')[:8], gated['clean'],
              'ALL' if all(g['n_read'] == len(g['rows']) == ITEMS_WANT[g['key']] and all(r[3] for r in g['rows']) for g in C['gates']) else 'NOT ALL'),
          '  (N6) %s -- every commit before this page read back at its remote (%s) ; the per-commit address scans, each previous address 0 and the author`s name 0: %s ; the act`s banks holding an identifier kind, a host form, the profile name or a profile path: %s ; the hook`s own bank (%s, appended by the hook alone and never staged): host %s, profile %s, paths %s ; the act`s root json %s ; the closing commit and its row read back in the closing message' % (
              'HOLDS TO THIS PAGE' if n6 else 'DOES NOT HOLD', 'ALL' if rb_ok else 'NOT ALL', 'ALL %d' % len(percommit) if addr_ok else 'NOT ALL',
              '; '.join('%s (%s ; host %d, profile %d, paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in bad_act) or 'NONE',
              HOOK_BANK, hb['host'] if hb else '?', hb['profile'] if hb else '?', hb['ppath'] if hb else '?',
              ('host forms %d, profile paths %d' % (HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))) if root else 'NOT YET WRITTEN'), '']
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b784_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS (data/b784_defects.txt), EACH BY ITS HEAD']
    # ### each head to its first full stop that is not the abbreviation "p." ("THE p. 307 READ ..." is not cut at "p."; a head followed by a
    # ### lowercase word, "... BANK. tools/...", is cut at its own stop: the second dry's reading)
    HEAD_RX = r"^    (\([a-z]'?\) .*?\]: .*?(?<!\bp)\.)(?=\s|$)"
    L += ['  ' + (re.match(HEAD_RX, l).group(1) if re.match(HEAD_RX, l) else l.strip()[:160]) for l in dfl]
    L += ['## THE EVENTS: (1) to (%s) (data/b784_events.txt) ; the hook`s refusals in its own bank, never staged, %d rows, by kind: %s' % (
        ev[-1] if ev else '0', hk_rows, ', '.join('%s %d' % kv for kv in sorted(hk.items())) or 'NONE')]
    v = '### ### **b784 CLOSED AS A RECORD CLOSE: COMMITS READ BACK %s ; NINE COMPOSITIONS AT PART 2`S DIGESTS, N1 %s ; STATUS CELLS EQUAL TO THE BANK`S LINES %d OF 9, NAMES RETURNED %d, N2 %s ; BUILDER CHECKS REFUSING NO ROW %d OF 9, N3 %s ; GATES %d WITH %d ITEMS, EACH CARRIED ; ENTERED %d OF 9 ; WAITING ITEMS %d, SERVED %d, CARRIED %d, EPSTEIN %d, N4 %s ; LEDGER LINES [S] %d [P] %d [F] %d ; THE README %s ; LEDGERS %d, EACH A PREFIX %s ; THE COUNT %s ; N5 %s ; N6 %s ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f APART ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', 'HOLDS' if n1 else 'DOES NOT HOLD', sum(1 for _k, x in n2_rows if x), sum(len(x['names_ret']) for x in ED if not x['missing']),
        'HOLDS' if n2 else 'DOES NOT HOLD', sum(1 for _k, x in n3_rows if x), 'HOLDS' if n3 else 'DOES NOT HOLD', c['gates'], nitems, len([k for k in entered if k in safe['entries']]),
        sum(x[1] for x in C['wait']), sum(x[2] for x in C['wait']), sum(x[3] for x in C['wait']), eps_w[3], 'HOLDS' if n4 else 'DOES NOT HOLD', c['s'], c['p'], c['f'],
        'WRITTEN AND READ BACK' if readme_ok else 'NOT READ BACK', len(leds), 'ALL' if all(l[4] for l in leds) else 'NOT ALL', 'EQUALS (10)`S' if count_ok else 'DIFFERS',
        'HOLDS' if n5 else 'DOES NOT HOLD', 'HOLDS' if n6 else 'DOES NOT HOLD', root['root'][:8] if root else 'NONE', 'GIVEN' if rootw and rootw[-1]['answer'] else 'NONE', tot_h, tot_w,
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
