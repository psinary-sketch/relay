# -*- coding: utf-8 -*-
"""tools/b782_close.py -- b782, (R392)(2): THE RECORD CLOSE. b781's close tool (tools/b781_close.py, read whole at 21:13Z-21:21Z) set to
(R392): its scans carried with this act's names, unchanged in what they read; its page cut to this act's six editions, six builder checks, six
gates, six questions and the annotation; the count of (9) in place of b781's; the carried lines of (10), each quoting what b781's closing
carries where (10) names it; written by the Write tool at Component 4 and committed before any run.

(2): "THE CLOSE is a record close in the words of (R390)(2), with this act's banks in G-ACTROOT-BANKED's list and data/b782_closing.txt as its
one closing page. It builds no Lean, computes nothing, dispatches nothing and deposits nothing."

What this tool changes from b781's: no ladder, no runs, no hypotheses; six editions, each its composition's digest beside part 2's, its blob at
the papers' HEAD, its source and its unversioned file at the bytes of the act's start; the 64 keys each with its disposition; six builder checks
by their feet; six gates, each with the items its read prints (37 by the reads' own lines), each item carried by one line of (10) and its read
line checked for its own "ITEM n"; six questions, each answer printed whole with its time; five entries of the gated repository read back and
the edition that stays out read absent from the gated tree; [A1] and [A2] at the papers' HEAD; [K1] to [K3]; (bo) to (bq); [W8] to [W12].
THE WAITS: b781's tool timed each wait from the last relay push capture before its question. At this act no relay push stood between the
gate reads' commits and the six questions (the relay's captures 18:16:46Z and 21:08:36Z, data/b782_defects.txt (c)), so a push counts for a
question only when it is at or after the last relay step row before the question; with none, the wait runs from the question.

  python -X utf8 -u tools/b782_close.py scans dry|bank
        the ferry scan (tools/ferry_scan.py's own pass) and the identifier scan (the gate's kinds, tools/b779_gate.py ids_hit; the host's
        folders by tools/standing/hostmask.py; the profile's folder by its long and short names read from the system; a profile path in its
        drive or shell form) over every bank the act writes (data/b782_*, data/act_current.json), each arm with a planted control; by place,
        line and kind alone, never a line's text or a value; `bank` writes data/b782_close_scans.txt and .json. The address scan is its own
        tool's (tools/b782_address_scan.py).
  python -X utf8 -u tools/b782_close.py closing dry|write
        the page; scanned before it is written and refused on any identifier kind, host form, profile name or profile path. `write` writes
        data/b782_closing.txt (mode x); it refuses with no act root.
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
import b782_worklist as K   # noqa: E402
import b779_gate as GT      # noqa: E402   ### ids_hit, the kinds tools/b782_gate.py reads
import b782_keys as KT      # noqa: E402
import ferry_scan as FS     # noqa: E402
import hostmask as HM       # noqa: E402

ACT = 'b782'
NL = '\n'
PP = K.PP
GATED = K.GATED_DIR
OPENING = '2026-12-05T17:22:36Z'   # ### the opening row, step 1 (data/b782_steps.json row 1, relay cad2b579), the ceiling's start ((R392)(3))
CEILING_H = 9
CEILING_END = '2026-12-06T02:22:36Z'
ED_BY, GATE_BY = '2026-12-05T19:22:36Z', '2026-12-06T00:22:36Z'   # ### (3): the editions and the annotation by hour 2 ; the last gate begun by hour 7
SCANS = 'b782_close_scans'
CLOSING = 'b782_closing.txt'
ROOT_HEADER = 'Next act'
HOOK_BANK = 'data/b782_hook_refusals.txt'      # ### the hook's own bank, appended by the hook alone and never staged
LEDGERS_PP = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md', 'BIBLIOGRAPHY.md')
LEDGERS_RELAY = ('data/act_roots.txt', 'data/b675_corrigenda.txt')
GATED_AT = '01acbd9870e98a451bf7ccaa646ad19087e05c59'   # ### the gated repository's main by b781's closing (data/b782_safe.json, branch made at it)
ORDER = ('SIMP', 'BAL', 'ARITY', 'PAIR', 'LEVEL', 'INV')   # ### (6)'s order
TITLES = {
    'SIMP': 'Simplicity of Riemann Zeros v2.0.1',
    'BAL': 'Balance and Positivity v1.0.1',
    'ARITY': 'Index Arity at the Critical Line v1.2',
    'PAIR': 'The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24 v1.1',
    'LEVEL': 'The Level Curves of the Real Part of \u03be v1.0.1',
    'INV': 'Invariance Barriers in Analytic Number Theory v2.2',
}
EDITION_NAMES = {
    'SIMP': 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_1.md',
    'BAL': 'phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_1.md',
    'ARITY': 'phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_2.md',
    'PAIR': 'phase1.5/deep-structure/THE_TWO_THREE_SUBSTRATE_AND_THE_TRIVIUM_v1_1.md',
    'LEVEL': 'phase1.5/rcurve/R_CURVE_CRITERION_v1_0_1.md',
    'INV': 'phase1.5/method/INVARIANCE_BARRIERS_v2_2.md',
}
PUT_OF = dict(SIMP=1, BAL=2, ARITY=3, PAIR=4, LEVEL=5, INV=6)
# ### the author's word at each gate, by its opening (data/b782_author_answers.txt), and the disposition it gives
WORDS = {
    'SIMP': ('Enter v2.0.1 (Recommended)', 'ENTERS'),
    'BAL': ('Enter v1.0.1, as your option 2 states it.', 'ENTERS'),
    'ARITY': ('Do not enter (Recommended)', 'STAYS OUT'),
    'PAIR': ('Enter v1.1, as your option 1 states it, with one change', 'ENTERS'),
    'LEVEL': ('Enter v1.0.1 (Recommended)', 'ENTERS'),
    'INV': ('Enter v2.2 (Recommended)', 'ENTERS'),
}
COUNT9 = dict(keys=64, editions=6, builder_checks=6, gates=6, questions=6, a=2, corrigendum=3, f=3, w=5)   # ### (R392)(9), ferry :27
ITEMS_WANT = dict(SIMP=5, BAL=4, ARITY=7, PAIR=5, LEVEL=5, INV=11)   # ### each read's "## THE ITEMS: N" line, read again by this tool
# ### each item a gate printed: (n, the read's line that names "ITEM n", the item in one line); the words are the reads' and the questions'
ITEMS = {
    'SIMP': (
        (1, 34, 'Speiser`s reference line (:173) states no read; the body states a classical attribution and rests no step of Theorems 1 to 5 on the work, so [W11]`s words may fit'),
        (2, 37, 'Garunk\u0161tis`s line (:174) states no read, and :138, :139 and :175 cite through it, Spira`s statement among them; [W11]`s words may fit'),
        (3, 50, 'the line :142, "each source read at the pages its reference names", where the references give page ranges and not the pages read (:172 gives 179-330 where pp. 179-181 were read; :170 gives no page)'),
        (4, 91, ':91 says Mazur and Wiles leave the semi-simplicity of those operators undecided, where their line (:172) does not say the source was read whole'),
        (5, 94, ':93 says Connes, Consani and Moscovici list the condition among their unproved steps, where their line (:170) does not name the place read (their \u00a78)'),
    ),
    'BAL': (
        (1, 47, ':31 says A Place to Stand describes \u03be by instructions "each of which by its own condition singles out the line", beside v7.1 :291 and :2146: the frame`s wording, one wording item across the papers inside and the book, settled once at their next editions (the author`s answer to gate 2)'),
        (2, 65, 'the heading :164, "The five registers", counts things it does not name'),
        (3, 71, ':80 says what Voros`s work does not give, the line not saying read whole; by the author`s answer to gate 2, Voros is in the bibliography as read at text (BIBLIOGRAPHY :317) and the line takes that'),
        (4, 74, ':102 says the reading is not Weil`s text, the line not saying read whole; by the author`s answer to gate 2, Weil is read at text (BIBLIOGRAPHY :318) and the line takes that'),
    ),
    'ARITY': (
        (1, 14, 'the head`s :7 says pair positivity "is what has reached the centre wherever the centre has been reached", where \u00a73`s fifth row, Deligne`s, reaches it with a positivity in one index'),
        (2, 47, 'Hadamard`s place read: the back matter`s :115 names \u00a7\u00a71-5 where BIBLIOGRAPHY :384 records \u00a7\u00a74 and 5'),
        (3, 50, 'de la Vall\u00e9e Poussin`s place read: :115 names Chapter III where BIBLIOGRAPHY :354 records the Premi\u00e8re Partie'),
        (4, 54, 'Milne`s line :161 gives no year'),
        (5, 56, 'seven works` stated reads (:117-:119: Lee and Yang; Mallows and Sloane; Duursma; Chinen; Ihara; Lubotzky, Phillips and Sarnak; Hashimoto) have no row in the bibliography or a source bank'),
        (6, 71, 'line (d), STRUCK: the Summary`s :13 says that in four settings of \u00a73 "what proves it is a positivity in pairs", where \u00a73`s :45 says it of the first two rows only'),
        (7, 104, 'Balance and Positivity v1.0.1 :104, inside, says this paper sorts "this and three other settings", where its \u00a73 sorts five and \u03b6'),
    ),
    'PAIR': (
        (1, 44, 'Cox`s line :158 names no year or edition beside reads given by page (:125)'),
        (2, 46, 'six works` stated reads (Cox, Lang, Nathanson, Ovsienko, Yuan, Luo and Togb\u00e9, Sylvester) have no row in the bibliography or a source bank'),
        (3, 54, 'Serre`s Trees is named at :122 as not read and has no reference line, which [W11]`s words would give'),
        (4, 83, 'the glossary`s :152 calls "Trivium" "an earlier name in these papers" for \u03c3 = 1/2, extended to the seven fields, where v7.1 uses it for \u03c3 = 1/2 alone (:173, :2190); by the author`s answer to gate 4, this paper`s sentence to bring into line, carried here and not to the monograph`s next edition'),
        (5, 108, 'the heading :132 speaks of "the six papers it graded" and names none of them'),
    ),
    'LEVEL': (
        (1, 48, 'Lagarias`s line :174 names the printing of 1999 where the read was the revision of 5 October 1998 (:140; BIBLIOGRAPHY :306)'),
        (2, 52, 'Speiser`s line :175 states no read; [W11]`s words fit it'),
        (3, 82, 'v7.1 :2070 places the run of record in this paper`s Chapter 6, where the run is its \u00a79, as v7.1`s own table of pins gives it'),
        (4, 113, 'the lead-in :151 counts "two conditions" and names one, V = 0'),
        (5, 122, 'the errata`s :154 says the statement about \u03be\u2032 "was not Speiser`s", and no read of Speiser is recorded'),
    ),
    'INV': (
        (1, 17, 'the subtitle :3 names \u03be where the Theorem (:28) and the head (:9) name \u03b6'),
        (2, 65, 'Bombieri and Hejhal`s line :206 states no read, where The Epstein Control Object cites them through Hejhal 1987 \u00a7IX'),
        (3, 68, 'Potter and Titchmarsh`s line :215 states no read, where The Epstein Control Object cites them through Stark (BIBLIOGRAPHY :285)'),
        (4, 71, 'Davenport and Heilbronn`s line :208 and Voronin`s :216 state no read, where the body cites both through Titchmarsh`s note 10.27 and Lee'),
        (5, 74, 'Epstein`s line :210 gives a title no bank verifies (BIBLIOGRAPHY :257)'),
        (6, 77, 'three works` stated reads have no row in the bibliography: Lang (:165), Couveignes and Edixhoven (:168), Diamond, Montgomery and Vorhauer (:170)'),
        (7, 84, 'Apostol`s read names Theorem 11.7 at page 231 (:171, :75) where BIBLIOGRAPHY :322 records Theorem 11.6 at page 230'),
        (8, 102, ':123`s frame sentence beside v7.1 :291, carried as the author`s answer to gate 2 says'),
        (9, 106, 'v7.1 :675 says a product without a functional equation "can have zeros far from any line" (this paper`s \u00a75), where \u00a75`s curve approaches Re s = 1'),
        (10, 131, ':119 says The Epstein Control Object tabulates nonnegative coefficients as compiled at Z, where that paper`s table gives them "by definition"'),
        (11, 159, ':84 and :87 say the Beurling system has no functional equation, on a read of Diamond, Montgomery and Vorhauer no bank holds (the relay`s bank read their abstract alone)'),
    ),
}
# ### the lines carried beyond each item's own paper, each by the answer or the read that carries it
EXTRA = (
    ('the next edition of Balance and Positivity', 'Index Arity`s ITEM 7: its :104 count, "this and three other settings", where Index Arity`s \u00a73 sorts five and \u03b6 (data/b782_gate_read_ARITY.txt :104, :132)'),
    ('the next edition of The Epstein Control Object', 'Invariance Barriers` ITEM 1: its two sentences naming the pair as \u03be and Z (data/b782_gate_read_INV.txt :17, :179-:180 ; the answer to gate 6, its option 1)'),
    ('the monograph`s next edition', 'Balance and Positivity`s ITEM 1: v7.1 :291 and :2146 beside the papers` frame wording (v7.1 :1140, :2150), one wording item settled once (the answer to gate 2, its option 2)'),
    ('the monograph`s next edition', 'The Level Curves` ITEM 3: v7.1 :2070`s pointer to Chapter 6 for the run of record, which is \u00a79 (the answer to gate 5, its option 1)'),
    ('the monograph`s next edition', 'Invariance Barriers` ITEM 8: the frame wording beside :123, as Balance and Positivity`s ITEM 1 (the answer to gate 6, its option 1)'),
    ('the monograph`s next edition', 'Invariance Barriers` ITEM 9: v7.1 :675, "zeros far from any line", beside the edition`s \u00a75 (the answer to gate 6, its option 1)'),
    ('the next edition of Invariance Barriers in Analytic Number Theory', 'the builder`s NOTE at the entry`s stage, not a refusal: A2`s row :145 names zqZeroConfig at SIDEExplicitFormula/Schema/ZQ/Zeros.lean :319, a line the row does not state (data/b782_safe.json :589 ; data/b782_defects.txt (d))'),
    ('the next edition of Invariance Barriers in Analytic Number Theory', '[W11]: Baker, Gill and Solovay`s line :205 takes [W11]`s words, printed once and not an item (data/b782_gate_read_INV.txt :46-:48)'),
    ('the next gate of Index Arity at the Critical Line', 'the builder`s check printed by a reader keeping refusals alone, its NOTE lines not read; the edition took no stage, so no NOTE of it is on record (data/b782_defects.txt (d))'),
)
NOT_CARRIED = (
    'The Pair {2, 3}`s ITEM 4 to the monograph`s next edition: NOT CARRIED, by the author`s change at gate 4 ("carried to this paper`s next edition and not to the monograph`s")',
    'Simplicity of Riemann Zeros` read :80-:82, printed for the author`s read and not an item (v7.1 :1185 and :1200, "each located by a change of sign, and so [are] simple", beside the edition`s :51, "a sign change says the zero has odd order"): carried by no clause of (10)',
)
W_ENTRIES = {
    4: 'BANKED (8): the re-cuts went on (six editions by part 2`s keys, five entered) ; no wording task beyond (5)(e)`s re-cut of "the programme"',
    5: 'APPLIED by part 2`s keys ((5)(e)): each sentence using "the programme" re-cut by its context, its needle counted below in each source and edition ; carried by [K1] to each paper inside at its next edition',
    6: 'APPLIED at each gate`s line (c): a reference line the tool fails to match to a name in the body printed in the read and not an item (the six reads)',
    7: 'APPLIED at each gate`s line (c): one line "Not read; named for the history" printed once (Invariance Barriers :205), for that paper`s next edition ; items where [W11]`s words fit carried as items (Simplicity 1 and 2, The Pair 3, The Level Curves 2)',
    8: 'THIS ACT: the act of re-cut papers for the gated repository, by the author`s answer at b781`s root',
}
PATH_RX = re.compile(r'(?i:[A-Z]:[\\/]+Users[\\/]+)|(?i:/[a-z]/Users/)')
CHROME = ('GATE.md', 'MAP_BETWEEN_PAPERS.md', 'MAP_OF_LEAN.md')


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


# ### ------------------------------------------------------------------ THE SCANS (b781's, this act's names)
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
    L = ['%s -- (R392)(2): THE FERRY SCAN AND THE IDENTIFIER SCAN OVER EVERY BANK THE ACT WRITES (%s; tools/b782_close.py scans)' % (ACT, utc()), '',
         '### every file data/%s_* (tracked or not, none binary) and data/act_current.json, this bank not among them; the ferry scan by tools/ferry_scan.py`s'
         % ACT, '### own pass (_scan_both: the struck clauses of data/STRUCK_CLAUSES.md and the stems read from their owners, each excepted use apart); the',
         '### identifier scan by the gate`s kinds (tools/b779_gate.py ids_hit, as tools/b782_gate.py reads them), the host`s folders by',
         '### tools/standing/hostmask.py`s count, the profile`s folder by its long and short names read from the system, and a profile path in its drive or',
         '### shell form. By place, line and kind alone: no line`s text and no value printed. A ferry hit is a string, not a fault; the reader rules each',
         '### (data/b782_events.txt). The hook`s own bank (%s) is among the banks, counted as any other, and named apart under N5 on the closing page.' % HOOK_BANK, '',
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
    # ### every commit of the act in the relay and the papers: git rev-list from the act's start (the relay's 2c9ff596, the papers' 518ab3ef)
    # ### to HEAD; the gated repository's commits after b781's 01acbd98, each read at its remote's main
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
    out = []
    for k, p in zip(ORDER, e['papers']):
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
        prog = (s0.decode('utf-8', 'replace').lower().count('the programme'), b.decode('utf-8', 'replace').lower().count('the programme'))
        out.append(dict(key=k, edition=ed, source=src, keys=p['keys'], part2=p['want_sha'], comp=p['comp_sha'], bytes=p['comp_bytes'],
                        lines=p['comp_lines'], verdict=p['verdict'],
                        returned=[str(x) for x in (p.get('returned') or []) + (p.get('returned_d') or []) + (p.get('returned_b') or [])],
                        head=sha(b) if rc == 0 else None, commits=first, unaltered=bool(first) and len(first) == 1 and b == at_first,
                        src_same=bool(s0) and s0 == s1, unv=unv, unv_state=unv_state, rows=p['rows'], name_ok=(ed == EDITION_NAMES[k]),
                        prog=prog, ids=(p.get('ids_src'), p.get('ids_comp'), p.get('ids_risen')),
                        screens=(p.get('screens_src'), p.get('screens_comp'))))
    return e, out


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


# ### ------------------------------------------------------------------ THE TRANSCRIPT'S QUESTIONS AND ANSWERS (b781's)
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
    t = rd('%s_relay_push-b782-preroot_push_out.txt' % ACT)
    return re.findall(r'capture on -> \S+ \((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', t)


def events_waits():
    # ### the events bank's figure for each question it times: "... (data/b782_put_N.json) ... THE WAIT: from the question of HH:MM:SSZ to
    # ### HH:MM:SSZ, M min S s", or "from the push of" where a push carried the question's cited banks
    out = {}
    for l in rd('%s_events.txt' % ACT).split(NL):
        m = re.search(r'data/%s_put_(\d+)\.json\).*?THE WAIT: from the (push|question) of (\d\d:\d\d:\d\dZ) to (\d\d:\d\d:\d\dZ), (\d+) min (\d+) s' % ACT, l)
        if m:
            out[int(m.group(1))] = (m.group(2), m.group(3), m.group(4), int(m.group(5)) * 60 + int(m.group(6)))
    return out


def waits():
    A = asks()
    caps = push_captures()
    evs = events_waits()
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
        start = push or ask or j['at']
        ans = list(h['answers'].values())[0] if h and h['answers'] else None
        fp = secs(push, end) if (push and end) else None
        fq = secs(ask, end) if (ask and end) else None
        out.append(dict(k=k, header=q['header'], put=j['at'], ask=ask, push=push, last_row=last, start=start, end=end,
                        from_push=fp, from_q=fq, wait=(fp if push else fq), by=('push' if push else 'question'),
                        hours=round(hours(start, end), 2) if end else None, answer=ans, asked=len(hits), events=evs.get(k)))
    return out


# ### ------------------------------------------------------------------ THE COUNT OF (9)
def ot_head():
    return git(PP, 'show', 'HEAD:OPEN_TRAILS.md')[1].decode('utf-8').split(NL)


def fi_head():
    return git(PP, 'show', 'HEAD:FINDINGS.md')[1].decode('utf-8').split(NL)


def first_ts(line):
    m = re.findall(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', line)
    return m[0] if m else None


def foot(name):
    p = os.path.join(D, name)
    if not os.path.isfile(p):
        return 'ABSENT'
    L = [l for l in rd(name).split(NL) if l.startswith('### ###')]
    return L[-1] if L else 'NO VERDICT LINE'


def count9(ED):
    # ### (a) the 64 keys
    keys = [(x['key'], r['id'], r['kind'], r['verdict'] + ((' at :%s' % r['line']) if r.get('line') not in (None, '', '-') else '')) for x in ED for r in x['rows']]
    # ### (b) the six builder checks, each by its foot
    checks = [(k, first_ts(rd('%s_builder_check_%s.txt' % (ACT, k)).split(NL)[0]) if os.path.isfile(os.path.join(D, '%s_builder_check_%s.txt' % (ACT, k))) else None,
               foot('%s_builder_check_%s.txt' % (ACT, k))) for k in ORDER]
    # ### (c) the six gates, each with its items: the read's own count and each item's line checked for its "ITEM n"
    gates = []
    for k in ORDER:
        gr = rd('%s_gate_read_%s.txt' % (ACT, k)).split(NL) if os.path.isfile(os.path.join(D, '%s_gate_read_%s.txt' % (ACT, k))) else []
        il = [(i + 1, l) for i, l in enumerate(gr) if re.match(r'^## THE ITEMS: (\d+) ', l)]
        n_read = int(re.match(r'^## THE ITEMS: (\d+) ', il[0][1]).group(1)) if il else None
        rows = []
        for n, ln, words in ITEMS[k]:
            line = gr[ln - 1] if 0 < ln <= len(gr) else ''
            found = re.search(r'ITEMS? (?:\d+ and )?%d\b' % n, line) is not None or ('ITEM %d' % n) in line
            rows.append((n, ln, words, found))
        gh = rd('%s_gate_%s.txt' % (ACT, k)).split(NL)[0] if os.path.isfile(os.path.join(D, '%s_gate_%s.txt' % (ACT, k))) else ''
        gates.append(dict(key=k, items_line=il[0] if il else None, n_read=n_read, rows=rows, gate_at=first_ts(gh)))
    # ### (e) the two lines of [A], (g) the three fact items of [F]
    ot, fi = ot_head(), fi_head()
    an = jl('%s_annotation.json' % ACT)
    a_rows = [(x['key'], x['file'], int(x['line']), (fi if x['file'] == 'FINDINGS.md' else ot)[int(x['line']) - 1] == x['text'], x['text']) for x in an['lines']]
    fj = jl('%s_facts.json' % ACT)
    facts = [(x['key'], int(x['line']), x['text'], ot[int(x['line']) - 1] == x['text']) for x in fj['lines']]
    fi_last = max(i for i, l in enumerate(fi, 1) if l.strip())
    a_led = dict((x['file'], x) for x in an['ledgers'])
    f_led = dict((x['file'], x) for x in fj['ledgers'])
    a2_end = a_led['OPEN_TRAILS.md']['new_bytes'] == f_led['OPEN_TRAILS.md']['old_bytes']
    # ### (f) the three corrigendum lines
    p3 = rd('%s_texts.txt' % ACT).split(NL)
    corr = [(m.group(1), i, l.strip()) for i, l in enumerate(rd('%s_corrigendum.txt' % ACT).split(NL), 1) for m in [re.match(r'^  \(([a-z]{2})\) ', l)] if m]
    p3c = dict((m.group(1), l) for l in p3 for m in [re.match(r'^\(([a-z]{2})\) ', l)] if m)
    corr = [(a_, i_, t_, p3c.get(a_) == t_.split(' -- READ: ')[0]) for a_, i_, t_ in corr]
    # ### (h) the five entries of [W]
    aw = rd('%s_author_words.txt' % ACT).split(NL)
    w = [(i, l.strip(), W_ENTRIES.get(i, 'NOT SET BY THIS TOOL')) for i, l in enumerate(aw, 1) if l.startswith('[W') and 4 <= i <= 8]
    return dict(keys=keys, checks=checks, gates=gates, a=a_rows, fi_last=fi_last, a2_end=a2_end, a_led=a_led, f_led=f_led, facts=facts, corr=corr, w=w,
                lc=jl('%s_ledgers.json' % ACT))


def b781_lines(to):
    return [(i, l[len('  TO %s: ' % to):]) for i, l in enumerate(rd('b781_closing.txt').split(NL), 1) if l.startswith('  TO %s: ' % to)]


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


def whole(name):
    p = os.path.join(D, name)
    return ['    ' + l for l in rd(name).rstrip(NL).split(NL)] if os.path.isfile(p) else ['    ### %s ABSENT' % name]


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
    C = count9(ED)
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
    gate_banks = sorted(os.path.basename(p) for p in glob.glob(os.path.join(D, '%s_gate_*.txt' % ACT)))
    face = glob.glob(os.path.join(D, '%s_registration_*' % ACT)) + glob.glob(os.path.join(D, '%s_face*' % ACT))
    scores = glob.glob(os.path.join(D, '%s_scores*' % ACT))
    prev = glob.glob(os.path.join(D, '%s_prev*' % ACT)) + glob.glob(os.path.join(D, '%s_*prevmode*' % ACT))
    safe = jl('%s_safe.json' % ACT)
    rootq = [(k, j) for k, j in puts() if j['questions'][0]['header'] == ROOT_HEADER]
    rootw = [w for w in W if w['header'] == ROOT_HEADER]
    gw = dict((w['header'].split()[0], w) for w in W if w['header'] != ROOT_HEADER)
    fl = dict((f[0], f[1]) for f in C['facts'])
    L = ['%s -- THE CLOSING RECORD, UNDER (R392): SIX RE-CUT PAPERS BY 64 KEYS, EACH CHECKED BY THE LEAN MAP BUILDER, PUT TO THE GATE AND TO THE AUTHOR, AND THE ANNOTATION TO THE READING OF F2, A RECORD CLOSE (%s; tools/b782_close.py closing)' % (ACT, now), '']
    L += ['### (R392)(2): a record close in the words of (R390)(2). It builds no Lean, computes nothing, dispatches nothing and deposits nothing. The',
          '### commits read back at each remote; each edition`s digest beside part 2`s; each ledger`s old bytes a prefix of its new; the address, ferry and',
          '### identifier scans over every commit and bank; the count of (9) with each item`s disposition; the hours by step with the waits apart; the',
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
    gnat = [c for c, v in gated['rows'] if v not in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN')]
    ent = [(k, safe['entries'][k]) for k in ORDER if k in safe['entries']]
    L += ['  Leveled-Foundations-Safe (private): the remote main %s (%s), the clone`s HEAD %s on %s, clean %s ; commits after b781`s %s: %d, read back at the remote %d, not at the remote %s ; the entries` commits %s (data/b782_safe.json)' % (
        (gated['remote'] or 'NONE')[:8], gated['how'], gated['head'][:8], gated['branch'], gated['clean'], GATED_AT[:8], len(gated['after']),
        len(gated['after']) - len(gnat), ', '.join(c[:8] for c in gnat) or 'NONE', ', '.join('%s %s' % (k, e_['commit']['sha'][:8]) for k, e_ in ent))]
    L += ['      %s %s' % (c[:8], v) for c, v in gated['rows']]
    L += ['  the commits after this page (the closing commit and its step row) are pushed after it and read back in the closing message', '']
    # ### the annotation, (4), N3
    L += ['## (4), N3: THE ANNOTATION TO THE READING OF F2, [A1] AND [A2] AT THE PAPERS` HEAD (data/b782_annotation.json ; data/b782_annotation_readback.txt)']
    for k_, f_, n_, e_, t_ in C['a']:
        L.append('  %s %s :%d %s ; %s' % (k_, f_, n_, 'ENTERED, EQUAL TO THE BANK' if e_ else 'DIFFERS FROM THE BANK', t_[:260] + (' ...' if len(t_) > 260 else '')))
    L += ['  [A1] at FINDINGS :%d, the ledger`s last line at HEAD :%d, %s ; [A2] at OPEN_TRAILS :20607, the end of the ledger at its write (the annotation`s new bytes %s, the fact items` old bytes %s, %s), [K1] to [K3] after it' % (
        [x for x in C['a'] if x[0] == '[A1]'][0][2], C['fi_last'], 'AT THE END' if [x for x in C['a'] if x[0] == '[A1]'][0][2] == C['fi_last'] else 'NOT AT THE END',
        format(C['a_led']['OPEN_TRAILS.md']['new_bytes'], ','), format(C['f_led']['OPEN_TRAILS.md']['old_bytes'], ','), 'EQUAL' if C['a2_end'] else 'DIFFER'),
          '  the annotation tool`s foot (data/b782_annotation.txt): %s' % foot('%s_annotation.txt' % ACT),
          '  read back at the papers` remote (data/b782_annotation_readback.txt, its foot): %s' % foot('%s_annotation_readback.txt' % ACT),
          '  the fact item at OPEN_TRAILS :20603 not edited: OPEN_TRAILS a prefix from %s to HEAD (the ledgers below)' % K.PRE_PP[:8], '']
    # ### the editions
    L += ['## (2), (5), N1: THE SIX EDITIONS, EACH COMPOSITION`S DIGEST BESIDE PART 2`S, AND ITS BLOB AT THE PAPERS` HEAD (data/b782_editions.json, written %s)' % EJ['at']]
    for x in ED:
        L.append('  %-5s %s: keys %d ; part 2 %s ; composed %s ; %s ; returned %s ; at HEAD %s %s ; %s bytes, %s lines ; written by %s, unaltered since %s ; its source %s %s ; its unversioned file %s %s ; the name part 2 gives %s' % (
            x['key'], x['edition'], x['keys'], x['part2'][:16], x['comp'][:16], x['verdict'], ', '.join(x['returned']) or 'NONE', (x['head'] or 'ABSENT')[:16],
            'EQUAL' if x['head'] == x['comp'] == x['part2'] else 'DIFFERS', format(x['bytes'], ','), x['lines'], ', '.join(c[:8] for c in x['commits']) or 'NONE',
            x['unaltered'], x['source'].split('/')[-1], 'AT THE ACT`S START BYTES' if x['src_same'] else 'CHANGED OR ABSENT', x['unv'].split('/')[-1], x['unv_state'],
            'AS WANTED' if x['name_ok'] else 'NOT AS WANTED'))
        L.append('        the keys tool`s controls: identifiers in the source %s, in the edition %s, risen %s ; the card`s screens flagging %s lines in the source and %s in the edition' % (
            x['ids'][0], x['ids'][1], x['ids'][2], x['screens'][0], x['screens'][1]))
    L += ['  (5)(a)-(c), the keys tool`s verdicts (data/b782_editions.txt, its feet): %s' % ' '.join(l for l in rd('%s_editions.txt' % ACT).split(NL) if l.startswith('### ###')),
          '  (5)(f), the REGISTRY blocks (data/b782_ledgers.json): %s' % ' ; '.join('[%d] %s at REGISTRY :%s, %s, keys %d' % (b_['n'], b_['id'], b_['row'], b_['version'], b_['keys']) for b_ in C['lc']['blocks']),
          '  (5)(f), the ledgers tool`s foot: %s' % (C['lc'].get('verdict') or 'NONE'),
          '  the papers` files changed from %s to HEAD: %s' % (K.PRE_PP[:8], ' ; '.join(' '.join(x) for x in chg)), '']
    # ### ledgers
    L += ['## (2): THE LEDGERS, EACH ONE`S OLD BYTES A PREFIX OF ITS NEW (the papers` from %s to HEAD, the relay`s from %s to the working file)' % (K.PRE_PP[:8], K.PRE_RELAY[:8])]
    L += ['  %-13s %-26s %10d to %10d bytes ; a prefix %s ; lines added %d' % l for l in leds]
    L += ['']
    # ### scans
    L += ['## (2): THE SCANS',
          '  the address scan over the act`s commits and banks (data/b782_address_scan.txt, its foot): %s' % addr,
          '  the per-commit scans (data/b782_address_scan_commits.txt): %d rows, %d with a count above 0' % (
              len(percommit), sum(1 for x in percommit if any(int(v) for v in x))),
          '  the gated repository: five commits of the act, the entries of (6)(e) (data/b782_safe.txt, its foot): %s' % foot('%s_safe.txt' % ACT),
          '  the ferry and identifier scans over every bank (data/b782_close_scans.txt, its foot): %s' % (sc['verdict'] if sc else 'ABSENT'),
          '  the same scans over the %d banks written or changed since that bank: ferry hits %d ; identifier kinds %d banks ; host forms %d ; profile name %d ; profile paths %d%s' % (
              len(arows), len(ahits), sum(1 for r in arows if r['kinds']), sum(r['host'] for r in arows), sum(r['profile'] for r in arows),
              sum(r['ppath'] for r in arows), (' -- ' + '; '.join('%s :%d col %d %s' % h for h in ahits)) if ahits else '')]
    allrows = dict((r['bank'], r) for r in (sc['rows'] if sc else []))
    allrows.update(dict((r['bank'], r) for r in arows))
    fb = [r for b_, r in sorted(allrows.items()) if flagged(r)]
    L += ['  the banks holding an identifier kind, a host form, the profile name or a profile path, by bank, no form printed: %s' % (
        '; '.join('%s (%s ; host %d ; profile %d ; paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in fb) if fb else 'NONE'), '']
    # ### the count of (9)
    nitems = sum(len(g['rows']) for g in C['gates'])
    answered = [k for k in ORDER if gw.get(k) and gw[k]['answer']]
    c = dict(keys=len(C['keys']), editions=len(ED), builder_checks=len([x for x in C['checks'] if x[2] != 'ABSENT']), gates=len([g for g in C['gates'] if g['items_line']]),
             questions=len(answered), a=len(C['a']), corrigendum=len(C['corr']), f=len(C['facts']), w=len(C['w']))
    L += ['## (9) THE COUNT, ONE DISPOSITION EACH, NONE SILENT: keys %d ; editions %d ; builder checks %d ; gates %d, with %d items ; questions and answers %d ; lines of [A] %d ; corrigendum lines %d ; fact items of [F] %d ; entries of [W] %d' % (
        c['keys'], c['editions'], c['builder_checks'], c['gates'], nitems, c['questions'], c['a'], c['corrigendum'], c['f'], c['w'])]
    L += ['### (a) THE 64 KEYS OF PART 2 IN SIX PAPERS (data/b782_editions.json) -- paper | key | kind | disposition (at the line of the edition it applies at)']
    L += ['  %-5s %-8s %-13s %s' % k for k in C['keys']]
    L += ['### (b) THE SIX EDITIONS: each WRITTEN as a new file beside its source at part 2`s digest, its line above under (5) ; its gate`s disposition at (e)']
    L += ['  %-5s %s WRITTEN, %s, %s' % (x['key'], x['edition'], x['verdict'], 'ITS BLOB AT HEAD EQUAL' if x['head'] == x['comp'] == x['part2'] else 'ITS BLOB AT HEAD DIFFERS') for x in ED]
    L += ['### (c) THE SIX BUILDER CHECKS OF (6)(a), EACH BEFORE ITS QUESTION (data/b782_builder_check_<paper>.txt, its run time and its foot)']
    L += ['  %-5s %s %s' % (k, (t_ or '?')[11:19], f_) for k, t_, f_ in C['checks']]
    L += ['### (d) THE SIX GATES OF (6)(b) AND (c), EACH WITH ITS ITEMS (data/b782_gate_<paper>.txt and the seat`s read data/b782_gate_read_<paper>.txt): the read`s own count beside this tool`s table ; each item carried by its own line under (10)']
    for g in C['gates']:
        nf = [r for r in g['rows'] if not r[3]]
        L.append('  %-5s the gate bank at %s ; the read`s count %s (the read :%s) ; this tool`s table %d, %s ; each item`s read line naming its "ITEM n" %d of %d%s' % (
            g['key'], (g['gate_at'] or '?')[11:19], g['n_read'], g['items_line'][0] if g['items_line'] else '?', len(g['rows']),
            'EQUAL' if g['n_read'] == len(g['rows']) == ITEMS_WANT[g['key']] else 'DIFFERS', len(g['rows']) - len(nf), len(g['rows']),
            (' -- NOT FOUND AT: ' + ', '.join('ITEM %d :%d' % (r[0], r[1]) for r in nf)) if nf else ''))
    L += ['  %s' % x for x in NOT_CARRIED]
    L += ['### (e) THE SIX QUESTIONS OF (6)(d) AND THEIR ANSWERS (data/b782_put_<n>.json ; data/b782_author_answers.txt ; the transcript`s answer record), each with its time and the disposition it gives']
    for k in ORDER:
        w = gw.get(k)
        want, disp = WORDS[k]
        ok = bool(w and w['answer'] and w['answer'].startswith(want))
        L.append('  %-5s q%s put %s, asked %s, answered %s ; the wait %s from the %s ; %s on the author`s word %s' % (
            k, w['k'] if w else '?', (w['put'] if w else '?')[11:19], ((w['ask'] or '?') if w else '?')[11:19], ((w['end'] or 'UNANSWERED') if w else '?')[11:19],
            ms(w['wait']) if w else '-', w['by'] if w else '-', disp if ok else 'THE WORD NOT AS THIS TOOL READS IT', 'READ' if ok else 'NOT READ'))
        L.append('        THE ANSWER: "%s"' % ((w['answer'] if w else None) or 'NONE'))
        e_ = safe['entries'].get(k)
        if disp == 'ENTERS' and e_:
            pin = e_['readback'].get('papers_inside') or []
            L.append('        ENTERED: the commit %s at %s (its parent %s), the maps rebuilt whole by the builders (%s), read back at %s: the remote main %s, equal %s, %d papers inside, private %s, as wanted %s ; the name in the gated tree now %s' % (
                e_['commit']['sha'][:8], e_['commit']['at'], e_['commit']['parent'][:8], ' ; '.join('%s exit %s' % (b_['builder'], b_['rc']) for b_ in e_['stage'].get('builders') or []),
                e_['readback']['at'], (e_['readback'].get('remote_main') or '?')[:8], e_['readback'].get('equal'), len(pin), e_['readback'].get('private'),
                e_['readback'].get('as_wanted'), 'YES' if e_['stage']['name'] in gated['tree'] else 'NO'))
        elif disp == 'STAYS OUT':
            x = [y for y in ED if y['key'] == k][0]
            nm = x['edition'].split('/')[-1]
            L.append('        STAYS OUT: written and unaltered in the papers` repository (its blob at HEAD %s, unaltered %s) ; the name in the gated tree %s ; no entry commit for it (data/b782_safe.json %s)' % (
                'EQUAL' if x['head'] == x['comp'] else 'DIFFERS', x['unaltered'], 'ABSENT' if nm not in gated['tree'] else 'PRESENT', 'holds none' if k not in safe['entries'] else 'HOLDS ONE'))
        else:
            L.append('        ### NO ENTRY READ FOR AN EDITION THE WORD ENTERS')
    L += ['### (f) THE TWO LINES OF [A]: each ENTERED at the papers` HEAD equal to its bank, read back, under (4) above']
    L += ['  %s %s :%d %s' % (k_, f_, n_, 'ENTERED, EQUAL TO THE BANK, READ BACK' if e_ else 'DIFFERS FROM THE BANK') for k_, f_, n_, e_, _t in C['a']]
    L += ['### (g) THE THREE CORRIGENDUM LINES (bo) TO (bq) (data/b782_corrigendum.txt): each ENTERED and each open to the author`s strike']
    L += ['  (%s) %s at data/b782_corrigendum.txt :%d, %s -- %s' % (a_, 'ENTERED', i_, 'ITS TEXT BEFORE " -- READ:" EQUAL TO PART 3 BYTE FOR BYTE' if e_ else 'DIFFERS FROM PART 3',
                                                                 t_.split(' -- READ: ')[0][5:200] + (' ...' if len(t_.split(' -- READ: ')[0]) > 200 else ''))
          for a_, i_, t_, e_ in C['corr']]
    L += ['### (h) THE THREE FACT ITEMS [K1] TO [K3] OF [F], EACH ONE LINE OF OPEN_TRAILS (data/b782_facts.txt ; read back, data/b782_facts_readback.txt: %s)' % foot('%s_facts_readback.txt' % ACT)]
    L += ['  %-5s OPEN_TRAILS :%d %s ; %s' % (f[0], f[1], 'ENTERED, EQUAL TO THE BANK' if f[3] else 'DIFFERS FROM THE BANK', f[2][:220]) for f in C['facts']]
    L += ['### (i) THE FIVE ENTRIES OF [W] (data/b782_author_words.txt :4-:8, banked at 17:24:18Z): the entry | its disposition']
    for i_, t_, d_ in C['w']:
        L += ['  :%d %s' % (i_, t_[:240] + (' ...' if len(t_) > 240 else '')), '      %s' % d_]
    L += ['      [W9]`s needle "the programme", counted in each source at the act`s start and each edition at HEAD: %s' % ' ; '.join(
        '%s %d to %d' % (x['key'], x['prog'][0], x['prog'][1]) for x in ED), '']
    # ### (7)
    L += ['## (7): tools/b782_refcompare.py run at each gate (data/b782_refcompare.txt, its foot): %s ; [H11] stands for the monograph' % foot('%s_refcompare.txt' % ACT), '']
    # ### (10): carried
    L += ['## (10) CARRIED TO THE ACTS AFTER, ONE LINE EACH']
    for i_, t_ in b781_lines('the Lean act`s second cut'):
        L.append('  TO the Lean act`s second cut: what b781`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    for i_, t_ in b781_lines('the next act that computes'):
        L.append('  TO the next act that computes: what b781`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    for i_, t_ in b781_lines('each paper at its next edition'):
        L.append('  TO each paper at its next edition: what b781`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    for i_, t_ in b781_lines('the monograph`s next edition, by (6)(e)'):
        L.append('  TO each paper at its next edition: what b781`s closing carries to the monograph`s, as its :%d words it: "%s"' % (i_, t_))
    L.append('  TO each paper inside the gated repository at its next edition: [K1] (OPEN_TRAILS :%s)' % fl.get('[K1]'))
    L.append('  TO the monograph`s next edition: [K2] (OPEN_TRAILS :%s)' % fl.get('[K2]'))
    for g in C['gates']:
        for n, ln, words, _f in g['rows']:
            L.append('  TO the next edition of %s: ITEM %d of its gate (data/b782_gate_read_%s.txt :%d): %s' % (TITLES[g['key']].rsplit(' v', 1)[0], n, g['key'], ln, words))
    for to, words in EXTRA:
        L.append('  TO %s: %s' % (to, words))
    for i_, t_ in b781_lines('the next act that edits tools') + b781_lines('the next act that edits tools, from this act'):
        L.append('  TO the next act that edits tools: what b781`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    L.append('  TO the next act that edits tools, from this act: tools/standing/rootprompt.py`s reader (relay_reader, its :221-:235), which takes a cited bank from the working tree and reads no remote, so a question the composer puts may cite a bank its remote does not yet hold (data/b782_defects.txt (c))')
    for i_, t_ in b781_lines('the navigator`s seat'):
        L.append('  TO the navigator`s seat: what b781`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    L.append('  TO the navigator`s seat: [K3] (OPEN_TRAILS :%s)' % fl.get('[K3]'))
    for i_, t_ in b781_lines('the deposit act'):
        L.append('  TO the deposit act: what b781`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    for i_, t_ in b781_lines('the author`s hand'):
        L.append('  TO the author`s hand: what b781`s closing carries to it, as its :%d words it: "%s"' % (i_, t_))
    L += ['']
    # ### hours
    L += ['## THE HOURS BY STEP, FROM THE STEP ROWS (data/b782_steps.json), THE WAITS APART']
    L += ['### row | repository | commit | at | phase | hours since the row before | of which a wait (each wait from the relay`s push capture before its question where that push followed the last relay row before it, else from the question, to the answer)']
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
    L += ['### THE WAITS FOR THE AUTHOR`S WORD: question | header | the last relay row before it | a push after that row | asked | answered | the wait, from | the events bank`s figure']
    for w in W:
        e_ = w['events']
        if e_:
            agree = '%s of %s to %s, %s, %s' % (e_[0], e_[1], e_[2], ms(e_[3]), 'AGREES' if (e_[0] == w['by'] and e_[3] == w['wait']) else (
                'AGREES WITHIN THE SECOND' if (e_[0] == w['by'] and w['wait'] is not None and abs(e_[3] - w['wait']) <= 1) else 'DIFFERS'))
        else:
            agree = 'NO FIGURE IN THE BANK'
        L.append('  q%d %-10s %s %s %s %s %-14s the %-8s ; events: %s' % (w['k'], w['header'], (w['last_row'] or 'none')[11:19], (w['push'] or 'NONE')[11:19] if w['push'] else 'NONE',
                                                                   (w['ask'] or '?')[11:19], (w['end'] or 'UNANSWERED')[11:19], ms(w['wait']), w['by'], agree))
    secs_ = sum((tsf(w['end']) - tsf(w['start'])).total_seconds() for w in W if w['end'])
    L += ['  all waits %.2f h (%d s) ; no stop on a hold at this act' % (secs_ / 3600.0, secs_)]
    used = hours(OPENING, now)
    lastgate = [x for x in C['checks'] if x[0] == ORDER[-1]][0][1]
    an_at = jl('%s_annotation.json' % ACT)['at']
    L += ['## THE CEILING ((R392)(3)): %d hours from the opening row %s, the waits inside them, ending %s ; at this page %.2f h, within by %.2f h ; the six editions written at %s (data/b782_editions.json) and the annotation at %s (data/b782_annotation.json), each before %s, the hour 2 ; the last gate begun at %s (its builder check, data/b782_builder_check_INV.txt :1), before %s, the hour 7 ; nothing carried by (3)`s default (data/b782_price.txt, its foot: %s)' % (
        CEILING_H, OPENING, CEILING_END, used, CEILING_H - used, EJ['at'][11:19], an_at[11:19], ED_BY[11:19], (lastgate or '?')[11:19], GATE_BY[11:19], foot('%s_price.txt' % ACT)), '']
    runs_ = []
    for n, r in enumerate(steps, 1):
        if runs_ and runs_[-1][0] == r['phase']:
            runs_[-1][2] = n
        else:
            runs_.append([r['phase'], n, n])
    L += ['## THE ORDER TAKEN, by the step rows` phases in their order: %s' % (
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
        L += ['  ### NO ACT ROOT BANKED (data/b782_act_root.json absent)']
    if rootq and rootw:
        w = rootw[-1]
        L += ['  the question: data/b782_put_%d.json (%s), put at %s ; its options: %s' % (rootq[-1][0], ROOT_HEADER, rootq[-1][1]['at'],
                                                                                   ' | '.join(o['label'] for o in rootq[-1][1]['questions'][0]['options'])),
              '  THE ROOT`S ANSWER (the transcript`s answer record at %s): %s' % (w['end'] or 'NONE', w['answer'] or 'NONE'),
              '  THE NEXT ACT, as the author answers at the root: %s' % (w['answer'] or 'NONE')]
    else:
        L += ['  ### THE ROOT QUESTION NOT PUT OR NOT ANSWERED']
    L += ['']
    # ### N1-N5
    n1_rows = [(x['key'], x['verdict'] == 'EQUAL' and not x['returned'] and x['head'] == x['comp'] == x['part2'] and x['src_same'] and x['unaltered']
                and x['unv_state'] != 'CHANGED' and x['name_ok']) for x in ED]
    n1 = len(n1_rows) == 6 and all(v for _k, v in n1_rows)
    n2_rows = [(k, 'THE EDITION REFUSED 0' in f_) for k, _t, f_ in C['checks']]
    n2 = len(n2_rows) == 6 and all(v for _k, v in n2_rows)
    led_ok = dict((l[1], l[4]) for l in leds)
    n3 = all(x[3] for x in C['a']) and len(C['a']) == 2 and 'EACH EQUAL' in foot('%s_annotation_readback.txt' % ACT) \
        and led_ok.get('FINDINGS.md') and led_ok.get('OPEN_TRAILS.md') and C['a2_end'] and [x for x in C['a'] if x[0] == '[A1]'][0][2] == C['fi_last']
    other = [g_ for g_ in gate_banks if not any(re.match(r'^%s_gate_(?:read_)?%s\.txt$' % (ACT, k), g_) for k in ORDER)]
    other_q = [w['header'] for w in W if w['header'] != ROOT_HEADER and w['header'].split()[0] not in ORDER]
    count_ok = c == COUNT9
    words_ok = all(gw.get(k) and gw[k]['answer'] and gw[k]['answer'].startswith(WORDS[k][0]) and gw[k]['end'] for k in ORDER)
    entered = [k for k in ORDER if WORDS[k][1] == 'ENTERS']
    ent_ok = all(k in safe['entries'] and safe['entries'][k]['readback'].get('as_wanted') and safe['entries'][k]['stage']['name'] in gated['tree'] for k in entered) \
        and all(k not in safe['entries'] and EDITION_NAMES[k].split('/')[-1] not in gated['tree'] for k in ORDER if WORDS[k][1] == 'STAYS OUT')
    last_ent = safe['entries'][entered[-1]]['commit']['sha'] if entered and entered[-1] in safe['entries'] else None
    n4 = count_ok and words_ok and ent_ok and not other and not other_q and (gated['remote'] or '') == last_ent and gated['clean'] \
        and all(g['n_read'] == len(g['rows']) == ITEMS_WANT[g['key']] and all(r[3] for r in g['rows']) for g in C['gates'])
    actb = [r for b_, r in sorted(allrows.items()) if b_ not in (HOOK_BANK,)]
    hb = allrows.get(HOOK_BANK)
    bad_act = [r for r in actb if r['host'] or r['profile'] or r['ppath'] or r['kinds']]
    rb_ok = all(v in ('AT THE REMOTE MAIN', 'AN ANCESTOR OF THE REMOTE MAIN') for r in rb for _c, v in r['rows']) and not gnat
    root_clean = root is None or (HM.count(open(root_p, encoding='utf-8').read()) == 0 and path_forms(open(root_p, encoding='utf-8').read()) == 0)
    n5 = sc is not None and rb_ok and not bad_act and root_clean and not face and not scores and not prev
    L += ['## THE NAVIGATOR`S EXPECTATIONS (ferry :69), EACH BY ITS PRINTED LINE',
          '  (N1) %s -- each composition`s digest equal to part 2`s, no key returned, its blob at the papers` HEAD the same, its source and unversioned file unchanged, one commit writing it: %s' % (
              'HOLDS' if n1 else 'DOES NOT HOLD', ' ; '.join('%s %s' % (k, 'AS WANTED' if v else 'NOT AS WANTED') for k, v in n1_rows)),
          '  (N2) %s -- the builder in its check mode refusing no row of each: %s' % ('HOLDS' if n2 else 'DOES NOT HOLD', ' ; '.join('%s %s' % (k, 'REFUSED 0' if v else 'NOT READ AS REFUSED 0') for k, v in n2_rows)),
          '  (N3) %s -- [A1] at FINDINGS :%s and [A2] at OPEN_TRAILS :%s, each equal to its bank at HEAD, read back (%s), FINDINGS and OPEN_TRAILS each a prefix of its new bytes %s, [A1] the last line of FINDINGS and [A2] the end of OPEN_TRAILS at its write' % (
              'HOLDS' if n3 else 'DOES NOT HOLD', [x for x in C['a'] if x[0] == '[A1]'][0][2], [x for x in C['a'] if x[0] == '[A2]'][0][2], foot('%s_annotation_readback.txt' % ACT),
              'ALL' if led_ok.get('FINDINGS.md') and led_ok.get('OPEN_TRAILS.md') else 'NOT ALL'),
          '  (N4) %s -- (9)`s figures %s ; the count %s, %s ; each edition enters or stays out on the author`s word read with its time (%s) ; the entries read back and the edition that stays out absent from the gated tree %s ; no other paper put to the gate (other gate banks: %s ; other questions: %s) ; the gated repository`s remote main %s, the last entry`s commit %s, the clone clean %s ; each gate`s items equal to its read`s count %s' % (
              'HOLDS' if n4 else 'DOES NOT HOLD', ', '.join('%s %d' % kv for kv in sorted(COUNT9.items())), ', '.join('%s %d' % kv for kv in sorted(c.items())),
              'EQUAL' if count_ok else 'DIFFERS', '; '.join('%s %s at %s' % (k, WORDS[k][1], (gw[k]['end'] or '?')[11:19] if gw.get(k) else '?') for k in ORDER),
              'AS WANTED' if ent_ok else 'NOT AS WANTED', ', '.join(other) or 'NONE', ', '.join(other_q) or 'NONE', (gated['remote'] or 'NONE')[:8], (last_ent or 'NONE')[:8], gated['clean'],
              'ALL' if all(g['n_read'] == len(g['rows']) == ITEMS_WANT[g['key']] and all(r[3] for r in g['rows']) for g in C['gates']) else 'NOT ALL'),
          '  (N5) %s -- every commit before this page read back at its remote (%s) ; the act`s banks holding an identifier kind, a host form, the profile name or a profile path: %s ; the hook`s own bank (%s, appended by the hook alone and never staged): host %s, profile %s, paths %s ; the act`s root json %s ; no face composed (%s) ; no score reader run (%s) ; no pass in an earlier act`s mode run (%s) ; the closing commit and its row read back in the closing message' % (
              'HOLDS TO THIS PAGE' if n5 else 'DOES NOT HOLD', 'ALL' if rb_ok else 'NOT ALL',
              '; '.join('%s (%s ; host %d, profile %d, paths %d)' % (r['bank'], ','.join(r['kinds']) or '-', r['host'], r['profile'], r['ppath']) for r in bad_act) or 'NONE',
              HOOK_BANK, hb['host'] if hb else '?', hb['profile'] if hb else '?', hb['ppath'] if hb else '?',
              ('host forms %d, profile paths %d' % (HM.count(open(root_p, encoding='utf-8').read()), path_forms(open(root_p, encoding='utf-8').read()))) if root else 'NOT YET WRITTEN',
              'no face bank' if not face else ', '.join(os.path.basename(x) for x in face), 'no scores bank' if not scores else ', '.join(os.path.basename(x) for x in scores),
              'no such bank' if not prev else ', '.join(os.path.basename(x) for x in prev)), '']
    L += ['## THE SEAT`S READ OF WHAT THE RULING MISSES, ONCE MORE (data/b782_misses.txt, each open to the author`s strike)']
    L += misses
    L += ['', '## THE DEFECTS (data/b782_defects.txt), EACH BY ITS HEAD']
    L += ['  ' + (re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l).group(1) if re.match(r"^    (\([a-z]'?\) .*?\]: .*?\.)(?: |$)", l) else l.strip()[:160]) for l in dfl]
    L += ['## THE EVENTS: (1) to (%s) (data/b782_events.txt) ; the hook`s refusals in its own bank, never staged, %d rows, by kind: %s' % (
        ev[-1] if ev else '0', hk_rows, ', '.join('%s %d' % kv for kv in sorted(hk.items())) or 'NONE')]
    ent_k = [k for k in ORDER if WORDS[k][1] == 'ENTERS']
    out_k = [k for k in ORDER if WORDS[k][1] == 'STAYS OUT']
    v = '### ### **b782 CLOSED AS A RECORD CLOSE: COMMITS READ BACK %s ; THE ANNOTATION [A1] [A2] ENTERED AND READ BACK, N3 %s ; SIX EDITIONS AT PART 2`S DIGESTS, N1 %s ; KEYS %d, APPLIED %d ; BUILDER CHECKS REFUSING NO ROW %d OF 6, N2 %s ; GATES %d WITH %d ITEMS, EACH CARRIED ; ENTERED %d (%s), STAYED OUT %d (%s), N4 %s ; LEDGERS %d, EACH A PREFIX %s ; THE COUNT %s (KEYS %d, EDITIONS %d, CHECKS %d, GATES %d, QUESTIONS %d, [A] %d, CORRIGENDUM %d, [F] %d, [W] %d) ; N5 %s ; ROOT %s ; THE ROOT`S ANSWER %s ; HOURS %.2f, WAITS %.2f APART ; %s.**' % (
        'ALL' if rb_ok else 'NOT ALL', 'HOLDS' if n3 else 'DOES NOT HOLD', 'HOLDS' if n1 else 'DOES NOT HOLD', len(C['keys']),
        sum(1 for k in C['keys'] if k[3].startswith('APPLIED')), sum(1 for _k, x in n2_rows if x), 'HOLDS' if n2 else 'DOES NOT HOLD', c['gates'], nitems,
        len(ent_k), ', '.join(ent_k), len(out_k), ', '.join(out_k), 'HOLDS' if n4 else 'DOES NOT HOLD', len(leds), 'ALL' if all(l[4] for l in leds) else 'NOT ALL',
        'EQUALS (9)`S' if count_ok else 'DIFFERS', c['keys'], c['editions'], c['builder_checks'], c['gates'], c['questions'], c['a'], c['corrigendum'], c['f'], c['w'],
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
